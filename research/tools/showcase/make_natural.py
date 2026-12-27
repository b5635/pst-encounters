"""Cuts the Mausoleum and Hive caster YouTube Shorts (1080x1920, 60 fps) from record_natural.ps1's clips: full-screen game
footage of real fights with nothing drawn on top, then a plain end card. The music runs from the first frame to the last.

    python -I research/tools/showcase/make_natural.py NAME [--preview] [--out FILE]

Offsets are seconds after the clip's 'title fight' note (.events.txt). Look at a clip with sheet.py first.
New Shorts go into natural_shorts.json, by way of short.py (guide: research/howto/videos.md). The two below are finished.
"""
import argparse, json, os, re, subprocess, sys

REC = 'E:/pst-mapgen/rec/natural'
SONGS = 'D:/pst-ee-forever/build/music/'
FPS, XF = 60, 0.25
CW = 810  # 9:16 of the 1440 px high footage
CARD = 3.2  # seconds of end card: black, (text, size, y) of the 1080x1920 frame
CARD_TEXT = [('Planescape Torment Encounters', 62, 860), ('Link in description', 42, 965),
             ('Turn-based combat and lighting: PST:EE Forever', 34, 1050)]
SHORTS = {  # music, total seconds, look, segments: clip, offset, length, crop centre x (0..1)
    'mausoleum': ("12. Lysan's Lair-2QDya1Mir7w.mp3", 83.0, 'eq=gamma=1.25:saturation=1.1', [
        ('ghast_1', 0.0, 5.0, 0.47), ('ghast_1', 16.0, 4.5, 0.50), ('ghast_1', 48.5, 6.0, 0.47),
        ('priest_2', 13.3, 4.0, 0.60), ('priest_2', 43.5, 4.5, 0.50), ('priest_2', 77.5, 4.0, 0.48),
        ('mage_2', 10.5, 4.0, 0.33), ('mage_2', 43.0, 4.0, 0.37), ('mage_2', 61.5, 3.5, 0.42),
        ('necromancer_2', 1.3, 6.0, 0.52), ('necromancer_2', 10.3, 4.7, 0.52), ('necromancer_2', 40.5, 5.0, 0.36),
        ('strahan2_2', 17.1, 7.5, 0.50), ('strahan2_2', 28.0, 3.5, 0.60), ('strahan2_2', 80.1, 3.4, 0.50),
        ('strahan2_2', 136.8, 10.2, 0.50)]),
    'hive': ('30 - Battle City 1-HUv9co4z6Bw.mp3', 93.8, 'eq=gamma=1.2:saturation=1.08', [
        ('duo_a_1', 1.3, 6.5, 0.50), ('duo_a_1', 8.5, 2.5, 0.48), ('duo_a_1', 23.2, 4.0, 0.36), ('duo_a_1', 33.5, 5.5, 0.50),
        ('duo_a_1', 40.0, 5.0, 0.50), ('duo_a_1', 49.5, 3.0, 0.50), ('duo_a_1', 72.3, 3.0, 0.50), ('duo_a_1', 100.8, 3.7, 0.50),
        ('duo_e_1', 4.8, 3.2, 0.50), ('duo_e_1', 34.3, 3.8, 0.47), ('duo_e_1', 47.0, 4.5, 0.50), ('duo_e_1', 69.3, 3.3, 0.48),
        ('duo_e_1', 84.8, 3.0, 0.45),
        ('duo_b_1', 1.5, 4.3, 0.50), ('duo_b_1', 23.7, 3.5, 0.48), ('duo_b_1', 33.3, 4.7, 0.50), ('duo_b_1', 38.7, 4.5, 0.38),
        ('duo_b_1', 72.5, 3.3, 0.50), ('duo_b_1', 119.8, 3.5, 0.50), ('duo_b_1', 136.9, 3.5, 0.50), ('duo_b_1', 145.3, 3.3, 0.48),
        ('duo_b_1', 170.8, 3.0, 0.50), ('duo_b_1', 180.5, 6.0, 0.50)]),
}
LOCKED = tuple(SHORTS)  # finished and approved by the owner
_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'natural_shorts.json')
if os.path.exists(_f):  # {name: {song, seconds, look, segments: [[clip, offset, length, x, what it shows]]}}
    for _n, _v in json.load(open(_f, encoding='utf-8')).items():
        SHORTS[_n] = (_v['song'], _v['seconds'], _v['look'], [tuple(_s[:4]) for _s in _v['segments']])


