"""One website page per optional component: docs/pst_encounters/<file>.html, all with the same parts.

  python -I partpages.py [file.html ...]      (pages.py runs it too)

What each page has: the party level, what the place is like in the game, what the component changes, a map of every changed area
with the new enemies drawn on it, the same spot before and after, and a card for every old and new enemy.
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
import modgen, pages, are, spawn, scripts  # noqa: E402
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


def big_map(area, groups, first, same):
    """The whole area with the changed enemies drawn larger than life, a numbered link per group and grey dots for `same`."""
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
        links += f'<a href="#p{n}" style="left:{cx / im.width * 100:.1f}%;top:{cy / im.height * 100:.1f}%">{n}</a>'
    return im.convert('RGB'), links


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
    out = ''
    for tag, label, them in (('before', 'Before', before), ('after', after_label, after)):
        w, h = scene(area, box, them, f'{stem}_{tag}.jpg', fresh if tag == 'after' else ())
        out += (f'<figure><img src="img/{stem}_{tag}.jpg" width={w} height={h} loading=lazy alt="{label}: {E(who(them))}">'
                f'<figcaption><b>{label}:</b> {E(who(them))}</figcaption></figure>')
    return f'<div class=ba>{out}</div>'


CSS = '''<style>.over{position:relative;margin:14px 0}.over img{width:100%}
.over a{position:absolute;transform:translate(-50%,-50%);width:28px;height:28px;border-radius:50%;background:#d9a24a;color:#17171a;
font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center;text-decoration:none;box-shadow:0 0 0 3px #17171aaa}
.over a:hover,.over a:focus{background:#fff}.ba{display:grid;grid-template-columns:1fr 1fr;gap:12px}.ba figure{margin:0}
.ba img{width:100%;height:auto}.ba figcaption{color:#e8e6e1}.ba b{color:#d9a24a}.scroll{overflow-x:auto}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:4px 16px;max-width:820px;margin:18px 0}.facts dt{color:#d9a24a}.facts dd{margin:0}
@media(max-width:760px){.ba,.cards{grid-template-columns:1fr}.over a{width:22px;height:22px;font-size:12px}.facts{grid-template-columns:1fr}}</style>'''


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


def odds(squads, none=0):
    total = sum(w for w, _ in squads) + none
    rows = {}
    for w, codes in squads:
        rows[squad_name(codes)] = rows.get(squad_name(codes), 0) + w
    return ''.join(f'<tr><td>{E(k)}</td><td>{100 * w / total:.0f}%</td></tr>' for k, w in sorted(rows.items(), key=lambda t: -t[1])) + (
        f'<tr><td>Nobody</td><td>{100 * none / total:.0f}%</td></tr>' if none else '')


def spread(codes, x, y, step=75):
    n = len(codes)
    cols = min(3, n)
    out = []
    for i, c in enumerate(codes):
        row, col = divmod(i, cols)
        inrow = min(cols, n - row * cols)
        out.append((c.upper(), int(x + (col - (inrow - 1) / 2) * step * 1.3), int(y + (row - (n - 1) // cols / 2) * step), 0))
    return out


def rolled(area, x, y, before, after, stem, title):
    """One spot with a sample squad of the game and one of ours."""
    b, a = spread(before, x, y), spread(after, x, y)
    box = frame(area, [(c[1], c[2]) for c in a + b])
    out = ''
    for tag, label, them in (('before', 'Before', b), ('after', 'Now', a)):
        w, h = scene(area, box, them, f'{stem}_{tag}.jpg')
        out += (f'<figure><img src="img/{stem}_{tag}.jpg" width={w} height={h} loading=lazy alt="{label}: {E(who(them))}">'
                f'<figcaption><b>{label}:</b> {E(who(them))}</figcaption></figure>')
    return f'<p>{E(title)}</p><div class=ba>{out}</div>'


def point_map(area, sets, alt, new=()):
    """A map with the game's own spawn points, lettered by set, and the added creatures drawn on it."""
    path = D.map_file(area)
    x0, y0, w, h = D.drawn_part(path)
    im = Image.open(path).convert('RGBA').crop((int(x0), int(y0), int(x0 + w), int(y0 + h)))
    k = min(1, WIDE / im.width)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    for c, x, y, f in sorted(new, key=lambda c: c[2]):
        paste(im, c, f, (x - x0) * k, (y - y0) * k, max(k, .55))
    links = ''.join(f'<a style="left:{(x - x0) / w * 100:.1f}%;top:{(y - y0) / h * 100:.1f}%">{E(label)}</a>'
                    for label, pts in sets for x, y in pts)
    name = f'part_{area}.jpg'
    im.convert('RGB').save(os.path.join(pages.IMG, name), quality=80, optimize=True)
    return f'<div class=over><img src="img/{name}" width={im.width} height={im.height} alt="{E(alt)}">{links}</div>'


