"""map.py — area pictures from WED tilemaps + TIS tilesets + PVRZ pages, walkable-ground mask.

  python -I map.py render AREA... [GAME]   decode and write .cache/maps/<game>/AREA.png
                                           (base tilemap + overlays), AREA_walk.png (obstacle
                                           mask from wall polygons + door cells), and a
                                           sidecar AREA.json with grid/door/walk stats
  python -I map.py check [GAME]            parse every WED/TIS/PVRZ of the game, report problems

Layouts (IESDP wed_v1.3 + tis_v1 pages, cached at .cache/wed_v13.txt and .cache/tis_v1.txt):
  WED V1.3 header: overlays count, doors count, offsets to overlays/secondary header/doors/
    door tile cells. Overlay (24 bytes): width word, height word, tileset resref[8], unique
    tile count word, movement type word, tilemap offset dword, tile-index-lookup offset dword.
    Tilemap cell (10 bytes): start index word into the lookup table, count word, secondary
    tile index word (door closed state / overlay shape), overlay-draw flags byte, 3 unknown.
    Tile-index lookup: words -> TIS tile indices. Doors (24 bytes): name[8], open/closed word,
    first door tile cell word, count word, ...
  TIS V1: 24-byte header (tile count, block length 12 = PVRZ-based, header size 0x18, tile
    dimension 64), then 12-byte tiles: PVRZ page dword (-1 = solid black), texture coord X,
    texture coord Y. PVRZ name = first char of the TIS name + 4-digit area code + optional N
    + zero-padded two-digit page (AR1500.TIS -> A150000.PVRZ, A150001.PVRZ, ...).
  PVRZ (VERIFIED 2026-12-16 on PST:EE, all 1,676 files sampled 1024x1024): 4-byte prefix
    (0x00080034; 0x34 = PVR header size), then a zlib stream holding a PVR v3 texture:
    magic 'PVR\\x03' @0x00, width word @0x18, height @0x1C; pixel data DXT1 (w*h/2 bytes)
    or DXT5 (w*h bytes), base level only (no mipmaps).

WALKABILITY IS INFERRED, NOT VERIFIED: the engine's exact pathfinding rules are unknown;
the walk mask here blocks wall-polygon cells and closed-door cells. Stage 8 sandbox tests
can confirm. Polygons come from the WED secondary header (vertex/polygon tables).
"""
import json, os, struct, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr

