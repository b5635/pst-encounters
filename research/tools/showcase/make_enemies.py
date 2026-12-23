"""Cuts the "new enemies" YouTube Short (1080x1920, 60 fps) from record_enemies.ps1's clips: full-screen game footage
with nothing drawn on top, then a plain end card. The waylaid voice line plays without music; the music starts when it is over.

    python -I research/tools/showcase/make_enemies.py [--preview] [--music FILE] [--music-start S] [--out FILE]

Offsets are seconds after the clip's 'title fight' note (.events.txt). Look at a clip with sheet.py first.
"""
import argparse, re, subprocess, sys

REC = 'E:/pst-mapgen/rec/enemies'
MUSIC = 'E:/ffDownloads/04. Attacked by Assassins.mp3'
DAY, NIGHT = 'eq=gamma=1.2:saturation=1.08', 'eq=gamma=1.18:saturation=1.1'
FPS, XF = 60, 0.25
CW = 810  # 9:16 of the 1440 px high footage
JUMP = 2.86  # the opening: the camera leaves the party for the first foe
#   clip           off   len   crop centre x (0..1)
SEGMENTS = [
    ('orog',        0.0, 3.55, None),  # None: follows the waylaid line, which is wider than the crop
    ('yuan',       13.2, 5.0, 0.50),
    ('orog',       22.8, 4.5, 0.50),
    ('bones_night', 16.9, 5.0, 0.45),
    ('bones_night', 29.3, 3.4, 0.52),
    ('earth',      21.4, 4.6, 0.51),
    ('armour',     21.0, 4.6, 0.52),
    ('hunters',    22.2, 3.2, 0.50),
    ('hunters',    30.2, 3.8, 0.60),
]

CARD = 3.2  # seconds of end card: black, (text, size, y) of the 1080x1920 frame
CARD_TEXT = [('Planescape Torment Encounters', 62, 860), ('Link in description', 42, 965),
             ('Turn-based combat and lighting: PST:EE Forever', 34, 1050)]


def fight(clip):
    for line in open(f'{REC}/{clip}.events.txt', encoding='utf-8-sig'):
        m = re.match(r'\s*(-?[\d.]+)\s+lua note: enemies: title fight', line)
        if m:
            return float(m[1])
    sys.exit(f'enemies: no fight in {clip}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--music', default=MUSIC); ap.add_argument('--music-start', type=float, default=0.0)
    ap.add_argument('--preview', action='store_true'); ap.add_argument('--out')
    a = ap.parse_args()
    out = a.out or f'{REC}/enemies_short{"_preview" if a.preview else ""}.mp4'
    size = '540:960' if a.preview else '1080:1920'
    args, fc = [], []
    for i, (clip, off, length, fx) in enumerate(SEGMENTS):
        args += ['-ss', f'{fight(clip) + off:.2f}', '-t', str(length + XF), '-i', f'{REC}/{clip}.mp4']
        x = f'iw*{fx}-{CW}/2' if fx else f"if(lt(t\\,{JUMP})\\,735+265*(0.5-0.5*cos(PI*clip((t-0.35)/2.2\\,0\\,1)))\\,(iw-{CW})/2)"
        fc.append(f"[{i}:v]fps={FPS},setpts=PTS-STARTPTS,crop={CW}:1440:'{x}':0,scale={size}:flags=lanczos,"
                  f"{NIGHT if clip.endswith('_night') else DAY},format=yuv420p,settb=1/{FPS}[v{i}]")
        fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,volume={0.8 if i else 1.0}[a{i}]')
    v, s, total = 'v0', 'a0', SEGMENTS[0][2] + XF
    for i in range(1, len(SEGMENTS)):
        d = 1 / FPS if i == 1 else XF
        fc.append(f'[{v}][v{i}]xfade=transition=fade:duration={d:.4f}:offset={total - d:.4f}[xv{i}]')
        fc.append(f'[{s}][a{i}]acrossfade=d={d:.4f}:c1=tri:c2=tri[xa{i}]')
        v, s, total = f'xv{i}', f'xa{i}', total + SEGMENTS[i][2] + XF - d
    n, k = len(SEGMENTS), 0.5 if a.preview else 1
    args += ['-f', 'lavfi', '-t', str(CARD + 0.5), '-i', f'color=black:s={size.replace(":", "x")}:r={FPS}']
    fc.append(f'[{n}:v]' + ','.join(f"drawtext=fontfile='C\\:/Windows/Fonts/georgia.ttf':text='{t.replace(":", chr(92) + ":")}':fontsize={int(z * k)}:"
              f'fontcolor=white:x=(w-text_w)/2:y={int(y * k)}' for t, z, y in CARD_TEXT) + f',format=yuv420p,settb=1/{FPS}[card]')
    fc.append(f'[{v}][card]xfade=transition=fade:duration=0.5:offset={total - 0.5:.4f}[xcard]')
    fc.append(f'[{s}]afade=t=out:st={total - 0.5:.2f}:d=0.5,apad=pad_dur={CARD}[acard]')
    v, s, total = 'xcard', 'acard', total + CARD
    wait = SEGMENTS[0][2]
    args += ['-ss', str(a.music_start), '-i', a.music]
    fc.append(f'[{n + 1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={total - wait:.2f},loudnorm=I=-14,'
              f'aresample=48000,volume=0.7,afade=t=in:d=0.05,adelay={int(wait * 1000)}:all=1[mus]')
    fc.append(f'[{s}][mus]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,'
              f'afade=t=out:st={total - 2:.2f}:d=2[aout]')
    fc.append(f'[{v}]fade=t=in:st=0.09:d=0.2,fade=t=out:st={total - 0.6:.2f}:d=0.6,format=yuv420p[vout]')
    print(f'enemies: {len(SEGMENTS)} clips, {total:.1f} s -> {out}')
    sys.exit(subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *args, '-filter_complex', ';'.join(fc),
        '-map', '[vout]', '-map', '[aout]', '-c:v', 'libx264', '-preset', 'ultrafast' if a.preview else 'slow',
        '-crf', '28' if a.preview else '17', '-profile:v', 'high', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k',
        '-ar', '48000', '-movflags', '+faststart', '-t', f'{total:.2f}', out]).returncode)


if __name__ == '__main__':
    main()