def fight(clip):
    for line in open(f'{REC}/{clip}.events.txt', encoding='utf-8-sig'):
        m = re.match(r'\s*(-?[\d.]+)\s+lua note: natural: title fight', line)
        if m:
            return float(m[1])
    sys.exit(f'natural: no fight in {clip}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('short', choices=SHORTS); ap.add_argument('--preview', action='store_true'); ap.add_argument('--out')
    a = ap.parse_args()
    song, want, look, segs = SHORTS[a.short]
    have = sum(s[2] for s in segs) + CARD
    if abs(have - want) > 0.02:
        sys.exit(f'natural: the segments and the card make {have:.2f} s, wanted {want:.2f}: {want - have:+.2f}')
    out = a.out or f'{REC}/{a.short}_short{"_preview" if a.preview else ""}.mp4'
    size = '540:960' if a.preview else '1080:1920'
    args, fc = [], []
    for i, (clip, off, length, x) in enumerate(segs):
        args += ['-ss', f'{fight(clip) + off:.2f}', '-t', str(length + XF), '-i', f'{REC}/{clip}.mp4']
        fc.append(f"[{i}:v]fps={FPS},setpts=PTS-STARTPTS,crop={CW}:1440:'min(max(iw*{x}-{CW}/2,0),iw-{CW})':0,scale={size}:flags=lanczos,"
                  f'{look},format=yuv420p,settb=1/{FPS}[v{i}]')
        fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,volume=0.8[a{i}]')
    v, s, total = 'v0', 'a0', segs[0][2] + XF
    for i in range(1, len(segs)):
        fc.append(f'[{v}][v{i}]xfade=transition=fade:duration={XF}:offset={total - XF:.4f}[xv{i}]')
        fc.append(f'[{s}][a{i}]acrossfade=d={XF}:c1=tri:c2=tri[xa{i}]')
        v, s, total = f'xv{i}', f'xa{i}', total + segs[i][2]
    n, k = len(segs), 0.5 if a.preview else 1
    args += ['-f', 'lavfi', '-t', str(CARD + XF), '-i', f'color=black:s={size.replace(":", "x")}:r={FPS}']
    fc.append(f'[{n}:v]' + ','.join(f"drawtext=fontfile='C\\:/Windows/Fonts/georgia.ttf':text='{t.replace(':', chr(92) + ':')}':fontsize={int(z * k)}:"
              f'fontcolor=white:x=(w-text_w)/2:y={int(y * k)}' for t, z, y in CARD_TEXT) + f',format=yuv420p,settb=1/{FPS}[card]')
    fc.append(f'[{v}][card]xfade=transition=fade:duration={XF}:offset={total - XF:.4f}[xcard]')
    fc.append(f'[{s}]afade=t=out:st={total - XF:.2f}:d={XF},apad=pad_dur={CARD}[acard]')
    args += ['-i', SONGS + song]
    fc.append(f'[{n + 1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={want},loudnorm=I=-14,aresample=48000,volume=0.7[mus]')
    fc.append(f'[acard][mus]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st={want - 1.5:.2f}:d=1.5[aout]')
    fc.append(f'[xcard]fade=t=in:st=0:d=0.2,fade=t=out:st={want - 0.6:.2f}:d=0.6,format=yuv420p[vout]')
    print(f'natural: {a.short}: {n} segments, {want} s -> {out}')
    sys.exit(subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *args, '-filter_complex', ';'.join(fc),
        '-map', '[vout]', '-map', '[aout]', '-c:v', 'libx264', '-preset', 'ultrafast' if a.preview else 'slow',
        '-crf', '28' if a.preview else '17', '-profile:v', 'high', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k',
        '-ar', '48000', '-movflags', '+faststart', '-t', str(want), out]).returncode)


if __name__ == '__main__':
    main()
