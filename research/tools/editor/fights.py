"""Where the fights are: every area of the clean game, who can fight there and whether they come back.

  python -I research/tools/editor/fights.py [AREA]     a table of all areas, or one area in detail

editor.py shows the same on the map and in the area list. Read from the game files, not from play:
  side    enemy   hostile from the start (EA in the CRE, or ai_ea in the INI section)
          turns   neutral, but one of its scripts calls Enemy() without being hit or called for help first (Hive thugs)
          talk    neutral, but its dialogue can call Enemy()
  comes   stays   an actor in the area file: once dead, it stays dead
          visit   INI section run each time the party enters: whoever is missing is put back
          waves   INI section on a timer while the party is there: whoever is missing is put back
          once    as visit or waves, but its on/off variable is only ever switched off again, or on by one story event
          script  created by a script
          maze    the modron maze rooms (AR1301-AR1364): no file says who is in them. Torment.exe builds the maze and names the
                  constructs CLOW, CMOD and CHIGH itself, next to its "MazeDifficulty"; how many come is not known here
An INI section with a variable (spec_var) only runs while that is not 0. "Off" and "on" below are the scripts and dialogues that
set it (values from the compiled files). Sources: IESDP ini_spawn.htm; interval counts AI ticks, 15 a second.
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
sys.path.insert(0, TOOLS)
import are, cre, scripts, spawn  # noqa: E402
from ie import Game, cstr  # noqa: E402

TICKS = 15
SET_GLOBAL = 30
PROVOKED = re.compile(r'(?<!!)\b(AttackedBy|HitBy|Help|TookDamage|HPLost|PickpocketFailed|PickPocketFailed|Die|Killed)\(')
SETS = re.compile(r'SetGlobal\(\s*"([^"]+)"\s*,\s*"([^"]*)"\s*,\s*(-?\d+)\s*\)', re.I)


class Fights:
    def __init__(self, g):
        self.g, self._blocks, self._turns, self._cre, self._talk = g, {}, {}, {}, {}
        self.switch = collections.defaultdict(lambda: {'on': set(), 'off': set()})
        self.by_number = collections.defaultdict(list)
        for name, _ in g.names('BCS'):
            m = re.match(r'(?:AR|A)?(\d{4})', name)
            if m:
                self.by_number[m[1]].append(name)
            for _, responses in self.blocks(name):
                for _, actions in responses:
                    for text, aid, strs, ints, _ in actions:
                        if aid == SET_GLOBAL and strs:
                            self.note(strs[0], ints[0] if ints else 0, name)
        for name, _ in g.names('DLG'):
            d = g.read(name, 'DLG').decode('latin1')
            for var, scope, v in SETS.findall(d):
                self.note(scope + var, int(v), name + '.DLG')
            self._talk[name] = bool(re.search(r'\bEnemy\(\)', d))

    @staticmethod
    def key(var):
        """INI 'GLOBAL::X' or 'X', script 'GLOBALX' or 'AR0400X' -> the bare name."""
        return re.sub(r'^(GLOBAL|LOCALS|AR\d{4}[A-Z]?(?=\D))', '', (var or '').upper().split('::')[-1].strip())

    def note(self, var, value, who):
        self.switch[self.key(var)]['on' if value else 'off'].add(who)

    def blocks(self, name):
        name = (name or '').upper()
        if name not in self._blocks:
            try:
                self._blocks[name] = scripts.load(self.g, name) or [] if name and name != 'NONE' else []
            except Exception:  # a few of PST's scripts are malformed (scripts.py check lists them)
                self._blocks[name] = []
        return self._blocks[name]

    def turns(self, name):
        """Does this script turn its creature hostile by itself?"""
        if name not in self._turns:
            self._turns[name] = any(
                any(a[0].startswith('Enemy(') for _, acts in responses for a in acts)
                and not any(PROVOKED.search(t[0]) for t in triggers)
                for triggers, responses in self.blocks(name))
        return self._turns[name]

    def side(self, name, own_scripts=(), ea=None, dialog=None):
        name = name.upper()
        if name not in self._cre:
            self._cre[name] = cre.parse(self.g, name)
        d = self._cre[name]
        if not d or d.get('error'):
            return None
        if (ea if ea is not None else d['ea']) >= 200:
            return 'enemy'
        if any(self.turns(s.upper()) for s in [*own_scripts, *d['scripts']] if s):
            return 'turns'
        return 'talk' if self._talk.get((dialog or d['dialog'] or '').upper()) else None

    def comes(self, s):
        kind = 'waves' if s['trigger'] == 'events' else 'visit'
        if not s['spec_var']:
            return kind
        w = self.switch[self.key(s['spec_var'])]
        again = {n for n in w['on'] if n != 'BALDUR'}  # BALDUR.BCS sets them all once, when the game begins
        return kind if not w['off'] or len(again) > 1 or (again & w['off']) else 'once'

    def area(self, a):
        g, out = self.g, []
        r, sp = are.parse_area(g, a), spawn.parse_area_spawns(g, a)
        used = {r['area_script'] or ''} | {x.get('script') or '' for x in r['regions']}
        for x in r['actors']:
            if not x['cre']:
                continue
            own = [v for v in x['scripts'].values() if v]
            used |= set(own)
            out.append(dict(cre=x['cre'].upper(), side=self.side(x['cre'], own, dialog=x['dialog']), comes='stays', n=1,
                            points=[[x['x'], x['y']]]))
        if sp['has_ini']:
            for s in sp['primary']['spawns']:
                ea, own = s['ai'].get('ea'), list(s['scripts'].values())
                used |= set(own)
                w = self.switch[self.key(s['spec_var'])] if s['spec_var'] else None
                sides = [self.side(c, own, int(ea) if ea and ea.isdigit() else None, s['dialog']) for c in s['cre_list']]
                best = next((k for k in ('enemy', 'turns', 'talk') if k in sides), None)
                out.append(dict(
                    cre=next((c for c, k in zip(s['cre_list'], sides) if k == best), '?').upper(), side=best, comes=self.comes(s), section=s['section'],
                    n=s['spec_qty'] or s['create_qty'] or 1, points=[p[:2] for p in s['points'] if p[1] is not None],
                    every=round(int(s['interval']) / TICKS) if s['trigger'] == 'events' and (s['interval'] or '').isdigit() else None,
                    pick=len(s['cre_list']), var=s['spec_var'],
                    on=sorted(w['on'])[:6] if w else [], off=sorted(w['off'])[:6] if w else []))
        if re.fullmatch(r'AR13\d\d', a):
            out += [dict(cre=c, side=self.side(c) or 'turns', comes='maze', n=1, points=[]) for c in ('CLOW', 'CMOD', 'CHIGH')]
        made = set()
        for name in sorted({u.upper() for u in used if u} | set(self.by_number.get(a[2:6], []))):
            for _, responses in self.blocks(name):
                for _, actions in responses:
                    for text, aid, strs, ints, _ in actions:
                        if aid in scripts.CREATE_ACTIONS and strs:
                            c = strs[2 if aid in scripts.CREATE_CRE_THIRD and len(strs) > 2 else 0].upper()
                            m = re.search(r'\[(-?\d+)[.,](-?\d+)\]', text)
                            k = (c, m and m[0])
                            if k not in made:
                                made.add(k)
                                out.append(dict(cre=c, side=self.side(c), comes='script', n=1, script=name,
                                                points=[[int(m[1]), int(m[2])]] if m else []))
        return [x for x in out if x['side']]


def summary(rows):
    """{side: {comes: how many creatures}}"""
    out = {}
    for x in rows:
        d = out.setdefault(x['side'], {})
        d[x['comes']] = d.get(x['comes'], 0) + x['n']
    return out


def build(g):
    f = Fights(g)
    return {a: f.area(a) for a, _ in g.names('ARE')}


def main(argv):
    res = build(Game('pstee_clean'))
    if argv:
        for x in res[argv[0].upper()]:
            print({k: v for k, v in x.items() if v not in (None, [], 1)})
        return
    for a, rows in res.items():
        s = summary(rows)
        if s:
            print(f'{a:8}', '  '.join(f'{k}: ' + ', '.join(f'{n} {c}' for c, n in v.items()) for k, v in s.items()))


if __name__ == '__main__':
    main(sys.argv[1:])
