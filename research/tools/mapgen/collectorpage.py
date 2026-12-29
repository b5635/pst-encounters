"""The Collector mages page of the website: docs/pst_encounters/collectors.html.

  python -I collectorpage.py      (pages.py runs it too)

The optional component: the generic Collectors that respawn in the Hive streets (AR0100, AR0101, AR0300, AR0400) are
level 2 mages, one of three variants, while keeping the Collector's robe, name, items, saves and dialogue. The cards
come from pages.creature_card; the sprites are rendered by cresprites.py into E:/pst-mapgen/pages/cre.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

LABELS = {
    'XQCMAG': 'two Magic Missiles',
    'XQCMG2': 'Chromatic Orb and Blindness',
    'XQCMG3': 'Armor and Magic Missile',
}


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, LABELS[r], None) for r in modgen.COLL_CRE)
    pages.page('collectors.html', 'Collector mages', f'''<h1>Collector mages</h1>
<p>Collectors drag corpses to the Mortuary for the Dustmen, and the Hive's streets keep filling back up with them. This
optional part changes what comes back: each generic Collector is now a level 2 mage, in the same brown robe and with
the same name and the same things to say.</p>
<p>They keep the Collector's body, colour, items, saves and dialogue. The game's own per-section script still walks its
rounds, and the new combat script takes over when somebody starts a fight. They stay neutral until attacked, and only
the Collector that was attacked turns hostile; the others do not call for help.</p>
<p class=note>Sources: PST's AR0100, AR0101, AR0300 and AR0400 respawn sections, the COLLECTH creature, its DCOLLECH
dialogue and the per-section scripts (research/planescape/areas/hive.md, research/creatures/planescape/cre_full.csv),
VERIFIED; making the generic Collectors into three level 2 mages is our idea, INFERRED.</p>
<h2>What they cast</h2>
<p>Every variant has two level 1 spells, as a level 2 mage does in second edition. All are spells the game already has,
and they run out like any other caster.</p>
<div class=cards>{cards}</div>
<h2>How it works</h2>
<p>Respawning enemies are entries in the area's INI spawn lists. The 22 generic Collector entries in the four street
areas have <code>cre_file = collecth</code>. The component replaces that with <code>xqcmag,xqcmg2,xqcmg3</code>, so the
game picks one of the three mages at random. Where they stand, which way they face and how often they refill stay as
they were. Only the creature file changes: its name, body, items, saves and dialogue stay, and its class, level, combat
script and memorised spells are the new part.</p>
<p>The quest guards in AR0103C and the named Collectors placed in the game's areas are left alone.</p>
<h2>Your save</h2>
<p>Collectors already standing in your save stay as they are. You'll meet the new mages once the game refills the
streets.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Tenement of Thugs and Dustman casters,
and it works with or without the ambushes. <a href="mausoleum.html">The Mausoleum</a>, <a href="hive.html">Hive
casters</a> and <a href="dustmen.html">Dustman casters</a> have pages of their own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('collectors.html: ok')


if __name__ == '__main__':
    build()