def undersigil():
    before = game_squads('AR2000EA')
    late = game_squads('AR2000A')
    out = point_map('AR2000', sorted(modgen.UNDER_SPOTS.items()), 'Map of the Undersigil with its 20 spawn points')
    out += ('<p>Each letter is a spawn point. The game uses set A on one visit, B on the next, then C, and rolls one squad for every point '
            'in the set. That works as it always did; only the squads are new.</p>')
    out += rolled('AR2000', 3244, 1746, ['WORM'] * 5, ['XQLIZE'] * 3 + ['XQLIZB'] * 2 + ['XQLIZS'], 'part_AR2000_1',
                  'The same spot, with one possible roll at level 8:')
    out += f'<h3>Before</h3><div class=scroll><table><tr><th>Squad</th><th>Chance per point</th></tr>{odds(before)}</table></div>'
    glab = 100 * next(w for w, c in late if c[0].startswith('GLAB')) / sum(w for w, _ in late)
    out += (f'<p>After Carceri a Greater Glabrezu could turn up too, at most points about {glab:.0f}% of the time. The squads never looked at '
            'your level.</p><h3>Now</h3>')
    bands = [('6 or lower', 6), ('7', 7), ('8', 8), ('9 and up', 9)]
    totals = {b: sum(e[1] for e in modgen.UNDER_ENCOUNTERS if e[2] <= b <= e[3] and not e[4]) for _, b in bands}
    rows = ''
    for name, w, lo, hi, deep, codes in modgen.UNDER_ENCOUNTERS:
        cells = ''.join(f'<td>{f"{100 * w / totals[b]:.0f}%" if lo <= b <= hi else "-"}</td>' for _, b in bands)
        rows += f'<tr><td>{E(squad_name(codes))}{" (after Carceri)" if deep else ""}</td>{cells}</tr>'
    out += ('<p>The chance of each squad at one point, by the party\'s average level.</p><div class=scroll><table><tr><th>Squad</th>'
            + ''.join(f'<th>Level {t}</th>' for t, _ in bands) + f'</tr>{rows}</table></div>')
    return out


