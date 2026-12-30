"""Pictures of the mod's creatures as the game draws them: one standing frame each, with the creature's own colours.

  python -I cresprites.py [OUT_DIR]      every creature in modgen.C -> OUT_DIR/<RES>.png (default E:/pst-mapgen/pages/cre)

PST creatures (animation 0xF000 + n): RESDATA.INI section [n] names the stand animation; the BAM is that name + 'B'
(the C/D first letter swapped when the other one exists). Read from the clean PST:EE install (pstee_clean), decoded
with PST:EE Forever's decoder (read only).
Per-creature colours: the BAM's palette blocks 4..7 (entries 128..255) that hold key ramps are replaced by the PAL32.BMP
rows named by CRE bytes 0x2C..0x2F (PST:EE Forever docs/HIRES_PLAN.md and tools/hires/recolor_sim.py; the block test
is Forever's sprites.regions). Palette entry 0 is transparent, 1 the floor shadow (drawn at half strength).
Ported creatures: the yuan-ti from their BG2 BAMs in the mod's ports folder; golem (split into pieces in
BG2) from the stitched stills made by hd_sprites.py.
"""
import io, os, re, struct, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
# PST:EE Forever's checkout (github.com/b5635/pst-ee-forever): PST_FOREVER_DIR, or a folder next to this repo
FOREVER = os.environ.get('PST_FOREVER_DIR') or os.path.join(os.path.dirname(os.path.abspath(os.path.join(HERE, '..', '..', '..'))), 'pst-ee-forever')
sys.path.insert(0, os.path.join(FOREVER, 'tools', 'sprite_depth'))
import ie, cre, modgen  # noqa: E402
import sprite_depth as SD  # noqa: E402

PORTS = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'mod', 'pst_encounters', 'ports'))
STILLS = 'E:/pst-mapgen/hd_sprites/stills_golem_otyugh.png'
PORTED = {0xED00: ('bam', 'MYU1SD', 1), 0xED10: ('bam', 'MYU2SD', 1),
          # e000 types: SD is the stand sequence, cycle 1 a three-quarter view; 7000 types: G1 cycles 9-17 are the stand
          0xEB00: ('bam', 'MSKTSD', 2), 0xEB10: ('bam', 'MSKASD', 1), 0xEB20: ('bam', 'MSKBSD', 1),
          0xE700: ('bam', 'MNO1SD', 1), 0xE710: ('bam', 'MNO2SD', 1), 0xE720: ('bam', 'MNO3SD', 1),
          0xE240: ('bam', 'MANISD', 1), 0xE241: ('bam', 'MAN2SD', 1), 0xE242: ('bam', 'MAN3SD', 1),
          0xEA20: ('bam', 'MSH2SD', 1),
          0x7300: ('bam', 'MEAEG1', 10),
          0x7301: ('bam', 'MEASG1', 10), 0x7320: ('bam', 'MAIRG1', 10), 0x7321: ('bam', 'MAISG1', 10),
          0x7302: ('bam', 'MEAEG1', 10), 0x7310: ('bam', 'MFIEG1', 10),
          0xE24B: ('bam', 'MELESD', 1), 0xE24C: ('bam', 'MELFSD', 1), 0xE24D: ('bam', 'MELWSD', 1),
          # Undersigil (component 19)
          0xE020: ('bam', 'MTANSD', 1), 0xE220: ('bam', 'MBBMSD', 1), 0xE200: ('bam', 'MBETSD', 1),
          0xE230: ('bam', 'MBRHSD', 1), 0xE900: ('bam', 'MSALSD', 1), 0xE910: ('bam', 'MSA2SD', 1),
          0xE070: ('bam', 'MMINSD', 1), 0xE510: ('bam', 'MLI2SD', 1), 0xE500: ('bam', 'MLIZSD', 1),
          0xE520: ('bam', 'MLI3SD', 1),
          # Baator (component 23)
          0xE256: ('bam', 'MBE1SD', 1), 0x7F2E: ('bam', 'MRAVG1', 10)}
