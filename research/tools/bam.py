"""bam.py — animation frames per sequence (cycle) and sheet previews.

  python -I bam.py dump NAME... [GAME]      structure: version, frames, cycles with their
                                            frame-index ranges, palette, transparency index
  python -I bam.py preview NAME [GAME]      render every frame into .cache/bam/<game>/NAME.png
                                            (grid, left to right, transparent background)
  python -I bam.py all [GAME]               every BAM -> .cache/bam/<GAME>/NAME.json and
                                            animations/<sub>/bam_index.csv
  python -I bam.py check [GAME]             parse every BAM, bounds-check, and RLE-decode the
                                            first frame of the first cycle of each

Layouts (IESDP bam_v1/bam_v2 pages, cached at .cache/bam_v1.txt / bam_v2.txt):
  BAMC V1: 12-byte header ('BAMC', 'V1  ', uncompressed length) + zlib-compressed BAM.
    (The "BAMCV1" files that dominate BG2/IWD are these.)
  BAM V1 header 0x18: frame count word@0x08, cycle count byte@0x0A, compressed colour index
    byte@0x0B, frame entries@0x0C, palette@0x10, frame lookup table@0x14.
    Frame entry (8): w, h, centre x, y (words), data offset dword (bit 31 = uncompressed).
    Cycle entry (4): frame-index count, start index into the lookup table.
    Lookup table: words. Palette: 256 RGBQUAD (BB GG RR AA). Transparent index = first
    palette entry RGB(0,255,0), else 0. RLE: a byte != transparent index is itself; the
    transparent index followed by x means (x+1) copies of it.
  BAM V2 header 0x20: frame count@0x08, cycle count@0x0C, data block count@0x10,
    frame entries@0x14, cycles@0x18, data blocks@0x1C.
    Frame entry (12): w, h, cx, cy, data block start word@0x08, count word@0x0A.
    Cycle entry (4): count, start. Data block (24): PVRZ page dword (MOS%04d.PVRZ),
    source x, source y, width, height, target x, target y.
"""
import csv, json, os, struct, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "bam")
SUB = {"pstee_clean": "planescape", "pstee": "planescape", "pstee_sandbox": "planescape",
       "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}


def load_raw(g, name):
    d = g.read(name, "BAM")
    if not d:
        return None, None
    if d[:4] == b"BAMC":
        n = struct.unpack_from("<I", d, 0x08)[0]
        try:
            d = zlib.decompress(d[12:])
        except zlib.error:
            return None, "BAMC zlib failed"
        if len(d) != n:
            return d, "BAMC length %d != header %d" % (len(d), n)
        return d, None
    return d, None


def parse(g, name):
    d, err = load_raw(g, name)
    if d is None or d[:4] != b"BAM ":
        return None
    c = {"bam": name, "version": d[4:8].decode("latin1").strip(), "size": len(d),
         "problems": []}
    if err:
        c["problems"].append(err)
    if d[4:8].decode("latin1").strip() == "V1":
        _parse_v1(g, d, c)
    elif d[4:8].decode("latin1").strip() == "V2":
        _parse_v2(g, d, c)
    else:
        c["problems"].append("unknown version")
    return c


def _parse_v1(g, d, c):
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    c["frames"] = struct.unpack_from("<H", d, 0x08)[0]
    c["cycles_n"] = d[0x0A]
    c["rle_index"] = d[0x0B]
    fe, po, lk = i(0x0C), i(0x10), i(0x14)
    c["palette_off"], c["lookup_off"] = po, lk
    c["frame_list"] = []
    for k in range(c["frames"]):
        o = fe + k * 12  # VERIFIED on A001ABJN (PST): w,h,cx,cy words + offset dword = 12 bytes;
        # 24 + 40x12 + 2x4 = 512 = the palette offset exactly, and frame 0's offset 0x650 =
        # 1616 = the end of the 40-word lookup table
        w, h, cx, cy = struct.unpack_from("<hhhh", d, o)
        off = struct.unpack_from("<I", d, o + 8)[0]
        c["frame_list"].append({"w": w, "h": h, "cx": cx, "cy": cy, "off": off & 0x7FFFFFFF,
                                "compressed": not (off >> 31)})
    c["cycles"] = []
    for k in range(c["cycles_n"]):
        o = fe + c["frames"] * 12 + k * 4
        cnt, start = struct.unpack_from("<HH", d, o)
        c["cycles"].append({"count": cnt, "start": start})
    # palette + transparency index
    pal = [struct.unpack_from("<BBBB", d, po + k * 4) for k in range(256)]  # BB GG RR AA
    c["tindex"] = 0
    for k, (b, gr, r, a) in enumerate(pal):
        if (b, gr, r) == (0, 255, 0):
            c["tindex"] = k
            break
    c["_pal"] = pal
    # lookup table: words; length = max(start+count)
    c["lookup"] = []
    if c["cycles"]:
        n = max(cc["start"] + cc["count"] for cc in c["cycles"])
        for k in range(n):
            o = lk + k * 2
            c["lookup"].append(struct.unpack_from("<H", d, o)[0] if o + 2 <= len(d) else 0)
    return c


def _parse_v2(g, d, c):
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    c["frames"] = i(0x08)
    c["cycles_n"] = i(0x0C)
    c["blocks_n"] = i(0x10)
    fe, ce, be = i(0x14), i(0x18), i(0x1C)
    c["frame_list"] = []
    for k in range(c["frames"]):
        o = fe + k * 12
        w, h, cx, cy = struct.unpack_from("<hhhh", d, o)
        bs, bc = struct.unpack_from("<HH", d, o + 8)
        c["frame_list"].append({"w": w, "h": h, "cx": cx, "cy": cy, "blocks": (bs, bc)})
    c["cycles"] = []
    for k in range(c["cycles_n"]):
        o = ce + k * 4
        cnt, start = struct.unpack_from("<HH", d, o)
        c["cycles"].append({"count": cnt, "start": start})
    c["blocks"] = []
    for k in range(c["blocks_n"]):
        o = be + k * 24
        page, sx, sy, w, h, tx, ty = struct.unpack_from("<IIIIIII", d, o)
        c["blocks"].append({"page": page, "sx": sx, "sy": sy, "w": w, "h": h,
                            "tx": tx, "ty": ty})
    return c


def decode_frame_v1(g, d, c, k):
    """Return RGBA bytearray of frame k (V1)."""
    f = c["frame_list"][k]
    w, h = f["w"], f["h"]
    n = w * h
    out = bytearray(n)
    if f["compressed"]:
        src = d[f["off"]:f["off"] + n * 2 + 16]
        i = 0
        t = c["tindex"]
        while i < n:
            if i >= len(src):
                break
            b = src[i]
            if b == t and i + 1 < len(src):
                cnt = src[i + 1] + 1
                out[i:i + cnt] = bytes([t]) * cnt
                i += 2
            else:
                out[i] = b
                i += 1
        src = out
    else:
        src = d[f["off"]:f["off"] + n]
    pal = c["_pal"]
    rgba = bytearray(n * 4)
    for i in range(n):
        b, gr, r, a = pal[src[i] & 0xFF]
        j = i * 4
        rgba[j] = r
        rgba[j + 1] = gr
        rgba[j + 2] = b
        rgba[j + 3] = 0 if (src[i] == c["tindex"]) else 255
    return w, h, rgba


def decode_frame_v2(g, d, c, k):
    f = c["frame_list"][k]
    w, h = max(1, f["w"]), max(1, f["h"])
    rgba = bytearray(w * h * 4)
    for bi in range(f["blocks"][0], f["blocks"][0] + f["blocks"][1]):
        if bi >= len(c["blocks"]):
            break
        b = c["blocks"][bi]
        pn = "MOS%04d" % b["page"]
        import map as M
        r = M.pvrz_decode(g, pn)
        if not isinstance(r, tuple):
            continue
        pw, ph, px = r
        for ty in range(b["h"]):
            for tx in range(b["w"]):
                dx, dy = b["tx"] + tx, b["ty"] + ty
                sx, sy = b["sx"] + tx, b["sy"] + ty
                if 0 <= dx < w and 0 <= dy < h and 0 <= sx < pw and 0 <= sy < ph:
                    j = (sy * pw + sx) * 4
                    i = (dy * w + dx) * 4
                    rgba[i:i + 4] = px[j:j + 4]
    return w, h, rgba


def decode_frame(g, d, c, k):
    return decode_frame_v1(g, d, c, k) if c["version"] == "V1" else decode_frame_v2(g, d, c, k)


def preview(g, name):
    d, err = load_raw(g, name)
    c = parse(g, name)
    if not c:
        return None
    frames = [k for k in range(len(c["frame_list"]))]
    if not frames:
        return None
    cells = []
    for k in frames:
        try:
            cells.append(decode_frame(g, d, c, k))
        except Exception as e:
            c["problems"].append("frame %d: %s" % (k, e))
            cells.append(None)
    mw = max((cell[0] for cell in cells if cell), default=64)
    mh = max((cell[1] for cell in cells if cell), default=64)
    cols = min(len(cells), max(1, int((4096 // max(mw, 1)))))
    rows = (len(cells) + cols - 1) // cols
    W, H = cols * mw, rows * mh
    canvas = bytearray(W * H * 4)
    for idx, cell in enumerate(cells):
        if not cell:
            continue
        w, h, px = cell
        cx, cy = (idx % cols) * mw, (idx // cols) * mh
        for y in range(h):
            for x in range(w):
                i = ((cy + y) * W + cx + x) * 4
                canvas[i:i + 4] = px[(y * w + x) * 4:(y * w + x) * 4 + 4]
    cdir = os.path.join(CACHE, SUB.get(g.id, g.id))
    os.makedirs(cdir, exist_ok=True)
    import map as M
    M.png_write(os.path.join(cdir, name.upper() + ".png"), W, H, canvas)
    return {"path": os.path.join(cdir, name.upper() + ".png"), "frames": len(cells),
            "grid": [cols, rows], "frame_size": [mw, mh]}


CSV_HEAD = ["bam", "game", "version", "frames", "cycles", "cycle_frames", "max_w", "max_h",
            "compressed", "problems"]


def row(c, g):
    mw = max((f["w"] for f in c["frame_list"]), default=0)
    mh = max((f["h"] for f in c["frame_list"]), default=0)
    comp = sum(1 for f in c["frame_list"] if f.get("compressed"))
    return [c["bam"], g.id, c["version"], c["frames"], c["cycles_n"],
            ";".join("%d:%d" % (k, cc["count"]) for k, cc in enumerate(c["cycles"])),
            mw, mh, comp, ";".join(c["problems"])]


def check(g, decode_first=True):
    problems = []
    n = {"V1": 0, "V2": 0}
    n_wrap = 0
    for name, _ in g.names("BAM"):
        raw = g.read(name, "BAM")
        if raw and raw[:4] == b"BAMC":
            n_wrap += 1
        c = parse(g, name)
        if not c:
            problems.append("%s: not a BAM" % name)
            continue
        n[c["version"]] = n.get(c["version"], 0) + 1
        for p in c["problems"]:
            problems.append("%s: %s" % (name, p))
        d, _ = load_raw(g, name)
        if decode_first and c["cycles"] and c["frame_list"]:
            cc = c["cycles"][0]
            for k in range(cc["start"], min(cc["start"] + cc["count"], len(c["frame_list"]))):
                try:
                    decode_frame(g, d, c, k)
                except Exception as e:
                    problems.append("%s: cycle 0 frame %d decode: %s" % (name, k, e))
                    break
    for p in problems[:20]:
        print(p)
    if len(problems) > 20:
        print("... and %d more" % (len(problems) - 20))
    print("check: %d BAMs (%d BAMC-wrapped, %d V1, %d V2), %d problems"
          % (sum(n.values()), n_wrap, n.get("V1", 0), n.get("V2", 0), len(problems)))
    return problems


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode = argv[0]
    game = "pstee_clean"
    rest = argv[1:]
    if rest and rest[-1] in SUB and mode in ("dump", "preview", "check"):
        game, rest = rest[-1], rest[:-1]
    g = Game(game)
    if mode == "dump":
        for name in rest:
            c = parse(g, name.upper())
            if not c:
                print("%s: not a BAM" % name)
                continue
            print("// %s %s: %d frames, %d cycles, tindex %d" %
                  (c["bam"], c["version"], c["frames"], c["cycles_n"], c.get("tindex", -1)))
            for k, cc in enumerate(c["cycles"]):
                idxs = c.get("lookup", [])[cc["start"]:cc["start"] + cc["count"]] if c["version"] == "V1" else []
                print("  cycle %-3d frames %-4d lookup %s" %
                      (k, cc["count"], idxs[:12] if idxs else ""))
            for p in c["problems"]:
                print("  PROBLEM: %s" % p)
    elif mode == "preview":
        r = preview(g, rest[0].upper())
        print(r or "not a BAM")
    elif mode == "all":
        game = argv[1] if len(argv) > 1 and argv[1] in SUB else "pstee_clean"
        g = Game(game)
        cdir = os.path.join(CACHE, game)
        os.makedirs(cdir, exist_ok=True)
        rows = []
        for name, _ in g.names("BAM"):
            c = parse(g, name)
            if not c:
                continue
            slim = {k: v for k, v in c.items() if not k.startswith("_") and k != "frame_list"}
            slim["n_frames"] = len(c.get("frame_list", []))
            slim["max_w"] = max((f["w"] for f in c.get("frame_list", [])), default=0)
            slim["max_h"] = max((f["h"] for f in c.get("frame_list", [])), default=0)
            with open(os.path.join(cdir, name.upper() + ".json"), "w", encoding="utf-8") as f:
                json.dump(slim, f)
            rows.append(row(c, g))
        path = os.path.join(OUT, "animations", SUB[game], "bam_index.csv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEAD)
            w.writerows(rows)
        print("%d BAMs -> %s" % (len(rows), path))
    elif mode == "check":
        sys.exit(1 if check(g) else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])