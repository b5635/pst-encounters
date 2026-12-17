# Rubikon, the modron maze

| Status | done |
|---|---|
| Stage | 3j |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR13EN_…_AR13WZ.txt` (regenerate with `tools/area_dump.py digest`);
walkable regions from `tools/map.py comp`. The 64 maze rooms were verified from the index directly (all identical);
no per-room packets were generated.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR1301-AR1364 | 64 maze rooms, 3 layouts per IESDP | 1408x1344 | 0 | 0 |  | add_neutral |
| AR13EN | Rubikon/Modron Maze, Engineering Room | 1408x1344 | 6 | 0 |  | leave_alone |
| AR13FD | Rubikon/Modron Maze, Nordom's Room | 1408x1344 | 1 | 0 |  | leave_alone |
| AR13FY | Rubikon/Modron Maze, Main Entry Point | 1408x1344 | 1 | 0 |  | leave_alone |
| AR13WZ | Rubikon/Modron Maze, Wizard's Lair | 1920x1728 | 7 | 0 |  | leave_alone |

## The region in short

Rubikon is the modron maze: 64 identical rooms (AR1301-AR1364, all 1408x1344, four entrances each, three WED
layouts — AR13G1 x22, AR13G2 x21, AR13G3 x21) plus four special rooms: AR13FY (Main Entry Point, four doors into
the maze and the way to AR1357), AR13EN (Engineering Room, six modrons and the engine-repair beat), AR13FD
(Nordom's Room, Nordom alone) and AR13WZ (Wizard's Lair, the construct boss and six high-threat constructs)
(VERIFIED: area_index, ARE entrances, travel regions). The player comes here for the Modron cube quest and Nordom.
Lore: what Rubikon is in the modron hierarchy — UNKNOWN until stage 7 reads `cage` and `eternal`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `GLOBALAR1300_Visited`, `GLOBALNo_Cube_Here` | AR1300 (shared by all rooms) and the special-room BCSes | maze visited and cube markers (VERIFIED) |
| `GLOBALBD_FixEngineRoom`, `MYAREABD_FixEngineRoom_ar13en/ar13fy` | AR13EN/AR13FY BCS | the engine-repair state and its per-room flags (VERIFIED) |
| `GLOBALCurrent_Area` | every room BCS | the maze tracks which room the party is in (VERIFIED) |

## Areas

## AR1301-AR1364 The 64 maze rooms

| Field | Value |
|---|---|
| Files | ARE AR1301…AR1364 (64), WED AR13G1/G2/G3 (3 layouts), shared script AR1300; none changed in live |
| Size, exits | 1408x1344 each; 4 entrances each (maze corridors) |
| Script and variables | AR1300 only (visited/current/No_Cube_Here; 5 blocks) |
| Verdict | add_neutral — every room is empty in the clean game; one creature per room at most, paths kept clear |

**Who is here now.** Nobody in any of the 64 rooms; 0 INI creature sections anywhere (VERIFIED: index counts,
all 64 rooms 0 actors / 0 INI).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None — the vanilla maze is empty (VERIFIED).
**Space.** per room: 1408x1344 px; the three WED layouts differ only in corridor arrangement.
**Do not disturb.** The Exit4-style door links; the AR1300 visited flag (the maze tracks party position).
**Ideas.** A single deranged or stray modron, or one construct, per room — the rooms are empty storage between
corridors, so one creature reads as a stray; never two in a room and never on a door line, or the maze puzzle
becomes a wall.
**Unknown.** Which rooms the cube quest actually uses (all 64 are walkable candidates).

## AR13EN Rubikon/Modron Maze, Engineering Room

| Field | Value |
|---|---|
| Files | ARE AR13EN, WED AR13EN, BCS AR13EN |
| Size, exits | 1408x1344; ↔ AR13FY |
| Script and variables | sets MYAREABD_FixEngineRoom_ar13en; reads BD_FixEngineRoom |
| Verdict | leave_alone — the engine room: MODENG and five MODMAZ modrons with dialogs |

**Who is here now.** 6 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MODENG (Modron, DMENGINE) | 1 | (726,726) | UNKNOWN | script 13ENGINR |
| ARE | MODMAZ (Modron, DMODRON) x5 | 5 | (381-983, 433-708) | UNKNOWN | scripts 13ENGMOD/ENMMOD/MOD3/4/5 |

**Existing fights.** None. **Space.** 1 region, 399/462 cells, px 0,0-1408,1344.
**Do not disturb.** The engine modrons and their dialogs; the BD_FixEngineRoom state.
**Ideas.** None. **Unknown.** —

## AR13FD Rubikon/Modron Maze, Nordom's Room

| Field | Value |
|---|---|
| Files | ARE AR13FD, WED AR13FD, script AR1300 |
| Size, exits | 1408x1344; → AR1302 |
| Script and variables | AR1300 only |
| Verdict | leave_alone — Nordom's room: Nordom alone |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | NORDOM (Nordom) | 1 | (962,743) | UNKNOWN | script 1300NRDM |

**Existing fights.** None. **Space.** 1 region, 394/462 cells, px 0,0-1408,1344.
**Do not disturb.** Nordom. **Ideas.** None. **Unknown.** —

## AR13FY Rubikon/Modron Maze, Main Entry Point

| Field | Value |
|---|---|
| Files | ARE AR13FY, WED AR13FY, BCS AR13FY |
| Size, exits | 1408x1344; ↔ AR1357, AR13EN; 4 entrances, 2 doors |
| Script and variables | sets MYAREABD_FixEngineRoom_ar13fy; reads BD_FixEngineRoom |
| Verdict | leave_alone — the maze mouth: MODMDO with DMAJORD and the Exit4 region |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MODMDO (Modron, DMAJORD) | 1 | (762,566) | UNKNOWN | script 13FYMMDO |

**Existing fights.** None. **Space.** 4 regions, 350/462 cells; biggest px 0,0-1408,1344; three 1-cell pockets.
**Do not disturb.** MODMDO, the Exit4 region, the four door links. **Ideas.** None. **Unknown.** —

## AR13WZ Rubikon/Modron Maze, Wizard's Lair

| Field | Value |
|---|---|
| Files | ARE AR13WZ, WED AR13WZ, script AR1300 |
| Size, exits | 1920x1728; → AR1317 |
| Script and variables | AR1300 only |
| Verdict | leave_alone — the construct lair: CBOSS and six CHIGH constructs |

**Who is here now.** 7 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CBOSS (Evil Wizard Construc) | 1 | (926,894) | UNKNOWN | script 1300CWIZ |
| ARE | CHIGH (High Threat Construc) x6 | 6 | (675-893, 845-1150) | UNKNOWN | script 1300HIWZ |

**Existing fights.** The construct boss and its six escorts are the fight (VERIFIED: ARE positions, one script).
**Space.** 4 regions, 670/810 cells; biggest px 0,0-1920,1728; three 1-cell pockets.
**Do not disturb.** CBOSS and the CHIGH group; the AR1317 link.
**Ideas.** None. **Unknown.** —

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q47 | Which of the 64 maze rooms does the cube quest actually path through? (All are walkable candidates; the AR1300 script has no room list) | 4 |
| Q48 | AR13FY's MODMDO (DMAJORD): what is a "major dome" modron in the maze hierarchy? | 1.4/7 |