"""The Mausoleum page of the website: docs/pst_encounters/mausoleum.html.

  python -I tombpage.py      (pages.py runs it too)

Every room before and after, drawn from the game's own area art with the sprites standing where the game's INI files and
modgen.TOMB put them (editor_data.creatures_in / tomb_creatures), then a card for each enemy. Needs the clean game.
"""
import io, os, sys
from collections import Counter
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'editor'), os.path.dirname(HERE)]
import modgen, pages  # noqa: E402
import editor_data as D  # noqa: E402

E = pages.E
# modgen.TOMB group (its name up to the colon) -> title on the page, what is different
ROOMS = [
    ("Strahan's door", "Strahan's door", "The last fight before Strahan. The necromancer opens with Shroud of Shadows, and she's the one enemy here "
     "who's still alive. Kill her once and she stays dead."),
    ('Crypt 7', 'The mage\'s crypt', "The mage has no weapon. It throws Magic Missile, Chromatic Orb and Blindness while three skeletons keep you busy."),
    ('Crypt 8', 'The workers\' crypt', "This one keeps the game's own skeletons, there are just more of them."),
    ('Crypts 5 and 6', 'The priest\'s crypts', "The priest carries a mace, curses you, then uses Spiritual Hammer. Two guardians and two skeletons go with it."),
    ('Crypt 12', 'The guardians\' crypt', 'Guardians are tougher skeletons in armour.'),
    ('Junction', 'The junction', "Same giant skeleton as before."),
    ('Crypt 9', 'The ghast\'s crypt', "Half of the ghast's hits can paralyse you for a round (6 seconds), unless you save against death."),
    ('Crypts 1 to 3', 'The armed skeletons', "Three of them now carry swords and axes, and there's one more than before."),
    ('trap', 'The ambush in the east corridor', "Walk into the middle and four skeletons with swords and axes come at you from both ends."),
    ('Inner sanctum', "Strahan's sanctum", "Strahan is the same as before. Two Bone Fiends, a guardian and a priest now stand with him."),
]


def groups():
    """[(area, key, [(name, x, y, sprite)] before, the same after)]"""
    out = []
    for area, t in modgen.TOMB.items():
        now = D.tomb_creatures(area)
        old = [c for c in D.creatures_in(area) if c['cre'] != 'GSPIRIT']
        rows = {r['section']: r for r in D.all_fights()[area] if r.get('section')}
        spots = {}
        for name, g in t['groups'] + ([('trap', t['trap'])] if t['trap'] else []):
            spots[name.split(':')[0]] = [tuple(rows[e]['points'][0][:2]) if isinstance(e, str) else (e[2], e[3]) for e in g]
        before = {k: [] for k in spots}
        for c in old:  # the game's own go to the group standing nearest to them
            k = min(spots, key=lambda s: min((c['x'] - x) ** 2 + (c['y'] - y) ** 2 for x, y in spots[s]))
            before[k].append(c)
        for k, at in spots.items():
            after = [c for c in now if (c['x'], c['y']) in at]
            if area == 'AR0209':
                after.append(next(c for c in now if c['cre'] == 'STRAHAN'))
            out.append((area, k, before[k], after))
    return out


def scene(area, box, creatures, name):
    im = Image.open(D.map_file(area)).convert('RGBA').crop(box)
    for c in sorted(creatures, key=lambda c: c['y']):
        s = c['sprite']
        spr = Image.open(io.BytesIO(s['png'])).convert('RGBA')
        im.alpha_composite(spr, (max(0, int(c['x'] - box[0] - s['fx'])), max(0, int(c['y'] - box[1] - s['fy']))))
    im = im.convert('RGB')
    im.thumbnail((760, 760), Image.LANCZOS)
    im.save(os.path.join(pages.IMG, name), quality=82, optimize=True)
    return im.size


def frame(area, creatures):
    """A 4:3 part of the map round everybody, before and after alike."""
    w, h = Image.open(D.map_file(area)).size
    xs, ys = [c['x'] for c in creatures], [c['y'] for c in creatures]
    bw, bh = max(xs) - min(xs) + 260, max(ys) - min(ys) + 260
    bw = max(560, bw, bh * 4 / 3)
    bh = bw * 3 / 4
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2 - 40
    x = min(max(0, cx - bw / 2), w - bw)
    y = min(max(0, cy - bh / 2), h - bh)
    return tuple(int(v) for v in (x, y, x + bw, y + bh))


def who(creatures):
    n = Counter(c['name'] for c in creatures)
    n = sorted(n.items(), key=lambda t: (t[0] != 'Strahan Runeshadow', t[0] not in ('Necromancer', 'Bone Fiend')))
    return ', '.join(k if v == 1 and k == 'Strahan Runeshadow' else f'{v} {k.lower()}{"s" if v > 1 else ""}' for k, v in n)


def old_card(label, note, *cres):
    """One card for look-alikes of the game: a value that differs between them is shown as a range."""
    res, s, all_ = cres[0], D.sprite_info(cres[0], 2), [D.parsed(r) for r in cres]
    d = {k: '-'.join(str(v) for v in sorted({min(a[k] for a in all_), max(a[k] for a in all_)})) for k in ('hp_max', 'ac_effective', 'thac0', 'xp')}
    name = f'cre_{res.lower()}.png'
    open(os.path.join(pages.IMG, name), 'wb').write(s['png'])
    return (f'<div class=cre><img class=spr src="img/{name}" alt="{E(label)}"><div><h4>{E(label)}</h4>'
            f'<p class=stats>HP {d["hp_max"]} · AC {d["ac_effective"]} · THAC0 {d["thac0"]} · {d["xp"]} XP</p>'
            f'<p class=stats>{E(note)}</p></div></div>')


