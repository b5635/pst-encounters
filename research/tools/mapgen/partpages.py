"""One website page per optional component: docs/pst_encounters/<file>.html, all with the same parts.

  python -I partpages.py [file.html ...]      (pages.py runs it too)

What each page has: what to pick in the installer, what changed in a sentence or three, a map of every changed area with the new
enemies drawn on it, the same spot before and after, a card for every old and new enemy with its loot, and at the end the party
level, the place and what it needs from a save.
Who stands where is read from the game files, never typed in: the clean install (pstee_clean) against the sandbox copy with every
component installed (pstee_sandbox, tools/mapgen/sbinstall.py). Reinstall the sandbox after a change to the mod, or the pages show the
old one: build() stops when a component's creature is missing there. What scripts create comes from modgen's own tables.
The Mausoleum has its own script, tombpage.py. The words are in PARTS below; levels are read from the owner's saves (numbers only).
"""
import io, math, os, re, sys
from collections import Counter
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'editor'), os.path.dirname(HERE)]
import modgen, pages, weblook as L, are, spawn, scripts  # noqa: E402
import editor_data as D  # noqa: E402
from tombpage import old_card  # noqa: E402
from ie import Game  # noqa: E402

E = pages.E
WIDE = 1400
AFTER = None
CLASS = {**{m: 'wizard' for _, m, _p, _l in modgen.DUST_GROUPS}, **{p: 'priest' for _, _m, p, _l in modgen.DUST_GROUPS},
         **{c: 'mage' for c in modgen.COLL_CRE}}


def after_game():
    global AFTER
    AFTER = AFTER or Game('pstee_sandbox')
    return AFTER


def name_of(res):
    if res in modgen.C:  # Dustmen and Collectors keep their name, so the page says which ones cast
        return modgen.C[res]['name'] + (f' ({CLASS[res]})' if res in CLASS else '')
    d = D.parsed(res)
    return (d['long_name'] or d['short_name'] or res) if d else res


# ------------------------------------------------------------------ who stands where
def entries(g, area):
    """{key: (x, y, facing, [creatures it can be])} of everything the area file and its INI place."""
    out, seen = {}, Counter()
    for a in are.parse_area(g, area)['actors']:
        k = (a['x'], a['y'])
        seen[k] += 1
        out['actor', *k, seen[k]] = (a['x'], a['y'], a['orientation'] or 0, [(a['cre'] or '').upper()])
    sp = spawn.parse_area_spawns(g, area)
    if sp['has_ini']:
        for s in sp['primary']['spawns'] + sp['primary']['orphans']:
            for i, (x, y, face) in enumerate(s['points']):
                if y is not None and s['cre_list']:
                    out['ini', s['section'], i] = (x, y, face or 0, [c.upper() for c in s['cre_list']])
    return out


