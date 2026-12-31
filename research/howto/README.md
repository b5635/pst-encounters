# How to change the mod

Start here for any request like "make X weaker", "add a Y", "change the Mausoleum" or "the fights are too hard".
You need this page plus one other page from the table.

## The one thing to know

Almost everything is a table in one file: `research/tools/mapgen/modgen.py`. Running it writes the mod in `mod/pst_encounters/`.
**Edit `modgen.py`. Never edit the files it writes** (`.tp2`, `.tpa`, `.baf`, `.tra`, `areas/`): the next build overwrites them.

Edit these by hand: `mod/pst_encounters/readme.md`, `mod/pst_encounters/sounds/`.

## Every change, step by step

Run everything from `D:\pst-encounters`. First run `git status --short`. Changes you did not make belong to the owner or to another chat that is working
right now: leave them in, and do not build while somebody else is building.

1. Find the code of what you want to change:
   ```powershell
   python -I research/tools/roster.py orog
   ```
   No word after it lists every creature. `groups` lists the ambush groups.
2. Search for that code in `modgen.py` and edit the table. Change only what was asked.
3. Build:
   ```powershell
   python -I research/tools/mapgen/modgen.py
   ```
   If it stops with an error, `mod/` may be half empty. Fix the error and build again before you do anything else.
4. Check. It must end with `check: ok`:
   ```powershell
   python -I research/tools/check.py
   ```
5. See if the game is running. If this prints something, **ask the owner before going on**, because step 7 closes the game:
   ```powershell
   Get-Process Torment -ErrorAction SilentlyContinue
   ```
6. See what is installed now:
   ```powershell
   Select-String PST_ENCOUNTERS 'C:\GOG Games\Planescape Torment - Enhanced Edition\WeiDU.log'
   ```
   `#0 #4` means frequency 4. `#10` is the Mausoleum, `#11` the Hive casters, `#12` the Tenement of Thugs, `#13` the
   Dustman casters, `#14` the Collector mages, `#15` the Catacombs, `#16` the Trash Warrens and village thugs, `#17`
   Ravel's Maze, `#18` the Alley of Dangerous Angles, `#19` the Undersigil, `#20` Curst, `#21` the Wererat shamans,
   `#22` the Wererat mages, `#23` Baator and the Outlands, `#24` the escaped prisoners and `#25` the Dead Nations.
