"""What the mod holds right now, read from modgen.py: use it to find the code of a creature or group before an edit.

  python -I research/tools/roster.py            every creature: code, name, stats, weapon, where it comes, spells
  python -I research/tools/roster.py orog       only lines with this text (code, name, group)
  python -I research/tools/roster.py groups     every ambush group: id, chance, when it comes, what it is made of
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mapgen'))
import modgen as m  # noqa: E402


def where(res):
    """The groups or areas a creature comes in."""
    out = [f'{g["name"]} ({g["id"]})' for g in m.G if res in m.members(g)]
    for ar, t in m.TOMB.items():
        if any(e[0] == res for _, g in t['groups'] for e in g if not isinstance(e, str)) or any(e[0] == res for e in t['trap']):
            out.append(f'Mausoleum {ar}')
    if res in m.HIVE_CRE:
        out.append('Hive thugs')
    if res in m.DUST_CRE:
        out.append('Dustmen')
    for ar, changes in m.DUST_ARE.items():
        if any(new == res for _, new, _, _ in changes):
            out.append(f'Mortuary yard ({ar})')
    if res in m.COLL_CRE:
        out.append('generic Collectors (Hive streets)')
    for ar, t in m.TENEMENT.items():
        if any(e[1] == res for e in t['replace']) or any(g[0] == res for g in t['groups']):
            out.append(f'Tenement {ar}')
    for ar, spots in m.CAT_SPAWN.items():
        if any(e[0] == res for e in spots):
            out.append(f'Catacombs {ar}')
    for ar in sorted({ar for ar, _old, new, _x, _y, _face in m.CAT_ARE_REPLACE if new == res}):
        out.append(f'Catacombs {ar}')
    if res in m.CAT_VARG_POOL:
        out.append('Varg packs (AR1400)')
    if res in m.TRASH_CRE:
        out.append('Trash Warrens thugs (AR0108)')
    if res in m.VILLAGE_CRE:
        out.append('Village mage spawns (AR0109)')
    if res in m.RAVEL_CRE:
        out.append("Ravel's Maze (AR0610)")
    if res in m.ALLEY_CRE:
        out.append('Alley of Dangerous Angles (AR0301)')
    if res in m.UNDER_CRE:
        out.append('Undersigil (AR2000)')
    for ar, reps in m.CURST_ARE.items():
        if any(new == res for _, new, _, _ in reps):
            out.append(f'Curst {ar}')
    for ar, t in m.CURST_ADD.items():
        if any(cre == res for cre, _, _, _ in t['spots']):
            out.append(f'Curst {ar} (near Trias)')
    if res in m.WRAT_CRE:
        out.append(f'Warrens of Thought (AR1600)')
    if res in m.ESC_CRE:
        out.append('Curst Underground (AR0708)')
    if res in m.DEAD_CRE:
        out.append('Dead Nations (AR1500)')
    if res in m.WRMG_CRE:
        out.append(f"Lothar's dungeon (AR0508)")
    if any(res in codes for sq in m.BAAT_SQUADS.values() for *_, codes in sq):
        out.append('Baator (AR1000)')
    if any(res == s[0] for *_, spots in m.OUTL_ONCE for s in spots):
        out.append('Outlands (AR1100)')
    if any(res == s[0] for *_, spots in m.PILL_ONCE for s in spots):
        out.append('Pillar of Skulls (AR1001)')
    if res == 'XQBPTF':
        out.append("the attack on Fhjull (AR1101)")
    out += [f'placed in {p["area"]}' for p in m.PLACED if p['cre'] == res]
    return ', '.join(out) or 'nowhere'


def creatures(word):
    names = m.spell_table()
    for r, c in m.C.items():
        line = (f'{r:8} {c["name"]:24} hp {c["hp"]:<3} ac {c["ac"]:<2} thac0 {c["th"]:<2} attacks/round {m.attacks_text(c["att"])} level {c["lvl"]:<2} '
                f'xp {c["xp"]:<5} {"own weapon" if c["keep"] else (c["wpn"] or "unarmed"):10} | {where(r)}')
        if word and word not in line.lower():
            continue
        print(line)
        if c['ai'] in m.CASTERS:
            k = m.CASTERS[c['ai']]
            print(' ' * 9 + '; '.join(f'{u}: ' + ', '.join(f'{names[s]["name"]} ({s}) x{n}' for s, n in k[u].items())
                                      for u in m.SPELL_USE if k[u]))


def groups():
    total = sum(g['w'] for g in m.G)
    for g in m.G:
        gate = {None: 'always', 'night': 'only at night', 'murder': f'only while Murder is above {m.MURDER}'}.get(g['gate'], f'leader level {g["gate"]} and up')
        print(f'{g["id"]:3} {g["name"]}: weight {g["w"]} of {total} = {100 * g["w"] / total:.0f} %, {gate}')
        for f in g['flavours']:
            pool = lambda p: ', '.join(f'{r} w{w} from {b}' + (f' to {t[0]}' if t else '') for r, w, b, *t in p)  # noqa: E731
            print(f'      {f["name"] or "-"}: boss [{pool(f["boss"])}] second [{pool(f["second"])}] always [{pool(f["always"])}] '
                  f'pool [{pool(f["pool"])}] size {f["size"][0]}-{f["size"][1]}')
    print('A group that cannot come (wrong hour or level) becomes Cutthroats.')


if __name__ == '__main__':
    arg = ' '.join(sys.argv[1:]).lower()
    groups() if arg == 'groups' else creatures(arg)
