# Areas and area scripts

Build and install steps are in [README.md](README.md). Three things live here: enemies in the game's own areas, area scripts, and our ambush maps.

## How PST puts creatures in an area

- **ARE actors**: placed in the area file. Once dead they stay dead.
- **INI sections**: `ARxxxx.INI` spawns them, often again on every visit. Most fights in the Hive and the Mausoleum are these.
- **Scripts**: `CreateCreature` in the area's `.BCS` or in a dialogue.

You must know which of the three it is before you change it.

## Every component has a row in `PARTS`

`modgen.PARTS` lists each optional component with its number, title and the areas whose enemies it changes. The editor's modded filter reads it,
so a new component without a row would show its areas as untouched. `check.py` compares it with the areas the written `.tpa` and `.baf` files
name, and fails on a difference. The website page needs an entry in `partpages.PARTS` with the same number and title (what you meet, party level,
your save) and a row in `weblook.AREAS` for the menu and the main page. The maps and the before/after pictures come from the game files (`pstee_clean` against `pstee_sandbox`), so
reinstall the sandbox with every component first: `sbinstall.py 1 10 11 ... 23`. Look at the pictures afterwards. Walkable ground reaches
under the black edges and behind walls, and `check.py` can't see that.

## Look before you change

These only read. Use `pstee_clean` (the game without mods) as the source.

| Question | Command |
|---|---|
| Who fights here, and do they come back? | `python -I research/tools/editor/fights.py AR0208` |
| What does the INI spawn? | `python -I research/tools/spawn.py AR0400 pstee_clean` |
| The INI file itself | `python -I research/tools/ie.py text pstee_clean AR0208.INI` |
| Everything in the area file | `python -I research/tools/are.py AR0400` |
| A script in readable form | `python -I research/tools/scripts.py dump AR0208` |
| Who uses this script? | `python -I research/tools/scripts.py users 0208ATAK` |
| Which scripts mention this? | `python -I research/tools/scripts.py grep 0208_Respawn` |
| A creature's data | `python -I research/tools/cre.py dump THUGB1A pstee_clean` |

The notes on each area are in [planescape/areas](../planescape/areas/). Check there and in
[story_conflict_analysis.md](../encounters/story_conflict_analysis.md) that you do not break a quest.

## The ways we change the game's areas

Use the first one that does the job.

| | Way | Used for |
|---|---|---|
| A | editor placement | one enemy, once per saved game |
| B | change one line in INI sections | swap who respawns, keep the rest |
| C | new INI sections, plus the spawn list | new rooms full of enemies that respawn |
| D | a block on top of an area script | something happens when the party reaches a place |

### A. Put an enemy somewhere

The owner uses `editor.bat`: pick an area, click, save. You can also write it into `mod/editor_changes.json`:

```json
{"creatures": {}, "placements": [{"id": 4, "area": "AR0400", "cre": "XQCUT", "x": 2200, "y": 1850, "dir": 0}], "last_id": 4}
```

- `id` = `last_id` + 1, then raise `last_id` to it. Never reuse an id or lower `last_id`: saved games remember them.
- `cre` is one of our creatures, or a creature of the game. Not a Mausoleum or Hive caster one.
- `x`, `y` must be walkable. `dir`: 0 south, 4 west, 8 north, 12 east.
- To remove one, delete its entry and leave `last_id` alone. It stays in saved games that already have it.

It becomes a block in `baf/xqworld.baf` that runs once (`XQ_PLACED_<id>`). The enemy stands guard until it sees somebody. Placements are part of the
ambush component, so they need one of the components 0 to 4.

### B. The Hive thugs

Component 11, in `HIVE`, `HIVE_CRE`, `HIVE_THUGS` and `tpa_hive()`. In AR0100, AR0200, AR0300 and AR0400 the game has 35 sections with
`cre_file = thugb1a` to `thugb1g`. The engine picks at random when `cre_file` is a list, so ours becomes:

```
cre_file = thugb1a,thugb1a,thugb1a,thugb1a,xqhpri,xqhwiz
```

- That is 2 in 6, so one in three is a caster. `HIVE_THUGS = 4` is the number of plain thugs in the list: 6 makes it one in four, 2 makes it one in two.
- Place, facing, respawn and script of the section stay as they were.
- Another kind of caster: add its `cre(..., hive=...)` line, its `CASTERS` row and its code to `HIVE_CRE`.
- Thugs already standing in a saved game stay what they are. The change shows when they respawn.

