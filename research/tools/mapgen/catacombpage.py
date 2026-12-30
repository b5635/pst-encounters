"""The Catacombs page of the website: docs/pst_encounters/catacombs.html.

  python -I catacombpage.py      (pages.py runs it too)

Component 15: the Weeping Stone Catacombs' new dead and shadows (modgen.CAT_SPAWN, CAT_ARE_REPLACE, CAT_VARG_POOL and
CASTERS). It draws the game's own area art with the new creatures where the mod puts them, then a card for each enemy.
The cards come from pages.creature_card; cresprites.py renders the sprites into E:/pst-mapgen/pages/cre.
"""
import io, os, sys
from collections import Counter
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'editor'), os.path.dirname(HERE)]
import modgen, pages  # noqa: E402
import editor_data as D  # noqa: E402

E = pages.E

LABELS = {
    'XQCSHD': 'large shadow',
    'XQCSKM': 'skeleton',
    'XQCSKW': 'warrior',
    'XQCSKG': 'guardian',
    'XQCSKP': 'priest',
    'XQCSMG': 'mage',
    'XQCSKF': 'fiend',
    'XQCSAM': 'level 9 boss',
    'XQCSAP': 'level 9 boss',
}
ORDER = ['Large Shadow', 'Ancient Skeleton Priest', 'Skeleton Priest', 'Skeleton Guardian', 'Skeleton Warrior',
         'Skeleton Mage', 'Ancient Skeleton Mage', 'Skeleton Fiend', 'Cranium Rat', 'Skeleton']
CRYPTS = [('AR1402', 'Mosaic Crypt', 1), ('AR1403', 'Dismembered Crypt', 2), ('AR1404', 'Underchamber', 3)]
ROOM_TEXT = {
    'AR1402': 'The base game leaves this crypt empty. With the component, two Large Shadows and the level 9 Ancient '
              'Skeleton Priest stand in it.',
    'AR1403': 'The base game leaves this crypt empty. It now holds a Skeleton Priest, a Skeleton Guardian, three '
              'Skeleton Warriors and the level 9 Ancient Skeleton Mage.',
    'AR1404': "The base game's three Cranium Rats become three Skeleton Fiends at the same places and facings.",
}
CSS = '''<style>.over{position:relative;margin:14px 0}.over img{width:100%}
.over a{position:absolute;transform:translate(-50%,-50%);width:34px;height:34px;border-radius:50%;background:#d9a24a;color:#17171a;
 font-weight:700;display:flex;align-items:center;justify-content:center;text-decoration:none;box-shadow:0 0 0 3px #17171aaa}
.over a:hover,.over a:focus{background:#fff}.ba{display:grid;grid-template-columns:1fr 1fr;gap:12px}.ba figure{margin:0}
.ba img{width:100%;height:auto}.ba figcaption{color:#e8e6e1}.ba b{color:#d9a24a}.scroll{overflow-x:auto}
.small .map{margin:0}
@media(max-width:760px){.ba{grid-template-columns:1fr}.over a{width:24px;height:24px;font-size:13px}}</style>'''


def who(creatures):
    """Counted names, in the order the page talks about them. 'empty' for none."""
    if not creatures:
        return 'empty'
    n = Counter(c['name'] for c in creatures)
    out = []
    for name in sorted(n, key=lambda name: (ORDER.index(name) if name in ORDER else len(ORDER), name)):
        k = n[name]
        out.append(f'{k} {name}{"" if k == 1 or name.endswith("s") else "s"}')
    return ', '.join(out)


def frame(area, creatures):
    """A 4:3 part of the map round the creatures, as the Mausoleum page does."""
    w, h = Image.open(D.map_file(area)).size
    xs, ys = [c['x'] for c in creatures], [c['y'] for c in creatures]
    bw, bh = max(xs) - min(xs) + 260, max(ys) - min(ys) + 260
    bw = max(560, bw, bh * 4 / 3)
    bh = bw * 3 / 4
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2 - 40
    x = min(max(0, cx - bw / 2), w - bw)
    y = min(max(0, cy - bh / 2), h - bh)
    return tuple(int(v) for v in (x, y, x + bw, y + bh))


def scene(area, box, creatures, name):
    """The crop with the creatures standing on it, saved to the site's image folder."""
    im = Image.open(D.map_file(area)).convert('RGBA').crop(box)
    for c in sorted(creatures, key=lambda c: c['y']):
        s = c['sprite']
        spr = Image.open(io.BytesIO(s['png'])).convert('RGBA')
        im.alpha_composite(spr, (max(0, int(c['x'] - box[0] - s['fx'])), max(0, int(c['y'] - box[1] - s['fy']))))
    im = im.convert('RGB')
    im.thumbnail((760, 760), Image.LANCZOS)
    im.save(os.path.join(pages.IMG, name), quality=82, optimize=True)
    return im.size


