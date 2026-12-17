# Weeping Stone Catacombs, Dead Nations, Warrens of Thought, Drowned Nations

| Status | done |
|---|---|
| Stage | 3d |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR1400_…_AR1800.txt` (regenerate with `tools/area_dump.py`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR1400 | Weeping Stone Catacombs | 4032x3392 | 2 | 28 | ARE BCS | add_neutral |
| AR1401 | Weeping Stone Catacombs, Shattered Crypt | 1472x1472 | 0 | 10 |  | leave_alone |
| AR1402 | Weeping Stone Catacombs, Mosaic Crypt | 1344x1344 | 0 | 0 |  | add |
| AR1403 | Weeping Stone Catacombs, Dismembered Crypt (the one w/spike traps) | 1664x2368 | 0 | 0 |  | add |
| AR1404 | Weeping Stone Catacombs, Dismembered Crypt, Underchamber | 1664x1536 | 3 | 0 |  | add_neutral |
| AR1405 | Weeping Stone Catacombs, Crypt of the Embraced | 1408x2176 | 0 | 0 |  | add_neutral |
| AR1500 | Dead Nations | 4352x3840 | 44 | 69 |  | leave_alone |
| AR1501 | Dead Nations, Throne Room of the Silent King | 2432x2176 | 0 | 4 |  | leave_alone |
| AR1600 | Warrens of Thought | 5120x3840 | 6 | 129 |  | leave_alone |
| AR1601 | Warrens of Thought, Many-as-One's chamber | 2112x1984 | 1 | 14 |  | leave_alone |
| AR1700 | Drowned Nations | 4672x3840 | 23 | 6 |  | add_neutral |
| AR1800 | Weeping Stone Catacombs, Nameless One's Tomb | 3648x3520 | 0 | 0 |  | leave_alone |

## The region in short

Four linked underworlds below the Hive. AR1400 (Weeping Stone Catacombs) is the hub with eight doors: the Buried
Village (AR0109), the five crypts (AR1401-1405), Dead Nations (AR1500), Warrens of Thought (AR1600) and the
Handsmarket side (AR0508). AR1500 (Dead Nations) is the skeleton city with the Silent King's throne room (AR1501)
behind it; AR1600 (Warrens of Thought) is the rat-warrens with Many-as-One's chamber (AR1601); AR1700 (Drowned
Nations) is the water-logged plane with the Nameless One's Tomb (AR1800) beyond it (VERIFIED: ARE entrances and
travel regions). The player comes here for the catacomb varg hunts, the Dead Nations freedom plot, the rat war and
the tomb traps. Lore: what each nation was in life — UNKNOWN until stage 7 reads `cage` and `eternal`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `1400_Area_A` … `_G` | AR1400 BCS | seven area-state flags (VERIFIED; meaning UNKNOWN) |
| `GLOBALFrom_1400`, `GLOBALFrom_1700` | AR1400/AR1700 BCS | gate the ghoul/skel INI spawns in AR1400 (VERIFIED) |
| `GLOBALGate_Guard`, `GLOBALMAO_Warn`, `GLOBALRevenge_V`, `GLOBALSignal_Freedom` | AR1400 BCS | gate and faction states (VERIFIED) |
| `GLOBALHC_Varg`, `GLOBALHC_Varg_Killed` | read by AR1401 INI | the Shattered Crypt varg hunt (VERIFIED) |
| `GLOBALDN_Prisoner`, `GLOBALDead_Nation_Freedom`, `GLOBALDead_Nation_Good`, `GLOBALDead_Nation_Law`, `GLOBALKill_Soego`, `GLOBALSoego_Exposed`, `GLOBALDN_Maze_Walk`, `GLOBALSoego_Speak`, `GLOBALDN_Book_Warn` | AR1500 side (Q16 script 1500INIT) | the Dead Nations plot (VERIFIED via Q16) |
| `GLOBALHargrimm_Rats`, `GLOBALSpawn_Soego`, `GLOBALRespawn_1500` | AR1500 INI specs | Soego and the rat packs (VERIFIED) |
| `GLOBALTeam_1_Leader` … `Team_7_Leader`, `1600_Guards_Spawn` | AR1600 INI specs + BCS | the wererat team fights (VERIFIED) |
| `1601_Many_A/B/C_Respawn`, `1601_Many_A/B/C_Talker`, `1601_Respawn`, `MAO_Yielded` | AR1600/AR1601 BCS | the Many-as-One collective state (VERIFIED) |
| `Silent_King`, `Throne_Movie`, `Took_Throne` | AR1501 BCS | the throne scene (VERIFIED) |
| `GLOBALNo_Cube_Here` | AR1800 BCS (also AR0105) | the tomb is where the Modron cube is not (VERIFIED) |

## Areas

## AR1400 Weeping Stone Catacombs

| Field | Value |
|---|---|
| Files | ARE AR1400, WED AR1400, BCS AR1400; **changed in live install (ARE, BCS)** |
| Size, exits | 4032x3392; ↔ AR0109, AR1401, AR1402, AR1403, AR1405, AR1500, AR1600, AR0508 (8 entrances) |
| Script and variables | sets the seven Area_ flags, Portal, Gate_Guard, MAO_Warn, Revenge_V, Signal_Freedom, From_1400/From_1700; creates Varg x14 |
| Verdict | add_neutral — hub corridor with churning vermin spawns; the two wererats and the Glyve region are protected |

**Who is here now.** 2 ARE actors + 28 INI sections; 14 script-created (Varg).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | WERERAT, WERERAT2 (Wererat) | 2 | (2510,800), (2560,832) | UNKNOWN | scripts 1400WRAT1/2 |
| INI | Rat x13 + spelrat | 14 | INI points | UNKNOWN | populate, int=75, on GLOBAL::Respawn_1400 |
| INI | Ghoul x2 | 2 | (2144,2272), (2842,2000) | UNKNOWN | populate |
| INI | Varg x6 + 2 orphans | 8 | INI points | UNKNOWN | populate; orphans on no global |
| INI | Zombie x4 | 4 | (2112,2295), (2864,2000) | UNKNOWN | populate |
| script | Varg x14 | 14 | BCS CreateCreature on From_1400/From_1700 | UNKNOWN | arrival wave |

**Existing fights.** The TEAM_1/TEAM_2 varg packs in AR1401 and the arrival waves here (INFERRED from spawn groups).
**Space.** 4 regions, 2684/3339 cells; biggest px 0,0-4032,3392; pockets px 1088,2816-1408,3136 (17), 3712,3200-3840,3328 (3), 1600,2304-1728,2432 (2).
**Do not disturb.** The two wererats, the Glyve region, the 57 trigger regions, the 14 containers.
**Ideas.** Vermin-scale only: a stray rat or a single spelrat in the three pockets — the INI already reseeds rats
here on Respawn_1400, so vermin read as native; keep clear of the wererat corner and the arrival paths.
**Unknown.** What Area_A…G gate; what the Glyve region is; what the live install changed.

## AR1401 Shattered Crypt

| Field | Value |
|---|---|
| Files | ARE AR1401, WED AR1401, no area script in the index |
| Size, exits | 1472x1472; ↔ AR1400 |
| Script and variables | none of its own; INI reads GLOBAL::HC_Varg |
| Verdict | leave_alone — the varg hunt: ten vargs spawn on HC_Varg and one on its kill |

**Who is here now.** Nobody placed; 10 INI sections (events/check, int=15).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | varg1-10 (Varg) | 10 | (592,688), (427,760), (503,841), (547,1100), (877,631), (1112,1063), (952,322), (720,233) | UNKNOWN | on GLOBAL::HC_Varg; varg10 on HC_Varg_Killed |

**Existing fights.** The whole room is the varg encounter (VERIFIED: ten spawn sections on one global).
**Space.** 1 region, 453/529 cells, px 0,0-1472,1472.
**Do not disturb.** The HC_Varg pair of globals; the 1 container and 3 items. **Ideas.** None.
**Unknown.** Who sets HC_Varg (no area script in the index — Q28).

## AR1402 Mosaic Crypt

| Field | Value |
|---|---|
| Files | ARE AR1402, WED AR1402, no area script |
| Size, exits | 1344x1344; ↔ AR1400 |
| Script and variables | none |
| Verdict | add — empty crypt with three detectable trap regions; free space for a quiet encounter |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None; the Center/Upper/Lower_Trap regions are hazards, not creatures.
**Space.** 1 region, 345/441 cells, px 0,0-1344,1344.
**Do not disturb.** The three trap regions; the 1 container and 3 items.
**Ideas.** A single tomb-robber or one undead watcher placed clear of the trap cells — the room is empty and the
traps already punish careless walking, so anything added must be avoidable.
**Unknown.** What springs the three traps.

## AR1403 Dismembered Crypt

| Field | Value |
|---|---|
| Files | ARE AR1403, WED AR1403, no area script |
| Size, exits | 1664x2368; ↔ AR1400 |
| Script and variables | none |
| Verdict | add — empty spike-trap crypt; same rules as AR1402 |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None; five trap regions (TrapA-D `reset_trap, detectable` + 1 more).
**Space.** 1 region, 913/962 cells, px 0,0-1664,2368.
**Do not disturb.** The trap regions; the 1 container and 4 items.
**Ideas.** Vermin or a single grave-robber in a corner clear of TrapA-D; the room is the emptiest of the batch.
**Unknown.** Trap triggers.

## AR1404 Dismembered Crypt, Underchamber

| Field | Value |
|---|---|
| Files | ARE AR1404, WED AR1404, BCS AR1404 (visited/current only) |
| Size, exits | 1664x1536; ↔ AR1403 |
| Script and variables | visited/current only |
| Verdict | add_neutral — small chamber with a cranium-rat pack already in it |

**Who is here now.** 3 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | RAT (Cranium Rat) x3 | 3 | (402,458), (575,394), (1152,1408) | UNKNOWN | no scripts |

**Existing fights.** None scripted; the rats are ambient combat (INFERRED).
**Space.** 1 region, 568/624 cells, px 0,0-1664,1536.
**Do not disturb.** The 5 containers and 6 items.
**Ideas.** Nothing added here — three cranium rats already own the room; a second pack would only overlap.
**Unknown.** —

## AR1405 Crypt of the Embraced

| Field | Value |
|---|---|
| Files | ARE AR1405, WED AR1405, no area script |
| Size, exits | 1408x2176; ↔ AR1400 |
| Script and variables | none |
| Verdict | add_neutral — empty crypt with 13 trigger regions and 1 door; quiet additions only |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 2 regions, 697/748 cells; biggest px 0,0-1408,2176; pocket px 128,1792-320,1984 (40 cells).
**Do not disturb.** The 13 Trigger Point regions and the 1 door; the 2 containers and 4 items.
**Ideas.** One quiet inhabitant (a single undead or a burrower) in the 40-cell pocket, away from the trigger line.
**Unknown.** What the 13 trigger regions gate.

## AR1500 Dead Nations

| Field | Value |
|---|---|
| Files | ARE AR1500, WED AR1500, area script 1500INIT (Q16: spawns DN_MERCH, DN_SKEL1-8, DOUBTFUL/PUZZLED/RIDDLING) |
| Size, exits | 4352x3840; ↔ AR1400, AR1501 (DN_Portal), AR1700 |
| Script and variables | 1500INIT plus the Dead Nations plot globals (Q16); INI specs read From_1400/From_1700/Respawn_1500/Spawn_Soego/Hargrimm_Rats |
| Verdict | leave_alone — the skeleton city: 44 placed actors with dialogs, a merchant, Soego, and six spawn families |

**Who is here now.** 44 ARE actors + 69 INI sections; 0 script-created in the packet (1500INIT's creations are listed under Q16).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | DN_SKEL1-8 + clones (Skeleton) | 20 | city squares | UNKNOWN | dialogs DSKELCIT; scripts 1500SG/1500SK1-9/A-D |
| ARE | DOUBTFUL, PUZZLED, RIDDLING, DN_MERCH (named skeletons) | 4 | (1276-2346, 1895-2903) | UNKNOWN | dialogs DDOUBT/DPUZSKEL/DRIDSKEL/DDNMERCH |
| ARE | STALEMA (Stale Mary) | 1 | (568,2840) | UNKNOWN | script 1500MARY |
| ARE | DN_ZOMM1-6 (Zombie) | 12 | (541-2478, 1411-2891) | UNKNOWN | dialogs DZOMCITM/F; scripts 1500ZOM1-6/A-F |
| ARE | GHOUL1-5 (Ghoul) | 5 | (870-2150, 1525-1902) | UNKNOWN | dialogs DGHOCIT/DGHOBIT; scripts 1500GHUL1-4/A |
| ARE | SOEGO2 (Soego), ROYALGD x2, NONAMEZ, ACASTE (Acaste) | 5 | city | UNKNOWN | scripts 1500SOEG2, 1500ROYAL1/2, 1500NONAME |
| INI | ghoul/skel/zom spawns x69 | 69 | INI points | UNKNOWN | on From_1400/From_1700/Respawn_1500/Spawn_Soego/Hargrimm_Rats |

**Existing fights.** The ghoul and skeleton spawn families plus the nameless zombie (VERIFIED: spawn groups).
**Space.** 5 regions, 3343/4080 cells; biggest px 0,0-4352,3840; pockets px 2624,2176-3200,2560 (215), 1216,0-1792,320 (19), 2560,1984-3200,2176 (18).
**Do not disturb.** Every named skeleton and the merchant; Soego; Acaste; the DN_Portal and its Dialog Trigger; the 14 containers and 31 items.
**Ideas.** None — the city is a scripted plot zone with dialogs on every resident.
**Unknown.** What 1500INIT's full block list is (only the Q16 summary is on record).

## AR1501 Throne Room of the Silent King

| Field | Value |
|---|---|
| Files | ARE AR1501, WED AR1501, BCS AR1501 |
| Size, exits | 2432x2176; ↔ AR1500 (DN_Portal) |
| Script and variables | sets Silent_King, Throne_Movie, Took_Throne, Throne_Walkthrough, Current_Area; reads Good/Law/Soego/Signal_Freedom |
| Verdict | leave_alone — the throne movie and the Silent King beat |

**Who is here now.** Nobody placed; 4 INI sections (RoyalGd x4, on Silent_King_2).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | RoyalGd (Royal Guard) x4 | 4 | (1507,1841), (1653,1842), (1090,1523), (1220,1523) | UNKNOWN | on GLOBAL::Silent_King_2 |

**Existing fights.** None placed; the guards are the throne's escort (INFERRED).
**Space.** 2 regions, 1106/1292 cells; biggest px 0,0-2432,2176; pocket px 1792,1920-2048,2112 (38 cells).
**Do not disturb.** The throne regions (Pew 01-10, Brazier, Lid, Archway), Silent_King and Throne_Movie globals.
**Ideas.** None. **Unknown.** What Silent_King_2 is set by (not in this batch's BCSes — Q28).

## AR1600 Warrens of Thought

| Field | Value |
|---|---|
| Files | ARE AR1600, WED AR1600, BCS AR1600 |
| Size, exits | 5120x3840; ↔ AR1400, AR1601, AR1700 |
| Script and variables | creates Mantuok; sets PC_Enemy, WOT_Rats, 1600_Guards_Spawn; reads Team_2..7_Leader, ManyA/B/C_Respawn |
| Verdict | leave_alone — the rat war: 129 INI sections of wererat teams and rat swarms on six leader globals |

**Who is here now.** 6 ARE actors + 129 INI sections; 1 script-created (Mantuok).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SPELRAT (Spell Rats) x6 | 6 | (1205-2929, 2752-3217) | UNKNOWN | scripts 1600T2WK-7WK (one per team) |
| INI | wererat1-26 (Wererat) in groups wererats, 0403SENT, team_4, team_2, team_6, team_5, team_3, team_7 | 40 | INI points | UNKNOWN | populate or events/int=50 on GLOBAL::Team_N_Leader |
| INI | Rat x84 (team_1..7_rat_1..15, team_1 orphan x15) | 99 | two points per team | UNKNOWN | events/int=50 on Team_N_Leader; orphans on no global |
| INI | wrat08/wrat09 (Wererat) | 2 | (2528,2161), (2612,2065) | UNKNOWN | on 1600_Guards_Spawn; dialogs DShad/DRaimon |
| script | Mantuok | 1 | BCS CreateCreature | UNKNOWN | Mantle-Devata scene |

**Existing fights.** Seven wererat teams, each with a Spell Rat leader script and 15 rat summons on its leader
global (VERIFIED: INI groups and specs).
**Space.** 7 regions, 3883/4800 cells; biggest px 0,0-5120,3840; pockets px 1216,960-1728,1280 (50), 3072,0-3520,768 (197), 2944,2688-3392,3008 (28).
**Do not disturb.** Mantuok, the two guard wererats and their dialogs, the team globals, the 9 trigger regions.
**Ideas.** None — every empty corner here is reserved for a team's rat swarm.
**Unknown.** What PC_Enemy and WOT_Rats change; who sets Team_1_Leader.

## AR1601 Many-as-One's chamber

| Field | Value |
|---|---|
| Files | ARE AR1601, WED AR1601, BCS AR1601 |
| Size, exits | 2112x1984; ↔ AR1600 |
| Script and variables | sets ManyA/B/C_Respawn, ManyA/B/C_Talker, 1601_Respawn, MAO_Yielded; reads Collective_Status, ManyA/B/C_Yielded |
| Verdict | leave_alone — the Many-as-One collective: three yieldable bodies and a respawn web |

**Who is here now.** 1 ARE actor + 14 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MANYA (Many-As-One) | 1 | (923,1115) | UNKNOWN | dialog DMAINYS1; script 1601MANY |
| INI | Mantuok | 1 | (1472,1664) | UNKNOWN | populate |
| INI | Rat x5 | 5 | (1383,1358) | UNKNOWN | populate, on no global |
| INI | ManyA/B/C x4 each | 12 | (867-968,1097-1126) | UNKNOWN | on 1601_Many_X_Respawn globals |

**Existing fights.** The collective's three bodies are the fight (INFERRED from the yield/respawn globals).
**Space.** 1 region, 972/1023 cells, px 0,0-2112,1984.
**Do not disturb.** Many-As-One, Mantuok, the yield/respawn globals, the 10 containers and 23 items.
**Ideas.** None. **Unknown.** What Collective_Status tracks.

## AR1700 Drowned Nations

| Field | Value |
|---|---|
| Files | ARE AR1700, WED AR1700, BCS AR1700 |
| Size, exits | 4672x3840; ↔ AR1500, AR1600, AR1800 |
| Script and variables | sets From_1700, Signal_Freedom, Revenge_V; creates Varg x26 and GhoulM01-04; reads 1400_Area_A/B |
| Verdict | add_neutral — water plane with ghoul and vargouille country; additions stay neutral and clear of the dialog ghouls |

**Who is here now.** 23 ARE actors + 6 INI sections; 30 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | TROCO (Trocopotaca) x9 | 9 | (435-2935, 337-1560) | UNKNOWN | scripts 1700TROG1-9 |
| ARE | GHOUL x8 | 8 | (472-1769, 607-3466) | UNKNOWN | dialogs DDRNGHGD/DDRTRGH1/2; scripts 1700GHUL1-8 |
| ARE | VARG (Vargouille) x6 | 6 | (1354-2602, 879-3352) | UNKNOWN | scripts 1700VARG1-6 |
| ARE | WTROPO (Wounded Troglodyte) | 1 | (1316,3411) | UNKNOWN | scripts 1700WTRO2/1700WTRO1 |
| INI | Ghoul x6 (populate, int=75) | 6 | (1817-2043, 2160-2385) | UNKNOWN | dialogs DDrnGhGd/DrnCp; scripts 1700DGHUL/CP |
| script | Varg x26, GhoulM01-04 | 30 | BCS CreateCreature on From_1700/Revenge_V | UNKNOWN | arrival waves |

**Existing fights.** The vargouille pack and the arrival waves (VERIFIED: ARE positions and BCS creations).
**Space.** 9 regions, 3601/4380 cells; biggest px 0,0-4672,3840; pockets px 3456,3264-3776,3648 (68), 0,2624-192,2816 (6), 4480,2176-4672,2432 (5).
**Do not disturb.** The eight dialog ghouls, the wounded troglodyte, the 15 containers and 15 items.
**Ideas.** Neutral waterborne life or a single lost diver in the three pockets — the plane already carries troglo-
potacas and ghouls as residents; anything added must not join the vargouille pack.
**Unknown.** What Revenge_V arms; who DDRNGHGD belongs to.

## AR1800 Nameless One's Tomb

| Field | Value |
|---|---|
| Files | ARE AR1800, WED AR1800, BCS AR1800 |
| Size, exits | 3648x3520; ↔ AR1700 |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | leave_alone — the endgame trap gauntlet: 23 trap regions plus the Central Coffin scene |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None; the portcullis and spike traps are the hazards (VERIFIED: Trap/Port regions with `reset_trap`).
**Space.** 6 regions, 2660/3135 cells; biggest px 0,0-3648,3520; pockets px 1920,3136-2048,3328 (4), 1344,1920-1472,1984 (2).
**Do not disturb.** Everything: 23 trap regions, Port1-10 reset traps, Central Coffin, the 12 containers and 18 items.
**Ideas.** None.
**Unknown.** —

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q28 | Who sets `GLOBALHC_Varg`, `GLOBALSilent_King_2` and `GLOBALTeam_1_Leader`? Not in any area BCS of this batch | 4 |
| Q29 | AR1400's `1400_Area_A`…`_G`: what do the seven flags gate? | 4 |
| Q30 | AR1500's 1500INIT full block list (only the Q16 summary is on record) | 4 |