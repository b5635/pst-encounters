"""Assemble a new small map from pieces of real PST area art (kitbash), around a free street shape.

Pieces come from the HD project's x1 renders (D:/hires/work/<AR>/<AR>-x1.png, read only) and the
game's search maps (<AR>SR.BMP via ie.py). A search-map cell covers 16x12 pixels of art.
  objects: connected blocked regions of a search map (one building, wall or heap each). The cut-out
           reaches above the footprint, because in this camera a building's art rises up the screen.
  ground:  windows that are almost all walkable dirt, laid down first with soft overlaps.
The street region comes from layouts.MASKS. The script also writes a draft walkable mask.

Usage: python -I kitbash.py OUTDIR KIND SEED [KIND SEED ...]
"""
import sys, os, io, random
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..')]
from ie import Game
import layouts

W, H = layouts.W, layouts.H
AREAS = ['AR0200', 'AR0300', 'AR0301', 'AR0400', 'AR0401']   # Hive exteriors
BLOCKED = {0, 8, 10, 12, 13}
CW, CH = 16, 12          # art pixels per search-map cell
RISE = 0.9               # cut-out reaches this fraction of the footprint height above it (min 60 px)
_cache = {}


def area(a):
    """(art, blocked cells, list of objects) for one area."""
    if a in _cache:
        return _cache[a]
    g = Game('pstee_clean')
    sr = np.array(Image.open(io.BytesIO(g.read(a + 'SR', 'BMP'))))
    art = Image.open(f'D:/hires/work/{a}/{a}-x1.png').convert('RGB')
    blocked = np.isin(sr, list(BLOCKED))
    lab, n = ndimage.label(blocked)
    # split big blobs (several buildings joined by walls, or joined to the map-edge filler) at their necks
    sizes = ndimage.sum(blocked, lab, range(1, n + 1))
    big = np.isin(lab, [k + 1 for k, c in enumerate(sizes) if c > 3000])
    core, m = ndimage.label(ndimage.binary_erosion(big, iterations=3))
    grown = ndimage.grey_dilation(core, size=(9, 9)) * big
    lab = np.where(big, np.where(grown > 0, grown + n, 0), lab)
    lab, n = ndimage.label(lab > 0) if False else (lab, n + m)
    objs = []
    gh, gw = blocked.shape
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        if sl is None:
            continue
        ys, xs = sl
        edge = (ys.start == 0) + (xs.start == 0) + (ys.stop >= gh) + (xs.stop >= gw)
        if edge > 1 or (edge and (ys.stop - ys.start) * (xs.stop - xs.start) > 0.15 * gh * gw):
            continue                                   # border filler, skip
        cells = (lab[sl] == i).sum()
        if cells < 25 or cells > 5000:
            continue
        objs.append((i, sl))
    _cache[a] = (art, lab, objs)
    return _cache[a]


def cut(a, i, sl, rnd):
    """Cut one object out of its area as RGBA plus its blocked footprint (art resolution)."""
    art, lab, _ = area(a)
    ys, xs = sl
    fh = (ys.stop - ys.start) * CH
    rise = max(60, int(fh * RISE))
    x0, x1 = xs.start * CW - 24, xs.stop * CW + 24
    y0, y1 = ys.start * CH - rise, ys.stop * CH + 18
    x0, y0 = max(x0, 0), max(y0, 0)
    x1, y1 = min(x1, art.width), min(y1, art.height)
    foot = np.zeros((y1 - y0, x1 - x0), bool)
    cell = (lab == i)
    big = np.kron(cell, np.ones((CH, CW), bool))[y0:y1, x0:x1]
    foot[:big.shape[0], :big.shape[1]] = big
    # alpha: footprint grown sideways a little and smeared upward by `rise`
    m = ndimage.binary_dilation(foot, iterations=14)
    up = m.copy()
    for k in range(4, rise, 4):
        up[:-k] |= m[k:]
    # keep other structures out of this cut-out (they caused dark halos)
    other = np.kron((lab > 0) & (lab != i), np.ones((CH, CW), bool))[y0:y1, x0:x1]
    oth = np.zeros_like(foot)
    oth[:other.shape[0], :other.shape[1]] = other
    oth = ndimage.binary_dilation(oth, iterations=6) & ~ndimage.binary_dilation(foot, iterations=4)
    up &= ~oth
    alpha = Image.fromarray((up * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))
    edge = feather(x1 - x0, y1 - y0, 16)
    alpha = Image.fromarray((np.asarray(alpha, np.float32) * np.asarray(edge, np.float32) / 255).astype(np.uint8))
    im = art.crop((x0, y0, x1, y1)).convert('RGBA')
    void = ndimage.binary_opening(np.asarray(im.convert('L')) < 4, iterations=8)   # large solid black = off-map
    alpha = Image.fromarray((np.asarray(alpha) * ~ndimage.binary_dilation(void, iterations=3)).astype(np.uint8))
    im.putalpha(alpha)
    return im, foot