def overview_crop(area, points=()):
    """The drawn part of an area, expanded if needed so all points are in the picture."""
    p = D.map_file(area)
    im = Image.open(p)
    x0, y0, dw, dh = D.drawn_part(p)
    x1, y1 = x0 + dw, y0 + dh
    if points:
        x0 = min(x0, min(x for x, _y in points) - 100)
        y0 = min(y0, min(y for _x, y in points) - 100)
        x1 = max(x1, max(x for x, _y in points) + 100)
        y1 = max(y1, max(y for _x, y in points) + 100)
    return (max(0, int(x0)), max(0, int(y0)), min(im.width, int(x1)), min(im.height, int(y1)))


def save_map(area, crop, width, name):
    im = Image.open(D.map_file(area)).convert('RGB').crop(crop)
    im.thumbnail((width, width), Image.LANCZOS)
    im.save(os.path.join(pages.IMG, name), quality=82, optimize=True)


def at(crop, x, y):
    """Where an area coordinate sits, in percent, on the crop."""
    return (x - crop[0]) / (crop[2] - crop[0]) * 100, (y - crop[1]) / (crop[3] - crop[1]) * 100


def map_card(heading, map_name, alt, markers):
    """A map with numbered dots over it. markers: (label, x%, y%, href, title)."""
    dots = ''.join(f'<a href="{href}" style="left:{x:.1f}%;top:{y:.1f}%" title="{E(title)}">{label}</a>'
                   for label, x, y, href, title in markers)
    return (f'<div class=map><h3>{E(heading)}</h3><div class=over><img src="img/{map_name}" '
            f'alt="{E(alt)}">{dots}</div></div>')


