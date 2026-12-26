"""What the mod editor knows and saves. The window itself is editor.py.

Reads the clean PST:EE install (ie.py, pstee_clean) and never writes to a game folder. The only file it writes is
mod/editor_changes.json, which is checked in: it holds only what differs from the tables in modgen.py, and modgen.py puts it on
top of them when it builds the mod. "Build mod" runs modgen.py and check.py.

What the game places comes from the ARE file's actors, the spawn sections of the area's INI (spawn.py) and scripts. fights.py
says who of them can fight and who comes back.
A picture per area is kept in research/.cache/editor/.
"""
import csv, io, json, os, struct, subprocess, sys, zlib
from functools import lru_cache
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
sys.path[:0] = [HERE, TOOLS, os.path.join(TOOLS, 'mapgen')]
import are, cre, cresprites as CS, fights, map as wedmap, modgen, spawn  # noqa: E402

G = CS.G
CACHE = os.path.join(os.path.dirname(TOOLS), '.cache', 'editor')
BLOCKED = (0, 8, 10, 11, 12, 13, 14)  # search map colours nobody can stand on (0 and 8 hold only scenery actors; 1-7, 9, 15 are floor)
FACING = 'S SSW SW WSW W WNW NW NNW N NNE NE ENE E ESE SE SSE'.split()  # DIR.IDS 0-15


# ------------------------------------------------------------------ areas
@lru_cache(None)
def area_list():
    names = {r['area']: r['iesdp_name'] for r in csv.DictReader(
        open(os.path.join(os.path.dirname(TOOLS), 'planescape', 'areas', 'area_index.csv'), encoding='utf-8'))}
    return [dict(area=a, name=names.get(a, ''), fights=fight_count(a)) for a, _ in G.names('ARE')]


@lru_cache(None)
def all_fights():
    return fights.build(G)


def fight_count(area_name):
    """How many can fight here, and whether some of them are random or come back."""
    rows = [r for r in all_fights()[area_name] if r['side'] in ('enemy', 'turns')]
    return dict(any=bool(rows), back=any(r['comes'] in ('visit', 'waves', 'maze') for r in rows))


COMES = {'stays': 'No respawn', 'visit': 'Respawns when you re-enter the area', 'waves': 'Respawns while you are in the area',
         'once': 'Spawns once', 'script': 'Scripted spawn', 'maze': 'Random spawn from the maze generator'}


def conditions(r):
    """The small print of one fights.py row."""
    out = []
    if r.get('every'):
        s = r['every']
        out.append('respawn check ' + ('every few seconds' if s <= 10 else f'every {s} s' if s < 120 else f'every {round(s / 60)} min'))
    if len(r['points']) > 1:
        out.append(f'{len(r["points"])} spawn points')
    if r.get('pick', 1) > 1:
        out.append(f'picked from {r["pick"]} creatures')
    if r.get('var'):
        on = [n for n in r['on'] if n != 'BALDUR']
        name = r['var'].split('::')[-1]
        out.append(f'needs {name}' + (f', set by {", ".join(on)}' if on else ', set at game start' if 'BALDUR' in r['on'] else ''))
        if r['off']:
            out.append(f'stops when {", ".join(r["off"])} clears it')
    if r.get('script'):
        out.append(f'by script {r["script"]}')
    return out


def fight_list(area_name):
    """What the panel and the map show: who can fight here, grouped by how they come. points: one list of possible spots for
    each entry in the game's files (the game picks one of them)."""
    groups = {}
    for r in all_fights()[area_name]:
        if r['side'] == 'talk':
            continue
        d = parsed(r['cre'])
        name, note = d['long_name'] or d['short_name'] or r['cre'], conditions(r)
        g = groups.setdefault(r['comes'], {}).setdefault((name, r['side'], *note), dict(
            name=name, side=r['side'], note=note, n=0, points=[], cres=[], sprite=sprite_info(r['cre'], 2)))
        g['n'] += 0 if r['comes'] == 'maze' else r['n']  # nobody knows how many the maze makes
        if r['cre'] not in g['cres']:
            g['cres'].append(r['cre'])
        if r['points']:
            g['points'].append(dict(n=r['n'], at=[q[:2] for q in r['points']]))
    return [dict(comes=k, title=COMES[k], back=k in ('visit', 'waves', 'maze'), rows=list(groups[k].values()))
            for k in ('maze', 'waves', 'visit', 'stays', 'once', 'script') if k in groups]