7. Install with the same parts. Put the frequency from step 6 after `-Component`. Add `-NoMausoleum` if 10 was missing,
   `-NoHiveCasters` if 11 was missing, `-NoTenement` if 12 was missing, `-NoDustmanCasters` if 13 was missing,
   `-NoCollectorMages` if 14 was missing, `-NoCatacombs` if 15 was missing, `-NoTrashWarrens` if 16 was missing,
   `-NoRavelsMaze` if 17 was missing, `-NoAlley` if 18 was missing, `-NoUndersigil` if 19 was missing,
   `-NoCurst` if 20 was missing, `-NoWereratShamans` if 21 was missing, `-NoWereratMages` if 22 was missing, `-NoBaator` if 23 was missing,
   `-NoEscapedPrisoners` if 24 was missing, and `-NoDeadNations` if 25 was missing:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File research/tools/deploy.ps1 -Game 'C:\GOG Games\Planescape Torment - Enhanced Edition' -Component 4
   ```
   It must end with `deploy: ok`. Run step 6 again and compare.
8. If you touched caster scripts or spells, run the tests in [testing.md](testing.md).
9. Tell the owner what changed, old value and new value, and what you did not test in the game.

Do not commit or push unless the owner asks.

A big `git diff` in `mod/` is normal. Changing a group re-rolls the fights in all area scripts, and adding a creature renumbers the
names. Judge your work by the diff of `modgen.py`.

## What do you want to change?

| Request | Page | Where in `modgen.py` |
|---|---|---|
| A creature is too strong, too weak, wrong name, wrong weapon, gives too much XP | [creatures.md](creatures.md) | its `cre(...)` line |
| Add a creature, change its colours or loot | [creatures.md](creatures.md) | `cre(...)` |
| Too many enemies, a group comes too often, add or remove a group | [groups.md](groups.md) | `G`, `GROW`, `SECOND` |
| Ambushes happen too often or too rarely | [groups.md](groups.md#how-often-ambushes-happen) | nothing: install another component |
| Change what a caster casts, add a caster, a caster acts stupid | [casters.md](casters.md) | `CASTERS`, `SPELL_LIST` |
| Put an enemy in one of the game's own areas | [areas.md](areas.md#a-put-an-enemy-somewhere) | nothing: `editor.bat` |
| Change the Mausoleum | [areas.md](areas.md#c-the-mausoleum) | `TOMB` |
| Change the Hive thugs, or how many are casters | [areas.md](areas.md#b-the-hive-thugs) | `HIVE_THUGS`, `HIVE_CRE` |
| Change the Tenement of Thugs | [areas.md](areas.md#b4-the-tenement-of-thugs) | `TENEMENT` |
| Change which generic Dustmen are casters | [casters.md](casters.md#dustman-casters-component-13) | `DUST_GROUPS`, `DUST_INI`, `DUST_ARE` |
| Change the Catacombs | [areas.md](areas.md#b5-the-catacombs) | `CAT_SPAWN`, `CAT_ARE_REPLACE`, `CAT_VARG_POOL` |
| Change the Trash Warrens and village thugs | [areas.md](areas.md#b6-the-trash-warrens-and-village-thugs) | `TRASH_ARE`, `TRASH_CRE`, `VILLAGE_THUGS`, `VILLAGE_CRE`, `TRASH_COMMON` |
| Change Ravel's Maze | [areas.md](areas.md#b7-ravels-maze) | `RAVEL`, `RAVEL_POOL`, `RAVEL_KEEP`, `RAVEL_CRE`, `BAF_RAVEL_MELEE` |
| Change the Alley of Dangerous Angles | [areas.md](areas.md#b8-alley-of-dangerous-angles) | `ALLEY`, `ALLEY_LEADERS`, `ALLEY_GANGS`, `ALLEY_CRE`, `ALLEY_KRYST_ITEMS`, `ALLEY_WILL_ITEMS` |
| Change the Undersigil | [areas.md](areas.md#b9-undersigil) | `UNDER`, `UNDER_SPOTS`, `UNDER_SCRIPTS`, `UNDER_ENCOUNTERS`, `UNDER_FORM`, `baf_under_spawn`, `baf_under_caster` |
| Change the Curst guards, captain or mages | [areas.md](areas.md#b10-curst) | `CURST_ARE`, `CURST_GONE`, `CURST_ADD`, `CURST_CRE`, `baf_curst_caster` |
| Change the Wererat shamans | [areas.md](areas.md#b11-wererat-shamans) | `WRAT`, `WRAT_SHM`, `baf_wrat_caster` |
| Change the Wererat mages | [areas.md](areas.md#b12-wererat-mages) | `WRMG`, `WRMG_ARE`, `baf_wrat_caster` |
| Change Baator or the Outlands | [areas.md](areas.md#b13-baator-and-the-outlands) | `BAAT_SQUADS`, `BAAT_SPOTS`, `OUTL_ONCE`, `PILL_ONCE`, `BAAT_CRE`, `baf_baat_spawn`, `baf_baat_caster`, `baf_outlands` |
| Change the escaped prisoners in Curst Underground | [areas.md](areas.md#b14-escaped-prisoners) | `ESC_ARE`, `ESC_ADD`, `ESC_CRE`, `baf_escaped` |
| Change the Dead Nations or Acaste | [areas.md](areas.md#b15-dead-nations) | `DEAD_ARE`, `DEAD_CRE`, `ACASTE_HOLD`, `baf_dead_caster` |
| Change some other area or its script | [areas.md](areas.md) | a new part |
| Ambush maps: walls, spawn points, drop a map | [areas.md](areas.md#the-ambush-maps) | nothing: other tools |
| Texts the player reads | here | `tra()`; then run the `humanizer` skill on the text |
| Sprites, shadows, sounds | [sprites_and_sound.md](sprites_and_sound.md) | `PORT_ARMOR`, and `ports.py` |
| Something is broken or strange in the game | [pitfalls.md](pitfalls.md) | |
| Try it in the game | [testing.md](testing.md) | |
| New version, website, readme | [release.md](release.md) | `VERSION` in `tp2()` |
| "Why is it like this?" | [decisions.md](decisions.md) | |

## When the request is vague

Pick the smallest change that fits, do it, and say what you picked.

| The owner says | Do this |
|---|---|
| "too hard" about one creature | hp down by about a quarter, thac0 one or two **higher**. Still too hard: one attack spell fewer |
| "too hard" about all ambushes | the owner's own next step is to cut the casters' spells, not hp ([decisions.md](decisions.md)) |
| "too easy" | the same in the other direction |
| "too many of them" | the group's `size` one lower, both numbers |
| "I never see group X" | its weight up, and check its `gate` (night or level) |
| "I see X all the time" | its weight down |
| "they all look the same" | give the leader `colors` |
| "it just stands there" / "it runs at me and does not cast" | [pitfalls.md](pitfalls.md) first, before you change a script |

For AC and thac0, **lower is better**. A creature with thac0 15 hits more often than one with 18.

## Ask the owner first

- Using a BG2 or Icewind Dale creature that is not in [allowed_creatures.md](../creatures/allowed_creatures.md). Only the owner adds to it.
- Putting a spell on the list that is not there, or bringing back one listed as not allowed.
- Closing a running game.
- Bringing back something in the "dropped" list in [decisions.md](decisions.md).
- Changing anything in `D:\pst-ee-forever` (one exception: [sprites_and_sound.md](sprites_and_sound.md#shadows-and-forever)).

## Never

- Write into a game folder yourself. Only `deploy.ps1` does that. `sandbox/` is the only copy you may change.
- Delete `pst_encounters\backup` in a game folder. WeiDU needs it to uninstall.
- Make up numbers, coordinates or resource names. Look them up with the tools in [areas.md](areas.md#look-before-you-change).
- Install after a failed build or a failed check.
