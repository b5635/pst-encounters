"""Make a night version of a map image: dark blue-violet grade plus warm light pools.

Infinity Engine night areas are re-lit copies of the day art, so this keeps the painting and only
changes the light. Lights go on building fronts that face walkable ground (from the walk mask), or at
random spots if no mask is given.

Usage: python -I night.py IN.png [WALK.png] OUT.png [SEED]
"""
import sys, random
import numpy as np
from PIL import Image
from scipy import ndimage


def lights_from_walk(walk, rnd, n):
    """Points just south of blocked areas (doorways, building fronts) on walkable ground."""
    blocked = ~walk
    front = walk & ndimage.binary_dilation(blocked, structure=np.ones((9, 3), bool), iterations=2)
    ys, xs = np.nonzero(front)
    if len(xs) == 0:
        return []
    pts = []
    for _ in range(n * 40):
        k = rnd.randrange(len(xs))
        p = (xs[k], ys[k])
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 230 ** 2 for q in pts):
            pts.append(p)
        if len(pts) >= n:
            break
    return pts


def night(img, walk=None, seed=1, n=6):
    rnd = random.Random(seed)
    a = np.asarray(img.convert('RGB'), np.float32) / 255
    H, W, _ = a.shape
    lum = a @ np.array([0.3, 0.59, 0.11], np.float32)
    grey = lum[..., None].repeat(3, 2)
    dark = (0.45 * a + 0.55 * grey) * np.array([0.42, 0.45, 0.62], np.float32)   # blue-violet moonlight
    if walk is not None:
        pts = lights_from_walk(np.asarray(walk.convert('L')) > 127, rnd, n)
    else:
        pts = [(rnd.randrange(W), rnd.randrange(H)) for _ in range(n)]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    glow = np.zeros((H, W), np.float32)
    for x, y in pts:
        r = rnd.uniform(110, 170)
        d2 = ((xx - x) ** 2 + ((yy - y) * 1.35) ** 2) / r ** 2     # flattened pool on the ground
        glow += np.exp(-d2 * 2.2) * rnd.uniform(0.8, 1.1)
        glow += np.exp(-d2 * 40) * 1.5                             # hot core: the lamp itself
    glow = np.clip(glow, 0, 1.6)[..., None]
    warm = a * np.array([1.25, 0.88, 0.55], np.float32) * 1.15
    out = dark * (1 - np.clip(glow, 0, 1)) + warm * np.clip(glow, 0, 1)
    out += np.clip(glow - 1, 0, 1) * np.array([0.55, 0.32, 0.08], np.float32)
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) >= 3 and args[1].endswith('.png') and args[2].endswith('.png'):
        src, wk, dst = args[:3]; seed = int(args[3]) if len(args) > 3 else 1
        night(Image.open(src), Image.open(wk), seed).save(dst)
    else:
        src, dst = args[:2]; seed = int(args[2]) if len(args) > 2 else 1
        night(Image.open(src), None, seed).save(dst)