def changed(area, codes, gone=()):
    """Spots this component changes: [dict(x, y, face, before, after)]. codes: its creatures; gone: places it empties."""
    old, new = entries(D.G, area), entries(after_game(), area)
    out, places = [], {}
    for k in {**old, **new}:
        b, a = old.get(k), new.get(k)
        x, y, face, _ = a or b
        if b and (x, y) in gone:
            out.append(dict(x=x, y=y, face=face, before=b[3], after=[]))
        elif a and any(c in codes for c in a[3]) and (not b or a[3] != b[3]):
            before = b[3] if b else []
            # the same spot can be listed twice (first visit and refill): one is enough on a map
            if places.get((x, y)) != before:
                places[x, y] = before
                out.append(dict(x=x, y=y, face=face, before=before, after=a[3]))
    return sorted(out, key=lambda s: (s['y'] // 400, s['x']))


def added(rows):
    return [dict(x=x, y=y, face=f, before=[], after=[c]) for c, x, y, f in rows]


def cluster(spots, reach):
    """Spots closer than reach to each other, as groups in reading order."""
    groups = []
    for s in spots:
        near = [g for g in groups if any(math.dist((s['x'], s['y']), (t['x'], t['y'])) < reach for t in g)]
        merged = [s] + [t for g in near for t in g]
        groups = [g for g in groups if g not in near] + [merged]
    return sorted(groups, key=lambda g: (sum(t['y'] for t in g) / len(g) // 500, sum(t['x'] for t in g) / len(g)))


def roll(groups, codes, rare=False):
    """One possible outcome for the random spots, with about as many of the component's creatures as the odds give. Every group's
    first random spot counts from the odds' start, so a group with a picture has at least one new face in it.
    rare: count through all groups, for a place where most groups have none."""
    turn = k = 0
    for g in groups:
        k = k if rare else 0
        for s in g:
            pool = s['after']
            mine = [c for c in dict.fromkeys(pool) if c in codes]
            if mine and len(set(pool)) > 1:
                step = max(1, round(len(pool) / sum(c in codes for c in pool)))
                if k % step == 0:
                    s['roll'], turn = mine[turn % len(mine)], turn + 1
                k += 1


def shown(spots, when):
    """[(creature, x, y, facing)] to draw."""
    return [(s['roll'] if when == 'after' and 'roll' in s else s[when][0], s['x'], s['y'], s['face']) for s in spots if s[when]]


def plural(n, name):
    if name.endswith(')'):
        head, tail = name.split(' (')
        return f'{plural(n, head)} ({tail}'
    if n > 1 and name.endswith('Dustman'):
        return f'{n} Dustmen'
    if n == 1 or name.endswith(('s', 'Abishai')):
        return f'{n} {name}'
    return f'{n} {name[:-3]}men' if name.endswith('man') and name != 'Shaman' and not name.endswith('Shaman') else f'{n} {name}s'


def who(creatures):
    n = Counter(name_of(c[0]) for c in creatures)
    return ', '.join(plural(v, k) for k, v in n.items()) or 'nobody'


# ------------------------------------------------------------------ pictures
def sprite(res, face):
    s = D.sprite_info(res, face % 16)
    return (Image.open(io.BytesIO(s['png'])).convert('RGBA'), s['fx'], s['fy']) if s else None


def paste(im, res, face, x, y, scale=1.0):
    got = sprite(res, face)
    if not got:
        raise SystemExit(f'no sprite for {res}')
    spr, fx, fy = got
    if scale != 1:
        spr = spr.resize((max(1, round(spr.width * scale)), max(1, round(spr.height * scale))), Image.LANCZOS)
    left, top = round(x - fx * scale), round(y - fy * scale)
    im.alpha_composite(spr, (max(0, left), max(0, top)), (max(0, -left), max(0, -top)))
    return top


def big_map(area, groups, first, same, name, alt, to=None):
    """The whole area with the changed enemies drawn larger than life, a numbered link per group and grey dots for `same`.
    Saves it as name and returns its HTML. to: {number: the number whose picture it links to}."""
    path = D.map_file(area)
    x0, y0, w, h = D.drawn_part(path)
    pts = [(s['x'], s['y']) for g in groups for s in g]
    full = Image.open(path)
    x1, y1 = min(full.width, max([x0 + w] + [x + 80 for x, _ in pts])), min(full.height, max([y0 + h] + [y + 80 for _, y in pts]))
    x0, y0 = max(0, min([x0] + [x - 80 for x, _ in pts])), max(0, min([y0] + [y - 120 for _, y in pts]))
    im = full.convert('RGBA').crop((int(x0), int(y0), int(x1), int(y1)))
    k = min(1, WIDE / im.width)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    draw = ImageDraw.Draw(im)
    for x, y in same:
        cx, cy = (x - x0) * k, (y - y0) * k
        draw.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(200, 200, 205, 255), outline=(20, 20, 22, 255), width=2)
    links = ''
    for n, g in enumerate(groups, first):
        tops = []
        for c, x, y, f in sorted(shown(g, 'after'), key=lambda c: c[2]):
            tops.append(paste(im, c, f, (x - x0) * k, (y - y0) * k, max(k, .55)))
        cx = (sum(s['x'] for s in g) / len(g) - x0) * k
        cy = min(tops) - 16 if tops else (sum(s['y'] for s in g) / len(g) - y0) * k
        cy = max(18, cy)
        links += L.marker(n, cx / im.width * 100, cy / im.height * 100, f'p{(to or {}).get(n, n)}')
    im.convert('RGB').save(os.path.join(pages.IMG, name), quality=80, optimize=True)
    return L.board(name, im.size, alt, links)


def scene(area, box, creatures, name, new=()):
    """The crop with everybody on it. new: the changed ones, who get a gold ring at their feet."""
    im = Image.open(D.map_file(area)).convert('RGBA').crop(box)
    draw = ImageDraw.Draw(im)
    for _c, x, y, _f in new:
        x, y = x - box[0], y - box[1]
        draw.ellipse((x - 22, y - 13, x + 22, y + 13), outline=(217, 162, 74, 255), width=2)
    for c, x, y, f in sorted(creatures, key=lambda c: c[2]):
        paste(im, c, f, x - box[0], y - box[1])
    im = im.convert('RGB')
    im.thumbnail((760, 760), Image.LANCZOS)
    im.save(os.path.join(pages.IMG, name), quality=82, optimize=True)
    return im.size


def frame(area, pts):
    w, h = Image.open(D.map_file(area)).size
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    bw = max(560, max(xs) - min(xs) + 260, (max(ys) - min(ys) + 260) * 4 / 3)
    bh = bw * 3 / 4
    x = min(max(0, (max(xs) + min(xs)) / 2 - bw / 2), max(0, w - bw))
    y = min(max(0, (max(ys) + min(ys)) / 2 - 40 - bh / 2), max(0, h - bh))
    return tuple(int(v) for v in (x, y, min(w, x + bw), min(h, y + bh)))


def pair(area, group, same, stem, after_label='Now'):
    """The spot before and after. The unchanged enemies of the same kind who stand in the picture are in both."""
    box = frame(area, [(s['x'], s['y']) for s in group])
    fresh = [(s['before'] or [None])[0] for s in group if s['after']]
    fresh = [c for c, old in zip(shown(group, 'after'), fresh) if c[0] != old]
    near = [c for c in same if box[0] + 30 < c[1] < box[2] - 30 and box[1] + 60 < c[2] < box[3] - 10]
    before, after = shown(group, 'before') + near, shown(group, 'after') + near
    size = scene(area, box, before, f'{stem}_before.jpg')
    scene(area, box, after, f'{stem}_after.jpg', fresh)
    return L.compare(f'{stem}_before.jpg', f'{stem}_after.jpg', size, who(before), who(after), after_label)


def spot(n, html, title='', text=''):
    bare = '' if title or text else ' class=bare'  # a number alone sits on the picture
    return (f'<div class=spot id=p{n}><h3{bare}><span class=num>{n}</span>{E(title)}</h3>{f"<p>{E(text)}</p>" if text else ""}{html}</div>')


def area_html(title, board, spots, note=''):
    """One area: its map, a line about it, and the spots before and after. One spot stands beside the map, more stand under it."""
    return (f'<section><h2>{E(title)}</h2><div class="area{" one" if len(spots) == 1 else ""}"><div>{board}'
            f'{f"<p class=note>{E(note)}</p>" if note else ""}</div><div class=spots>{"".join(spots)}</div></div></section>')


# ------------------------------------------------------------------ squads made by scripts (Undersigil, Baator)
def game_squads(script):
    """[(weight, [creatures])] of the first spawn block of one of the game's own area scripts, and the blocks' number."""
    t = scripts.text(scripts.load(D.G, script))
    t = t if isinstance(t, str) else '\n'.join(t)
    blocks = [b for b in t.split('IF') if 'CreateCreature' in b]
    return [(int(p.split()[0]), [c.upper() for c in re.findall(r'CreateCreature\("(\w+)"', p)])
            for p in re.split(r'RESPONSE #', blocks[0])[1:]]


def squad_name(codes):
    return who([(c.upper(), 0, 0, 0) for c in codes])


def chances(squads, none=0):
    """{squad as text: its chance in per cent}, the likeliest first."""
    total, rows = sum(w for w, _ in squads) + none, Counter()
    for w, codes in squads:
        rows[squad_name(codes)] += 100 * w / total
    return dict(rows.most_common())


def table(head, rows):
    """A table of squads; every other column is a chance in per cent (None: cannot come)."""
    cell = lambda v: '<td class=no>-</td>' if v is None else f'<td style="--p:{v:.0f}">{v:.0f}%</td>'  # noqa: E731
    return ('<div class=scroll><table class=odds><tr>' + ''.join(f'<th>{E(h)}</th>' for h in head) + '</tr>'
            + ''.join(f'<tr><td>{E(k)}</td>{"".join(map(cell, v))}</tr>' for k, v in rows) + '</table></div>')


def spread(codes, x, y, step=75):
    n = len(codes)
    cols = min(3, n)
    out = []
    for i, c in enumerate(codes):
        row, col = divmod(i, cols)
        inrow = min(cols, n - row * cols)
        out.append((c.upper(), int(x + (col - (inrow - 1) / 2) * step * 1.3), int(y + (row - (n - 1) // cols / 2) * step), 0))
    return out


def rolled(area, x, y, before, after, stem):
    """One spot with a sample squad of the game and one of ours."""
    b, a = spread(before, x, y), spread(after, x, y)
    box = frame(area, [(c[1], c[2]) for c in a + b])
    size = scene(area, box, b, f'{stem}_before.jpg')
    scene(area, box, a, f'{stem}_after.jpg')
    return L.compare(f'{stem}_before.jpg', f'{stem}_after.jpg', size, who(b), who(a))


def point_map(area, sets, alt, new=()):
    """A map with the game's own spawn points, lettered by set, and the added creatures drawn on it."""
    path = D.map_file(area)
    x0, y0, w, h = D.drawn_part(path)
    im = Image.open(path).convert('RGBA').crop((int(x0), int(y0), int(x0 + w), int(y0 + h)))
    k = min(1, WIDE / im.width)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    for c, x, y, f in sorted(new, key=lambda c: c[2]):
        paste(im, c, f, (x - x0) * k, (y - y0) * k, max(k, .55))
    links = ''.join(L.marker(label, (x - x0) / w * 100, (y - y0) / h * 100) for label, pts in sets for x, y in pts)
    name = f'part_{area}.jpg'
    im.convert('RGB').save(os.path.join(pages.IMG, name), quality=80, optimize=True)
    return L.board(name, im.size, alt, links)


def undersigil():
    board = point_map('AR2000', sorted(modgen.UNDER_SPOTS.items()), 'Map of the Undersigil with its 20 spawn points')
    shot = rolled('AR2000', 3244, 1746, ['WORM'] * 5, ['XQLIZE'] * 3 + ['XQLIZB'] * 2 + ['XQLIZS'], 'part_AR2000_1')
    out = area_html('Where they come from', board, [f'<div class=spot>{shot}<p class=note>One possible roll at level 8.</p></div>'],
                    'The A points fill up on one visit, B on the next, then C. Every point gets one squad.')
    bands = [('Level 6 or lower', 6), ('Level 7', 7), ('Level 8', 8), ('Level 9 and up', 9)]
    totals = {b: sum(e[1] for e in modgen.UNDER_ENCOUNTERS if e[2] <= b <= e[3] and not e[4]) for _, b in bands}
    now = {}
    for _name, w, lo, hi, deep, codes in modgen.UNDER_ENCOUNTERS:
        key = squad_name(codes) + (' (after Carceri)' if deep else '')  # two kinds of the same crew are one row
        row = now.setdefault(key, [None] * len(bands))
        for i, (_, b) in enumerate(bands):
            if lo <= b <= hi:
                row[i] = (row[i] or 0) + 100 * w / totals[b]
    return (out + '<section><h2>What you can meet</h2><p class=intro>The chance of each squad at one point, by the party\'s average level. '
            'It used to be only larval worms and Trelons at every level, and sometimes a Greater Glabrezu after Carceri.</p>'
            + table(['Squad'] + [t for t, _ in bands], now.items()) + '</section>')


def baator():
    board = point_map('AR1000', [('A', modgen.BAAT_SPOTS['A']), ('B', modgen.BAAT_SPOTS['B'])],
                      'Map of Baator with its 12 spawn points and the three new groups',
                      [(c.upper(), x, y, f) for _, _, rows in modgen.BAAT_PLACED for c, x, y, f in rows])
    out = (f'<section><h2>Baator</h2>{board}<p class=note>The new fiends stand where you see them, once per save: a horned devil with two red '
           'abishai, another on his own, and two fire elementals. The A points fill up on one visit and the B points on the next.</p></section>')
    tables = ''
    for hard, title in ((True, 'With Annah or Fall-from-Grace'), (False, 'Without them')):
        old = chances(game_squads('AR1000DA' if hard else 'AR1000EA'))
        none = sum(w for _, w, c in modgen.BAAT_SQUADS[hard] if not c)
        new = chances([(w, c) for _, w, c in modgen.BAAT_SQUADS[hard] if c], none)
        rows = [(k, [old.get(k), new.get(k)]) for k in {**old, **new}]
        rows.append(('Nobody', [None, 100 * none / sum(w for _, w, _c in modgen.BAAT_SQUADS[hard])]))
        tables += f'<div><h3>{title}</h3>{table(["Squad at each point", "Before", "Now"], rows)}</div>'
    out += f'<section class=flush><div class=two>{tables}</div></section>'
    groups = [added(rows) for _, _, rows in modgen.OUTL_ONCE]
    for g in groups:
        for s in g:
            s['after'] = [c.upper() for c in s['after']]
    old = [(r['cre'], *r['points'][0][:2], 0) for r in D.all_fights()['AR1100'] if r['points'] and r['comes'] == 'stays']
    board = big_map('AR1100', groups, 1, [c[1:3] for c in old], 'part_AR1100.jpg', 'Map of the Outlands')
    when = ['Here from the start.', 'After your first trip to Baator.',
            "Once you've talked to the Pillar, if you didn't tell it where Fhjull lives."]
    out += area_html('The Outlands', board, [spot(n, pair('AR1100', g, [], f'part_AR1100_{n}'), text=t)
                                             for n, (g, t) in enumerate(zip(groups, when, strict=True), 1)],
                     'Grey dots: the Gronks and Grilligs, as before.')
    n = len(groups) + 1
    mari = added(modgen.PILL_ONCE[0][2])
    board = big_map('AR1001', [mari], n, [], 'part_AR1001.jpg', 'Map of the Pillar of Skulls')
    out += area_html('The Pillar of Skulls', board, [spot(n, pair('AR1001', mari, [], f'part_AR1001_{n}'),
                                                          text='She attacks when she sees you, and comes once.')])
    n += 1
    boss = changed('AR1101', ['XQBPTF'])
    assert len(boss) == 1, boss
    rest = [(c[0], x, y, f) for x, y, f, c in entries(D.G, 'AR1101').values() if c[0] in ('ABISHAR', 'LEMURE')]
    board = big_map('AR1101', [boss], n, [c[1:3] for c in rest], 'part_AR1101.jpg', "Map of Fhjull's home")
    out += area_html("Fhjull's home", board, [spot(n, pair('AR1101', boss, rest, f'part_AR1101_{n}'),
                     text='If you told the Pillar where Fhjull lives, he comes here in place of a cornugon. He leaves you alone unless you hit one of them.')],
                     'Grey dots: the abishai and lemures with him, as before.')
    return out


# ------------------------------------------------------------------ the pages
PARTS = [
    dict(file='hive.html', no=11, title='Hive casters', cre=modgen.HIVE_CRE, old=[('THUGB1A', 'THUGB1B', 'THUGB1C')],
         level='3 and up',
         lede="One Hive Thug in three is now a priest or a wizard. They still leave you alone until you start something. The priest "
              "heals himself and the wizard keeps his distance, so go for him first.",
         areas=[('AR0100', "The way to Ragpicker's Square"), ('AR0200', 'Outside the Mortuary'), ('AR0300', 'The marketplace'),
                ('AR0400', 'Around the Smoldering Corpse Bar')],
         random=True, short=('AIkZKpZfAzo', 'The Hive Thugs Brought a Mage'),
         save='Works in any save. The thugs already standing there stay, and the next ones can be casters.'),
    dict(file='tenement.html', no=12, title='Tenement of Thugs', cre=['XQSDMAG', 'XQSDREC'], old=[('SDVET',), ('SDMAGE',), ('SDTHUG1',)],
         ally=('XQSYBIL', 'SYBIL', "Bone Charm, Blood Charm and Adder's Tear", 'Sybil can join the fight on your side.'),
         level='6 to 8',
         lede="The Starved Dogs have seven mages instead of one, eleven recruits, and people in two rooms that used to be empty. Your ally "
              "Sybil is level 7 now, so she can hold her own.",
         areas=[('AR0403', 'Tenement of Thugs')], extra={'AR0403': [(c, *p) for c, pts in modgen.TENEMENT['AR0403']['groups'] for p in pts]},
         save="Go in for the first time after installing. If you've been inside already, the replaced veterans and thugs stay as they were."),
    dict(file='dustmen.html', no=13, title='Dustman casters', cre=modgen.DUST_CRE, old=[('DUSTMB', 'DUSTFB'), ('0201GD1',), ('DUSTHGG',)],
         level='3 and up',
         lede="One nameless Dustman in three is now a wizard or a priest. Most know a single spell, guards two or three. They only "
              "fight if you start it or get caught in the Mortuary.",
         areas=[('AR0200', 'Outside the Mortuary'), ('AR0201', 'Mortuary, first floor'), ('AR0203', 'Mortuary, third floor'),
                ('AR0205', 'Gathering Dust Bar'), ('AR0100', "The way to Ragpicker's Square")],
         random=True, save='Works in any save. The two fixed casters in the yard need one where you have not been there yet.'),
    dict(file='collectors.html', no=14, title='Collector mages', cre=modgen.COLL_CRE, old=[('COLLECTH',)],
         level='3 and up',
         lede="The nameless Collectors are level 2 mages now. They're still peaceful, but hit one and he answers with two spells, "
              "usually Magic Missile.",
         areas=[('AR0101', "Ragpicker's Square"), ('AR0100', "The way to Ragpicker's Square"), ('AR0400', 'Around the Smoldering Corpse Bar'),
                ('AR0300', 'The marketplace')],
         random=True, save='Works in any save, as the streets refill.'),
    dict(file='trashwarrens.html', no=16, title='Trash Warrens and village thugs', cre=modgen.TRASH_ALL,
         old=[('TWTHUG1A', 'TWTHUG1C', 'TWTHUG1I', 'TWTHUG1K'), ('BVTHUG1', 'BVTHUG3')],
         level='About 6',
         lede="Six of the 23 thugs here are now mages, priests or bariaur brutes. You can still talk your way past. In the Buried "
              "Village, each of the three thug spots has a one in three chance of a mage.",
         areas=[('AR0108', 'Trash Warrens'), ('AR0109', 'Buried Village')],
         save="The Trash Warrens change if you haven't been there yet. The village works in any save."),
    dict(file='catacombs.html', no=15, title='Catacombs', cre=modgen.CAT_CRE, old=[('RAT',), ('VARG',)],
         level='6 to 7 for the main hall. Come back stronger for the crypts.',
         lede="Two empty crypts now have a level 9 boss each, and three Skeleton Fiends wait in the chamber below. Nothing in the "
              "story sends you there. In the main hall, half the vargouille spawns are skeletons or shadows.",
         areas=[('AR1402', 'Mosaic Crypt'), ('AR1403', 'Dismembered Crypt'), ('AR1404', 'Under the Dismembered Crypt'),
                ('AR1400', 'Weeping Stone Catacombs')], extra=modgen.CAT_SPAWN,
         save="The two crypts work in any save. The chamber below only changes if you haven't been there."),
    dict(file='ravel.html', no=17, title="Ravel's Maze", cre=modgen.RAVEL_CRE, old=[('TRIGIT',), ('SHADOW',)],
         level='11 to 12',
         lede="Five elementals and a shambling mound live in the maze, one of each. About one wandering trigit in twelve is now one "
              "of them too. Bring +2 weapons or spells.",
         areas=[('AR0610', "Ravel's Maze")], random=True, rare=True, extra={'AR0610': modgen.RAVEL_ONCE['AR0610']['spots']}, save='Works in any save.'),
    dict(file='alley.html', no=18, title='Alley of Dangerous Angles', cre=modgen.ALLEY_CRE,
         old=[('KRYSTALL',), ('RWILL',), ('GATHUG',), ('BATHUG',)],
         level='3 to 5. The leaders are level 6, so think twice.',
         lede="Krystall and Rotten William are level 6 instead of 4 and use charms in a fight. One gang member in four is a mage. The "
              "quest is the same.",
         areas=[('AR0301', 'Alley of Dangerous Angles')], reach=200, show=('XQKRYST', 'XQRWILL'),
         save="Go in for the first time after installing."),
    dict(file='undersigil.html', no=19, title='Undersigil', cre=[r for r in modgen.UNDER_CRE if r not in modgen.UNDER_UNUSED],
         old=[('WORM',), ('GEHERLX',), ('GLABREZX',)], custom=undersigil,
         level='8 and up',
         lede="Beetles, lizardmen, orogs, salamanders, minotaurs and a gang of humans join the worms and Trelons. What you meet "
              "depends on your level. From level 9 a marilith waits in the big tunnel in the south-east.",
         save='Works in any save, from your next visit.'),
    dict(file='curst.html', no=20, title='Curst', cre=modgen.CURST_CRE, old=[('CRSTGRD',), ('CRSTTHG5',), ('CRSTCAPT',)],
         level='12 to 13',
         lede="Eleven prison guards are now officers: level 9 mages with less health and more range. A captain who heals the others "
              "stands at Vhailor's cell. In town, five guards and four thugs are casters, and still peaceful.",
         areas=[('AR0702', 'Curst Prison'), ('AR0700', 'Curst, first part'), ('AR0701', 'Curst, second part')], reach=330,
         gone={'AR0702': {(x, y) for _, x, y in modgen.CURST_GONE['AR0702']}}, extra={'AR0702': modgen.CURST_ADD['AR0702']['spots']},
         save="Each of the three areas changes if you haven't been there. The extra guards near Trias come in any save."),
    dict(file='wererats.html', no=21, title='Wererat shamans', cre=modgen.WRAT_CRE, old=[('WRAT01',), ('SPELRAT',)],
         level='About 7',
         lede="One wererat in four in the Warrens of Thought is now a priest, in blue. He blesses the pack, throws two Spiritual "
              "Hammers and heals himself once.",
         areas=[('AR1600', 'Warrens of Thought')], random=True, save='Works in any save. If you have been there before, the wererats still standing stay as they were.'),
    dict(file='wereratmages.html', no=22, title='Wererat mages', cre=modgen.WRMG_CRE, old=[('WERERAT',)],
         level='About 8',
         lede="Three of the ten wererats in Lothar's dungeon, the ones in red, are now mages. They stay back and cast while the other "
              "seven rush you. Reach them and they drop fast.",
         areas=[('AR0508', "Lothar's dungeon")], reach=700, save="Go in for the first time after installing."),
    dict(file='baator.html', no=23, title='Baator and the Outlands', cre=[c for c in modgen.BAAT_CRE if c != 'XQBPTF'], custom=baator,
         old=[('CORNUG1',), ('ABISHAR1',), ('ABISHAG1',), ('ABISHAB1',), ('NUPPER1',), ('LEMURE1',)],
         level='14',
         lede="Horned devils and fire elementals have moved in, a marilith guards the Pillar of Skulls, and a pit fiend comes for "
              "Fhjull. She and the pit fiend come once and carry good loot.",
         save='Works in any save, from your next visit.'),
    dict(file='escaped.html', no=24, title='Escaped prisoners', cre=modgen.ESC_CRE, old=[('TRELON',)],
         level='12 to 13',
         lede="Nine prisoners got out of Curst Prison and live in the caves under the town. They attack on sight. Four took the "
              "southern crossroads from the Trelons, and five wait on the path from the prison to the Hermit.",
         areas=[('AR0708', 'Curst Underground')], reach=420, extra={'AR0708': modgen.ESC_ADD['AR0708']['spots']},
         save="The five near the prison tunnel come in any save. The four at the crossroads only if you haven't been in the caves yet."),
    dict(file='deadnations.html', no=25, title='Dead Nations', cre=modgen.DEAD_CRE, old=[('DN_SKEL1',), ('ACASTE',)],
         level='About 7',
         lede="Four of the 17 nameless skeletons are now priests, in blue, or mages, in red. They only cast once you're enemies. Each "
              "hit from Acaste can paralyse you for 5 seconds unless you save against death.",
         areas=[('AR1500', 'Dead Nations')], reach=420, save="Go in for the first time after installing."),
]


def areas_html(p):
    codes, out, n = set(p['cre']), '', 1
    for area, title in p['areas']:
        spots = changed(area, codes, p.get('gone', {}).get(area, ())) + added(p.get('extra', {}).get(area, []))
        assert spots, f"{p['file']}: nothing changed in {area}"
        groups = cluster(spots, p.get('reach', 420))
        roll(groups, codes, p.get('rare'))
        names = {name_of(c) for s in spots for c in s['before']}
        taken = {(s['x'], s['y']) for s in spots}
        same = [(c['cre'], c['x'], c['y'], c['dir']) for c in D.creatures_in(area)
                if c['name'] in names and (c['x'], c['y']) not in taken and not c['made']]
        same = list(dict.fromkeys(same))
        mixed = lambda s: any(c in codes for c in s['after']) and any(c not in codes for c in s['after'])  # noqa: E731
        pick = [max(range(len(groups)), key=lambda i: (
            len({c[0] for c in shown(groups[i], 'after') if c[0] in codes} if p.get('rare') else {c for s in groups[i] for c in s['after'] if c in codes}), len(groups[i])))] if p.get('random') else [
            i for i, g in enumerate(groups) if not p.get('show') or any(c in p['show'] for s in g for c in s['after'])]
        # the other numbers have no picture of their own: they point at the nearest one there is
        to = {n + i: n + min(pick, key=lambda j: abs(j - i)) for i in range(len(groups))}
        board = big_map(area, groups, n, [c[1:3] for c in same], f"part_{p['no']}_{area}.jpg", f'Map of {title} with the changed enemies', to)
        note = f'{len(spots)} spot{"s" if len(spots) > 1 else ""} changed.'
        if any(mixed(s) for s in spots):
            note += ' This is one possible roll.'
        if same:
            note += f' Grey dots: {plural(len(same), " or ".join(sorted(names)))}, as before.' if len(names) == 1 else f' Grey dots: {len(same)} others, as before.'
        out += area_html(title, board, [spot(n + i, pair(area, groups[i], same, f"part_{p['no']}_{area}_{i + 1}",
                                                         'One roll' if any(mixed(s) for s in groups[i]) else 'Now')) for i in pick], note)
        n += len(groups)
    return out


def check_sandbox():
    names = {n for n, _ in after_game().names('CRE')}
    for p in PARTS:
        gone = [c for c in p['cre'] if c not in names]
        assert not gone, f"{p['title']}: {gone[:3]} not in the sandbox copy; run sbinstall.py with every component first"


def build(only=()):
    check_sandbox()
    for p in PARTS:
        if only and p['file'] not in only:
            continue
        title = next(t for n, t, _ in modgen.PARTS if n == p['no'])
        assert title == p['title'], (title, p['title'])
        body = p['custom']() if p.get('custom') else areas_html(p)
        new = pages.cards([(r, CLASS.get(r, '')) for r in p['cre']])
        old = ''.join(old_card(name_of(o[0]), '', *o) for o in p['old'])
        if p.get('ally'):  # not an enemy: a section of its own, green rings
            res, was, uses, text = p['ally']
            before = old_card(name_of(was), '', was).replace('class="foe"', 'class="foe ally"').replace('</h4>', ' <span>before</span></h4>')
            before = re.sub(r'<div><dt>XP</dt>.*?</div>', '', before)
            body += f'<section><h2>Your ally</h2><p class=intro>{E(text)}</p><div class=foes>{pages.creature_card(res, "", uses)}{before}</div></section>'
        clip = pages.short(*p['short']) if p.get('short') else ''
        places = ', '.join(f'{t} ({a})' for a, t in p['areas']) if p.get('areas') else ', '.join(modgen_areas(p['no']))
        page(p['file'], p['no'], p['lede'], body, new, old, p['level'], places, p['save'], clip)
        print(p['file'], 'ok', flush=True)


def page(file, no, lede, middle, new, old, level, where, save, clip=''):
    """Every part's page, the Mausoleum's too: the same pieces in the same order."""
    _, title, _, _, picture, _ = next(a for a in L.AREAS if a[0] == file)
    middle = middle.replace(f'<h2>{E(title)}</h2>', '<h2>Where they are</h2>')  # one area, named the same as the page
    film = f'<section><h2>Watch it</h2>{clip}</section>' if clip else ''
    L.frame('pst_encounters/' + file, title, f'''{L.head(title, E(lede), 'img/' + picture, L.component(no))}
<main>
{middle}
<section><h2>The new enemies</h2><div class=foes>{new}</div></section>
<section><h2>The originals</h2><div class="foes small">{old}</div></section>
{film}
<section><h2>Before you install</h2><dl class=facts><dt>Party level</dt><dd>{E(level)}</dd><dt>Where</dt><dd>{E(where)}</dd><dt>Your save</dt><dd>{E(save)}</dd></dl></section>
</main>
{L.neighbours(file)}''', lede, file, 'pst_encounters/img/' + picture)


AREA_TITLES = {'AR2000': 'Undersigil', 'AR1000': 'Baator', 'AR1100': "Outlands, near Fhjull's home",
               'AR1001': 'Pillar of Skulls', 'AR1101': "Fhjull's home"}


def modgen_areas(no):
    return [f'{AREA_TITLES[a]} ({a})' for n, _, areas in modgen.PARTS if n == no for a in areas]


if __name__ == '__main__':
    build(sys.argv[1:])
