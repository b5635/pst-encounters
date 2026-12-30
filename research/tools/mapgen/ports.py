"""Collect the ported creature sprites for the Sigil ambush mod from BG2:EE (allowed_creatures.md rows only).

  python -I ports.py        writes mod/pst_encounters/ports/<ID>.INI, the sprite BAMs and the sounds the INI names,
                            and ports/animate_ids.txt (lines the TP2 appends to PST's ANIMATE.IDS)

Floor shadows: BG2/IWD BAMs keep the shadow in palette entry 1, like PST's own. PST:EE clears entry 1 on every cell
whose "has shadow" byte is unset, and only PST's monster_planescape bodies set it, so ported creatures lost their
shadow in a game without Forever's lighting [VERIFIED: D:/pst-ee-forever/src/engine/symbols.h, BAM contact shadows;
seen in game by the owner 2026-12-18]. move_shadow() puts the shadow pixels on a free palette entry (black, alpha
SHADOW_ALPHA) that the engine leaves alone, and lib/bamshadow.tsv lists the entry per BAM in Forever's bamshadow.tsv
format, so Forever's lighting can still hide it and its HD tools see it as shadow. Forever ships that file as its
data/bamshadow_mods.tsv: copy it there again whenever this script changes it.

Rows used (research/creatures/allowed_creatures.md, all listed there with these ids): Yuan-Ti MYU1 0xED00, Yuan-Ti
Elite MYU2 0xED10, Skeleton Monster MSKT 0xEB00, Skeleton Warrior MSKA 0xEB10, Skeleton Fiend MSKB 0xEB20, Orog MNO1
0xE700, Orog Elite MNO2 0xE710, Orog Chieftain MNO3 0xE720, Elemental Earth MEAE 0x7300 / Small MEAS 0x7301, Elemental
Air MAIR 0x7320 / Small MAIS 0x7321 (bg2ee), and Animated Plate Bronze MANI 0xE240 / Dark MAN2 0xE241 / Green MAN3
0xE242 (iwdee only). Same method as tools/portkit.py
(stage 2.1). These files are the games' own; mod/**/ports/ is kept out of git.
Ravel's Maze (component 17) adds the BG2 fire elemental MFIE 0x7310, the IWD fire elemental MELF 0xE24C as the Magma
Elemental, the IWD water elemental MELW 0xE24D, the IWD earth elemental MELE 0xE24B and the Shambling Mound MEAE_SH
0x7302. 0x7302 uses the MEAE BAMs with new_palette=MEAE_SH: the BMP is copied as well, and the shadow palette entries
of the MEAE BAMs (241, 252, 255) are made black with alpha 128 in it; seven one-pixel real colours in those BAMs
become black in the mound, the alternative is no shadow. The other animations that use the BMP are only this one.
The Undersigil (component 19) adds the BG2 Demogorgon MDEM 0x1300 and marilith MTAN 0xE020, and the IWD black,
copper and rhinoceros beetles (MBBM 0xE220, MBET 0xE200, MBRH 0xE230), fire and frost salamanders (MSAL 0xE900,
MSA2 0xE910), minotaur (MMIN 0xE070) and lizard men (MLI2 0xE510, MLIZ 0xE500, MLI3 0xE520).
Baator and the Outlands (component 23) add IWD's Belhifet MBE1 0xE256 (the Horned Devil) and BG2's Raver MRAV 0x7F2E (the
Pit Fiend, as BG2 uses it); their marilith and fire elemental are the ones above.
"""
import os, re, struct, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from ie import Game  # noqa: E402