def baator():
    out = '<h2>Baator</h2>' + point_map('AR1000', [('A', modgen.BAAT_SPOTS['A']), ('B', modgen.BAAT_SPOTS['B'])],
                                        'Map of Baator with its 12 spawn points and the three new groups',
                                        [(c.upper(), x, y, f) for _, _, rows in modgen.BAAT_PLACED for c, x, y, f in rows])
    out += ('<p>The game fills the six A points on one visit and the six B points on the next, with one squad each. The points are the '
            "game's own. The squads are tougher when Annah or Fall-from-Grace is with you, also in the original.</p>")
    out += ('<p>The new fiends on the map stand where you see them, once per save: a horned devil with two red abishai, another horned devil '
            'on his own, and two fire elementals. They no longer turn up at the lettered points. In return about three points in ten stay empty.</p>')
    for hard, title in ((True, 'With Annah or Fall-from-Grace'), (False, 'Without them')):
        old = game_squads('AR1000DA' if hard else 'AR1000EA')
        new = [(w, c) for _, w, c in modgen.BAAT_SQUADS[hard] if c]
        none = sum(w for _, w, c in modgen.BAAT_SQUADS[hard] if not c)
        head = '<tr><th>Squad</th><th>Chance per point</th></tr>'
        out += (f'<h3>{title}</h3><div class=ba><div class=scroll><b>Before</b><table>{head}{odds(old)}</table></div>'
                f'<div class=scroll><b>Now</b><table>{head}{odds(new, none)}</table></div></div>')
    groups = [added(rows) for _, _, rows in modgen.OUTL_ONCE]
    for g in groups:
        for s in g:
            s['after'] = [c.upper() for c in s['after']]
    old = [(r['cre'], *r['points'][0][:2], 0) for r in D.all_fights()['AR1100'] if r['points'] and r['comes'] == 'stays']
    im, links = big_map('AR1100', groups, 1, [c[1:3] for c in old])
    im.save(os.path.join(pages.IMG, 'part_AR1100.jpg'), quality=80, optimize=True)
    out += ('<h2>The Outlands</h2><p>Three new groups, once each. The two fire elementals are there from the start. The horned devil with '
            "its two red abishai comes after your first trip to Baator. The pit fiend waits outside Fhjull's home once you have talked to the "
            'Pillar, but only if you kept quiet about where Fhjull lives. The grey dots are the Gronks and Grilligs, '
            'who were here already and still are.</p>'
            f'<div class=over><img src="img/part_AR1100.jpg" width={im.width} height={im.height} alt="Map of the Outlands">{links}</div>')
    for n, g in enumerate(groups, 1):
        out += f'<div class=map id=p{n}><h3>{n}. {E(who(shown(g, "after")))}</h3>{pair("AR1100", g, [], f"part_AR1100_{n}")}</div>'
    n = len(groups) + 1
    mari = added(modgen.PILL_ONCE[0][2])
    im, links = big_map('AR1001', [mari], n, [])
    im.save(os.path.join(pages.IMG, 'part_AR1001.jpg'), quality=80, optimize=True)
    out += ('<h2>The Pillar of Skulls</h2><p>One marilith stands on the way in and attacks when she sees you. She comes once. The Pillar, '
            'its questions and the Blood War patrol are the same.</p>'
            f'<div class=over><img src="img/part_AR1001.jpg" width={im.width} height={im.height} alt="Map of the Pillar of Skulls">{links}</div>'
            f'<div class=map id=p{n}><h3>{n}. Marilith</h3>{pair("AR1001", mari, [], f"part_AR1001_{n}")}</div>')
    n += 1
    boss = changed('AR1101', ['XQBPTF'])
    assert len(boss) == 1, boss
    rest = [(c[0], x, y, f) for x, y, f, c in entries(D.G, 'AR1101').values() if c[0] in ('ABISHAR', 'LEMURE')]
    im, links = big_map('AR1101', [boss], n, [c[1:3] for c in rest])
    im.save(os.path.join(pages.IMG, 'part_AR1101.jpg'), quality=80, optimize=True)
    out += ("<h2>Fhjull's home</h2><p>If you told the Pillar where Fhjull lives, fiends come for him the next time you visit and say "
            'goodbye. A cornugon used to lead them. Now a pit fiend does, with the same three red abishai and six lemures (the grey dots). '
            'They leave you alone unless you hit one of them.</p>'
            f'<div class=over><img src="img/part_AR1101.jpg" width={im.width} height={im.height} alt="Map of Fhjull\'s home">{links}</div>'
            f'<div class=map id=p{n}><h3>{n}. Pit Fiend</h3>{pair("AR1101", boss, rest, f"part_AR1101_{n}")}</div>')
    return out


