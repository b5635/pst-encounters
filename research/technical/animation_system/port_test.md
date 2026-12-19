# Port test results

| Status | in progress |
|---|---|
| Stage | 2 |
| Built from | sandbox runs |
| Done when | every row is filled from a real run, with a log or screenshot path |

## Setup

Kit installed 2026-12-16 by `python -I research/tools/portkit.py build` (checked with `portkit.py check`,
and the sandbox game boots with the kit installed). Test subject: one `monster_icewind` animation —
IWD:EE `E400.INI` = MGO1 goblin_axe, `0xE400 GOBLIN_AXE` (VERIFIED, iwdee:ANIMATE.IDS). The body is a
copy of PST's own THUGV1 (Hive Thug — the only THUGV1 actor in the game, AR0400 at 683,568) with the
animation id dword at CRE offset 0x28 changed 0xF006 -> 0xE400.

Files in `sandbox\pstee\override` (nothing else changes; `portkit.py clean` removes them all):

| File | Source |
|---|---|
| E400.INI | iwdee, unchanged (`animation_type=e000`, `resref=MGO1`) |
| MGO1*.BAM (24) | iwdee: 12 actions, plain and E variants |
| gobaxe*.WAV, bf_lg0*.WAV (17) | iwdee: every sound E400.INI references |
| ANIMATE.IDS | PST's list plus one line: `0xE400 GOBLIN_AXE` |
| THUGV1.CRE | PST thug, animation id patched to 0xE400 |

Side result while gathering (VERIFIED): BG2:EE's E400.INI differs from IWD:EE's by one byte
(`move_scale` 8 vs 7) — part of the answer to Q10: the copies are not identical.

## How to run it (owner)

1. Close any running game. Start the sandbox: `D:\pst-encounters\sandbox\pstee\Torment.exe`
   (its saves go to `Documents\PST Encounters Sandbox`, never to your own folder).
2. Load a Hive save or start a new game, go to the Smoldering Corpse bar (AR0400) and find the
   Hive Thug standing near the north-east tables (683,568).
3. Watch and note, in the table below: does the game load, does a goblin body appear, does it stand,
   walk, attack, get hit, die, cast a shadow, use the right palette, make goblin sounds, react to
   being selected. Also check the party's spell sequences on it if you give it a spell later (2.3).
4. Screenshot anything odd into `.cache\` and tell the session what you saw.

## Results table

_animation, class, stand, walk, attack, hit, die, shadow, palette, sound, selection_

## With the Forever mod on

_To fill._

## PST spells on a ported monster, and item effects

_To fill._

## PST body as a caster

_To fill._

## Save and load

_To fill._

## Verdict

_go, go with limits, no-go_

## Results 2026-12-17 (automated sandbox runs)

Run without the owner, through PST:EE Forever's dev autoload (`research/tools/mapgen/sbrun.py`: loads a save in the
sandbox, runs a Lua test, reads `pst_forever/logs/pst_forever.log`, screenshots by `PSTF_SHOT_DIR`). Save: Forever's test
save `000000202-PSTF-Load-Light` (AR0200), copied into the sandbox user folder. Test scripts in `E:/pst-mapgen/tests/`.

| Sprite | Source | Result | Evidence |
|---|---|---|---|
| Goblin axe MGO1 `0xE400` (kit above) | iwdee | draws, stands, walks | `port_row.lua`, shot_004 (2026-12-17 10:55) |
| Golem Clay MGLC `0x7F07` | bg2ee | draws, stands | same run |
| Otyugh MOTY `0x7F08` | bg2ee | draws, stands; fights in the Planescape Torment Encounters sweep | same run; `sweep.lua` AR9511 |
| Yuan-Ti MYU1 `0xED00`, Yuan-Ti Elite MYU2 `0xED10` | bg2ee | draw, fight | same run; `sweep.lua` AR9513 |
| Imp MIMP `0x7F03` | bg2ee | **invisible**: selection circle and hostile marker, no sprite | `port_imp.lua` shot_004 |

Q1 answer: yes, BG2/IWD creature sprites run in PST:EE with the INI + BAMs + ANIMATE.IDS line + a CRE whose 0x28 is the
id (VERIFIED for 5 sprites; types 7000 and e000). The imp is the exception and is not understood yet (same INI layout
and BAMC format as the otyugh, which works).

Engine behaviour found on the way (VERIFIED in the same runs):
- `LeaveAreaLUAPanic` (direct or by ActionOverride on Player1) does not move the party in PST:EE; `TeleportParty`
  does, as PST's own cutscenes use it (0110CUT4 and others).
- `StorePartyLocations()` in BALDUR.BCS and `RestorePartyLocations()` in a region script return the party to the spot.
- Region scripts fire on `HarmlessEntered([PC])`; PST's regions use it (0400ABSH, 0200PRT1), not `Entered`.
- `SetGlobalTimer(...,3)` did not expire within 10 s of game time; a per-pass counter works instead.
- `NumCreatureGT([ENEMY],0)` from a region script sees whether hostiles are still alive.
- `Kill("NAME")` kills only the first creature with that script name.
