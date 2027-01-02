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
import modgen, pages, weblook as L  # noqa: E402
import editor_data as D  # noqa: E402

E = pages.E
# modgen.TOMB group (its name up to the colon) -> title on the page, what is different
ROOMS = [
    ("Strahan's door", "Strahan's door", "She opens with Shroud of Shadows. She's the only one down here who's still alive, so she stays dead."),
    ('Crypt 7', 'The mage\'s crypt', "Magic Missile, Chromatic Orb and Blindness from the back while three skeletons keep you busy."),
    ('Crypt 8', 'The workers\' crypt', "The game's own skeletons, just more of them."),
    ('Crypts 5 and 6', 'The priest\'s crypts', "The priest curses you, then throws Spiritual Hammers."),
    ('Crypt 12', 'The guardians\' crypt', 'Guardians are tougher and wear armour.'),
    ('Junction', 'The junction', "Nothing changed here."),
    ('Crypt 9', 'The ghast\'s crypt', "Half of its hits paralyse you for a round (6 seconds) unless you save against death."),
    ('Crypts 1 to 3', 'The armed skeletons', "Three of them carry swords and axes now."),
    ('trap', 'The east corridor', "Walk into the middle and they come at you from both ends."),
    ('Inner sanctum', "Strahan's sanctum", "Strahan himself is the same as before."),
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
    return old_html(name, label, note, d['hp_max'], d['ac_effective'], d['thac0'], d['xp'])


def old_html(img, label, note, hp, ac, thac0, xp):
    return L.creature('img/' + img, label, [('HP', hp), ('AC', ac), ('THAC0', thac0), ('XP', f'{int(xp):,}' if str(xp).isdigit() else xp)], note=note)


def build():
    got = {k: (a, b, c) for a, k, b, c in groups()}
    assert set(got) == {r[0] for r in ROOMS}, set(got) ^ {r[0] for r in ROOMS}
    big = Image.open(D.map_file('AR0208')).convert('RGB')
    x0, y0, dw, dh = D.drawn_part(D.map_file('AR0208'))
    big = big.crop((int(x0), int(y0), int(x0 + dw), int(y0 + dh)))
    big.thumbnail((1500, 1500), Image.LANCZOS)
    big.save(os.path.join(pages.IMG, 'tomb_map.jpg'), quality=80, optimize=True)
    dots, rooms, total = '', [], [0, 0]
    for n, (key, title, _text) in enumerate(ROOMS, 1):
        area, before, after = got[key]
        box = frame(area, before + after)
        size = scene(area, box, before, f'tomb_{n}_before.jpg')
        scene(area, box, after, f'tomb_{n}_after.jpg')
        total[0] += sum(c['cre'] != 'STRAHAN' for c in before)
        total[1] += sum(c['cre'] != 'STRAHAN' for c in after)
        if area == 'AR0208':
            dots += L.marker(n, (sum(c['x'] for c in after) / len(after) - x0) / dw * 100,
                             (sum(c['y'] for c in after) / len(after) - y0) / dh * 100, f'room{n}', title)
        rooms.append((size, who(before), who(after)))
    old = (old_card('Skeleton Worker', 'Still in some of the crypts.', 'SKELW1', 'SKELW3', 'SKELW4', 'SKELW5')
           + old_card('Giant Skeleton', 'Both are still here.', 'SKELG1'))
    write(rooms, L.board('tomb_map.jpg', big.size, "Map of the Mausoleum's crypts", dots), total, old)


def write(rooms, board, total, old):
    """The page itself. rooms: [(picture size, who before, who after)] in the order of ROOMS."""
    spots = ''.join(f'<div class=spot id=room{n}><h3><span class=num>{n}</span>{E(title)}</h3><p>{E(text)}</p>'
                    + (L.compare(f'tomb_{n}_before.jpg', f'tomb_{n}_after.jpg', size, b, a) if b != a
                       else L.shot(f'img/tomb_{n}_after.jpg', L.cap(a), size=size)) + '</div>'
                    for n, ((_k, title, text), (size, b, a)) in enumerate(zip(ROOMS, rooms), 1))
    label = {'XQTSKS': 'sword', 'XQTSKA': 'axe', 'XQTGUS': 'sword', 'XQTGUA': 'axe'}
    order = ['XQTNEC', 'XQTFND', 'XQTPRI', 'XQTMAG', 'XQTGHA', 'XQTGUS', 'XQTGUA', 'XQTSKS', 'XQTSKA']
    assert set(order) == {r for r, c in modgen.C.items() if c['tomb']}
    new = pages.cards([(r, label.get(r, '')) for r in order])
    from partpages import page
    page('mausoleum.html', 10,
         f"Strahan's crypt holds {total[1]} enemies instead of {total[0]}, and they're no longer all the same skeleton. They keep coming back until he dies. "
         "The necromancer at his door is level 7, so leave her for last.",
         f'''<section><h2>Where everyone is</h2>{board}
<p class=note>Press a number to see that room. Number {len(ROOMS)} is behind Strahan's door.</p></section>
<section class=flush><div class=spots>{spots}</div></section>''', new, old, '3 to 4', 'Mausoleum (AR0208) and the inner sanctum (AR0209)',
         "Works in any save, as the crypts refill. If you've already killed Strahan, they stay empty.",
         pages.short('-VniRwP0V60', 'Revamping the Necromancer Dungeon in Planescape Torment'))
    print('mausoleum.html:', total[0], '->', total[1])


if __name__ == '__main__':
    build()