# Demogorgon is split into four quadrant BAMs; all four are drawn together, as sprites.py does for multi_new.
MULTI = {0x1300: (['MDEMG11', 'MDEMG12', 'MDEMG13', 'MDEMG14'], 20)}
# Ravel's Maze: MEAE_SH is the shambling mound's palette BMP; the BAMs are the Earth Elemental's MEAE set.
PALETTE = {0x7302: 'MEAE_SH.BMP'}
CYCLE = 1  # stand animations have 5 cycles: 0 faces the camera, 4 faces away; 1 is a three-quarter view
G = ie.Game('pstee_clean')
_resdata = None
_pal32 = None


def resdata():
    global _resdata
    if _resdata is None:
        txt = G.read('RESDATA', 'INI').decode('latin-1')
        _resdata, cur = {}, None
        for line in txt.splitlines():
            m = re.match(r'\s*\[(\d+)\]', line)
            if m:
                cur = int(m.group(1)); _resdata[cur] = {}
            elif cur is not None and '=' in line:
                k, v = line.split('=', 1)
                _resdata[cur][k.strip().lower()] = v.split('//')[0].strip()
    return _resdata


def regions(pal):
    """Forever's sprites.regions: which 32-entry blocks are key ramps the engine recolours."""
    reg = np.zeros(256, np.uint8)
    for k in range(1, 8):
        p = pal[32 * k:32 * k + 32].astype(int)
        m = p.max(1)
        tail = p[8:] > m[8:, None] // 2
        if ((np.diff(m) <= 0).all() and m[8] > m[31] + 60 and (tail == tail[0]).all() and 0 < tail[0].sum() < 3
                and p[8:][~tail].max() <= 8):
            reg[32 * k:32 * k + 32] = k
    return reg


def pal32():
    global _pal32
    if _pal32 is None:
        _pal32 = np.asarray(Image.open(io.BytesIO(G.read('PAL32', 'BMP'))).convert('RGB'))
    return _pal32


def port_bam(fname):
    """A port BAM with its floor shadow back on entry 1 (ports.py moves it; lib/bamshadow.tsv says where)."""
    bam = SD.decode_bam(open(os.path.join(PORTS, fname), 'rb').read())
    tsv = os.path.join(os.path.dirname(PORTS), 'lib', 'bamshadow.tsv')
    rows = [l.split('\t') for l in open(tsv).read().splitlines() if l and l[0] != '#'] if os.path.exists(tsv) else []
    moved = {r[0].upper(): int(r[1]) for r in rows}
    if fname[:-4].upper() in moved:
        SD.normalise_shadow(bam, moved[fname[:-4].upper()], 0)
    return bam


def port_palette(name, base):
    """A port's new_palette BMP (RGB), with the BAM palette after its last colour."""
    d = open(os.path.join(PORTS, name), 'rb').read()
    o = 14 + struct.unpack_from('<I', d, 14)[0]
    n = min(256, (struct.unpack_from('<I', d, 10)[0] - o) // 4)
    p = np.frombuffer(d, np.uint8, n * 4, o).reshape(n, 4)[:, [2, 1, 0]]
    return np.concatenate([p, base[len(p):]]) if len(p) < 256 else p


def frame_img(bam, cycle, pal):
    fs = bam.cycle_frames(cycle) if callable(bam.cycle_frames) else bam.cycle_frames[cycle]
    f = bam.frames[fs[0]]
    idx = np.asarray(f.idx).reshape(f.h, f.w)
    a = np.full(idx.shape, 255, np.uint8)
    a[idx == 0] = 0
    a[idx == 1] = 110  # floor shadow
    rgb = pal[idx].astype(np.uint8)
    rgb[idx == 1] = 0
    return Image.fromarray(np.dstack([rgb, a]), 'RGBA')


def stack(bams, cycle):
    """Frames of several BAMs (body, then layers) drawn over each other by their centre points."""
    parts = []
    for b in bams:
        fs = b.cycle_frames(cycle) if callable(b.cycle_frames) else b.cycle_frames[cycle]
        parts.append((frame_img(b, cycle, b.palette), b.frames[fs[0]]))
    x0 = min(-f.cx for _, f in parts); y0 = min(-f.cy for _, f in parts)
    x1 = max(f.w - f.cx for _, f in parts); y1 = max(f.h - f.cy for _, f in parts)
    out = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0))
    for im, f in parts:
        out.alpha_composite(im, (-f.cx - x0, -f.cy - y0))
    return out


