"""Build PST:EE area files for one generated map.

  python -I areagen.py [AR9501 ...]     build the named areas (default: every map in mapset.py)
  python -I areagen.py --tiles [AR...]  rewrite only the tilesets (x1 and HD)

For each area writes to E:/pst-mapgen/mod_build/<AREA>/:
  AREA.TIS + A<4>NN.PVRZ   tileset, TIS V1 header with PVRZ tile entries, 64 px tiles in 1024 px DXT1 pages
                           (the PST:EE layout: AR0200.TIS has 12-byte entries, page/x/y, A020000.PVRZ ...)
  AREA.WED                 WED V1.3: 5 overlays (1 used, like AR0200), no doors, wall polygons, wall groups
  AREASR.BMP / HT / LM     search, height, light maps on the 16x12 grid (4, 4, 8 bit like AR0200)
  AREA.MOS                 MOS V1 minimap at 10/64 scale (AR0200.MOS is 610x600 for 3904x3840)
  AREA.ARE                 ARE V1.0: header and songs/rest from AR0200, global ambients, exit trigger regions (walk in, and click with the travel cursor),
                           one entrance; actors are spawned by the area script, not placed here
  AREA.json                walk grid, party start, enemy spawn points, exit regions (for the script generator)

The walk grid is walkcells.py's guess, unless the owner painted one with walkpaint.py: walk_painted/<AREA>.png
(one pixel per cell, 255 = walkable) then replaces it whole (layout(), painted_walk()).

Formats cite iesdp-master/file_formats/ie_formats/{tis_v1,wed_v1.3,are_v1,mos_v1}.htm and research/tools/are.py.
"""
import io, json, os, struct, sys, zlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import mapset, walkcells  # noqa: E402
from ie import Game  # noqa: E402

OUT = 'E:/pst-mapgen/mod_build'
REF = 'E:/pst-mapgen/ref'
CW, CH, T = 16, 12, 64
PVR_MAGIC = 0x03525650
# which edges each layout opens onto (exits)
EXITS = {'south_open': ['S'], 'east_west': ['W', 'E'], 'west_south': ['W', 'S'], 'diagonal': ['W', 'S', 'N', 'E']}


