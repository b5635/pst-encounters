# Clerk's Ward, Civic Festhall, Ravel's Maze, Player's Maze

| Status | done |
|---|---|
| Stage | 3f |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR0600_…_AR1900.txt` (regenerate with `tools/area_dump.py`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR0600 | Clerk's Ward | 4096x3712 | 30 | 39 | BCS | add_neutral |
| AR0601 | Civic Festhall, Main Hall | 3968x2304 | 10 | 66 | BCS | leave_alone |
| AR0602 | Civic Festhall, Resting Quarters | 3584x1792 | 12 | 0 |  | leave_alone |
| AR0603 | Civic Festhall, Public Sensorium | 2496x1984 | 1 | 22 |  | add_neutral |
| AR0604 | Civic Festhall, Private Sensorium | 1536x1280 | 10 | 0 |  | leave_alone |
| AR0605 | Brothel of Slating Intellectual Lusts | 2816x2240 | 18 | 1 | ARE | leave_alone |
| AR0606 | Brothel of Slating Intellectual Lusts, Cellar | 2560x2112 | 1 | 0 |  | add_neutral |
| AR0607 | Advocate's Home | 1024x1216 | 1 | 0 |  | leave_alone |
| AR0608 | Clerk's Ward, Art Store | 1280x1408 | 5 | 0 |  | leave_alone |
| AR0609 | Curiosity Shoppe | 1024x832 | 2 | 1 |  | leave_alone |
| AR0610 | Ravel's Maze | 5120x3840 | 1 | 38 |  | leave_alone |
| AR0611 | Clerk's Ward, Tailor | 1536x1152 | 1 | 5 |  | add_neutral |
| AR0612 | ? | 1024x832 | 3 | 0 |  | leave_alone |
| AR0613 | Small Dwelling | 704x640 | 0 | 0 |  | unsure |
| AR0706 | Clerk's Ward, Linguist's Home | 960x640 | 3 | 0 |  | leave_alone |
| AR0706B | ? | 960x640 | 1 | 0 |  | leave_alone |
| AR1900 | Player's Maze | 5120x3840 | 0 | 1 | ARE | leave_alone |

## The region in short

The Clerk's Ward street (AR0600) with seventeen doors: the Civic Festhall chain (AR0601 main hall → AR0602 resting
quarters, AR0603 public and AR0604 private sensoria), the Brothel of Slating Intellectual Lusts (AR0605 → cellar
AR0606), four shops (AR0607 advocate, AR0608 art store, AR0609 curiosity shoppe, AR0611 tailor), two unnamed rooms
(AR0612, AR0613), the two doors down to the Undersigil (AR2000a/b), five doors to the AR3008B-F mazes and one to
AR0706B (Finam the Linguist). Ravel's Maze (AR0610) hangs off AR0700 and the Player's Maze (AR1900) opens onto the
Dead Nations throne room (AR1501) (VERIFIED: ARE entrances and travel regions). The player comes here for the
Festhall sensorium scenes, the brothel, Vrischika and Finam, and the two mazes. Lore: what the Festhall teaches and
what the ward's clerks do — UNKNOWN until stage 7 reads `cage`, `factol` and `law`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `AR06000600_Rail_1`…`_8`, `AR0600Rail_Break_1`, `AR0600Type_Creature` | AR0600 BCS | the ward's patrol-rail system and a creature-type switch (VERIFIED) |
| `GLOBALCall_MK`, `GLOBALSpawn_Shadows`, `GLOBALDilg`-gated creations | AR0600 BCS | Mercykiller call and shadow spawn; Dilignc + HBDYGrd + CWRush crowds created on gates (VERIFIED) |
| `GLOBALRespawn_0600/0601/0603/0605/0609` | area BCSes / INI specs | the ward's and festhall's respawn churn (VERIFIED) |
| `GLOBALSpawn_Bedai` | AR0500/AR0600 BCS; INI specs read | Bedai-Lihn's wandering (VERIFIED) |
| `AR0601Eli_Arrived`, `AR0601Lady_Arrived`, `GLOBALQui_Sai` | AR0601 BCS | Festhall arrivals; creates Thorncombe and Eli (VERIFIED) |
| `GLOBAL0602_Sleeping` | AR0602 BCS | the resting-quarters sleep scene (VERIFIED) |
| `GLOBALSpawn_Alpha`…`Echo`, `GLOBALShadow_Spawn`, `GLOBALShadow_Cut1`, `GLOBALSpawn_Trigit`, `GLOBALRavel_Trigit_Spawn1/2`, `GLOBALNameless_Trigit_Spawn`, `GLOBALTrigit_Attack`, `GLOBALDoll_Switch`, `AR0610to0610A/B_Active`, `AR0610to0700_Active`, `AR0610Trigit_Summon_Once` | AR0610 BCS | Ravel's Maze spawn machine (VERIFIED) |
| `AR0611Wandering_Patron` | AR0611 BCS; creates Patron7 | the tailor's wandering patron (VERIFIED) |
| `0612_Timer_1`, `AR0612CW_PK_Split` | AR0612 BCS reads; creates Patron2 | the PK split event (VERIFIED) |
| `GLOBALLady`, `GLOBALModron_Cube` | AR1900 BCS sets | the Player's Maze ends in the Lady/Modron beat (VERIFIED) |
| `GLOBALNo_Cube_Here` | AR0706, AR1800, AR0105, AR0501 BCS | the cube's absence markers (VERIFIED) |

## Areas

## AR0600 Clerk's Ward

| Field | Value |
|---|---|
| Files | ARE AR0600, WED AR0600, BCS AR0600 (changed in live) |
| Size, exits | 4096x3712; ↔ AR0500, AR0601, AR0605, AR0607, AR0608, AR0609, AR0611, AR0612, AR2000a/b, AR3008B-F, AR0706B (17 entrances) |
| Script and variables | sets the eight Rail globals, Rail_Break_1, Type_Creature, Call_MK, Spawn_Shadows; creates Dilignc x2, HBDYGrd x2 and repeated CWRush M/F/B crowds |
| Verdict | add_neutral — 2760-cell open ward with churn traffic; named NPCs, rails and rush crowds protected |

**Who is here now.** 30 ARE actors + 39 INI sections; 4+ script-created per gate.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BARKP (Barkeeper), merchants x5 (DGenAF), TOUTSVA/WA/WE, GITH2, GITH3 | 11 | stalls and corners | UNKNOWN | scripts 0600MER/TOUT/GITH |
| ARE | GITHZERAI x3, GITHZEL1/2 (gith) | 5 | (2529-3116, 913-2288) | UNKNOWN | scripts 0600GITH/GTZEL1/2 |
| ARE | HGUARD (Harmonium Officer) x4 | 4 | (2624-3459, 1569-2208) | UNKNOWN | dialogs DSGUARD1-4 |
| ARE | LWDWELL1/2, LWSLAVE1-3, HIVEWELL, HIVEWELM | 7 | (957-2496, 1623-1897) | UNKNOWN | scripts 0600LWD/SLAVE/HW |
| INI | citizens x8 (DGenAM), merchants x6 (DGenAF), githzerai x3, HGUARD x4 | 21 | INI points | UNKNOWN | populate int=75 |
| INI | bedai | 1 | (2361,1815) | UNKNOWN | events/int=100 on GLOBAL::Spawn_Bedai |
| INI | sensates x17 (DLecture) | 17 | INI points | UNKNOWN | on GLOBAL::Respawn_0600 |
| script | Dilignc, HBDYGrd, CWRush x6 per gate | 10+ | BCS CreateCreature | UNKNOWN | on 0600_Dilg and rail gates |

**Existing fights.** None placed; the CWRush crowds and shadow spawn are the combat-adjacent beats (INFERRED).
**Space.** 6 regions, 2965/3712 cells; biggest px 0,0-4096,3712; pockets px 2560,2816-2944,3200 (6), 2560,1472-2944,1856 (6).
**Do not disturb.** The named merchants and gith, the guards and slaves, Bedai, the rails, the rush-crowd gates; the live install's changes.
**Ideas.** Neutral street life in the two 6-cell pockets or along the ward edges — the INI already reseeds
citizens, merchants and sensates here; keep additions off the rail lines and the rush paths.
**Unknown.** What Type_Creature switches; what the eight rails patrol (same class as Q25/Q33).

## AR0601 Civic Festhall, Main Hall

| Field | Value |
|---|---|
| Files | ARE AR0601, WED AR0601, BCS AR0601 |
| Size, exits | 3968x2304; ↔ AR0600, AR0602 (two doors) |
| Script and variables | sets Eli_Arrived, Lady_Arrived, Qui_Sai; creates Thorncombe and Eli |
| Verdict | leave_alone — the Festhall: Thorncombe, Eli, Qui'Sai and 66 respawn customers/sensates |

**Who is here now.** 10 ARE actors + 66 INI sections; 2 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SAROCSSA, THORNCMB (Thorncombe), SENSD1-6 | 8 | hall | UNKNOWN | scripts 0601* |
| INI | customers x18 (DGenAM, teams 4/33/40/34/16/23/10/37) | 18 | hall floor | UNKNOWN | on GLOBAL::Respawn_0601 |
| INI | sensates x33 (DLecture, teams 28/29/45/30) | 33 | lecture rows | UNKNOWN | on GLOBAL::Respawn_0601 |
| script | Thrncmb, Eli | 2 | BCS CreateCreature on arrivals | UNKNOWN | Eli_Arrived / Lady path |

**Existing fights.** None. **Space.** 11 regions, 1689/2232 cells; biggest px 0,0-3968,1984 (992) and px 0,896-3968,2304 (442); pockets 54/46 cells.
**Do not disturb.** Thorncombe, Eli, Qui'Sai, the lecture teams; the 10 doors.
**Ideas.** None — the hall is a lecture scene with fixed teams.
**Unknown.** What Qui_Sai gates.

## AR0602 Civic Festhall, Resting Quarters

| Field | Value |
|---|---|
| Files | ARE AR0602, WED AR0602, BCS AR0602 |
| Size, exits | 3584x1792; ↔ AR0601 (two doors) |
| Script and variables | sets 0602_Sleeping |
| Verdict | leave_alone — the sleep scene: six sensates and six guests asleep or pacing |

**Who is here now.** 12 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SENSM1-3, SENSF1-2 (Sensate) | 6 | (1188-2860, 1178-1283) | UNKNOWN | scripts 0602SEN1-3 |
| ARE | SLEEPSN, CUSFE1-2, CUSMA1-2 (guests) | 6 | (997-2862, 1158-1372) | UNKNOWN | scripts 0602SLEEP/0602CUS* |

**Existing fights.** None. **Space.** 4 regions, 1231/1568 cells; biggest px 0,0-3584,1792; pockets 15/10/8 cells.
**Do not disturb.** Everyone; the Tub/Mirror/Painting/Front Desk regions. **Ideas.** None. **Unknown.** —

## AR0603 Civic Festhall, Public Sensorium

| Field | Value |
|---|---|
| Files | ARE AR0603, WED AR0603, BCS AR0603 |
| Size, exits | 2496x1984; ↔ AR0601 |
| Script and variables | sets visited/current |
| Verdict | add_neutral — lecture hall with 22 respawn customers; additions must be neutral attendees |

**Who is here now.** 1 ARE actor + 22 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | FESTSENSE (Festhall Sensor) | 1 | (1759,1447) | UNKNOWN | script 0603SENSE |
| INI | customer01 + customers x21 (DGenAM) | 22 | seat rows | UNKNOWN | on GLOBAL::Respawn_0603 |

**Existing fights.** None. **Space.** 6 regions, 938/1209 cells; biggest px 0,0-2496,1984; pockets 34/10 cells.
**Do not disturb.** The sensor and the seat rows.
**Ideas.** One extra neutral attendee on the Respawn_0603 pattern at most — the seats are fixed and the lecture is
the scene.
**Unknown.** —

## AR0604 Civic Festhall, Private Sensorium

| Field | Value |
|---|---|
| Files | ARE AR0604, WED AR0604, BCS AR0604 |
| Size, exits | 1536x1280; ↔ AR0603 |
| Script and variables | creates Psm x6 + Sensate |
| Verdict | leave_alone — the private session: seven PSMs and the sensor |

**Who is here now.** 10 ARE actors; 0 INI creature sections; 7 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SENST1, SLEEPSN, FESTSENSE | 3 | (557-883, 573-1081) | UNKNOWN | scripts 0604* |
| ARE | PSM x7 | 7 | seat rows | UNKNOWN | scripts 0604PSM1-6 |
| script | Psm x6, Sensate x1 | 7 | BCS CreateCreature | UNKNOWN | session start |

**Existing fights.** None. **Space.** 4 regions, 333/480 cells; biggest px 0,0-1536,1280; pockets 4/2 cells.
**Do not disturb.** The session. **Ideas.** None. **Unknown.** —

## AR0605 Brothel of Slating Intellectual Lusts

| Field | Value |
|---|---|
| Files | ARE AR0605, WED AR0605, BCS AR0605; **changed in live install (ARE)** |
| Size, exits | 2816x2240; ↔ AR0600, AR0606 |
| Script and variables | sets visited/current |
| Verdict | leave_alone — the brothel: Madam Odessa, nine harlots, customers |

**Who is here now.** 18 ARE actors + 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ODESSA (Madam Odessa), BARKP, SLEEPSN, CUSMA1, CUSTOM1/2, CUSFE1/2 | 8 | floor | UNKNOWN | scripts 0605* |
| ARE | HARLOT1-9 | 9 | rooms | UNKNOWN | dialogs DHarl1-3; scripts 0605HARL* |
| INI | patron1 | 1 | (2216,872) | UNKNOWN | events/int=15 on GLOBAL::Respawn_0605 |

**Existing fights.** None. **Space.** 13 regions, 998/1540 cells; biggest px 0,0-2816,2240; pockets 51/15 cells.
**Do not disturb.** Odessa, the harlots and their dialogs; the live install's changes. **Ideas.** None.
**Unknown.** —

## AR0606 Brothel of Slating Intellectual Lusts, Cellar

| Field | Value |
|---|---|
| Files | ARE AR0606, WED AR0606, BCS AR0606 |
| Size, exits | 2560x2112; ↔ AR0605 |
| Script and variables | sets visited/current |
| Verdict | add_neutral — empty cellar with 13 trigger regions and one sensor; quiet additions only |

**Who is here now.** 1 ARE actor (FESTSENSE at (1844,1651)); 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | FESTSENSE (Festhall Sensor) | 1 | (1844,1651) | UNKNOWN | no script |

**Existing fights.** None. **Space.** 2 regions, 1157/1320 cells; biggest px 0,0-2560,2112; 1-cell pocket px 2432,2048.
**Do not disturb.** The 13 Trigger Point regions; the 1 container and 12 items.
**Ideas.** A quiet cellar dweller (a single stray or a rat nest) in a corner far from the trigger line.
**Unknown.** What the trigger regions gate and why a sensor stands in a brothel cellar.

## AR0607 Advocate's Home

| Field | Value |
|---|---|
| Files | ARE AR0607, WED AR0607, BCS AR0607 |
| Size, exits | 1024x1216; ↔ AR0600 |
| Script and variables | sets visited/current |
| Verdict | leave_alone — the advocate alone with 13 trigger regions |

**Who is here now.** 1 ARE actor (ADVOCAT at (541,752)); 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ADVOCAT (Advocate) | 1 | (541,752) | UNKNOWN | no script |

**Existing fights.** None. **Space.** 1 region, 231/304 cells, px 0,0-1024,1216.
**Do not disturb.** The advocate and the trigger regions. **Ideas.** None. **Unknown.** —

## AR0608 Clerk's Ward, Art Store

| Field | Value |
|---|---|
| Files | ARE AR0608, WED AR0608, BCS AR0608 |
| Size, exits | 1280x1408; ↔ AR0600 |
| Script and variables | sets visited/current |
| Verdict | leave_alone — small shop: three merchants, a gith and a guard |

**Who is here now.** 5 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MERCH1-3 (DGenAF), GITH2, HGUARD (DSGUARD1) | 5 | shop floor | UNKNOWN | scripts 0608* |

**Existing fights.** None. **Space.** 4 regions, 299/440 cells; biggest px 0,0-1280,1408; pockets 3/2 cells.
**Do not disturb.** The merchants and guard. **Ideas.** None. **Unknown.** —

## AR0609 Curiosity Shoppe

| Field | Value |
|---|---|
| Files | ARE AR0609, WED AR0609, BCS AR0609 |
| Size, exits | 1024x832; ↔ AR0600 |
| Script and variables | sets Respawn_0609; reads Sell_Dakkon/Sell_Morte/Sell_Nordom |
| Verdict | leave_alone — Vrischika and Standish; the sell-a-companion gate reads party state |

**Who is here now.** 2 ARE actors + 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | VRSCHKA (Vrischika), STANDSH (Standish) | 2 | (600,235), (470,490) | UNKNOWN | scripts 0609* |
| INI | patron1 | 1 | (250,556) | UNKNOWN | events/int=15 on GLOBAL::Respawn_0609 |

**Existing fights.** None. **Space.** 2 regions, 149/208 cells; biggest px 0,0-1024,832; pocket px 0,576-448,832 (16 cells).
**Do not disturb.** Vrischika, Standish, the sell gates. **Ideas.** None. **Unknown.** —

## AR0610 Ravel's Maze

| Field | Value |
|---|---|
| Files | ARE AR0610, WED AR0610, BCS AR0610 |
| Size, exits | 5120x3840; ↔ AR0700, AR0610 (self-loops a/b), NE/NW/SW entries |
| Script and variables | sets the whole spawn machine: Spawn_Alpha…Echo, Shadow_Spawn, Shadow_Cut1, Spawn_Trigit, Ravel/Nameless_Trigit_Spawn, Trigit_Attack, Doll_Switch, portal-active flags |
| Verdict | leave_alone — Ravel's Maze: trigit and shadow spawn groups, 12 traps, 3 cutscene triggers |

**Who is here now.** 1 ARE actor + 38 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | RAVEL (Ravel) | 1 | (2416,1691) | UNKNOWN | script 0610RAVL |
| INI | trigit spawners: intro_tree_spawn x6 (Spawn_Trigit), 5min_tree_spawn x13 pairs (int=4500), ravel_tree_spawn x3 (Ravel/Nameless spawns) | 35 | maze points | UNKNOWN | on the Trigit/Ravel/Nameless globals; ai ea:255/128 |
| INI | shadow_spawn x11 (Alpha/Beta/Charlie/Delta/Echo) + shadow_cut1 x3 | 14 | maze points | UNKNOWN | events/int=50 and /15 on Spawn_Alpha…Echo, Shadow_Cut1 |

**Existing fights.** The trigit summon and the five shadow packs are the maze's fights (VERIFIED: INI groups).
**Space.** 1 region, 4566/4800 cells, px 0,0-5120,3840.
**Do not disturb.** Ravel, the 12 Trap regions, the 3 Cutscene Triggers, the 3 Portal Triggers, BBPlot1-3.
**Ideas.** None — every corner of the maze belongs to a spawn group or a trap.
**Unknown.** What Doll_Switch swaps.

## AR0611 Clerk's Ward, Tailor

| Field | Value |
|---|---|
| Files | ARE AR0611, WED AR0611, BCS AR0611 |
| Size, exits | 1536x1152; ↔ AR0600 |
| Script and variables | sets Wandering_Patron; creates Patron7 |
| Verdict | add_neutral — tailor with five respawn patrons; one more neutral patron fits the pattern |

**Who is here now.** 1 ARE actor + 5 INI sections; 1 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | GNCLVS (Goncalves) | 1 | (735,524) | UNKNOWN | script 0611GONC |
| INI | pat1-5 (patrons 1-6) | 5 | (431-1143, 428-593) | UNKNOWN | populate int=75; specs 0611pat1-5 |
| script | Patron7 | 1 | BCS CreateCreature on Wandering_Patron | UNKNOWN | wandering beat |

**Existing fights.** None. **Space.** 1 region, 313/432 cells, px 0,0-1536,1152.
**Do not disturb.** Goncalves, the wandering-patron gate, the 11 Trigger Point regions.
**Ideas.** At most one extra patron on the populate pattern — the shop is small and the wandering beat owns the room.
**Unknown.** —

## AR0612 ? (the PK split room)

| Field | Value |
|---|---|
| Files | ARE AR0612, WED AR0612, BCS AR0612; IESDP name "?" |
| Size, exits | 1024x832; ↔ AR0600 |
| Script and variables | reads 0612_Timer_1 and AR0612CW_PK_Split; creates Patron2 |
| Verdict | leave_alone — the PK split event: three actors and a timer-gated creation |

**Who is here now.** 3 ARE actors; 0 INI creature sections; 1 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | PK (Pestle Kilnn), PATRON2, PATRON3 (Sensate) | 3 | (486-627, 330-483) | UNKNOWN | scripts 0612PEKN/0612PAT1/2 |
| script | Patron2 | 1 | BCS CreateCreature on the split gate | UNKNOWN | AR0612CW_PK_Split |

**Existing fights.** None. **Space.** 1 region, 174/208 cells, px 0,0-1024,832.
**Do not disturb.** PK and the split gate. **Ideas.** None. **Unknown.** What the split is (name "?" hides it).

## AR0613 Small Dwelling

| Field | Value |
|---|---|
| Files | ARE AR0613, WED AR0613, no script |
| Size, exits | 704x640; **no entrances at all** |
| Script and variables | none |
| Verdict | unsure — an empty sealed room: 0 actors, 0 entrances, 0 regions, 110/110 cells free |

**Who is here now.** Nobody.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 1 region, 110/110 cells, px 0,0-704,640.
**Do not disturb.** Nothing to disturb; nothing reachable either.
**Ideas.** None until the door question is settled.
**Unknown.** How (or whether) the room is entered (Q36).

## AR0706 Clerk's Ward, Linguist's Home

| Field | Value |
|---|---|
| Files | ARE AR0706, WED AR0706 (shared with AR0706B), BCS AR0706 |
| Size, exits | 960x640; ↔ AR0701 (Curst side) |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | leave_alone — three Curst townsmen with goon dialogs; the linguist's home |

**Who is here now.** 3 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTFEM, CRSTMAL3, CRSTMAL6 (Curst Townsman) | 3 | (217-448, 262-439) | UNKNOWN | dialogs DCGOON1/3; script 0706MEN |

**Existing fights.** None. **Space.** 2 regions, 102/150 cells; biggest px 0,0-960,640; 1-cell pocket px 0,576-64,640.
**Do not disturb.** The townsmen and the four containers. **Ideas.** None. **Unknown.** —

## AR0706B ? (Finam's side of the Linguist's home)

| Field | Value |
|---|---|
| Files | ARE AR0706B, WED AR0706 (shared), no script |
| Size, exits | 960x640; ↔ AR0600 |
| Script and variables | none; Linguist's Ashes region |
| Verdict | leave_alone — Finam the Linguist and his ashes region |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | FINAM (Finam the Linguist) | 1 | (495,266) | UNKNOWN | script 0706BFIN |

**Existing fights.** None. **Space.** shares AR0706's mask: 2 regions, 102/150 cells.
**Do not disturb.** Finam, the Linguist's Ashes region, the 2 containers and 3 items. **Ideas.** None.
**Unknown.** IESDP name "?".

## AR1900 Player's Maze

| Field | Value |
|---|---|
| Files | ARE AR1900, WED AR1900, BCS AR1900; **changed in live install (ARE)** |
| Size, exits | 5120x3840; ← mazeentr; ExitPortal → AR1501 |
| Script and variables | sets visited/current/Lady/Modron_Cube; reads Lady |
| Verdict | leave_alone — the Player's Maze: ten portal regions, a shadow spawner, and the Lady/Modron exit beat |

**Who is here now.** Nobody placed; 1 INI section; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | shadow (populate, int=4500, spec=50) | 1 | four points | UNKNOWN | events/populate; ai specifics:91 |

**Existing fights.** The shadow spawner is the maze's only combat (VERIFIED: INI section).
**Space.** 1 region, 4748/4800 cells, px 0,0-5120,3840.
**Do not disturb.** portal_1-11, Trigger_Exit, ExitPortal, Trigger Point 13; the live install's changes.
**Ideas.** None — the maze is a puzzle corridor with one spawner.
**Unknown.** What the ten portal regions shuffle (the "player's maze" of the title).

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q35 | AR0600's eight Rail globals and Type_Creature: what do the rails patrol and what does the switch change? | 4 |
| Q36 | AR0613 has zero entrances in the ARE — sealed shell, or an entrance the parser missed? | 1.1/3 |
| Q37 | AR0606: why does a Festhall sensor stand in the brothel cellar, and what do the 13 trigger regions gate? | 4 |
| Q38 | AR0610's Doll_Switch: what does it swap? | 4 |