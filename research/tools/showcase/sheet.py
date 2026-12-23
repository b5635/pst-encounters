"""Contact sheet of a -Dry run's shots or of a video: python -I sheet.py SRC OUT.jpg [--last N] [--cols 3] [--every S]
[--ss S] [--t S]. For looking at footage before a cut."""
import argparse, glob, io, os, subprocess
from PIL import Image
ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--last', type=int, default=0); ap.add_argument('--cols', type=int, default=3)
ap.add_argument('--every', type=float, default=1.0); ap.add_argument('--ss', type=float, default=0)
ap.add_argument('--t', type=float, default=30); ap.add_argument('--w', type=int, default=640)
a = ap.parse_args()
if os.path.isdir(a.src):
    ims = [Image.open(f).convert('RGB') for f in sorted(glob.glob(os.path.join(a.src, 'shot_*')))[-a.last:]]
    h = a.w * ims[0].height // ims[0].width
    sh = Image.new('RGB', (a.w * a.cols, h * -(-len(ims) // a.cols)))
    for i, m in enumerate(ims):
        sh.paste(m.resize((a.w, h)), (i % a.cols * a.w, i // a.cols * h))
    sh.save(a.out)
else:
    n = int(a.t / a.every)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.ss), '-t', str(a.t), '-i', a.src, '-vf',
                    f'fps={1 / a.every},scale={a.w}:-2,tile={a.cols}x{-(-n // a.cols)}', '-frames:v', '1', a.out], check=True)
