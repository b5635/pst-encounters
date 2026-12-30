"""The Alley of Dangerous Angles page of the website: docs/pst_encounters/alley.html.

  python -I alleypage.py      (pages.py runs it too)

Component 18: the two leaders Krystall and Rotten William with their items, and the Razor Angel and Darkalley Shiv
mages one time in four. The cards come from pages.creature_card; cresprites.py renders the sprites into
E:/pst-mapgen/pages/cre.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

LABELS = {
    'XQKRYST': 'leader',
    'XQRWILL': 'leader',
    'XQRAMAG': 'one in four',
    'XQDAMAG': 'one in four',
}


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    leaders = ''.join(pages.creature_card(r, LABELS[r], None) for r in ('XQKRYST', 'XQRWILL'))
    mages = ''.join(pages.creature_card(r, LABELS[r], None) for r in ('XQRAMAG', 'XQDAMAG'))
    pages.page('alley.html', 'Alley of Dangerous Angles', f'''<h1>Alley of Dangerous Angles</h1>
<p>The Alley of Dangerous Angles (AR0301) is where the Razor Angels and the Darkalley Shivs fight each other. This
optional part strengthens the two leaders and lets some of both gangs be mages. The alley, its quest, the gangs' own
scripts and everything they say stay as they are.</p>
<p class=note>Sources: AR0301's KRYSTALL at (675,650) and RWILL at (2465,1876); its 17 GAThug and 16 BAThug spawn
sections; the game's Bone, Blood, Corpse Fly, Clot and Heart charms, Murk and Adder's Tear; their effects (VERIFIED,
PST:EE game files). The higher stats, the combat scripts and the one-in-four mage rolls are our design, INFERRED.</p>
<h2>The leaders</h2>
<p>Krystall and Rotten William are level 6 now, two levels higher than in the game, with AC 6, THAC0 15 and 300 XP.
They keep their own bodies, names, places, facing, dialogue and death variables, and the game's Razor Angel and
Darkalley Shiv scripts still run underneath.</p>
<div class=cards>{leaders}</div>
<p class=note>The cards show the 30 hit points stored in the creature files. In a fight both have 42, because the
engine adds a level 6 fighter's constitution bonus. Krystall, who has no class in the base game, is made a fighter
so both leaders get that bonus.</p>
<h3>What they carry</h3>
<p>Each leader has a few one-use items in his or her inventory, and the new combat script uses each one at most once
in a fight:</p>
<ul>
<li><b>Krystall</b> uses her <b>Bone Charm</b> (+2 AC and 15% crushing resistance for two minutes) as soon as she is
hostile. Under half her hit points she uses her <b>Blood Charm</b> (heals 18). She throws her <b>Corpse Fly Charm</b>
at the nearest enemy, which casts Swarm Curse.</li>
<li><b>Rotten William</b> checks his <b>Heart Charm</b> under a third of his hit points (heals 27, plus slashing and
piercing resistance for two minutes), his <b>Blood Charm</b> under half (heals 18) and his <b>Clot Charm</b> under two
thirds (heals 9, plus slashing and piercing resistance for two minutes). He throws his <b>Murk</b> at the nearest
enemy, which casts Blacksphere, and an <b>Adder's Tear</b> at the nearest enemy, which casts Adder's Kiss.</li>
</ul>
<h2>The mages</h2>
<p>Each of the 17 Razor Angel and 16 Darkalley Shiv spawn sections now lists three normal gang members and one mage,
so the game picks a mage one time in four. They are level 2 wizards with different spells: the Razor Angel Mage has
Magic Missile and Blindness, while the Darkalley Shiv Mage has Shield and Magic Missile. Both have AC 8, THAC0 20 and
65 XP.</p>
<div class=cards>{mages}</div>
<p>The Razor Angel Mage uses the Hive dweller male body in the Razor Angels' own colours. The Darkalley Shiv Mage
uses the townie wizard body in the Darkalley Shivs' colours. Both keep the place and facing the section gives them,
and its general and default scripts (so they patrol, talk and pick fights the same way as the rest of the gang).
Their own combat script casts their two spells; after that the gang's own script fights by hand.</p>
<h2>How it works</h2>
<p>Krystall and Rotten William become two new creature files built from the game's KRYSTALL and RWILL. Only their CRE
changes in the area's actors: where they stand, which way they face, their names, dialogue, death variables and the
game's gang scripts stay. Every GAThug and BAThug spawn section keeps everything except <code>cre_file</code>, which
becomes three copies of the original and one mage. The two leaders carry their items with one charge each.</p>
<p>The game's own gang scripts are still in their lower script slots, so the new leaders use their items and then
fight the way they did before, and the mages cast and then fight by hand. The component does not change the other
Razor Angels, the other Darkalley Shivs or anyone else in the Alley.</p>
<h2>Your save</h2>
<p>The test used a save that had not visited AR0301 since the component was installed: both new leaders and both
gang spawn lists, including mages, were there. A save that has already loaded the Alley can keep the leaders and
gang members already in it; we did not test that case.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Tenement of Thugs, Dustman casters,
Collector mages, Trash Warrens and village thugs, the Catacombs and Ravel's Maze, and it works with or without the
ambushes. <a href="mausoleum.html">The Mausoleum</a>, <a href="hive.html">Hive casters</a>,
<a href="dustmen.html">Dustman casters</a>, <a href="collectors.html">Collector mages</a>,
<a href="trashwarrens.html">Trash Warrens and village thugs</a> and <a href="catacombs.html">Catacombs</a> have pages
of their own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('alley.html: ok')


if __name__ == '__main__':
    build()
