"""The maps chosen for the Sigil ambush mod (owner, 2026-12-17) and where their art and street priors are.

G = generated from a block layout (gen_batch.py, 4x3 grid); K = kitbash + LoRA blend (kb_batch.py, 4x4 grid).
The 4B release dropped west_south_1 and diagonal_3 from both sets and G east_west_1 / east_west_2.

Art sets: G2/K2 = FLUX.2 klein 4B + pstsigil_v1_2000 (first release). G9/K9 = klein 9B Q4 + pstsigil9b_v1_2000
(owner chose the 9B maps, 2026-12-18). G9 east_west_3 uses the r_0300 style ref: with r_0401 the 9B copies the ref.
"""
import os

G, K = 'G9', 'K9'  # art sets in use
KINDS = ['south_open', 'east_west', 'west_south', 'diagonal']
# Picks for the 9B sets (owner, 2026-12-18): every G map except east_west 2 and diagonal 2. K diagonal 1 (AR9511) was
# in for a while, then opted out too: no K maps.
DROP = {('G', 'east_west', 2), ('G', 'diagonal', 2)}
KEEP_K = set()
# Areas left out of the mod for now (owner, 2026-12-20: "opt out areas 9504, 9508 for now they shouldnt be in the
# mod"). Unlike DROP this keeps every other map's area name: AR9505 stays AR9505, so painted walk maps
# (walk_painted/<AREA>.png) and built files still match. Take a name out of this set to put the map back.
OPT_OUT = {'AR9504', 'AR9508'}


# Hand-drawn blockers (art pixels) where the generator put a building or wall on the planned street and the
# wall top looks like mud to walkcells.py. Checked against the overlays in E:/pst-mapgen/walk_*.png.
BLOCK = {
    ('G2', 'east_west', 3): [[(440, 250), (880, 250), (880, 600), (760, 670), (560, 640), (440, 560)]],
    ('G2', 'west_south', 3): [[(320, 300), (540, 330), (890, 520), (1080, 650), (1080, 820), (880, 820),
                               (530, 590), (320, 420)]],
    # 9B art, checked against E:/pst-mapgen/mod_build/check_AR95xx.png (2026-12-18)
    ('G9', 'east_west', 1): [[(0, 330), (300, 330), (460, 380), (560, 460), (560, 720), (380, 780), (0, 780)],
                             [(0, 780), (700, 760), (1280, 800), (1280, 960), (0, 960)]],  # dome compound, rubble
    ('G9', 'west_south', 1): [[(780, 560), (900, 560), (970, 700), (930, 740), (800, 700)],
                              [(0, 780), (300, 800), (300, 960), (0, 960)]],  # plank bundle, wreck
    ('G9', 'west_south', 3): [[(600, 400), (760, 400), (980, 520), (980, 620), (820, 640), (640, 560)],
                              [(300, 780), (420, 800), (440, 960), (300, 960)]],  # plank wreck, shack corner
    ('K9', 'diagonal', 1): [[(1060, 700), (1100, 560), (1280, 520), (1280, 700), (1120, 780)],
                            [(0, 0), (280, 0), (280, 40), (0, 120)]],  # fence, rail
}

# Streets drawn by hand where the 9B art did not follow its layout (art pixels): replaces the layout prior.
STREET = {
    ('G9', 'east_west', 1): [[(0, 230), (360, 250), (700, 280), (1000, 250), (1280, 220), (1280, 560), (1000, 560),
                              (760, 640), (600, 600), (520, 400), (300, 330), (0, 330)]],
}


def _street(key, size=(1280, 960)):
    from PIL import Image, ImageDraw
    path = f'E:/pst-mapgen/final/{key[0]}/{key[0]}_{key[1]}_{key[2]}_street.png'
    if not os.path.isdir(os.path.dirname(path)):  # not on the owner's PC: the website only wants the names
        return path
    im = Image.new('L', size, 0)
    for poly in STREET[key]:
        ImageDraw.Draw(im).polygon(poly, fill=255)
    im.save(path)
    return path


def maps(include_opted_out=False):
    """[(area resref, set, kind, seed, art path, prior path)] in a fixed order: AR9501, AR9502, ...
    Maps in OPT_OUT are left out (their numbers stay unused) unless include_opted_out."""
    out = []
    for st, seeds in ((G, (1, 2, 3)), (K, (1, 2, 3, 4))):
        for kind in KINDS:
            for s in seeds:
                if (st[0], kind, s) in DROP or (st[0] == 'K' and (kind, s) not in KEEP_K):
                    continue
                if st[0] == 'G':
                    art = f'E:/pst-mapgen/final/{st}/{st}_{kind}_{s}_d.png'
                    prior = (_street((st, kind, s)) if (st, kind, s) in STREET
                             else f'E:/pst-mapgen/in/lay_{kind}_{s}_mask.png')
                else:
                    art = f'E:/pst-mapgen/final/{st}_{kind}_{s}_day.png'
                    prior = f'E:/pst-mapgen/final/{st}_{kind}_{s}_walk.png'
                out.append([None, st, kind, s, art, prior])
    for i, m in enumerate(out, 1):
        m[0] = f'AR95{i:02d}'
    return [tuple(m) for m in out if include_opted_out or m[0] not in OPT_OUT]


if __name__ == '__main__':
    for m in maps(include_opted_out=True):
        print(*m[:4], '(opted out)' if m[0] in OPT_OUT else '')
