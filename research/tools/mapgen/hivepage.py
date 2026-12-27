"""The Hive casters page of the website: docs/pst_encounters/hive.html.

  python -I hivepage.py      (pages.py runs it too)

The optional component: about one in three respawning Hive Thugs (AR0100-AR0400) is a level 3 priest or wizard
instead (modgen.HIVE, HIVE_CRE, CASTERS). The cards come from pages.creature_card; the sprites are rendered by
cresprites.py into E:/pst-mapgen/pages/cre, so this works on its own too.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, '', None) for r in modgen.HIVE_CRE)
    pages.page('hive.html', 'Hive casters', f'''<h1>Hive casters</h1>
<p>The Hive's streets keep filling back up with Hive Thugs. This optional part changes what comes back: about one
thug in three is now a level 3 priest or wizard instead.</p>
<p>They stand where the thug stood and say what the thug says; the thug's own dialogue opens on them. They pick
fights for the same reasons and leave you alone until you attack. Badly hurt, they run the way the thugs do, and
the priest stops to heal itself.</p>
<p class=note>Sources: PST AR0100-AR0400 INI respawns (research/planescape/areas/hive.md), VERIFIED; the thug's
dialogue opening on the priest, VERIFIED; the priest and the wizard are our idea, INFERRED</p>
<h2>Watch it</h2>
<p>A short clip of the new casters on a Hive street.</p>
{pages.short('AIkZKpZfAzo', 'The Hive Thugs Brought a Mage')}
<h2>How it works</h2>
<p>Respawning enemies are entries in the area's INI spawn lists. The component rewrites the thug entries into a
list the game picks from at random: the thug four times, the priest once, the wizard once. One spawn in three comes
back a caster. Where they stand, which way they face and how often they refill stay as they were.</p>
<h2>The new enemies</h2>
<p>Both are Planescape's own bodies in new colours, and both only cast spells the game already has.</p>
<div class=cards>{cards}</div>
<h2>Your save</h2>
<p>Thugs already standing in your save stay thugs. You'll meet the new ones as the game refills the streets.</p>
<p>The installer asks about this on its own, next to the Mausoleum and the ambush frequency, and it works with or
without the ambushes. <a href="mausoleum.html">The Mausoleum has a page of its own too</a>.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('hive.html: ok')


if __name__ == '__main__':
    build()