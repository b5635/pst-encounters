# Area states

| Status | in progress |
|---|---|
| Stage | 4.2 |
| Built from | INI, BCS (stage 1 indexes) via two new tools: [story_globals.py](../../tools/story_globals.py) → `planescape/scripts/story_globals.csv` (1,818 globals: who sets/reads each, script + dlg views merged) and [area_states.py](../../tools/area_states.py) → `planescape/story_state/area_states.csv` (175 state areas × their globals × setter scripts × created creatures); plus the story-globals tables in the 11 stage-3 area docs |
| Done when | each area with more than one state lists its variable and who is there in each state |

**Method and limits.** A "state area" is any area that owns AR-prefixed globals, runs a script
that sets or reads a story global, or is referenced by an area-scoped dialog global. `area_states.csv`
lists every such area × global with its setter scripts, reader scripts, involved dialogs and the
creatures those scripts create. What the index does NOT carry: the exact global VALUE that gates
each spawn — those conditions live in the BCS bodies (`.cache/area_packets/ARxxxx.txt`, regenerate
with `area_dump.py`). "Who is there in each state" below is therefore given per system (the
documented cases) and per area via the `creates` column + the area docs' ARE/INI tables; the
long tail of single-scene areas keeps its pointers.

## Respawn variables

| Variable | Who sets / resets it | What respawns | Source |
|---|---|---|---|
| `GLOBALRespawn_0600` / `_0601` / `_0603` / `_0605` / `_0609` | area BCSes / INI specs | the ward's and festhall's respawns: sensates ×17 (AR0600), customers ×22 (AR0603), sensates ×33 (AR0603 lecture rows), Brothel/Curiosity Shoppe crowds | [clerks_ward_and_mazes.md](../areas/clerks_ward_and_mazes.md):53, 84, 109, 150 |
| `AR06000600_Rail_1…_8`, `Rail_Break_1`, `0600_Dilg` | AR0600 BCS (Clerk's Ward) | the rail/gate machine: Dilignc, HBDYGrd, CWRush ×6 per gate, gated creations | clerks_ward_and_mazes.md:71, 85 |
| `GLOBALCall_MK`, `GLOBALSpawn_Shadows` | AR0600 BCS | Mercykiller call and shadow spawns | clerks_ward_and_mazes.md:52 |
| `Respawn_1400`, `From_1400`, `From_1700`, `Respawn_1500` | AR1400/AR1500/AR1700 INI specs + area scripts | rats ×13 + spelrat (AR1400, int=75); ghoul/skel/zom spawns ×69 (Dead Nations) | [catacombs_and_nations.md](../areas/catacombs_and_nations.md):72, 208 |
| `GLOBALHargrimm_Rats`, `GLOBALSpawn_Soego`, `GLOBALRespawn_1500` | AR1500 INI specs | Soego and the rat swarm | catacombs_and_nations.md:50 |
| `1601_Many_A/B/C_Respawn`, `1601_Respawn`, `MAO_Yielded` | AR1600/AR1601 BCS | the Many-as-One: three yieldable bodies (ManyA/B/C ×4 each) and a respawn web | catacombs_and_nations.md:52, 268, 278 |
| `Curst_Murder`, `Curst_Force_Spawn` | the 30 `0900*` Curst/Carceri scripts | Curst sliding into Carceri (see below) | story_globals.csv (new in stage 4) |
| `AR1500Undead_Alert` | 51 scripts: `1500ACAS`, `1500DOOR`, `1500GARD`, `1500GHUL`, `1500GUL1…GUL9`, `1500GULA`, `1500HARG`… (Dead Nations area + ghul family) | the undead alert network (see Mortuary alert below) | story_globals.csv (new in stage 4) |
| `Alarm2`, `Alarm2_Timer` | `0500GGRD`, `0502GENA`, `0502GFCL`, `0502GUAA`, `0503BEDI`, `0503GGRD`, `0503KELD`, `0503ROS`… | Lower Ward alarm (AR0500/0502/0503/0511): guards react, timer resets | area_states.csv (new in stage 4) |
| `No_Cube_Here` | area scripts `AR0105`, `AR0501`, `AR0701…AR0708`, `AR0800`… | scene flag on the cube; the touching scripts also create scene cast (BoxDmn2, CrstGrd, Jasilya, Wernet) — the `creates` column is a script-level union, not a causal claim | area_states.csv (new in stage 4) |

## States per area

Full machine table: [area_states.csv](area_states.csv) (175 state areas). Counts from
`area_states.py`; area names from `area_index.csv`. Top 25 by distinct state globals:

| Area | Name | State globals | Notes |
|---|---|---|---|
| AR1500 | Dead Nations | 53 | Undead_Alert network + Respawn_1500/From_* (doc: catacombs_and_nations.md) |
| AR0600 | Clerk's Ward | 45 | Rail machine, Call_MK, Spawn_Shadows, Respawn_0600 (doc: clerks_ward_and_mazes.md) |
| AR0400 | Hive, Smoldering Corpse Area | 40 | |
| AR0500 | Lower Ward | 39 | Alarm2 system |
| AR0610 | Ravel's Maze | 35 | |
| AR0502 | Godsmen Foundry, Worker Area | 31 | Alarm2 setters live here |
| AR0605 | Brothel of Slating Intellectual Lusts | 30 | Respawn_0605 |
| AR0609 | Curiosity Shoppe | 30 | Respawn_0609 |
| AR0301 | Alley of Dangerous Angles | 29 | |
| AR0900 | Carceri | 28 | Curst_Murder/Curst_Force_Spawn setters |
| AR0100 | Hive, area leading to Ragpicker's Square | 25 | |
| AR0101 | Ragpicker's Square | 23 | |
| AR0200 | Hive, Mortuary Area | 23 | |
| AR0603 | Civic Festhall, Public Sensorium | 23 | Respawn_0603 |
| AR1101 | Outlands, Fhjull's Home | 22 | ten-fiend assault cutscene (outlands_and_baator.md) |
| AR0608 | Clerk's Ward, Art Store | 21 | |
| AR1400 | Weeping Stone Catacombs | 21 | Respawn_1400 |
| AR1700 | Drowned Nations | 21 | From_1700 |
| AR0202 | Mortuary, 2nd floor | 20 | |
| AR0300 | Hive, Marketplace | 20 | |
| AR1600 | Warrens of Thought | 20 | Mantuok, 1600_Guards_Spawn (doc: catacombs_and_nations.md) |
| AR0402 | Smoldering Corpse Bar | 19 | |
| AR0508 | Lothar's Home, Skull Room | 18 | |
| AR0901 | Carceri, Curst Administration | 18 | |
| AR1601 | Warrens, Many-as-One's chamber | 18 | yield/respawn web (doc: catacombs_and_nations.md) |

## The Curst to Carceri change

`Curst_Murder` is set by the 30 `0900*` scripts and read by 31; `Curst_Force_Spawn` is set by the
same 30 and read by NO indexed script — its readers are ARE/INI sections or BCS the index did not
capture (UNKNOWN — check the AR0900/0901 BCS packets). The 3g doc covers the Carceri areas
(AR0900-0904, AR3015/3016: [curst_and_carceri.md](../areas/curst_and_carceri.md):27-34)
but does not name these two globals — they are new from the stage-4 aggregation.

**Mechanism VERIFIED 2026-12-16** (conditions.py → [global_values.csv](../scripts/global_values.csv);
source scripts 0900AGRL, 0900BRBG and siblings): `Curst_Murder` is an `IncrementGlobal(…,1)`
counter (one increment per murder), tested `GlobalGT(…,14)` / `GlobalLT(…,15)`; when the count
passes 14 the scripts `SetGlobal("Curst_Force_Spawn",1)` — **15 murders force the spawn**. INFERRED
from the names + PLAN.md's phrasing: the forced spawn is the Curst-slides-into-Carceri invasion.
`Curst_Force_Spawn` itself is write-only across all BCS and DLG text (no test anywhere in either
cache) — its consumer is therefore almost certainly an ARE/INI GLOBAL-scope spawn condition
(the INI `GLOBAL` trigger type seen in the area packets), which neither cache covers. The slide's
area effects: UNKNOWN until the ARE pass. A related counter also surfaced: `AR0900Curst_Slavers`
(tested `=1…=19`).

## Mortuary alert

`AR1500Undead_Alert` is set by 51 scripts and read by 52 (story_globals.csv): the Dead Nations
area scripts (`1500ACAS`, `1500DOOR`, `1500GARD`, `1500HARG`…) and the whole `1500GUL*` ghul
family. The catacombs doc flagged "1500INIT plus the Dead Nations plot globals (Q16)"
([catacombs_and_nations.md](../areas/catacombs_and_nations.md):195); the GUL family is
the alert network behind that flag. **Trigger VERIFIED 2026-12-16** (conditions.py; source 1500GUL1 and siblings): the alert is a
binary flag — ghul-family scripts `SetGlobal("AR1500Undead_Alert",1)` on `AttackedBy(...)`, and
test `Global("AR1500Undead_Alert",1)` / existence checks to go hostile; a companion
`Ghoul_Attack` flag (`=1`, SET1) marks active attacks. So: being attacked in Dead Nations raises
the binary alert, and alerted scripts turn hostile. The ghoul/skeleton/zombie spawns ×69 run on
`From_1400/From_1700/Respawn_1500` (catacombs_and_nations.md:208). The AR1500 INI sections do NOT
read the alert — they are gated by `Spawn_Soego` (ghoul/skel pair ×6) and `Hargrimm_Rats`
(spelrat ×6) (spawn_index.csv, VERIFIED 2026-12-16); the alert drives BCS hostility, not spawns.

Related, the Mercykiller call: `Call_MK` ("Mercykiller call", clerks_ward_and_mazes.md:52) is the
largest setter family in the whole game — 141 scripts + 17 dialogs set it, 29 scripts read it;
`MK_Counter` (28 scripts + 10 dialogs set, 11 + 3 read) travels with it, tested `<1000`/`>999`
with `SET-5`/`SET1000` resets (a capped counter). **Consumer VERIFIED 2026-12-16** (spawn_index.csv):
the AR0600 INI sections `harm_sarge` (Sarge) + `harm_guard1-4` (Patrol ×4) are gated by
`spec_var=Call_MK` — the call spawns the Mercykiller response in the Clerk's Ward. The faction-
punishment system is fully traced: kill scripts set Call_MK → INI spawns Sarge + patrols.

Also in this family, the Lower Ward alarm: `Alarm2` + `Alarm2_Timer` span AR0500/AR0502/AR0503/
AR0511, set by guard and citizen scripts (`0500GGRD`, `0502GENA`, `0503BEDI`, `0503KELD`…).
**Mechanism VERIFIED 2026-12-16** (conditions.py; source 0500GGRD): guard scripts
`SetGlobal("Alarm2",1)` and start `SetGlobalTimer("Alarm2_Timer",14400)` — a 4-hour (14,400 s)
global timer; `Alarm2` is tested `=0`/`=1`. So: a binary alarm with a timed 4-hour decay window —
the guard patrols react while the alarm stands.

## Event-triggered INI spawns (the "who is there" answer, VERIFIED 2026-12-16)

`spawn_index.csv` already carries the INI-side gating: the `spec_var` column names the global each
INI section waits on (`GLOBAL::X` = global scope; bare `X` = scope unconfirmed, Q63), and
`trig=events` marks event-triggered sections. 797 of 1,089 INI sections are globally gated. The
major systems, all from spawn_index.csv:

| System | Area | Gating global(s) | What spawns |
|---|---|---|---|
| Curst invasion | AR0900 | `Curst_Force_Spawn` (15-murder threshold); `Curst_Spawn` (timed twin) | `forced_generics`/`timed_generics`: geherl ×4 + trelon ×4 + camp…, interval 15 |
| Curst cast | AR0900 | `Spawn_Carceri_Anizius`, `Spawn_Agril_Tek` (agril+tek), `Spawn_Hermit`, `Spawn_Caretaker`, `Spawn_Berrog_Burgher` (berrog+burgher), `Spawn_Jasilya`, `Spawn_Curst_Girl`, `Spawn_Avenger`, `Spawn_Generic_Official` (not_anizius=woff2), `Curst_Execution_One/Two` (crstgrd ×4) | the named Curst cast, one section each |
| Carceri Administration | AR0901 | `Spawn_Hard/Medium/Easy_Trias`, `Spawn_Trias_Friends`, `Spawn_MTF`/`Spawn_HTF` | Trias at three difficulties + trelon/horse wave friends |
| Mercykiller call | AR0600 | `Call_MK` | `harm_sarge` (Sarge) + `harm_guard1-4` (Patrol ×4) |
| Lower Ward events | AR0500 | `Spawn_Shadows`, `Githzerai_Ambush_Spawn` (GithSol1-5), `Free_Hamrys`, `Spawn_Distraction`, `Wererat_Spawn` (wererat1-2), `Spawn_Abishai` (AbishaR1) | shadow, githzerai ambush, Hamrys, distraction, wererats, red abishai |
| Harmonium call | AR0505 | `0505_Call_Harm` (hguard ×2), `Respawn_0505` (pshop) | harmonium pair + shopper respawn |
| Ravel's Maze | AR0610 | `Spawn_Alpha/Beta/Charlie/Delta/Echo` (shadowA-E), `Shadow_Cut1` (shad1-3), `Spawn_Trigit` + `Ravel_Trigit_Spawn1/2` + `Nameless_Trigit_Spawn` (trig1-19, htrig1-2, ftrig = trigit) | the maze's five shadow packs + trigger-creatures |
| Curst cutscenes | AR0700 | `0700_Spawn_Cutscene_1` (CRSTTHG7-9), `0700_Spawn_Cutscene_2` (CRSTGRD ×4) | cutscene thugs / guards |
| Blood War | AR1001 | `Spawn_Blood_War` | lemure ×8 + abishaR ×3 + cornug1 — **composition validated by the hellbound book** (Dark of the War / War Games: baatezu assault forces = lemure/nupperibo fodder + abishai air support + cornugon officers; Walls of Carroristo assault, PDF 99/196). See [sourcebooks/hellbound.md](../../dnd/sourcebooks/hellbound.md) |
| Damsel traps | AR1000 | `Damsel_Abishai` (AbishaG1), `Cornugon_Buddy_Spawn` (AbishaB1), `Damsel_Trap` (Lemure1) | abishai / lemure trap cast |
| Fhjull assault | AR1101 | `1101_Spawn_CutScene` | Cornug + AbishaR ×3 + Lemure ×6 — the ten-fiend assault |
| Outlands packs | AR1100 | `Gronk_Pack1/2_Respawn` (gronk), `Grillig_Pack_Respawn` (grillig) | yugoloth pack respawns |
| Fortress shadows | AR1201 | `1201_Shadow_1…5` (fortshad), `Spawn_Dakkon_Shadow` (shadow3 ×7) | endgame shadows + Dak'kon's shadow battle |
| Deionarra | AR1203 | `1203_Deionarra` | DeionS (her spirit) |
| Varg outbreak | AR1401 | `HC_Varg` | varg ×10 |
| Soego's dead | AR1500 | `Spawn_Soego` (ghoulf01/ghoulm01 ×4 + dn_skel ×2), `Hargrimm_Rats` (spelrat ×6) | Soego's ghoul/skeleton pair + Hargrimm's rats |
| Warrens rat teams | AR1600 | `Team_2…7_Leader` (Rat ×15 each), `1600_guards_spawn` (wrat08/09) | the rat teams + guard wererats |
| Many-as-One | AR1601 | `1601_Respawn` (rat), `1601_Many_A/B/C_Respawn` (ManyA/B/C ×4 each) | the three yieldable bodies |
| Mortuary events | AR0103C/AR0200/AR0201/AR0208 | `Share_Spawn_2` (collect), `Respawn_0200` (dustmb/dustmb2), `Xachariah_Gutted` (xach), `0208_Trap_Spawn` (skelw1/SkelW3-5) | guard/dustman respawns, Xachariah, trap skeletons |
| Vlask | AR3006A/C/D | `Spawn_Vlask` (vlask + vthug1/2) | Vlask appears in three small dwellings |

Rails (AR0109 rail1/2, AR0500 rail1-5, AR0700/AR0701 rail1-5) carry NO spec_var — plain
repeating rails (the bracketed-spec class, Q25/Q33/Q35).

## Who is there in each state

- The `creates` column of area_states.csv lists what the state scripts create (examples:
  `0400ABSH` → Damthug1-3; `0500GILT` → Sarge + Patrol ×3; `0110CUT1` → Annah; the AR0600 BCS →
  Dilignc, HBDYGrd, CWRush crowds).
- The event-triggered INI table above is the main answer: it names the global and the creatures
  per state, for every quest-spawned cast in the game.
- The 11 area docs list who is present at rest and under which gate, per area (ARE/INI/BCS tables).
- Remaining: per-section value semantics are now known to be simple — PST uses bare `spec_var`
  gates only (the operation/value/inc keys are empty everywhere, Q63); the engine's default
  "spawn when the global is set" reading is INFERRED, not tested.

## Open questions (stage 4.2)

1. **Q51** `Curst_Force_Spawn` readers — **RESOLVED 2026-12-16**: the consumer is the AR0900 INI
   section `forced_generics` (geherl ×4 + trelon ×4 + camp…, `trig=events`,
   `spec_var=GLOBAL::Curst_Force_Spawn`), plus its timed twin `timed_generics` on `Curst_Spawn`.
   Full chain: BCS `IncrementGlobal(Curst_Murder,1)` per murder → `GlobalGT(…,14)` →
   `SetGlobal(Curst_Force_Spawn,1)` → INI spawns the invasion wave.
2. **Q52** The `creates` column is a script-level union; not a causal claim. **Partly resolved
   2026-12-16**: the event-triggered INI table above gives verified causal global→spawn links for
   every quest-spawned cast (Curst invasion, Call_MK response, maze shadows, Blood War, Fhjull
   assault, Dak'kon's shadows, Soego's dead, Many-as-One, rat teams, Trias waves, Vlask). BCS-side
   causal confirmation for the three case systems still pending.
3. **Q53** `Enemy_Dabus` (set by `0100DAB*` scripts, Hive) — write-only in BCS+DLG (conditions.py);
   check the AR0100-0109 INI sections for a `spec_var=Enemy_Dabus` gate (none found in the
   events-scan above — likely consumed elsewhere or unused; UNKNOWN).
4. **Q54** Remaining work for `done`: the long tail of ~150 single-system state areas needs its
   per-state occupancy cross-checked; the top-25 table, the three case systems and the event-spawn
   table are done.
5. **Q63** `spec_var` scope semantics — **data half answered 2026-12-16**: spawn.py now exposes
   `spec_var_op`/`spec_var_val`/`spec_var_inc`, and ALL THREE ARE EMPTY in every one of the 1,089
   sections — PST never uses the operation/value/increment keys; every gate is a bare `spec_var`
   global test (the engine's default: spawn when the named global is set/non-zero — INFERRED from
   the Respawn_XXXX pattern where scripts set the global to 1 and the section respawns). The
   `GLOBAL::` vs bare-prefix distinction remains: bare (Call_MK, 0505_Call_Harm, 0900forced) vs
   `GLOBAL::` (Curst_Force_Spawn) — scope of the bare form still unconfirmed (engine default is
   presumably global, but untested).