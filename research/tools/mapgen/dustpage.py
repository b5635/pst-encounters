"""The Dustman casters page of the website: docs/pst_encounters/dustmen.html.

  python -I dustpage.py      (pages.py runs it too)

The optional component: about one in three respawning generic Dustmen in the Mortuary and Hive is a level 1 priest
or wizard, the guards are level 2, and two of the six generic Dustmen placed in the Mortuary yard are fixed casters.
The cards come from pages.creature_card; the sprites are rendered by cresprites.py into E:/pst-mapgen/pages/cre.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

E = pages.E

# What each group of the game's generic Dustman templates is, for the card tags.
LABELS = {
    'XQDM1': 'open-air man, wizard', 'XQDP1': 'open-air man, priest',
    'XQDM2': 'open-air woman, wizard', 'XQDP2': 'open-air woman, priest',
    'XQDM3': 'Mortuary robed man, wizard', 'XQDP3': 'Mortuary robed man, priest',
    'XQDM4': 'Mortuary robed woman, wizard', 'XQDP4': 'Mortuary robed woman, priest',
    'XQDM5': 'Gathering Dust Bar man, wizard', 'XQDP5': 'Gathering Dust Bar man, priest',
    'XQDM6': 'Gathering Dust Bar woman, wizard', 'XQDP6': 'Gathering Dust Bar woman, priest',
    'XQDM7': 'wizard', 'XQDP7': 'priest',
    'XQDM8': 'wizard', 'XQDP8': 'priest',
}


def cards(level):
    out = []
    for _templates, mage, priest, lvl in modgen.DUST_GROUPS:
        if lvl != level:
            continue
        out.append(pages.creature_card(mage, LABELS[mage], None))
        out.append(pages.creature_card(priest, LABELS[priest], None))
    return ''.join(out)


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    pages.page('dustmen.html', 'Dustman casters', f'''<h1>Dustman casters</h1>
<p>The Mortuary and the Hive keep refilling with generic Dustmen. This optional part changes what comes back: about one
Dustman in three is now a level 1 wizard or priest. The Dustman Guard and the Dustman Gate Guard are level 2. Two of the
six generic Dustmen placed in the Mortuary yard are fixed casters too: the man is a wizard and the woman a priest.</p>
<p>They keep the Dustman's name, body, items and dialogue, and pick fights for the same reasons. They stay neutral until
you attack; the game's own Dustman script still opens the dialogue, walks its rounds, runs when badly hurt and fights by
hand once the spells are gone. Only the new caster script above it takes over the fighting. Named Dustmen and quest
NPCs are untouched.</p>
<p class=note>Sources: PST's AR0200, AR0201, AR0203, AR0205, AR0100 and AR0300 respawn sections and the AR0200 actors
(research/planescape/areas/mortuary.md, hive.md), VERIFIED; the template groups' names, dialogue, items, stats and
scripts compared in research/creatures/planescape/cre_full.csv, VERIFIED; making generic Dustmen into casters, and
which ones, is our idea, INFERRED.</p>
<h2>What they cast</h2>
<p>Plain Dustmen are level 1: a wizard has one Magic Missile, a priest one Curse. The Dustman Guard (7 hp) and the
Dustman Gate Guard (8 hp) are level 2: a wizard has two Magic Missiles, a priest has Curse and one Cure Light Wounds for
itself. Every spell is one the game already has, and they run out like any other caster.</p>
<h2>How it works</h2>
<p>Respawning enemies are entries in the area's INI spawn lists. The component rewrites every generic Dustman entry into
a list the game picks from at random: the Dustman four times, the wizard once, the priest once. One spawn in three comes
back a caster. Where they stand, which way they face and how often they refill stay as they were.</p>
<p>It also changes two of the six generic Dustmen placed in the Mortuary yard. Only their creature file changes, so they
keep their place, facing and own scripts. The other four, the mourners, are left alone.</p>
<h2>The casters</h2>
<h3>Plain Dustmen, level 1</h3>
<div class=cards>{cards(1)}</div>
<h3>Dustman Guards, level 2</h3>
<div class=cards>{cards(2)}</div>
<h2>Your save</h2>
<p>On an older save, respawning Dustmen change once the game refills the area; the two fixed yard Dustmen change in a new
game. Dustmen already standing around stay as they are.</p>
<p>The installer asks about this on its own, next to the Mausoleum, Hive casters, Tenement of Thugs and Collector mages,
and it works with or without the ambushes. <a href="mausoleum.html">The Mausoleum</a>, <a href="hive.html">Hive
casters</a> and <a href="collectors.html">Collector mages</a> have pages of their own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('dustmen.html: ok')


if __name__ == '__main__':
    build()
