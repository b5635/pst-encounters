"""Tests for the walk-map painter (walkpaint_core.py) and areagen's hand-painted override.

  python -I research/tools/mapgen/test_walkpaint.py

Uses temporary folders only: never the real walk_painted/ folder or E:.
"""
import os, shutil, sys, tempfile, traceback
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import walkpaint_core as core  # noqa: E402


def tmpdir():
    return tempfile.mkdtemp(prefix='walkpaint_test_')


def test_save_load_roundtrip():
    d = tmpdir()
    try:
        g = np.random.default_rng(1).random((80, 80)) > 0.5
        p = core.save_painted('AR9501', g, d)
        im = Image.open(p)
        assert im.mode == 'L' and im.size == (80, 80)
        assert set(np.unique(np.asarray(im))) <= {0, 255}
        assert np.array_equal(core.load_painted('AR9501', d), g)
        assert not os.path.exists(p + '.tmp')
        assert core.load_painted('AR9502', d) is None
    finally:
        shutil.rmtree(d)


def test_stamp_clips_at_edges():
    doc = core.WalkDoc('AR9501', np.zeros((80, 80), bool))
    assert doc.stamp(0, 0, 5, True) == (0, 3, 0, 3)
    assert doc.grid.sum() == 9
    assert doc.stamp(79, 79, 4, True) == (77, 80, 77, 80)
    assert doc.grid[77:, 77:].all() and doc.grid.sum() == 18
    assert doc.stamp(0, 0, 1, True) is None  # already walkable: nothing changes


def test_line_has_no_gaps():
    doc = core.WalkDoc('AR9501', np.zeros((80, 80), bool))
    doc.line(5, 5, 60, 30, 1, True)
    rs, cs = np.nonzero(doc.grid)
    assert doc.grid[5, 5] and doc.grid[60, 30]
    for r in range(5, 61):  # every row along the line has a painted cell next to the one in the row before
        assert doc.grid[r].any(), f'gap at row {r}'
    pts = sorted(zip(rs, cs))
    for (r0, c0), (r1, c1) in zip(pts, pts[1:]):
        assert abs(r1 - r0) <= 1 and abs(c1 - c0) <= 1, f'gap between {(r0, c0)} and {(r1, c1)}'


def test_fill_changes_only_connected_region():
    g = np.zeros((20, 20), bool)
    g[:, 10] = True  # a wall splits the map in two
    doc = core.WalkDoc('AR9501', g)
    assert doc.fill(5, 2, True)
    assert doc.grid[:, :10].all() and not doc.grid[:, 11:].any()
    assert len(doc.undo_stack) == 1
    assert not doc.fill(5, 2, True)  # same value: no change, no undo step
    assert len(doc.undo_stack) == 1


def test_undo_redo():
    g0 = np.zeros((80, 80), bool)
    doc = core.WalkDoc('AR9501', g0)
    states = [doc.grid.copy()]
    for i, (r, c, v) in enumerate([(10, 10, True), (40, 40, True), (10, 10, False)]):
        doc.begin_stroke()
        doc.line(r, c, r + 5, c + 8, 3, v)
        assert doc.end_stroke()
        states.append(doc.grid.copy())
    assert doc.dirty
    for want in reversed(states[:-1]):
        assert doc.undo() and np.array_equal(doc.grid, want)
    assert not doc.undo()
    for want in states[1:]:
        assert doc.redo() and np.array_equal(doc.grid, want)
    assert not doc.redo()
    doc.begin_stroke()
    assert not doc.end_stroke()  # an empty stroke adds no undo step
    assert len(doc.undo_stack) == 3


def test_revert_to_ai():
    ai = np.zeros((80, 80), bool)
    ai[20:60, :] = True
    doc = core.WalkDoc('AR9501', np.ones((80, 80), bool), ai)
    assert doc.revert_to_ai() and np.array_equal(doc.grid, ai)
    assert doc.undo() and doc.grid.all()


def test_exit_warnings():
    g = np.zeros((80, 80), bool)
    g[-1, 10:13] = True  # 3 cells on the south edge
    g[30:34, 0] = True  # 4 cells on the west edge
    w = core.exit_warnings(g, ['S', 'W'])
    assert len(w) == 1 and 'south' in w[0]
    g[-2, 13] = True  # inside the 3-cell band: now 4
    assert core.exit_warnings(g, ['S', 'W']) == []
    assert len(core.exit_warnings(g, ['N', 'E'])) == 2
    # the same count areagen.exits_for uses
    import areagen
    ex = dict(areagen.exits_for(g, 'west_south'))
    assert set(ex) == {'S', 'W'}
    g[-2, 13] = False
    assert set(dict(areagen.exits_for(g, 'west_south'))) == {'W'}


def test_painted_override():
    import areagen
    d = tmpdir()
    try:
        assert areagen.painted_walk('AR9501', (80, 80), d) is None
        g = np.zeros((80, 80), bool)
        g[30:50, :] = True
        core.save_painted('AR9501', g, d)
        assert np.array_equal(areagen.painted_walk('AR9501', (80, 80), d), g)
        core.grid_to_img(np.zeros((60, 80), bool)).save(os.path.join(d, 'AR9502.png'))
        try:
            areagen.painted_walk('AR9502', (80, 80), d)
            raise AssertionError('wrong size was accepted')
        except ValueError as e:
            assert 'AR9502.png' in str(e) and '80x60' in str(e) and '80x80' in str(e)
    finally:
        shutil.rmtree(d)