# ---------------------------------------------------------------- bitmaps
def bmp(arr, bpp, palette):
    """Uncompressed bottom-up BMP, 4 or 8 bit, palette = list of (r, g, b)."""
    h, w = arr.shape
    ncol = 1 << bpp
    pal = list(palette)[:ncol] + [(0, 0, 0)] * (ncol - len(palette))
    rowbytes = ((w * bpp + 31) // 32) * 4
    rows = []
    for y in range(h - 1, -1, -1):
        r = arr[y].astype(np.uint8)
        if bpp == 4:
            if w % 2:
                r = np.append(r, 0)
            b = ((r[0::2] << 4) | (r[1::2] & 15)).astype(np.uint8).tobytes()
        else:
            b = r.tobytes()
        rows.append(b + b'\0' * (rowbytes - len(b)))
    pix = b''.join(rows)
    palb = b''.join(struct.pack('<BBBB', b_, g_, r_, 0) for r_, g_, b_ in pal)
    off = 14 + 40 + len(palb)
    hdr = struct.pack('<2sIHHI', b'BM', off + len(pix), 0, 0, off)
    dib = struct.pack('<IiiHHIIiiII', 40, w, h, 1, bpp, 0, len(pix), 2835, 2835, ncol, 0)
    return hdr + dib + palb + pix


def ref_palette(name):
    im = Image.open(f'{REF}/{name}')
    p = im.getpalette()
    return [tuple(p[i:i + 3]) for i in range(0, len(p), 3)]


# ---------------------------------------------------------------- tiles
def pvrz_page(arr):
    """RGBA uint8 (n x n) -> PVRZ bytes, DXT1 (PVR v3 format 7) like the game's pages."""
    buf = io.BytesIO()
    Image.fromarray(arr, 'RGBA').save(buf, format='DDS', pixel_format='DXT1')
    payload = buf.getvalue()[128:]
    n = arr.shape[0]
    pvr = struct.pack('<13I', PVR_MAGIC, 0, 7, 0, 0, 0, n, n, 1, 1, 1, 1, 0) + payload
    return struct.pack('<I', len(pvr)) + zlib.compress(pvr, 9)


def tileset(img, name, scale=1, page=1024, pad=0):
    """img: art at scale x the area size. Returns {filename: bytes} for the TIS and its PVRZ pages.
    scale 1: vanilla layout (64 px tiles packed edge to edge, 1024 px pages, TIS tile dim 64).
    scale 4: PST:EE Forever HD layout (tools/hires/build_area.py there: tile dim 64*scale in the TIS header,
    a 4 px border of edge pixels around each tile, 2048 px pages)."""
    a = np.asarray(img.convert('RGBA'))
    nt = T * scale
    th, tw = a.shape[0] // nt, a.shape[1] // nt
    cell = nt + 2 * pad
    per_row = page // cell
    # The map is cut into blocks of per_row x per_row tiles and each block gets a page of its own, laid out as on
    # the map. Then a tile's neighbours on the page are its neighbours on the map, and the texture filter blends
    # its edges with the right pixels. (Packing tiles in reading order wrapped 20-tile rows onto 16-tile page rows:
    # every edge blended with an unrelated tile, which showed as faint lines in game.) The border of `pad` px
    # around each tile is the map's own pixels around it, edge pixels only at the map's rim.
    big = np.pad(a, ((pad, pad), (pad, pad), (0, 0)), mode='edge') if pad else a
    bw, bh = -(-tw // per_row), -(-th // per_row)
    files, ent = {}, [None] * (tw * th)
    prefix = name[0] + name[2:]
    canv = [np.zeros((page, page, 4), np.uint8) for _ in range(bw * bh)]
    for ty in range(th):
        for tx in range(tw):
            pg = (ty // per_row) * bw + tx // per_row
            x, y = (tx % per_row) * cell + pad, (ty % per_row) * cell + pad
            canv[pg][y - pad:y + nt + pad, x - pad:x + nt + pad] = big[ty * nt:ty * nt + cell, tx * nt:tx * nt + cell]
            ent[ty * tw + tx] = (pg, x, y)
    for pg, c in enumerate(canv):
        files[f'{prefix}{pg:02d}.PVRZ'.upper()] = pvrz_page(c)
    tis = bytearray(b'TIS V1  ') + struct.pack('<IIII', len(ent), 12, 24, nt)
    for e in ent:
        tis += struct.pack('<3I', *e)
    files[f'{name}.TIS'] = bytes(tis)
    return files, (tw, th)


# ---------------------------------------------------------------- walls
def wall_polygons(walk, img_size):
    """Polygons that hide creatures standing behind (north of) blocked objects that have walkable ground behind
    them. Outline of the blocked cells, raised by most of the object's height (the iso camera draws objects
    above their footprint). Returns [[(x, y), ...]] in art pixels."""
    W, H = img_size
    blocked = ~walk
    lab, n = ndi.label(blocked)
    polys = []
    for i in range(1, n + 1):
        m = lab == i
        ys, xs = np.nonzero(m)
        if len(ys) < 6 or len(ys) > 600:
            continue
        # building bands along the map edge: nobody can stand behind them, and their outline would wrap the map
        if ys.min() == 0 or xs.min() == 0 or ys.max() == m.shape[0] - 1 or xs.max() == m.shape[1] - 1:
            continue
        # only objects with walkable ground just above them can hide someone
        above = ndi.binary_dilation(m, structure=np.array([[0, 1, 0], [0, 1, 0], [0, 0, 0]]), iterations=4) & ~m
        if (above & walk).sum() < 3:
            continue
        hcells = ys.max() - ys.min() + 1
        rise = int(max(2, hcells * 0.8))
        grow = m.copy()
        for k in range(1, rise + 1):
            grow[:-k] |= m[k:]
        grow = ndi.binary_closing(grow, iterations=1)
        cs = _contour(grow)
        if len(cs) >= 3:
            polys.append([(int(min(W - 1, x * CW)), int(min(H - 1, y * CH))) for x, y in cs])
    return polys


def _contour(m):
    """Outer boundary of the largest blob, simplified, as cell-corner coordinates."""
    import cv2
    up = cv2.resize(m.astype(np.uint8), (m.shape[1] * 4, m.shape[0] * 4), interpolation=cv2.INTER_NEAREST)
    cs, _ = cv2.findContours(up, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cs:
        return []
    c = max(cs, key=cv2.contourArea)
    c = cv2.approxPolyDP(c, 3.0, True)[:, 0, :]
    return [(x / 4, y / 4) for x, y in c]


def wed(name, tw, th, polys):
    """WED V1.3 in AR0200's section order: header, 5 overlays, secondary header, (doors), tilemap, door cells,
    tile lookup, wall groups, polygons, polygon lookup, vertices."""
    n = tw * th
    o_ov = 0x20
    o_sec = o_ov + 5 * 0x18
    o_door = o_sec + 0x14
    o_tm = o_door
    o_dtc = o_tm + n * 10
    o_tl = o_dtc
    o_wg = o_tl + n * 2
    gx, gy = -(-tw // 10), -(-(th * 2) // 15)
    o_poly = o_wg + gx * gy * 4
    o_pil = o_poly + len(polys) * 18
    # wall groups: polygons whose bounding box touches each 640x480 block
    groups, idx = [], []
    for gyi in range(gy):
        for gxi in range(gx):
            x0, y0 = gxi * 640, gyi * 480
            mine = [k for k, p in enumerate(polys)
                    if min(q[0] for q in p) < x0 + 640 and max(q[0] for q in p) >= x0
                    and min(q[1] for q in p) < y0 + 480 and max(q[1] for q in p) >= y0]
            groups.append((len(idx), len(mine)))
            idx += mine
    o_vert = o_pil + len(idx) * 2
    d = bytearray(struct.pack('<4s4s6I', b'WED ', b'V1.3', 5, 0, o_ov, o_sec, o_door, o_dtc))
    d += struct.pack('<HH8sHHII', tw, th, name.encode().ljust(8, b'\0'), 0, 0, o_tm, o_tl)
    for _ in range(4):
        d += struct.pack('<HH8sHHII', 0, 0, b'\0' * 8, 0, 0, o_dtc, o_wg)
    d += struct.pack('<5I', len(polys), o_poly, o_vert, o_wg, o_pil)
    assert len(d) == o_tm
    for i in range(n):
        d += struct.pack('<HHHB3s', i, 1, 0xFFFF, 0, b'\0\0\0')
    for i in range(n):
        d += struct.pack('<H', i)
    for s, c in groups:
        d += struct.pack('<HH', s, c)
    vstart = 0
    for p in polys:
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        # bit 0 shade wall: creatures behind are dithered like the game's own buildings
        d += struct.pack('<IIBBHHHH', vstart, len(p), 1, 0xFF, min(xs), max(xs), min(ys), max(ys))
        vstart += len(p)
    for k in idx:
        d += struct.pack('<H', k)
    for p in polys:
        # start with the lowest vertex (IESDP: normal walls)
        lo = max(range(len(p)), key=lambda k: p[k][1])
        for x, y in p[lo:] + p[:lo]:
            d += struct.pack('<HH', x, y)
    return bytes(d)


# ---------------------------------------------------------------- MOS minimap
def mos(img):
    w, h = img.size
    mw, mh = w * 10 // 64, h * 10 // 64
    m = img.convert('RGB').resize((mw, mh), Image.LANCZOS)
    cols, rows = -(-mw // 64), -(-mh // 64)
    pals, offs, data = b'', b'', b''
    for r in range(rows):
        for c in range(cols):
            blk = m.crop((c * 64, r * 64, min(mw, c * 64 + 64), min(mh, r * 64 + 64)))
            q = blk.quantize(256, method=Image.Quantize.MEDIANCUT)
            p = q.getpalette()[:768]
            p += [0] * (768 - len(p))
            # entry 0 is the transparent green in MOS files; keep real colours off it
            pal = [(p[i], p[i + 1], p[i + 2]) for i in range(0, 768, 3)]
            pals += b''.join(struct.pack('<BBBB', b_, g_, r_, 0) for r_, g_, b_ in pal)
            offs += struct.pack('<I', len(data))
            data += np.asarray(q).astype(np.uint8).tobytes()
    hdr = struct.pack('<4s4sHHHHII', b'MOS ', b'V1  ', mw, mh, cols, rows, 64, 0x18)
    return hdr + pals + offs + data


# ---------------------------------------------------------------- ARE
def are(name, kind, start, exits, clicks, ambients=True):
    """ARE V1.0. Header bytes, songs and rest come from AR0200; sections are rebuilt."""
    g = Game('pstee_clean')
    src = g.read('AR0200', 'ARE')
    i = lambda f, t='<I': struct.unpack_from(t, src, f)[0]
    hdr = bytearray(src[:0x11C])
    hdr[8:16] = name.encode().ljust(8, b'\0')            # WED
    struct.pack_into('<I', hdr, 0x10, 0)                  # last saved
    for off in (0x18, 0x24, 0x30, 0x3C):                  # no edge neighbours
        hdr[off:off + 12] = b'\0' * 12
    struct.pack_into('<H', hdr, 0x48, 0x0401)             # hive + outdoors, as AR0200
    hdr[0x94:0x9C] = name.encode().ljust(8, b'\0')        # area script
    songs = src[i(0xBC):i(0xBC) + 0x90]
    rest = src[i(0xC0):i(0xC0) + 0xE4]
    amb = b''
    if ambients:
        o, n = i(0x84), i(0x82, '<H')
        for k in range(n):
            e = src[o + k * 0xD4:o + (k + 1) * 0xD4]
            if struct.unpack_from('<H', e, 0x90)[0] >> 2 & 1:  # global: no position
                amb += e
    namb = len(amb) // 0xD4
    # entrance
    ent = b'Start'.ljust(32, b'\0') + struct.pack('<HHH', start[0], start[1], 0) + b'\0' * 66
    # exit regions: proximity triggers running the exit script
    regs, verts = b'', b''
    vcount = 0
    # proximity trigger records copied from PST's own "Ambush Trigger" in AR0400 (trap values, launch point,
    # speaker -1), then given our name, box, vertices, flags and script
    o_r, n_r = i(0x5C), i(0x5A, '<H')
    src4 = g.read('AR0400', 'ARE')
    o4, n4 = struct.unpack_from('<IH', src4, 0x5C)[0], struct.unpack_from('<H', src4, 0x5A)[0]
    tmpl = next(src4[o4 + k * 0xC4:o4 + (k + 1) * 0xC4] for k in range(n4)
                if src4[o4 + k * 0xC4:o4 + k * 0xC4 + 14] == b'Ambush Trigger')
    for k, (side, poly) in enumerate(exits):
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        cx, cy = (min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2
        r = bytearray(tmpl)
        r[0:32] = f'Exit{side}'.encode().ljust(32, b'\0')
        struct.pack_into('<H', r, 0x20, 0)                # proximity trigger
        struct.pack_into('<4H', r, 0x22, min(xs), min(ys), max(xs), max(ys))
        struct.pack_into('<HI', r, 0x2A, len(poly), vcount)
        struct.pack_into('<I', r, 0x60, 0)
        r[0x7C:0x84] = b'XQFLEE'.ljust(8, b'\0')      # XQEXIT is for maps in old saves (modgen.py)
        for off in (0x70, 0xB4):                          # launch / alternative point: the box centre
            if struct.unpack_from('<H', tmpl, off)[0] == struct.unpack_from('<H', tmpl, 0x70)[0]:
                struct.pack_into('<HH', r, off, cx, cy)
        regs += bytes(r)
        for x, y in poly:
            verts += struct.pack('<HH', x, y)
        vcount += len(poly)
    # The same edges as info regions, because the game shows no cursor and takes no click on a proximity region
    # (CGameTrigger::IsOver in the PST:EE 3.2.2 pseudocode). Flag 0x400 sends the selected characters to the use point at 0x84
    # on a click (CGameTrigger::OnActionButton), and the script notes that the player wants to leave.
    for side, poly, use in clicks:
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        r = bytearray(0xC4)
        r[0:32] = f'Leave{side}'.encode().ljust(32, b'\0')
        struct.pack_into('<H', r, 0x20, 1)                # info region
        struct.pack_into('<4H', r, 0x22, min(xs), min(ys), max(xs), max(ys))
        struct.pack_into('<HI', r, 0x2A, len(poly), vcount)
        struct.pack_into('<I', r, 0x34, TRAVEL_CURSOR)
        struct.pack_into('<I', r, 0x60, 0x400)
        struct.pack_into('<i', r, 0x64, -1)               # no text
        struct.pack_into('<HH', r, 0x70, *use)
        r[0x7C:0x84] = b'XQLEAVE'.ljust(8, b'\0')
        struct.pack_into('<HH', r, 0x84, *use)
        struct.pack_into('<HH', r, 0xB4, *use)
        struct.pack_into('<i', r, 0xB8, -1)
        regs += bytes(r)
        for x, y in poly:
            verts += struct.pack('<HH', x, y)
        vcount += len(poly)
    body = bytearray()
    off = 0x11C

    def place(blob):
        nonlocal off
        o = off
        body.extend(blob)
        off += len(blob)
        return o
    o_reg = place(regs)
    o_ent = place(ent)
    o_vert = place(verts)
    o_amb = place(amb)
    o_song = place(songs)
    o_rest = place(rest)
    z = lambda f, v, t='<I': struct.pack_into(t, hdr, f, v)
    z(0x54, off); z(0x58, 0, '<H')                        # actors: none
    z(0x5A, len(exits) + len(clicks), '<H'); z(0x5C, o_reg)
    z(0x60, off); z(0x64, 0)                              # spawn points
    z(0x68, o_ent); z(0x6C, 1)
    z(0x70, off); z(0x74, 0, '<H'); z(0x76, 0, '<H'); z(0x78, off)
    z(0x7C, o_vert); z(0x80, vcount, '<H')
    z(0x82, namb, '<H'); z(0x84, o_amb if namb else off)
    z(0x88, off); z(0x8C, 0)
    z(0x90, 0)
    z(0xA4, 0); z(0xA8, off)
    z(0xAC, 0); z(0xB0, off)
    z(0xB4, 0); z(0xB8, off)
    z(0xBC, o_song); z(0xC0, o_rest)
    z(0xC4, off); z(0xC8, 0)
    return bytes(hdr + body)


# ---------------------------------------------------------------- per map
TRAVEL_CURSOR = 34  # the cursor of PST's own street exits (AR0100 to0200, to0300; 289 regions) [VERIFIED: pstee_clean ARE files]
CLICK_DEPTH = {'N': 5, 'S': 5, 'W': 10, 'E': 10}  # cells; the exit itself is 3 deep. The portraits cover some 80 px of the left side


def exits_for(walk, kind, D=3):
    """Trigger polygons along the open edges, over the walkable cells touching each edge (art pixels), D cells deep."""
    rows, cols = walk.shape
    out = []
    for side in EXITS[kind]:
        if side == 'S':
            line = walk[-D:].any(0); span = np.nonzero(line)[0]
            if len(span) < 4: continue
            x0, x1 = span.min() * CW, (span.max() + 1) * CW
            y0, y1 = (rows - D) * CH, rows * CH - 1
        elif side == 'N':
            line = walk[:D].any(0); span = np.nonzero(line)[0]
            if len(span) < 4: continue
            x0, x1 = span.min() * CW, (span.max() + 1) * CW
            y0, y1 = 0, D * CH
        elif side == 'W':
            line = walk[:, :D].any(1); span = np.nonzero(line)[0]
            if len(span) < 4: continue
            y0, y1 = span.min() * CH, (span.max() + 1) * CH
            x0, x1 = 0, D * CW
        else:
            line = walk[:, -D:].any(1); span = np.nonzero(line)[0]
            if len(span) < 4: continue
            y0, y1 = span.min() * CH, (span.max() + 1) * CH
            x0, x1 = (cols - D) * CW, cols * CW - 1
        out.append((side, [(int(x0), int(y0)), (int(x1), int(y0)), (int(x1), int(y1)), (int(x0), int(y1))]))
    return out


def clicks_for(walk, kind):
    """(side, polygon, use point) where the travel cursor shows: the exits, but deeper, so the cursor is easy to find. The
    use point is the walkable cell inside the exit nearest its middle; a click walks the party there."""
    out = []
    room = ndi.binary_erosion(walk, border_value=1)
    exits = dict(exits_for(walk, kind))
    for side in exits:
        wide = dict(exits_for(walk, kind, CLICK_DEPTH[side]))[side]
        (x0, y0), _, (x1, y1), _ = exits[side]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        for mask in (room, walk):  # a cell with room around it, else any walkable one
            inside = [(int(c * CW + CW // 2), int(r * CH + CH // 2)) for r, c in zip(*np.nonzero(mask))]
            inside = [p for p in inside if x0 < p[0] < x1 and y0 < p[1] < y1]
            if inside:
                break
        out.append((side, wide, min(inside, key=lambda p: np.hypot(p[0] - mx, p[1] - my))))
    return out


SIGHT = 14 * 32  # default creature visual range 14 (IESDP CRE field), 32 px a unit [INFERRED]; Forever's tbc uses 450


def _clear_line(walk, a, b):
    """True when every cell on the straight line a->b is walkable (no wall or building in between)."""
    n = int(max(abs(b[0] - a[0]) / CW, abs(b[1] - a[1]) / CH)) * 2 + 2
    for t in np.linspace(0, 1, n):
        c, r = int((a[0] + (b[0] - a[0]) * t) // CW), int((a[1] + (b[1] - a[1]) * t) // CH)
        if not walk[min(r, walk.shape[0] - 1), min(c, walk.shape[1] - 1)]:
            return False
    return True


def spawn_points(walk, start, n=12, seed=0):
    """Enemy points on walkable cells the party can see: 260 px out to just inside sight range, with a clear straight
    line to the party, spread out. Falls back to a closer ring when a small map has too few."""
    rng = np.random.default_rng(seed)
    inner = ndi.binary_erosion(walk, iterations=2)
    ys, xs = np.nonzero(inner)
    px, py = xs * CW + CW // 2, ys * CH + CH // 2
    dist = np.hypot(px - start[0], py - start[1])
    pts = []
    for lo, hi, los in ((260, SIGHT - 30, True), (200, SIGHT - 30, True), (160, SIGHT, False)):
        ok = (dist > lo) & (dist < hi)
        cand = list(zip(px[ok], py[ok]))
        rng.shuffle(cand)
        for p in cand:
            if len(pts) >= n:
                break
            if los and not _clear_line(walk, start, p):
                continue
            if all(np.hypot(p[0] - q[0], p[1] - q[1]) > 70 for q in pts):
                pts.append((int(p[0]), int(p[1])))
    return pts


def party_start(walk):
    """The walkable cell nearest the middle of the map with room for the party around it (4 cells clear);
    the roomiest cell if no cell has that much room."""
    rows, cols = walk.shape
    dt = ndi.distance_transform_edt(np.pad(walk, 1))[1:-1, 1:-1]  # map edges count as blocked here
    yy, xx = np.mgrid[0:rows, 0:cols]
    centre = np.hypot((yy - rows / 2) * CH, (xx - cols / 2) * CW)
    room = dt >= 4
    score = np.where(room, -centre, -np.inf) if room.any() else dt - 0.08 * centre / CW
    sy, sx = np.unravel_index(np.argmax(score), score.shape)
    return (int(sx * CW + CW // 2), int(sy * CH + CH // 2))


# Where the six party members stand, as px offsets from the start point: a loose, slightly uneven group.
PARTY = [(0, 0), (-64, 12), (64, -12), (28, 60), (-28, -60), (-40, 72)]


def party_spots(walk, start):
    """One spot per party slot around the start: the walkable cell nearest each PARTY offset that has a clear line to
    the start, a cell of room on every side, and at least 56 px to the spots already taken."""
    ys, xs = np.nonzero(ndi.binary_erosion(walk))
    cells = [(int(x * CW + CW // 2), int(y * CH + CH // 2)) for y, x in zip(ys, xs)]
    cells = [c for c in cells if np.hypot(c[0] - start[0], c[1] - start[1]) < 160 and _clear_line(walk, start, c)]
    out = [tuple(start)]
    for dx, dy in PARTY[1:]:
        free = [c for c in cells if all(np.hypot(c[0] - q[0], c[1] - q[1]) >= 56 for q in out)]
        if not free:
            raise ValueError(f'no room for the party around {start}')
        out.append(min(free, key=lambda c: np.hypot(c[0] - start[0] - dx, c[1] - start[1] - dy)))
    return out


PAINTED = os.path.join(HERE, 'walk_painted')  # hand-painted walk maps (walkpaint.py)


def painted_walk(ar, shape, folder=None):
    """The owner's hand-painted walk grid for an area (walk_painted/<AREA>.png, 255 = walkable), or None."""
    p = os.path.join(folder or PAINTED, f'{ar}.png')
    if not os.path.exists(p):
        return None
    a = np.asarray(Image.open(p).convert('L'))
    if a.shape != tuple(shape):
        raise ValueError(f'{p}: the painted walk map is {a.shape[1]}x{a.shape[0]} cells (columns x rows), '
                         f'but {ar} needs {shape[1]}x{shape[0]}')
    return a > 127


def layout(m, use_painted=True):
    """Walk mask of a map (the same one build() uses). A hand-painted walk map replaces the generated one."""
    ar, st, kind, seed, art, prior = m
    img = Image.open(art).convert('RGB')
    walk = walkcells.walk(img, Image.open(prior), reach=5 if st[0] == 'G' else 0,
                          block=mapset.BLOCK.get((st, kind, seed), ()))
    for side in EXITS[kind]:
        if side == 'S': walk[-3:] |= walk[-4]
        if side == 'N': walk[:3] |= walk[3]
        if side == 'W': walk[:, :3] |= walk[:, 3:4]
        if side == 'E': walk[:, -3:] |= walk[:, -4:-3]
    if use_painted:
        pw = painted_walk(ar, walk.shape)
        if pw is not None:
            print(f'{ar}: using hand-painted walk map')
            walk = pw
    return img, walk


def relayout(m):
    """Recompute only the party start and enemy points: rewrites <AREA>.json and the ARE (its entrance), not tiles."""
    ar, kind = m[0], m[2]
    img, walk = layout(m)
    out = os.path.join(OUT, ar)
    meta = json.load(open(os.path.join(out, f'{ar}.json')))
    start = party_start(walk)
    meta['start'] = start
    meta['spawns'] = spawn_points(walk, start, seed=int(ar[-2:]))
    ex = exits_for(walk, kind)
    open(os.path.join(out, f'{ar}.ARE'), 'wb').write(are(ar, kind, start, ex, clicks_for(walk, kind)))
    open(os.path.join(out, f'{ar}.json'), 'wb').write(json.dumps(meta, indent=1, default=int).encode())
    d = [int(np.hypot(p[0] - start[0], p[1] - start[1])) for p in meta['spawns']]
    return meta, d


def build(m):
    ar, st, kind, seed, art, prior = m
    out = os.path.join(OUT, ar)
    os.makedirs(out, exist_ok=True)
    img, walk = layout(m)
    W, H = img.size
    rows, cols = walk.shape
    start = party_start(walk)
    files, (tw, th) = tileset(img, ar)
    polys = wall_polygons(walk, (W, H))
    files[f'{ar}.WED'] = wed(ar, tw, th, polys)
    sr = np.where(walk, 1, 0)                                   # 1 = dirt (AR0200's street value)
    files[f'{ar}SR.BMP'] = bmp(sr, 4, ref_palette('ar0200sr.bmp'))
    files[f'{ar}HT.BMP'] = bmp(np.full_like(sr, 7), 4, ref_palette('ar0200ht.bmp'))
    # light map: AR0200's open-street colour, darkened where the art is in shadow
    a = np.asarray(img).astype(np.float32) / 255
    lum = walkcells._cells(a @ np.array([0.299, 0.587, 0.114], np.float32), rows, cols)
    ref = np.median(lum[walk]) if walk.any() else np.median(lum)
    shade = np.clip(ndi.gaussian_filter(lum / max(ref, 1e-3), 1.2), 0.5, 1.0)
    base = np.array([248, 249, 236], np.float32)
    lmrgb = (shade[..., None] * base).astype(np.uint8)
    q = Image.fromarray(lmrgb).quantize(256)
    p = q.getpalette()
    files[f'{ar}LM.BMP'] = bmp(np.asarray(q), 8, [tuple(p[i:i + 3]) for i in range(0, 768, 3)])
    files[f'{ar}.MOS'] = mos(img)
    ex = exits_for(walk, kind)
    files[f'{ar}.ARE'] = are(ar, kind, start, ex, clicks_for(walk, kind))
    meta = {'area': ar, 'set': st, 'kind': kind, 'seed': seed, 'art': art, 'size': [W, H],
            'start': start, 'spawns': spawn_points(walk, start, seed=int(ar[-2:])),
            'exits': [{'side': s, 'poly': p} for s, p in ex], 'wall_polygons': len(polys),
            'walk_cells': int(walk.sum()),
            'walk_source': 'painted' if os.path.exists(os.path.join(PAINTED, f'{ar}.png')) else 'ai'}
    files[f'{ar}.json'] = json.dumps(meta, indent=1, default=int).encode()
    for k, v in files.items():
        open(os.path.join(out, k), 'wb').write(v)
    walkcells.overlay(img, walk).save(os.path.join(OUT, f'check_{ar}.png'))
    return meta


def retile(m):
    """Rewrite only the TIS and PVRZ pages (x1, and the x4 HD set when its upscale exists); old pages go."""
    ar, art = m[0], m[4]
    for sub, src, kw in (('', art, {}), ('hd', f'E:/pst-mapgen/hd/{ar}-x4.png', dict(scale=4, page=2048, pad=4))):
        out = os.path.join(OUT, ar, sub)
        if not os.path.exists(src) or not os.path.isdir(out):
            continue
        for f in os.listdir(out):
            if f.upper().endswith('.PVRZ'):
                os.remove(os.path.join(out, f))
        files, _ = tileset(Image.open(src).convert('RGB'), ar, **kw)
        for k, v in files.items():
            open(os.path.join(out, k), 'wb').write(v)
        print(ar, sub or 'x1', len(files) - 1, 'pages')


if __name__ == '__main__':
    tiles_only = '--tiles' in sys.argv  # --layout: only start + spawn points (json, ARE)
    want = set(a for a in sys.argv[1:] if not a.startswith('--'))
    for m in mapset.maps():
        if want and m[0] not in want:
            continue
        if tiles_only:
            retile(m)
            continue
        if '--layout' in sys.argv:
            meta, d = relayout(m)
            print(meta['area'], 'size', meta['size'], 'start', meta['start'], 'spawns', len(d), 'dist', min(d), '-', max(d))
            continue
        meta = build(m)
        print(meta['area'], meta['kind'], 'start', meta['start'], 'spawns', len(meta['spawns']),
              'exits', [e['side'] for e in meta['exits']], 'walls', meta['wall_polygons'])


def build_hd(ar):
    """PST:EE Forever HD tileset from E:/pst-mapgen/hd/<AREA>-x4.png into mod_build/<AREA>/hd/."""
    src = f'E:/pst-mapgen/hd/{ar}-x4.png'
    out = os.path.join(OUT, ar, 'hd')
    os.makedirs(out, exist_ok=True)
    files, _ = tileset(Image.open(src).convert('RGB'), ar, scale=4, page=2048, pad=4)
    for k, v in files.items():
        open(os.path.join(out, k), 'wb').write(v)
    return len(files)
