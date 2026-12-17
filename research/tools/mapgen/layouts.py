"""Draw flat-shaded block mock-ups of small Sigil street maps (layout guides for image models).

Each layout keeps a free "street" region where no building may stand. The street region is also
saved as a mask, which can later become the walkable part of a search map.

Kinds:
  diagonal    one street from lower left to upper right, both ends off the edges (BG2 ambush style)
  south_open  buildings along the top and the upper sides, the whole south half open (exit south)
  east_west   a street from the left edge to the right edge, buildings above and a few below
  west_south  a street that comes in from the left edge and leaves through the bottom edge

Usage: python -I layouts.py OUTDIR KIND SEED [KIND SEED ...]
"""
import sys, random, math
from PIL import Image, ImageDraw, ImageChops

W, H = 1280, 960
GROUND = (118, 104, 80)
LIGHT, DARK = (168, 166, 160), (96, 95, 101)
ROOF_N, ROOF_F = (112, 82, 66), (150, 120, 100)
DOME, DOME_D = (125, 110, 96), (88, 78, 70)
S = 1.0  # world unit -> pixels


def proj(x, y, z=0.0):
    return (W / 2 + (x - y) * S, -300 + (x + y) * 0.5 * S - z * S)


# Street regions in screen fractions (polygons).
MASKS = {
    'diagonal': [[(0.0, 0.62), (0.0, 1.0), (0.18, 1.0), (1.0, 0.42), (1.0, 0.05), (0.85, 0.05)]],
    'south_open': [[(0.0, 0.50), (0.12, 0.42), (0.88, 0.42), (1.0, 0.50), (1.0, 1.0), (0.0, 1.0)]],
    'east_west': [[(0.0, 0.40), (0.35, 0.36), (0.65, 0.44), (1.0, 0.40), (1.0, 0.74), (0.65, 0.80),
                   (0.35, 0.72), (0.0, 0.78)]],
    'west_south': [[(0.0, 0.38), (0.45, 0.40), (0.70, 0.55), (0.72, 1.0), (0.30, 1.0), (0.30, 0.78),
                    (0.0, 0.76)]],
}


def mask_image(kind):
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    for poly in MASKS[kind]:
        d.polygon([(x * W, y * H) for x, y in poly], fill=255)
    return m


def house_polys(x0, y0, x1, y1, h, r):
    """Visible polygons of a gable house (ridge along x), back to front."""
    ym = (y0 + y1) / 2
    P = proj
    out = []
    out.append((ROOF_F, [P(x0, y0, h), P(x1, y0, h), P(x1, ym, h + r), P(x0, ym, h + r)]))   # far roof
    out.append((DARK, [P(x0, y1, 0), P(x1, y1, 0), P(x1, y1, h), P(x0, y1, h)]))           # +y wall
    out.append((LIGHT, [P(x1, y0, 0), P(x1, y1, 0), P(x1, y1, h), P(x1, ym, h + r), P(x1, y0, h)]))  # gable end
    out.append((ROOF_N, [P(x0, y1, h), P(x1, y1, h), P(x1, ym, h + r), P(x0, ym, h + r)]))  # near roof
    return out


def tower_polys(cx, cy, rad, h):
    P = proj
    a, b = P(cx, cy, 0), P(cx, cy, h)
    rx, ry = rad * 1.41 * S, rad * 0.71 * S
    out = [(DOME_D, [(a[0] - rx, a[1]), (b[0] - rx, b[1]), (b[0] + rx, b[1]), (a[0] + rx, a[1])])]
    return out, (b[0] - rx, b[1] - ry * 1.6, b[0] + rx, b[1] + ry)


def footprint_hits(mask, x0, y0, x1, y1, h):
    pts = []
    for fx in (0, 0.25, 0.5, 0.75, 1):
        for fy in (0, 0.25, 0.5, 0.75, 1):
            pts.append(proj(x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy, 0))
    for sx, sy in pts:
        if 0 <= sx < W and 0 <= sy < H and mask.getpixel((int(sx), int(sy))):
            return True
    return False


def body_hits(mask, x0, y0, x1, y1, h, r):
    """True if any visible part of the house (walls, roof) overlaps the street mask."""
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    for _, p in house_polys(x0, y0, x1, y1, h, r):
        d.polygon(p, fill=255)
    d.polygon([proj(x0, y0), proj(x1, y0), proj(x1, y1), proj(x0, y1)], fill=255)
    return ImageChops.multiply(m, mask).getbbox() is not None


def build(kind, seed):
    rnd = random.Random(seed)
    mask = mask_image(kind)
    houses = []
    tries = 0
    while len(houses) < 40 and tries < 6000:
        tries += 1
        L = rnd.uniform(130, 290); D = rnd.uniform(95, 170)
        if rnd.random() < 0.5: L, D = D, L
        x0 = rnd.uniform(-200, 1700); y0 = rnd.uniform(-200, 1700)
        x1, y1 = x0 + L, y0 + D
        h = rnd.uniform(70, 150); r = rnd.uniform(40, 80)
        cx, cy = proj((x0 + x1) / 2, (y0 + y1) / 2)
        if not (-150 < cx < W + 150 and -100 < cy < H + 150):
            continue
        if body_hits(mask, x0 - 12, y0 - 12, x1 + 12, y1 + 12, h, r):
            continue
        if any(x0 < b[2] + 25 and b[0] < x1 + 25 and y0 < b[3] + 25 and b[1] < y1 + 25 for b in houses):
            continue
        houses.append((x0, y0, x1, y1, h, r, rnd.random() < 0.18))
    img = Image.new('RGB', (W, H), GROUND)
    d = ImageDraw.Draw(img)
    for x0, y0, x1, y1, h, r, tower in sorted(houses, key=lambda b: b[0] + b[1] + b[2] + b[3]):
        if tower:
            rad = min(x1 - x0, y1 - y0) / 2
            polys, ell = tower_polys((x0 + x1) / 2, (y0 + y1) / 2, rad, h * 1.1)
            for c, p in polys:
                d.polygon(p, fill=c)
            d.ellipse(ell, fill=DOME)
        else:
            for c, p in house_polys(x0, y0, x1, y1, h, r):
                d.polygon(p, fill=c)
    return img, mask


if __name__ == '__main__':
    out = sys.argv[1]
    args = sys.argv[2:]
    for kind, seed in zip(args[::2], args[1::2]):
        img, mask = build(kind, int(seed))
        img.save(f'{out}/lay_{kind}_{seed}.png')
        mask.save(f'{out}/lay_{kind}_{seed}_mask.png')
        print(kind, seed)
