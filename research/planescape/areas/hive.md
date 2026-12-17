# The Hive: Ragpicker's Square, Marketplace, Smoldering Corpse, Alleys

| Status | done |
|---|---|
| Stage | 3a |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR0100_…_AR0405.txt` (regenerate with `tools/area_dump.py`);
walkable regions from `tools/map.py comp` (`_comp.json` next to the renders).

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte, so every "attitude" cell below is
UNKNOWN except where an INI/ARE name states it (e.g. "Angry Hive Dweller"). Gap noted, not invented.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR0100 | Hive, Area leading to Ragpicker's Square | 2688x1920 | 33 | 30 | BCS | add_neutral |
| AR0101 | Ragpicker's Square | 2688x2880 | 4 | 12 | ARE | leave_alone |
| AR0102 | Ragpicker's Square, Midwife's Hut | 640x640 | 1 | 0 |  | leave_alone |
| AR0103 | Hive, Mortuary Area, Anygar's Kip | 1024x704 | 2 | 0 |  | leave_alone |
| AR0103C | ? | 1024x704 | 1 | 3 |  | leave_alone |
| AR0104A | ? | 896x640 | 1 | 0 |  | leave_alone |
| AR0104C | ? | 896x640 | 0 | 1 |  | leave_alone |
| AR0106 | Ojo's House | 1664x1344 | 1 | 0 |  | leave_alone |
| AR0107 | Buried Village, Seamstress' House | 1664x1344 | 1 | 0 |  | leave_alone |
| AR0300 | Hive, Marketplace | 3200x2752 | 48 | 70 | BCS | add_neutral |
| AR0301 | Alley of Dangerous Angles | 2944x2176 | 3 | 33 | INI | add_neutral |
| AR0302 | House of Vermin and Disease Control | 1088x960 | 1 | 0 |  | leave_alone |
| AR0303 | House of Vermin and Disease Control, Control Cellar | 768x768 | 1 | 0 |  | leave_alone |
| AR0304 | Small Dwelling | 832x768 | 1 | 0 |  | leave_alone |
| AR0305 | Arlo's Kip | 1088x768 | 5 | 0 |  | leave_alone |
| AR0306A | ? | 768x704 | 1 | 0 |  | leave_alone |
| AR0306B | ? | 768x704 | 0 | 0 |  | add |
| AR0306C | ? | 832x704 | 0 | 0 |  | add |
| AR0400 | Hive, Smoldering Corpse Area | 4608x2304 | 32 | 66 | ARE BCS | add_neutral |
| AR0401 | Alley of Lingering Sighs, Leads to Pregnant Alley | 3712x1728 | 1 | 0 |  | leave_alone |
| AR0402 | Smoldering Corpse Bar | 2368x1856 | 17 | 1 | ARE | leave_alone |
| AR0403 | Tenement of Thugs | 4608x3392 | 28 | 0 | ARE | leave_alone |
| AR0404 | Fell's Tattoo Parlor | 1856x1408 | 1 | 0 |  | leave_alone |
| AR0405 | Alley of Lingering Sighs, Pregnant Alley | 1344x960 | 0 | 0 |  | leave_alone |

## The region in short

The Hive's four public hubs in one connected chain: AR0100 (square approach) → AR0101 (Ragpicker's Square) and
AR0300 (Marketplace) → AR0400 (Smoldering Corpse) → AR0401/AR0405 (the alleys down to the Buried Village), with
AR0301 (Alley of Dangerous Angles) branching off the Marketplace and small dwellings and shops hanging off all three
hubs (VERIFIED: ARE entrances and travel regions, packet file). The player passes through here for the Mortuary
(AR0103/AR0103C), the midwife (AR0102), the marketplace quests and the Smoldering Corpse bar (AR0402); the story
hooks visible in the data are the Dabus trap and portal (AR0100/AR0401, `GLOBALDabus_Trap`, `GlobalRP_Portal`),
the Sharegrave spawn (AR0103C), the pregnant-woman quest (AR0405, `GLOBALPregnant_Quest`) and the Sybil quest
(AR0401/AR0403, `GLOBALSybil_Quest`) (VERIFIED: BCS globals). Lore: who runs the ward, what the places mean —
UNKNOWN until stage 7 reads `cage` and `pscs`; not guessed here.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `GLOBALAR0100_Visited` … `GLOBALAR0405_Visited`, `GLOBALCurrent_Area` | every area BCS | visited flags / current area (VERIFIED: script_index) |
| `GLOBALRespawn_0101`, `_0300`, `_0400`, `0301_Respawn_Good`, `0301_Respawn_Bad` | INI sections | respawns re-run on a global timer; the Good/Bad pair switches the AR0301 gang outcome (VERIFIED: spawn_index) |
| `AR0100NoTalk` | AR0100 BCS | blocks the square talk until some point (VERIFIED: script_index; meaning INFERRED) |
| `GLOBALShare_Spawn_1/2`, `GLOBALSpawn_Ebb` | AR0103, AR0103C | Sharegrave and Ebb appear only on these globals (VERIFIED) |
| `GLOBALDamsel_Ambush` | AR0400 BCS | arms the Damsel ambush (VERIFIED) |
| `GLOBALAnnah_AR0400_Cut_Scene` | AR0400 BCS | one-shot Annah cutscene (VERIFIED) |
| `GLOBALDabus_Trap` | AR0401 BCS | Dabus trap scene (VERIFIED) |
| `GLOBALPregnant_Quest` | AR0405 BCS reads | pregnant-alley quest state (VERIFIED) |
| `GLOBALSybil_Quest` | AR0401, AR0403 BCS | Sybil quest state (VERIFIED) |
| `AR0403Tenement_Alarm` | AR0403 BCS sets | tenement alarm (VERIFIED) |
| `GlobalRP_Portal` | AR0101 BCS sets | Ragpicker's Square portal (VERIFIED) |
| `AR0300Loop` | AR0300 BCS sets | marketplace loop counter (VERIFIED; meaning INFERRED) |

## Areas

## AR0100 Hive, Area leading to Ragpicker's Square

| Field | Value |
|---|---|
| Files | ARE AR0100, WED AR0100, BCS AR0100 (changed in live) |
| Size, exits | 2688x1920; → AR0200, AR0300, AR0101, AR0305 (travel regions) + 5 entrances |
| Script and variables | sets AR0100NoTalk, visited, current area; creates Mar x2, DeadLim x2; reads Annah/Dakkon/Grace/Ignus/Morte/Nordom/Vhailor join flags |
| Verdict | add_neutral — one open 1051-cell region and generic respawns; the five named NPCs have their own scripts |

**Who is here now.** 33 ARE actors + 30 INI sections + 4 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MHULT, FLEECE, THUGOE, PORPHIR, TOUTHVA | 1 each | (1815,561)…(2187,874) | UNKNOWN | named, scripted (0100MHUL…) |
| ARE | GHM1-3/GHF1-3 (Hive Dweller) | 16 | scattered, sched 05:30-17:30 | UNKNOWN | sleep-cycle scripts 0100GH1-10 |
| ARE | THUGB1A-D (Hive Thug) | 12 | scattered, sched always | UNKNOWN | script 0000NT |
| ARE | DEADLIM (Lim-Lim) | 3 | (1066-1199, 1438-1490) | UNKNOWN | script 0000DLIM via BCS? (are shows scr=-) |
| INI | dabus x16, harlot x2, hivem x4, hiveh x2, hivew x2, collector x2 | 30 | INI points | UNKNOWN | respawn on GLOBAL::0100_Respawn |
| script | MAR x2, DEADLIM x2 | 4 | BCS CreateCreature | UNKNOWN | on trigger |

**Existing fights.** None scripted; THUGB1A-D carry a combat-ready thug script (UNKNOWN if they initiate).
**Space.** 1 region, 1051/1260 cells, px 0,0-2688,1920.
**Do not disturb.** Mhult/Fleece/One-Ear/Porphiron scenes; Dabus respawns (portal quest); Mar/DeadLim creations.
**Ideas.** Neutral crowd or stray-animal encounters in the open square away from the NPC corners — the 30 INI
respawns prove the area expects ambient traffic.
**Unknown.** What AR0100NoTalk gates; THUGB1 behaviour; area name "?"-free but IESDP name thin.

## AR0101 Ragpicker's Square

| Field | Value |
|---|---|
| Files | ARE AR0101, WED AR0101 (changed in live); no area BCS in script_index? — BCS AR0101 present |
| Size, exits | 2688x2880; → AR0100, AR0102 (region to0102), + 5 entrances |
| Script and variables | sets visited, Stinger_Sound_101, GlobalRP_Portal; reads Annah/Dabus/Morte/Nordom/Sold_* |
| Verdict | leave_alone — quest hub: Marrow-Friend, Yellow-Fingers, Nodd, Ratbone all carry dialog |

**Who is here now.** 4 ARE actors + 12 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MARROW (Marrow-Friend), YELLOW (Yellow-Fingers), NODD, RATBONE (Ratbone) | 1 each | (1855,1349), (1960,2162), (911,2323), (2317,2337) | UNKNOWN | scripts 0101MF/YF/NODD/RATB; CRE dialogs DMARROW etc. (cre_full) |
| INI | hivem x2, hiveh, hivew x2, hivemx, hivewy, hivemz, collector x2, dabus x2 | 12 | INI points | UNKNOWN | respawns; dabus on trigger enter |

**Existing fights.** None.
**Space.** 4 regions, 1494/1890 cells; biggest px 0,0-2688,2880; pockets at (2496,1664-1984), (1920,1920-2048), (832,64-960).
**Do not disturb.** All four named NPCs and their dialogs; the portal trigger regions ("Portal Trigger", "Portal Trigger 2", "Ratbone Trigger").
**Ideas.** None — the square is the ward's quest table; adding traffic here competes with its scenes.
**Unknown.** What GlobalRP_Portal opens and when.

## AR0102 Ragpicker's Square, Midwife's Hut

| Field | Value |
|---|---|
| Files | ARE AR0102, WED AR0102 |
| Size, exits | 640x640; → AR0101 |
| Script and variables | no area BCS, no INI sections |
| Verdict | leave_alone — single-NPC scene (Old Mebbeth) |

**Who is here now.** 1 ARE actor + 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MEBBETH (Old Mebbeth) | 1 | (158,314) | UNKNOWN | script 0102MEBB…; CRE dialog (cre_full) |

**Existing fights.** None. **Space.** 2 regions, 68/100 cells; biggest px 64,0-640,640.
**Do not disturb.** Mebbeth scene. **Ideas.** None. **Unknown.** —

## AR0103 Hive, Mortuary Area, Anygar's Kip

| Field | Value |
|---|---|
| Files | ARE AR0103, WED AR0103 |
| Size, exits | 1024x704; → AR0103C |
| Script and variables | no area BCS; BCS? none in index; INI ai_changes AR0103_Anygar |
| Verdict | leave_alone — Anygar scene, two scripted NPCs |

**Who is here now.** 2 ARE actors.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ANGYAR (Angyar), WANGYAR (Wife-of-Angyar) | 1 each | (323,405), (651,241) | UNKNOWN | scripts 0103ANGY/0103WIFE |

**Existing fights.** None. **Space.** 1 region, 146/176 cells, px 0,0-1024,704.
**Do not disturb.** Angyar and his wife.
**Ideas.** None. **Unknown.** —

## AR0103C ? (Sharegrave's side of the Mortuary kip)

| Field | Value |
|---|---|
| Files | ARE AR0103C, WED AR0103 (shared), no area BCS of its own |
| Size, exits | 1024x704; → AR0103 |
| Script and variables | none of its own; INI sections drive Sharegrave and mad_guard |
| Verdict | leave_alone — Sharegrave scene, guards on GLOBALShare_Spawn |

**Who is here now.** 1 ARE actor + 3 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SHARE (Sharegrave) | 1 | (596,257) | UNKNOWN | script 0103SHRE; CRE dialog (cre_full) |
| INI | guard1, guard2 (collect), mad_guard (collect x3) | 5 | INI points (300,376), (538,495), (293,570) | UNKNOWN | on GLOBAL::Share_Spawn_1 / _2; mad_guard ai ea:255 |

**Existing fights.** mad_guard spawns 3 collectors on Share_Spawn_2 — a guard response if the scene fires (INFERRED).
**Space.** shares AR0103's mask: 1 region, 146/176 cells.
**Do not disturb.** Sharegrave scene and the guard spawns. **Ideas.** None. **Unknown.** IESDP name "?".

## AR0104A ? (shop front, Brask's side)

| Field | Value |
|---|---|
| Files | ARE AR0104A, WED AR0104 (shared) |
| Size, exits | 896x640; → AR0104C |
| Script and variables | none |
| Verdict | leave_alone — interior with 2 containers and 1 NPC |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BRASKEN (Brasken) | 1 | (291,411) | UNKNOWN | script 0104BRSK… |

**Existing fights.** None. **Space.** shares AR0104 mask (not computed? see Unknown).
**Do not disturb.** The shopkeeper and containers. **Ideas.** None. **Unknown.** IESDP name "?"; WED shared with AR0104C.

## AR0104C ? (smithy back)

| Field | Value |
|---|---|
| Files | ARE AR0104C, WED AR0104 (shared), no area BCS |
| Size, exits | 896x640; → AR0104A |
| Script and variables | none |
| Verdict | leave_alone — smith scene with dialog |

**Who is here now.** 0 ARE actors + 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | creedman | 1 | INI point (1,448?) | UNKNOWN | dialog Dcrssmth, AI 0104crd |

**Existing fights.** None. **Space.** shares AR0104 mask.
**Do not disturb.** Creedman smith scene. **Ideas.** None. **Unknown.** IESDP name "?".

## AR0106 Ojo's House

| Field | Value |
|---|---|
| Files | ARE AR0106, WED AR0106 |
| Size, exits | 1664x1344; → AR0107 |
| Script and variables | none |
| Verdict | leave_alone — single-NPC house |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | OJO | 1 | (1109,686) | UNKNOWN | script 0106OJO…; CRE dialog (cre_full) |

**Existing fights.** None. **Space.** 2 regions, 447/546 cells; biggest px 0,0-1664,1344; pocket px 1088,704-1152,768.
**Do not disturb.** Ojo. **Ideas.** None. **Unknown.** —

## AR0107 Buried Village, Seamstress' House

| Field | Value |
|---|---|
| Files | ARE AR0107, WED AR0107 |
| Size, exits | 1664x1344; → AR0404 |
| Script and variables | none |
| Verdict | leave_alone — Marta scene with items and containers |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MARTA | 1 | (911,836) | UNKNOWN | script 0107MART…; CRE dialog; 2 containers, 3 items |

**Existing fights.** None. **Space.** 1 region, 470/546 cells, px 0,0-1664,1344.
**Do not disturb.** Marta, her containers/items. **Ideas.** None. **Unknown.** —

## AR0300 Hive, Marketplace

| Field | Value |
|---|---|
| Files | ARE AR0300, WED AR0300, BCS AR0300 (changed in live) |
| Size, exits | 3200x2752; → AR0200, AR0301, AR0306A, AR0306B, AR0400, AR0500 + 6 entrances |
| Script and variables | sets AR0300Loop, visited, current area; reads Annah/Dakkon/Grace/Ignus/Morte/Nordom/Vhailor/Sold_* |
| Verdict | add_neutral — 1775-cell open market and 70 respawn sections; merchants and quest NPCs protected |

**Who is here now.** 48 ARE actors + 70 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | named quest/merchant NPCs: ASHMAN, CREED, CRADDO, PROPHY, GAOHA, IRONNA, REEK, CRIER (Crier of Es-Annon), GITH2, SPEC, TOUTHVC, THUGS1, HIVEH1/HIVEH1B + 8 merchants (MERCHMO, KOSSAH, MERCHM, MERCHF, MERCHM2, MERCHMO2, GISCORL, MEIRAM; dialogs D300MER1-8) | 20 | scattered | UNKNOWN | scripts 0300* |
| ARE | GHM1-3/GHF1-3 (Hive Dweller, sleep cycle), THUGB1A-D (Hive Thug), LABOR x4 | 28 | scattered | UNKNOWN | scripts 0300GH*/LB*/THG* |
| INI | ENTERSPAWN respawns: limlim x2, githzerai, abashai x2, collector x2, listener x2, townies x4, angry_thugs x7, customers x7, harlots x9, dabus x9, new_thugs x3; ORPHAN merchant respawns x8 | 55 | INI points | UNKNOWN | respawn on GLOBAL::Respawn_0300 |

**Existing fights.** None scripted.
**Space.** 6 regions, 1788/2150 cells; biggest px 0,0-3200,2752; pockets px 1152,2624-1472,2752 (6 cells), 64,1408-128,1600 (3), plus 3 single-cell pockets.
**Do not disturb.** The eight merchants and their dialogs; Dabus; the Dustmen (faction presence); Grace/Morte quest NPCs.
**Ideas.** Ambient encounters in the big open floor (pickpockets, a stray beast, a fence) — the respawn design shows
the market is meant to churn; keep them neutral so merchant dialogs stay reachable.
**Unknown.** What AR0300Loop counts; the three pocket regions' purpose.

## AR0301 Alley of Dangerous Angles

| Field | Value |
|---|---|
| Files | ARE AR0301, WED AR0301, BCS AR0301 (changed in live: INI) |
| Size, exits | 2944x2176; → AR0300, AR0200, AR3012, AR3007a/b/c, AR3006d + 8 entrances |
| Script and variables | sets visited, 0301_Respawn_Good/Bad; reads Paid/Screwed, Nordom, Morte, Grace |
| Verdict | add_neutral — two open regions and a scripted gang war; quest dialogs protected |

**Who is here now.** 3 ARE actors + 33 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | Blackrose, Krystall, Rotten William | 1 each | (2244,386), (1338,1475), (1728,1280) | UNKNOWN | dialogs DGATHUG/BATHUG — quest givers |
| INI | RA gang (gathug1-3, ragefast1-2, rathug1-4, racler1) | 10 | INI points | UNKNOWN | faction RA, respawns |
| INI | DAS gang (dasguy1-3, dastif1, dasmag1, dascut1, dasthug1) | 7 | INI points | UNKNOWN | faction DAS, respawns |
| INI | merchants x4, townies, dabus, hivem x2 | 16 | INI points | UNKNOWN | respawns |

**Existing fights.** RA vs DAS gang clusters, script-controlled; the Good/Bad respawn globals pick the outcome.
**Space.** 2 regions, 1137/1564 cells; biggest px 0,0-2944,2176; pocket px 2624,1152-2752,1280.
**Do not disturb.** Blackrose/Krystall/Rotten William and their dialogs; the gang spawn globals.
**Ideas.** Neutral bystanders or a watcher in the open corner away from both gang clusters — the alley already has
traffic (merchants, townies); keep anything added out of the RA/DAS lines of sight.
**Unknown.** Which global decides Good vs Bad respawn (INFERRED: Paid/Screwed).

## AR0302 House of Vermin and Disease Control

| Field | Value |
|---|---|
| Files | ARE AR0302, WED AR0302, BCS AR0302 |
| Size, exits | 1088x960; → AR0303 |
| Script and variables | sets visited; reads Morte/Dakkon |
| Verdict | leave_alone — Phineas T. Lort scene |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | PHINEAS (Phineas T. Lort XXXI) | 1 | (504,348) | UNKNOWN | script 0302PHI…; CRE dialog (cre_full) |

**Existing fights.** None. **Space.** 1 region, 213/255 cells, px 0,0-1088,960.
**Do not disturb.** Lort. **Ideas.** None. **Unknown.** —

## AR0303 House of Vermin and Disease Control, Control Cellar

| Field | Value |
|---|---|
| Files | ARE AR0303, WED AR0303, no area BCS |
| Size, exits | 768x768; → AR0302 |
| Script and variables | none |
| Verdict | leave_alone — Thesik (wererat) scene with 5 items |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | THESIK (Wererat) | 1 | (296,348) | UNKNOWN | script 0303WRAT…; 5 items |

**Existing fights.** None. **Space.** 1 region, 126/144 cells, px 0,0-768,768.
**Do not disturb.** Thesik and the items. **Ideas.** None. **Unknown.** —

## AR0304 Small Dwelling

| Field | Value |
|---|---|
| Files | ARE AR0304, WED AR0304 |
| Size, exits | 832x768; → AR0305 |
| Script and variables | none |
| Verdict | leave_alone — single dweller |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | HIVEVAG4 (Hive Dweller) | 1 | (376,432) | UNKNOWN | script 0304THG… |

**Existing fights.** None. **Space.** 1 region, 119/156 cells, px 0,0-832,768.
**Do not disturb.** The dweller. **Ideas.** None. **Unknown.** —

## AR0305 Arlo's Kip

| Field | Value |
|---|---|
| Files | ARE AR0305, WED AR0305, BCS AR0305 |
| Size, exits | 1088x768; → AR0100, AR0400 |
| Script and variables | sets visited; reads Annah/Dakkon/Grace/Ignus/Morte/Nordom/Sold_* |
| Verdict | leave_alone — scene kip: Nestor, sleeping Baurier, bodyguards, trap script |

**Who is here now.** 5 ARE actors.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ARLO, NESTOR, BAURIER (sleeping), bodyguard x2 | 5 | scattered | UNKNOWN | dialogs/sleep scripts 0305* |

**Existing fights.** Bodyguards react on the scene (INFERRED from scripts).
**Space.** 1 region, 178/204 cells, px 0,0-1088,768.
**Do not disturb.** The whole kip scene. **Ideas.** None. **Unknown.** —

## AR0306A ? (Shilandra's room)

| Field | Value |
|---|---|
| Files | ARE AR0306A, WED AR0306 (shared), BCS AR0306 |
| Size, exits | 768x704; → AR0300 |
| Script and variables | AR0306 BCS: visited only |
| Verdict | leave_alone — single NPC room |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SHILAND (Shilandra) | 1 | (339,431) | UNKNOWN | script 0306SHIL…; CRE dialog (cre_full) |

**Existing fights.** None. **Space.** shares AR0306 mask (see AR0306B).
**Do not disturb.** Shilandra. **Ideas.** None. **Unknown.** IESDP name "?".

## AR0306B ? (empty room off the Marketplace)

| Field | Value |
|---|---|
| Files | ARE AR0306B, WED AR0306 (shared), no own BCS |
| Size, exits | 768x704; → AR0300 |
| Script and variables | none |
| Verdict | add — completely empty: 0 actors, 0 INI sections, 166 free cells, 2 containers |

**Who is here now.** Nobody.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** shares AR0306 mask: 2 regions; biggest 166 cells px 0,0-768,704 (see AR0306C line for grid).
**Do not disturb.** The two containers (verify contents first). **Ideas.** A quiet den or an ambush pair fits: empty,
off the main market loop, and the containers show the room is meant to be used.
**Unknown.** Container contents; IESDP name "?".

## AR0306C ? (empty room off the Marketplace)

| Field | Value |
|---|---|
| Files | ARE AR0306C, WED AR3005 (shared!), no own BCS |
| Size, exits | 832x704; → AR0300 |
| Script and variables | none |
| Verdict | add — empty: 0 actors, 0 INI sections, 1 container |

**Who is here now.** Nobody.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** WED AR3005 mask: 1 region, 143/208 cells, px 0,0-832,704.
**Do not disturb.** The one container. **Ideas.** Same as AR0306B: empty usable space between the market and the alleys.
**Unknown.** IESDP name "?"; why it uses WED AR3005.

## AR0400 Hive, Smoldering Corpse Area

| Field | Value |
|---|---|
| Files | ARE AR0400, WED AR0400, BCS AR0400 (changed in live: ARE BCS) |
| Size, exits | 4608x2304; → AR0300, AR0401, AR0402, AR0403, AR0404, AR0500 + 6 entrances |
| Script and variables | sets visited, Damsel_Ambush, Annah cutscene flag; reads Nordom/Morte/Sold_* |
| Verdict | add_neutral — 2114 free cells and 66 respawn sections; quest NPCs and the ambush protected |

**Who is here now.** 32 ARE actors + 66 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | MFTREE (Mourns-for-Trees), DAMSEL (Damsel), JHELAI, AMARYSSE + Starved Dogs (BARKING, SDTHUG4-6) + thugs/townies (THUGV1, THUGS1, HIVEH1C-H, THUGP1-2, TOUTHVD, GHM/GHF x7, THUGB1A-D x4, HARLOTD) | 32 | scattered | UNKNOWN | scripts 0400*; Damsel on ambush global |
| INI | 66 sections; composition in the packet file; respawn pattern mirrors AR0300 (INFERRED) | 66 | INI points | UNKNOWN | respawn globals per packet |

**Existing fights.** Damsel ambush on GLOBALDamsel_Ambush (trigger region in the ARE); Annah cutscene.
**Space.** 3 regions, 2114/2592 cells; biggest px 0,0-4608,2304; pockets px 3200,1920-3328,2048 and 1920,64-2048,192.
**Do not disturb.** Mourns-for-Trees/Damsel/Jhelai/Amarysse scenes; the Annah cutscene flag; the ambush trigger region.
**Ideas.** Neutral traffic in the two pocket regions or along the outer ring — the corpse area is a transit space
between three hubs, which is exactly where ambient encounters belong.
**Unknown.** Pocket region purposes; what Damsel_Ambush arms exactly.

## AR0401 Alley of Lingering Sighs, Leads to Pregnant Alley

| Field | Value |
|---|---|
| Files | ARE AR0401, WED AR0401, BCS AR0401 |
| Size, exits | 3712x1728; → AR0400, AR0405, AR0500 + 2 entrances; 8 doors |
| Script and variables | sets Dabus_Trap, visited; reads Pregnant_Quest, Sybil_Quest, Nordom, Morte |
| Verdict | leave_alone — Dabus + Sybil creation scenes, puzzle/trap/trigger regions, 8 doors |

**Who is here now.** 1 ARE actor (Dabus) + 0 INI creature sections; script creates Sybil x3.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ADABUS (Dabus) | 1 | (751,1120) | UNKNOWN | script 0401DABU…; CRE dialog (cre_full) |
| script | SYBIL x3 | 3 | CreateCreature on trigger | UNKNOWN | Sybil_Quest |

**Existing fights.** None; the regions are puzzle/trap/trigger, not combat.
**Space.** 11 regions, 1006/1566 cells; biggest px 0,0-3712,1728; eight pockets from 1 to 8 cells (corridors behind doors).
**Do not disturb.** Dabus trap, Sybil creation, the puzzle and trigger regions, the doors.
**Ideas.** None — every free cell here belongs to a puzzle or a scene.
**Unknown.** What the eight pocket regions gate.

## AR0402 Smoldering Corpse Bar

| Field | Value |
|---|---|
| Files | ARE AR0402, WED AR0402 (changed in live: ARE) |
| Size, exits | 2368x1856; → AR0400, AR0403 |
| Script and variables | no own BCS; ARE actors include party members |
| Verdict | leave_alone — bar scene: placed party members, Mercykiller patrons, Ebb respawn |

**Who is here now.** 17 ARE actors + 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BARKIS, ALAIS, ILQUIX, AETHEL (Aethelgrin), CANDRIA (Candrian), DAKKON, IGNUS, MOCHAI, O, TEGAR'IN | 10 | scattered in the bar | UNKNOWN | scripts 0402* (party members placed as actors) |
| ARE | SCMKRS (Mercykiller Patron) | 3 | (952,661), (996,501), (1096,650) | UNKNOWN | dialogs DMERKIL1-3 |
| ARE | SCMPAT, SCMPAT2, SCFPAT, SCFPAT2 (Smoldering Corpse Patron) | 4 | (752,601), (1555,841), (940,1307), (1583,875) | UNKNOWN | dialogs DSCPAT1-4 |
| INI | ebb (group could_be_dead, interval 15) | 1 | INI point | UNKNOWN | spawns EBB on enter if not dead |

**Existing fights.** None scripted in the clean data; the Mercykiller patrons' dialogs are the bar confrontation
(VERIFIED: DMERKIL1-3 attached; outcome UNKNOWN).
**Space.** 1 region, 932/1073 cells, px 0,0-2368,1856.
**Do not disturb.** The whole bar scene and the placed party members.
**Ideas.** None. **Unknown.** Whether SCMKRS dialogs turn hostile without player input.

## AR0403 Tenement of Thugs

| Field | Value |
|---|---|
| Files | ARE AR0403, WED AR0403 |
| Size, exits | 4608x3392; → AR0400, AR0402, AR0404; 60 doors |
| Script and variables | sets AR0403Tenement_Alarm, visited; reads Sybil_Quest, Nordom, Morte |
| Verdict | leave_alone — gang-held tenement: existing fights, trap regions, Sybil/Tiresias scenes |

**Who is here now.** 28 ARE actors + 0 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | TPAINT, PTHUG1, PTHUG2 (painter's thugs), TIRES (Tiresias), SYBIL, GDUL x2, BLND, HIVR, PAIN | 10 | scattered by room | UNKNOWN | scripts 0403* |
| ARE | Starved Dogs: SDTHUG/SDVET across script groups 0403GANG, 0403GNGB, 0403GGNG, 0403PROP; SDMAGE (0403MAGE); SDSENTRY (0403SENT) | 18 | room by room | UNKNOWN | gang scripts; alarm global on combat |

**Existing fights.** Three Starved Dog clusters (GANG/GNGB/GGNG) plus mage and sentinel escorts — the tenement's
whole design is fights (VERIFIED: script groups in the actor list).
**Space.** 26 regions, 3002/3816 cells; biggest px 0,0-4608,3392; 25 pockets of 1-9 cells (room corridors).
**Do not disturb.** Everything: gangs, alarm global, trap regions, Sybil/Tiresias scenes.
**Ideas.** None — adding anything here raises the difficulty of a scene that is already a fight sequence.
**Unknown.** Which cluster answers to the alarm.

## AR0404 Fell's Tattoo Parlor

| Field | Value |
|---|---|
| Files | ARE AR0404, WED AR0404, BCS AR0404 |
| Size, exits | 1856x1408; → AR0107, AR0400, AR0403 |
| Script and variables | sets visited, current area; reads nothing else |
| Verdict | leave_alone — Fell's single-NPC parlor |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | FELL | 1 | (928,704) | UNKNOWN | dialog DFELL |

**Existing fights.** None. **Space.** 1 region, 545/638 cells, px 0,0-1856,1408.
**Do not disturb.** Fell. **Ideas.** None. **Unknown.** —

## AR0405 Alley of Lingering Sighs, Pregnant Alley

| Field | Value |
|---|---|
| Files | ARE AR0405, WED AR0405, BCS AR0405 |
| Size, exits | 1344x960; → AR0401, AR0500 |
| Script and variables | sets visited; reads Pregnant_Quest, AR0500_Visited |
| Verdict | leave_alone — the pregnant-woman quest scene ("Face" trigger region) |

**Who is here now.** 0 actors, 0 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 2 regions, 259/315 cells; biggest px 0,0-1344,960; 1-cell pocket px 832,512-896,576.
**Do not disturb.** The Face trigger region and the Pregnant_Quest global; 2 containers.
**Ideas.** None — empty now, but the quest global means something spawns or moves here.
**Unknown.** What spawns on Pregnant_Quest (no actors in the clean game: INFERRED the scene is dialog/trigger only).

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q17 | cre.py does not decode the CRE attitude byte; every attitude/condition cell in area docs is UNKNOWN until it does | 1/3 |
| Q18 | What do AR0401's eight pocket regions and AR0300's three pockets gate? | 4 |
| Q19 | AR0100NoTalk and AR0300Loop: what do they gate/count? | 4 |
| Q20 | AR0400's 66 INI sections: composition and respawn global not yet read section by section | 4 |