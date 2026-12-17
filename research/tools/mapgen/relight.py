"""Make night versions of generated day maps by re-lighting them with FLUX.2 klein (same map, new lighting).

Usage: python -I relight.py DIR [--lora FILE:S] [--glob '*_d.png']
Writes <name>_night.png next to each day image, plus DIR/night_sheet.png.
"""
import sys, os, glob, shutil, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comfy import klein, run, sheet

IN, OUT = 'E:/pst-mapgen/in', 'E:/pst-mapgen/out'
P = ("pstsigil, Relight image 1 as night. Keep every building, object, shadow shape and the whole layout exactly the "
     "same, change only the lighting: dim muted blue-grey night ambient, deep shadows, warm orange lamplight glowing "
     "from a few doors and windows and from hanging lanterns, small pools of firelight on the dirt in front of them.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dir')
    ap.add_argument('--lora', default='pstsigil_v1_2000.safetensors:1.0')
    ap.add_argument('--glob', default='*_d.png')
    a = ap.parse_args()
    f, s = a.lora.split(':')
    days = sorted(glob.glob(os.path.join(a.dir, a.glob)))
    outs = []
    for i, d in enumerate(days):
        nm = os.path.basename(d)[:-4]
        shutil.copy(d, f'{IN}/{nm}.png')
        r = run(klein(f'rl_{nm}', P, 1280, 960, 100 + i, refs=[f'{nm}.png'], loras=[(f, float(s))]))
        o = os.path.join(a.dir, nm + '_night.png')
        shutil.copy(f'{OUT}/{r[0]}', o)
        outs += [d, o]
    sheet(outs, os.path.join(a.dir, 'night_sheet.png'), cols=2, w=800, h=600,
          labels=[os.path.basename(x)[:-4] for x in outs])


if __name__ == '__main__':
    main()
