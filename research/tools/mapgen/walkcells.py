"""Walkable cells for a generated map: the map's own mud, guided by the street the map was generated from.

The prior is the layout street mask (gen_batch.py) or the kitbash walk mask (kitbash.py), at art resolution. The
ground colour and texture are measured inside the prior; every cell that looks like that ground and lies near the
prior is walkable. Then holes and specks are cleaned and only the part connected to the main street is kept.

  walk(img, prior) -> bool array (rows, cols) on the 16x12 search-map grid

A hand-painted walk map (walkpaint.py, walk_painted/<AREA>.png) replaces this guess in areagen.layout().
"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

CW, CH = 16, 12


def _grid(h, w):
    return -(-h // CH), -(-w // CW)


def _cells(v, rows, cols):
    h, w = v.shape
    v = np.pad(v, ((0, rows * CH - h), (0, cols * CW - w)), mode='edge')
    return v.reshape(rows, CH, cols, CW).mean((1, 3))


def walk(img, prior, reach=5, block=(), debug=False):
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255
    pr = np.asarray(prior.convert('L').resize(img.size, Image.NEAREST)) > 127
    h, w = pr.shape
    rows, cols = _grid(h, w)
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    tex = ndi.gaussian_filter(np.hypot(ndi.sobel(lum, 1), ndi.sobel(lum, 0)), 3)
    core = ndi.binary_erosion(pr, iterations=12)
    if core.sum() < 1000:
        core = pr
    ref = np.median(a[core], 0)
    dc = np.linalg.norm(a - ref, axis=2)
    # thresholds from the street itself: most of the street must pass
    tc = np.percentile(dc[core], 80) * 1.2
    tt = np.percentile(tex[core], 80) * 1.25
    mx, mn = a.max(2), a.min(2)
    sat = ndi.gaussian_filter((mx - mn) / (mx + 1e-3), 2)
    ts = np.percentile(sat[core], 10) * 0.85  # walls and metal are greyer than the brown mud
    ground = (dc < tc) & (tex < tt) & (sat > ts)
    g = _cells(ndi.binary_opening(ground, iterations=2).astype(np.float32), rows, cols) > 0.75
    p = _cells(pr.astype(np.float32), rows, cols) > 0.5
    near = ndi.binary_dilation(p, iterations=reach)
    bmask = np.zeros_like(g)
    if block:
        from PIL import ImageDraw
        bm = Image.new('L', img.size, 0)
        for poly in block:
            ImageDraw.Draw(bm).polygon(poly, fill=255)
        bmask = _cells((np.asarray(bm) > 0).astype(np.float32), rows, cols) > 0.3
    w_ = g & near & ~bmask
    w_ = ndi.binary_closing(w_, iterations=2) & near & ~bmask
    w_ = ndi.binary_opening(w_, iterations=1)
    # fill small holes (a crate-sized blocker stays, a speck of dark mud does not)
    tcell = _cells(tex, rows, cols)  # smooth holes are lighter or darker mud, not objects
    holes = ndi.binary_fill_holes(w_) & ~w_
    lab, n = ndi.label(holes)
    if n:
        sizes = ndi.sum(holes, lab, range(1, n + 1))
        for i, s in enumerate(sizes, 1):
            if s < 10 or (s < 80 and np.median(tcell[lab == i]) < tt):
                w_[lab == i] = True
    w_ &= ~bmask
    # keep components that overlap the street core
    lab, n = ndi.label(w_)
    pc = _cells(core.astype(np.float32), rows, cols) > 0.5
    keep = [i for i in range(1, n + 1) if (pc & (lab == i)).sum() > 20]
    w_ = np.isin(lab, keep)
    if debug:
        return w_, g, p
    return w_


def overlay(img, cells):
    """Red tint on walkable cells, for checking."""
    m = Image.fromarray(cells.astype(np.uint8) * 255).resize((cells.shape[1] * CW, cells.shape[0] * CH), Image.NEAREST)
    m = np.asarray(m.crop((0, 0) + img.size)) > 0
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    a[m] = a[m] * 0.55 + np.array([140, 0, 0]) * 0.45
    return Image.fromarray(a.astype(np.uint8))
