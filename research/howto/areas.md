# Areas and area scripts

Build and install steps are in [README.md](README.md). Three things live here: enemies in the game's own areas, area scripts, and our ambush maps.

## How PST puts creatures in an area

- **ARE actors**: placed in the area file. Once dead they stay dead.
- **INI sections**: `ARxxxx.INI` spawns them, often again on every visit. Most fights in the Hive and the Mausoleum are these.
- **Scripts**: `CreateCreature` in the area's `.BCS` or in a dialogue.

You must know which of the three it is before you change it.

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
`replace` list turns two `SDVET` into `XQSDMAG` at their old places; `tpa_tenement()` patches the ARE actor records directly:
CRE at 0x80, default script at 0x70 and the actor name at 0. Place, facing and the actor's own `SPECIFIC` number stay (the mage
script gives the one at 1041,2000 its `SPECIFIC 64` back with `ChangeSpecifics`). The `groups` list adds two groups of six
`XQSDREC` in empty rooms; `baf_tenement()` writes `XQTEN.baf`, whose `EXTEND_TOP` block on AR0403.BCS creates them once with
the global `XQ_TENEMENT_AR0403`. The recruits keep the game's own `0403GANG` script; the mage has `XQSDMAG`, built from the
caster blocks plus `TENEMENT_COMMON`. It starts at or near its post (no BAF_COMMON bookkeeping), increments
`GLOBALKill_SDThug`, calls for help and reacts to `AttackedBy`, `Help` and `AR0403Tenement_Alarm`.

- The replaced spots and the recruit spots were checked against the clean ARE and the editor map; `check.py` refuses a missing
  replaced actor and any recruit spot that is not walkable.
- The editor's **Tenement component** switch shows the area with the mage and recruits; the **Modded areas** filter lists AR0403.
- Tests: `tenement.lua` (real fight, the mage casts, 3 mages / 12 recruits / 5 veterans) and `tenement_recruits.lua` (the
  twelve fight in their room). They change no hit points or stats.

### B5. The Catacombs

Component 15, in `CAT_SPAWN`, `CAT_ARE_REPLACE`, `CAT_VARG_POOL`, `baf_catacomb()` and `tpa_catacomb()`. AR1402 and AR1403 are empty;
`XQCAT.baf` on top of BALDUR.BCS creates their dead once, the first time the party is there (`XQ_CAT_AR1402` / `XQ_CAT_AR1403`).
Do not give them an area script through the ARE: Gibberlings3's EE Fixpack already does (AR1402.BCS / AR1403.BCS), and a visited
area comes from the save, so the ARE change would never reach it.
AR1404's three `RAT` actors become Skeleton Fiends at the same places and facings; only their CRE, default script and
name change. AR1400's Varg INI sections keep their place, specific, team, respawn variable and varg script, and `cre_file`
becomes a list of 12 Varg plus one each of the Catacombs Skeleton, Warrior, Priest, Mage and Large Shadow, so a Varg pack
sometimes fields one of them. Their own override script runs above the varg default script. Creatures are `cat=True` and never
in the ambushes. Tests: `catacombs.lua` for AR1402/AR1403/AR1404 and the casters' spells.

### B6. The Trash Warrens thugs

Component 16, in `TRASH_ARE`, `TRASH_CRE`, `TRASH_COMMON` and `tpa_warrens()`. AR0108 has only ARE actors; none of its 23
`TWTHUG1A..X` thugs respawns. Six of them, at fixed spots with no specific script, become `XQTWMG` (level 4 mage,
Collector body), `XQTMPR` (level 4 priest, Hive male in blue and brown) and `XQTMBR` (level 5 bariaur brute), two of each.
`tpa_warrens()` patches only those actors' CRE and name; place, facing, dialogue and the area's own gang scripts stay.
The casters' override is built from `TRASH_COMMON` (neutral until attacked or called; no spontaneous aggro, since these
thugs can be talked to) and the Hive casters' spell blocks; the brute's override matches nothing, so its thug scripts
run. A fact: the ARE actor cannot be rolled at runtime, so the six spots and types are fixed, not a random roll.
All three are marked `tw`, so they stay out of the ambushes and cannot be placed in the editor. The editor has a **Trash
Warrens component** switch and lists AR0108 under modded areas. `check.py` compares the six spots with the clean ARE.
Tests: `trash_warrens.lua` (AR0108 counts) and `trash_casters.lua` (neutral, then spells and a heal).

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
2. In `modgen.py`: the creatures, a table for the area, a `tpa_...()` function, a `BEGIN ... DESIGNATED <the next free number; 17 now>` in `tp2()`, its title in `tra()`, and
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