def test_layout_uses_painting():
    """layout() with a fake map and the painted folder pointed at a temp dir."""
    import areagen, walkcells
    d = tmpdir()
    old_painted, old_walk = areagen.PAINTED, walkcells.walk
    try:
        art = os.path.join(d, 'art.png')
        Image.new('RGB', (1280, 960), (90, 70, 50)).save(art)
        gen = np.zeros((80, 80), bool)
        gen[38:42, :] = True
        walkcells.walk = lambda img, prior, reach=5, block=(): gen.copy()  # the AI guess, without E: files
        areagen.PAINTED = d
        m = ('AR9599', 'G9', 'east_west', 9, art, art)
        ai = areagen.layout(m)[1]
        assert ai[38:42].all() and ai.sum() == gen.sum()
        painted = np.zeros((80, 80), bool)
        painted[10:70, 5:75] = True
        core.save_painted('AR9599', painted, d)
        assert np.array_equal(areagen.layout(m)[1], painted)
        assert np.array_equal(areagen.layout(m, use_painted=False)[1], ai)
    finally:
        areagen.PAINTED, walkcells.walk = old_painted, old_walk
        shutil.rmtree(d)


def test_load_ai_never_overwrites():
    d = tmpdir()
    try:
        a1 = np.zeros((80, 80), bool)
        a1[1, 1] = True
        a2 = np.ones((80, 80), bool)
        got = core.load_ai('AR9501', d, layout_fn=lambda a: a1, sr_fn=lambda a: a2)
        assert np.array_equal(got, a1)
        snap = os.path.join(d, '_ai', 'AR9501.png')
        assert os.path.exists(snap)
        got = core.load_ai('AR9501', d, layout_fn=lambda a: a2, sr_fn=lambda a: a2)
        assert np.array_equal(got, a1), 'snapshot was overwritten'

        def fail(a):
            raise OSError('no E: drive')
        # no layout, no painting: falls back to the mod's search map
        assert np.array_equal(core.load_ai('AR9502', d, layout_fn=fail, sr_fn=lambda a: a2), a2)
        # no layout and a painting exists: the search map may already be painted, so no AI original
        core.save_painted('AR9503', a1, d)
        assert core.load_ai('AR9503', d, layout_fn=fail, sr_fn=lambda a: a2) is None
        assert not os.path.exists(os.path.join(d, '_ai', 'AR9503.png'))
    finally:
        shutil.rmtree(d)


def test_trash_painted():
    d = tmpdir()
    try:
        assert core.trash_painted('AR9501', d) is None
        g = np.ones((80, 80), bool)
        core.save_painted('AR9501', g, d)
        dst = core.trash_painted('AR9501', d)
        assert dst and os.path.exists(dst) and not os.path.exists(core.painted_path('AR9501', d))
        assert np.array_equal(core.img_to_grid(Image.open(dst)), g)
        core.save_painted('AR9501', g, d)
        dst2 = core.trash_painted('AR9501', d)
        assert dst2 != dst and os.path.exists(dst) and os.path.exists(dst2)
    finally:
        shutil.rmtree(d)


def test_repo_maps():
    """The mod's search maps load as 80x80 grids and the painter finds all of them."""
    names = core.areas()
    assert names and all(n.startswith('AR95') for n in names), names
    for n in names:
        if os.path.exists(os.path.join(core.MOD_AREAS, f'{n}SR.BMP')):
            g = core.read_sr(n)
            assert g.shape == (80, 80) and 0 < g.sum() < g.size, n
        art, kind = core.map_info(n)
        assert os.path.exists(art), art


def test_areas_include_painted_and_snapshots():
    d, m = tmpdir(), tmpdir()
    try:
        open(os.path.join(m, 'AR9501SR.BMP'), 'wb').close()
        core.save_painted('AR9504', np.ones((80, 80), bool), d)
        os.makedirs(os.path.join(d, '_ai'))
        core.grid_to_img(np.ones((80, 80), bool)).save(os.path.join(d, '_ai', 'AR9508.png'))
        assert core.areas(m, d) == ['AR9501', 'AR9504', 'AR9508']
    finally:
        shutil.rmtree(d)
        shutil.rmtree(m)


def test_opt_out_keeps_area_names():
    """Opting a map out must not renumber the others, or paintings would land on the wrong map."""
    import mapset
    old = mapset._street
    mapset._street = lambda key, size=(1280, 960): 'street.png'  # the real one writes on E:
    try:
        every = mapset.maps(include_opted_out=True)
        used = mapset.maps()
        assert [m[0] for m in every] == [f'AR95{i:02d}' for i in range(1, len(every) + 1)]
        assert {m[0] for m in every} - {m[0] for m in used} == mapset.OPT_OUT
        assert all(m in every for m in used)
        assert {'AR9504', 'AR9508'} <= mapset.OPT_OUT
        assert core.opted_out('AR9504') and not core.opted_out('AR9501')
    finally:
        mapset._street = old


def test_apply_steps():
    steps = core.apply_steps('AR9501', python='py')
    assert [os.path.basename(s[-1]) for s in steps] == ['AR9501', 'modgen.py', 'pages.py', 'check.py']
    assert all(s[:3] == ['py', '-I', '-u'] for s in steps)
    assert os.path.basename(core.apply_steps(None, python='py')[0][-1]) == 'areagen.py'


if __name__ == '__main__':
    tests = [(k, v) for k, v in sorted(globals().items()) if k.startswith('test_') and callable(v)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f'ok    {name}')
        except Exception:
            failed += 1
            print(f'FAIL  {name}')
            traceback.print_exc()
    print(f'{len(tests) - failed} passed, {failed} failed')
    sys.exit(1 if failed else 0)