Copy this way for other respawning creatures. It is the safest.

### B2. The Dustmen

Component 13, in `DUST_GROUPS`, `DUST_INI`, `DUST_ARE` and `tpa_dust()`. The generic Dustmen in the Mortuary (AR0200,
AR0201, AR0203, AR0205) and the Hive (AR0100, AR0300) are INI sections with `cre_file = <template>`. One in three becomes a
level 1 mage or priest (`cre_file = orig,orig,orig,orig,mage,priest`); Dustman Guards (hp 7, Gate Guard 8) are level 2.
`DUST_ARE` makes two of the six generic Dustman actors placed in AR0200 a mage and a priest by changing only their CRE;
their place, facing and own scripts stay. The templates are the game's own; the caster copies keep their name, dialogue,
body, gender, items and stats, and the game's own Dustman script stays in a lower slot. Details:
[casters.md](casters.md#dustman-casters-component-13). The two optional parts are independent, so copy this way for
another respawning enemy kind.

### B3. The Collectors

Component 14, in `COLL_AREAS`, `COLL_TPL`, `COLL_MAGES` and `tpa_collector()`. The generic Collectors that respawn in the
Hive (AR0100, AR0101, AR0300, AR0400) are INI sections with `cre_file = collecth`. Each becomes one of three level 2
mages: `cre_file = xqcmag,xqcmg2,xqcmg3`. The variants keep the game's Collector name, body, colour, items, saves and
dialogue (`DCOLLECH`); only their class, level, spells and combat script differ. Their own script stays neutral until
attacked, then casts; the game's per-section default script still sits below for patrol, and the override's fallback
fights by hand once the spells are gone. AR0103C's quest guards and the named Collectors in the ARE files are left
alone. The Collector's team is unaligned, so the mage does not call for help. Details:
[casters.md](casters.md#collector-mages-component-14).

### B4. The Tenement of Thugs

Component 12, in `TENEMENT`, `tpa_tenement()` and `baf_tenement()`. AR0403 has only ARE actors (28, no INI sections). The table's
`replace` list turns two `SDVET` and one `SDTHUG` into `XQSDMAG`, three `SDTHUG` into `XQSDREC`, and `SYBIL` into `XQSYBIL`;
`tpa_tenement()` patches the ARE actor records directly: CRE at 0x80, default script at 0x70 and the actor name at 0. Place,
facing and the actor's own `SPECIFIC` number stay (the mage script gives the spots in 0403GANG their `SPECIFIC` back with
`ChangeSpecifics`, and the recruit keeps `0403GANG`). `XQSYBIL` keeps the game's `0403HIVR` default and adds the item-use
override; `XQSYBIL` is level 7 (36 hp, ac 6, thac0 14, 400 xp) with Bone, Blood and Adder's Tear charms. The `groups` list adds
two mixed groups in the empty rooms: the warehouse room has one mage, one `XQSDTHG` (the game's Barking Thug with `0403GANG`)
and four recruits, the bottom-right room two mages and four recruits; `baf_tenement()` writes `XQTEN.baf`, whose `EXTEND_TOP`
block on AR0403.BCS creates them once with the global `XQ_TENEMENT_AR0403`. The recruits use a club (`IMAC1D6`). The mage has
`XQSDMAG`, built from the caster blocks plus `TENEMENT_COMMON`. It starts at or near its post (no BAF_COMMON bookkeeping),
increments `GLOBALKill_SDThug`, calls for help and reacts to `AttackedBy`, `Help` and the area's `Tenement_Alarm`.

- The replaced spots and the group spots were checked against the clean ARE and the editor map; `check.py` refuses a missing
  replaced actor and any group spot that is not walkable.
- The editor's **Tenement component** switch shows the area with the mages and recruits; the **Modded areas** filter lists AR0403.
- Tests: `tenement.lua` (real fight, the mage casts, 7 mages / 11 recruits / 5 veterans / 12 Barking Thugs and Sybil's level),
  `tenement_recruits.lua` (the bottom-right room has four recruits and two mages who fight), `tenement_sybil.lua` (a script
  check of her level and her three charms) and `tenement_alarm.lua` (the mages come out when the alarm goes off).

### B5. The Catacombs

Component 15, in `CAT_SPAWN`, `CAT_ARE_REPLACE`, `CAT_VARG_POOL`, `baf_catacomb()` and `tpa_catacomb()`. AR1402 and AR1403 are empty;
`XQCAT.baf` on top of BALDUR.BCS creates their dead once, the first time the party is there (`XQ_CAT_AR1402` / `XQ_CAT_AR1403`).
Do not give them an area script through the ARE: Gibberlings3's EE Fixpack already does (AR1402.BCS / AR1403.BCS), and a visited
area comes from the save, so the ARE change would never reach it.
AR1404's three `RAT` actors become Skeleton Fiends at the same places and facings; only their CRE, default script and
name change. AR1400's Varg INI sections keep their place, specific, team, respawn variable and varg script, and `cre_file`
becomes a list of 5 Varg plus one each of the Catacombs Skeleton, Warrior, Priest, Mage and Large Shadow, so half of
the Varg spawns field one of them. Their own override script runs above the varg default script. Creatures are `cat=True` and never
in the ambushes. Tests: `catacombs.lua` for AR1402/AR1403/AR1404 and the casters' spells.

### B6. The Trash Warrens and village thugs

Component 16, in `TRASH_ARE`, `TRASH_CRE`, `VILLAGE_CRE`, `VILLAGE_THUGS`, `TRASH_COMMON` and `tpa_warrens()`. AR0108
has only ARE actors; none of its 23 `TWTHUG1A..X` thugs respawns. Six of them, at fixed spots with no specific script,
become `XQTWMG` (level 4 mage, Collector body), `XQTMPR` (level 4 priest, Hive male with red hair and brown clothes like
the thugs) and `XQTMBR` (level 5 bariaur brute), two of each. `tpa_warrens()` patches only those actors' CRE and name;
place, facing, dialogue and the area's own gang scripts stay. The casters' override is built from `TRASH_COMMON`
(neutral until attacked or called; no spontaneous aggro, since these thugs can be talked to) and the Hive casters'
spell blocks; the
brute's override matches nothing, so its thug scripts run. The ARE actor cannot be rolled at runtime, so the six spots
and types are fixed, not a random roll.

The `XQVMAG` Village Mage is the same mage on the game's `BVTHUG1` template, with `keepdlg=True` so its `DTHUGS1`
dialogue stays (an INI spawn has no ARE actor to carry it). `tpa_warrens()` changes the three AR0109 INI sections
`thug1`..`thug3` from `cre_file = bvthugN` to `bvthugN,bvthugN,xqvmag`; the engine picks one at random, so one spawn in
three is a Village Mage. `spec`, `script_name`, `script_default`, the place and the section's own 0109 scripts stay. The
three placed village thugs (`BVTHUG5..7`, ARE actors) are left alone. All four new creatures are marked `tw`, so they
stay out of the ambushes and cannot be placed in the editor. The editor has a **Trash Warrens component** switch for
AR0108 and lists AR0108 and AR0109 under modded areas. `check.py` compares the six spots with the clean ARE and checks
that the three `bvthugN` lines are in AR0109.INI. Tests: `trash_warrens.lua` (AR0108 counts), `trash_casters.lua`
(neutral, then the Trash Warrens mage and priest cast and the priest heals) and `village_mage.lua` (the Village Mage
casts its spells alone).

### B7. Ravel's Maze

Component 17, in `RAVEL`, `RAVEL_POOL`, `RAVEL_KEEP`, `RAVEL_PICK`, `RAVEL_ONCE`, `RAVEL_CRE`, `BAF_RAVEL_MELEE` and `tpa_ravel()`.

- **Placed** (`RAVEL_ONCE`, global `XQ_RAVEL_PLACED`): one of each of the six new creatures (`XQRMFE` fire, `XQRMAE` air, `XQRMEE` earth, `XQRMWE` water,
  `XQRMMA` magma, `XQRSHM` shambling mound) at its own spot, once per save. `XQRAVEL.baf` goes on top of `BALDUR.BCS`.
- **Wandering**: AR0610's `5min_tree_spawn` group has 13 creature sections (`trig7`..`trig19`), each with `cre_file = trigit`, `spec = trigitN` and a
  `script_name = trigitN`. Only the `cre_file` lines change, to `RAVEL_KEEP` (22) trigits and `RAVEL_PICK` (2) of the six, so one spawn in twelve is
  new. The pairs rotate over the sections. The intro cutscene trigits (`trig1`..`trig6`) and the Ravel/Nameless story trigits (`htrig1`,
  `htrig2`, `ftrig`) stay untouched.

The new creatures keep the section's `script_general` (`0610tr00`) and `script_default` (`0610tr07`..`19`), so they
still patrol the maze; their own override script `XQRMLEE` only attacks what it sees (the Catacombs' stationary melee
block). They are `rav=True` (hostile from the start, as the trigits are), so they stay out of the ambushes and cannot
be placed in the editor. The editor lists AR0610 under modded areas and the creatures under "Ravel's Maze".
Tests: `ravels_maze.lua` (the six placed ones at their spots, once; the 13 `trig7`..`trig19` actors and how many are new).

### B8. Alley of Dangerous Angles

Component 18, in `ALLEY`, `ALLEY_LEADERS`, `ALLEY_GANGS`, `ALLEY_SECTIONS`, `ALLEY_CRE`, `ALLEY_KRYST_ITEMS`,
`ALLEY_WILL_ITEMS`, `alley_common`, `alley_item_script`, `baf_alley_mage` and `tpa_alley()`. The ARE actors KRYSTALL
at (675,650) and RWILL at (2465,1876) are changed to XQKRYST and XQRWILL; their place, facing, name, dialogue, death
variable and the game's gang scripts stay. The leaders are level 6 fighters, AC 6, THAC0 15 and 300 XP; Krystall gets
class 2 so both get the same fighter constitution bonus. Their override scripts use the items once each with
`UseItem`: Krystall Bone Charm, Blood Charm under half hp and Corpse Fly Charm at the nearest enemy; William Heart,
Blood and Clot Charms under a third, half and two thirds hp, Murk and Adder's Tear at the nearest enemy. The flag check for an
unused item is `Global("...,LOCALS",0)`, not `!Global` (the latter is false until the flag is set).
Every one of AR0301's 17 GAThug and 16 BAThug spawn sections changes only `cre_file`, to three copies of the original
and one mage (`xqramag` or `xqdamag`), so a spawn is the mage one time in four. The mages keep the section's place,
facing, general and default scripts and their template dialogue, and have their own override for their two spells
(Razor Angel Mage: Magic Missile and Blindness; Darkalley Shiv Mage: Shield and Magic Missile).
The Razor Angel Mage is the Hive dweller male body in Razor Angel colours; the Darkalley Shiv Mage is the townie
wizard body in Shiv colours. They are `alley=...`, so they stay out of the ambushes and cannot be placed in the editor;
the editor lists AR0301 under modded areas and the creatures under "Alley of Dangerous Angles".
Tests: `alley.lua` (the two leaders' stats, their item use and both mage kinds; run it with Forever's
`gameplay.enemy_items=0`, because otherwise Forever uses the items before the script can). It changes the
leaders' hp only to reach the healing thresholds, so do not use it to judge difficulty.

### B9. Undersigil

Component 19, in `UNDER`, `UNDER_SPOTS`, `UNDER_SCRIPTS`, `UNDER_ENCOUNTERS`, `UNDER_UNUSED`, `UNDER_FORM`,
`baf_under_spawn()`, `baf_under_caster()` and `tpa_undersigil()`. The clean game's six AR2000 spawn scripts
(`AR2000A/B/C`, `AR2000EA/EB/EC`) cycle on each visit; `AR2000CH` uses the A/B/C three after `AR0901_Visited`, else
EA/EB/EC. The component replaces those six scripts with level-gated encounter tables at the same fixed points. The
A/B/C set adds the glabrezu. `XQDEMO` and `XQMINL` are in `UNDER_UNUSED`: their CREs and scripts stay installed but
they are not in the tables. The marilith (`XQMARI`) is a boss: `UNDER_ONCE` puts her at (3700,3150) once per save (global `XQ_UNDER_MARI`, `XQUONCE.baf` on
`BALDUR.BCS`) from average level 9, and her script `XQUBOSS` leaves out the clean-up of old waves. Worms, Trelons and glabrezus are the game's own CREs; the other creatures
are `under=True` and stay out of the ambushes and the editor picker. The casters (Lizardman Shaman, the level 9 male
and female battlemages and the Undersigil Cleric) use `baf_under_caster()` and the ordinary memorised `CASTERS` rows; all
the others use `XQUMELEE` (`BAF_UNDER_MELEE`). Both keep to the spawn point and go with the game's clean-up
(`Destroy_Cattys`, like `Spawn_Set` a variable of the area: write `("Destroy_Cattys","AR2000")`, `check.py` looks for this);
the battlemages match the level 9 Hedge Wizard Adept (hp 36, AC 7, THAC0 18; 2,500 XP) and have different level 1-4
spell sets; see
[casters.md](casters.md#undersigil-casters-component-19). The six placed ARE actors (five
Larval Worms and Sohmien) are untouched. `UNDER_BANDS` uses `LevelPartyGT` (the average party level, counting each
character's highest class level) so the Nameless One's other class levels count; the ambushes' `BANDS` are
unchanged. Tests: `undersigil.lua` (AR2000 spawns at a low-level and a level-9 save, with the two unused names not
accepted), `undersigil_creatures.lua` (every new code's name), `undersigil_casters_approach.lua` (its casters stay back and cast) and
`undersigil_casters_tb.lua` (its casters in turn-based combat) and `undersigil_marilith.lua` (she is there once, and attacks).

### B10. Curst

Component 20, in `CURST_ARE`, `CURST_GONE`, `CURST_ADD`, `CURST_CRE`, `baf_curst_caster()`, `baf_curst_add()` and
`tpa_curst()`. A fixed quarter of the generic Curst Guards in AR0700, AR0701 and AR0702 (default scripts 0700GUAR,
0701GUAR and 0702GARD) become `XQCOFF` Curst Officers: three in AR0700, two in AR0701 and eleven in AR0702, taken at
every fourth actor in the clean ARE order after skipping the gate guards (0700GRD1/2), the whole Vhailor section
(eight guards at 3893,1035, 4165,1035, 4177,806, 4227,846, 3841,786, 3894,741, 3894,851, 3958,822) and the two
existing guards above Trias's cage. The Officer is a level 9 wizard (hp 36, AC 7, THAC0 18, 3,250 xp like a guard), with the
upper-class townie male body (0xF040) and brown/dark grey PAL32 rows 7, 77, 41, 197 (skin row 41; row 39 looked
too brown, owner 2026-12-30).
In front of Vhailor the actor at (4227,846) becomes the single `XQCCAP` Curst Guard Captain and the actors at
(4177,806), (3894,741) and (3894,851) get the override script `XQCRSGON`, which destroys them on load. The Captain is
the game's `CRSTCAPT` template (hp 65, AC 1, THAC0 11, sword and RNDTRE03 kept, 1 attack; 5,000 xp in place of its 1,675) turned into a level
12 cleric with grey armour colours (PAL32 row 85 in all four ramps); the body has no casting animation. Near Trias's
cage the existing two guards stay, and a block `XQCRST.baf` on BALDUR.BCS creates one `CRSTGRD` at (2730,2417) and two
`XQCOFF` at (2860,2340) and (2860,2480), in the same facing 8, once per save (global `XQ_CURST_AR0702`).
The town Curst Thugs are a fixed quarter too: four of the seventeen in AR0700/AR0701 (three and one) become `XQCRMA`,
`XQCRMB` or `XQCRMC`, keeping the original thug dialogue (`DCSTTHG1`/`2`/`3`), on the Merchant body (0xF02A) with
brown/dark grey rows 7, 77, 39, 197, as level 6 mages (hp 24, AC 8, THAC0 19, 400 xp). AR0704's Poth, the tavern pimp and the
Carceri guards and thugs (AR0900, AR0901, AR3015, AR3016) are left alone. Every new creature keeps its template's
dialogue; the Officers and Captain also keep `CRSTGRD` as death variable, so `Help("CrstGrd")` still finds them. The
CRE default is 0702GARD for the actors made by CreateCreature at Trias; on an ARE actor its own general/default
scripts stay for patrol, the `Die()` globals and fighting by hand. `check.py` checks every spot against the clean
ARE, the three walkable Trias spots and the absence of Curst creatures from the ambushes. Tests: `curst.lua` (the
AR0700/AR0701/AR0702 actor counts), `curst_captain.lua` (the Captain at his real post, in a natural fight: spells first) and `curst_casters.lua` (the Officer, Mage and Captain cast; the Captain heals a
hurt guard that calls for help).

Two things kept the Captain from casting until 2026-12-31. He starts neutral, and a neutral creature has no `NearestEnemyOf(Myself)`, so his own script never
fired and the default script 0702GARD attacked first; `Attack` then runs until the target is dead. In AR0702 `CURST_COMMON` now turns him hostile on
`LOS([PC],40)`. And below half health nothing but healing was allowed, so with the healing timer running he fought by hand; the attack spells have no
such condition any more. In town the guards stay peaceful as before.

### B11. Wererat shamans

Component 21, in `WRAT`, `WRAT_SHM`, `XQWSHM`, `baf_wrat_caster()` and `tpa_wererats()`. `AR1600.INI` has 24
`wereratN` sections: 22 generic wererats (`wererat1`..`7` and `12`..`26`, each with a numeric SPECIFIC) that the
`[wererats]` group spawns on entering the Warrens of Thought, and the two named guards `wererat8`/`9` (Shad and
Raimon, `DShad`/`DRaimon`, the `[guards]` group). `tpa_wererats()` changes only the generic sections' `cre_file`
from `wratNN` to `wratNN,wratNN,wratNN,xqwrshm`, so one in four is the level 4 priest `XQWSHM`. The section's
SPECIFIC, team, general/default scripts, spawn point and dialogue stay; the named guards and every other section are
untouched. `XQWSHM` is the game's `WERERAT` template with `keep=True`, class 3, WIS 16, its `DWERERAT` dialogue kept
and blue clothing (PAL32 row 69 on the body's one ramp). It has Blessing, Curse, Cure Light Wounds and two Spiritual
Hammers; `baf_wrat_caster()` gates the usual spell blocks to `Allegiance(Myself,ENEMY)` and leaves the fighting by hand
to the section's own scripts. The change appears when AR1600 next loads. Its creatures are marked `wshm`, so they stay
out of the ambushes and the editor's place picker. Tests: `wererats.lua` (the shaman stays neutral, casts its spells
and heals itself); `check.py` matches the 22 generic sections/specs against the clean INI and rejects a named guard.

### B12. Wererat mages

Component 22, in `WRMG`, `WRMG_ARE`, `XQWRMG`, `baf_wrat_caster()` and `tpa_wererat_mages()`. AR0508 (Lothar's
dungeon) has ten placed WERERAT actors with general script 0508WRAT. `tpa_wererat_mages()` replaces three of them
(`AR0508.ARE` at (1584,3055), (1006,3084) and (991,3494); actors 0, 4 and 8 in the clean ARE order, three of ten, a
quarter rounded up) with `XQWRMG`: place, facing and actor scripts stay, the CRE and name change. `XQWRMG` is the
game's WERERAT template with `keep=True`, class 1 mage, INT 16, level 5, the same HP 25, AC 6, THAC0 17, 270 xp,
items and `DWERERAT` dialogue, with red clothing (PAL32 row 64). Its seven memorised spells are Shield, Magic Missile
x2, Blindness, Adder's Kiss, Black-Barbed Curse and Ball Lightning (level 5 slots 4/2/1). `baf_wrat_caster()` gates
the spell blocks to `Allegiance(Myself,ENEMY)` and leaves the actor's 0508WRAT script for the alert, patrol, Help and
melee. The change appears when AR0508 next loads. Marked `wrmg`, so it stays out of the ambushes and the editor's place
picker. Tests: `wererat_mages.lua`; `check.py` checks all three spots in the clean ARE and finds ten WERERAT actors.

### B13. Baator and the Outlands

Component 23, in `BAAT_SQUADS`, `BAAT_SPOTS`, `BAAT_SCRIPTS`, `BAAT_PLACED`, `OUTL_ONCE`, `PILL_ONCE` and `tpa_baator()`. The new fiends are all placed by hand
and come once (owner, 2026-12-31); the random squads are the game's own.

- **AR1000**: the area script hands over to `AR1000CH`, which runs `AR1000DA`/`DB` with Annah or Fall-from-Grace in the
  party and the lighter `AR1000EA`/`EB` without. The component replaces those four. Each rolls one squad per fixed point;
  A and B take turns. The weights in each table add up to 100, `check.py` checks that. 30 of the 100 are nobody, to make room for the placed ones.
- **AR1000, placed** (`BAAT_PLACED`, `XQ_BAAT_...`): a horned devil with two red abishai at (2480,1180), one on his own at (3100,2130), two fire elementals at
  (4150,600). They wait for `BAAT_CLEAN`, the end of the area's own clean-up. Ours stay until killed; the two abishai run the game's script and go
  with its next clean-up.
- The spawn variables belong to the area: write `Global("Spawn_Set","AR1000",...)` and `Global("Destroy_Fiends","AR1000",...)`.
  `Global("AR1000Spawn_Set","GLOBAL",...)` is another variable, which the game never reads.
- **AR1100**: `XQOUTL.baf` goes on top of `BALDUR.BCS`. Each squad has its own global (`XQ_OUTL_...`) and comes once. The
  patrol waits for `AR1000_Visited`.
- **AR1001**: one marilith (`PILL_ONCE`, global `XQ_PILL_MARI`) on the way in, 380 px from the Pillar. `XQPILCUT.baf` adds
  her removal to the Blood War cutscene (`1001CUT4`); a creature's own script does not run while a cutscene plays.
- **AR1101**: the attack on Fhjull is in `AR1101.INI`. Only `cre_file` of `[corn]` changes, from Cornug to `XQBPTF`. Keep the script name
  `Corn`: the area script and three cutscenes look for it. His default script stays `1101ATTA`, which sends him at Fhjull; his spells
  wait for `Demons_Hostile` (`baf_baat_assault()`).
- One pit fiend either way: the attack only comes if the party betrayed Fhjull (`Evil_Fhjull_1`). If it did not, `XQBPIT` waits in
  AR1100 (`XQ_OUTL_PIT`) once `Pillar` is above 0. Fhjull's death before he told the party about the Pillar ends the game (`1101FHJU`), so put nothing with
  area spells near him earlier than that.
- `XQBHRN` keeps all of CORNUG1. `XQBPIT` and `XQBMAR` start from it with a weapon of their own (`rearm`); their immunities are in `GEAR`
  ([creatures.md](creatures.md#what-a-monster-is-immune-to)). Marked `baat`, so they stay out of the ambushes and the editor's place picker.
- Left alone: the Damsel ambush and the cornugon captain (`AR1000.INI`), the Pillar and its Blood War patrol, Gronk and
  Grillig.

Tests: `baator.lua`, `baator_places.lua` (Pillar, Fhjull, the pit fiend outside), `baator_pitfiend.lua`.

### B14. Escaped prisoners

Component 24, in `ESC_ARE`, `ESC_ADD` and `tpa_escaped()`. AR0708, Curst Underground. Marked `part='esc'`.

- **South**: `ESC_ARE` puts the Minotaur, the Sorceress and two Prisoners on the places of four Trelons, (2314,2595), (2339,2357),
  (2196,2484) and (2534,2391). The actor's default script changes too: `0708TRE2` sends the whole pack at the party. Eleven Trelons stay.
- **North**: `ESC_ADD` makes the Yuan-ti, the Godsman, the Tiefling, the Bariaur and one more Prisoner once per save (global
  `XQ_ESC_AR0708`), on top of `BALDUR.BCS`.
- They are hostile from the start and wait at their spot until they see the party (`ESC_SIGHT`).

Tests: `escaped.lua`, `escaped_casters.lua`.

### B15. Dead Nations

Component 25, in `DEAD_ARE`, `ACASTE_HOLD` and `tpa_dead()`. AR1500. Marked `part='dead'`.

- Four of the 17 nameless skeletons (`DN_SKEL1` to `DN_SKEL8`) become `XQDNPR` or `XQDNMG`. Name, dialogue (`DSKELCIT`), facing and default
  script of the actor stay. `baf_dead_caster()` takes the party's first hit, sets `Undead_Alert` (a variable of the area) as the game's
  scripts do, and casts while hostile. During the skeletons' war with the ghouls (`Ghoul_Attack`) it does nothing.
- Acaste gets `XQACASTE`, her own ISWD3D8 with paralysis on every hit, save against death. BG2's ghoul holds for 30 s; here
  `ACASTE_HOLD` is 5, one round (owner); 6 costs two turns in turn-based combat.
- Left alone: the four named skeletons, and those `AR1500.INI` makes for the arrival and for Soego.

Test: `dead_nations.lua`.

### C. The Mausoleum

Component 10, in `TOMB`. Details and the before/after table are in [mausoleum_redo.md](../encounters/mausoleum_redo.md). One entry is either

- `'0208sk8'`: a section of the game, kept as it is (its number is in `TOMB_KEPT`), or
- `('XQTSKS', 104, 495, 2042, 4)`: creature, SPECIFIC number, x, y, facing.

Swap a creature: change only the code in its entry. Keep the number, the place and the facing.

Add a creature: add an entry with a new number. 200 to 208 are taken, so the next one is **209**. Stay below 250. Take a place near the others in that
crypt, and look at the map with `editor.bat`.

Remove a creature: only entries with a number of 200 or more can go. All of 21, 90 to 99 and 103 to 118 must stay in use in AR0208, and 21 and 90 to 94 in AR0209:
the area script waits until every one of those is there. To get rid of one of these, swap it for something weak. The build stops with `SPECIFICs the area script waits for` if you miss one.

Rules here:

- Facing: a creature that replaces one of the game's keeps the original's facing (the `:n` in `spawn_point`). `check.py` compares them.
- Its creatures need `tomb=True` and `ai='XQTMELEE'`, or their own code as `ai` if they cast.
- They respawn while Strahan lives, so keep XP low. One that must stay dead needs something like `TOMB_ONCE`.
- They notice the party at 25 (`TOMB_SIGHT`), not 40, or the next crypt comes along.
- Update `ROOMS` in `mausoleum.lua` and `tombpage.py`, the tables in `mausoleum_redo.md`, and the readme if the list of creatures changed.

### D. An area script

Never replace a script. Put a block in front of the game's own with `EXTEND_TOP`. The Mausoleum's trap is the example: `baf_tomb_trap()` writes
`XQTTRAP.baf`, and `tpa_mausoleum()` ends with

```
EXTEND_TOP ~AR0208.BCS~ ~pst_encounters/baf/tomb/XQTTRAP.baf~
```

- The block needs a condition that is true only once, or it runs again and again: a global that it sets itself, for example `Global("XQ_MYTHING","GLOBAL",0)`.
- Names of our globals start with `XQ_`.
- End with `Continue()` if the game's own script should still run in the same pass.
- Something that belongs to no single area goes into `baf_world()`, on top of `BALDUR.BCS`.
- Do not use `DisplayStringPointLog` or `DisplayStringHead` from an area script: it crashed the game. `baf_area()` shows the way that works.
- The `[trap]` kind of INI group spawned late or only half its creatures. Create them in the script.

## Add a new optional part for another area

Copy how the Hive casters were done (`git show 2bb0a816`). Ask the owner first which area and what for.

1. Look at the area with the tools above. Write down which of the three kinds of spawns it has.
2. In `modgen.py`: the creatures, a table for the area, a `tpa_...()` function, a `BEGIN ... DESIGNATED <the next free number; 24 now>` in `tp2()`, its title in `tra()`, and
   writing the files in `main()` (its `baf` folder goes in both folder lists there).
3. In the `tpa`, use `PATCH_FAIL` when the line you want to change is not there. Another mod may have changed it.
4. Mark its creatures so they stay out of the ambush component, as `tomb` and `hive` do.
5. `research/tools/deploy.ps1`: `$all`, a `-No...` switch and `$want`. `research/tools/mapgen/sbinstall.py`: `ALL`.
6. `research/tools/check.py`: the lists of `baf` folders and `tpa` files.
7. `.github/workflows/weidu-package.yml`: the list of files that must exist.
8. The editor (`editor.py`, `editor_data.py`), a test in `research/tools/ingame/`, `CLAUDE.md`, `README.md`, the mod's readme.

## The ambush maps

AR9501 to AR9510, made by our own tools. The built maps are in `E:/pst-mapgen/mod_build`.

| Want | Do |
|---|---|
| Fix where one can walk | the owner paints it with `walkpaint.bat`, then `walkpaint_apply.bat AR9501` |
| Take a map out, or put it back | `OPT_OUT` in `research/tools/mapgen/mapset.py`, then build. AR9504 and AR9508 are out |
| Party stands too close or too far apart | `PARTY` in `research/tools/mapgen/areagen.py`, then build |
| Other enemy spawn points | `spawn_points()` in `areagen.py`, then `python -I research/tools/mapgen/areagen.py --layout AR9501`, then build |

After changing walls or walkable ground, Forever's lighting data for that map is out of date and shows shadows where nothing stands. Tell the owner.