MOD = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), 'mod', 'pst_encounters')
OUT = os.path.join(MOD, 'ports')
SHADOW_TSV = os.path.join(MOD, 'lib', 'bamshadow.tsv')
SHADOW_ALPHA = 128  # EE BAM V1 palette alpha: 0 counts as opaque, 1..255 as written
PORTS = {0xED00: ('MYU1', 'YUAN_TI', 'bg2ee'), 0xED10: ('MYU2', 'YUAN_TI_ELITE', 'bg2ee'),
         0xEB00: ('MSKT', 'SKELETON', 'bg2ee'), 0xEB10: ('MSKA', 'SKELETON_WARRIOR', 'bg2ee'),
         0xEB20: ('MSKB', 'SKELETON_FIEND', 'bg2ee'),
         0xE700: ('MNO1', 'OROG', 'bg2ee'), 0xE710: ('MNO2', 'OROG_ELITE', 'bg2ee'),
         0xE720: ('MNO3', 'OROG_CHIEFTAIN', 'bg2ee'),
         0x7300: ('MEAE', 'ELEMENTAL_EARTH', 'bg2ee'), 0x7301: ('MEAS', 'ELEMENTAL_EARTH_SMALL', 'bg2ee'),
         0x7320: ('MAIR', 'ELEMENTAL_AIR', 'bg2ee'), 0x7321: ('MAIS', 'ELEMENTAL_AIR_SMALL', 'bg2ee'),
         0xE240: ('MANI', 'ANIMATED_PLATE', 'iwdee'), 0xE241: ('MAN2', 'ANIMATED_PLATE_DARK', 'iwdee'),
         0xE242: ('MAN3', 'ANIMATED_PLATE_GREEN', 'iwdee'),
         0xEA20: ('MSH2', 'SHADOW_LARGE', 'iwdee'),
         0x7302: ('MEAE', 'SHAMBLING_MOUND', 'bg2ee'), 0x7310: ('MFIE', 'ELEMENTAL_FIRE', 'bg2ee'),
         0xE24B: ('MELE', 'ELEMENTAL_EARTH_IWD', 'iwdee'), 0xE24C: ('MELF', 'ELEMENTAL_FIRE_IWD', 'iwdee'),
         0xE24D: ('MELW', 'ELEMENTAL_WATER_IWD', 'iwdee'),
         0x1300: ('MDEM', 'DEMOGORGON', 'bg2ee'), 0xE020: ('MTAN', 'MARILITH', 'bg2ee'),
         0xE220: ('MBBM', 'BEETLE_BLACK', 'iwdee'), 0xE200: ('MBET', 'BEETLE_COPPER', 'iwdee'),
         0xE230: ('MBRH', 'BEETLE_RHINOCEROS', 'iwdee'), 0xE900: ('MSAL', 'SALAMANDER_FIRE', 'iwdee'),
         0xE910: ('MSA2', 'SALAMANDER_FROST', 'iwdee'), 0xE070: ('MMIN', 'MINOTAUR', 'iwdee'),
         0xE510: ('MLI2', 'LIZARD_MAN', 'iwdee'), 0xE500: ('MLIZ', 'LIZARD_MAN_ELITE', 'iwdee'),
         0xE520: ('MLI3', 'LIZARD_KING', 'iwdee'),
         0xE256: ('MBE1', 'BELHIFET', 'iwdee'), 0x7F2E: ('MRAV', 'RAVER', 'bg2ee')}
# Sequences only the other game has: {id: (game, sequences)}. BG2's skeleton warrior has no casting frames (CA cast, SP conjure);
# Icewind Dale's is the same sprite, pixel for pixel, and has them for the body and all three weapon layers.
EXTRA_SEQ = {0xEB10: ('iwdee', ('CA', 'SP'))}


def move_shadow(raw):
    """(new BAM bytes, entry) with the entry-1 shadow moved to a free palette entry; (raw, 0) if the BAM has none."""
    bamc = raw[:4] == b'BAMC'
    d = bytearray(zlib.decompress(raw[12:]) if bamc else raw)
    assert d[:8] == b'BAM V1  ', 'not a BAM V1'
    n, rle = struct.unpack_from('<H', d, 8)[0], d[0xB]
    fe, po = struct.unpack_from('<II', d, 0xC)
    pal = [tuple(d[po + 4 * k:po + 4 * k + 4]) for k in range(256)]  # B G R A
    used, ones = [0] * 256, set()
    for k in range(n):
        w, h, _, _, off = struct.unpack_from('<hhhhI', d, fe + 12 * k)
        comp, i, left = not off >> 31, off & 0x7FFFFFFF, w * h
        while left > 0:  # literal bytes only: a run's count byte is not a colour
            b = d[i]
            if comp and b == rle:
                used[b] += d[i + 1] + 1; left -= d[i + 1] + 1; i += 2
            else:
                used[b] += 1; left -= 1
                if b == 1:
                    ones.add(i)
                i += 1
    if not ones or rle == 1 or pal[1][:3] != (0, 0, 0):  # no shadow, or entry 1 is not black (air elemental)
        return raw, 0
    green = [k for k in range(256) if pal[k][:3] == (0, 255, 0)]  # the first green is the transparent colour
    free = [k for k in range(255, 1, -1) if not used[k] and k not in green]
    assert free, 'no free palette entry'
    e = free[0]
    d[po + 4 * e:po + 4 * e + 4] = bytes((0, 0, 0, SHADOW_ALPHA))
    for i in ones:
        d[i] = e
    out = bytes(d)
    if bamc:
        out = b'BAMCV1  ' + struct.pack('<I', len(out)) + zlib.compress(out, 9)
    return out, e


