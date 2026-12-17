"""Generate a batch of ambush-map candidates with FLUX.2 klein from block layouts.

For every (layout kind, layout seed, day/night) it asks klein to repaint the block mock-up (image 1)
in the style of PST reference crops (image 2, 3), optionally with a style LoRA.

Usage: python -I gen_batch.py TAG [--lora FILE:STRENGTH] [--kinds a,b] [--seeds 1,2] [--night both|day|night]
       [--refs r_0401.png,r_0300.png] [--noref] [--steps 4] [--unet NAME] [--cfg 1]
"""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comfy import klein, run, sheet
import layouts

IN = 'E:/pst-mapgen/in'

STYLE = ("1999 pre-rendered 3D CGI game background, raytraced render with grimy realistic textures, gothic "
         "industrial decay, soot and rust, not cartoon, not hand painted, not stylized. Isometric view, high "
         "camera looking down at an angle, dark desaturated rust brown and charcoal palette, little moss, "
         "Sigil Hive slum. Crooked ramshackle tenements of dark weathered timber and grey plaster, steep mossy "
         "shingle roofs, curved rusted iron blade spikes jutting from roofs and walls, ribbed rusty domes. ")
# Real Hive structures (no houses): used with --pst, mainly together with the pstsigil LoRA.
PST_STYLE = ("Planescape Torment 1999 pre-rendered game map, near top-down camera, the Hive slum of Sigil. Heavy "
             "dark alien structures seen mostly from above: riveted iron domes with radiating ribs, spiked cones "
             "with curved blades, notched stone battlements, bone-like arches, wire cages, sagging plank heaps. No "
             "ordinary houses, no half-timbering, no shingle roofs, no windows with frames. Bump-mapped 1999 CGI "
             "textures, very dark, desaturated rust, umber and slate grey, hard shadows. ")
GROUND = ("The ground is smooth packed dusty brown dirt with soft painted light and dark patches, no pebbles, "
          "no cobblestones, no gravel, no scattered stones. ")
TAIL = ("Small clutter only against the walls: crates, barrels, a broken cart. Muted rust, umber and grey "
        "palette, painted shadows. No people, no text, no sky.")
DAY = "Overcast diffuse daylight. "
NIGHT = ("Night time: dark blue-violet ambient light, deep shadows, warm orange lamplight glowing from a few "
         "windows and hanging lanterns, pools of firelight on the dirt. ")
LAYOUT = {
    'diagonal': "One wide empty dirt street runs diagonally from the lower left to the upper right and off both "
                "edges. Upper left: tenements showing their front walls. Lower right: buildings seen from behind, "
                "mostly roofs. ",
    'south_open': "Buildings stand only along the top and the upper left and right sides, front walls showing. The "
                  "whole lower half is a wide open empty dirt square that runs off the bottom edge of the image. ",
    'east_west': "One wide empty dirt street runs from the left edge across to the right edge. Tenements above the "
                 "street show their front walls; a few roofs along the bottom. ",
    'west_south': "A wide empty dirt street enters from the left edge and bends down to leave through the bottom "
                  "edge. Tenements fill the upper right and the lower left corner. ",
}


def prompt(kind, night, trig='', refs=True, pst=False):
    lead = (trig + ', ') if trig else ''
    if refs:
        lead += ("Repaint image 1 as a finished game map: keep exactly the layout of image 1, every building where "
                 "a block is and the open street where image 1 is empty; use the painting style, materials and "
                 "camera angle of image 2. ")
    lay = LAYOUT[kind].replace('Tenements', 'Structures').replace('tenements', 'structures')
    return lead + (PST_STYLE if pst else STYLE) + (lay if pst else LAYOUT[kind]) + GROUND + (NIGHT if night else DAY) + TAIL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tag')
    ap.add_argument('--lora', action='append', default=[])
    ap.add_argument('--kinds', default='diagonal,south_open,east_west,west_south')
    ap.add_argument('--seeds', default='1')
    ap.add_argument('--night', default='both')
    ap.add_argument('--refs', default='r_0401.png')
    ap.add_argument('--noref', action='store_true', help='text only: no layout, no style refs')
    ap.add_argument('--init', type=float, default=0, help='img2img from the layout at this denoise instead of refs')
    ap.add_argument('--steps', type=int, default=4)
    ap.add_argument('--cfg', type=float, default=1.0)
    ap.add_argument('--unet', default='flux-2-klein-4b.safetensors')
    ap.add_argument('--trig', default='')
    ap.add_argument('--pst', action='store_true', help='describe real Hive structures instead of tenements')
    a = ap.parse_args()
    loras = [(x.split(':')[0], float(x.split(':')[1])) for x in a.lora]
    nights = {'both': [False, True], 'day': [False], 'night': [True]}[a.night]
    outs, labels = [], []
    for kind in a.kinds.split(','):
        for seed in [int(s) for s in a.seeds.split(',')]:
            lay = f'lay_{kind}_{seed}.png'
            if not os.path.exists(f'{IN}/{lay}'):
                img, mask = layouts.build(kind, seed)
                img.save(f'{IN}/{lay}'); mask.save(f'{IN}/lay_{kind}_{seed}_mask.png')
            for night in nights:
                nm = f'{a.tag}_{kind}_{seed}_{"n" if night else "d"}'
                if a.noref:
                    g = klein(nm, prompt(kind, night, a.trig, False, a.pst), 1280, 960, seed * 7 + night, loras=loras,
                              steps=a.steps, unet=a.unet, cfg=a.cfg)
                elif a.init:
                    g = klein(nm, prompt(kind, night, a.trig, False, a.pst), 1280, 960, seed * 7 + night, init=lay,
                              denoise=a.init, loras=loras, steps=a.steps, unet=a.unet, cfg=a.cfg)
                else:
                    refs = [lay] + a.refs.split(',')
                    g = klein(nm, prompt(kind, night, a.trig, True, a.pst), 1280, 960, seed * 7 + night, refs=refs,
                              loras=loras, steps=a.steps, unet=a.unet, cfg=a.cfg)
                print(nm, end=' ', flush=True)
                f = run(g)
                outs.append('E:/pst-mapgen/out/' + f[0]); labels.append(nm)
    sheet(outs, f'E:/pst-mapgen/{a.tag}_sheet.png', cols=2, w=960, h=720, labels=labels)
    print('sheet', f'E:/pst-mapgen/{a.tag}_sheet.png')


if __name__ == '__main__':
    main()
