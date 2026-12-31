"""(Re)install mod/pst_encounters into the SANDBOX game with WeiDU, keeping WeiDU's backup folder so a reinstall can
uninstall the previous copy first (deleting pst_encounters/backup stacks the world-script hook; seen 2026-12-17).

  python -I sbinstall.py [COMPONENTS...]     default: 1 (normal); 4 = guaranteed, for tests; 10 = the Mausoleum, 11 = the Hive casters, 12 = the Tenement of Thugs, 13 = the Dustman casters, 14 = the Collector mages, 15 = the Catacombs, 16 = the Trash Warrens thugs, 17 = Ravel's Maze, 18 = the Alley of Dangerous Angles, 19 = the Undersigil, 20 = Curst, 21 = Wererat shamans, 22 = Wererat mages, 23 = Baator and the Outlands, 24 = escaped prisoners, 25 = the Dead Nations
  python -I sbinstall.py --uninstall
"""
import os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
GAME = os.environ.get('XQ_GAME') or os.path.join(ROOT, 'sandbox', 'pstee')  # XQ_GAME: another install to test in
SRC = os.path.join(ROOT, 'mod', 'pst_encounters')
WEIDU = 'E:/pst-mapgen/dl/weidu249/x/WeiDU-Windows/weidu.exe'


def sync():
    dst = os.path.join(GAME, 'pst_encounters')
    for d in os.listdir(dst) if os.path.isdir(dst) else []:
        if d != 'backup':
            p = os.path.join(dst, d)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    shutil.copytree(SRC, dst, dirs_exist_ok=True)


def run(args):
    exe = os.path.join(GAME, 'setup-pst_encounters.exe')
    if not os.path.exists(exe):
        shutil.copy(WEIDU, exe)
    if not os.path.exists(os.path.join(GAME, 'weidu.conf')):
        open(os.path.join(GAME, 'weidu.conf'), 'w').write('lang_dir = en_US\n')
    r = subprocess.run([exe, '--game', '.', '--language', '0', *args, '--no-exit-pause', '--noautoupdate',
                        'pst_encounters/pst_encounters.tp2'], cwd=GAME, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, timeout=900)
    out = r.stdout + r.stderr
    for l in out.splitlines():
        if any(k in l for k in ('INSTALLED', 'REMOVED', 'ERROR', 'Error', 'WARNING', 'FAIL')):
            print(l)
    return r.returncode


ALL = ['25', '24', '23', '22', '21', '20', '19', '18', '17', '16', '15', '14', '13', '12', '11', '10', '4', '3', '2', '1', '0']  # 10 = the Mausoleum, 11 = the Hive casters, 12 = the Tenement of Thugs, 13 = the Dustman casters, 14 = the Collector mages, 15 = the Catacombs, 16 = the Trash Warrens thugs, 17 = Ravel's Maze, 18 = the Alley of Dangerous Angles, 19 = the Undersigil, 20 = Curst, 21 = Wererat shamans, 22 = Wererat mages, 23 = Baator and the Outlands, 24 = escaped prisoners, 25 = the Dead Nations; the frequencies share one SUBCOMPONENT group: WeiDU won't swap them in place

if __name__ == '__main__':
    if sys.argv[1:] == ['--uninstall']:
        sys.exit(run(['--force-uninstall-list', *ALL]))
    run(['--force-uninstall-list', *ALL])
    sync()
    sys.exit(run(['--force-install-list', *(sys.argv[1:] or ['1'])]))
