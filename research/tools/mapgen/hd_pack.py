"""The two optional HD downloads of the Planescape Torment Encounters mod, for players who use PST:EE Forever:

  pst_encounters-hd-areas.zip      x4 TIS + PVRZ pages of the mod's ambush maps    -> <game>/pst_forever/assets/hires/
  pst_encounters-hd-creatures.zip  .HDS sprites of the creatures the mod ports    -> <game>/pst_forever/assets/hires/sprites/

Each zip unzips into the game folder, like Forever's own packs. Only what the mod uses goes in: the areas the mod
installs (mod/pst_encounters/areas/*.ARE) and the port animations of the mod's creatures
(modgen.C). Everything else that was upscaled stays out.

  python -I hd_pack.py                 build both zips into E:/pst-mapgen/dist/
  python -I hd_pack.py --import        and import them into the asset repo (E:/pst-ee-forever-assets, packs/)

Sources: E:/pst-mapgen/mod_build/<AREA>/hd/ (areagen.py) and E:/pst-mapgen/hd_sprites/out/ (hd_sprites.py).
"""
import argparse, os, re, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import modgen  # noqa: E402

MOD = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'mod', 'pst_encounters'))
BUILD = 'E:/pst-mapgen/mod_build'
SPRITES = 'E:/pst-mapgen/hd_sprites/out'
DIST = 'E:/pst-mapgen/dist'
ASSETS = 'E:/pst-ee-forever-assets'
HIRES = 'pst_forever/assets/hires'
DATE = (2026, 12, 17, 0, 0, 0)  # fixed, so the same files make the same zip
PACKS = {'areas': ('pst-encounters-hd-areas', 'pst_encounters-hd-areas.zip'),
         'creatures': ('pst-encounters-hd-creatures', 'pst_encounters-hd-creatures.zip')}


def area_files():
    areas = sorted(f[:-4].upper() for f in os.listdir(os.path.join(MOD, 'areas')) if f.upper().endswith('.ARE'))
    out = []
    for ar in areas:
        d = os.path.join(BUILD, ar, 'hd')
        names = sorted(os.listdir(d)) if os.path.isdir(d) else []
        if f'{ar}.TIS' not in names:
            sys.exit(f'{ar}: no HD tileset in {d} (areagen.py --tiles)')
        out += [(os.path.join(d, f), f'{HIRES}/{f}') for f in names]
    return areas, out


def port_families():
    """{animation id: resref} of the ports the mod's creatures use. All of modgen.C, not only the ambush groups:
    Undersigil, Ravel's Maze, Baator and the other parts spawn creatures that are in no group."""
    ids = {c['anim'] for c in modgen.C.values() if c.get('anim') is not None}
    fam = {}
    for ini in os.listdir(os.path.join(MOD, 'ports')):
        if not ini.upper().endswith('.INI'):
            continue
        aid = int(ini[:-4], 16)
        m = re.search(r'^resref=(\w+)', open(os.path.join(MOD, 'ports', ini), encoding='latin-1').read(), re.M)
        if aid in ids and m:
            fam[aid] = m.group(1).upper()
    return fam


def empty_bam(name):
    sys.path.insert(0, 'D:/pst-ee-forever/tools/sprite_depth')
    import sprite_depth as SD
    b = SD.decode_bam(open(os.path.join(MOD, 'ports', name + '.BAM'), 'rb').read())
    return all(f.w <= 8 and f.h <= 8 for f in b.frames)  # Forever's sprites.jobs() makes no clips for these


def creature_files():
    fam = port_families()
    bams = sorted(f[:-4].upper() for f in os.listdir(os.path.join(MOD, 'ports')) if f.upper().endswith('.BAM'))
    out, missing = [], []
    for res in sorted(set(fam.values())):
        for b in (b for b in bams if b.startswith(res)):
            p = os.path.join(SPRITES, b + '.HDS')
            if not os.path.exists(p) and empty_bam(b):
                continue  # BG2 placeholder animations (6x6 frames): no clips, nothing to draw in HD
            (out.append((p, f'{HIRES}/sprites/{b}.HDS')) if os.path.exists(p) else missing.append(b))
    return fam, out, missing


def write_zip(path, files):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path + '.part', 'w') as zf:
        for src, arc in files:
            zi = zipfile.ZipInfo(arc, DATE)
            zi.compress_type = zipfile.ZIP_STORED  # PVRZ and HDS are compressed already
            zi.external_attr = 0o644 << 16
            with open(src, 'rb') as f:
                zf.writestr(zi, f.read())
    os.replace(path + '.part', path)
    print(f'{path}: {len(files)} files, {os.path.getsize(path) / 1e6:.1f} MB')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--import', dest='imp', action='store_true', help='import the zips into the asset repo')
    ap.add_argument('--allow-missing', action='store_true', help='build the creature zip even if some BAMs lack an .HDS')
    a = ap.parse_args()
    areas, af = area_files()
    print(f'areas in the mod: {len(areas)}')
    fam, cf, missing = creature_files()
    print('ported creatures in use: ' + ', '.join(f'0x{k:04X} {v}' for k, v in sorted(fam.items())))
    if missing:
        print(f'{len(missing)} BAMs have no .HDS yet: {" ".join(missing[:12])}{" ..." if len(missing) > 12 else ""}')
        if not a.allow_missing:
            sys.exit('run hd_sprites.py up / build first, or pass --allow-missing')
    built = {}
    for kind, files in (('areas', af), ('creatures', cf)):
        pack, name = PACKS[kind]
        built[pack] = os.path.join(DIST, name)
        write_zip(built[pack], files)
    if a.imp:
        for pack, z in built.items():
            subprocess.run([sys.executable, '-I', os.path.join(ASSETS, 'tools', 'import_zip.py'), z, '--pack', pack],
                           check=True)


if __name__ == '__main__':
    main()