def wed_of(area):
    return wedmap.cstr(G.read(area, 'ARE')[8:16]).upper()


def page_image(name):
    """One PVRZ texture page (PVR v3, DXT1 or DXT5; layout notes in map.py)."""
    d = G.read(name, 'PVRZ')
    if not d:
        return None
    p = zlib.decompress(d[4:])
    h, w = struct.unpack_from('<II', p, 0x18)  # height comes first; many pages are not square
    data = p[52:]
    return Image.frombytes('RGBA', (w, h), data, 'bcn', 1 if len(data) == w * h // 2 else 3)


def map_file(area):
    """The area's picture, drawn once from its tiles."""
    wed = wed_of(area)
    path = os.path.join(CACHE, wed + '.jpg')
    if not os.path.exists(path):
        raw, w = G.read(wed, 'WED'), wedmap.wed_parse(G, wed)
        base = w['overlays'][0]
        ts, pages = base['tileset'], {}
        tiles = wedmap.tis_parse(G, ts)['list']
        out = Image.new('RGB', (base['width'] * 64, base['height'] * 64))
        for k, (start, _, closed, _) in enumerate(wedmap.tilemap_cells(raw, base)):
            # a door cell has a second tile for the closed door: show doors shut
            t = tiles[closed if closed < len(tiles) else wedmap.lookup_resolve(raw, base, start)]
            if t['page'] is None:
                continue
            if t['page'] not in pages:
                pages[t['page']] = page_image(f'{ts[0]}{ts[2:]}{t["page"]:02d}')  # AR13G1 -> A13G100
            if pages[t['page']]:
                tile = pages[t['page']].crop((t['x'], t['y'], t['x'] + 64, t['y'] + 64))
                out.paste(tile.convert('RGB'), (k % base['width'] * 64, k // base['width'] * 64))
        os.makedirs(CACHE, exist_ok=True)
        out.save(path + '.tmp', 'JPEG', quality=88)
        os.replace(path + '.tmp', path)
    return path


def drawn_part(path):
    """(x, y, width, height) of the map picture without the black around it."""
    with Image.open(path) as im:
        w, h = im.size
        im.draft('L', (w // 8, h // 8))  # a small grey copy is enough, and quick to read
        lit = np.asarray(im.convert('L')) > 14
    cols, rows = (np.flatnonzero(lit.mean(axis) > 0.01) for axis in (0, 1))
    if not len(cols) or not len(rows):
        return 0, 0, w, h
    kx, ky = w / lit.shape[1], h / lit.shape[0]
    return cols[0] * kx, rows[0] * ky, (cols[-1] + 1 - cols[0]) * kx, (rows[-1] + 1 - rows[0]) * ky


@lru_cache(None)
def ground(area_name):
    """The 16x12 cells someone can stand on and get to. The search map also has roofs and other closed-off floor, so only the
    parts with an entrance or with somebody the game itself puts there count."""
    free = ~np.isin(np.asarray(Image.open(io.BytesIO(G.read(wed_of(area_name) + 'SR', 'BMP')))), BLOCKED)
    parts, _ = ndi.label(free, np.ones((3, 3)))
    spots = [(e['x'], e['y']) for e in are.parse_area(G, area_name)['entrances']]
    spots += [(c['x'], c['y']) for c in creatures_in(area_name) if not c['made']]
    used = {int(parts[y // 12, x // 16]) for x, y in spots if y // 12 < free.shape[0] and x // 16 < free.shape[1]} - {0}
    return np.isin(parts, list(used)) if used else free


def walkable(area_name, x, y):
    g = ground(area_name)
    return 0 <= y // 12 < g.shape[0] and 0 <= x // 16 < g.shape[1] and bool(g[y // 12, x // 16])


def walk_png(area_name):
    g = ground(area_name)
    a = np.zeros(g.shape + (4,), np.uint8)
    a[~g] = (200, 30, 30, 90)
    return png(Image.fromarray(a, 'RGBA').resize((g.shape[1] * 16, g.shape[0] * 12), Image.NEAREST))


def png(im):
    b = io.BytesIO()
    im.save(b, 'PNG')
    return b.getvalue()


# ------------------------------------------------------------------ sprites
def recolour(bam, colors):
    pal = bam.palette.copy()
    reg = CS.regions(pal)
    for k in range(4, 8):
        if (reg[32 * k:32 * k + 32] == k).any():
            pal[32 * k:32 * k + 32] = CS.pal32()[colors[k - 4]]
    return pal


@lru_cache(4096)
def sprite(anim, colors, wanim, facing):
    """(PNG, foot x, foot y) of a standing creature at game size, or None. PST bodies have 5 views from south over west to
    north; the engine mirrors three of them for the east. Ported BG2/IWD bodies are shown in one view."""
    if anim in CS.PORTED:
        _, name, cycle = CS.PORTED[anim]
        files = [name] + ([name[:4] + wanim[0] + name[4:]] if wanim else [])
        parts = []
        for n in files:
            if os.path.exists(os.path.join(CS.PORTS, n + '.BAM')):
                b = CS.port_bam(n + '.BAM')
                parts.append((CS.frame_img(b, cycle, b.palette), first_frame(b, cycle)))
        flip = False
    else:
        try:
            got = CS.pst_bam(anim) if anim >= 0xF000 else None
        except ValueError:  # not a BAM V1
            got = None
        if not got:
            return None
        b, eighth = got[1], (facing + 1) // 2 % 8
        flip = eighth > 4
        cycle = min(8 - eighth if flip else eighth, len(b.cycles) - 1)
        if not b.cycles[cycle][0]:
            cycle = 0
        parts = [(CS.frame_img(b, cycle, recolour(b, colors)), first_frame(b, cycle))]
    x0, y0 = min(-f.cx for _, f in parts), min(-f.cy for _, f in parts)
    im = Image.new('RGBA', (max(f.w - f.cx for _, f in parts) - x0, max(f.h - f.cy for _, f in parts) - y0))
    for p, f in parts:
        im.alpha_composite(p, (-f.cx - x0, -f.cy - y0))
    fx = -x0
    if flip:
        im, fx = im.transpose(Image.FLIP_LEFT_RIGHT), im.width + x0
    return png(im), fx, -y0, im.width, im.height


def first_frame(bam, cycle):
    fs = bam.cycle_frames(cycle) if callable(bam.cycle_frames) else bam.cycle_frames[cycle]
    return bam.frames[fs[0]]


def look(name):
    """(animation, colours, weapon layer) of a creature: this mod's, or a CRE of the game."""
    c = modgen.BASE_C.get(name)
    d = parsed(c['tpl'] if c else name)
    if not d:
        return None
    if c:
        return c['anim'] or d['animation_id'], tuple(c['colors'] or d['colors'][:4]), c['wanim']
    return d['animation_id'], tuple(d['colors'][:4]), None


def sprite_info(name, facing):
    l = look(name)
    s = sprite(*l, facing) if l else None
    return s and dict(png=s[0], fx=s[1], fy=s[2], w=s[3], h=s[4])


# ------------------------------------------------------------------ creatures of the game (read only)
@lru_cache(None)
def parsed(name):
    d = cre.parse(G, name)
    return d if d and not d.get('error') else None


@lru_cache(None)
def icon(res, ext):
    """PNG of an item's or a spell's icon (resource name at 0x3A in both), or None."""
    d = G.read(res, ext)
    b = G.read(d[0x3A:0x42].split(b'\0')[0].decode('latin1').upper(), 'BAM') if d and d[0x3A] else None
    try:
        bam = CS.SD.decode_bam(b) if b else None
        return png(CS.frame_img(bam, 0, bam.palette)) if bam else None
    except (ValueError, IndexError):  # not a BAM V1, or an empty one
        return None


@lru_cache(None)
def item_name(itm):
    d = G.read(itm, 'ITM')
    if not d:
        return itm
    for off in (0x0C, 0x08):
        ref = struct.unpack_from('<i', d, off)[0]
        if ref > 0 and G.tlk(ref):
            return f'{G.tlk(ref)} ({itm})'
    return itm


@lru_cache(None)
def spell_name(spl):
    d = G.read(spl, 'SPL')
    ref = struct.unpack_from('<i', d, 8)[0] if d else -1
    return f'{G.tlk(ref)} ({spl})' if ref > 0 and G.tlk(ref) else spl


def signed(v):
    return v - 256 if v > 127 else v


def side(ea):
    return 'enemy' if ea >= 200 else 'ally' if ea <= 30 else 'neutral'  # EA.IDS EVILCUTOFF / GOODCUTOFF


def game_creature(name):
    d = parsed(name)
    if not d:
        return None
    count = {}
    for m in d['memorized']:
        count[m['spl']] = count.get(m['spl'], 0) + 1
    ids = lambda table, v: cre.ids(G, table).get(v, str(v)).replace('_', ' ').capitalize()
    levels = [d[k] for k in ('level1', 'level2', 'level3')]
    if '_' not in cre.ids(G, 'CLASS').get(d['class'], '').replace('NO_CLASS', ''):
        levels = levels[:1]  # the other two only count for a multi-class creature
    return dict(cre=name, name=d['long_name'] or d['short_name'] or name, side=side(d['ea']),
                sprite=sprite_info(name, 2), race=ids('RACE', d['race']), cls=ids('CLASS', d['class']),
                stats=[['HP', d['hp_max']], ['AC', d['ac_natural']], ['THAC0', signed(d['thac0'])], ['Attacks', d['attacks']],
                       ['Level', '/'.join(map(str, levels))], ['XP', d['xp']]],
                abilities=[[k, d[k.lower()]] for k in ('STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA')],
                saves=[[k, signed(d['save_' + s])] for k, s in (('Death', 'death'), ('Wands', 'wands'), ('Polymorph', 'poly'),
                                                                ('Breath', 'breath'), ('Spells', 'spells'))],
                resist=[[k, signed(d['res_' + k.lower()])] for k in
                        ('Fire', 'Cold', 'Elec', 'Acid', 'Magic', 'Slash', 'Crush', 'Pierce', 'Missile')],
                items=[(item_name(i['itm']), icon(i['itm'], 'ITM')) for i in d['items'] if 'itm' in i],
                spells=[(f'{spell_name(s)} x{n}', icon(s, 'SPL')) for s, n in count.items()], scripts=[s for s in d['scripts'] if s not in ('', 'NONE')])


def spawn_notes(s, row):
    """Why and when an INI creature turns up."""
    out = [f'INI section [{s["section"]}]' + ('' if s['group'] else ', which no group calls: it may never appear')]
    if row:
        out = [COMES[row['comes']]] + conditions(row) + out
    if (s['create_qty'] or s['spec_qty'] or 1) > 1:
        out.append(f'up to {s["spec_qty"] or s["create_qty"]} at a time')
    return out


@lru_cache(None)
def creatures_in(name):
    a = are.parse_area(G, name)
    sp = spawn.parse_area_spawns(G, name)
    out, rows = [], all_fights()[name]
    sections = {r['section']: r for r in rows if r.get('section')}
    stays = {(r['cre'], *r['points'][0]): r for r in rows if r['comes'] == 'stays'}

    def add(cre_name, x, y, facing, notes, maybe=False, ea=None, row=None, made=False):
        d = parsed(cre_name) if cre_name else None
        if not d or y is None:
            return
        out.append(dict(cre=cre_name, x=x, y=y, dir=(facing or 0) % 16, name=d['long_name'] or d['short_name'] or cre_name,
                        side='turns' if row and row['side'] == 'turns' else side(ea if ea is not None else d['ea']),
                        back=bool(row) and row['side'] != 'talk' and row['comes'] in ('visit', 'waves'), made=made,
                        notes=notes, maybe=maybe, points=[q[:2] for q in row['points']] if row else [],
                        sprite=sprite_info(cre_name, (facing or 0) % 16)))
    for x in a['actors']:
        hours = x.get('schedule')
        add((x['cre'] or '').upper(), x['x'], x['y'], x['orientation'],
            [f'Placed in the area file as "{x["name"]}"'] + ([f'hours: {hours}'] if hours != 'always' else []),
            row=stays.get(((x['cre'] or '').upper(), x['x'], x['y'])))
    if sp['has_ini']:
        for s in sp['primary']['spawns'] + sp['primary']['orphans']:
            ea = s['ai'].get('ea')
            many = len(s['points']) > 1 or len(s['cre_list']) > 1
            for i, (px, py, face) in enumerate(s['points']):
                # several creatures in one section share its points: show them in turn
                if s['cre_list']:
                    add(s['cre_list'][i % len(s['cre_list'])].upper(), px, py, face, spawn_notes(s, sections.get(s['section'])),
                        many or s['trigger'] == 'ORPHAN', int(ea) if ea and ea.isdigit() else None,
                        sections.get(s['section']))
    for r in rows:
        if r['comes'] == 'script' and r['side'] != 'talk' and r['points']:
            add(r['cre'], *r['points'][0], 0, [COMES['script']] + conditions(r), True, row=r, made=True)
    return out


def area(name):
    with Image.open(map_file(name)) as im:
        size = im.size
    return dict(area=name, w=size[0], h=size[1], drawn=drawn_part(map_file(name)), creatures=creatures_in(name), fights=fight_list(name), placed=placed(name))


# ------------------------------------------------------------------ this mod's creatures and the changes file
def changes():
    ch = modgen.read_changes()
    return {'creatures': ch.get('creatures', {}), 'placements': ch.get('placements', []),
            'last_id': ch.get('last_id', 0)}


def save(ch):
    bad = modgen.check_changes(ch)
    if bad:
        raise ValueError('\n'.join(bad))
    ch = {'creatures': {k: ch['creatures'][k] for k in sorted(ch['creatures']) if ch['creatures'][k]},
          'placements': sorted(ch['placements'], key=lambda p: p['id']), 'last_id': ch['last_id']}
    tmp = modgen.CHANGES + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(ch, indent=1) + '\n')
    os.replace(tmp, modgen.CHANGES)


def placed(area_name=None):
    return [dict(p, name=modgen.BASE_C[p['cre']]['name'], sprite=sprite_info(p['cre'], p['dir']))
            for p in changes()['placements'] if area_name in (None, p['area'])]


def base_values(res, level):
    """What the creature has without any change: modgen's tables, and the template CRE for what they leave alone."""
    c, d = modgen.BASE_C[res], parsed(modgen.BASE_C[res]['tpl'])
    out = {k: c[k] for k in modgen.STATS}
    if c['keep']:
        out.update(st=d['str'], dx=d['dex'], co=d['con'])
    for k in modgen.EXTRA:
        out[k] = modgen.SAVES.get(level, 10) if k.startswith('save_') else signed(d[k])
    out['wpn'] = None if c['keep'] else c['wpn']
    return out


def base_spells(res):
    c = modgen.BASE_CASTERS.get(modgen.BASE_C[res]['ai'], {})
    return {u: {str(n): t for n, t in c.get(u, {}).items()} for u in modgen.SPELL_USE}


KINDS = ['People', 'Planar', 'Undead', 'Beasts', 'Constructs', 'Elementals', 'Fiends', 'Monsters']
PORT_KIND = {'XQSK': 'Undead', 'XQPL': 'Constructs', 'XQEL': 'Elementals'}  # ported bodies sit on a human template
RACE_KIND = [('People', ('HUMAN',)), ('Beasts', ('CRANIUM_RAT', 'WERERAT')), ('Constructs', ('MODRON', 'DRONE', 'GOLEM')),
             ('Fiends', ('ABISHAI', 'GLABREZU', 'CORNUGON', 'BAATEZU', 'TANARRI', 'LEMURE', 'GEHRELETH', 'NUPPERIBO', 'NIGHT_HAG')),
             ('Planar', ('TIEFLING', 'AASIMAR', 'GITH', 'BARIAUR', 'THOKOLA', 'DABUS', 'GENSAI'))]


def kind(res):
    """The type filter for a creature, by its race in the game."""
    c = modgen.BASE_C.get(res)
    if c and c['port']:
        return PORT_KIND.get(res[:4], 'Monsters')
    d = parsed(c['tpl'] if c else res)
    race, general = cre.ids(G, 'RACE').get(d['race'], '').upper(), cre.ids(G, 'GENERAL').get(d['general'], '')
    if general in ('UNDEAD', 'ANIMAL'):
        return 'Undead' if general == 'UNDEAD' else 'Beasts'
    return next((k for k, races in RACE_KIND if any(x in race for x in races)), 'Monsters')


@lru_cache(None)
def game_creatures():
    """Every creature file of the clean game, for the list."""
    out = []
    for n, _ in G.names('CRE'):
        d = parsed(n)
        if d:
            out.append(dict(res=n, name=d['long_name'] or d['short_name'] or n, kind=kind(n)))
    return sorted(out, key=lambda c: (c['name'].lower(), c['res']))


def mod_creatures():
    ch, groups = changes()['creatures'], {}
    for g in modgen.G:
        for r in modgen.members(g):
            groups.setdefault(r, []).append(g['name'])
    out = []
    for res, c in modgen.BASE_C.items():
        e = ch.get(res, {})
        spells = e.get('spells') or base_spells(res)
        out.append(dict(res=res, name=c['name'], kind=kind(res), caster=any(spells.values()), groups=groups.get(res, []), changed=e, weapons=modgen.weapons(res),
                        base=base_values(res, e.get('lvl', c['lvl'])), spells=base_spells(res), sprite=sprite_info(res, 2)))
    return out


def set_creature(res, values):
    """Keep only what differs from the unchanged creature."""
    if res not in modgen.BASE_C:
        raise ValueError(f'{res} is not a creature of this mod')
    level = values.get('lvl', modgen.BASE_C[res]['lvl'])
    base, e = base_values(res, level), {}
    for k, v in values.items():
        if k == 'spells':
            sp = {u: v.get(u, {}) for u in modgen.SPELL_USE}
            if sp != base_spells(res):
                e[k] = sp
        elif k not in base or v != base[k]:
            e[k] = v
    ch = changes()
    ch['creatures'][res] = e
    save(ch)


def place(p):
    """New enemy, or a changed one when it has an id. Ids are never used again: a saved game remembers them."""
    if p.get('area') not in {a['area'] for a in area_list()}:
        raise ValueError(f'no area {p.get("area")}')
    if any(type(p.get(k)) is not int for k in ('x', 'y', 'dir')):
        raise ValueError('x, y and dir must be whole numbers')
    if not walkable(p['area'], p['x'], p['y']):
        raise ValueError('Nobody can stand there. Pick a spot outside the red (turn on "Blocked ground").')
    ch = changes()
    ids = [q['id'] for q in ch['placements']]
    if p.get('id') is None:
        p['id'] = ch['last_id'] = max([ch['last_id'], *ids]) + 1
    elif p['id'] not in ids:
        raise ValueError('that enemy is gone')
    ch['placements'] = [q for q in ch['placements'] if q['id'] != p['id']] + [
        {k: p.get(k) for k in ('id', 'area', 'cre', 'x', 'y', 'dir')}]
    save(ch)


def unplace(pid):
    ch = changes()
    ch['last_id'] = max([ch['last_id'], *(p['id'] for p in ch['placements'])])
    ch['placements'] = [p for p in ch['placements'] if p['id'] != pid]
    save(ch)


def build():
    """modgen.py, then check.py. The mod is built when modgen.py worked; check.py also reports on the research files."""
    out = []
    python = os.path.join(os.path.dirname(sys.executable), 'python.exe')  # the window itself runs under pythonw
    for script in ('mapgen/modgen.py', 'check.py'):
        r = subprocess.run([python if os.path.exists(python) else sys.executable, '-I', os.path.join(TOOLS, script)], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
                           env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        out.append(dict(script=os.path.basename(script), ok=r.returncode == 0, text=(r.stdout + r.stderr).strip()))
        if r.returncode:
            break
    return dict(built=out[0]['ok'], steps=out)
