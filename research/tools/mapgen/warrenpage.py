"""The Trash Warrens thugs page of the website: docs/pst_encounters/trashwarrens.html.

  python -I warrenpage.py      (pages.py runs it too)

The optional component: six of the 23 Trash Warrens Thugs (AR0108) are two level 4 mages, two level 4 priests and two
level 5 bariaur brutes (modgen.TRASH_ARE, TRASH_CRE, CASTERS). The cards come from pages.creature_card; the sprites
are rendered by cresprites.py into E:/pst-mapgen/pages/cre, so this works on its own too.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

LABELS = {'XQTWMG': 'level 4 mage', 'XQTMPR': 'level 4 priest', 'XQTMBR': 'level 5 brute'}


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, LABELS[r], None) for r in modgen.TRASH_CRE)
    pages.page('trashwarrens.html', 'Trash Warrens thugs', f'''<h1>Trash Warrens thugs</h1>
<p>Groups of Trash Warrens Thugs stand around the Trash Warrens, under the Hive. This optional part changes six of the
23: two of them are a Trash Warrens Mage, two a Trash Warrens Priest, and two a bariaur Trash Warrens Brute. The other
17 stay thugs, and Bish and the Collectors are left alone.</p>
<p>The three kinds keep the thugs' place and facing, the area's own gang scripts and the thugs' dialogue. They stay
neutral until a fight starts, then the casters use their memorised spells, run out and fight by hand, while the brute
swings a polearm.</p>
<p class=note>Sources: PST AR0108 and its ARE actors, TWTHUG1A..X, the 0108CMP1-6 scripts and the DTHUG dialogues
(research/planescape/areas/under_the_hive.md), VERIFIED; making the thugs into a mage, a priest and a bariaur brute is
our idea, INFERRED.</p>
<h2>The new enemies</h2>
<p>The mage wears the Collector's robe. The priest is a male Hive dweller in blue and brown. The brute is a bariaur,
a body the game already has. They all use spells Planescape: Torment already has.</p>
<div class=cards>{cards}</div>
<h2>How it works</h2>
<p>The six replacements are fixed actors in AR0108, not a respawning spawn list: where the game placed a thug there is
now one of the new creatures. The two casters get their casting script in the override slot; the game's own thug
scripts stay below for talk, help, running and walking back. The brute's own thug script does the fighting.</p>
<p>The other 17 thugs, Bish and the Collectors keep their own records. Six of 23 is about one in four; the game does not
roll for it at runtime.</p>
<h2>Your save</h2>
<p>In a save where you have not been to the Trash Warrens yet, the six are there when you arrive. In a save where the
area was already visited, the thugs already in it stay as they were.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Tenement of Thugs, Dustman casters,
Collector mages and Catacombs, and it works with or without the ambushes. <a href="hive.html">Hive casters</a>,
<a href="dustmen.html">Dustman casters</a> and <a href="collectors.html">Collector mages</a> have pages of their own
too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('trashwarrens.html: ok')


if __name__ == '__main__':
    build()
