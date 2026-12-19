"""Bestiary pictures for the mod's new creatures, in the style of PST's own journal art (JR*KN.BMP, 281x441).

  python -I bestiary.py frames BAM [BAM...]     first frame of every cycle -> E:/pst-mapgen/bestiary/frames/BAM.png
  python -I bestiary.py gen [NAME...]           FLUX.2 klein 9B: sprite frame + PST bestiary refs -> cards
  python -I bestiary.py sheet                   all cards side by side -> E:/pst-mapgen/bestiary/sheet.jpg

The sprite frame says what the creature looks like; two real bestiary cards give the look (1999 pre-rendered 3D,
creature filling a tall portrait card in a scene). The result is cut to 281x441 and gets the rounded green corners
of a real card (copied from JRABSKN.BMP, pure green RGB 0,255,0 is the transparent key).
"""
import os, struct, sys, zlib
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PORTS = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'mod', 'pst_encounters', 'ports'))
B = 'E:/pst-mapgen/bestiary'
REF = f'{B}/ref'
IN = 'E:/pst-mapgen/in'

# name: (sprite: BAM name or a picture path, cycle or crop box, bestiary refs, what the sprite shows).
# The words only describe what is in the sprite (looked at 2026-12-18), so the model doesn't invent a different beast.
CARDS = {
    'otyugh': ('E:/pst-mapgen/hd_sprites/stills_golem_otyugh.png', (1170, 872, 1532, 1236), ['JRRABKN', 'JRTRCKN'],
               'an otyugh: a bloated body of mottled pink-red flesh with pale bumps, two brown clawed feet, two long '
               'teal tentacles ending in leaf-shaped spiked pads and a long teal tail-tentacle, seen from above'),
    'golem': ('E:/pst-mapgen/hd_sprites/stills_golem_otyugh.png', (1040, 222, 1268, 450), ['JRGLAKN', 'JRABSKN'],
              'a clay golem: a hunched hulking figure of rough brown clay with a small head, huge arms and a pale '
              'band around its waist'),
    'yuanti': ('MYU1A1', 4, ['JRZMMKN', 'JRGHFKN'],
               'a yuan-ti: a bright green snake-man with a serpent head and muscular green arms and shoulders, a bare '
               'tan scaled belly, and a long green snake tail instead of legs'),
    'yuanti_abom': ('MYU2A1', 4, ['JRABSKN', 'JRGABKN'],
                    'a yuan-ti abomination: a red-brown snake-man with a serpent head, silver plate pauldrons on both '
                    'shoulders, pale wrapped wrists, a scaled tan belly and a long red-brown spotted snake tail'),
}

PROMPT = ("Image 1 is a low-resolution game sprite of the creature. Repaint image 1 as a Planescape Torment bestiary "
          "picture in the style of image 2: keep exactly the creature of image 1, its body shape, proportions, pose, "
          "colours and camera angle, only render it in more detail as 1999 pre-rendered 3D CGI with bump-mapped "
          "textures and soft rim lighting, on a dim blurred Sigil background. The creature is {desc}. No text, no "
          "border.")


def bam_file(name):
    p = os.path.join(PORTS, name + '.BAM')
    d = open(p, 'rb').read()
    if d[:4] == b'BAMC':
        d = zlib.decompress(d[12:])
    return d


def frames(name):
    """First frame of each cycle as RGBA images, decoded with PST:EE Forever's decoder (read only)."""
    sys.path.insert(0, 'D:/pst-ee-forever/tools/sprite_depth')
    import numpy as np
    import sprite_depth as SD
    b = SD.decode_bam(open(os.path.join(PORTS, name + '.BAM'), 'rb').read())
    out = []
    for c in range(len(b.cycles)):
        fs = b.cycle_frames(c) if callable(b.cycle_frames) else b.cycle_frames[c]
        if not len(fs):
            continue
        f = b.frames[fs[0]]
        px = np.array(f.idx).reshape(f.h, f.w)
        a = ((px != 0) * 255).astype(np.uint8)
        a[(b.palette[px] == (0, 0, 0)).all(2) & (px != 0)] = 255
        out.append((c, Image.fromarray(np.dstack([b.palette[px], a]).astype(np.uint8), 'RGBA')))
    return out


def cmd_frames(names):
    os.makedirs(f'{B}/frames', exist_ok=True)
    for n in names:
        fr = frames(n)
        W = sum(im.width + 8 for _, im in fr); H = max(im.height for _, im in fr)
        sheet = Image.new('RGBA', (W, H), (40, 40, 40, 255)); x = 0
        for c, im in fr:
            sheet.alpha_composite(im, (x, 0)); x += im.width + 8
        sheet.save(f'{B}/frames/{n}_cycles.png')
        print(n, len(fr), 'cycles', [im.size for _, im in fr][:8])


