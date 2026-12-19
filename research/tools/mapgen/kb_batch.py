"""Kitbash -> klein img2img blend -> night grade, for a set of layouts and seeds.

Needs the ComfyUI server (comfy.py). Writes E:/pst-mapgen/final/<tag>_<kind>_<seed>_{kb,day,night,walk}.png
and a contact sheet.

Usage: python -I kb_batch.py TAG [--kinds a,b] [--seeds 1,2] [--denoise 0.55] [--lora FILE:S] [--unet NAME] [--night]

Night grades are off by default: PST darkens outdoor areas at night by itself.
"""
import sys, os, argparse, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from comfy import klein, run, sheet
import kitbash, night

IN, OUT, FIN = 'E:/pst-mapgen/in', 'E:/pst-mapgen/out', 'E:/pst-mapgen/final'
PST = ("Planescape Torment 1999 pre-rendered isometric game map, near top-down camera, the Hive slum of Sigil. "
       "Heavy dark structures: riveted iron domes with radiating ribs, spiked cones with curved blades, notched "
       "stone battlements, rusted iron, cracked olive-brown mud ground with darker worn paths, barrels, carts and "
       "crates. Bump-mapped 1999 CGI textures, very dark, desaturated rust, umber and slate grey, hard shadows. "
       "No people, no text.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tag')
    ap.add_argument('--kinds', default='south_open,east_west,west_south,diagonal')
    ap.add_argument('--seeds', default='1,2,3,4')
    ap.add_argument('--denoise', type=float, default=0.55)
    ap.add_argument('--lora', action='append', default=[])
    ap.add_argument('--unet', default='flux-2-klein-4b.safetensors')
    ap.add_argument('--night', action='store_true', help='also write a night grade')
    a = ap.parse_args()
    loras = [(x.split(':')[0], float(x.split(':')[1])) for x in a.lora]
    os.makedirs(FIN, exist_ok=True)
    days, nights, labels = [], [], []
    for kind in a.kinds.split(','):
        for seed in [int(s) for s in a.seeds.split(',')]:
            base = f'{FIN}/{a.tag}_{kind}_{seed}'
            img, walk = kitbash.build(kind, seed)
            img.save(f'{IN}/kb_{kind}_{seed}.png'); img.save(base + '_kb.png'); walk.save(base + '_walk.png')
            f = run(klein(f'{a.tag}_{kind}_{seed}', ("pstsigil, " if loras else "") + PST, 1280, 960, seed, init=f'kb_{kind}_{seed}.png',
                          denoise=a.denoise, loras=loras, unet=a.unet))
            shutil.copy(f'{OUT}/{f[0]}', base + '_day.png')
            if a.night:
                night.night(Image.open(base + '_day.png'), walk, seed).save(base + '_night.png')
            days.append(base + '_day.png'); nights.append(base + '_night.png'); labels.append(f'{kind} {seed}')
    files, labs = [], []
    for d, n_, l in zip(days, nights, labels):
        files += [d, n_] if a.night else [d]
        labs += [l + ' day', l + ' night'] if a.night else [l]
    sheet(files, f'E:/pst-mapgen/{a.tag}_sheet.png', cols=2 if a.night else 4, w=800, h=600, labels=labs)
    print('sheet', f'E:/pst-mapgen/{a.tag}_sheet.png')


if __name__ == '__main__':
    main()