def varg_clusters():
    """The six Varg spawn points of AR1400.INI, as the two groups of three they sit in."""
    rows = [r for r in D.all_fights()['AR1400'] if r.get('section', '').startswith('Varg_')]
    pts = sorted((r['points'][0][0], r['points'][0][1]) for r in rows)
    assert len(pts) == 6, pts
    groups = (pts[:3], pts[3:])
    assert all(len(g) == 3 for g in groups), pts
    return [(sum(x for x, _y in g) / 3, sum(y for _x, y in g) / 3) for g in groups]


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, LABELS[r], None) for r in modgen.CAT_CRE)

    crypt_maps, table_rows, room_blocks = '', '', []
    for area, title, n in CRYPTS:
        before, after = D.creatures_in(area), D.cat_creatures(area)
        crop = overview_crop(area, [(c['x'], c['y']) for c in after])
        map_name = f'cat_map_{area}.jpg'
        save_map(area, crop, 800, map_name)
        cx = sum(c['x'] for c in after) / len(after)
        cy = sum(c['y'] for c in after) / len(after)
        x, y = at(crop, cx, cy)
        crypt_maps += map_card(f'{n}. {area}, {title}', map_name, f'Map of {area}, the {title}',
                               [(n, x, y, f'#room{n}', f'{area}, {title}')])
        table_rows += (f'<tr><td><a href="#room{n}">{n}. {E(area)}, {E(title)}</a></td>'
                       f'<td>{E(who(before))}</td><td>{E(who(after))}</td></tr>')
        box = frame(area, before + after)
        bw, bh = scene(area, box, before, f'cat_{area}_before.jpg')
        aw, ah = scene(area, box, after, f'cat_{area}_after.jpg')
        room_blocks.append(f'''<div class=map id=room{n}><h3>{n}. {area}, {E(title)}</h3>
<p>{E(ROOM_TEXT[area])}</p>
<div class=ba>
<figure><img src="img/cat_{area}_before.jpg" width={bw} height={bh} loading=lazy alt="{E(title)}, before: {E(who(before))}">
<figcaption><b>Before:</b> {E(who(before))}</figcaption></figure>
<figure><img src="img/cat_{area}_after.jpg" width={aw} height={ah} loading=lazy alt="{E(title)}, after: {E(who(after))}">
<figcaption><b>After:</b> {E(who(after))}</figcaption></figure>
</div></div>''')

    varg_crop = overview_crop('AR1400')
    save_map('AR1400', varg_crop, 1400, 'cat_map_AR1400.jpg')
    varg_markers = []
    for i, (cx, cy) in enumerate(varg_clusters(), 1):
        x, y = at(varg_crop, cx, cy)
        varg_markers.append((4, x, y, '#room4', f'Varg spawns: group {i} of 2'))
    main_map = map_card('4. AR1400, Weeping Stone Catacombs', 'cat_map_AR1400.jpg',
                        'Map of AR1400, the Weeping Stone Catacombs', varg_markers)
    table_rows += ('<tr><td><a href="#room4">4. AR1400, Weeping Stone Catacombs (Varg spawns)</a></td>'
                   '<td>Varg</td><td>Varg, or one of the five new creatures</td></tr>')
    room_blocks.append('''<div class=map id=room4><h3>4. AR1400, Weeping Stone Catacombs</h3>
<p>The six Varg spawn points, in two groups of three in the main hall. Each point now picks at random from a 17-entry
list: twelve Varg entries, plus one each of the Skeleton, Skeleton Warrior, Skeleton Priest, Skeleton Mage and Large
Shadow. The rest of the main hall is unchanged.</p></div>''')

    where = f'''<h2>Where everyone is</h2>
<p>Pick a number to see that place. 1-3 are the three crypts; 4 is the six Varg spawn points in the main hall, in two
groups of three. The Room by room maps below show every creature.</p>
<div class=small>{crypt_maps}</div>
{main_map}
<div class=scroll><table><tr><th>Place</th><th>Before</th><th>After</th></tr>{table_rows}</table></div>'''
    rooms = '<h2>Room by room</h2>' + ''.join(room_blocks)

    pages.page('catacombs.html', 'Catacombs', CSS + f'''<h1>Catacombs</h1>
<p>The Weeping Stone Catacombs below the Hive are mostly quiet in the base game: two crypts are empty and the
Underchamber holds three cranium rats. This optional part fills them with new undead and shadows, and lets the Varg
packs in the main hall sometimes field one of them instead.</p>
<p>The new enemies keep to the crypts and do not join the street ambushes. Their game is Planescape: Torment's own
spells and bodies; the Large Shadow is Icewind Dale's Shadow Large sprite with the stats of Icewind Dale's Shadow,
and the skeletons use the mod's ported skeleton sprites.</p>
<p class=note>Sources: PST AR1400, AR1402, AR1403 and AR1404 (research/planescape/areas/catacombs_and_nations.md),
VERIFIED; the Large Shadow's sprite is allowed_creatures.md's Shadow Large (IWD MSH2, 0xEA20) and its stats are
Icewind Dale: Enhanced Edition's SUMSHAD (Shadow), VERIFIED; the Ancient Skeleton Mage and Priest are the owner's
new level 9 bosses, INFERRED where the source is silent. The maps are the game's own area art, VERIFIED; the markers
are the spawn coordinates in modgen.py and AR1400.INI.</p>
{where}
{rooms}
<h2>The new enemies</h2>
<div class=cards>{cards}</div>
<h2>What they cast</h2>
<p>The Ancient Skeleton Mage is a level 9 wizard and is unarmed. Its spells fill a level 9 wizard's slots (4/3/3/2/1):
level 1 is Shield, Magic Missile x2 and Blindness; level 2 is Adder's Kiss, Ice Knife and Horror; level 3 is
Ball Lightning x3; level 4 is Blacksphere; and level 5 is Enoll Eva's Duplication. It opens with Shield and then the
Duplication, which doubles its attacks and spells for a while. The Ancient Skeleton Priest is a level 9
priest with the allowed undead priest spells at levels 1 to 3: Curse, three Spiritual Hammer, two Call Lightning and Prayer.
It has no level 4 or 5 spells because the only ones in PST are cures (which the undead do not get) and Raise Dead,
which is not a combat spell. The Skeleton Mage has Shield, two Magic Missiles and Black-Barbed Curse; the Skeleton Priest has
Curse and three Spiritual Hammer. Every spell is one the game already has, memorised in the creature, so it runs out.
The scripts use <code>HaveSpell</code> and <code>Spell</code>, never <code>ForceSpell</code>.</p>
<p>Blacksphere is aimed and takes everything except the caster's friends, so it does not need the "too close" guard
Call Lightning uses.</p>
<h2>How it works</h2>
<p>AR1402 and AR1403 themselves stay unchanged. A small block in the game's world script creates their dead once, the
first time you're there with the component installed. AR1404's three rat actors are changed in place:
their creature, default script and name become Skeleton Fiends; their places and facings stay. AR1400's Varg sections
keep everything except <code>cre_file</code>, which becomes the mixed list; the new creatures bring their own
override script, which runs above the Varg's own script.</p>
<p>The new creatures are hostile from the start and simply wait at their posts until they can see the party. The two
level 9 bosses use the same memorised-spell scripts as the other casters.</p>
<h2>Your save</h2>
<p>The dead of AR1402 and AR1403 appear the next time you go there, also in a save where you've been there before.
AR1404's rats only change if you haven't been there yet. AR1400's Varg packs change when the game refills them.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Tenement of Thugs, Dustman casters,
Collector mages, Trash Warrens and village thugs, Ravel's Maze, the Alley of Dangerous Angles and the Undersigil, and
it works with or without the ambushes. <a href="mausoleum.html">The Mausoleum</a>, <a href="hive.html">Hive
casters</a>, <a href="tenement.html">Tenement of Thugs</a>, <a href="dustmen.html">Dustman casters</a>,
<a href="collectors.html">Collector mages</a>, <a href="trashwarrens.html">Trash Warrens and village thugs</a>,
<a href="alley.html">Alley of Dangerous Angles</a> and <a href="undersigil.html">Undersigil</a> have pages of their
own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('catacombs.html: ok')


if __name__ == '__main__':
    build()
