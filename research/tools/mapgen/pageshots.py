"""In-game screenshots for the mod's HTML pages, taken in the SANDBOX with PST:EE Forever's periodic dev shots
(PSTF_SHOT_DIR, every 400 ms, half size): the Lua test logs "pageshots: want NAME" and the first shot after that
line becomes NAME.bmp.

For every ambush map: one shot at noon and one at midnight (DayNight), camera on the party start.
For every encounter group: its core members created on the map's own spawn points, one shot a second later.
Shots go to E:/pst-mapgen/pages/shots/ (full-size BMP), named day_AR95xx, night_AR95xx, enc_NN.

  python -I pageshots.py [--run]     write tests/pageshots.lua (and run it with sbrun.py)
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mapset, modgen

SHOTS = 'E:/pst-mapgen/pages/shots'
LUA = 'E:/pst-mapgen/tests/pageshots.lua'


GROUPS = False  # encounter shots: off, the creatures don't come out reliably (turn-based mode takes over)


def steps():
    """Day first (maps, then the groups that come by day), then night (maps, then the night groups). The time is set
    before the party enters an area, and Explore() lifts the fog so the whole screen shows."""
    maps = [json.load(open(f'{modgen.BUILD}/{m[0]}/{m[0]}.json')) for m in mapset.maps()]
    out = []  # (lua on arrival, shot name, wait ms before the shot, cleanup lua)

    def ev(a):
        return f"C:Eval('{a}')"

    def visit(m, extra='', shot=None, wait=3500, clean='', view=None):
        x, y = m['start']
        vx, vy = view or (x, y)
        out.append((ev(f'TeleportParty("{m["area"]}",[{x}.{y}],0)'), None, 6000, ''))
        if shot and shot.startswith('enc_'):
            out.append((ev('SetGlobal("XQ_CLEAN","GLOBAL",0)'), None, 600, ''))
        out.append((f"{ev('Explore()')} {extra} {ev(f'MoveViewPoint([{vx}.{vy}],INSTANT)')}", shot, wait, clean))

    def groups(night):
        import random
        for i, g in enumerate(modgen.G):
            gid, gate = g['id'], g['gate']
            if (gate == 'night') != night:
                continue
            core = modgen.roll(g, 8, random.Random(gid))  # one level-8 roll stands for the group
            m = maps[i % len(maps)]
            x, y = m['start']
            import math  # a ring around the party, on screen with it
            pts = [(x + int(150 * math.cos(2 * math.pi * k / len(core))), y + int(100 * math.sin(2 * math.pi * k / len(core))))
                   for k in range(len(core))]
            cx = sum(p[0] for p in pts) // len(pts); cy = sum(p[1] for p in pts) // len(pts)
            # XQ_CLEAN=1 makes every XQ creature destroy itself (the mod's AI, modgen.BAF_COMMON): on during
            # everything but the group's own picture, so no group is left to attack the party later
            mk = ' '.join(ev(f'CreateCreature("{c}",[{p[0]}.{p[1]}],0)') for c, p in zip(core, pts))
            clean = ev('SetGlobal("XQ_CLEAN","GLOBAL",1)')
            visit(m, mk, f'enc_{gid:02d}', 2500, clean, (x, y))

    out.append((ev('SetGlobal("XQ_CLEAN","GLOBAL",1)'), None, 300, ''))
    for night, hour in ((False, 12), (True, 0)):
        out.append((ev(f'DayNight({hour})'), None, 1000, ''))
        for m in maps:
            visit(m, shot=f'{"night" if night else "day"}_{m["area"]}')
        if GROUPS:
            groups(night)
    return out


def lua():
    st = steps()
    L = ['-- written by research/tools/mapgen/pageshots.py', 'local function note(s) PSTF_Note(s) end',
         'local t0, ts, step = Infinity_GetClockTicks(), 0, 0', 'local S = {}']
    for a, shot, wait, clean in st:
        L.append(f'S[#S + 1] = {{function() {a} end, {json.dumps(shot) if shot else "nil"}, {wait}, '
                 f'function() {clean} end}}')
    L.append(f'''function pstfDlgTest()
  local now = Infinity_GetClockTicks()
  if step == 0 then
    if now - t0 > 3000 then step = 1 S[1][1]() ts = now end
    return
  end
  local s = S[step]
  if now - ts < s[3] then return end
  if s[2] then note('pageshots: want ' .. s[2]) end
  s[4]()
  step = step + 1
  if step > #S then note('pageshots: test: ok') pstfDlgTest = nil return end
  S[step][1]() ts = now
end''')
    open(LUA, 'w').write('\n'.join(L) + '\n')
    return len(st)


def pick():
    import re, shutil
    log = r'D:\pst-encounters\sandbox\pstee\pst_forever\logs\pst_forever.log'
    want = None
    n = 0
    for f in os.listdir(SHOTS):
        if f.endswith('.bmp'):
            os.remove(f'{SHOTS}/{f}')
    for line in open(log, encoding='utf-8', errors='replace'):
        m = re.search(r'pageshots: want (\w+)', line)
        if m:
            want = m.group(1)
            continue
        m = re.search(r'dev: shot (\S+) ok', line)
        if m and want:
            shutil.copy(m.group(1), f'{SHOTS}/{want}.bmp')
            want = None
            n += 1
    print('picked', n, 'shots')


if __name__ == '__main__':
    os.makedirs(SHOTS, exist_ok=True)
    n = lua()
    print(LUA, n, 'steps')
    if '--run' in sys.argv:
        raw = SHOTS + '/raw/'
        if os.path.isdir(raw):
            for f in os.listdir(raw):
                os.remove(raw + f)
        os.makedirs(raw, exist_ok=True)
        subprocess.run([sys.executable, '-I', os.path.join(HERE, 'sbrun.py'), '000000202', LUA,
                        '--until', 'pageshots: test: ok|TEST FAIL', '--timeout', '900',
                        '--env', f'PSTF_SHOT_DIR={raw}', 'PSTF_SHOT_EVERY_MS=400', 'PSTF_TBC_NOFIGHT=1'], check=True)
        pick()