def subject(bam, cycle):
    """The chosen frame (or a crop of a picture: bam = path, cycle = box), scaled up on a mid grey, as image 1."""
    if bam.endswith('.png'):
        im = Image.open(bam).convert('RGBA').crop(cycle)
        bam, cycle = os.path.basename(bam)[:-4], '_'.join(map(str, cycle))
    else:
        im = dict(frames(bam))[cycle]
        im = im.crop(im.getbbox())
    if im.mode == 'RGBA' and bam.isupper():  # drop the sprite's shadow (dark, half see-through in game)
        import numpy as np
        a = np.asarray(im).copy()
        a[(a[..., :3].max(2) < 30), 3] = 0
        im = Image.fromarray(a, 'RGBA')
        im = im.crop(im.getbbox())
    f = min(640 / im.width, 1000 / im.height)
    im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    bg = Image.new('RGB', (768, 1200), (38, 34, 32))
    bg.paste(im, ((768 - im.width) // 2, (1200 - im.height) // 2 + 60), im)
    p = f'best_{bam}_{cycle}.png'
    bg.save(f'{IN}/{p}')
    return p


def ref(name):
    """A real bestiary card with its green corners filled from the picture's own edge colours, as a style ref."""
    p = f'best_ref_{name}.png'
    if not os.path.exists(f'{IN}/{p}'):
        im = Image.open(f'{REF}/{name.lower()}.bmp').convert('RGB')
        im.crop((14, 14, im.width - 14, im.height - 14)).resize((562, 882), Image.LANCZOS).save(f'{IN}/{p}')
    return p


def card(src, dst):
    """Cut to the card's aspect, shrink to 281x441 and put the green rounded corners of a real card on it."""
    im = Image.open(src).convert('RGB')
    W, H = 281, 441
    r = W / H
    if im.width / im.height > r:
        w = round(im.height * r); im = im.crop(((im.width - w) // 2, 0, (im.width - w) // 2 + w, im.height))
    else:
        h = round(im.width / r); im = im.crop((0, (im.height - h) // 2, im.width, (im.height - h) // 2 + h))
    im = im.resize((W, H), Image.LANCZOS)
    tpl = Image.open(f'{REF}/jrabskn.bmp').convert('RGB')
    px, tp = im.load(), tpl.load()
    for y in range(H):
        for x in range(W):
            if tp[x, y] == (0, 255, 0):
                px[x, y] = (0, 255, 0)
    im.save(dst)


DENOISE = (0.75, 0.55, 0.65)  # seed 1: 0.55, 2: 0.65, 3: 0.75


def cmd_gen(names, seeds=(1, 2, 3)):
    from comfy import klein, run
    os.makedirs(f'{B}/cards', exist_ok=True)
    for n in names or CARDS:
        bam, cyc, refs, desc = CARDS[n]
        sub = subject(bam, cyc)
        for s in seeds:
            g = klein(f'best_{n}_{s}', PROMPT.format(desc=desc), 768, 1200, s, refs=[sub, ref(refs[0])], init=sub,
                      denoise=DENOISE[s % len(DENOISE)], loras=(), unet='flux-2-klein-9b-Q4_K_M.gguf')
            f = run(g)
            card(f'E:/pst-mapgen/out/{f[0]}', f'{B}/cards/{n}_{s}.bmp')
            print(n, s, f[0], flush=True)


def cmd_sheet():
    import glob
    rows = []
    for n in CARDS:
        cs = sorted(glob.glob(f'{B}/cards/{n}_[0-9].bmp'))
        if not cs:
            continue
        bam, cyc = CARDS[n][:2]
        if bam.endswith('.png'):
            bam, cyc = os.path.basename(bam)[:-4], '_'.join(map(str, cyc))
        spr = Image.open(f'{IN}/best_{bam}_{cyc}.png').convert('RGB').resize((281, 439))
        rows.append([spr] + [Image.open(c).convert('RGB') for c in cs])
    cols = max(len(r) for r in rows)
    out = Image.new('RGB', (cols * 291, len(rows) * 451), (20, 20, 20))
    for j, r in enumerate(rows):
        for i, im in enumerate(r):
            out.paste(im, (i * 291, j * 451))
    out.save(f'{B}/sheet.jpg', quality=88)
    print(f'{B}/sheet.jpg', out.size)


if __name__ == '__main__':
    a = sys.argv[1:]
    {'frames': lambda: cmd_frames(a[1:]), 'gen': lambda: cmd_gen(a[1:]), 'sheet': cmd_sheet}[a[0]]()
