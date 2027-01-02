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

## The website
- The main page shows off the mod and says the enemies as a whole got a big revamp. The maps, how they're made, the editor and the sprite gallery are on the Development page only (2027-01-01).
- Every page has the same header and stylesheet, and says at the top which component of the installer it is.
- Party level, where and "your save" go at the end of an area page. No "What it was like" or "What you face now".
- Show what bosses drop. The cards on the main page each show one of the new enemies.
- Short and plain. No notes on how the page was made.
- No levels on links and cards (menu, previous and next, main page). The party level is only in "Before you install" (2027-01-01).
- Sybil in the Tenement is an ally who can join the fight, not an enemy. She has a section of her own with a green ring, and no loot (2027-01-01).

## Fights

- A caster has its spells memorised, takes casting time, runs out, then fights by hand.
- Protection from Evil and Desert Hell (2026-12-29) are banned. The undead get no cures, Blessing or Aid. One Curse and one Blindness per caster.
- One rat in a swarm casts, and the others hold back until it is dead or done.
- Ambushes come only on the way from one street area straight to another, never on leaving a building or the Mortuary (2026-12-27).
- No ambushes between the Lower Ward and the Clerk's Ward, either way (2026-12-30). Trips between those two and the rest of Sigil keep theirs.
- Enemies wait 3 seconds before they attack. The party can run away at any time after that (2027-01-01): click an open edge, which shows the game's travel cursor. Everyone leaves once one member is there, paralysed and dead companions too.
- Mausoleum: no more than one ghast per group, two Bone Fiends and one guardian in the sanctum, and the necromancer stays dead once killed.
- What replaces one of the game's creatures faces the way the original did.
- Hive casters: one in three thugs. The priest has a male Hive dweller's body in brown and black, 2 Cure Moderate Wounds and 1 Spiritual Hammer.
- Tenement of Thugs: two Starved Dog Veterans become a level 5 Starved Dog Mage (Hive female dweller, black and orange); two empty rooms get groups of six weaker level 2 Starved Dog Recruits, since they are weak. The mage's skin is PAL32 row 78, not the orange-looking row 6. (Changed 2027-01-01, below.)
- Catacombs (2026-12-28): AR1402 gets two Large Shadows (IWD `SUMSHAD` stats, ported 0xEA20) and a level 9 Ancient Skeleton Priest; AR1403 gets a Skeleton Priest, a Skeleton Guardian, three Skeleton Warriors and a level 9 Ancient Skeleton Mage (Skeleton Monster body, unarmed, two Blacksphere and one Cone of Cold); AR1404's three cranium rats become Skeleton Fiends; AR1400's Varg packs sometimes field a Catacombs skeleton, mage, priest or Large Shadow instead of a Varg. The Ancient Skeleton Mage and Priest are our new bosses [INFERRED]; tested in game with `catacombs.lua` and `catacombs_varg.lua`.
- Catacombs bosses (2026-12-29): the Ancient Skeleton Mage gets the full level 9 wizard progression, not only Blacksphere and Cone of Cold: Magic Missile x3 and Blindness; Adder's Kiss, Ice Knife and Horror; Ball Lightning x3; Blacksphere x2; Cone of Cold. The Ancient Skeleton Priest's level 1-3 list (Curse, three Spiritual Hammer, three Call Lightning) is already complete for an undead priest: PST's only level 4 and 5 priest spells are cures, which the undead do not get, and Raise Dead, not a combat spell. The website's creature cards now group spells by level so a list is not mistaken for missing low-level spells.
- Trash Warrens thugs (2026-12-28): six of AR0108's 23 placed thugs become two level 4 mages (Collector body), two level 4 priests (Hive male in blue and brown) and two level 5 bariaur brutes, at fixed spots. The ARE actor cannot roll at runtime, so it is a fixed quarter; the other 17 and Bish stay.
- Trash Warrens and village thugs (2026-12-29): the Trash Warrens Priest now has red hair, brown clothes like the other Trash thugs and normal Hive skin. On the Hive dweller bodies the four colour rows are hair, main clothing, skin, accent; the Tenement's Starved Dog Mage and Recruit use the same corrected order. The Village Mage is the same level 4 mage on the game's `BVTHUG1` template: it keeps the village thug dialogue `DTHUGS1` and the 0109 spawn scripts, and each of AR0109's three Village Thug spawn sections becomes thug, thug, Village Mage, so one in three is a mage. The three placed village thugs (`BVTHUG5..7`) stay thugs.
- Ravel's Maze (2026-12-28): the 13 `5min_tree_spawn` trigit sections each become 18 trigits and one of each of the six new creatures (fire, air, earth, water or magma elemental, or a shambling mound), so a spawn is new one time in four and which one is random. The intro and Ravel/Nameless trigits stay. Fire elementals are back for this component only, not in the ambushes.
- Alley of Dangerous Angles (2026-12-29): Krystall and Rotten William become level 6 fighters with AC 6, THAC0 15, 300 XP and 30 hp in the CRE (42 in play from the fighter constitution bonus); Krystall is given the fighter class to match William. Krystall carries the Bone, Blood and Corpse Fly Charms, Rotten William the Heart, Blood and Clot Charms, Murk and an Adder's Tear; each script uses each once and the gang scripts stay. Each of the 17 Razor Angel and 16 Darkalley Shiv spawn sections becomes three copies of the original and one mage, so one in four is a level 2 mage. The Razor Angel Mage has Magic Missile and Blindness; the Darkalley Shiv Mage has Armor and Magic Missile. The Razor Angel Mage uses the Hive male dweller body with Razor Angel colours; the Darkalley Shiv Mage uses the townie wizard body with Shiv colours. Both keep the section's scripts and the template dialogue. Tested with `alley.lua` (Forever's own enemy-items feature off).
- UnderSigil battlemages (2026-12-29): the male and female battlemages are level 9 wizards with the Hedge Wizard Adept's stats (hp 36, AC 7, THAC0 18, 900 xp, DEX 15, CON 13) and different level 1-4 spell sets. Their spells changed the same day, next line.
- Undersigil battlemage bodies (2026-12-30): the male uses the Merchant body (0xF02A), the female the Harlot body (0xF037, no casting animation), in place of the upper-class townies. They keep the band's black and dark grey. Both hit with bare hands, so their weapon is `IMAC1D4`.
- Spell list (2026-12-29): the owner allowed 31 more spells, including the five "maybe later" entries and Black-Barbed Curse/Shield, and banned one of them, Desert Hell, the same day; Hold Undead was banned and allowed again that day, for the party's undead only (Morte, Vhailor); the full list is in [caster_spells.md](../encounters/caster_spells.md). Enoll Eva's Duplication is bosses only (currently `XQCSAM`). 
- Spells varied (2026-12-29, owner: "a bit more varied, like strength even", buffs on others where it makes sense, every new spell a caster is high enough for used by somebody, classics may stay). Shield, Strength and Improved Strength on a fighter, Pain Mirror, Black-Barbed Shield and Curse, Cloak of Warding, Elysium's Tears, Tasha's laughter, Prayer, Halo, Cure Serious, Fire and Ice, Hold Undead for the Bounty Hunter Mage, and Enoll Eva's Duplication on the Ancient Skeleton Mage in place of Cone of Cold and one Blacksphere. Cure Critical Wounds has nobody: no living priest is level 9. The early casters (Mausoleum, Hive, Dustmen, Collectors, Trash Warrens, cranium rats) keep theirs. Not played yet.
- Mercykillers (2026-12-30): a 12th ambush group, only while the game's `Murder` count is above 12, where its own Mercykillers attack. The fighter is the bar's Mercykiller Patron unchanged; each other place is a level 7 mage (Hive female dweller) or cleric (Merchant) two times in five, both in olive and dark red-brown. One fighter always comes, and never more than two casters. Up to leader level 6 they are 2 to 3, at 9 and up 5 to 6. Below the count the other groups' chances are as before.
- Curst (2026-12-30): component 20. A fixed quarter of the generic guards in AR0700, AR0701 and AR0702 become level 9 mages (Curst Officers) in brown and dark grey on the nobleman body; the gate guards, pimp, whole Vhailor section and the two guards above Trias's cage are not replaced. The 17 town Curst Thugs lose a fixed quarter (4) to level 6 Curst Mages on the Merchant body, keeping the thug's own dialogue; the tavern's Poth and the Carceri guards/thugs stay. In front of Vhailor one guard becomes the single level 12 cleric Curst Guard Captain (grey Curst Guard body) and three guards are removed; near Trias's cage a guard and two officers are added once. The Captain heals a hurt guard of its team and casts from `CASTERS` like the other casters. The Officer's skin is PAL32 row 41, lighter than the 39 of the Curst Mages (owner, 2026-12-30). Tested with `curst.lua` and `curst_casters.lua`.
- Wererat shamans (2026-12-30): component 21, optional. One in four of the 22 generic wererats in the Warrens of Thought (AR1600) is a level 4 priest in blue, with Blessing, Curse, Cure Light Wounds and two Spiritual Hammers; it keeps the game's wererat stats, items and `DWERERAT` dialogue. The two named guards (Shad and Raimon) stay. The override casts only after the game's wererat scripts make it hostile, so the section's scripts still patrol, call for help and fight by hand. Tested with `wererats.lua`.
- Wererat mages (2026-12-30): component 22, optional. Three of the ten wererats in Lothar's dungeon (AR0508; a quarter rounded up) are level 5 mages in red, with Shield, Magic Missile x2, Blindness, Adder's Kiss, Black-Barbed Curse and Ball Lightning. They keep the wererat's stats, items, `DWERERAT` dialogue and 0508WRAT actor script; the override casts only once that script makes them hostile. Tested with `wererat_mages.lua`.
- Baator and the Outlands (2026-12-30): component 23, optional. Horned devils (Belhifet's sprite), pit fiends (BG2's Raver sprite; the owner's condition was that BG2 uses it for pit fiends, and it does: DEMPIT01), mariliths and fire elementals join the game's own squads in Baator, and three once-only squads go to the Outlands. Squads and odds are Claude's choice; the owner left them open. The pit fiend is the only caster. The same day the owner asked to include the Pillar and Fhjull and to move the special ones there: the marilith is now one fight at the Pillar, the pit fiend one fight about Fhjull, and neither is in the random squads.
- Escaped prisoners (2026-12-30): component 24, optional. The owner asked for the minotaur, the yuan-ti (level 10 priest), the prisoners (Curst male, and the Godsman) and the sorceress (Curst female, level 9 mage), in place of a group of Trelons, and left other ideas open. The tiefling, the bariaur and the second group near the prison tunnel are Claude's choice.
- Dead Nations (2026-12-30): component 25, optional. The owner asked for a quarter or a fifth of the skeletons as priests and mages with the same dialogue and nearly the same scripts (4 of 17), and for Acaste to paralyse on hit like BG's ghouls, nothing else. It lasts one round, 5 s (owner; 6 s costs two turns in turn-based combat), in place of BG2's 30 s.
- Catacombs rarity (2026-12-30): the owner said AR1400's new undead were too rare and weird. Its 6 Varg sections now list 5 Varg and one each of the Catacombs Skeleton, Warrior, Priest, Mage and Large Shadow (was 12 Varg and 5 new), so half of the Varg spawns field one of them. The rats, ghouls and zombies in AR1400 stay as they are.
- Enemy audit (2026-12-31, owner said yes to all five): the escaped prisoners are level 3 (hp 28, ac 7, thac0 18, 1 attack, 175 xp). XP: Curst Guard Captain 5000, Curst Officer 3250 (a guard's), Escaped Sorceress 2500 (a Trelon's), Pit Fiend 15000. The Fire Elemental in Ravel's Maze, the salamanders, the Shambling Mound and the Undersigil Marilith have their originals' resistances, saves go on improving above level 10, and the ambush ghouls and shadows have 1.5 attacks. The Undersigil's humans and lizardmen pay more. Orog Chieftain STR 18 and CON 14; the Catacombs' Skeleton Fiends are level 7 with 45 hp, ac 3, thac0 14 and 1000 xp.
- Bosses and loot (2026-12-31): the owner wants good, fitting items on some bosses. Which boss has what is Claude's choice, and only somebody who comes once per save has any: Pillar marilith Umei Kaihen (+3), Undersigil marilith Mirror of Imaging and Chaos Feather, pit fiend Brimstone Hammer and Shards of Fate, Curst Guard Captain Enchanted Battle Axe and a scroll of Heal, escaped Yuan-ti Serpent Ring, escaped Sorceress Magus Shield and Fire and Ice, Ancient Skeleton Mage Cone of Cold, Ancient Skeleton Priest Bone Charm, the Mausoleum's necromancer Vampiric Touch.
- Placed, not rolled (2026-12-31, owner): the stronger fiends in Baator have fixed places and come once, the random squads are the game's own and 30 in 100 points stay empty. The Undersigil marilith is a boss, once, from level 9. Ravel's Maze has one of each of the six new creatures at a fixed spot, and its random spawns are trigits 11 times in 12.
- Curst Guard Captain (2026-12-31): he must cast, not run into melee. He turns hostile on sight in the prison and has attack spells at any health.
- What monsters are immune to (2026-12-31, owner: as in 2nd edition and in BG2 and IWD, with creature-only items where they are missing): the table is `GEAR` in `modgen.py`. Elementals, mariliths and the Tarnished Sentry need +2 weapons, the pit fiend +3, the magma elemental, fire salamander, lesser elementals and Animated Armour +1. Where book and game differ the book wins (marilith magic resistance 70, BG2 has 85). The weak copies for the low ambush bands need +1 in place of +2, and the Skeleton and Bone Fiends got the undead's immunities but not BG2's +2 weapons, fire and magic resistance, as the owner had just made them weaker; both are Claude's choice.
- Shadow weapons (2027-01-01, owner): only the Catacombs' Large Shadow is changed. It uses `XQSHADW`, a copy of PST's SHADOW1 with its 2d4 attack changed from slashing to crushing. The Hive Shadow, PST's SHADOW1, SHADOW2 and SHADOW3 and the game's own Shadow and Greater Shadow stay slashing. Dice, thac0 and the strength drain are unchanged.
- Tenement of Thugs (2027-01-01, owner): Sybil becomes the `XQSYBIL` copy, level 7 (36 hp, ac 6, thac0 14, 400 xp), with a Bone Charm and a Blood Charm beside her Adder's Tear; an override uses each once above the game's `0403HIVR`. One Barking Thug in the main fight becomes a mage and three become recruits. The warehouse room becomes one mage, one Barking Thug and four recruits; the bottom-right room two mages and four recruits. Recruits now carry clubs (`IMAC1D6`). Tested with `tenement.lua`, `tenement_recruits.lua`, `tenement_sybil.lua` and `tenement_alarm.lua`.

## Dropped. Do not bring back

- Groups: Aoskar faithful (4), Dustman renegade (7), Fiend broker (10), Otyugh (11), Foundry golem (12).
- Creatures: fire elementals (except Ravel's Maze, 2026-12-28, and Baator and the Outlands, 2026-12-30), umber hulk, yochlol, small sahuagin, animals, snakes, boars, the mini golem, BG2's iron golem (IWD's may be used).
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
| 2026-12-30, no release yet | optional Wererat shamans in the Warrens of Thought |
| 2026-12-30, no release yet | optional Curst officers, guard captain and Curst Mages |
| 2026-12-30, no release yet | optional Wererat mages in Lothar's dungeon |
| 2026-12-30, no release yet | optional horned devils, pit fiends, mariliths and fire elementals in Baator and the Outlands |
| 2026-12-30, no release yet | no ambush between the Lower Ward and the Clerk's Ward |
| 2026-12-30, no release yet | Curst Officer skin lightened |
| 2026-12-30, no release yet | optional escaped prisoners in Curst Underground |
| 2026-12-30, no release yet | optional Dead Nations casters and Acaste's paralysis |
| 2026-12-31, no release yet | enemy audit: level 3 escaped prisoners, XP, resistances, saves, weaker Orog Chieftain and Skeleton Fiends |
| 2026-12-31, no release yet | bosses with loot, placed fiends and elementals, monsters immune to what they should be, the Curst Guard Captain casts |
| 2027-01-01, no release yet | you can run away from an ambush, and the exits show the travel cursor |

The ambushes were too strong on 2026-12-26. Every group lost one follower, and what comes before level 8 lost hp, ac and thac0. Hive Cutthroat 30/6/17 became 20/7/18, Hive Boss
48/5/15 became 36/6/16. Spells stayed. **If it is still too hard, cut the casters' spells next.**

The full log is in [RESEARCH_STATUS.md](../RESEARCH_STATUS.md).
