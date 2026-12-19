"""Walkable-cell classifier for generated maps, trained on real PST Sigil areas.

Each real area gives (x1 art, SR.BMP search map) pairs at the search-map grid: one cell = 16x12 art pixels. Blocked
SR values are {0, 8, 10, 12, 13}; the rest are walkable (see kitbash.py). Features per cell: colour, texture and edge
statistics, plus the same features smoothed over 1, 3 and 8 cells for context.

  python -I walkmask.py train            fit on AR0200..AR0701 minus AR0300, report accuracy on AR0300, save model
  python -I walkmask.py predict IN.png OUT.png    walkable mask (cell grid, 255 = walkable) for one map
"""
import sys, os, pickle
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import ie  # noqa: E402

AREAS = ['AR0200', 'AR0300', 'AR0301', 'AR0400', 'AR0401', 'AR0500', 'AR0600', 'AR0700', 'AR0701']
TEST = 'AR0300'
BLOCKED = {0, 8, 10, 12, 13}
CW, CH = 16, 12
MODEL = 'E:/pst-mapgen/walkmask.pkl'


def features(img):
    """img: RGB uint8 HxW -> (rows, cols, F) cell features."""
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255
    rows, cols = -(-a.shape[0] // CH), -(-a.shape[1] // CW)
    a = np.pad(a, ((0, rows * CH - a.shape[0]), (0, cols * CW - a.shape[1]), (0, 0)), mode='edge')
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    mx, mn = a.max(2), a.min(2)
    sat = (mx - mn) / (mx + 1e-3)
    gx, gy = ndi.sobel(lum, 1), ndi.sobel(lum, 0)
    grad = np.hypot(gx, gy)
    lap = np.abs(ndi.laplace(ndi.gaussian_filter(lum, 1)))
    chans = [a[..., 0], a[..., 1], a[..., 2], lum, sat, grad, lap, np.abs(gx) - np.abs(gy)]

    def cell(v, f):
        return f(v.reshape(rows, CH, cols, CW), axis=(1, 3))
    base = [cell(c, np.mean) for c in chans] + [cell(lum, np.std), cell(grad, np.std), cell(lum, np.min),
                                                cell(lum, np.max)]
    base = np.stack(base, -1)
    out = [base]
    for s in (1, 3, 8):
        out.append(ndi.gaussian_filter(base, (s, s, 0)))
    # the same features relative to this map's own median cell: generated maps are lit and coloured a little
    # differently from the real ones, and the ground is the most common surface in both
    out.append(base - np.median(base.reshape(-1, base.shape[-1]), 0))
    return np.concatenate(out, -1)


def labels(area, shape):
    g = ie.Game('pstee_clean')
    import io
    sr = np.asarray(Image.open(io.BytesIO(g.read(area + 'SR', 'BMP'))))
    sr = sr[:shape[0], :shape[1]]
    return ~np.isin(sr, list(BLOCKED))


def data(area):
    f = features(Image.open(f'D:/hires/work/{area}/{area}-x1.png'))
    y = labels(area, f.shape[:2])
    f = f[:y.shape[0], :y.shape[1]]
    keep = f[..., 3] > 0.03  # mean luminance: drop the black void outside the playfield
    return f[keep], y[keep]


def train():
    from sklearn.ensemble import HistGradientBoostingClassifier
    X, Y = [], []
    for a in AREAS:
        if a == TEST:
            continue
        x, y = data(a)
        X.append(x); Y.append(y)
    X, Y = np.concatenate(X), np.concatenate(Y)
    m = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.08, max_leaf_nodes=63)
    m.fit(X, Y)
    xt, yt = data(TEST)
    p = m.predict(xt)
    print(f'train cells {len(Y)}, walkable {Y.mean():.2f}; {TEST}: accuracy {(p == yt).mean():.3f}, '
          f'walkable recall {(p & yt).sum() / yt.sum():.3f}, precision {(p & yt).sum() / max(p.sum(), 1):.3f}')
    # refit on everything for use
    x, y = data(TEST)
    m.fit(np.concatenate([X, x]), np.concatenate([Y, y]))
    pickle.dump(m, open(MODEL, 'wb'))


def predict(img, model=None):
    """-> bool (rows, cols) walkable, before clean-up."""
    m = model or pickle.load(open(MODEL, 'rb'))
    f = features(img)
    p = m.predict_proba(f.reshape(-1, f.shape[-1]))[:, 1].reshape(f.shape[:2])
    return p


if __name__ == '__main__':
    if sys.argv[1] == 'train':
        train()
    else:
        p = predict(Image.open(sys.argv[2]))
        Image.fromarray((p * 255).astype(np.uint8)).save(sys.argv[3])
