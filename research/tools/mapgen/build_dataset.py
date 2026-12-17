"""Cut PST area art into 1024px training crops with captions (style LoRA dataset).

Reads the x1 area renders from the HD project (D:/hires/work/<AR>/<AR>-x1.png, read only)
and writes PNG + TXT pairs to the output folder. Crops that are mostly black are skipped.
Usage: python -I build_dataset.py OUTDIR
"""
import sys, os
from PIL import Image, ImageStat, ImageFilter

SRC = 'D:/hires/work/{0}/{0}-x1.png'
TRIG = 'pstsigil'
# Exterior areas and a short description of what they look like.
AREAS = {
    'AR0200': 'Sigil Hive slum street outside a huge dark gothic mortuary, crooked tenements, smooth packed dark dirt ground',
    'AR0300': 'Sigil Hive marketplace, ramshackle stalls, crooked tenements with curved iron spikes, smooth packed dirt square',
    'AR0301': 'Sigil narrow slum alley, crooked rickety houses with curved blade spikes, smooth packed dirt lanes',
    'AR0400': 'Sigil Hive slum, crooked tenements, ribbed domes and curved iron spikes, smooth packed dirt street',
    'AR0401': 'Sigil narrow winding alley between crooked rickety houses, smooth packed dirt ground',
    'AR0500': 'Sigil Lower Ward, soot-stained industrial stone buildings, foundry chimneys, cobbled streets',
    'AR0600': 'Sigil Clerk\'s Ward, ornate stone townhouses with curved spires, paved plazas',
    'AR0700': 'walled city of Curst, crooked stone houses, cracked orange clay ground',
    'AR0701': 'walled city of Curst, crooked stone houses, cracked orange clay ground',
}
SIZE, STRIDE = 1024, 640

def main(out):
    os.makedirs(out, exist_ok=True)
    n = 0
    for ar, desc in AREAS.items():
        im = Image.open(SRC.format(ar)).convert('RGB')
        W, H = im.size
        xs = list(range(0, max(1, W - SIZE + 1), STRIDE)) or [0]
        ys = list(range(0, max(1, H - SIZE + 1), STRIDE)) or [0]
        if W > SIZE and xs[-1] != W - SIZE: xs.append(W - SIZE)
        if H > SIZE and ys[-1] != H - SIZE: ys.append(H - SIZE)
        k = 0
        for y in ys:
            for x in xs:
                c = im.crop((x, y, x + SIZE, y + SIZE))
                g = c.convert('L')
                dark = sum(g.histogram()[:12]) / (SIZE * SIZE)
                edges = ImageStat.Stat(g.filter(ImageFilter.FIND_EDGES)).mean[0]
                if dark > 0.25 or ImageStat.Stat(g).stddev[0] < 18 or edges < 9:
                    continue
                nm = f'{ar}_{x}_{y}'
                c.save(f'{out}/{nm}.png')
                with open(f'{out}/{nm}.txt', 'w') as f:
                    f.write(f'{TRIG}, isometric pre-rendered game background seen from above at an angle, {desc}, '
                            'painted shadows, muted rust and brown palette')
                k += 1
        print(ar, W, H, 'crops', k)
        n += k
    print('total', n)

if __name__ == '__main__':
    main(sys.argv[1])
