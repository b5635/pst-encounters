"""Gallery stills out of a finished Short, for the mod's Nexus page.
    python -I research/tools/showcase/stills.py NAME [--out DIR]

NAME is a Short of make_natural.SHORTS (mausoleum, hive, ...). For every segment of the
finished video it pulls the frames worth a look, at the video's own resolution:
  - the timeline: a segment k starts at S_k = the sum of the lengths before it and is
    fully visible from S_k + 0.25 s to S_k + L_k (the 0.25 s crossfades eat both ends,
    and the first 0.2 s of the video fade in from black);
  - the moments: short.py's moments of each take -- deaths and casts first, else the
    middle of the segment; a frame at the moment and one half a second after it, for
    the follow-through of a death or a spell;
  - the first segment also gets its middle: the opening, the party facing the enemies.
Writes the frames into DIR (default <rec>/nexus_stills/cand/NAME) with the moment in
the file name, a contact sheet per 16 frames into <rec>/nexus_stills/sheets, and prints
the table of what is where. Keep the frames you like, delete the rest.
"""
import argparse, importlib.util, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def load(name, file):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


mn, sh = load('mn', 'make_natural.py'), load('sh', 'short.py')
XF = mn.XF
SCORE = {'death': 2, 'enemy spell': 3, 'party': 1}


def moments(clip):  # moments of a take, once each
    seen, out = set(), []
    for t, kind, who, what in sh.moments(clip):
        k = (round(t, 1), kind, who.strip(), what)
        if k not in seen:
            seen.add(k)
            out.append((t, kind, who.strip(), what))
    return out


def safe(s):
    return re.sub(r'[^A-Za-z0-9_.-]+', '_', s).strip('_')


def grab(video, t, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', video,
                    '-frames:v', '1', '-q:v', '2', out], check=True)


def sheet(frames, path, cols=4, w=270):  # contact sheet of the frames, in order
    from PIL import Image
    h = w * 1920 // 1080
    rows = -(-len(frames) // cols)
    sh = Image.new('RGB', (w * cols, h * rows), (20, 20, 20))
    for i, f in enumerate(frames):
        im = Image.open(f).convert('RGB').resize((w, h))
        sh.paste(im, (i % cols * w, i // cols * h))
    sh.save(path, quality=88)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('name', choices=sorted(mn.SHORTS))
    ap.add_argument('--out')
    a = ap.parse_args()
    name = a.name
    video = f'{mn.REC}/{name}_short.mp4'
    if not os.path.exists(video):
        sys.exit(f'stills: no {video}: render the Short first (short.py final {name})')
    out = a.out or f'{mn.REC}/nexus_stills/cand/{name}'
    os.makedirs(out, exist_ok=True)
    segs = mn.SHORTS[name][3]
    moms = {c: moments(c) for c in {s[0] for s in segs}}
    frames, s, rows = [], 0.0, []
    for k, (clip, off, length, x) in enumerate(segs):
        lo, hi = off + XF + 0.05, off + length - 0.15          # source times fully shown
        inw = [m for m in moms[clip] if lo <= m[0] <= hi]
        best = max(inw, key=lambda m: (SCORE.get(m[1], 0), -abs(m[0] - (off + length / 2)))) if inw else None
        ats = []
        if best:
            ats += [best[0], best[0] + 0.55]
        if k == 0 or not best:
            ats.append(off + length / 2)
        for t in ats:
            if not lo - 0.2 <= t <= hi + 0.2:
                continue
            t_out = min(max(s + (t - off), s + 0.3), s + length - 0.15)
            tag = f'{best[1]} {best[2]} {best[3]}'.strip() if best and t == best[0] else ('middle' if t == off + length / 2 else 'after')
            p = f'{out}/{k + 1:02d}_{clip}_{safe(tag)}_{t:.1f}s.jpg'
            if p not in frames:
                grab(video, t_out, p)
                frames.append(p)
                rows.append(f'{k + 1:2d}  {clip:13} out {t_out:5.1f}s  src {t:6.1f}s  {tag}')
        s += length
    sheets = f'{mn.REC}/nexus_stills/sheets'
    os.makedirs(sheets, exist_ok=True)
    for i in range(0, len(frames), 16):
        sheet(frames[i:i + 16], f'{sheets}/{name}_{i // 16 + 1}.jpg')
    print(f'stills: {name}: {len(frames)} frames in {out}')
    print(f'stills: contact sheets in {sheets}/{name}_*.jpg, four frames wide, in this order:')
    print('\n'.join(rows))


if __name__ == '__main__':
    main()