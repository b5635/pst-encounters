"""The Undersigil page of the website: docs/pst_encounters/undersigil.html.

  python -I underpage.py      (pages.py runs it too)

Component 19: the Undersigil spawn tables (modgen.UNDER_SCRIPTS and UNDER_ENCOUNTERS). The cards come from
pages.creature_card; cresprites.py renders the sprites into E:/pst-mapgen/pages/cre.
"""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

LABELS = {
    'XQMARI': 'level 9+',
    'XQMINO': 'level 7+',
    'XQRHINO': 'level 8+',
    'XQSALF': 'level 7+', 'XQSALC': 'level 7+',
    'XQUORO': 'level 7+', 'XQUOROE': 'level 7+', 'XQUOROC': 'level 7+',
    'XQBBET': 'level 6+', 'XQCBEET': 'level 6+',
    'XQLIZM': 'level 6+', 'XQLIZE': 'level 6+', 'XQLIZB': 'level 8+', 'XQLIZS': 'level 7+, caster',
    'XQUBM1': 'male band, level 7+', 'XQUBM2': 'female band, level 7+',
    'XQUCL1': 'human band, level 7+', 'XQUCL2': 'human band, level 7+',
    'XQURDR': 'human raiders, level 6+',
    'XQUMRD': 'human band, level 7+', 'XQUMRB': 'human band, level 7+',
}


ORIGINAL = ('WORM', 'GEHERLX', 'GLABREZX')
ORIGINAL_LABELS = {
    'WORM': 'original, all six scripts',
    'GEHERLX': 'original, all six scripts',
    'GLABREZX': 'original, A/B/C only',
}
ORIGINAL_GROUPS = [
    ('Trelon', 3, 20, 'all six'),
    ('Larval Worm', 5, 10, 'all six'),
    ('Larval Worm', 4, 20, 'all six'),
    ('Greater Glabrezu', 1, '6 or 12', 'A/B/C only'),
    ('Trelon', 6, 20, 'all six'),
    ('Larval Worm', 6, 20, 'all six'),
]


def band(lo, hi):
    if lo == hi:
        return f'level {lo}'
    return f'level {lo}-{hi}' if hi < 9 else f'level {lo}+'


def original_card(code, label):
    import cresprites
    P = pages.pst()
    c = P['cre'].parse(P['g'], code)
    eq = pages.modgen_row(code, 'equipped')
    wpn = next((x.split('=', 1)[1] for x in eq.split(';') if x.startswith('Weapon1=')), None)
    weapon = pages.WPN.get(wpn[:4], wpn[:4]) if wpn else 'unarmed'
    if wpn:
        e = P['itm'].parse_itm(P['g'], wpn)['ext_headers'][0]
        hit, dmg = P['strmod'].get(c['str'], (0, 0)) if e['flags'] & 1 else (0, 0)
        bonus = e['damage_bonus'] + dmg
        dice = f'{e["dice_thrown"]}d{e["dice_sides"]}' + (f'+{bonus}' if bonus > 0 else f'{bonus}' if bonus else '')
        weapon += f' {dice} {e["damage_name"]}'
        if hit:
            weapon += f' ({hit:+d} to hit)'
    a = cresprites.resdata().get(c['animation_id'] & 0xFFF, {}).get('armor')
    arm = pages.ARMOUR.get(int(a), a) if a is not None else None
    return f'''<div class=cre><img class=spr src="img/cre_{code.lower()}.png" alt="{E(c["long_name"])}"><div><h4>{E(c["long_name"])}{f' <span class=tag>{E(label)}</span>' if label else ''}</h4>
<p class=stats>Level {c["level1"]} · HP {c["hp_max"]} · AC {c["ac_natural"]} · THAC0 {c["thac0"]} · {c["attacks"]} attack{"s" if c["attacks"] > 1 else ""}
per round · {E(weapon)} · {c["xp"]} XP{f' · armour sound: {E(arm)}' if arm else ''}</p>
</div></div>'''


