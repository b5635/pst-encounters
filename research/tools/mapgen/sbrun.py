"""Run the SANDBOX game (sandbox/pstee, never a real install) into a save and a Lua test, like PST:EE Forever's
tools/launch.ps1 but pointed at the sandbox: Baldur.lua 'Last Save PST' = the save, PSTF_AUTOLOAD=1, PSTF_RUN_LUA=file,
then wait for the Lua test to print '<tag>: ok' or 'TEST FAIL' in pst_forever/logs/pst_forever.log, close the game we
started (by PID) and print the dev/lua lines.

The sandbox keeps every Forever feature off. The PSTF_* test functions and the test timer only load with [tbc] enabled
and [dialogue] rolls, so those two are switched on for the run and the ini is put back afterwards. Turn-based stays off.

  python -I sbrun.py SAVE_PREFIX TEST.lua [--until REGEX] [--timeout 180] [--env K=V ...]
"""
import argparse, os, re, subprocess, sys, time

GAME = r'D:\pst-encounters\sandbox\pstee'
DOCS = os.path.join(os.path.expanduser('~'), 'Documents', 'PST Encounters Sandbox')
LOG = os.path.join(GAME, 'pst_forever', 'logs', 'pst_forever.log')
INI = os.path.join(GAME, 'pst_forever', 'pst_forever.ini')
TEST_KEYS = {('tbc', 'enabled'), ('dialogue', 'rolls')}


def with_test_keys(text):
    out, sec = [], ''
    for l in text.splitlines(keepends=True):
        m = re.match(r'\[(\w+)\]', l)
        if m:
            sec = m[1]
        m = re.match(r'(\w+)(\s*=\s*)0(\s*)$', l)
        out.append(f'{m[1]}{m[2]}1{m[3]}' if m and (sec, m[1]) in TEST_KEYS else l)
    return ''.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('save'); ap.add_argument('lua')
    ap.add_argument('--until', default=r'test: ok|TEST FAIL')
    ap.add_argument('--timeout', type=int, default=180)
    ap.add_argument('--env', nargs='*', default=[])
    a = ap.parse_args()
    saves = sorted((d for d in os.listdir(os.path.join(DOCS, 'save')) if d.startswith(a.save)))
    if not saves:
        sys.exit(f'no save {a.save}* in {DOCS}\\save')
    ini = os.path.join(DOCS, 'Baldur.lua')
    lines = [l for l in open(ini, encoding='utf-8').read().splitlines()
             if not l.startswith("SetPrivateProfileString('Game Options','Last Save PST',")]
    lines.append(f"SetPrivateProfileString('Game Options','Last Save PST','{saves[0]}')")
    open(ini, 'w', encoding='utf-8', newline='\r\n').write('\n'.join(lines) + '\n')
    if os.path.exists(LOG):
        os.remove(LOG)
    env = dict(os.environ, PSTF_AUTOLOAD='1', PSTF_RUN_LUA=os.path.abspath(a.lua), PSTF_DLG_TEST='1')
    for kv in a.env:
        k, v = kv.split('=', 1)
        env[k] = v
    ini_before = open(INI, 'rb').read()
    open(INI, 'wb').write(with_test_keys(ini_before.decode('utf-8')).encode('utf-8'))
    try:
        run(a, env, saves[0])
    finally:
        open(INI, 'wb').write(ini_before)


def run(a, env, save):
    p = subprocess.Popen([os.path.join(GAME, 'Torment.exe')], cwd=GAME, env=env)
    print(f'sbrun: pid {p.pid}, save {save}', flush=True)
    state, t0 = 'timeout', time.time()
    try:
        while time.time() - t0 < a.timeout:
            time.sleep(0.5)
            if p.poll() is not None:
                state = f'exited ({p.returncode})'; break
            if not os.path.exists(LOG):
                continue
            t = open(LOG, encoding='utf-8', errors='replace').read()
            if 'dev: autoload: FAILED' in t:
                state = 'autoload failed'; break
            if re.search(r'lua error|CRASH \(', t):
                state = 'lua error'; break
            if re.search(a.until, t):
                state = 'done'; break
    finally:
        if p.poll() is None:
            p.kill()
    if os.path.exists(LOG):
        for l in open(LOG, encoding='utf-8', errors='replace'):
            if re.search(r' (dev|lua|lua note|CRASH[^:]*|hires): ', l) and 'dev: shot' not in l:
                print('  ' + l.rstrip())
    print('sbrun:', state)


if __name__ == '__main__':
    main()
