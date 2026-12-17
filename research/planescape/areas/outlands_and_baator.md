# Outlands and Baator

| Status | done |
|---|---|
| Stage | 3h |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR1000_…_AR1101.txt` (regenerate with `tools/area_dump.py digest`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR1000 | Baator | 5120x2944 | 2 | 4 |  | leave_alone |
| AR1001 | Baator, Pillar of Skulls | 2368x1984 | 1 | 12 |  | leave_alone |
| AR1100 | Outlands, Near Fhjull's Home | 4032x2816 | 13 | 11 |  | add_neutral |
| AR1101 | Outlands, Fhjull's Home | 2176x1664 | 1 | 10 |  | leave_alone |

## The region in short

Two small planar batches. Baator (AR1000) is the fiend plane with the Damsel in Distress ambush at its centre and
the Pillar of Skulls (AR1001) behind it — the blood-war patrol cutscene site. The Outlands pair (AR1100/AR1101) is
the country around Fhjull Forked-Tongue's home: the Gronk and Grillig packs roam AR1100 and Fhjull himself stands
in AR1101, whose cutscene spawns a fiend assault on trigger (VERIFIED: ARE entrances, travel regions, BCS globals).
The player comes here for the Damsel ambush, the Pillar of Skulls warning and Fhjull's home. Lore: what Baator and
the Outlands are in the cosmonology — UNKNOWN until stage 7 reads `hellbound`, `conflict` and `abyss`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `AR1000Destroy_Fiends`, `GLOBALturn_on_dither`, `GLOBALBD1000_Port_Active` | AR1000 BCS | the fiend-destruction state and the portal (VERIFIED) |
| `GLOBALDamsel_Abishai`, `GLOBALDamsel_Trap`, `GLOBALCornugon_Captain_Spawn`, `GLOBALCornugon_Buddy_Spawn` | AR1000/AR1001 BCS; INI specs read | the Damsel ambush chain — also `GLOBALDamsel_Ambush` set in AR0400 (hive doc) (VERIFIED) |
| `GLOBALPillar`, `GLOBALPillar_Warning`, `GLOBALSpawn_Blood_War` | AR1001 BCS; INI specs read | the Pillar warning and the blood-war patrol (VERIFIED) |
| `GLOBAL1100_Spawn_Once`, `Gronk_Pack1/2_Respawn`, `Grillig_Pack_Respawn`, `GLOBALPortal_Open` | AR1100 BCS; INI specs read | the pack respawn machine and the portal (VERIFIED) |
| `GLOBAL1101_Spawn_CutScene`, `AR11011101_Leaving` | AR1101 BCS; INI specs read | the fiend assault cutscene at Fhjull's home (VERIFIED) |
| `GLOBALNo_Cube_Here` | all four BCSes | the cube's absence markers (VERIFIED) |

## Areas

## AR1000 Baator

| Field | Value |
|---|---|
| Files | ARE AR1000, WED AR1000, BCS AR1000 |
| Size, exits | 5120x2944; ↔ AR1001, AR1100 |
| Script and variables | sets Destroy_Fiends, turn_on_dither; reads BD1000_Port_Active; ai_changes AR1000CH |
| Verdict | leave_alone — the Damsel in Distress ambush: bait, green abishai, cornugon and lemu spawns on four globals |

**Who is here now.** 2 ARE actors + 4 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BAIT (Damsel in Distress) | 1 | (898,1409) | UNKNOWN | script 1000DAMS |
| ARE | ABISHAG1 (Green Abishai) | 1 | (841,1477) | UNKNOWN | script 1000ABID |
| INI | CornCap (cornugon captain) | 1 | INI point | UNKNOWN | enter/int=15 on Cornugon_Captain_Spawn |
| INI | AbishaG1 (green abishai) | 1 | INI point | UNKNOWN | events/int=15 on Damsel_Abishai |
| INI | AbishaB1 (blue abishai) | 1 | INI point | UNKNOWN | events/int=15 on Cornugon_Buddy_Spawn |
| INI | Lemure1 (lemure) | 1 | INI point | UNKNOWN | events/int=45 on Damsel_Trap (slower_spawns) |

**Existing fights.** The whole area is the Damsel ambush: the bait is the trigger and the fiends spawn on the four
globals in sequence (VERIFIED: INI groups magic_spawns/slower_spawns + Damsel Trigger region).
**Space.** 2 regions, 3018/3680 cells; biggest px 0,0-5120,2944; pocket px 1728,2752-3072,2944 (51 cells).
**Do not disturb.** Bait, the abishai, Damsel Trigger, Portal Trigger, Trap1-8; the ai_changes AR1000CH.
**Ideas.** None — every corner feeds the ambush.
**Unknown.** What AR1000CH changes.

## AR1001 Baator, Pillar of Skulls

| Field | Value |
|---|---|
| Files | ARE AR1001, WED AR1001, BCS AR1001 |
| Size, exits | 2368x1984; ↔ AR1000, AR1001 (self-loop) |
| Script and variables | sets Cornugon_Captain_Spawn, Pillar_Warning; reads Pillar, Pillar_Warning |
| Verdict | leave_alone — the Pillar itself and the blood-war patrol cutscene (lemu x8, abishai x3, cornugon) |

**Who is here now.** 1 ARE actor + 12 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | PILLAR (Pillar of Skulls) | 1 | (1152,1088) | UNKNOWN | script 1001PILL |
| INI | lemure1 x8 | 8 | INI points | UNKNOWN | events/int=15 on Spawn_Blood_War |
| INI | abishaR1 x3 (red abishai) | 3 | INI points | UNKNOWN | events/int=15 on Spawn_Blood_War |
| INI | cornug1 (cornugon) | 1 | INI point | UNKNOWN | events/int=15 on Spawn_Blood_War |

**Existing fights.** The blood-war patrol is the fight: twelve fiends on one global (VERIFIED: INI group).
**Space.** 1 region, 1054/1147 cells, px 0,0-2368,1984.
**Do not disturb.** The Pillar, the Psuedo-Travel Trigger, the 4 ambients.
**Ideas.** None.
**Unknown.** —

## AR1100 Outlands, Near Fhjull's Home

| Field | Value |
|---|---|
| Files | ARE AR1100, WED AR1100, BCS AR1100 |
| Size, exits | 4032x2816; ↔ AR0800 (Curst Gone side), AR1000, AR1101 |
| Script and variables | sets 1100_Spawn_Once, the three pack-respawn globals, Portal_Open |
| Verdict | add_neutral — open outland with two resident packs on respawn machines; additions stay neutral |

**Who is here now.** 13 ARE actors + 11 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | GRONK (Gronk) x6 in three groups (1100GRK0/1/3/A) | 6 | (2564-2717, 886-978), (441,1743) | UNKNOWN | pack scripts |
| ARE | GRILL (Grillig) x7 in two groups (1100GRG0/1/5) | 7 | (390-394, 1707-1785), (2177-2223, 1325-1395) | UNKNOWN | pack scripts |
| INI | bird, outlim (repopulate) | 2 | enter points | UNKNOWN | enter/int=75 on 1100anim |
| INI | gronk x2, grill x2 (repopulate) | 4 | INI points | UNKNOWN | enter/int=75 on 1100_Spawn_Once |
| INI | gronk x2, grill x2 (pack_spawning) | 4 | INI points | UNKNOWN | events/int=75 on Gronk_Pack1/2_Respawn, Grillig_Pack_Respawn |

**Existing fights.** The Gronk and Grillig packs are the residents; both respawn on globals (VERIFIED: INI groups).
**Space.** 1 region, 2593/2772 cells, px 0,0-4032,2816.
**Do not disturb.** The two packs, the 0800/1000 portal trigger regions, Portal_Open.
**Ideas.** Neutral outland life in the empty south or east — the bird/outlim repopulate pattern (1100anim) shows
the area expects ambient outlanders; additions must not join either pack.
**Unknown.** What GRONK/GRILL CREs are (outlanders? Q43); what 1100anim spawns.

## AR1101 Outlands, Fhjull's Home

| Field | Value |
|---|---|
| Files | ARE AR1101, WED AR1101, BCS AR1101 |
| Size, exits | 2176x1664; ↔ AR1100 |
| Script and variables | sets 1101_Spawn_CutScene, AR11011101_Leaving, No_Cube_Here |
| Verdict | leave_alone — Fhjull's home: the fiend-assault cutscene (cornugon, abishai x3, lemu x6) |

**Who is here now.** 1 ARE actor + 10 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | FHJULL (Fhjull Forked-Tongue) | 1 | (1409,1065) | UNKNOWN | script 1101FHJU |
| INI | Cornug (cornugon) | 1 | INI point | UNKNOWN | events/int=15 on 1101_Spawn_CutScene |
| INI | AbishaR x3 (red abishai) | 3 | INI points | UNKNOWN | events/int=15 on 1101_Spawn_CutScene |
| INI | Lemure x6 | 6 | INI points | UNKNOWN | events/int=15 on 1101_Spawn_CutScene |

**Existing fights.** The cutscene assault is the fight: ten fiends on one global (VERIFIED: INI group cutscene).
**Space.** 1 region, 791/884 cells, px 0,0-2176,1664.
**Do not disturb.** Fhjull, CutScene_2 and Cutscene regions; the Leaving flag.
**Ideas.** None.
**Unknown.** —

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q43 | AR1100: what are GRONK and GRILL (outlanders? something else), and what does 1100anim spawn? | 1.4/4 |
| Q44 | AR1000: what does ai_changes AR1000CH do? | 4 |