def save_original_sprite(code, cresprites):
    im, src, note = cresprites.game_render(code)
    if im is None:
        raise SystemExit(f'no sprite for {code}: {src}')
    im.thumbnail((200, 230), Image.NEAREST)
    p = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = p[x, y]
            if a == 0:
                p[x, y] = (0, 0, 0, 0)
    im.save(os.path.join(pages.IMG, f'cre_{code.lower()}.png'), optimize=True)


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    for code in ORIGINAL:
        save_original_sprite(code, cresprites)
    originals = ''.join(original_card(code, ORIGINAL_LABELS[code]) for code in ORIGINAL)
    orig_rows = ''.join(
        f'<tr><td>{E(name)}</td><td>{count}</td><td>{E(where)}</td><td>{weight}</td></tr>'
        for name, count, weight, where in ORIGINAL_GROUPS)
    unused = [r for r in modgen.UNDER_CRE if r in modgen.UNDER_UNUSED]
    ported = [r for r in modgen.UNDER_CRE if modgen.C[r]['port'] and r not in modgen.UNDER_UNUSED]
    people = [r for r in modgen.UNDER_CRE if not modgen.C[r]['port'] and r not in modgen.UNDER_UNUSED]
    cards = lambda rs: ''.join(pages.creature_card(r, LABELS.get(r, ''), None) for r in rs)
    unused_cards = ''.join(pages.creature_card(r, 'unused for now', None) for r in unused)
    rows = ''.join(
        f'<tr><td>{E(name)}</td><td>{len(codes)}</td><td>{band(lo, hi)}</td>'
        f'<td>{"A/B/C only (after Carceri)" if deep else "all six"}</td><td>{w}</td></tr>'
        for name, w, lo, hi, deep, codes in modgen.UNDER_ENCOUNTERS)
    pages.page('undersigil.html', 'Undersigil', f'''<h1>Undersigil</h1>
<p>The Undersigil under the Hive is a large, mostly empty cavern in the base game. Its danger is not placed:
AR2000's area script cycles through six spawn scripts, and on each visit it picks the next one from a three-step
rotation. The six scripts create the game's own Larval Worms, Trelons and Greater Glabrezus at fixed points. This
optional part replaces those six scripts with level-gated encounter tables.</p>
<p>The six placed creatures in the area file (five Larval Worms and Sohmien the horse), the containers, doors and the
area's other scripts are untouched.</p>
<p class=note>Sources: PST AR2000, AR2000.BCS, AR2000CH.BCS, AR2000A/B/C.BCS and AR2000EA/EB/EC.BCS
(research/planescape/areas/under_the_hive.md), VERIFIED, 2026-12-29. The sprites are from the allowed list
(research/creatures/allowed_creatures.md); the ported creatures' stats are the source creatures' in BG2:EE and IWD:EE
(research/creatures/baldurs_gate_2/cre_full.csv, research/creatures/icewind_dale/cre_full.csv), VERIFIED.</p>

<h2>The original enemies</h2>
<p>The clean game's six AR2000 spawn scripts create only these three enemy types; the five placed Larval Worms use
the same creature, and Sohmien the horse is placed in the area file rather than spawned. The cards use the clean
install's own CRE and weapon stats; the pictures are the game's own sprites.</p>
<div class=cards>{originals}</div>
<p class=note>Sources: WORM.CRE, GEHERLX.CRE and GLABREZX.CRE and their equipped weapon ITMs (VERIFIED in the clean
install). The Level shown is the value in the CRE, not a challenge rating. The weapon names are the game's invisible
creature-weapon item types.</p>
<p>At each fixed point the original script chooses one of the groups below. The weights are the numeric RESPONSE
weights, not percentages.</p>
<table><tr><th>Group</th><th>Creatures</th><th>Scripts</th><th>Weight</th></tr>{orig_rows}</table>
<p class=note>Before Carceri the list totals 90 at every point and has no glabrezu; the sets have 7 points each in
A/B/EA/EB and 6 in C/EC. After Carceri, 11 of the 20 points add the glabrezu at weight 6 (total 96), 6 points add it
at weight 12 (total 102), and the other 3 points keep the 90-weight list. That makes the glabrezu a 6.3% pick at the 11 weight-6 points and an 11.8% pick at the 6
weight-12 points. The clean scripts do not look at the party's level; only Carceri adds the glabrezu.</p>

<h2>How the spawn scripts work</h2>
<p>On each visit the game's AR2000 script sets a current-area variable and hands over to AR2000CH. That script picks
AR2000EA, EB or EC before you have been to Carceri, and AR2000A, B or C after you have (<code>AR0901_Visited</code>).
The chosen script creates one squad at each of its fixed points, advances <code>AR2000Spawn_Set</code> to the next of
0, 1, 2, and puts AR2000 back. The next visit therefore uses the next of the three scripts, and the three points sets A,
B and C rotate.</p>
<p>Each fixed point now rolls one of the squads below for the party's level band: the average of the party's levels,
counting a character's highest class level. Bands are level 6 or lower, 7, 8 and 9 or higher, the same four bands the
ambushes use. Higher-level squads only start at their level; low-level squads
stay in the pool. The A/B/C set (after Carceri) adds the Greater Glabrezu. The game's own worms and Trelons stay in
every pool, at low weight.</p>
<table><tr><th>Squad</th><th>Creatures</th><th>Party level</th><th>Scripts</th><th>Weight</th></tr>{rows}</table>
<p class=note>The weight is relative to the other squads allowed at that level and script. A weight of 1 against a
total of about 90 is rare; it is not a percentage. The Demogorgon and Minotaur Lord CREs are left out of the tables
for now; see <a href="#unused">Unused for now</a>.</p>

<h2>The ported creatures</h2>
<div class=cards>{cards(ported)}</div>
<h2 id=unused>Unused for now</h2>
<p>The Demogorgon and Minotaur Lord CREs, sprites and scripts are still built into the component, but they are not in
the current spawn tables. Their cards are here for reference.</p>
<div class=cards>{unused_cards}</div>
<h2>The Undersigil humans</h2>
<p>A black-clad band that lives below the Hive. The battlemage uses the game's upper-class townie bodies (the
nobleman and noblewoman look), the raider the Hive thug body, the marauder the large thug body or a bariaur, and the
cleric the male or female tiefling body. Their clothes are recoloured to black (PAL32 row 5) or dark grey (row 197).
The human squads mix a battlemage, a cleric, a marauder and two raiders.</p>
<div class=cards>{cards(people)}</div>

<h2>What they cast</h2>
<p>The Lizardman Shaman, both Undersigil Battlemages and the Undersigil Cleric are the casters. Their spells are
memorised in the creature, so they run out, and the scripts ask with <code>HaveSpell</code> before <code>Spell</code>.
Nothing uses <code>ForceSpell</code>.</p>
<p>The battlemages are level 9 wizards. They have four 1st-level, three 2nd-level, three 3rd-level and two 4th-level
spells and one 5th-level spell.</p>
<ul>
<li><b>Lizardman Shaman</b> (level 5 priest): Curse, three Spiritual Hammers and one Cure Light Wounds for
itself. It opens with Prayer for its band.</li>
<li><b>Undersigil Battlemage, male band</b> (level 9 wizard): his 1st-level spells are three Magic Missiles and
Blindness; 2nd level is Ice Knife; 3rd level are two Ball Lightnings and Elysium's Tears; 4th level are two Force
Missiles; and 5th level is Fire and Ice. Before you are in sight he casts Strength on the marauder or raider beside him.
He opens with Blur.</li>
<li><b>Undersigil Battlemage, female band</b> (level 9 wizard): her 1st-level spells are three Magic Missiles and
Blindness; 2nd level are Adder's Kiss, Black-Barbed Curse and Horror; 3rd level are two Ball Lightnings and Tasha's
Unbearable Derisive Laughter; 4th level is Confusion; and 5th level is Fire and Ice. She opens with Shroud of Shadows.</li>
<li><b>Undersigil Cleric</b> (level 6 priest): two Spiritual Hammers, one Call Lightning and one Cure Light Wounds for
itself. The man has Curse and opens with Prayer; the woman has Halo of Lesser Revelation and opens with Blessing.</li>
</ul>
<p>The battlemages' spells work like this: Magic Missile never misses and allows no save. Blindness, Horror and
Confusion allow a saving throw: Blindness blinds, Horror makes the target flee, and Confusion leaves the target
confused. Adder's Kiss does acid damage with no save. Ice Knife needs an attack roll and hits everyone near the target.
Black-Barbed Curse does piercing damage with no save. Ball Lightning does damage, with a save for half. Elysium's Tears
drops a stream of meteors on one target. Tasha's laughter makes men easier to hit and worse at fighting unless they save.
Fire and Ice burns and freezes everyone near the target, so it is kept until the mage's own side is gone. Force Missiles damages everyone near the target. Blur makes the
caster harder to hit. Shroud of Shadows is the game's own dark-mage spell; in the game it briefly darkens the screen.</p>
<p>Every spell is one Planescape: Torment already has. Call Lightning, Ice Knife and Force Missiles hit everyone near
the target, so the scripts wait until the target is far enough away from the caster. When the spells run out they fight
by hand.</p>
<p>All the new creatures stay near the spot where they appeared until they see you, like the game's 2000CATI
creatures.</p>

<h2>The scripts and your save</h2>
<p>The component replaces the six area scripts AR2000A, B, C, EA, EB and EC. The game scripts' own spawning mechanics,
the 2000CATI clean-up and the area's story are unchanged. Like the other area components, it takes effect the next time
the Undersigil loads; creatures already standing in a save keep their old script until the game's usual clean-up.</p>
<p>It is a separate installer component and works with or without the ambushes. The installer asks about it next to
the Mausoleum, Hive casters, Tenement of Thugs, Dustman casters, Collector mages, Catacombs, Ravel's Maze and Alley of
Dangerous Angles. <a href="ambushes.html">Ambushes</a>, <a href="mausoleum.html">The Mausoleum</a>,
<a href="hive.html">Hive casters</a>, <a href="dustmen.html">Dustman casters</a>,
<a href="collectors.html">Collector mages</a>, <a href="trashwarrens.html">Trash Warrens and village thugs</a>,
<a href="catacombs.html">Catacombs</a> and <a href="alley.html">Alley of Dangerous Angles</a> have pages of their own
too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('undersigil.html: ok')


if __name__ == '__main__':
    build()
