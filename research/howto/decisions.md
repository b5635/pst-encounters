# What the owner decided, and how the encounters changed

Do not undo these without asking. New decisions go here with a date.

## Rules of taste

- Every encounter needs a reason to be there, from a book or the game, or marked as our idea.
- People use PST bodies. BG2 and IWD sprites come from [allowed_creatures.md](../creatures/allowed_creatures.md) only. No spells from other games.
- No bodies of named characters (Mantuok, Hargrimm).
- Bosses, casters and repeated bodies get their own colours. A Xaositect wears one odd colour, never a rainbow.
- Names without dashes. Exceptions: Yuan-ti, Fiend-touched.
- Maps look like PST's real Hive. No night versions.
- The mod is always installed in the GOG game after a change, without asking, unless the game is running.
- WeiDU stays at 2.49.

## Fights

- A caster has its spells memorised, takes casting time, runs out, then fights by hand.
- Protection from Evil and Desert Hell (2026-12-29) are banned. The undead get no cures, Blessing or Aid. One Curse and one Blindness per caster.
- One rat in a swarm casts, and the others hold back until it is dead or done.
- Ambushes come only on the way from one street area straight to another, never on leaving a building or the Mortuary (2026-12-27).
- Enemies wait 3 seconds before they attack. The exits open once all are dead.
- Mausoleum: no more than one ghast per group, two Bone Fiends and one guardian in the sanctum, and the necromancer stays dead once killed.
- What replaces one of the game's creatures faces the way the original did.
- Hive casters: one in three thugs. The priest has a male Hive dweller's body in brown and black, 2 Cure Moderate Wounds and 1 Spiritual Hammer.
- Tenement of Thugs: two Starved Dog Veterans become a level 5 Starved Dog Mage (Hive female dweller, black and orange); two empty rooms get groups of six weaker level 2 Starved Dog Recruits, since they are weak. The mage's skin is PAL32 row 78, not the orange-looking row 6.
- Catacombs (2026-12-28): AR1402 gets two Large Shadows (IWD `SUMSHAD` stats, ported 0xEA20) and a level 9 Ancient Skeleton Priest; AR1403 gets a Skeleton Priest, a Skeleton Guardian, three Skeleton Warriors and a level 9 Ancient Skeleton Mage (Skeleton Monster body, unarmed, two Blacksphere and one Cone of Cold); AR1404's three cranium rats become Skeleton Fiends; AR1400's Varg packs sometimes field a Catacombs skeleton, mage, priest or Large Shadow instead of a Varg. The Ancient Skeleton Mage and Priest are our new bosses [INFERRED]; tested in game with `catacombs.lua` and `catacombs_varg.lua`.
- Catacombs bosses (2026-12-29): the Ancient Skeleton Mage gets the full level 9 wizard progression, not only Blacksphere and Cone of Cold: Magic Missile x3 and Blindness; Adder's Kiss, Ice Knife and Horror; Ball Lightning x3; Blacksphere x2; Cone of Cold. The Ancient Skeleton Priest's level 1-3 list (Curse, three Spiritual Hammer, three Call Lightning) is already complete for an undead priest: PST's only level 4 and 5 priest spells are cures, which the undead do not get, and Raise Dead, not a combat spell. The website's creature cards now group spells by level so a list is not mistaken for missing low-level spells.
- Trash Warrens thugs (2026-12-28): six of AR0108's 23 placed thugs become two level 4 mages (Collector body), two level 4 priests (Hive male in blue and brown) and two level 5 bariaur brutes, at fixed spots. The ARE actor cannot roll at runtime, so it is a fixed quarter; the other 17 and Bish stay.
- Trash Warrens and village thugs (2026-12-29): the Trash Warrens Priest now has red hair, brown clothes like the other Trash thugs and normal Hive skin. On the Hive dweller bodies the four colour rows are hair, main clothing, skin, accent; the Tenement's Starved Dog Mage and Recruit use the same corrected order. The Village Mage is the same level 4 mage on the game's `BVTHUG1` template: it keeps the village thug dialogue `DTHUGS1` and the 0109 spawn scripts, and each of AR0109's three Village Thug spawn sections becomes thug, thug, Village Mage, so one in three is a mage. The three placed village thugs (`BVTHUG5..7`) stay thugs.
- Ravel's Maze (2026-12-28): the 13 `5min_tree_spawn` trigit sections each become 18 trigits and one of each of the six new creatures (fire, air, earth, water or magma elemental, or a shambling mound), so a spawn is new one time in four and which one is random. The intro and Ravel/Nameless trigits stay. Fire elementals are back for this component only, not in the ambushes.
- Alley of Dangerous Angles (2026-12-29): Krystall and Rotten William become level 6 fighters with AC 6, THAC0 15, 300 XP and 30 hp in the CRE (42 in play from the fighter constitution bonus); Krystall is given the fighter class to match William. Krystall carries the Bone, Blood and Corpse Fly Charms, Rotten William the Heart, Blood and Clot Charms, Murk and an Adder's Tear; each script uses each once and the gang scripts stay. Each of the 17 Razor Angel and 16 Darkalley Shiv spawn sections becomes three copies of the original and one mage, so one in four is a level 2 mage. The Razor Angel Mage has Magic Missile and Blindness; the Darkalley Shiv Mage has Armor and Magic Missile. The Razor Angel Mage uses the Hive male dweller body with Razor Angel colours; the Darkalley Shiv Mage uses the townie wizard body with Shiv colours. Both keep the section's scripts and the template dialogue. Tested with `alley.lua` (Forever's own enemy-items feature off).
- UnderSigil battlemages (2026-12-29): the male and female battlemages are level 9 wizards with the Hedge Wizard Adept's stats (hp 36, AC 7, THAC0 18, 900 xp, DEX 15, CON 13) and different level 1-4 spell sets. Their spells changed the same day, next line.
- Spell list (2026-12-29): the owner allowed 31 more spells, including the five "maybe later" entries and Black-Barbed Curse/Shield, and banned one of them, Desert Hell, the same day; Hold Undead was banned and allowed again that day, for the party's undead only (Morte, Vhailor); the full list is in [caster_spells.md](../encounters/caster_spells.md). Enoll Eva's Duplication is bosses only (currently `XQCSAM`). 
- Spells varied (2026-12-29, owner: "a bit more varied, like strength even", buffs on others where it makes sense, every new spell a caster is high enough for used by somebody, classics may stay). Shield, Strength and Improved Strength on a fighter, Pain Mirror, Black-Barbed Shield and Curse, Cloak of Warding, Elysium's Tears, Tasha's laughter, Prayer, Halo, Cure Serious, Fire and Ice, Hold Undead for the Bounty Hunter Mage, and Enoll Eva's Duplication on the Ancient Skeleton Mage in place of Cone of Cold and one Blacksphere. Cure Critical Wounds has nobody: no living priest is level 9. The early casters (Mausoleum, Hive, Dustmen, Collectors, Trash Warrens, cranium rats) keep theirs. Not played yet.

## Dropped. Do not bring back

- Groups: Aoskar faithful (4), Dustman renegade (7), Fiend broker (10), Otyugh (11), Foundry golem (12).
- Creatures: fire elementals (except Ravel's Maze, 2026-12-28), umber hulk, yochlol, small sahuagin, animals, snakes, boars, the mini golem, BG2's iron golem (IWD's may be used).
- Maps: AR9504 and AR9508.

## How the encounters changed

| Version | Change |
|---|---|
| v0.1 | ambush maps, groups, ported sprites |
| v0.2 | force an ambush from the console, a pause before the fight, louder sound |
| v0.2.1 | casters take real casting time, voices fit the body |
| v0.2.2 | casters memorise spells and stop running into melee |
| v0.2.3 | cranium rat swarms have a caster |
| v0.3.0 | optional Mausoleum, spell list, editor |
| 2026-12-26, no release yet | optional Hive casters, and weaker ambushes |
| 2026-12-27, no release yet | no ambush on leaving a building |
| 2026-12-28, no release yet | optional Tenement of Thugs |
| 2026-12-28, no release yet | optional Catacombs |
| 2026-12-28, no release yet | optional Trash Warrens thugs |
| 2026-12-29, no release yet | Trash Warrens colours fixed; Village Mage in the Buried Village |
| 2026-12-28, no release yet | optional Ravel's Maze elementals and shambling mound |
| 2026-12-29, no release yet | optional Alley of Dangerous Angles leaders and gang mages |
| 2026-12-29, no release yet | optional Undersigil level-gated spawn tables and casters |
| 2026-12-29, no release yet | 30 more allowed spells and new spell sets for 20 casters; Desert Hell banned |

The ambushes were too strong on 2026-12-26. Every group lost one follower, and what comes before level 8 lost hp, ac and thac0. Hive Cutthroat 30/6/17 became 20/7/18, Hive Boss
48/5/15 became 36/6/16. Spells stayed. **If it is still too hard, cut the casters' spells next.**

The full log is in [RESEARCH_STATUS.md](../RESEARCH_STATUS.md).
