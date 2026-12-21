"""Hand-painted walk maps: the data side of walkpaint.py (no tkinter here, so it can be tested on its own).

A walk map is the search-map grid of one area: one cell = 16 x 12 art pixels (walkcells.py), 80 x 80 cells for the
1280 x 960 ambush maps. Files, all in research/tools/mapgen/walk_painted/:

  <AREA>.png          the owner's painting: mode L, one pixel per cell, 255 = walkable, 0 = blocked.
                      areagen.layout() uses it in place of the generated walk map when it exists.
  _ai/<AREA>.png      a snapshot of the generated (AI) walk map in the same format, written once and never
                      overwritten, so the original can always be restored.
  _trash/             paintings removed with "Delete my painting" (moved here, never deleted).
"""
import datetime, glob, json, os, shutil, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PAINTED = os.path.join(HERE, 'walk_painted')
MOD_AREAS = os.path.join(ROOT, 'mod', 'pst_encounters', 'areas')
DOCS_IMG = os.path.join(ROOT, 'docs', 'pst_encounters', 'img')
BUILD = 'E:/pst-mapgen/mod_build'
CW, CH = 16, 12
D = 3  # exit band depth in cells, as in areagen.exits_for
MIN_EXIT = 4  # areagen.exits_for skips an exit with fewer walkable cells than this along its edge
# copy of areagen.EXITS, used only when areagen cannot be imported
EXITS = {'south_open': ['S'], 'east_west': ['W', 'E'], 'west_south': ['W', 'S'], 'diagonal': ['W', 'S', 'N', 'E']}
SIDE = {'N': 'north', 'S': 'south', 'W': 'west', 'E': 'east'}


# ---------------------------------------------------------------- files
def areas(mod_areas=MOD_AREAS, folder=PAINTED):
    """Area names to paint (AR9501, ...): the mod's search maps (mod/pst_encounters/areas/<AREA>SR.BMP) plus any map
    with a painting or an AI snapshot, so a map opted out of the mod (mapset.OPT_OUT) can still be painted."""
    names = {os.path.basename(p)[:-6].upper() for p in glob.glob(os.path.join(mod_areas, 'AR95??SR.BMP'))}
    for pat in ('AR95??.png', os.path.join('_ai', 'AR95??.png')):
        names |= {os.path.basename(p)[:-4].upper() for p in glob.glob(os.path.join(folder, pat))}
    return sorted(names)


def opted_out(area):
    """True if the map is left out of the mod for now (mapset.OPT_OUT)."""
    try:
        sys.path.insert(0, HERE)
        import mapset
        return area in mapset.OPT_OUT
    except Exception:
        return False


def apply_steps(area=None, python=None):
    """The commands that put paintings into the mod, as walkpaint_apply.bat runs them: rebuild the area (every map
    in the mod when area is None), copy the mod files, remake the pages, check the library. Run from the repo root."""
    py = python or sys.executable
    build = [py, '-I', '-u', os.path.join(HERE, 'areagen.py')] + ([area] if area else [])
    return [build,
            [py, '-I', '-u', os.path.join(HERE, 'modgen.py')],
            [py, '-I', '-u', os.path.join(HERE, 'pages.py')],
            [py, '-I', '-u', os.path.join(ROOT, 'research', 'tools', 'check.py')]]


def grid_to_img(grid):
    return Image.fromarray(np.where(grid, 255, 0).astype(np.uint8), 'L')


def img_to_grid(im):
    return np.asarray(im.convert('L')) > 127


def read_sr(area, mod_areas=MOD_AREAS):
    """The search map in the mod: bool (rows, cols), True where the SR value is not 0."""
    return np.asarray(Image.open(os.path.join(mod_areas, f'{area}SR.BMP'))) != 0


def painted_path(area, folder=PAINTED):
    return os.path.join(folder, f'{area}.png')