CSS = '''<style>.over{position:relative;margin:14px 0}.over img{width:100%}
.over a{position:absolute;transform:translate(-50%,-50%);width:34px;height:34px;border-radius:50%;background:#d9a24a;color:#17171a;
font-weight:700;display:flex;align-items:center;justify-content:center;text-decoration:none;box-shadow:0 0 0 3px #17171aaa}
.over a:hover,.over a:focus{background:#fff}.ba{display:grid;grid-template-columns:1fr 1fr;gap:12px}.ba figure{margin:0}
.ba img{width:100%;height:auto}.ba figcaption{color:#e8e6e1}.ba b{color:#d9a24a}.scroll{overflow-x:auto}
@media(max-width:760px){.ba,.cards{grid-template-columns:1fr}.over a{width:24px;height:24px;font-size:13px}}</style>'''


def build():
    got = {k: (a, b, c) for a, k, b, c in groups()}
    assert set(got) == {r[0] for r in ROOMS}, set(got) ^ {r[0] for r in ROOMS}
    big = Image.open(D.map_file('AR0208')).convert('RGB')
    x0, y0, dw, dh = D.drawn_part(D.map_file('AR0208'))
    big = big.crop((int(x0), int(y0), int(x0 + dw), int(y0 + dh)))
    big.thumbnail((1500, 1500), Image.LANCZOS)
    big.save(os.path.join(pages.IMG, 'tomb_map.jpg'), quality=80, optimize=True)
    dots, rooms, table = '', '', ''
    total = [0, 0]
    for n, (key, title, text) in enumerate(ROOMS, 1):
        area, before, after = got[key]
        box = frame(area, before + after)
        w, h = scene(area, box, before, f'tomb_{n}_before.jpg')
        scene(area, box, after, f'tomb_{n}_after.jpg')
        total[0] += sum(c['cre'] != 'STRAHAN' for c in before)
        total[1] += sum(c['cre'] != 'STRAHAN' for c in after)
        if area == 'AR0208':
            cx = (sum(c['x'] for c in after) / len(after) - x0) / dw * 100
            cy = (sum(c['y'] for c in after) / len(after) - y0) / dh * 100
            dots += f'<a href="#room{n}" style="left:{cx:.1f}%;top:{cy:.1f}%" title="{E(title)}">{n}</a>'
        table += f'<tr><td><a href="#room{n}">{n}. {E(title)}</a></td><td>{E(who(before))}</td><td>{E(who(after))}</td></tr>'
        pic = lambda t, c: (f'<figure><img src="img/tomb_{n}_{t}.jpg" width={w} height={h} loading=lazy alt="{E(title)}, {t}: {E(who(c))}">'
                            f'<figcaption><b>{t.capitalize()}:</b> {E(who(c))}</figcaption></figure>')
        rooms += (f'<div class=map id="room{n}"><h3>{n}. {E(title)}</h3><p>{E(text)}</p>'
                  f'<div class=ba>{pic("before", before)}{pic("after", after)}</div></div>')
    label = {'XQTSKS': 'sword', 'XQTSKA': 'axe', 'XQTGUS': 'sword', 'XQTGUA': 'axe'}
    order = ['XQTNEC', 'XQTFND', 'XQTPRI', 'XQTMAG', 'XQTGHA', 'XQTGUS', 'XQTGUA', 'XQTSKS', 'XQTSKA']
    assert set(order) == {r for r, c in modgen.C.items() if c['tomb']}
    new = ''.join(pages.creature_card(r, label.get(r, ''), None) for r in order)
    old = (old_card('Skeleton Worker', 'Still in some of the crypts.', 'SKELW1', 'SKELW3', 'SKELW4', 'SKELW5')
           + old_card('Giant Skeleton', 'Both are still here.', 'SKELG1'))
    pages.page('mausoleum.html', 'The Mausoleum, before and after', f'''{CSS}<h1>The Mausoleum, before and after</h1>
<p>In the original game nearly every enemy in the Mausoleum is the same skeleton worker. This optional part of the mod swaps
most of them for a proper mix of undead: {total[0]} enemies before, {total[1]} now, plus Strahan himself. The installer asks
if you want it, and it works with or without the ambushes.</p>
<p>Strahan, the Guardian Spirit and the quest haven't changed. The undead still come back while Strahan lives, and fall when he
dies. The necromancer doesn't do either.</p>
<h2>Watch it</h2>
<p>A short clip of the revamp in the game.</p>
{pages.short('-VniRwP0V60', 'Revamping the Necromancer Dungeon in Planescape Torment')}
<h2>Where everyone is</h2>
<p>Pick a number to see that room. Number {len(ROOMS)}, the sanctum, is a separate map behind Strahan's door.</p>
<div class=over><img src="img/tomb_map.jpg" width={big.width} height={big.height} alt="Map of the Mausoleum's crypts">{dots}</div>
<div class=scroll><table><tr><th>Room</th><th>Before</th><th>After</th></tr>{table}</table></div>
<h2>Room by room</h2>
{rooms}
<h2>The new enemies</h2>
<p>The skeletons, guardians, priest, mage and Bone Fiends use Baldur's Gate II and Icewind Dale sprites. The ghast and the
necromancer are Planescape's own bodies in new colours. They only cast spells Planescape already has.</p>
<div class=cards>{new}</div>
<h2>What was there before</h2>
<div class=cards>{old}</div>''')
    print('mausoleum.html:', total[0], '->', total[1])


if __name__ == '__main__':
    build()
