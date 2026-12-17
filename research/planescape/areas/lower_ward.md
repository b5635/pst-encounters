# Lower Ward and Godsmen Foundry

| Status | done |
|---|---|
| Stage | 3e |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR0500_…_AR3013D.txt` (regenerate with `tools/area_dump.py`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR0500 | Lower Ward | 4032x3200 | 24 | 30 | ARE BCS | add_neutral |
| AR0501 | Inside the Siege Tower | 1536x1088 | 1 | 0 |  | leave_alone |
| AR0502 | Godsmen Foundry, Worker Area | 3328x3328 | 4 | 26 |  | leave_alone |
| AR0503 | Godsmen Foundry, Assembly Hall | 2688x2240 | 23 | 0 |  | leave_alone |
| AR0504 | Lower Ward, Marketplace | 1984x1792 | 18 | 12 |  | add_neutral |
| AR0505 | Pawn Shop (a.k.a. Failed Shop) | 1024x960 | 2 | 3 |  | leave_alone |
| AR0506 | Coffin Maker's Shop | 960x960 | 2 | 0 |  | leave_alone |
| AR0507 | Lothar's Home, First Floor | 832x704 | 0 | 0 |  | add_neutral |
| AR0508 | Lothar's Home, Skull Room | 3584x3840 | 11 | 0 | ARE | leave_alone |
| AR0509 | (Anarchists') Printing Shop | 1024x832 | 1 | 1 |  | leave_alone |
| AR0510 | Lower Ward, Warehouse (Vault of the Ninth World) | 2304x1728 | 4 | 0 |  | leave_alone |
| AR0511 | Godsmen Foundry, Sandoz's Area | 1280x1024 | 3 | 0 |  | leave_alone |
| AR0512 | Godsmen Foundry, Cannon Room | 1664x1536 | 13 | 0 |  | leave_alone |
| AR0513 | Godsmen Foundry, Cannon Room 2 | 1664x1536 | 0 | 0 |  | add |
| AR3013A | Godsmen Foundry, Bookshelf Room | 960x896 | 0 | 0 |  | add |
| AR3013B | Godsmen Foundry, Bookshelf Room | 960x896 | 0 | 0 |  | add |
| AR3013C | Godsmen Foundry, Bookshelf Room | 960x896 | 0 | 0 |  | add |
| AR3013D | Godsmen Foundry, Bookshelf Room | 960x896 | 0 | 0 |  | add |

## The region in short

The Godsmen's ward: AR0500 (Lower Ward street) is the hub with twelve doors — the foundry (AR0502), the marketplace
(AR0504), the pawn shop (AR0505), the coffin maker (AR0506), Lothar's house (AR0507→AR0508, and on through to the
Weeping Stone Catacombs AR1400), the printing shop (AR0509), the warehouse (AR0510), the siege tower (AR0501) and
the way south to AR0600. The foundry chain runs AR0502 (worker floor) → AR0503 (assembly hall) → AR0511 (Sandoz)
with the cannon rooms AR0512/AR0513 and four bookshelf rooms AR3013A-D hung off it (VERIFIED: ARE entrances and
travel regions). The player comes here for the Godsmen foundry plot (sabotage, murder, the alarm chain), the
marketplace, Lothar and the skull room, and the Vault of the Ninth World. Lore: what the Godsmen believe and why
the foundry matters — UNKNOWN until stage 7 reads `cage` and `factol`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `GLOBALAlarm1`, `GLOBALAlarm2`, `GLOBALAlarm2_Timer` | AR0502/AR0503/AR0511 BCS | foundry alarm chain (VERIFIED) |
| `GLOBALJoin_Godsmen`, `GLOBALSabotage`, `GLOBALSabotage_Align`, `GLOBALMurder`, `GLOBALLady`, `GLOBALGood`, `GLOBALLaw` | AR0502 BCS | the foundry plot state (VERIFIED) |
| `AR05020502_Close_Door`, `AR0502Foundry_Death_Cutscene`, `GLOBAL0502_Saros_Respawn` | AR0502 BCS | door, death cutscene, Saros respawn (VERIFIED) |
| `GLOBALSpawn_Bedai`, `GLOBALSpawn_Shadows`, `GLOBALGithzerai_Ambush_Spawn`, `GLOBALFree_Hamrys`, `GLOBALSpawn_Abishai`, `GLOBALSpawn_Distraction`, `GLOBALWererat_Spawn`, `GLOBALCustomer_Spawn` | AR0500 BCS sets; INI specs read | the street's scripted spawns (VERIFIED) |
| `GLOBALDemonBox`, `GLOBALBarsh_Abishai`, `GLOBALSmuggle`, `GLOBALKilled_Godsman`, `GLOBALPenn_Out` | AR0500 BCS reads | quest state gates (VERIFIED) |
| `AR0500Siege_Tower_Portal` | AR0500 BCS sets | the siege tower portal (VERIFIED) |
| `AR05080508_Portal`, `AR0508Lothar_Appear`, `AR0508Lothar_Feet`, `GLOBALLothar_Portal`, `GLOBALMantuok_Dead_KAPUTZ` | AR0508 BCS | Lothar's appearance and the skull-room portal (VERIFIED) |

## Areas

## AR0500 Lower Ward

| Field | Value |
|---|---|
| Files | ARE AR0500, WED AR0500, BCS AR0500; **changed in live install (ARE, BCS)** |
| Size, exits | 4032x3200; ↔ AR0405, AR0501, AR0502, AR0504 (a/b), AR0505, AR0506, AR0507, AR0509, AR0510, AR0600 (12 entrances) |
| Script and variables | sets the alarm, spawn and join globals listed above; 26 blocks |
| Verdict | add_neutral — 2297-cell open street with churn traffic; named NPCs and the spawn globals are protected |

**Who is here now.** 24 ARE actors + 30 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | GROSUK, LENNY, BYRON (Byron Pikit), KORUR, GITHANG (Yi'minn), TRIST, ANAZI (An'azi), KIINA (Kii'na), GILTSP (Giltspur, DGILTSP), DERAN, SEBAT, THORP, ZERB, GORT, XANTHIA, VORTEN | 16 | street corners | UNKNOWN | scripts 0500* |
| ARE | HGUARD (Harmonium Officer) x4 | 4 | (2214-2498, 550-771) | UNKNOWN | dialogs DSGUARD1-4; script 0500SGRD |
| ARE | FSLAVE1, MSLAVE1-3 (slaves) | 4 | (2284-2349, 661-711) | UNKNOWN | dialogs DFSLAVE1/DMSLAVE1-3 |
| INI | gfguard x5 (GFGuard), mhguard, fhguard | 7 | INI points | UNKNOWN | populate int=75; dialogs GFGuard/GFIGrd; ea:128 |
| INI | market customers x6 (LWCus*) | 6 | INI points | UNKNOWN | on GLOBAL::Customer_Spawn; dialogs DGenAM/DGenAF |
| INI | shadow x3 | 3 | four points | UNKNOWN | events/int=2700 on GLOBAL::Spawn_Shadows |
| INI | GithSol1-5 (gith ambush) | 5 | INI points | UNKNOWN | events/int=15 on GLOBAL::Githzerai_Ambush_Spawn; dialog dalmidil on one |
| INI | hamrys, AbishaR1 (red abishai), sensate (distraction), wererat/wererat2 | 5 | INI points | UNKNOWN | on Free_Hamrys / Spawn_Abishai (int=30) / Spawn_Distraction / Wererat_Spawn |
| INI | rail1-5 | 5 | (112-3676, 1274-2550) | UNKNOWN | events/int=15; 18-CRE list each (patrol? see Q25 class); ai specifics:20 |

**Existing fights.** The gith ambush (five spawners on one global), the shadow wave and the red abishai hunt
(VERIFIED: INI groups ambush/shadows/abishai_hunt).
**Space.** 11 regions, 2444/3150 cells; biggest px 0,0-4032,3200; pockets px 0,2048-640,3200 (83), 2368,2624-2944,3200 (53).
**Do not disturb.** The sixteen named NPCs, the guards and slaves; the Portal Dialogue region; the spawn globals; the live install's changes.
**Ideas.** Neutral street life in the 83-cell and 53-cell pockets, or extra market customers on Customer_Spawn's
pattern — the street already reseeds shoppers and guards; keep additions off the ambush and abishai paths.
**Unknown.** What rail1-5 patrol (18-CRE lists, create=1); what DemonBox and the live install changed.

## AR0501 Inside the Siege Tower

| Field | Value |
|---|---|
| Files | ARE AR0501, WED AR0501, BCS AR0501 |
| Size, exits | 1536x1088; ↔ AR0500 |
| Script and variables | sets visited/current/No_Cube_Here |
| Verdict | leave_alone — the tower interior with an invulnerable Coax and the Portal Trigger |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | COAX (Coax) | 1 | (857,574) | UNKNOWN | flags invulnerable; anim 0xF101 (unusual range, Q31) |

**Existing fights.** None. **Space.** 2 regions, 381/408 cells; biggest px 0,0-1536,1088; pocket px 896,640-1536,1088 (40 cells).
**Do not disturb.** Coax, the Portal Trigger, the siege-tower portal global. **Ideas.** None.
**Unknown.** What Coax is (no script, invulnerable, 0xF1xx animation).

## AR0502 Godsmen Foundry, Worker Area

| Field | Value |
|---|---|
| Files | ARE AR0502, WED AR0502, BCS AR0502 |
| Size, exits | 3328x3328; ↔ AR0500, AR0503, AR0512, AR0513, AR3017 |
| Script and variables | sets the foundry plot globals (alarm, sabotage, murder, Lady, Good, Law), Close_Door, death cutscene, Saros respawn |
| Verdict | leave_alone — the foundry plot: smiths and workers on teams 10/11, guards, and a death cutscene |

**Who is here now.** 4 ARE actors + 26 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | FOUNGEAR (invulnerable), GFSUPE (Alissa Tield), THILDON (Thildon), GFCLERK (Nadilin, anim=None) | 4 | (586-2910, 1380-2623) | UNKNOWN | scripts 0502* |
| INI | Godsman1-8 (smiths, team:10) | 8 | forge floor | UNKNOWN | ENTERERSPAWN int=1 |
| INI | GFWrk1-8 (workers, team:11) | 8 | forge floor | UNKNOWN | ENTERERSPAWN int=1 |
| INI | GFGuard x9 + guard5 (empty cre) | 10 | forge floor | UNKNOWN | ENTERERSPAWN; DArmGrd on two; guard5 spawns nothing (Q32) |

**Existing fights.** None placed; the death cutscene and alarm chain are the combat-adjacent beats (INFERRED).
**Space.** 2 regions, 2422/2704 cells; biggest px 0,0-3328,3328; 1-cell pocket px 1472,1792.
**Do not disturb.** Alissa, Thildon, Nadilin, the smith/worker teams, the forge region (`reset_trap`), the plot globals.
**Ideas.** None — the floor is a work scene with teams on fixed points.
**Unknown.** What guard5's empty cre means; Nadilin's anim=None; what AR3017 (travel region to3017) is.

## AR0503 Godsmen Foundry, Assembly Hall

| Field | Value |
|---|---|
| Files | ARE AR0503, WED AR0503, BCS AR0503 |
| Size, exits | 2688x2240; ↔ AR0502, AR0511, AR3013A/B/C, AR0503 (self-loop a/b) |
| Script and variables | sets visited, Alarm2_Timer; reads Alarm2 |
| Verdict | leave_alone — assembly hall: Saros, Bedai-Lihn, Xander, Sarossa, Keldor, guards and smiths |

**Who is here now.** 23 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SAROS (Saros), BEDAI (Bedai-Lihn), XANDER (Nihl Xander), SAROSSA (Sarossa, DSAROSSA), KELDOR | 5 | hall | UNKNOWN | scripts 0503* |
| ARE | GGUARD (Godsman Guard) x8 | 8 | hall | UNKNOWN | dialog GFIGRD; script 0503GGRD |
| ARE | SMITH/SMITH2-6 (Foundry Smith) x12 | 12 | forge row | UNKNOWN | dialogs FSMITH; scripts 0503WORK/0503SMTH |

**Existing fights.** None. **Space.** 1 region, 1199/1470 cells, px 0,0-2688,2240.
**Do not disturb.** Everyone; the hall is a gathering scene. **Ideas.** None. **Unknown.** —

## AR0504 Lower Ward, Marketplace

| Field | Value |
|---|---|
| Files | ARE AR0504, WED AR0504, BCS AR0504 |
| Size, exits | 1984x1792; ↔ AR0500 (two doors) |
| Script and variables | sets visited only |
| Verdict | add_neutral — market with twelve respawn citizens; additions must be neutral shoppers or petty theft |

**Who is here now.** 18 ARE actors + 12 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | AALEK (Aalek), ANZE, CINMER (Cinder), DRIXEL, CORVUS, LAZLO, KARINA | 7 | stalls | UNKNOWN | scripts 0504* |
| ARE | MCFEM1-4 / MCMALE2-4 (shoppers) | 8 | stalls | UNKNOWN | dialogs DMCF1HLP/2NUE/3ANG/4CLU and DMCM equivalents |
| ARE | MARKET1-3 (Market Worker) | 3 | stalls | UNKNOWN | scripts 0504MW2-4 |
| INI | citizen1-12 (mcfem5-8, mcmale5-9, market4) | 12 | same points as ARE | UNKNOWN | ENTERERSPAWN on GLOBAL::Respawn_0504 |

**Existing fights.** None. **Space.** 2 regions, 750/868 cells; biggest px 0,0-1984,1792; pocket px 1088,1152-1344,1280 (5 cells).
**Do not disturb.** The seven named merchants and the shopper dialog families (help/neuter/angry/clueless — the
market's colour lives in DMCF/DMCM).
**Ideas.** One or two extra neutral shoppers on the Respawn_0504 pattern, or a pickpocket event in the 5-cell
pocket — the market already expects churning faces.
**Unknown.** —

## AR0505 Pawn Shop (Failed Shop)

| Field | Value |
|---|---|
| Files | ARE AR0505, WED AR0505, no area script |
| Size, exits | 1024x960; ↔ AR0500 |
| Script and variables | none |
| Verdict | leave_alone — Miccah and Brokah scene plus the call-harmonium trigger |

**Who is here now.** 2 ARE actors + 3 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MICCAH (Miccah, DMICCAH), BROKAH (Brokah, DBROKAH) | 2 | (350,359), (353,291) | UNKNOWN | scripts 0505* |
| INI | pshop shopper x2 sections | 2 | (185,690) | UNKNOWN | start + populate int=900 on GLOBAL::Respawn_0505; dialog dgenshpm |
| INI | hguard x2 | 2 | (314,645), (329,650) | UNKNOWN | events/int=15 on 0505_Call_Harm; ai ea:255 |

**Existing fights.** The call-harmonium pair can arrive on trigger (INFERRED from the group name).
**Space.** 1 region, 197/240 cells, px 0,0-1024,960.
**Do not disturb.** Miccah, Brokah, the harmonium call. **Ideas.** None. **Unknown.** —

## AR0506 Coffin Maker's Shop

| Field | Value |
|---|---|
| Files | ARE AR0506, WED AR0506, no area script |
| Size, exits | 960x960; ↔ AR0500 |
| Script and variables | none; AR0500's INI spawns hamrys on GLOBAL::Free_Hamrys |
| Verdict | leave_alone — Hamrys and Dimtree; the freed-Hamrys beat lands here from AR0500 |

**Who is here now.** 2 ARE actors + 10 trigger regions.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | HAMRYS (Hamrys), DIMTREE (Dimtree) | 2 | (512,321), (580,321) | UNKNOWN | scripts 0506HAMY/0506DIMM |

**Existing fights.** None. **Space.** 1 region, 187/225 cells, px 0,0-960,960.
**Do not disturb.** Hamrys and Dimtree; the ten Trigger Point regions. **Ideas.** None. **Unknown.** —

## AR0507 Lothar's Home, First Floor

| Field | Value |
|---|---|
| Files | ARE AR0507, WED AR0507, no area script |
| Size, exits | 832x704; ↔ AR0500, AR0508 |
| Script and variables | none |
| Verdict | add_neutral — empty first floor with three trigger regions; quiet additions only |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 1 region, 117/143 cells, px 0,0-832,704.
**Do not disturb.** Trigger Point 3/4/5. **Ideas.** Nothing worth adding in a 117-cell hallway; listed for completeness.
**Unknown.** What the three trigger regions gate.

## AR0508 Lothar's Home, Skull Room

| Field | Value |
|---|---|
| Files | ARE AR0508, WED AR0508, BCS AR0508; **changed in live install (ARE)** |
| Size, exits | 3584x3840; ↔ AR0507, AR0508 (self-loops a/b/c/d), AR1400 |
| Script and variables | sets Lothar_Appear/Feet/Portal, Stinger_Sound_508; creates Mantuok; reads Mantuok_Dead_KAPUTZ, Lothar_Portal, KidMorte_Talk |
| Verdict | leave_alone — Lothar's skull room: ten wererats, five skull traps, Mantuok's creation |

**Who is here now.** 11 ARE actors; 0 INI creature sections; 1 script-created (Mantuok).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | WERERAT x10 | 10 | (931-1584, 2780-3494) | UNKNOWN | script 0508WRAT |
| ARE | LOTHAR (Lothar) | 1 | (2988,670) | UNKNOWN | no script; appears via AR0508Lothar_Appear |
| script | Mantuok | 1 | BCS CreateCreature | UNKNOWN | on the Mantuok_Dead_KAPUTZ path |

**Existing fights.** The wererat pack (VERIFIED: ten actors, one script); the skull traps (dsskull/devskull/danskull/
dkidmorte/dweskull, `reset_trap`) are hazards.
**Space.** 2 regions, 2860/3360 cells; biggest px 0,0-3584,3840; 1-cell pocket px 3136,2944.
**Do not disturb.** Lothar, the wererat den, the five skull regions, Mortes and the Trigger Point 13/14 regions; the live install's changes.
**Ideas.** None. **Unknown.** What dkidmorte gates (a Morte-specific beat?).

## AR0509 (Anarchists') Printing Shop

| Field | Value |
|---|---|
| Files | ARE AR0509, WED AR0509, no area script |
| Size, exits | 1024x832; ↔ AR0500 |
| Script and variables | none; AR0500 reads GLOBALPenn_Out |
| Verdict | leave_alone — Scofflaw Penn and the messenger loop |

**Who is here now.** 1 ARE actor + 2 INI sections (same messenger, start and populate int=1000).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SCOFF (Scofflaw Penn) | 1 | (392,333) | UNKNOWN | script 0509SCOF |
| INI | message x2 sections | 2 | (210,524) | UNKNOWN | dialog DPSMESS; ai specifics:91 |

**Existing fights.** None. **Space.** 1 region, 156/208 cells, px 0,0-1024,832.
**Do not disturb.** Penn and the messenger. **Ideas.** None. **Unknown.** —

## AR0510 Lower Ward, Warehouse (Vault of the Ninth World)

| Field | Value |
|---|---|
| Files | ARE AR0510, WED AR0510, BCS AR0510 |
| Size, exits | 2304x1728; ↔ AR0500 |
| Script and variables | sets visited/current |
| Verdict | leave_alone — the vault scene: VAULT9 and three anarchists |

**Who is here now.** 4 ARE actors + 9 trigger regions.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | VAULT9 (Vault of the Ninth World), ANARCHY1-3 (Anarchist) | 4 | (958-1214, 785-1008) | UNKNOWN | scripts 0510VALT/0510ANAR |

**Existing fights.** None. **Space.** 5 regions, 829/972 cells; biggest px 0,0-2304,1728; three 1-cell pockets.
**Do not disturb.** The vault, the anarchists, the nine Trigger Point regions. **Ideas.** None. **Unknown.** —

## AR0511 Godsmen Foundry, Sandoz's Area

| Field | Value |
|---|---|
| Files | ARE AR0511, WED AR0511, BCS AR0511 |
| Size, exits | 1280x1024; ↔ AR0503 (anyone_activates) |
| Script and variables | sets visited, Alarm2_Timer; reads Alarm2 |
| Verdict | leave_alone — Sandoz and two guards behind a self-opening door |

**Who is here now.** 3 ARE actors.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SANDOZ (Sandoz), GFGUARD x2 | 3 | (556-679, 439-702) | UNKNOWN | dialogs DSGUARD; scripts 0511SAND/0511ING1/2 |

**Existing fights.** None. **Space.** 3 regions, 236/320 cells; biggest px 0,0-1280,1024; pocket px 0,768-448,1024 (15 cells).
**Do not disturb.** Sandoz and the guards. **Ideas.** None. **Unknown.** —

## AR0512 Godsmen Foundry, Cannon Room

| Field | Value |
|---|---|
| Files | ARE AR0512, WED AR0512, no area script |
| Size, exits | 1664x1536; ↔ AR0502 |
| Script and variables | none |
| Verdict | leave_alone — the cannon: Kel'lera, eight workers, four guards, a firing lever |

**Who is here now.** 13 ARE actors.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | KELLERA (Kel'lera, DKELLERA) | 1 | (662,982) | UNKNOWN | scripts 0512WKAT/0512KELA |
| ARE | WORKER1-8 (Weapons Worker) | 8 | cannon row | UNKNOWN | scripts 0512WKAT/0512INIT |
| ARE | GFGUARD x4 | 4 | (360-1278, 430-1064) | UNKNOWN | scripts 0512GRD1-4 |

**Existing fights.** None placed; the "info/firing lever" and "dialogue portal" regions are the cannon beat.
**Space.** 1 region, 564/624 cells, px 0,0-1664,1536.
**Do not disturb.** Everyone; the lever and portal regions; the 1 container and 3 items. **Ideas.** None.
**Unknown.** —

## AR0513 Godsmen Foundry, Cannon Room 2

| Field | Value |
|---|---|
| Files | ARE AR0513, WED AR0513, no area script |
| Size, exits | 1664x1536; ↔ AR0502 |
| Script and variables | none |
| Verdict | add — empty twin of AR0512: no actors, one container, 554 free cells |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 1 region, 554/624 cells, px 0,0-1664,1536.
**Do not disturb.** The single container. **Ideas.** A quiet storage keeper or a single watcher: the room mirrors
AR0512 but carries nothing, so an addition here cannot compete with a scene.
**Unknown.** —

## AR3013A-D Godsmen Foundry, Bookshelf Room

| Field | Value |
|---|---|
| Files | ARE AR3013A/B/C/D, all sharing WED AR3013; no area scripts |
| Size, exits | 960x896 each; A-C ↔ AR0503, D ↔ AR0502 |
| Script and variables | none |
| Verdict | add — four identical empty bookshelf rooms with five containers each; free but quiet space |

**Who is here now.** Nobody in any of the four; 0 INI creature sections each.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** per room: 5 regions, 130/210 cells; biggest px 0,0-768,576 (74 cells), then 22/19/12-cell pockets between the shelf blocks.
**Do not disturb.** The five containers per room (loot caches); the shelf-block pockets are the room's shape.
**Ideas.** One silent inhabitant per room at most (a single undead or a rat nest) — four identical loot rooms read
as storage, and a crowd would not fit between the shelves.
**Unknown.** What the containers hold (items list is empty in the ARE: contents live elsewhere).

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q31 | AR0501's COAX: invulnerable, no script, animation 0xF101 (outside the 0xF0xx band seen elsewhere) — what is it? | 1.4/4 |
| Q32 | AR0502 INI guard5 has an empty cre field — a section that spawns nothing, or a parser gap? | 1.2 |
| Q33 | AR0500 rail1-5: 18-CRE lists with create=1 and ai specifics:20 — patrol routes or waves? (same class as Q25) | 1.2/4 |
| Q34 | AR0502 travel region to3017 → AR3017: which area is AR3017 and why is it hung off the foundry? | 3/4 |