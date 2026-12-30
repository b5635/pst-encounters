"""The Tenement of Thugs page of the website: docs/pst_encounters/tenement.html.

  python -I tenementpage.py      (pages.py runs it too)

Component 12: in AR0403 two of the six Starved Dog Veterans become a level 5 Starved Dog Mage, and two empty rooms
get groups of six Starved Dog Recruits (modgen.TENEMENT, CASTERS). The cards come from pages.creature_card; the
sprites are rendered by cresprites.py into E:/pst-mapgen/pages/cre, so this works on its own too.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

LABELS = {'XQSDMAG': 'replaces a Veteran', 'XQSDREC': 'six per room'}


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, LABELS[r], None) for r in ('XQSDMAG', 'XQSDREC'))
    pages.page('tenement.html', 'Tenement of Thugs', f'''<h1>Tenement of Thugs</h1>
<p>The Tenement of Thugs in the Hive is the Starved Dogs' squat. This optional part changes what waits inside: two of
the game's Starved Dog Veterans are now Starved Dog Mages, and two empty rooms hold groups of six Starved Dog
Recruits.</p>
<p>The mage is a level 5 wizard on the Hive's female dweller body, in black and orange. The recruits are level 2
Starved Dogs in black and brown, a step below the game's Barking Thugs. Every spell and body is one the game already
has.</p>
<p class=note>Sources: PST's AR0403 actors, its SDVET, SDMAGE and SDTHUG1 creatures, the 0403GANG and 0403GGNG
scripts and the tenement's room layout (research/planescape/areas/hive.md, research/creatures/planescape/cre_full.csv),
VERIFIED; making two veterans into a level 5 mage and filling the empty rooms with weaker recruits is our idea,
INFERRED.</p>
<h2>The new enemies</h2>
<div class=cards>{cards}</div>
<h2>What the mage casts</h2>
<p>A level 5 wizard has four first-level slots, two second-level and one third-level. The mage fills them with two
Magic Missiles, Blindness and Chromatic Orb at level 1, Black-Barbed Curse and Blur at level 2, and Ball Lightning at level 3.
It opens with Blur, uses the rest while it has them, then fights with a dagger. Every spell is one the game already
has, memorised in the creature, so it runs out. Its script uses <code>HaveSpell</code> and <code>Spell</code>, never
<code>ForceSpell</code>.</p>
<h2>How it works</h2>
<p>In AR0403, two of the game's Starved Dog Veterans are replaced by the mage in the area's actor records. They keep
their places and facing and use the mage's own script; the game's own Starved Dog Mage stays where it is, so the
tenement has three mages in all. The other Starved Dogs are left alone.</p>
<p>The recruits were not in the base game. A short block at the top of the tenement's area script creates the two
groups of six once, using a global of its own: the warehouse's upper-left room and the bottom-right building's left
room. They use the game's <code>0403GANG</code> script, so they fight with the rest of the gang.</p>
<h2>Your save</h2>
<p>The test used a save that had not visited the Tenement of Thugs: the two new mages and the twelve recruits were
there. A save that has already loaded AR0403 can keep the Starved Dogs already in it; we did not test that case.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Dustman casters, Collector mages,
Trash Warrens and village thugs, the Catacombs, Ravel's Maze, the Alley of Dangerous Angles and the Undersigil, and
it works with or without the ambushes. <a href="mausoleum.html">The Mausoleum</a>, <a href="hive.html">Hive
casters</a>, <a href="dustmen.html">Dustman casters</a>, <a href="collectors.html">Collector mages</a>,
<a href="trashwarrens.html">Trash Warrens and village thugs</a>, <a href="catacombs.html">Catacombs</a>,
<a href="alley.html">Alley of Dangerous Angles</a> and <a href="undersigil.html">Undersigil</a> have pages of their
own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('tenement.html: ok')


if __name__ == '__main__':
    build()
