"""The Catacombs page of the website: docs/pst_encounters/catacombs.html.

  python -I catacombpage.py      (pages.py runs it too)

Component 15: the Weeping Stone Catacombs' new dead and shadows (modgen.CAT_SPAWN, CAT_ARE_REPLACE, CAT_VARG_POOL and
CASTERS). The cards come from pages.creature_card; cresprites.py renders the sprites into E:/pst-mapgen/pages/cre.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import modgen, pages  # noqa: E402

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


def build():
    import cresprites
    cresprites.main(os.path.join(pages.W, 'pages', 'cre'))
    cards = ''.join(pages.creature_card(r, LABELS[r], None) for r in modgen.CAT_CRE)
    pages.page('catacombs.html', 'Catacombs', f'''<h1>Catacombs</h1>
<p>The Weeping Stone Catacombs below the Hive are mostly quiet in the base game: two crypts are empty and the
Underchamber holds three cranium rats. This optional part fills them with new undead and shadows, and lets the Varg
packs in the main hall sometimes field one of them instead.</p>
<p>The new enemies keep to the crypts and do not join the street ambushes. Their game is Planescape: Torment's own
spells and bodies; the Large Shadow is Icewind Dale's Shadow Large sprite with the stats of Icewind Dale's Shadow,
and the skeletons use the mod's ported skeleton sprites.</p>
<p class=note>Sources: PST AR1400, AR1402, AR1403 and AR1404 (research/planescape/areas/catacombs_and_nations.md),
VERIFIED; the Large Shadow's sprite is allowed_creatures.md's Shadow Large (IWD MSH2, 0xEA20) and its stats are
Icewind Dale: Enhanced Edition's SUMSHAD (Shadow), VERIFIED; the Ancient Skeleton Mage and Priest are the owner's
new level 9 bosses, INFERRED where the source is silent.</p>
<h2>What is in each crypt</h2>
<ul>
<li><b>AR1402, Mosaic Crypt:</b> two Large Shadows and a level 9 Ancient Skeleton Priest.</li>
<li><b>AR1403, Dismembered Crypt:</b> a Skeleton Priest, a Skeleton Guardian, three Skeleton Warriors and a level 9
Ancient Skeleton Mage.</li>
<li><b>AR1404, Underchamber:</b> the three cranium rats are replaced by Skeleton Fiends at the same spots and
facings.</li>
<li><b>AR1400, Weeping Stone Catacombs:</b> each of the six Varg spawn points can instead be a Catacombs Skeleton,
Skeleton Warrior, Skeleton Priest, Skeleton Mage or Large Shadow. The engine picks at random: twelve entries are
Varg and one is each of those five, so a Varg pack sometimes has one of them.</li>
</ul>
<h2>The new enemies</h2>
<div class=cards>{cards}</div>
<h2>What they cast</h2>
<p>The Ancient Skeleton Mage is a level 9 wizard and is unarmed. Its spells fill a level 9 wizard's slots (4/3/3/2/1):
level 1 is Magic Missile x3 and Blindness; level 2 is Adder's Kiss, Ice Knife and Horror; level 3 is
Ball Lightning x3; level 4 is Blacksphere x2; and level 5 is Cone of Cold. The Ancient Skeleton Priest is a level 9
priest with the allowed undead priest spells at levels 1 to 3: Curse, three Spiritual Hammer and three Call Lightning.
It has no level 4 or 5 spells because the only ones in PST are cures (which the undead do not get) and Raise Dead,
which is not a combat spell. The Skeleton Mage has Magic Missile, Chromatic Orb and Blindness; the Skeleton Priest has
Curse and three Spiritual Hammer. Every spell is one the game already has, memorised in the creature, so it runs out.
The scripts use <code>HaveSpell</code> and <code>Spell</code>, never <code>ForceSpell</code>.</p>
<p>Blacksphere is aimed and takes everything except the caster's friends. Cone of Cold is a cone from the caster
that takes foes only. Neither hurts the caster, so neither needs the "too close" guard Call Lightning uses.</p>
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
Collector mages, Trash Warrens and village thugs, and it works with or without the ambushes. <a href="mausoleum.html">The
Mausoleum</a>, <a href="hive.html">Hive casters</a>, <a href="dustmen.html">Dustman casters</a> and
<a href="collectors.html">Collector mages</a> have pages of their own too.</p>
<p class=note>Source: <code>research/tools/mapgen/modgen.py</code>, which writes the installer.</p>''')
    print('catacombs.html: ok')


if __name__ == '__main__':
    build()
