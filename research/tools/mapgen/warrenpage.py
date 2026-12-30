"""The Trash Warrens and village thugs page of the website: docs/pst_encounters/trashwarrens.html.

  python -I warrenpage.py      (pages.py runs it too)

The optional component: six of the 23 Trash Warrens Thugs (AR0108) are two level 4 mages, two level 4 priests and two
level 5 bariaur brutes (modgen.TRASH_ARE, TRASH_CRE, CASTERS), and one in three of the three Buried Village thug spawns
(AR0109, modgen.VILLAGE_THUGS) is a Village Mage (modgen.VILLAGE_CRE). The cards come from pages.creature_card; the
sprites are rendered by cresprites.py into E:/pst-mapgen/pages/cre, so this works on its own too.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

LABELS = {'XQTWMG': 'level 4 mage', 'XQTMPR': 'level 4 priest', 'XQTMBR': 'level 5 brute',
          'XQVMAG': 'level 4 mage'}


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, LABELS[r], None) for r in modgen.TRASH_ALL)
    pages.page('trashwarrens.html', 'Trash Warrens and village thugs', f'''<h1>Trash Warrens and village thugs</h1>
<p>Groups of Trash Warrens Thugs stand around the Trash Warrens, under the Hive, and three more guard the Buried
Village. This optional part changes both. In the Trash Warrens it changes six of the 23 placed thugs: two are a Trash
Warrens Mage, two a Trash Warrens Priest and two a bariaur Trash Warrens Brute. The other 17 stay thugs, and Bish and
the Collectors are left alone. In the Buried Village, each of the three Village Thug spawns has a one-in-three chance
to be a Village Mage instead; the three Village Thugs placed in the area stay thugs.</p>
<p>The new kinds keep the thugs' places, the village or area scripts and the thugs' dialogue. They stay neutral until
a fight starts, then the casters use their memorised spells, run out and fight by hand, while the brute swings a
polearm.</p>
<p class=note>Sources: PST AR0108 and AR0109, their ARE actors, the TWTHUG and BVTHUG creatures, the 0108 and 0109 thug
scripts and the DTHUG dialogues (research/planescape/areas/under_the_hive.md), VERIFIED; making the thugs into a mage,
a priest and a bariaur brute, and the Village Mage, is our idea, INFERRED.</p>
<h2>The new enemies</h2>
<p>The mages wear the Collector's robe. The Trash Warrens Priest is a male Hive dweller with red hair, brown clothes
like the other Trash Warrens thugs and a normal skin tone. The brute is a bariaur, a body the game already has. They all
use spells Planescape: Torment already has.</p>
<div class=cards>{cards}</div>
<h2>How it works</h2>
<p>The six Trash Warrens replacements are fixed actors in AR0108, not a respawning spawn list: where the game placed a
thug there is now one of the new creatures. The two casters get their casting script in the override slot; the game's
own thug scripts stay below for talk, help, running and walking back. The brute's own thug script does the fighting.
Six of 23 is about one in four; the game does not roll for it at runtime.</p>
<p>The Buried Village is different. Its three thug spawn sections are in the area's INI, so the component turns each
<code>cre_file = bvthugN</code> into <code>cre_file = bvthugN,bvthugN,xqvmag</code>. The game picks one at random: two
times in three a thug, one time in three a Village Mage. The mage is like the Trash Warrens Mage, with Shield and Adder's
Kiss in place of Blur and Blindness, on the game's village thug template, so it keeps the village thugs' dialogue (DTHUGS1) and the spawn's own 0109 scripts. The game's own placed
village thugs (BVTHUG5-7) are left alone.</p>
<h2>Your save</h2>
<p>In a save where you have not been to the Trash Warrens yet, the six are there when you arrive. In a save where the
area was already visited, the thugs already in it stay as they were. A Village Mage turns up when one of the Buried
Village's three thug spawns rolls one.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Tenement of Thugs, Dustman casters,
Collector mages, Catacombs and Ravel's Maze, and it works with or without the ambushes. <a href="hive.html">Hive
casters</a>, <a href="dustmen.html">Dustman casters</a> and <a href="collectors.html">Collector mages</a> have pages of
their own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('trashwarrens.html: ok')


if __name__ == '__main__':
    build()