# ------------------------------------------------------------------ the pages
PARTS = [
    dict(file='hive.html', no=11, title='Hive casters', cre=modgen.HIVE_CRE, old=[('THUGB1A', 'THUGB1B', 'THUGB1C')],
         level='3 and up. These are the first streets you see after the Mortuary, and you keep coming back to them.',
         lede='Every third Hive Thug that turns up on the streets is now a priest or a wizard.',
         was='Hive Thugs hang around the four big Hive streets. They only fight if you attack them or the talk goes wrong, and new '
             'ones are there each time you come back. Every one of them just hits you with a knife or a club.',
         now='A thug spot has two chances in three of a thug, one in six of a priest and one in six of a wizard. They say what the '
             'thugs say and leave you alone just the same. In a fight the priest heals himself and the wizard starts from a distance, so go for him '
             'first.',
         areas=[('AR0100', "The way to Ragpicker's Square"), ('AR0200', 'Outside the Mortuary'), ('AR0300', 'The marketplace'),
                ('AR0400', 'Around the Smoldering Corpse Bar')],
         random=True, short=('AIkZKpZfAzo', 'The Hive Thugs Brought a Mage'),
         save='Works in any save. The thugs already standing there stay, and the next ones can be casters.'),
    dict(file='tenement.html', no=12, title='Tenement of Thugs', cre=['XQSDMAG', 'XQSDREC', 'XQSYBIL'],
         cre_title='New and changed characters', old=[('SDVET',), ('SDMAGE',), ('SDTHUG1',), ('SYBIL',)],
         level='about 6 to 8. In our save the Nameless One was level 8 here and the party averaged 6.',
         lede="The Starved Dogs' den now fields seven mages and eleven recruits, and Sybil is a level 7 fighter with charms.",
         was='The Starved Dogs are a Hive gang, and this warehouse is theirs. You fight room by room: Barking Thugs, seven veterans and one mage. '
             'Once the alarm goes off they come looking for you.',
         now="Two veterans and one Barking Thug are now mages, and three Barking Thugs are now recruits. One empty room has a mage, "
             "a Barking Thug and four recruits; the other has two mages and four recruits. The recruits are weaker than the regular "
             "thugs and carry clubs, but there are eleven of them, so don't walk in with half the party hurt. Sybil is level 7 and "
             "uses a Bone Charm, a Blood Charm and an Adder's Tear in a fight. The mages answer the alarm like everyone else.",
         areas=[('AR0403', 'Tenement of Thugs')], extra={'AR0403': [(c, *p) for c, pts in modgen.TENEMENT['AR0403']['groups'] for p in pts]},
         save="Go in for the first time after installing. If you've been inside already, the replaced veterans and thugs stay as they were."),
    dict(file='dustmen.html', no=13, title='Dustman casters', cre=modgen.DUST_CRE, old=[('DUSTMB', 'DUSTFB'), ('0201GD1',), ('DUSTHGG',)],
         level='3 and up. The Mortuary is where the game starts.',
         lede='Every third nameless Dustman is now a wizard or a priest.',
         was="Dustmen fill the Mortuary, its yard and the Gathering Dust Bar. They're the weakest people in the game, with 4 hit points, and "
             'they only fight if you start it or get caught in the Mortuary.',
         now='A Dustman spot has one chance in six of a wizard and one in six of a priest. Plain Dustmen know a single spell, guards two or '
             'three. Two of the six standing in the Mortuary yard are always casters. Dustmen with a name are the same as before.',
         areas=[('AR0200', 'Outside the Mortuary'), ('AR0201', 'Mortuary, first floor'), ('AR0203', 'Mortuary, third floor'),
                ('AR0205', 'Gathering Dust Bar'), ('AR0100', "The way to Ragpicker's Square")],
         random=True, save='Works in any save. The two fixed casters in the yard need one where you have not been there yet.'),
    dict(file='collectors.html', no=14, title='Collector mages', cre=modgen.COLL_CRE, old=[('COLLECTH',)],
         level='3 and up.', lede='The nameless Collectors in the Hive are level 2 mages now.',
         was='Collectors pick up bodies in the Hive and sell them to the Dustmen. They have 5 hit points, never start a fight and are '
             'mostly there to talk to.',
         now='Same robes, same talk, still peaceful. If you attack one he answers with two spells, usually Magic Missile. The others don\'t '
             'join in. Collectors with a name, and the ones guarding Sharegrave, are unchanged.',
         areas=[('AR0101', "Ragpicker's Square"), ('AR0100', "The way to Ragpicker's Square"), ('AR0400', 'Around the Smoldering Corpse Bar'),
                ('AR0300', 'The marketplace')],
         random=True, save='Works in any save, as the streets refill.'),
    dict(file='trashwarrens.html', no=16, title='Trash Warrens and village thugs', cre=modgen.TRASH_ALL,
         old=[('TWTHUG1A', 'TWTHUG1C', 'TWTHUG1I', 'TWTHUG1K'), ('BVTHUG1', 'BVTHUG3')],
         level='about 6. In our saves the Nameless One was level 6 in the Trash Warrens and 6 to 8 in the village.',
         lede='Six of the thugs in the Trash Warrens are now a mage, a priest or a bariaur brute, and the Buried Village can have a mage.',
         was='Under Ragpicker\'s Square, gangs of thugs stand in the tunnels and shake you down on the way to the Buried Village. '
             'There are 23 of them, all with the same knife work. The village has a few thugs of its own.',
         now='Two mages, two priests and two brutes are mixed in with the 17 thugs who are left. You can still talk your way past. If it '
             'comes to a fight, the group in the east has a mage and a priest together. In the village, each of the three thug spots has '
             'a one in three chance of a mage.',
         areas=[('AR0108', 'Trash Warrens'), ('AR0109', 'Buried Village')],
         save="The Trash Warrens change if you haven't been there yet. The village works in any save."),
    dict(file='catacombs.html', no=15, title='Catacombs', cre=modgen.CAT_CRE, old=[('RAT',), ('VARG',)],
         level='about 6 to 7 for the main hall, and come back stronger for the crypts. The two bosses are level 9, and our party averaged 6 when '
               'it first got here.',
         lede='The empty crypts under the Buried Village have something in them now.',
         was="The Weeping Stone Catacombs are full of rats, ghouls and vargouilles. Two of the side crypts are completely empty, and the "
             'chamber under one of them has three cranium rats with 3 hit points each.',
         now='The Mosaic Crypt has a level 9 skeleton priest with two large shadows. The Dismembered Crypt has a level 9 skeleton mage with '
             'a priest, a guardian and three warriors, and the chamber below has three Skeleton Fiends. All of that is optional: nothing in '
             'the story sends you in. In the main hall, half of the vargouille spawns are now a skeleton or a shadow.',
         areas=[('AR1402', 'Mosaic Crypt'), ('AR1403', 'Dismembered Crypt'), ('AR1404', 'Under the Dismembered Crypt'),
                ('AR1400', 'Weeping Stone Catacombs')], extra=modgen.CAT_SPAWN,
         save="The two crypts work in any save. The chamber below only changes if you haven't been there."),
    dict(file='ravel.html', no=17, title="Ravel's Maze", cre=modgen.RAVEL_CRE, old=[('TRIGIT',), ('SHADOW',)],
         level='about 11 to 12. Our party averaged between 8 and 9.',
         lede='Five elementals and a shambling mound now live in the maze, one of each.',
         was='Ravel Puzzlewell is locked in a hedge maze. Trigits, her walking bramble creatures, turn up along the paths and keep coming back, and '
             'shadows close in on you on the way out. A trigit has 49 hit points and does one thing: hit you.',
         now='A fire, an air, an earth, a water and a magma elemental and a shambling mound each have a place in the maze and come once. The '
             '13 wandering spots are still trigits nearly all the time, with one in twelve a new creature. Bring +2 weapons or spells: the '
             "air, earth, fire and water elementals can't be hurt by anything less, and the magma one needs +1. Fire does nothing to the fire "
             "and magma elementals or the mound. Ravel, her own trigits and the shadows are the same.",
         areas=[('AR0610', "Ravel's Maze")], random=True, rare=True, extra={'AR0610': modgen.RAVEL_ONCE['AR0610']['spots']}, save='Works in any save.'),
    dict(file='alley.html', no=18, title='Alley of Dangerous Angles', cre=modgen.ALLEY_CRE,
         old=[('KRYSTALL',), ('RWILL',), ('GATHUG',), ('BATHUG',)],
         level='3 to 5 if you only do business with the gangs. The two leaders are level 6, so think twice before you attack one.',
         lede='Both gang leaders are tougher and use charms, and one gang member in four is a mage.',
         was="Two gangs share this alley off the marketplace: Krystall's Razor Angels and Rotten William's Darkalley Shivs. You can pay the "
             'toll, work for either leader against the other, or fight. They are all knife fighters with 10 hit points, and the leaders have 22.',
         now='Krystall and Rotten William went from level 4 to 6. In a fight both heal themselves with charms and throw one or two at you, each '
             'once. A gang spot is a mage one time in four. The quest and everything they say are the same.',
         areas=[('AR0301', 'Alley of Dangerous Angles')], reach=200, show=('XQKRYST', 'XQRWILL'),
         save="Go in for the first time after installing."),
    dict(file='undersigil.html', no=19, title='Undersigil', cre=[r for r in modgen.UNDER_CRE if r not in modgen.UNDER_UNUSED],
         old=[('WORM',), ('GEHERLX',), ('GLABREZX',)], custom=undersigil,
         level="about 8 and up. We have no save from down here, but you get in from the Clerk's Ward, where our Nameless One was level 9 to "
               '11 and the party averaged 8.',
         lede="The big cave under the Clerk's Ward now has beetles, lizardmen, orogs and more next to its worms and Trelons.",
         was='The Undersigil is a side area with nothing to do in it but fight and loot. Larval Worms and Trelons come in packs of three '
             'to six, and there are new ones on every visit. People mostly come here for the experience.',
         now='The worms and Trelons are still around. You can also run into beetles, lizardmen, orogs, salamanders, minotaurs, a gang of '
             'humans. What you get depends on the party\'s level. A point is a bit easier than before and gives less experience: about 14,000 '
             'at level 9, where it was 25,000. From level 9 a marilith stands in the big tunnel in the south-east. You meet her once, only '
             '+2 weapons or better hurt her, and she drops a Mirror of Imaging and a Chaos Feather.',
         save='Works in any save, from your next visit.'),
    dict(file='curst.html', no=20, title='Curst', cre=modgen.CURST_CRE, old=[('CRSTGRD',), ('CRSTTHG5',), ('CRSTCAPT',)],
         level='12 to 13. Our party averaged between 9 and 11.',
         lede='Some of the guards in Curst and its prison are now officers who cast spells, and Vhailor\'s cell has a captain on the door.',
         was='Curst is the gate town to Carceri. The guards in town leave you alone unless you make trouble. The prison under it is '
             'a long fight against 55 of them, all with the same axes and the same 55 hit points.',
         now='In the prison, eleven guards are officers: level 9 mages with less health than a guard and a lot more range. A captain who can '
             'heal other guards stands in front of Vhailor, in place of four guards. Two more officers and a guard watch the way to Trias. In '
             'town, five guards and four thugs are casters, and as peaceful as before.',
         areas=[('AR0702', 'Curst Prison'), ('AR0700', 'Curst, first part'), ('AR0701', 'Curst, second part')], reach=330,
         gone={'AR0702': {(x, y) for _, x, y in modgen.CURST_GONE['AR0702']}}, extra={'AR0702': modgen.CURST_ADD['AR0702']['spots']},
         save="Each of the three areas changes if you haven't been there. The extra guards near Trias come in any save."),
    dict(file='wererats.html', no=21, title='Wererat shamans', cre=modgen.WRAT_CRE, old=[('WRAT01',), ('SPELRAT',)],
         level='about 7. Our party averaged 6.',
         lede='One wererat in four in the Warrens of Thought is now a shaman.',
         was="The Warrens of Thought belong to Many-as-One, the cranium rat hive mind. If you're on bad terms, you fight packs of wererats "
             'and cranium rats with a spell-casting rat in each. The wererats only bite.',
         now='A wererat spot has a one in four chance of a level 4 priest in blue. He has the same 25 hit points, blesses the pack, throws '
             'two Spiritual Hammers and heals himself once. The two named guards and the rats are the same.',
         areas=[('AR1600', 'Warrens of Thought')], random=True, save='Works in any save. If you have been there before, the wererats still standing stay as they were.'),
    dict(file='wereratmages.html', no=22, title='Wererat mages', cre=modgen.WRMG_CRE, old=[('WERERAT',)],
         level='about 8. Our party averaged 6.',
         lede="Three of the ten wererats in Lothar's dungeon are now mages.",
         was="Lothar, the Master of the Bones, lives behind a dungeon of skulls. Ten wererats have a den in its south-west corner, and "
             'all ten rush you and bite.',
         now='Three of them, in red, are level 5 mages who stay back with Magic Missile, Blindness and one Ball Lightning. Seven still rush '
             'you. Their health is the same, so the mages drop fast if you reach them.',
         areas=[('AR0508', "Lothar's dungeon")], reach=700, save="Go in for the first time after installing."),
    dict(file='baator.html', no=23, title='Baator and the Outlands', cre=[c for c in modgen.BAAT_CRE if c != 'XQBPTF'], custom=baator,
         old=[('CORNUG1',), ('ABISHAR1',), ('ABISHAG1',), ('ABISHAB1',), ('NUPPER1',), ('LEMURE1',)],
         level='14. Our party averaged 11.',
         lede='Horned devils and fire elementals join the fiends of Baator and the Outlands. A marilith waits at the Pillar of Skulls, and a pit fiend comes for Fhjull.',
         was="You cross the Outlands to Fhjull Forked-Tongue's home and go through Baator to reach the Pillar of Skulls. In Baator, packs "
             'of abishai, nupperibos and lemures wait at six spots, with new ones on every visit. The Outlands only have Gronks and '
             'Grilligs. Nobody attacks you at the Pillar. If you tell it where Fhjull lives, a cornugon and nine lesser fiends attack him at home.',
         now='Baator rolls fewer fiends, and the new ones have fixed places: two horned devils, one with two red abishai, and a pair of fire '
             'elementals. The marilith and the pit fiend are one fight each and carry good loot. She has the best armour and the most health '
             'here and needs +2 weapons. He casts five spells before he closes in, heals as you fight, and only +3 weapons and spells hurt '
             'him. The Damsel in Distress is the same.',
         save='Works in any save, from your next visit.'),
    dict(file='escaped.html', no=24, title='Escaped prisoners', cre=modgen.ESC_CRE, old=[('TRELON',)],
         level='12 to 13. Our party averaged between 9 and 11.',
         lede='Some prisoners got out of Curst Prison and now live in the caves under the town.',
         was='The caves connect the tavern, the prison and the town. Fifteen Trelons hunt in the middle, eleven of them as one '
             'pack. A hermit and a bootlegger live there too.',
         now='Four of the Trelons at the southern crossroads are gone. A minotaur, a sorceress and two Curst prisoners stand there now. Five more '
             'are on the path from the prison tunnel to the Hermit: a level 10 yuan-ti priest who heals himself, a tiefling, a bariaur, a '
             'Godsman and one more prisoner. They attack on sight. The other eleven Trelons are still around.',
         areas=[('AR0708', 'Curst Underground')], reach=420, extra={'AR0708': modgen.ESC_ADD['AR0708']['spots']},
         save="The five near the prison tunnel come in any save. The four at the crossroads only if you haven't been in the caves yet."),
    dict(file='deadnations.html', no=25, title='Dead Nations', cre=modgen.DEAD_CRE, old=[('DN_SKEL1',), ('ACASTE',)],
         level='about 7. Our party averaged 6.',
         lede='Four skeletons in the Dead Nations can cast, and Acaste the ghoul queen can paralyse you.',
         was='The undead here leave you alone until you start something. The skeletons have 7 hit points each. Acaste has 30 hit '
             'points and hits hard, but her claws do nothing else.',
         now='Two of the 17 nameless skeletons are priests in blue rags and two are mages in red. One of each stands at the gate to the Silent '
             'King, and the others walk the halls. They talk and patrol like before and only cast once you are enemies. Each hit from Acaste '
             'can paralyse for 5 seconds (one turn in turn-based combat) unless you save against death. Her stats are the same.',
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
        im, links = big_map(area, groups, n, [c[1:3] for c in same])
        name = f"part_{p['no']}_{area}.jpg"
        im.save(os.path.join(pages.IMG, name), quality=80, optimize=True)
        out += (f'<h2>{E(title)}</h2><div class=over><img src="img/{name}" width={im.width} height={im.height} '
                f'alt="Map of {E(title)} with the changed enemies">{links}</div>')
        mixed = lambda s: any(c in codes for c in s['after']) and any(c not in codes for c in s['after'])  # noqa: E731
        rolls = any(mixed(s) for s in spots)
        note = f'{len(spots)} spot{"s" if len(spots) > 1 else ""} changed.'
        if rolls:
            note += ' What you see is one possible roll.'
        if same:
            note += f' Grey dots: {plural(len(same), " or ".join(sorted(names)))} that stayed the same.' if len(names) == 1 else (
                f' Grey dots: {len(same)} of the same enemies that stayed as they were.')
        out += f'<p class=note>{E(note)}</p>'
        pick = [max(range(len(groups)), key=lambda i: (
            len({c[0] for c in shown(groups[i], 'after') if c[0] in codes} if p.get('rare') else {c for s in groups[i] for c in s['after'] if c in codes}), len(groups[i])))] if p.get('random') else [
            i for i, g in enumerate(groups) if not p.get('show') or any(c in p['show'] for s in g for c in s['after'])]
        cards = ''
        for i, g in enumerate(groups):
            if i in pick:
                cards += (f'<div class=map id=p{n + i}><h3>Spot {n + i}</h3>'
                          + pair(area, g, same, f"part_{p['no']}_{area}_{i + 1}", 'One possible roll' if any(mixed(s) for s in g) else 'Now') + '</div>')
        if len(pick) < len(groups):  # the other numbers have no picture of their own: they point at the one there is
            for i in range(len(groups)):
                if i not in pick:
                    out = out.replace(f'href="#p{n + i}"', f'href="#p{n + min(pick, key=lambda j: abs(j - i))}"')
        out += cards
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
        new = ''.join(pages.creature_card(r, CLASS.get(r) or ('casts spells' if r in modgen.CASTERS else ''), None) for r in p['cre'])
        old = ''.join(old_card(name_of(o[0]), '', *o) for o in p['old'])
        clip = f"<h2>Watch it</h2>{pages.short(*p['short'])}" if p.get('short') else ''
        places = ', '.join(f'{t} ({a})' for a, t in p['areas']) if p.get('areas') else ', '.join(modgen_areas(p['no']))
        pages.page(p['file'], p['title'], f'''{CSS}<h1>{E(p["title"])}</h1>
<p>{E(p["lede"])}</p>
<dl class=facts><dt>Party level</dt><dd>{E(p["level"][0].upper() + p["level"][1:])}</dd><dt>Where</dt><dd>{E(places)}</dd>
<dt>Your save</dt><dd>{E(p["save"])}</dd></dl>
<h2>What it was like</h2><p>{E(p["was"])}</p>
<h2>What you face now</h2><p>{E(p["now"])}</p>
{clip}
{body}
<h2>{E(p.get("cre_title", "The new enemies"))}</h2><div class=cards>{new}</div>
<h2>The originals</h2><div class=cards>{old}</div>
<p class=note>Optional, number {p["no"]} in the installer. Works with or without the ambushes. Old positions and stats are read from the game's files, the new
ones from the installed mod.</p>''')
        print(p['file'], 'ok', flush=True)


AREA_TITLES = {'AR2000': 'Undersigil', 'AR1000': 'Baator', 'AR1100': "Outlands, near Fhjull's home",
               'AR1001': 'Pillar of Skulls', 'AR1101': "Fhjull's home"}


def modgen_areas(no):
    return [f'{AREA_TITLES[a]} ({a})' for n, _, areas in modgen.PARTS if n == no for a in areas]


if __name__ == '__main__':
    build(sys.argv[1:])