def main():
    games = {}

    def opened(gid):
        if gid not in games:
            g = Game(gid)
            games[gid] = (g, {n.upper() for n, _ in g.names('WAV')}, [n.upper() for n, _ in g.names('BAM')])
        return games[gid]
    # a sound PST already has keeps PST's version: copying it would overwrite one of PST's own sounds in override
    pst_wav = {n.upper() for n, _ in Game('pstee_clean').names('WAV')}
    for f in os.listdir(OUT) if os.path.isdir(OUT) else []:
        os.remove(os.path.join(OUT, f))
    os.makedirs(OUT, exist_ok=True)
    ids, shadows = [], []
    wavs_written = set()
    for aid, (pre, name, gid) in PORTS.items():
        g, have_wav, bams = opened(gid)
        ini = g.read('%04X' % aid, 'INI')
        open(os.path.join(OUT, '%04X.INI' % aid), 'wb').write(ini)
        text = g.text('%04X' % aid, 'INI')
        nb = 0
        files = [(g, b) for b in bams if b.startswith(pre)]
        if aid in EXTRA_SEQ:
            g2, _, bams2 = opened(EXTRA_SEQ[aid][0])
            have = {b for _, b in files}
            files += [(g2, b) for b in bams2 if b.startswith(pre) and b not in have
                      and b[4:].removesuffix('E')[-2:] in EXTRA_SEQ[aid][1]]
        palshadow = set()
        for src, b in files:
            data, e = move_shadow(src.read(b, 'BAM'))
            open(os.path.join(OUT, b + '.BAM'), 'wb').write(data)
            if e:
                palshadow.add(e)
                if not any(r.startswith(b + '\t') for r in shadows):
                    shadows.append('%s\t%d\t0' % (b, e))
            nb += 1
        m = re.search(r'^new_palette\s*=\s*(\S+)', text, re.M | re.I)
        if m:
            # The engine replaces the whole BAM palette with this BMP. The shadow entry each BAM moved to must be
            # black here too; otherwise it shows in the BMP's colour.
            pal = bytearray(g.read(m.group(1).upper(), 'BMP'))
            o = 14 + struct.unpack_from('<I', pal, 14)[0]
            for e in sorted(palshadow):
                pal[o + 4 * e:o + 4 * e + 4] = bytes((0, 0, 0, SHADOW_ALPHA))
            open(os.path.join(OUT, m.group(1).upper() + '.BMP'), 'wb').write(pal)
        wavs = set()
        for line in text.splitlines():
            if '=' in line:
                for x in line.split('=', 1)[1].split(','):
                    x = x.strip().upper()
                    if x in have_wav and x not in pst_wav:
                        wavs.add(x)
        for w in sorted(wavs):
            if w in wavs_written:  # an older port already names this sound: keep its copy (BG2 Earth, then IWD Earth)
                continue
            wavs_written.add(w)
            open(os.path.join(OUT, w + '.WAV'), 'wb').write(g.read(w, 'WAV'))
        ids.append('0x%04X XQ_%s' % (aid, name))
        print('%04X %s %s: %d BAMs, %d sounds' % (aid, pre, gid, nb, len(wavs)))
    open(os.path.join(OUT, 'animate_ids.txt'), 'w').write('\n'.join(ids) + '\n')
    with open(SHADOW_TSV, 'w', newline='\n') as f:
        f.write('# Planescape Torment Encounters: BG2/IWD creature ports whose floor shadow moved off palette entry 1.\n'
                '# Written by research/tools/mapgen/ports.py; PST:EE Forever ships a copy as data/bamshadow_mods.tsv.\n'
                '# BAM, shadow entry besides 1, entry whose colour stands in for entry 1 (0 = entry 1 is shadow)\n')
        f.write(''.join(r + '\n' for r in shadows))
    print('%d BAMs with their shadow moved -> %s' % (len(shadows), SHADOW_TSV))


if __name__ == '__main__':
    main()