def pst_bam(anim):
    sec = resdata().get(anim - 0xF000, {})
    base = sec.get('stand') or sec.get('stance') or sec.get('walk')
    if not base:
        return None
    for name in (base + 'b', ('d' if base[0] in 'cC' else 'c') + base[1:] + 'b'):
        d = G.read(name.upper(), 'BAM')
        if d:
            return name.upper(), SD.decode_bam(d)
    return None


def render_cre(c):
    d = cre.parse(G, c['tpl'])
    anim = c['anim'] or d['animation_id']
    note = ''
    if anim in MULTI:
        names, cyc = MULTI[anim]
        bams = [port_bam(n + '.BAM') for n in names]
        im = stack(bams, cyc)
        im = im.crop(im.getbbox())
        return im.resize((im.width * 3, im.height * 3), Image.NEAREST), f'BG2 sprite {names[0]} (4 parts)', None
    if anim in PORTED:
        p = PORTED[anim]
        if p[0] == 'still':
            im = Image.open(STILLS).convert('RGBA').crop(p[1])
            a = np.asarray(im).copy()
            bg = a[2, 2, :3].astype(int)  # the stills sit on one flat colour: key it out
            a[np.abs(a[..., :3].astype(int) - bg).max(2) < 14, 3] = 0
            im = Image.fromarray(a, 'RGBA')
            return im.crop(im.getbbox()), 'BG2 sprite, x4 HD still', None
        bam = port_bam(p[1] + '.BAM')
        if anim in PALETTE:
            bam.palette = port_palette(PALETTE[anim], bam.palette)
        layers = [bam]
        lay = os.path.join(PORTS, p[1][:4] + (c.get('wanim') or ' ')[0] + p[1][4:] + '.BAM')
        if c.get('wanim') and os.path.exists(lay):  # the weapon layer the engine picks from the item's code
            layers.append(port_bam(os.path.basename(lay)))
        im = stack(layers, p[2])
        im = im.crop(im.getbbox())
        src = 'IWD' if p[1][:4] in ('MANI', 'MAN2', 'MAN3', 'MELE', 'MELF', 'MELW', 'MBE1') else 'BG2'
        return im.resize((im.width * 3, im.height * 3), Image.NEAREST), f'{src} sprite {p[1]}', None
    got = pst_bam(anim)
    if not got:
        return None, f'no stand animation for 0x{anim:04X}', None
    name, bam = got
    pal = bam.palette.copy()
    reg = regions(pal)
    cols = c.get('colors') or d['colors'][:4]
    used = []
    for k in range(4, 8):
        if (reg[32 * k:32 * k + 32] == k).any():
            pal[32 * k:32 * k + 32] = pal32()[cols[k - 4]]
            used.append(cols[k - 4])
    im = frame_img(bam, min(CYCLE, len(bam.cycles) - 1), pal)
    im = im.crop(im.getbbox())
    if used:
        note = 'recoloured with PAL32 rows ' + ', '.join(map(str, used))
    return im.resize((im.width * 3, im.height * 3), Image.NEAREST), f'{name} (0x{anim:04X})', note


def render(res):
    return render_cre(modgen.C[res])


def game_render(tpl):
    """An unmodified creature from the clean game's own CRE files."""
    return render_cre({'tpl': tpl, 'anim': None})


def main(out):
    os.makedirs(out, exist_ok=True)
    info = {}
    for res in modgen.C:
        im, src, note = render(res)
        if im is None:
            print(res, src)
            continue
        im.save(os.path.join(out, res + '.png'))
        info[res] = (src, note)
        print(res, src, note or '')
    return info


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'E:/pst-mapgen/pages/cre')
