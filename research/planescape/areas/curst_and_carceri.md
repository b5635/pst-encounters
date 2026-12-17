# Curst, Curst Underground, Curst Gone, Carceri

| Status | done |
|---|---|
| Stage | 3g |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR0700_…_AR3016.txt` (regenerate with `tools/area_dump.py digest` —
actor-heavy batch, grouped digest mode); walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR0700 | Curst, 1st Area | 4096x3456 | 64 | 11 | ARE | leave_alone |
| AR0701 | Curst, 2nd Area | 4416x3648 | 63 | 5 | ARE BCS | leave_alone |
| AR0702 | Curst, Prison | 5120x3840 | 85 | 3 | ARE BCS | leave_alone |
| AR0703 | Curst, Warehouse | 1408x1280 | 7 | 0 |  | leave_alone |
| AR0704 | Curst, Traitor's Gate Tavern | 3392x2752 | 50 | 0 |  | leave_alone |
| AR0705 | Curst, Grain Silo | 1152x1280 | 0 | 0 |  | add_neutral |
| AR0707 | Curst, Small Dwelling | 704x640 | 3 | 0 |  | leave_alone |
| AR0708 | Curst, Underground | 4224x3840 | 41 | 0 |  | leave_alone |
| AR0800 | Curst Gone | 5120x3840 | 0 | 0 |  | leave_alone |
| AR0900 | Carceri | 4416x3648 | 72 | 23 |  | leave_alone |
| AR0901 | Carceri, Curst Administration | 5120x3840 | 50 | 6 |  | leave_alone |
| AR0902 | Carceri, Warehouse | 1408x1280 | 6 | 1 |  | leave_alone |
| AR0903 | Carceri, Small Dwelling | 960x640 | 1 | 0 | ARE | add_neutral |
| AR0904 | Carceri, Small Dwelling 2 | 704x640 | 1 | 0 |  | leave_alone |
| AR3014 | Curst, Distillery | 832x704 | 0 | 1 |  | leave_alone |
| AR3015 | Carceri, Barracks | 1664x1408 | 3 | 0 |  | add_neutral |
| AR3016 | Carceri, Distillery | 832x704 | 3 | 1 |  | leave_alone |

## The region in short

Curst is the town the player is thrown into: AR0700 (first area, the dump and the gate) and AR0701 (second area,
the guard posts) form the street grid; the Traitor's Gate tavern (AR0704), the warehouse (AR0703), the grain silo
(AR0705), a small dwelling (AR0707) and the distillery (AR3014) hang off it. The prison (AR0702) and the
underground (AR0708, with its lemu and nupperibo garrison) are the combat heart. Curst Gone (AR0800) is the
plane-shifted Curst that leads to Carceri (AR0900) — the Hells-side Curst with the execution scene, the slavers,
the chaos mages and the Curst Administration (AR0901) where Sohmien's herd and Fhjull Forked-Tongue stand
(VERIFIED: ARE entrances, travel regions, BCS globals). The player comes here for the Curst plot, the prison
break, the execution, and the Carceri endgame. Lore: what Curst is and why Carceri mirrors it — UNKNOWN until
stage 7 reads `cage`, `hellbound` and `eternal`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `AR07000700_Cutscene_1`, `GLOBAL0700_Spawn_Cutscene_1/2` | AR0700 BCS; INI specs read | the gate cutscene (VERIFIED) |
| `GLOBALCaretaker`, `GLOBALModron_Cube` | AR0700 BCS sets | the dump caretaker and the cube marker (VERIFIED) |
| `0700rail1-4`, `0701rail1-5` | INI specs (12-CRE citizen lists, int=550) | the town patrol rails (VERIFIED) |
| `GLOBAL0701_Special_Thug`; creates Wernet | AR0701 BCS | the special thug beat (VERIFIED) |
| `GLOBALSpawn_Roberta/Anizius/Siabha`, `GLOBALRoberta_Betrayed`, `GLOBALC_Off`, `GLOBALCassius` | AR0702 BCS; INI specs read | the prison prisoner spawns and betrayal state (VERIFIED) |
| `AR0708Trelon_Team_1/2` | AR0708 BCS | Trelon's teams in the underground (VERIFIED) |
| `GLOBALSlavers` | AR0704 BCS reads | the slaver thread (VERIFIED) |
| `3014_Spawn`, `GLOBALKester_DEAD_KAPUTZ`, `GLOBALSpawn_Distiller` | AR3014 INI; AR0900 BCS | Kester the distiller (VERIFIED) |
| `AR0800Spawn_Box_Demon`, `GLOBALDemonBox`, `GLOBALCurrent_Lower_Planes`, `GLOBALStinger_Sound_800` | AR0800 BCS; creates BoxDmn2 | the box demon in Curst Gone (VERIFIED) |
| `GLOBALCurst_Spawn`, `Curst_Force_Spawn`, `Curst_Counter`, `Curst_Murder`, `Curst_Execution_One/Two`, `GLOBALSohmien_Spawn`, `GLOBALBenny` | AR0900 BCS; INI specs read | the Carceri spawn machine and execution (VERIFIED) |
| `GLOBALSpawn_Agril_Tek/Hermit/Caretaker/Berrog_Burgher/Jasilya/Curst_Girl/Ebb/Distiller` | AR0900 BCS sets; orig_curst_denizens INI reads (int=30) | the original Curst denizens, respawned in Carceri (VERIFIED) |
| `Spawn_Hard/Medium/Easy_Trias`, `Spawn_Trias_Friends`, `Spawn_MTF/HTF`, `AR0901Portal_Active`, `AR0901Sohmien_Pack_One`, `GLOBALCart_Trap`, `GLOBALRegret` | AR0901 BCS; trias_n_friends INI reads | Trias's friends and the portal (VERIFIED) |
| `GLOBALNo_Cube_Here` | every Curst/Carceri BCS | the cube's absence markers (VERIFIED) |

## Areas

## AR0700 Curst, 1st Area

| Field | Value |
|---|---|
| Files | ARE AR0700, WED AR0700, BCS AR0700; **changed in live install (ARE)** |
| Size, exits | 4096x3456; ↔ AR0104C, AR0701, AR0704, AR0705, AR0708, AR3010B, AR3011A/B/C, AR0610 (Ravel's Maze side) |
| Script and variables | sets Cutscene_1, Spawn_Cutscene_1, Caretaker, Modron_Cube; 4 blocks |
| Verdict | leave_alone — the town square: 64 actors, two cutscene waves, four patrol rails |

**Who is here now.** 64 ARE actors + 11 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CARETKR (Dump Caretaker, DCARETKR), ROBERTA (DROBERTA), CRSTGRD x15 (DCRSTGRD/DBTGRD) | 17 | dump and gate | UNKNOWN | scripts 0700CARE/RUN/GUAR/GRD1/2 |
| ARE | CRSTMAL/FEM townspersons (0700RUN/TALK) | 13 | streets | UNKNOWN | walk scripts |
| ARE | CRSTTHG family x11 (0700ATTA) | 11 | thug corners | UNKNOWN | attack scripts |
| ARE | BIRD (Tricha) x11, OUTLIM (Lim-Lim) x9 (0700ANAM) | 20 | town | UNKNOWN | scripts 0700ANAM |
| INI | cutscene1: CRSTTHG7/8/9; cutscene2: CRSTGRD x4 | 7 | INI points | UNKNOWN | events/int=15 on 0700_Spawn_Cutscene_1/2 |
| INI | rails x4 (12-CRE citizen list) | 4 | rail points | UNKNOWN | events/int=550 on 0700rail1-4 |

**Existing fights.** The cutscene waves and the thug pack (VERIFIED: INI groups cutscene1/2).
**Space.** 5 regions, 3013/3456 cells; biggest px 0,0-4096,3456; pockets 11/7/2 cells.
**Do not disturb.** Roberta, the caretaker, Tricha and Lim-Lim, the guard tower and info-kiosk regions, the rails; the live install's changes.
**Ideas.** None — the square is a scripted town with patrols on rails.
**Unknown.** What Tricha/Lim-Lim (BIRD/OUTLIM CREs) are (Q39).

## AR0701 Curst, 2nd Area

| Field | Value |
|---|---|
| Files | ARE AR0701, WED AR0701, BCS AR0701; **changed in live install (ARE, BCS)** |
| Size, exits | 4416x3648; ↔ AR0700, AR0703, AR0706, AR0707, AR3001, AR3014 |
| Script and variables | sets 0701_Special_Thug, No_Cube_Here; creates Wernet |
| Verdict | leave_alone — the guard posts: Anizius, Siabha, Jasilya, Kiri, Skatch, the captain and the watchmen |

**Who is here now.** 63 ARE actors + 5 INI sections; 1 script-created (Wernet).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ANIZIUS, SIABHA (DCRSOFF2), JASILYA (DJAS), KIRI (DKIRI), SKATCH | 5 | posts | UNKNOWN | scripts 0701OFF1/2, 0701JASI, 0701RUN, 0701MERC |
| ARE | CRSTHARM x5 (DHARSLAV), CRSTGRD x8 (DCRSTGRD), CRSTCAPT (DCRSCAPT) | 14 | gate and posts | UNKNOWN | scripts 0701HGRD/GUAR |
| ARE | BIRD x14 (0701BRD1/2 + Tricha x13), OUTLIM x12 (0701ANAM) | 26 | town | UNKNOWN | walk scripts |
| ARE | CRSTMAL/FEM citizens x13, CRSTTHG family x5, watchmen x6 | 24 | streets | UNKNOWN | 0701RUN/TALK/WCH |
| INI | rails x5 (12-CRE citizen list) | 5 | rail points | UNKNOWN | events/int=550 on 0701rail1-5 |
| script | Wernet | 1 | BCS CreateCreature on 0701_Special_Thug | UNKNOWN | special thug beat |

**Existing fights.** The special thug and the thug family (VERIFIED: BCS create + ARE scripts).
**Space.** 6 regions, 3249/3933 cells; biggest px 0,0-4416,3648; five 1-2-cell pockets.
**Do not disturb.** The named five, the captain, the watchmen, the guillotine and gate regions; the live install's changes.
**Ideas.** None.
**Unknown.** What Wernet is; why BIRD/OUTLIM again (Q39).

## AR0702 Curst, Prison

| Field | Value |
|---|---|
| Files | ARE AR0702, WED AR0702, BCS AR0702; **changed in live install (ARE, BCS)** |
| Size, exits | 5120x3840; ↔ AR0708, AR1100 |
| Script and variables | sets Spawn_Anizius/Roberta/Siabha, No_Cube_Here; creates CrstGrd x10; reads C_Off, Cassius, Roberta_Betrayed |
| Verdict | leave_alone — the prison: 55 guards, Vhailor, the prisoners, 34 trap and machinery regions |

**Who is here now.** 85 ARE actors + 3 INI sections; 10 script-created (CrstGrd).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTGRD x55 (0702GARD/GAR2/GAR3), GIB, YELAAN | 57 | cell blocks | UNKNOWN | attack scripts |
| ARE | TRIAS (DTRIAS), CASSIUS (DCASSIUS), VHAIL (Vhailor) | 3 | (2577,3268), (427,2933), (4647,454) | UNKNOWN | scripts 0702* |
| ARE | CARCMAL/CARCFEM prisoners x17 (0702PRSN) | 17 | cells | UNKNOWN | prisoner scripts |
| ARE | TRELON x6 (0702GARD) | 6 | (4408-4696, 3146-3336) | UNKNOWN | guard script |
| INI | roberta, anizius, siabha | 3 | INI points | UNKNOWN | events/int=15 on Spawn_Roberta/Anizius/Siabha |
| script | CrstGrd x10 | 10 | BCS CreateCreature | UNKNOWN | reinforcement waves |

**Existing fights.** The guard blocks and the reinforcement waves are the fight (VERIFIED: ARE positions + BCS creates);
the Acid/Frisbee traps and Machinery regions are hazards.
**Space.** 1 region, 4052/4800 cells, px 0,0-5120,3840.
**Do not disturb.** Vhailor, Trias, Cassius, the prisoners, the 34 trigger regions; the live install's changes.
**Ideas.** None — the prison is a scripted riot/break scene.
**Unknown.** What C_Off gates.

## AR0703 Curst, Warehouse

| Field | Value |
|---|---|
| Files | ARE AR0703, WED AR0703, BCS AR0703 |
| Size, exits | 1408x1280; ↔ AR0701 |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | leave_alone — six warehouse workers with individual dialogs and a merchant |

**Who is here now.** 7 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTWRKF/F, CRSTWKF2/3, CRSTWRKM, CRSTWKM2/3 | 6 | floor | UNKNOWN | dialogs DAILEENA/DGWWF/DLEIGHIS/DDORFIN/DJAYDEE |
| ARE | CRSTMRCH (Merchant, DDEVORE) | 1 | (704,397) | UNKNOWN | script 0703MRCH |

**Existing fights.** None. **Space.** 4 regions, 297/440 cells; biggest px 0,0-1408,896; pocket px 0,704-1408,1280 (89 cells).
**Do not disturb.** The workers and merchant; the 4 containers and 7 items.
**Ideas.** None — every worker has a name and a dialog.
**Unknown.** —

## AR0704 Curst, Traitor's Gate Tavern

| Field | Value |
|---|---|
| Files | ARE AR0704, WED AR0704, BCS AR0704 |
| Size, exits | 3392x2752; ↔ AR0700, AR0704 (self-loops a/b) |
| Script and variables | sets visited/current/No_Cube_Here; reads Slavers; creates Jasilya |
| Verdict | leave_alone — the tavern: Tainted Barse, Chek'ka Plute, the whores, the drinkers, the lodgers |

**Who is here now.** 50 ARE actors; 0 INI creature sections; 1 script-created (Jasilya).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BARSE (Tainted Barse, DTBARSE), BERROG (DBERROG), CHEKKA (DCHEKKA), MARQUEZ, KITLA, DALLAN, NABAT, QUISHO | 8 | tables and bar | UNKNOWN | scripts 0704* |
| ARE | CRSTFEM whores x3 (DC_WHORE), CRSTGRD (DC_PIMP) | 4 | (2104-2305, 2329-2476) | UNKNOWN | scripts 0704GARD/TALK/PATR |
| ARE | drinkers x13 (DC_DRINK), general x9 (DC_GENER), lodgers x4 (DC_LDGR), no-talk x2 (DC_NOTLK), CRSTTHG3 (POTH) | 29 | floor | UNKNOWN | 0704RUN/DRNK/TALK/PATR |
| script | Jasilya | 1 | BCS CreateCreature | UNKNOWN | tavern beat |

**Existing fights.** None. **Space.** 10 regions, 1820/2279 cells; biggest px 0,0-3392,2752; pockets 16/8/6 cells.
**Do not disturb.** Barse, Chek'ka and every named NPC; the Bar/Wu painting/rabbit/shark/signin book regions.
**Ideas.** None — the tavern is dialog-dense by design.
**Unknown.** —

## AR0705 Curst, Grain Silo

| Field | Value |
|---|---|
| Files | ARE AR0705, WED AR0705, BCS AR0705 |
| Size, exits | 1152x1280; ↔ AR0700, AR0705 (self-loops a/b) |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | add_neutral — empty silo with one Pentragram region; quiet additions only |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 2 regions, 283/360 cells; biggest px 0,0-1152,1280; pocket px 0,1152-192,1280 (4 cells).
**Do not disturb.** The Pentragram region.
**Ideas.** A single quiet inhabitant (a cat, a rat, a lost child of the town) far from the pentagram — the room is
empty and the pentagram reads as a summoning site, so nothing loud belongs near it.
**Unknown.** What the Pentragram region does.

## AR0707 Curst, Small Dwelling

| Field | Value |
|---|---|
| Files | ARE AR0707, WED AR0707, BCS AR0707 |
| Size, exits | 704x640; ↔ AR0701 |
| Script and variables | sets visited/current |
| Verdict | leave_alone — three townsmen with goon dialogs (DCGOON2/3) |

**Who is here now.** 3 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CARCFEM, CARCFEM2 (DCGOON2), CARCMAL (DCGOON3) | 3 | (310-405, 250-406) | UNKNOWN | script 0707MEN |

**Existing fights.** None. **Space.** 1 region, 92/110 cells, px 0,0-704,640.
**Do not disturb.** The three men. **Ideas.** None. **Unknown.** —

## AR0708 Curst, Underground

| Field | Value |
|---|---|
| Files | ARE AR0708, WED AR0708, BCS AR0708 |
| Size, exits | 4224x3840; ↔ AR0704, AR0700, AR0702 |
| Script and variables | sets Trelon_Team_1/2, visited/current/No_Cube_Here |
| Verdict | leave_alone — the underground garrison: lemu x10, nupperibo x10, two abishai, Trelon x15, plus gas/lightning/mosaic traps |

**Who is here now.** 41 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | LEMURE (Lemure) x10 (0708LEMU) | 10 | (2535-2599, 1201-1416) | UNKNOWN | lemu pack |
| ARE | NUPPER (Nupperibo) x10 (0708NUPP) | 10 | (3650-3789, 1510-1687) | UNKNOWN | nupperibo pack |
| ARE | ABISHAR (Red Abishai) x2 (DABISHAI) | 2 | (2567,836), (3217,1392) | UNKNOWN | scripts 0708ABA/ABA2 |
| ARE | TRELON x15 (0708TRE2/TRE0/TRE1) | 15 | (2174-3537, 1932-2595) | UNKNOWN | Trelon's teams |
| ARE | BOOTLEG (Bootlegger), TEK (Tek'elach), GHRIST (Gehreleth), HERMIT (DHERMIT) | 4 | (1190-3623, 998-2868) | UNKNOWN | scripts 0708* |

**Existing fights.** The lemu and nupperibo packs plus Trelon's teams are the fight (VERIFIED: ARE positions);
the Gas/Lightning/Mosaic trap regions are hazards.
**Space.** 1 region, 3389/3960 cells, px 0,0-4224,3840.
**Do not disturb.** Everyone; the 9 trigger regions including "from 700 collapse".
**Ideas.** None — the underground is a garrison scene with fixed packs.
**Unknown.** What "from 700 collapse" does.

## AR0800 Curst Gone

| Field | Value |
|---|---|
| Files | ARE AR0800, WED AR0800, BCS AR0800 |
| Size, exits | 5120x3840; → AR0900 |
| Script and variables | sets Spawn_Box_Demon, Current_Lower_Planes, Stinger_Sound_800; creates BoxDmn2; reads DemonBox |
| Verdict | leave_alone — the plane-shifted Curst: the box demon beat and the gate heads |

**Who is here now.** Nobody placed; 0 INI creature sections; 1 script-created (BoxDmn2).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| script | BoxDmn2 | 1 | BCS CreateCreature on DemonBox | UNKNOWN | box demon beat |

**Existing fights.** The box demon (VERIFIED: BCS create).
**Space.** 2 regions, 4628/4800 cells; biggest px 0,0-5120,3840; 1-cell pocket px 2432,960-2496,1024.
**Do not disturb.** Bd_gate_heads and Trigger Point 2; the 4 containers and 7 items.
**Ideas.** None.
**Unknown.** What the Bd_gate_heads region gates.

## AR0900 Carceri

| Field | Value |
|---|---|
| Files | ARE AR0900, WED AR0900, BCS AR0900 |
| Size, exits | 4416x3648; ↔ AR0800, AR0901, AR0902, AR0904, AR3015, AR3016 |
| Script and variables | sets 20 globals (Curst_Spawn, execution, denizen spawns, Sohmien, Benny, Curst_Counter…); 31 blocks |
| Verdict | leave_alone — the Hells-side Curst: execution scene, slavers, chaos mages, the denizen respawn web |

**Who is here now.** 72 ARE actors + 23 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | GEHERL (Gehreleth-kin) x4 + x2 | 6 | (1916-2622, 2844-2919) | UNKNOWN | scripts 0900GEHR/GEHB |
| ARE | WEAKCST1-9 townies x12 (DGTOWNIE) | 12 | (2460-2778, 2784-3025) | UNKNOWN | script 0900TWN1 |
| ARE | EXECUTE, JUDGE (DJUDGE), WOFF2 (DCRSOFF2) | 3 | execution block | UNKNOWN | scripts 0900EXEC/JDGE/OFF |
| ARE | DESPEC x12 (0900TWNX) | 12 | (911-949, 2810-3058) | UNKNOWN | spectator spec |
| ARE | HEZOBOL (DHEZOBOL), THKSLAV1-3 + CSLAVE (DTHKSLAV/DCSLAVE), THKGRD1/2 | 6 | slaver camp | UNKNOWN | scripts 0900HEZO/SLV/TGRD |
| ARE | LOOTER1-4 + JUJOG (Jujog) | 5 | (3261-3406, 1269-1323) | UNKNOWN | scripts 0900LOOT/JJOG |
| ARE | CANLEAD + CRSTCOS1-4 (mob), CRSTTHG/COS x10 (0900TEM2/TEM3/THGB), CRSTGRD x7 (0900GRDG) | 22 | streets | UNKNOWN | scripts 0900MOB/TEM/THGB/GRDG |
| INI | chaos_mages x3 (chosmag/2/3) | 3 | enter points | UNKNOWN | enter/int=1800 + orphan; specs 0900mage1-3 |
| INI | persistent_spawning x2 (geherl x4 + trelon x4 + camp) | 9 | INI points | UNKNOWN | events/int=15 on Curst_Spawn/Curst_Force_Spawn |
| INI | execution_scene x6 (anizius, woff2, avenger, crstgrd x4) | 8 | execution block | UNKNOWN | events/int=15 on the execution globals |
| INI | orig_curst_denizens x10 (agr il, tek, hermit, caretkr, berrog, burgher, jasilya, crsgirl) | 10 | denizen points | UNKNOWN | events/int=30 on Spawn_* globals |
| INI | horse x3 | 3 | INI points | UNKNOWN | orphan on Sohmien_Spawn |

**Existing fights.** The execution scene, the persistent spawns and the slaver camp are the fights (VERIFIED: INI groups).
**Space.** 3 regions, 3478/3933 cells; biggest px 0,0-4416,3648; pockets 2/1 cells.
**Do not disturb.** Hezobol, Jujog, the slavers, the execution block, the Enslavement/Execution/Gehreleth Trigger regions.
**Ideas.** None — Carceri is the plot's endgame board.
**Unknown.** What Curst_Counter counts; what Benny is.

## AR0901 Carceri, Curst Administration

| Field | Value |
|---|---|
| Files | ARE AR0901, WED AR0901, BCS AR0901 |
| Size, exits | 5120x3840; ↔ AR0900, AR0901 (self-loops a-d), 0901Portal |
| Script and variables | sets portal active, Sohmien_Pack_One, the Trias spawns; reads Cart_Trap, Regret |
| Verdict | leave_alone — the administration: Sohmien's herd x10, twenty guards, twelve looters, the dying guard, Fhjull |

**Who is here now.** 50 ARE actors + 6 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | HORSE (Sohmien) x10 (0901SHM0-0901SHMA) | 10 | (3229-4278, 388-838) | UNKNOWN | herd scripts |
| ARE | CRSTGRD x20 (0901GRDS) | 20 | (535-1326, 540-701) | UNKNOWN | guard script |
| ARE | GEHERL x6 (0901GEHR/GEH6) | 6 | (600-1306, 737-1512) | UNKNOWN | gehreleth scripts |
| ARE | CRSTLOT1-3 x12 (0901LOOT) | 12 | (2811-3794, 356-946) | UNKNOWN | looter scripts |
| ARE | DEADGRD (Dying Guard), FHJULL (Fhjull Forked-Tongue) | 2 | (2674,2188), (4885,3636) | UNKNOWN | scripts 0901DEAD/- |
| INI | trias_n_friends x6 (TriasA/B/C, horse, trelon x2) | 6 | INI points | UNKNOWN | events/int=15 on Spawn_Hard/Medium/Easy_Trias, Spawn_Trias_Friends, Spawn_MTF/HTF |

**Existing fights.** The looter packs and the Trias friend waves are the fights (VERIFIED: INI groups).
**Space.** 28 regions, 3931/4800 cells; biggest px 0,0-5120,3840; pockets 27/13/7 cells.
**Do not disturb.** Sohmien's herd, Fhjull, the dying guard, the Sohmien Trigger One/Two/Three and Psuedo-Portal regions; the 42 items.
**Ideas.** None.
**Unknown.** What Cart_Trap and Regret gate.

## AR0902 Carceri, Warehouse

| Field | Value |
|---|---|
| Files | ARE AR0902, WED AR0902, BCS AR0902 |
| Size, exits | 1408x1280; ↔ AR0900 |
| Script and variables | sets visited/current/No_Cube_Here; reads No_Anarchy |
| Verdict | leave_alone — six anarchists (DANARCH) and the Ebb spawn |

**Who is here now.** 6 ARE actors + 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTANC1-6 (Anarchist, DANARCH) | 6 | (278-1037, 218-807) | UNKNOWN | scripts 0902ANA0-6 |
| INI | ebb | 1 | INI point | UNKNOWN | enter/int=15 on GLOBAL::Spawn_Ebb (could_be_dead) |

**Existing fights.** None placed; the Ebb arrival is the beat (INFERRED).
**Space.** 1 region, 374/440 cells, px 0,0-1408,1280.
**Do not disturb.** The anarchists, the Ebb spawn, No_Anarchy.
**Ideas.** None. **Unknown.** —

## AR0903 Carceri, Small Dwelling

| Field | Value |
|---|---|
| Files | ARE AR0903, WED AR0903, BCS AR0903; **changed in live install (ARE)** |
| Size, exits | 960x640; ↔ AR0109 (the Buried Village) |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | add_neutral — one buried villager (BURIEDM1) and a door to the Buried Village; quiet additions only |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BURIEDM1 (Buried Villager) | 1 | (525,312) | UNKNOWN | script 0903THG |

**Existing fights.** None. **Space.** 1 region, 124/150 cells, px 0,0-960,640.
**Do not disturb.** The villager and the fr0109 door; the live install's changes.
**Ideas.** Nothing loud — a single buried thing in a corner at most; the room links two worlds and stays quiet.
**Unknown.** Why a Buried Village dweller stands in Carceri.

## AR0904 Carceri, Small Dwelling 2

| Field | Value |
|---|---|
| Files | ARE AR0904, WED AR0904, BCS AR0904 |
| Size, exits | 704x640; ↔ AR0900 |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | leave_alone — one townsman with a goon dialog (DCGOON3) |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTMAL (Curst Townsman, DCGOON3) | 1 | (469,330) | UNKNOWN | script 0904GUY |

**Existing fights.** None. **Space.** 3 regions, 82/110 cells; biggest px 0,0-704,448; pockets 7/6 cells.
**Do not disturb.** The townsman. **Ideas.** None. **Unknown.** —

## AR3014 Curst, Distillery

| Field | Value |
|---|---|
| Files | ARE AR3014, WED AR3014, no area script |
| Size, exits | 832x704; ↔ AR0701 |
| Script and variables | none; INI reads 3014_Spawn; AR0900 BCS reads Kester_DEAD_KAPUTZ |
| Verdict | leave_alone — Kester's distillery: one enter-spawn on 3014_Spawn |

**Who is here now.** Nobody placed; 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | Kester | 1 | enter point | UNKNOWN | enter/int=1 on 3014_Spawn |

**Existing fights.** None. **Space.** 1 region, 118/143 cells, px 0,0-832,704.
**Do not disturb.** The Kester spawn. **Ideas.** None. **Unknown.** What 3014_Spawn is set by (not in this batch's BCSes — Q28 class).

## AR3015 Carceri, Barracks

| Field | Value |
|---|---|
| Files | ARE AR3015, WED AR3015, BCS AR3015 |
| Size, exits | 1664x1408; ↔ AR0900 |
| Script and variables | sets current only |
| Verdict | add_neutral — two guards and Sohmien the horse; quiet additions only |

**Who is here now.** 3 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTGRD x2 (3015GRD1/2), HORSE (Sohmien, 3015SOHM) | 3 | (858-945, 710-845) | UNKNOWN | guard and horse scripts |

**Existing fights.** None. **Space.** 4 regions, 443/572 cells; biggest px 0,0-1664,1408; three 1-cell pockets.
**Do not disturb.** Sohmien and the guards.
**Ideas.** A single quiet addition (a stray dog, a rat) in a 1-cell pocket — the barracks is small and the horse owns it.
**Unknown.** Why Sohmien stands in a Carceri barracks.

## AR3016 Carceri, Distillery

| Field | Value |
|---|---|
| Files | ARE AR3016, WED AR3016, BCS AR3016 |
| Size, exits | 832x704; ↔ AR0900 |
| Script and variables | sets Mob_Dead, Curst_Counter; reads Mob_Dead |
| Verdict | leave_alone — the distiller mob: three townsmen and an unnamed distiller spawn |

**Who is here now.** 3 ARE actors + 1 INI section (empty name, group distiller, spec empty).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | CRSTMAL, CRSTTHG, CRSTTHG2 (3016MOB) | 3 | (378-465, 421-494) | UNKNOWN | mob scripts |
| INI | (unnamed section, group distiller) | 1 | enter point | UNKNOWN | enter/int=15, spec empty (Q40) |

**Existing fights.** None. **Space.** 1 region, 125/143 cells, px 0,0-832,704.
**Do not disturb.** The mob and the distiller spawn; Mob_Dead.
**Ideas.** None.
**Unknown.** What the empty-spec distiller section spawns (Q40).

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q39 | AR0700/AR0701: BIRD (Tricha) x24 and OUTLIM (Lim-Lim) x21 — what are these CREs and what is the 0700ANAM script? | 1.4/4 |
| Q40 | AR3016's distiller INI section has an empty name and empty spec — what does it spawn? | 1.2 |
| Q41 | AR0900's Curst_Counter: what does it count, and what is Benny? | 4 |
| Q42 | AR0800's Bd_gate_heads region: what does it gate? | 4 |