"""The Undersigil page of the website: docs/pst_encounters/undersigil.html.

  python -I underpage.py      (pages.py runs it too)

Component 19: the Undersigil spawn tables (modgen.UNDER_SCRIPTS and UNDER_ENCOUNTERS). The cards come from
pages.creature_card; cresprites.py renders the sprites into E:/pst-mapgen/pages/cre.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

LABELS = {
    'XQDEMO': 'level 9+, A/B/C only',
    'XQMARI': 'level 9+',
    'XQMINL': 'level 9+',
    'XQMINO': 'level 7+',
    'XQRHINO': 'level 8+',
    'XQSALF': 'level 7+', 'XQSALC': 'level 7+',
    'XQUORO': 'level 7+', 'XQUOROE': 'level 7+', 'XQUOROC': 'level 7+',
    'XQBBET': 'level 6+', 'XQCBEET': 'level 6+',
    'XQLIZM': 'level 6+', 'XQLIZE': 'level 6+', 'XQLIZB': 'level 8+', 'XQLIZS': 'level 7+, caster',
    'XQUBM1': 'human band, level 7+', 'XQUBM2': 'human band, level 7+',
    'XQUCL1': 'human band, level 7+', 'XQUCL2': 'human band, level 7+',
    'XQURDR': 'human raiders, level 6+',
    'XQUMRD': 'human band, level 7+', 'XQUMRB': 'human band, level 7+',
}


def band(lo, hi):
    if lo == hi:
        return f'level {lo}'
    return f'level {lo}-{hi}' if hi < 9 else f'level {lo}+'


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    ported = [r for r in modgen.UNDER_CRE if modgen.C[r]['port']]
    people = [r for r in modgen.UNDER_CRE if not modgen.C[r]['port']]
    cards = lambda rs: ''.join(pages.creature_card(r, LABELS.get(r, ''), None) for r in rs)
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

<h2>How the spawn scripts work</h2>
<p>On each visit the game's AR2000 script sets a current-area variable and hands over to AR2000CH. That script picks
AR2000EA, EB or EC before you have been to Carceri, and AR2000A, B or C after you have (<code>AR0901_Visited</code>).
The chosen script creates one squad at each of its fixed points, advances <code>AR2000Spawn_Set</code> to the next of
0, 1, 2, and puts AR2000 back. The next visit therefore uses the next of the three scripts, and the three points sets A,
B and C rotate.</p>
<p>Each fixed point now rolls one of the squads below for the party's level band: the average of the party's levels,
counting a character's highest class level. Bands are level 6 or lower, 7, 8 and 9 or higher, the same four bands the
ambushes use. Higher-level squads only start at their level; low-level squads
stay in the pool. The A/B/C set (after Carceri) adds the Greater Glabrezu and Demogorgon. The game's own worms and
Trelons stay in every pool, at low weight.</p>
<table><tr><th>Squad</th><th>Creatures</th><th>Party level</th><th>Scripts</th><th>Weight</th></tr>{rows}</table>
<p class=note>The weight is relative to the other squads allowed at that level and script. A weight of 1 against a
total of about 90 is rare; it is not a percentage.</p>

<h2>The ported creatures</h2>
<div class=cards>{cards(ported)}</div>
<h2>The Undersigil humans</h2>
<p>A black-clad band that lives below the Hive. The battlemage uses the game's upper-class townie bodies (the
nobleman and noblewoman look), the raider the Hive thug body, the marauder the large thug body or a bariaur, and the
cleric the male or female tiefling body. Their clothes are recoloured to black (PAL32 row 5) or dark grey (row 197).
The human squads mix a battlemage, a cleric, a marauder and two raiders.</p>
<div class=cards>{cards(people)}</div>

<h2>What they cast</h2>
<p>The Lizardman Shaman, Undersigil Battlemage and Undersigil Cleric are the casters. Their spells are memorised in
the creature, so they run out, and the scripts ask with <code>HaveSpell</code> before <code>Spell</code>. Nothing uses
<code>ForceSpell</code>.</p>
<ul>
<li><b>Lizardman Shaman</b> (level 5 priest): Curse, two Spiritual Hammers, one Call Lightning, Blessing and one Cure
Light Wounds for itself.</li>
<li><b>Undersigil Battlemage</b> (level 6 wizard): two Magic Missiles, Blindness, Ice Knife and Blur.</li>
<li><b>Undersigil Cleric</b> (level 6 priest): Curse, two Spiritual Hammers, one Call Lightning, Blessing and one Cure
Light Wounds for itself.</li>
</ul>
<p>Every spell is one Planescape: Torment already has. Call Lightning and Ice Knife hit everyone near the target, so
the scripts wait until the target is far enough away from the caster. The casters keep to the spot where they
appeared like the game's 2000CATI creatures, and run out and fight by hand.</p>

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
