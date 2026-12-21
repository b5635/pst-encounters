"""x4 HD sprites (.HDS) for the creatures the Planescape Torment Encounters mod ports from BG2:EE, made with PST:EE Forever's own
pipeline (D:/pst-ee-forever/tools/hires/sprites.py, imported read-only) on our ComfyUI (port 8199).

Forever's script reads BAMs from the game and writes to the live install. This wrapper points it at the mod's
loose port BAMs (mod/pst_encounters/ports) and at our own folders:

  work   E:/pst-mapgen/hd_sprites/work/<BAM>_<clip>.npz    upscaled clips (resumable)
  out    E:/pst-mapgen/hd_sprites/out/<BAM>.HDS            what Forever's hires module draws

  python -I hd_sprites.py status            clips done / to do
  python -I hd_sprites.py up [--only RE]    upscale every port BAM that has no clips yet (hours of GPU)
  python -I hd_sprites.py stitch            upscale the split creatures (golem, otyugh) frame by whole frame
  python -I hd_sprites.py build [--force]   clips -> .HDS (split creatures from the stitched clips)
  python -I hd_sprites.py farm [--servers URL,..]   stitch + up together, shared over several ComfyUI servers
                                            (this PC and the helper PCs of PST:EE Forever, one thread each)

Every BAM in the ports folder is upscaled; hd_pack.py later keeps only the ones the mod's creatures use.
"""
import argparse, os, re, sys, time

import numpy as np

FOREVER = 'D:/pst-ee-forever/tools/hires'
PORTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'mod', 'pst_encounters', 'ports')
PORTS = os.path.normpath(PORTS)
ROOT = 'E:/pst-mapgen/hd_sprites'
SERVER = 'http://127.0.0.1:8199'

sys.path.insert(0, FOREVER)
import sprites as SP  # noqa: E402  (Forever's; it puts tools/hires and tools/sprite_depth on the path)
import upscale as U  # noqa: E402
import sprite_depth as S  # noqa: E402

SP.WORK = os.path.join(ROOT, 'work')
SP.TMP = os.path.join(ROOT, 'tmp')
SP.OUT = os.path.join(ROOT, 'out')

_game_load = S.load_bam


_moved = None


def moved_shadows():
    """{BAM: entry} for port BAMs whose shadow ports.py moved off palette entry 1 (lib/bamshadow.tsv)."""
    global _moved
    if _moved is None:
        p = os.path.join(os.path.dirname(PORTS), 'lib', 'bamshadow.tsv')
        rows = [l.split('\t') for l in open(p).read().splitlines() if l and l[0] != '#'] if os.path.exists(p) else []
        _moved = {r[0].upper(): int(r[1]) for r in rows}
    return _moved


def load_bam(name):
    """A port BAM from the mod folder, else the game's. A moved shadow goes back to entry 1, so Forever's tools
    leave it out of the upscale as they do for PST's own creatures."""
    p = os.path.join(PORTS, name.upper() + '.BAM')
    if not os.path.exists(p):
        return _game_load(name)
    raw = open(p, 'rb').read()
    bam = S.decode_bam(raw)
    if name.upper() in moved_shadows():
        S.normalise_shadow(bam, moved_shadows()[name.upper()], 0)
    return bam, raw


S.load_bam = load_bam


def names(only=''):
    out = sorted(f[:-4].upper() for f in os.listdir(PORTS) if f.upper().endswith('.BAM'))
    return [n for n in out if not only or re.search(only, n, re.I)]


def todo(only=''):
    jobs = []
    split = {n for f in families().values() for n in f}
    for n in names(only):
        if n in split:
            continue
        for c, px in SP.jobs(n):
            if not os.path.exists(SP.clip_file(n, c)):
                jobs.append((n, c, px))
    return jobs


def status(a):
    tot = sum(len(SP.jobs(n)) for n in names(a.only))
    left = todo(a.only)
    print(f'{len(names(a.only))} BAMs, {tot} clips, {tot - len(left)} done, {len(left)} to do')


def up(a):
    comfy = U.Comfy(SERVER)
    left = todo(a.only)
    t0 = time.time()
    for k, (n, c, px) in enumerate(left, 1):
        t = time.time()
        what = SP.make(comfy, n, c)
        el = time.time() - t0
        print(f'[{k}/{len(left)}] {n} clip {c}: {what}, {time.time() - t:.0f} s '
              f'(eta {el / k * (len(left) - k) / 60:.0f} min)', flush=True)


POOL_INIT = None  # set by a caller that patches this module (launch.py --all): run again in every build worker


