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
2. In `modgen.py`: the creatures, a table for the area, a `tpa_...()` function, a `BEGIN ... DESIGNATED 12` in `tp2()`, its title in `tra()`, and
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
