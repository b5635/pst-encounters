"""Update PST:EE Forever inside the SANDBOX game from the Forever checkout's build (read-only source), the same file list
as D:/pst-ee-forever/tools/deploy.ps1 (which targets the owner's live game, so it is not run). Needed for the HD-area
test: the sandbox's 2026-12-01 DLL has no hires module.

  python -I sb_forever.py
"""
import glob, os, shutil, subprocess

SRC = r'D:\pst-ee-forever'
GAME = r'D:\pst-encounters\sandbox\pstee'


def cp(pattern, dst):
    os.makedirs(dst, exist_ok=True)
    for f in glob.glob(os.path.join(SRC, pattern)):
        if os.path.isfile(f):
            shutil.copy(f, dst)


def main():
    for f in ('version.dll', 'pst_forever.dll', 'pst_forever_config.exe'):
        shutil.copy(os.path.join(SRC, 'build', 'Release', f), GAME)
    d = os.path.join(GAME, 'pst_forever')
    cp(r'sounds\*.wav', os.path.join(d, 'sounds'))
    cp(r'data\vfxlight.tsv', os.path.join(d, 'assets', 'vfx'))
    cp(r'data\vfxglow.tsv', os.path.join(d, 'assets', 'vfx'))
    cp(r'data\pvrz_warm.txt', os.path.join(d, 'assets'))
    cp(r'data\bamshadow.tsv', os.path.join(d, 'assets', 'sprites'))
    cp(r'data\shadowbody\*.DEP', os.path.join(d, 'assets', 'sprites', 'body'))
    cp(r'data\arealights.tsv', os.path.join(d, 'assets', 'lighting'))
    cp(r'data\animlights.tsv', os.path.join(d, 'assets', 'lighting'))
    cp(r'data\d20_numbers.bin', os.path.join(d, 'assets', 'dice'))
    cp(r'data\hitmat.2da', os.path.join(d, 'assets', 'gore'))
    cp(r'data\hitarmor.tsv', os.path.join(d, 'assets', 'gore'))
    for f in ('statusfx_atlas.bin', 'vfx_atlas.bin', 'spellwarp.tsv'):
        cp('data\\' + f, os.path.join(d, 'assets', 'statusfx'))
    cp(r'data\menu\*', os.path.join(d, 'assets', 'menu'))
    cp(r'data\ui\*', os.path.join(d, 'assets', 'ui'))
    cp(r'data\config_media\*', os.path.join(d, 'config_media'))
    cp(r'data\override\*', os.path.join(GAME, 'override'))
    r = subprocess.run([os.path.join(GAME, 'pst_forever_config.exe'), '--upgrade', '--game', GAME], cwd=GAME)
    print('ini upgrade exit', r.returncode)


if __name__ == '__main__':
    main()