OUT = os.path.dirname(HERE)
MAPS = os.path.join(OUT, ".cache", "maps")
SUB = {"pstee_clean": "planescape", "pstee": "planescape", "pstee_sandbox": "planescape",
       "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}


# ---------------------------------------------------------------- DXT decoding

def _565(c):
    r, g, b = (c >> 11) & 0x1F, (c >> 5) & 0x1F, c & 0x1F
    return (r * 255 // 31, g * 255 // 31, b * 255 // 31)


def dxt1_block(src, o):
    c0, c1, bits = struct.unpack_from("<HHI", src, o)
    if c0 > c1:
        pal = [_565(c0), _565(c1),
               tuple((a + b) // 2 for a, b in zip(_565(c0), _565(c1))),
               tuple((2 * a + b) // 3 for a, b in zip(_565(c0), _565(c1)))]
        alpha = (255, 255, 255, 255)
    else:
        pal = [_565(c0), _565(c1),
               tuple((a + b) // 2 for a, b in zip(_565(c0), _565(c1))),
               (0, 0, 0)]
        alpha = (255, 255, 255, 0)
    out = []
    for i in range(16):
        idx = (bits >> (2 * i)) & 3
        r, g, b = pal[idx]
        out.append((r, g, b, alpha[idx]))
    return out


def dxt5_block(src, o):
    a0, a1 = src[o], src[o + 1]
    if a0 > a1:
        # 8 alphas: a0, a1, then 6 steps ((7-j)*a0 + j*a1)/7 — VERIFIED against
        # MOS0034.PVRZ (FOOT4 BAM): (8-j) overflows past 255 and corrupts the image
        apal = [a0, a1] + [((7 - i) * a0 + i * a1) // 7 for i in range(1, 7)]
        nbits = 3
    else:
        apal = [a0, a1] + [((4 - i) * a0 + i * a1) // 5 for i in range(1, 5)] + [255, 0]
        nbits = 2
    abits = int.from_bytes(src[o + 2:o + 8], "little")
    alphas = []
    for i in range(16):
        idx = (abits >> (nbits * i)) & (7 if nbits == 3 else 3)
        alphas.append(apal[idx] if idx < len(apal) else 0)
    pal = []
    c0, c1, bits = struct.unpack_from("<HHI", src, o + 8)
    if c0 > c1:
        pal = [_565(c0), _565(c1),
               tuple((a + b) // 2 for a, b in zip(_565(c0), _565(c1))),
               tuple((2 * a + b) // 3 for a, b in zip(_565(c0), _565(c1)))]
    else:
        pal = [_565(c0), _565(c1),
               tuple((a + b) // 2 for a, b in zip(_565(c0), _565(c1))),
               (0, 0, 0)]
    out = []
    for i in range(16):
        idx = (bits >> (2 * i)) & 3
        r, g, b = pal[idx]
        out.append((r, g, b, alphas[i]))
    return out


def dxt_decode(data, w, h, dxt5):
    px = bytearray(w * h * 4)
    bx = w // 4
    blk = dxt5_block if dxt5 else dxt1_block
    bs = 16 if dxt5 else 8
    for by in range(h // 4):
        for bxx in range(bx):
            o = (by * bx + bxx) * bs
            pixels = blk(data, o)
            for py in range(4):
                row = (by * 4 + py) * w * 4 + bxx * 16
                for pxx in range(4):
                    i = row + pxx * 4
                    px[i:i + 4] = bytes(pixels[py * 4 + pxx])
    return px


def pvrz_decode(g, name, verify=False):
    d = g.read(name, "PVRZ")
    if not d or len(d) < 8:
        return None
    try:
        p = zlib.decompress(d[4:])
    except zlib.error:
        return None
    if len(p) < 56 or p[:4] != b"PVR\x03":
        return None
    w = struct.unpack_from("<I", p, 0x18)[0]
    h = struct.unpack_from("<I", p, 0x1C)[0]
    data = p[52:]
    if len(data) == w * h // 2:
        return w, h, None if verify else dxt_decode(data, w, h, False)
    if len(data) == w * h:
        return w, h, None if verify else dxt_decode(data, w, h, True)
    return {"error": "%s: %d bytes of pixel data for %dx%d matches neither DXT1 nor DXT5"
            % (name, len(data), w, h)}


# ---------------------------------------------------------------- TIS / WED

def pvrz_name(tis_name, page):
    import re
    m = re.match(r"([A-Z]+)(\d{4})(N?)", tis_name.upper())
    if not m:
        return None
    return "%s%s%s%02d" % (m.group(1)[0], m.group(2), m.group(3), page)


def tis_parse(g, name):
    d = g.read(name, "TIS")
    if not d:
        return None
    c = {"tis": name, "block": 12, "header": 0, "dim": 64, "list": []}
    if d[:4] == b"TIS ":
        # IESDP header variant (not seen in any EE game as of 2026-12-16)
        n = struct.unpack_from("<I", d, 0x08)[0]
        c["block"] = struct.unpack_from("<I", d, 0x0C)[0]
        c["header"] = struct.unpack_from("<I", d, 0x10)[0]
        c["dim"] = struct.unpack_from("<I", d, 0x14)[0]
        if c["block"] != 12:
            return c  # palette-based TIS: not supported here
        start, n = c["header"], n
    else:
        # VERIFIED 2026-12-16: PST:EE, BG2:EE and IWD:EE TIS files carry NO header —
        # raw 12-byte tile entries from offset 0 (all file sizes divide by 12, no
        # 'TIS ' signature). The IESDP header applies to the classic games.
        start, n = 0, len(d) // 12
    c["tiles"] = n
    for k in range(n):
        page, tx, ty = struct.unpack_from("<III", d, start + k * 12)
        c["list"].append({"page": None if page == 0xFFFFFFFF else page, "x": tx, "y": ty})
    return c


def wed_parse(g, name):
    d = g.read(name, "WED")
    if not d or d[:4] != b"WED ":
        return None
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    w = lambda o: struct.unpack_from("<H", d, o)[0]
    c = {"wed": name, "version": d[4:8].decode("latin1").strip(), "size": len(d),
         "overlays": [], "doors": []}
    n_ov, n_do = i(0x08), i(0x0C)
    ov_off, sec_off, do_off, dtc_off = i(0x10), i(0x14), i(0x18), i(0x1C)
    for k in range(n_ov):
        o = ov_off + k * 24
        c["overlays"].append({"width": w(o), "height": w(o + 2), "tileset": cstr(d[o + 4:o + 12]).upper(),
                              "tiles": w(o + 0xC), "move": w(o + 0xE),
                              "tilemap": i(o + 0x10), "lookup": i(o + 0x14)})
    for k in range(n_do):
        o = do_off + k * 26  # name[8]+4 words+2 dwords = 26 (fields sum to 0x1A); AR1500:
        # doors @0xAC + 4x26 = 0x114 = the tilemap offset exactly
        c["doors"].append({"name": cstr(d[o:o + 8]).upper(), "open": not w(o + 8),
                           "cell": w(o + 0xA), "cells": w(o + 0xC)})
    # door tile cell indices: words pointing into tilemaps (per door, 'cells' of them)
    c["door_cells"] = []
    o = dtc_off
    for dr in c["doors"]:
        cells = []
        for _ in range(dr["cells"]):
            if o + 2 > len(d):
                c["error"] = c.get("error", "") or "door cell table past EOF"
                break
            cells.append(w(o))
            o += 2
        c["door_cells"].append(cells)
    # secondary header: polygons, vertices, wall groups, polygon index lookup
    c["polygons"] = []
    c["vertices"] = []
    if sec_off:
        n_poly = i(sec_off)
        poly_off, vert_off, wg_off, pidx_off = i(sec_off + 4), i(sec_off + 8), i(sec_off + 0xC), i(sec_off + 0x10)
        for k in range(n_poly):
            o = poly_off + k * 18  # 4+4+1+1+2+2+2+2 = 18 bytes (IESDP field offsets sum to 0x12)
            vstart, vcount = struct.unpack_from("<II", d, o)
            flags = d[o + 8]
            x0, x1, y0, y1 = struct.unpack_from("<HHHH", d, o + 0xA)
            verts = []
            for v in range(vstart, min(vstart + vcount, vstart + 4096)):
                vo = vert_off + v * 4
                if vo + 4 > len(d):
                    break
                verts.append(struct.unpack_from("<HH", d, vo))
            c["polygons"].append({"verts": verts, "flags": flags,
                                  "bbox": (x0, x1, y0, y1)})
    return c


def tilemap_cells(d, ov):
    """[(start, count, secondary, flags)] per cell of one overlay; d = the WED bytes."""
    cells = []
    n = ov["width"] * ov["height"]
    for k in range(n):
        o = ov["tilemap"] + k * 10
        start, count, sec = struct.unpack_from("<HHH", d, o)
        cells.append((start, count, sec, d[o + 6]))
    return cells


def lookup_resolve(d, ov, start):
    return struct.unpack_from("<H", d, ov["lookup"] + start * 2)[0]


# ---------------------------------------------------------------- PNG

def png_write(path, w, h, px):
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw += px[y * w * 4:(y + 1) * w * 4]
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


# ---------------------------------------------------------------- render

def _mask(wed, bw, bh):
    """Obstacle mask, one byte per 64x64 cell: 0 free, 1 wall polygon, 2 closed door.
    INFERRED: mirrors what the engine blocks, pathfinding rules untested."""
    W, H = bw * 64, bh * 64
    blocked = bytearray((W // 64) * (H // 64))
    for p in wed["polygons"]:
        pts = p["verts"]
        if len(pts) < 3:
            continue
        x0, x1, y0, y1 = p["bbox"]
        for cy in range(max(0, y0 // 64), min(H // 64, y1 // 64 + 1)):
            for cx in range(max(0, x0 // 64), min(W // 64, x1 // 64 + 1)):
                mx, my = cx * 64 + 32, cy * 64 + 32
                if _in_poly(pts, mx, my):
                    blocked[cy * (W // 64) + cx] = 1
    for dr, dc in zip(wed["doors"], wed["door_cells"]):
        if dr["open"]:
            continue
        for cell in dc:
            if cell < (W // 64) * (H // 64):
                cx, cy = cell % bw, cell // bw
                blocked[cy * (W // 64) + cx] = 2
    return blocked


def components(g, area, wed=None, top=12):
    """Connected 4-way free regions of the walkable mask, biggest first.
    Writes <AREA>_comp.json next to the renders. No PVRZ decoding: mask only.
    `wed` overrides the WED name for AREs that share a map (AR0103C uses AR0103)."""
    area = area.upper()
    wed = wed or area
    wed = wed.upper()
    w = wed_parse(g, wed)
    if not w:
        return {"error": "%s: no WED (%s)" % (area, wed)}
    base = w["overlays"][0]
    bw, bh = base["width"], base["height"]
    blocked = _mask(w, bw, bh)
    seen = bytearray(len(blocked))
    comps = []
    for i in range(len(blocked)):
        if blocked[i] or seen[i]:
            continue
        stack = [i]
        seen[i] = 1
        n = 0
        x0 = y0 = 10 ** 9
        x1 = y1 = -1
        while stack:
            c = stack.pop()
            n += 1
            cx, cy = c % bw, c // bw
            x0, x1 = min(x0, cx), max(x1, cx)
            y0, y1 = min(y0, cy), max(y1, cy)
            for nb in (c - 1 if cx else -1, c + 1 if cx < bw - 1 else -1,
                       c - bw if cy else -1, c + bw if cy < bh - 1 else -1):
                if nb >= 0 and not blocked[nb] and not seen[nb]:
                    seen[nb] = 1
                    stack.append(nb)
        comps.append({"cells": n, "bbox_px": [x0 * 64, y0 * 64, (x1 + 1) * 64, (y1 + 1) * 64]})
    comps.sort(key=lambda c: -c["cells"])
    res = {"area": area, "game": g.id, "grid": [bw, bh],
           "walkable": sum(1 for b in blocked if not b),
           "n_components": len(comps), "components": comps[:top]}
    cdir = os.path.join(MAPS, SUB.get(g.id, g.id))
    os.makedirs(cdir, exist_ok=True)
    with open(os.path.join(cdir, area + "_comp.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    return res


def render(g, area):
    area = area.upper()
    wed = wed_parse(g, area)
    if not wed:
        return {"error": "%s: no WED" % area}
    wed_bytes = g.read(area, "WED")
    res = {"area": area, "game": g.id, "overlays": [], "doors": []}
    base = wed["overlays"][0]
    W, H = base["width"] * 64, base["height"] * 64
    canvas = bytearray(W * H * 4)
    # decode the pages we need
    tis = tis_parse(g, base["tileset"])
    if not tis:
        return {"error": "%s: tileset %s not a TIS" % (area, base["tileset"])}
    pages = {}
    for t in tis["list"]:
        if t["page"] is None or t["page"] in pages:
            continue
        pn = pvrz_name(base["tileset"], t["page"])
        r = pvrz_decode(g, pn)
        pages[t["page"]] = r if isinstance(r, tuple) else None
    cells = tilemap_cells(wed_bytes, base)
    draw = [0] * (W * H)  # 0 = empty
    for k, (start, count, sec, flags) in enumerate(cells):
        ti = lookup_resolve(wed_bytes, base, start)
        if ti >= len(tis["list"]):
            continue
        t = tis["list"][ti]
        cx, cy = (k % base["width"]) * 64, (k // base["width"]) * 64
        if t["page"] is None:
            # solid black tile (page -1): paint it black, it is void inside the map
            for ty in range(64):
                for tx in range(64):
                    i = (cy + ty) * W + cx + tx
                    canvas[i * 4:i * 4 + 4] = b"\x00\x00\x00\xff"
                    draw[i] = 1
            continue
        pg = pages.get(t["page"])
        if not pg or isinstance(pg, dict):
            continue
        pw, ph, px = pg
        for ty in range(64):
            sy = t["y"] + ty
            if sy >= ph:
                break
            for tx in range(64):
                sx = t["x"] + tx
                if sx >= pw:
                    break
                i = (cy + ty) * W + cx + tx
                j = sy * pw + sx
                canvas[i * 4:i * 4 + 4] = px[j * 4:j * 4 + 4]
                draw[i] = 1
    # obstacle mask: wall polygons + closed door cells (INFERRED), per 64x64 cell
    blocked = _mask(wed, base["width"], base["height"])
    walk = sum(1 for i in range((W // 64) * (H // 64)) if not blocked[i])
    res["grid"] = [base["width"], base["height"]]
    res["tiles_drawn"] = sum(draw)
    res["walkable_cells"] = walk
    res["total_cells"] = (W // 64) * (H // 64)
    res["polygons"] = len(wed["polygons"])
    res["doors"] = [{"name": d["name"], "open": d["open"], "cells": d["cells"]} for d in wed["doors"]]
    cdir = os.path.join(MAPS, SUB.get(g.id, g.id))
    os.makedirs(cdir, exist_ok=True)
    png_write(os.path.join(cdir, area + ".png"), W, H, canvas)
    # walk overlay: green = walkable, red = wall polygon, yellow = closed door
    ov = bytearray(W * H * 4)
    for cy in range(H // 64):
        for cx in range(W // 64):
            b = blocked[cy * (W // 64) + cx]
            col = (255, 64, 64, 160) if b == 1 else (255, 200, 0, 160) if b == 2 else (0, 220, 60, 90)
            for ty in range(0, 64, 4):
                for tx in range(64):
                    i = ((cy * 64 + ty) * W + cx * 64 + tx) * 4
                    ov[i:i + 4] = bytes(col)
    png_write(os.path.join(cdir, area + "_walk.png"), W, H, ov)
    with open(os.path.join(cdir, area + ".json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    return res


def _in_poly(pts, x, y):
    inside = False
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def check(g):
    problems = []
    n_wed = n_tis = n_pvrz = n_pal = 0
    pvrz_bad = []
    for name, _ in g.names("WED"):
        c = wed_parse(g, name)
        n_wed += 1
        if not c:
            continue
        for ov in c["overlays"]:
            if ov["tilemap"] + ov["width"] * ov["height"] * 10 > len(g.read(name, "WED") or b""):
                problems.append("%s: overlay %s tilemap past EOF" % (name, ov["tileset"]))
    for name, _ in g.names("TIS"):
        c = tis_parse(g, name)
        n_tis += 1
        size = len(g.read(name, "TIS") or b"")
        if size % 12:
            if size % 5120 == 0:
                n_pal += 1  # palette-based TIS (5120-byte tiles), not rendered here
                continue
            problems.append("%s: TIS size %d matches neither 12-byte nor 5120-byte tiles" % (name, size))
            continue
        if c and c["block"] not in (12, 5120):
            problems.append("%s: TIS block length %d (expected 12 PVRZ or 5120 palette)" % (name, c["block"]))
    for name, _ in g.names("PVRZ"):
        r = pvrz_decode(g, name, verify=True)
        n_pvrz += 1
        if isinstance(r, dict):
            pvrz_bad.append(r["error"])
    for e in pvrz_bad[:10]:
        print(e)
    if len(pvrz_bad) > 10:
        print("... and %d more PVRZ problems" % (len(pvrz_bad) - 10))
    for p_ in problems[:20]:
        print(p_)
    print("check: %d WED, %d TIS (%d palette-based, skipped), %d PVRZ parsed; %d layout problems, %d bad PVRZ"
          % (n_wed, n_tis, n_pal, n_pvrz, len(problems), len(pvrz_bad)))
    return problems


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode = argv[0]
    game = "pstee_clean"
    rest = argv[1:]
    if rest and rest[-1] in SUB and mode in ("render", "check", "comp"):
        game, rest = rest[-1], rest[:-1]
    g = Game(game)
    if mode == "render":
        for area in rest:
            r = render(g, area)
            if r.get("error"):
                print(r["error"])
            else:
                print("%s: %dx%d tiles, %d/%d cells walkable, %d polygons, %d doors"
                      % (area, r["grid"][0], r["grid"][1], r["walkable_cells"],
                         r["total_cells"], r["polygons"], len(r["doors"])))
    elif mode == "comp":
        for area in rest:
            r = components(g, area)
            if r.get("error"):
                for cand in (area[:-1], area[:-2], area[:-3]):
                    r = components(g, area, wed=cand)
                    if not r.get("error"):
                        print("   (WED %s shared with %s)" % (cand, area))
                        break
            if r.get("error"):
                print(r["error"])
            else:
                print("%s: %d/%d cells walkable, %d free regions; biggest:"
                      % (area, r["walkable"], r["grid"][0] * r["grid"][1], r["n_components"]))
                for c in r["components"][:6]:
                    print("   %5d cells  px %d,%d - %d,%d" % (c["cells"], *c["bbox_px"]))
    elif mode == "check":
        sys.exit(1 if check(g) else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])