def load_painted(area, folder=PAINTED):
    p = painted_path(area, folder)
    return img_to_grid(Image.open(p)) if os.path.exists(p) else None


def _save_atomic(grid, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    grid_to_img(grid).save(tmp, format='PNG')
    os.replace(tmp, path)


def save_painted(area, grid, folder=PAINTED):
    """Write the painting (temp file, then rename, so a crash never leaves half a file)."""
    p = painted_path(area, folder)
    _save_atomic(grid, p)
    return p


def trash_painted(area, folder=PAINTED):
    """Move the painting to _trash/<AREA>_<time>.png; returns the new path, or None if there was no painting."""
    p = painted_path(area, folder)
    if not os.path.exists(p):
        return None
    t = os.path.join(folder, '_trash')
    os.makedirs(t, exist_ok=True)
    dst = os.path.join(t, f'{area}_{datetime.datetime.now():%Y%m%d-%H%M%S}.png')
    n = 1
    while os.path.exists(dst):
        dst = os.path.join(t, f'{area}_{datetime.datetime.now():%Y%m%d-%H%M%S}_{n}.png')
        n += 1
    shutil.move(p, dst)
    return dst


def _mapset_entry(area):
    sys.path.insert(0, HERE)
    import mapset
    for m in mapset.maps(include_opted_out=True):
        if m[0] == area:
            return m
    raise KeyError(area)


def generated_walk(area):
    """The AI walk map as areagen builds it, ignoring any painting. Needs the art and priors on E:."""
    sys.path.insert(0, HERE)
    import areagen
    return areagen.layout(_mapset_entry(area), use_painted=False)[1]


def load_ai(area, folder=PAINTED, layout_fn=generated_walk, sr_fn=read_sr):
    """The AI original: the _ai snapshot if there is one, else make it once from areagen.layout (or, when that
    cannot run and the map has no painting yet, from the mod's search map). None if neither source can be used."""
    snap = os.path.join(folder, '_ai', f'{area}.png')
    if os.path.exists(snap):
        return img_to_grid(Image.open(snap))
    grid = None
    try:
        grid = np.asarray(layout_fn(area), bool)
    except Exception:
        if not os.path.exists(painted_path(area, folder)):
            try:
                grid = np.asarray(sr_fn(area), bool)
            except Exception:
                grid = None
    if grid is None:
        return None
    if not os.path.exists(snap):  # never overwrite an existing snapshot
        _save_atomic(grid, snap)
    return grid


def map_info(area, docs_img=DOCS_IMG, build=BUILD):
    """(art path, kind or None). Art: mapset's art on E: if it exists, else docs/pst_encounters/img/<area>.jpg."""
    art, kind = None, None
    try:
        m = _mapset_entry(area)
        kind = m[2]
        if os.path.exists(m[4]):
            art = m[4]
    except Exception:
        pass
    if art is None:
        art = os.path.join(docs_img, f'{area.lower()}.jpg')
    if kind is None:
        j = os.path.join(build, area, f'{area}.json')
        try:
            kind = json.load(open(j)).get('kind')
        except Exception:
            kind = None
    return art, kind


def exits_for_kind(kind):
    try:
        sys.path.insert(0, HERE)
        import areagen
        return areagen.EXITS.get(kind, [])
    except Exception:
        return EXITS.get(kind, [])


def exit_cells(grid, side):
    """Walkable cells along one edge, counted like areagen.exits_for (any walkable cell in the 3-cell band)."""
    if side == 'S':
        return int(grid[-D:].any(0).sum())
    if side == 'N':
        return int(grid[:D].any(0).sum())
    if side == 'W':
        return int(grid[:, :D].any(1).sum())
    return int(grid[:, -D:].any(1).sum())


def exit_warnings(grid, sides):
    out = []
    for s in sides:
        n = exit_cells(grid, s)
        if n < MIN_EXIT:
            out.append(f'The {SIDE[s]} exit has only {n} walkable cells along the edge (it needs {MIN_EXIT}), '
                       f'so the game will get no {SIDE[s]} exit.')
    return out


# ---------------------------------------------------------------- the painting
class WalkDoc:
    """One map being painted: the grid, the AI original, undo/redo (one step per stroke) and a dirty flag."""
    UNDO = 100

    def __init__(self, area, grid, ai=None, source='ai'):
        self.area = area
        self.grid = np.array(grid, bool)
        self.ai = None if ai is None else np.array(ai, bool)
        self.source = source  # 'painted' (loaded from a saved painting) or 'ai'
        self.undo_stack, self.redo_stack = [], []
        self.dirty = False
        self._before = None

    @property
    def shape(self):
        return self.grid.shape

    def begin_stroke(self):
        self._before = self.grid.copy()

    def end_stroke(self):
        """Close a stroke: it becomes one undo step if it changed anything."""
        b, self._before = self._before, None
        if b is not None and not np.array_equal(b, self.grid):
            self.undo_stack.append(b)
            del self.undo_stack[:-self.UNDO]
            self.redo_stack.clear()
            self.dirty = True
            return True
        return False

    def stamp(self, row, col, size, value):
        """Square brush of size x size cells centred on (row, col), clipped to the grid. Returns the changed
        box (r0, r1, c0, c1) or None."""
        rows, cols = self.shape
        h = size // 2
        r0, c0 = max(row - h, 0), max(col - h, 0)
        r1, c1 = min(row - h + size, rows), min(col - h + size, cols)
        if r0 >= r1 or c0 >= c1:
            return None
        part = self.grid[r0:r1, c0:c1]
        if (part == value).all():
            return None
        part[:] = value
        return r0, r1, c0, c1

    def line(self, r0, c0, r1, c1, size, value):
        """Stamp along a straight line (every cell of a Bresenham line), so a fast drag leaves no gaps.
        Returns the changed box or None."""
        box = None
        dr, dc = abs(r1 - r0), abs(c1 - c0)
        sr, sc = (1 if r1 >= r0 else -1), (1 if c1 >= c0 else -1)
        err = dc - dr
        r, c = r0, c0
        while True:
            b = self.stamp(r, c, size, value)
            if b:
                box = b if box is None else (min(box[0], b[0]), max(box[1], b[1]), min(box[2], b[2]), max(box[3], b[3]))
            if r == r1 and c == c1:
                break
            e2 = 2 * err
            if e2 > -dr:
                err -= dr
                c += sc
            if e2 < dc:
                err += dc
                r += sr
        return box

    def fill(self, row, col, value):
        """Flood fill (4-connected) the region around (row, col) that has the same value. One undo step."""
        from scipy import ndimage as ndi
        rows, cols = self.shape
        if not (0 <= row < rows and 0 <= col < cols) or self.grid[row, col] == value:
            return False
        self.begin_stroke()
        lab, _ = ndi.label(self.grid == self.grid[row, col])  # default structure is 4-connected
        self.grid[lab == lab[row, col]] = value
        return self.end_stroke()

    def set_grid(self, grid):
        """Replace the whole painting (e.g. with the AI original) as one undo step."""
        self.begin_stroke()
        self.grid[:] = np.asarray(grid, bool)
        return self.end_stroke()

    def revert_to_ai(self):
        return self.ai is not None and self.set_grid(self.ai)

    def undo(self):
        if not self.undo_stack:
            return False
        self.redo_stack.append(self.grid.copy())
        self.grid = self.undo_stack.pop()
        self.dirty = True
        return True

    def redo(self):
        if not self.redo_stack:
            return False
        self.undo_stack.append(self.grid.copy())
        self.grid = self.redo_stack.pop()
        self.dirty = True
        return True

    def exit_warnings(self, kind):
        return exit_warnings(self.grid, exits_for_kind(kind)) if kind else []