def _free_ram_gb():
    if os.name != 'nt':
        return 0
    import ctypes

    class MS(ctypes.Structure):
        _fields_ = [('len', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [(k, ctypes.c_ulonglong) for k in
                    ('total', 'avail', 'ptotal', 'pavail', 'vtotal', 'vavail', 'xavail')]
    m = MS()
    m.len = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.avail / 2 ** 30


def build_workers():
    """BUILD_CPU_PCT (default 60) of the CPU's threads, and no more than one per 1.5 GB of free memory."""
    n = max(1, int((os.cpu_count() or 2) * float(os.environ.get('BUILD_CPU_PCT') or 60) / 100))
    ram = _free_ram_gb()
    return max(1, min(n, int(ram / 1.5))) if ram else n


def _worker_init(hook):
    if os.name == 'nt':  # below normal priority: the PC stays usable while the build runs
        import ctypes
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
        k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)
    if hook:
        hook()


def _st_job(base, force):
    return base, st_build(base, force)


def build(a):
    from concurrent.futures import ProcessPoolExecutor, as_completed
    os.makedirs(SP.OUT, exist_ok=True)
    made = missing = bad = 0
    fams = families()
    split = {n for f in fams.values() for n in f}
    n = build_workers()
    print(f'build: {n} worker processes', flush=True)
    with ProcessPoolExecutor(n, initializer=_worker_init, initargs=(POOL_INIT,)) as ex:
        fs = [ex.submit(_st_job, b, a.force) for b in fams if not a.only or re.search(a.only, b, re.I)]  # biggest first
        fs += [ex.submit(SP.build_one, (b, os.path.join(SP.OUT, b + '.HDS'), a.force)) for b in names(a.only) if b not in split]
        for f in as_completed(fs):
            try:
                name, msg = f.result()
            except Exception as e:  # noqa: BLE001  one bad BAM does not stop the others
                bad += 1
                print(f'FAILED {e!r}', flush=True)
                continue
            if msg == 'missing' or msg.endswith('not upscaled yet'):
                missing += 1
                print(name, 'not upscaled yet', flush=True)
            elif msg:
                made += 1
                print(msg, flush=True)
    print(f'build: {made} written, {missing} not upscaled yet, {bad} failed, to {SP.OUT}')


# ---------------------------------------------------------------- split creatures (split_bams=1)
# BG2 stores big monsters (golem MGLC, otyugh MOTY) as a base BAM plus pieces (MGLCG1 + MGLCG11..15): the engine draws
# every piece of a frame at the same feet, so together they make the creature, and pieces overlap along their edges.
# Upscaled piece by piece, the cut edges get their own soft outline and show as dark notches where pieces meet.
# So: each frame is put back together from its pieces at x1, upscaled once, and cut up again. Every HD texel goes to
# the pieces that own the x1 pixel nearest to it, so shared edges match exactly and the outline is the whole creature's.

STITCH = os.path.join(ROOT, 'work_stitched')


def families():
    """{base BAM: [base, pieces...]} for the split creatures in the ports folder."""
    split = set()
    for ini in os.listdir(PORTS):
        if ini.upper().endswith('.INI'):
            t = open(os.path.join(PORTS, ini), encoding='latin-1').read()
            m = re.search(r'^resref=(\w+)', t, re.M)
            if m and re.search(r'^split_bams=1', t, re.M):
                split.add(m.group(1).upper())
    all_ = names()
    out = {}
    for n in all_:
        if n[:4] in split and re.fullmatch(r'\w{4}G\d', n):
            out[n] = [n] + [x for x in all_ if x.startswith(n) and len(x) == len(n) + 1]
    return out


def stitched(base):
    """The family's composite frames as one BAM-like object, and for each composite its parts [(BAM, entry)]."""
    fam = families()[base]
    bams = {n: load_bam(n)[0] for n in fam}
    ref = bams[base]
    comps, parts, key_of, cycles, lookup = [], [], {}, [], []
    for c in range(len(ref.cycles)):
        first = len(lookup)
        for k in range(ref.cycles[c][0]):
            pk = []
            for n in fam:
                b = bams[n]
                if c >= len(b.cycles) or k >= b.cycles[c][0]:
                    continue
                i = b.cycle_frames(c)[k]
                if 0 <= i < len(b.frames) and b.frames[i].w * b.frames[i].h > 4:
                    pk.append((n, i))
            key = tuple(pk)
            if not pk:
                continue
            if key not in key_of:
                fr = [bams[n].frames[i] for n, i in pk]
                x0, y0 = min(-f.cx for f in fr), min(-f.cy for f in fr)
                x1, y1 = max(f.w - f.cx for f in fr), max(f.h - f.cy for f in fr)
                idx = np.zeros((y1 - y0, x1 - x0), np.uint8)
                for f in fr:  # every non-transparent pixel; overlaps hold the same pixels
                    sub = idx[-f.cy - y0:-f.cy - y0 + f.h, -f.cx - x0:-f.cx - x0 + f.w]
                    np.copyto(sub, f.idx, where=f.idx != 0)
                key_of[key] = len(comps)
                comps.append(S.Frame(x1 - x0, y1 - y0, -x0, -y0, idx))
                parts.append(pk)
            lookup.append(key_of[key])
        cycles.append((len(lookup) - first, first))
    return S.Bam(comps, cycles, lookup, ref.palette), parts, bams


def st_file(base, c): return os.path.join(STITCH, f'{base}_{c:02d}.npz')


def st_up(a):
    comfy = U.Comfy(SERVER)
    for base in families():
        if a.only and not re.search(a.only, base, re.I):
            continue
        cb, _, _ = stitched(base)
        cl = SP.clips(cb, SP.clip_cap(SP.cell_of(cb)))
        print(f'{base}: {len(cb.frames)} stitched frames, {len(cl)} clips', flush=True)
        for c, fr in enumerate(cl):
            fn = st_file(base, c)
            if os.path.exists(fn):
                continue
            t = time.time()
            cell = SP.cell_of(cb, [i for i, _ in fr])
            up = SP.infer_each(comfy, f'st_{base}_{c:02d}', [SP.frame_cell(cb, i, cell) for i, _ in fr])
            SP.save_clip(fn, up, fr, cell)
            print(f'  {base} clip {c}/{len(cl)}: {len(fr)} frames of {cell[0]}x{cell[1]}, {time.time() - t:.0f} s', flush=True)


def st_build(base, force=False):
    """Cut the stitched upscale back into the base and piece .HDS files ('' when they are newer than the clips)."""
    from scipy import ndimage as ndi
    cb, parts, bams = stitched(base)
    files = [st_file(base, c) for c in range(len(SP.clips(cb, SP.clip_cap(SP.cell_of(cb)))))]
    if not all(os.path.exists(f) for f in files):
        return f'{base}: not upscaled yet'
    outs = [os.path.join(SP.OUT, n + '.HDS') for n in bams]
    if not force and all(os.path.exists(o) for o in outs) and \
            min(map(os.path.getmtime, outs)) >= max(map(os.path.getmtime, files)):
        return ''
    where = {}  # composite frame -> (clip file, row); clips are read one at a time when a frame needs them
    for fn in files:
        with np.load(fn) as z:
            for j, i in enumerate(z['frame']):
                where[int(i)] = fn, j
    clip = {}

    def hd_of(i):
        fn, j = where[i]
        if fn not in clip:
            clip.clear()
            with np.load(fn) as z:
                clip[fn] = z['rgb'], tuple(int(v) for v in z['cell'])
        rgb, cell = clip[fn]
        return rgb[j], cell
    M, K = SP.MARGIN, SP.SCALE
    pal, reg = SP.guide_palette(cb), SP.used_regions(cb)
    out = {n: [None] * len(b.frames) for n, b in bams.items()}
    for j, pk in enumerate(parts):
        if j not in where or all(out[n][i] is not None for n, i in pk):
            continue
        F = cb.frames[j]
        rgba = SP.hd_frame(F, *hd_of(j), pal, reg)[0]  # (F.h + 2M) * K x (F.w + 2M) * K
        # which pieces own each x1 pixel of the composite (with margin): the owners of the nearest body pixel
        h, w = F.h + 2 * M, F.w + 2 * M
        own = np.zeros((len(pk), h, w), bool)
        for q, (n, i) in enumerate(pk):
            f = bams[n].frames[i]
            y, x = F.cy - f.cy + M, F.cx - f.cx + M
            own[q, y:y + f.h, x:x + f.w] = SP.body(f.idx)
        union = own.any(0)
        if union.any():
            _, (iy, ix) = ndi.distance_transform_edt(~union, return_indices=True)
            own = own[:, iy, ix]
        for q, (n, i) in enumerate(pk):
            if out[n][i] is not None:
                continue
            f = bams[n].frames[i]
            y, x = (F.cy - f.cy) * K, (F.cx - f.cx) * K
            cut = rgba[y:y + (f.h + 2 * M) * K, x:x + (f.w + 2 * M) * K].copy()
            m = np.repeat(np.repeat(own[q], K, 0), K, 1)[y:y + cut.shape[0], x:x + cut.shape[1]]
            cut[..., 3] = np.where(m, cut[..., 3], 0)
            out[n][i] = (cut, SP.low_pass(cut), None)
    msgs = []
    for n, b in bams.items():
        raw = load_bam(n)[1]  # the ports file, or the game's BAM for a sprite the mod doesn't port
        size = SP.write_hds(os.path.join(SP.OUT, n + '.HDS'), b, raw, out[n], False)
        msgs.append(f'{n} {sum(x is not None for x in out[n])}/{len(b.frames)} {size / 1048576:.1f} MB')
    return ', '.join(msgs)


CAP = {'192.168.1.168': 900_000}  # x1 pixels a clip on the 8 GB card (Forever's farm.py SERVERS)
FARM = 'http://127.0.0.1:8199,http://192.168.1.17:8188,http://192.168.1.168:8188'


def farm(a):
    """Every clip still to do (stitched golem/otyugh frames and plain BAM clips) in one queue; one worker thread per
    server takes the next clip. A clip that fails goes back in the queue and its server stops."""
    import queue, threading
    jobs = queue.Queue()
    for base in families():
        if a.only and not re.search(a.only, base, re.I):
            continue
        cb, _, _ = stitched(base)
        for c, fr in enumerate(SP.clips(cb, SP.clip_cap(SP.cell_of(cb)))):
            if not os.path.exists(st_file(base, c)):
                cell = SP.cell_of(cb, [i for i, _ in fr])
                jobs.put(('st', base, c, cb, fr, len(fr) * cell[0] * cell[1]))
    for n, c, px in todo(a.only):
        jobs.put(('up', n, c, None, None, px))
    total, lock, t0 = jobs.qsize(), threading.Lock(), time.time()
    done = [0]
    print(f'farm: {total} clips over {len(a.servers.split(","))} servers', flush=True)

    def work(server):
        comfy = U.Comfy(server)
        cap, skipped, fails = CAP.get(server.split('//')[1].split(':')[0], 1 << 40), 0, 0
        U.wait_for(comfy, lambda m: print(m, flush=True))  # a sleeping ComfyUI takes a few minutes to boot
        while True:
            try:
                kind, n, c, cb, fr, px = jobs.get_nowait()
            except queue.Empty:
                return
            if px > cap:  # too big for this card: leave it to the others
                jobs.put((kind, n, c, cb, fr, px))
                skipped += 1
                if skipped > jobs.qsize() + 1:
                    return
                time.sleep(0.2)
                continue
            skipped = 0
            if os.path.exists(st_file(n, c) if kind == 'st' else SP.clip_file(n, c)):
                continue
            t = time.time()
            try:
                if kind == 'st':
                    cell = SP.cell_of(cb, [i for i, _ in fr])
                    up = SP.infer_each(comfy, f'st_{n}_{c:02d}', [SP.frame_cell(cb, i, cell) for i, _ in fr])
                    SP.save_clip(st_file(n, c), up, fr, cell)
                else:
                    SP.make(comfy, n, c)
            except Exception as e:  # noqa: BLE001  the clip goes back; a helper's ComfyUI may still be starting
                jobs.put((kind, n, c, cb, fr, px))
                if U.lost_server(e):  # off, asleep or restarting: wait for it instead of counting a failure
                    with lock:
                        print(f'{server}: {n} clip {c} FAILED (server went away), waiting for it', flush=True)
                    U.wait_for(comfy, lambda m: print(m, flush=True))
                    continue
                fails += 1
                with lock:
                    print(f'{server}: {n} clip {c} FAILED ({str(e)[:120]}), try {fails} of 6', flush=True)
                if fails >= 6:
                    return
                time.sleep(60)
                continue
            fails = 0
            with lock:
                done[0] += 1
                el = time.time() - t0
                print(f'[{done[0]}/{total}] {n} clip {c} on {server.split("//")[1]}: {time.time() - t:.0f} s '
                      f'(eta {el / done[0] * (total - done[0]) / 60:.0f} min)', flush=True)

    ts = [threading.Thread(target=work, args=(s_,)) for s_ in a.servers.split(',')]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print(f'farm: {jobs.qsize()} clips left', flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['status', 'up', 'build', 'stitch', 'farm'])
    ap.add_argument('--servers', default=FARM)
    ap.add_argument('--only', default='')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    {'status': status, 'up': up, 'build': build, 'stitch': st_up, 'farm': farm}[a.cmd](a)
