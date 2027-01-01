# Pitfalls

Every one of these really happened. Look for what you see, then read the cause before you change anything.

## Building and installing

| You see | Cause | Fix |
|---|---|---|
| Your change is gone after a build | you edited a generated file | edit `modgen.py` |
| Hundreds of changed lines in `mod/` | new rolls or renumbered names | normal |
| Many files in `mod/` deleted | the build stopped halfway | fix the error, build again. Never install like this |
| A number in the game is not the one in the table | `mod/editor_changes.json` goes on top | change it there or in the editor |
| `loot`, `wpn` or `st` has no effect | the creature has `keep=True` | see [creatures.md](creatures.md) |
| hp a little higher than the table | constitution bonus of the engine | normal |
| `git diff` shows changes you did not make | another chat is working in the same folder | leave them, and tell the owner |
| Old files got installed | a build ran during the install | one after the other |
| WeiDU does not switch the frequency | it cannot swap them in place | `deploy.ps1` uninstalls first, so use that |
| "another mod changed this spawn list" on a reinstall | an earlier install was stopped halfway, and its changed files stayed in `override` | the originals of the files named have to go back first, with the owner's OK (from the clean game, or another mod's version of it in `pst_encounters\backup`), then install again. Let `deploy.ps1` finish, never give it a time limit |
| The ambush hook is there two or three times | somebody deleted `pst_encounters\backup` | never delete it |
| WeiDU hangs and writes gigabytes | no `weidu.conf` with `lang_dir = en_US` | `deploy.ps1` writes it |
| Windows removes WeiDU | version 251 is flagged by Defender | the mod uses 2.49 |
| "another mod changed this spawn list" | another mod changed the same INI | do not force it, tell the owner |
| `check.py` complains about `bamshadow` | our copy and Forever's differ, line endings count | [sprites_and_sound.md](sprites_and_sound.md#shadows-and-forever) |

## Somebody does not appear

| You see | Cause | Fix |
|---|---|---|
| One enemy fewer than planned | a typo in a group's list | `check.py` finds it |
| It stands there and does nothing | `ai` names a script that does not exist, or one that only another component compiles | casters need a `CASTERS` row with the same code. An optional part must not use the default `XQMELEE`: that is the ambushes'. `check.py` finds both |
| New creature never comes | it is in no group and no area | `roster.py <code>` says `nowhere` |
| Old thugs in a Hive area | they were already in the saved game | wait for the respawn or use another save |
| Mausoleum creatures drop dead | Strahan is dead in that save | save 000700026 |
| Mausoleum respawns without end | a SPECIFIC number is missing | [areas.md](areas.md#c-the-mausoleum) |
| No ambush | first visit, wrong area, or wrong game | [testing.md](testing.md#if-no-ambush-comes) |

## Casters

| You see | Cause |
|---|---|
| Runs up and hits before it casts | `Continue()` after `Enemy()`, `See` in place of `LOS`, a timer between spells, or `Attack` in a caster |
| Hits first, only in turn-based mode | a block that only sets a variable has no `Continue()` at the end |
| Spells with no casting time | `ReallyForceSpell` |
| Never runs out of spells | `ForceSpell` |
| Starts casting, nothing comes | `SetInterrupt` is missing |
| Kills itself with Call Lightning | the spell has no row in `SELF_HIT` |
| Casts its first buff, never the second | fixed 2026-12-29: every buff has its own `XQ_BUFF` variable |
| Never gives its fighter Strength | no fighter from `ALLIES` in the group, or two of the same code ([casters.md](casters.md#buff-an-ally)) |
| Walks across the map to cast | a touch spell that is not in `TOUCH` |
| A woman with a man's voice | body missing in `FEMALE_BODIES` |
| Chromatic Orb "never works" | attack roll, then a save: 11 of 60 landed. Not a bug |

The rules behind them are in [casters.md](casters.md#if-you-have-to-change-the-scripts).

## Text, sound and moving the party

| You see | Cause and fix |
|---|---|
| Crash when an area script shows text | the area owned the text. Let Player1 show it: `ActionOverride(Player1,FloatMessageFixed(...))` |
| Line shown twice, or pink | `DisplayStringPointLog`, and PST's default colour. Keep `FloatMessageFixed` and the colour code in the string |
| Sound not heard | `PlaySoundNotRanged` in an area script |
| Screen goes black twice | `TeleportParty` fades by itself, so add no fade |
| Party member stays in the clump | a jump in the same pass as clearing actions gets lost. `baf_area()` does it over two passes |
| Only one member leaves the map in turn-based mode | Forever holds everyone whose turn it is not, so their `LeaveAreaLUA` never runs. `StartCutSceneMode()` ends its fight first (`GO_BACK`); `baf_world()` ends the cutscene at home |
| A region script thinks the enemies are gone | `NumCreatureGT([ENEMY],0)` in a region counts only the ones near it |
| Exit shows no travel cursor | proximity regions (type 0) never do; it needs an info region (type 1). Unexplored ground takes no click either, hence `Explore()`. A save that has been on the map keeps the old ARE |
| `DestroySelf` by script name leaves enemies behind | a name finds only one of several alike. `XQGONE.SPL` hits everyone but the party |
| A test's order is ignored now and then | `PSTF_EvalAs` on a panicked or held member does nothing. Pick one whose `PSTF_State` is clean (`able()` in `ambush_groups.lua`) |
| Hits without a sound | no `PORT_ARMOR` for that sprite, or code 6 (spirit), whose HIT_0?G set is silent |
| Skeleton with empty hands | no `wanim` |

## Balance

- Two attacks a round look fast, because a round in PST takes about 3.4 seconds.
- Enemies that respawn can be farmed. Keep their XP low, or let them come once.
- Changing a creature changes it in every group it is in.
