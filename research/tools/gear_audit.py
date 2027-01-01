"""gear_audit.py - what the mod's monsters are immune to, read from the files of an installed game, against GEAR in modgen.py.

  python -I research/tools/gear_audit.py [GAME FOLDER]    one line per creature, PROBLEM lines, exit code 1 if there are any

Checks: the item sits in the slot, is undroppable and hidden and blocks what the table says; the resistance bytes; the burning weapons;
and that boss loot (items=) is there and can be dropped. Reads only. The default folder is the owner's GOG install."""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, 'mapgen'), HERE]
import modgen as M
from ie import Game
from cre import SLOT_NAMES

folder = sys.argv[1] if len(sys.argv) > 1 else r'C:\GOG Games\Planescape Torment - Enhanced Edition'
clean, bad = Game('pstee_clean'), []
over = {f.upper(): os.path.join(folder, 'override', f) for f in os.listdir(os.path.join(folder, 'override'))}


def load(name, ext):
    p = over.get(f'{name}.{ext}'.upper())
    return open(p, 'rb').read() if p else clean.read(name, ext)


def item(name):
    """(droppable, displayable, [(opcode, param1, param2)] worn, the same on a hit)"""
    b = load(name, 'ITM')
    flags, = struct.unpack_from('<I', b, 0x18)
    ab, n, fx, first, worn = struct.unpack_from('<IHIHH', b, 0x64)
    get = lambda i: (struct.unpack_from('<H', b, fx + 48 * i)[0], *struct.unpack_from('<ii', b, fx + 48 * i + 4))
    hit = [get(j) for i in range(n) for j in range(struct.unpack_from('<H', b, ab + 56 * i + 32)[0], sum(struct.unpack_from('<HH', b, ab + 56 * i + 30)))]
    return bool(flags & 4), bool(flags & 8), [get(first + i) for i in range(worn)], hit


def creature(name):
    b = load(name, 'CRE')
    slots, items, _n = struct.unpack_from('<III', b, 0x2B8)
    has = {}
    for i, s in enumerate(SLOT_NAMES):
        k, = struct.unpack_from('<h', b, slots + 2 * i)
        if k >= 0: has[s] = b[items + 20 * k:items + 20 * k + 8].split(b'\0')[0].decode().upper()
    return b, has


missing = 0
for res, c in sorted(M.C.items()):
    if f'{res}.CRE' not in over:
        missing += 1
        continue
    b, has = creature(res)
    worn = {s: i for s, i in has.items() if not s.startswith(('Inv', 'Quick', 'Weapon'))}
    g, x = c.get('gear', {}), c['extra']
    want = [i for i in (g.get('imm'), g.get('mind'), M.GEAR_REGEN if g.get('regen') else None) if i]
    for i in want:
        if i not in worn.values(): bad.append(f'{res}: does not wear {i}, has {has}')
        else:
            drop, shown, eq, _ = item(i)
            if drop or shown: bad.append(f'{res}: {i} can be dropped or seen')
            if i in M.GEAR_ITEMS:
                blocks = {p2 for op, _p1, p2 in eq if op == 101}
                if blocks != set(M.GEAR_ITEMS[i][0]): bad.append(f'{i}: blocks {sorted(blocks)}')
                if any(op == 120 for op, *_ in eq): bad.append(f'{i}: still has PLUS1IM\'s immunity')
    if g.get('wpn') and (has.get('Weapon1') != g['wpn'] or 12 not in [h[0] for h in item(g['wpn'])[3]]): bad.append(f'{res}: weapon {has.get("Weapon1")}')
    for k, v in x.items():
        got, = struct.unpack_from('<b', b, M.EXTRA[k][0])
        if got != v: bad.append(f'{res}: {k} {got}, not {v}')
    for i in c['items']:
        if i not in has.values(): bad.append(f'{res}: {i} is not in the inventory')
        elif not item(i)[0]: bad.append(f'{res}: {i} cannot be dropped')
    if g or x or c['items']:
        print(f'{res:9}{c["name"]:26}{" ".join(want):18}', ' '.join(f'{k[4:]} {v}' for k, v in x.items()), '| loot ' + ' '.join(c['items']) if c['items'] else '')
print(f'{missing} creatures are not in this install (their component is not chosen)')
for p in bad: print('PROBLEM', p)
print('gear audit:', f'{len(bad)} problems' if bad else 'ok')
sys.exit(bool(bad))