def ground_pieces(rnd, n):
    out = []
    while len(out) < n:
        a = rnd.choice(AREAS)
        art, lab, _ = area(a)
        w, h = 300, 225
        x = rnd.randrange(0, art.width - w); y = rnd.randrange(0, art.height - h)
        cells = lab[y // CH:(y + h) // CH + 1, x // CW:(x + w) // CW + 1]
        if (cells > 0).mean() > 0.01:
            continue
        crop = art.crop((x, y, x + w, y + h))
        if (np.asarray(crop.convert('L')) < 20).mean() > 0.02:
            continue
        sat = np.asarray(crop.convert('HSV'))[..., 1].mean() / 255
        if sat < 0.28:                    # grey paving, not dirt
            continue
        out.append(crop)
    return out


def feather(w, h, r):
    m = Image.new('L', (w, h), 0)
    m.paste(255, (r, r, w - r, h - r))
    return m.filter(ImageFilter.GaussianBlur(r / 2))


def build(kind, seed):
    rnd = random.Random(seed)
    street = np.array(layouts.mask_image(kind)) > 0
    # 1) ground: one base piece stretched, then overlapping patches with soft edges
    gp = ground_pieces(rnd, 30)
    canvas = gp[0].resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
    for yy in range(-80, H, 120):
        for xx in range(-100, W, 170):
            im = rnd.choice(gp)
            canvas.paste(im, (xx + rnd.randrange(-25, 25), yy + rnd.randrange(-20, 20)), feather(*im.size, 50))
    walk = np.ones((H, W), bool)
    # 2) whole objects outside the street, painted top to bottom
    pool = [(a, i, sl) for a in AREAS for (i, sl) in area(a)[2]]
    rnd.shuffle(pool)
    cover = np.zeros((H, W), bool)
    placed = []
    for a, i, sl in pool * 3:
        im, foot = cut(a, i, sl, rnd)
        w, h = im.size
        for _ in range(30):
            x = rnd.randrange(-w // 3, W - 2 * w // 3); y = rnd.randrange(-h // 3, H - h // 3)
            x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
            alpha = np.asarray(im.getchannel('A'))[y0 - y:y1 - y, x0 - x:x1 - x] > 40
            fp = foot[y0 - y:y1 - y, x0 - x:x1 - x]
            if (street[y0:y1, x0:x1] & fp).any() or (street[y0:y1, x0:x1] & alpha).sum() > 0.12 * alpha.sum():
                continue
            if (cover[y0:y1, x0:x1] & alpha).sum() > 0.45 * alpha.sum():
                continue
            cover[y0:y1, x0:x1] |= alpha
            placed.append((y + h, x, y, im, foot))
            break
        if (cover | street).mean() > 0.97:
            break
    for _, x, y, im, foot in sorted(placed, key=lambda t: t[0]):
        canvas.paste(im, (x, y), im)
        w, h = im.size
        x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
        walk[y0:y1, x0:x1] &= ~foot[y0 - y:y1 - y, x0 - x:x1 - x]
    return canvas.convert('RGB'), Image.fromarray((walk * 255).astype(np.uint8))


if __name__ == '__main__':
    out = sys.argv[1]
    a = sys.argv[2:]
    for kind, seed in zip(a[::2], a[1::2]):
        img, walk = build(kind, int(seed))
        img.save(f'{out}/kb_{kind}_{seed}.png')
        walk.save(f'{out}/kb_{kind}_{seed}_walk.png')
        print(kind, seed)
