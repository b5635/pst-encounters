# Mortuary, Gathering Dust, Mausoleum

| Status | done |
|---|---|
| Stage | 3b |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR0200_…_AR0209.txt` (regenerate with `tools/area_dump.py`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR0200 | Hive, Mortuary Area | 3904x3840 | 54 | 33 | BCS | add_neutral |
| AR0201 | Mortuary, 1st floor | 4480x3584 | 6 | 14 |  | leave_alone |
| AR0202 | Mortuary, 2nd floor | 4352x3840 | 8 | 26 |  | leave_alone |
| AR0203 | Mortuary, 3rd floor | 3776x3584 | 6 | 26 |  | add_neutral |
| AR0205 | Gathering Dust Bar | 1792x1472 | 8 | 13 |  | leave_alone |
| AR0206 | Hive, Mortuary Area, Open Tomb | 832x896 | 0 | 0 |  | add_neutral |
| AR0207 | Mausoleum, 1st Section | 832x896 | 3 | 0 | ARE INI BCS | leave_alone |
| AR0208 | Mausoleum, 2nd Section | 4480x3520 | 1 | 29 |  | optional component |
| AR0209 | Mausoleum, Inner Sanctum | 1472x1152 | 1 | 6 |  | optional component |

## The region in short

One vertical slab plus a bar and a mausoleum chain. AR0200 is the street-level Mortuary yard (Dustman mourners,
the Post, Ingress, Death-of-Names, Pox, Baen the Sender, Sev'Tai, a placed Annah); AR0201/0202/0203 are its three
floors (skeleton and zombie workers, guards, the Gathering Dust Bar below at AR0205); AR0206 is the open tomb the
first floor's portal opens onto; AR0207/0208/0209 are the Mausoleum beyond AR0200's south-east exit (guardian
spirit, trap skeletons, Strahan Runeshadow in the Inner Sanctum). The player climbs here for the Mortuary alert
chain (`GLOBALMortuary_Alert_1/2/3`, one set per floor), Xachariah, Dhall/Ei-Vene/Vaxis on the 2nd floor and the
Fortress of Regrets portal that hangs off AR0202 (`to1200`, `anyone_activates`) (VERIFIED: BCS globals and ARE
travel regions). Lore: what the Dustmen believe and run here — UNKNOWN until stage 7 reads `eternal` and `cage`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `GLOBALMortuary_Alert`, `_1`, `_2`, `_3` | AR0200/0201/0202/0203 BCS | per-floor alert chain (VERIFIED) |
| `GLOBALEscape_Mortuary`, `GLOBALModron_Cube`, `GLOBALMortuary_Walkthrough` | AR0200 BCS | escape route, Modron cube, walkthrough flag (VERIFIED; effects UNKNOWN) |
| `GLOBALRespawn_0200/0201/0202/0203`, `GLOBAL0208_Respawn`, `GLOBAL0209_Respawn` | area BCSes | respawn gates for the INI sections |
| `GLOBALXachariah_Gutted` | read by AR0201 INI | Xachariah spawns only when gutted (VERIFIED) |
| `GLOBALVaxis_Leave`, `GLOBALBetray_Vaxis`, `GLOBALSoego`, `GLOBALPHAROD`, `GLOBALBD_Starting_Quests`, `GLOBALJOURNAL` | AR0202 BCS | 2nd-floor scene state (VERIFIED) |
| `AR02010201_Portal_Open`, `GLOBAL0202_DoorA/B_Opened` | AR0201/AR0202 BCS | portal and door states (VERIFIED) |
| `AR02050205_Morte`, `GLOBALKnow_Dustman_Bar` | AR0205 BCS | bar scene state (VERIFIED) |
| `AR02080208_Doomsday`, `GLOBAL0208_Trap_Spawn` | AR0208 BCS | mausoleum doom state and trap spawns (VERIFIED) |

## Areas

## AR0200 Hive, Mortuary Area

| Field | Value |
|---|---|
| Files | ARE AR0200, WED AR0200, BCS AR0200 (changed in live) |
| Size, exits | 3904x3840; → AR0100, AR0103, AR0201, AR0205, AR0206, AR0208, AR0300, AR0301, AR0306A, AR0400 (11 entrances) |
| Script and variables | sets alert/escape/Modron/walkthrough globals; reads Annah, Dakkon, Grace, Ignus, Morte, Nordom, Vhailor join flags |
| Verdict | add_neutral — 3039-cell open yard and 33 respawn sections; the named Dustmen and quest NPCs are protected |

**Who is here now.** 54 ARE actors + 33 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | POST (The Post), INGRESS, DEATHON (Death-of-Names), POX, BAEN (Baen the Sender), SEVTAI, QUENTIN, ANNAH (Tiefling) | 8 | yard corners | UNKNOWN | scripts 0200*; quest NPCs |
| ARE | DUSTMB, MOURN1-4, MMOURN (mourners) | 6 | (1149-1460, 1832-2990) | UNKNOWN | scripts 0200DM/MRN/MID |
| ARE | GHM1-3/GHF1-3 (Hive Dweller, sleep 05:30-17:30) | 25 | scattered | UNKNOWN | scripts 0200GH1-11 |
| ARE | THUGB1A-D (Hive Thug), TOUTHVB | 15 | scattered | UNKNOWN | scripts 0000NT / 0200TOUT |
| INI | dabus x5, harlots x6, dustmen x7, townies x6, thugs x7, events/dustmen x2 | 33 | INI points | UNKNOWN | respawn on GLOBAL::Respawn_0200 |

**Existing fights.** None scripted; the thug clusters carry combat scripts (UNKNOWN if they initiate).
**Space.** 5 regions, 3105/3660 cells; biggest px 0,0-3904,3840; pockets px 768,1344-1344,1792 (33 cells), 64,3712-1152,3840 (27), 1600,3264-1728,3392 (3).
**Do not disturb.** Death-of-Names, Pox, Baen, Sev'Tai, the placed Annah, the mourners; the PortalTrigger1 region (`reset_trap`).
**Ideas.** Ambient traffic in the 33-cell and 27-cell pockets and along the yard edges — the respawn design (33
sections) shows the yard expects churn; keep additions neutral and away from the quest-NPC corners.
**Unknown.** What the 18 "Trigger Point" regions gate; Modron_Cube and Escape_Mortuary effects.

## AR0201 Mortuary, 1st floor

| Field | Value |
|---|---|
| Files | ARE AR0201, WED AR0201, BCS AR0201 |
| Size, exits | 4480x3584; → AR0200, AR0202 (two stair pairs), AR0206 (Outside_Portal) |
| Script and variables | sets portal-open, alert_1, Respawn_0201; reads alert, walkthrough, AR0200/AR0206 visited |
| Verdict | leave_alone — Soego scene, giant skeletons, Xachariah, Deionarra vision, the portal |

**Who is here now.** 6 ARE actors + 14 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SOEGO (Soego) | 1 | (1326,2536) | UNKNOWN | script 0201SOEG |
| ARE | SKELG (Giant Skeleton) x4 | 4 | (1643-2899, 1291-1996) | UNKNOWN | script 0201GSKL |
| ARE | MRTGHOST (Mortuary Ghost) | 1 | (0,0) | UNKNOWN | flags invulnerable, has_seen_party |
| INI | 0201GD1/GD2 guards, 0201MD1 dustman, xach, zf114/zm732/zm1041 zombies, Deions (Deionarra) | 8 | INI points | UNKNOWN | respawn on GLOBAL::Respawn_0201; xach on GLOBAL::Xachariah_Gutted |
| INI | r_* mirrors x6 | 6 | events/repetitive int=36000 | UNKNOWN | timed re-spawn |

**Existing fights.** The four giant skeletons (VERIFIED: ARE actors with 0201GSKL).
**Space.** 3 regions, 3242/3920 cells; biggest px 0,0-4480,3584; two 1-cell pockets px 448,1408 and 512,1472.
**Do not disturb.** Soego, Xachariah, Deionarra, the Bier/Table/Drape/Plaque/Tomb/Gate/Pipe regions, Outside_Portal.
**Ideas.** None — every named feature here is a scene or a puzzle prop.
**Unknown.** What the portal opens (AR02010201_Portal_Open) and when.

## AR0202 Mortuary, 2nd floor

| Field | Value |
|---|---|
| Files | ARE AR0202, WED AR0202, BCS AR0202 |
| Size, exits | 4352x3840; → AR0201 (two pairs), AR0203 (two pairs), AR0206, AR1200 (Fort portal) |
| Script and variables | sets door-opened, BD_Starting_Quests, JOURNAL, alert_2, PHAROD, Vaxis_Leave, Respawn_0202; reads Betray_Vaxis, Soego |
| Verdict | leave_alone — Dhall/Ei-Vene/Vaxis scenes, placed Morte, the Fortress of Regrets portal, 23 containers |

**Who is here now.** 8 ARE actors + 26 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | DHALL (Dhall), EIVENE (Ei-Vene), VAXIS, MORTE (Morte placed) | 4 | (1330,1246), (3155,787), (3477,1649), (1447,2153) | UNKNOWN | scripts 0202DHAL/IVEN/VAXI |
| ARE | ZM782, ZM569, ZM825 (Zombie Worker) | 3 | (838-1242, 2595-2859) | UNKNOWN | scripts 0202Z* |
| ARE | MRTGHOST | 1 | (0,0) | UNKNOWN | invulnerable |
| INI | zf/zm zombie workers x13 | 13 | INI points | UNKNOWN | respawn on GLOBAL::Respawn_0202 |
| INI | r_zomb_* mirrors x13 | 13 | events/repetitive int=36000 | UNKNOWN | timed re-spawn |

**Existing fights.** None scripted; the zombie workers are labour, not guards (INFERRED from names/scripts).
**Space.** 4 regions, 3237/4080 cells; biggest px 0,0-4352,3840; three 1-cell pockets near px 3392,1856 / 4032,2112 / 3968,2176.
**Do not disturb.** Dhall, Ei-Vene, Vaxis, Morte; Fort_Portal_Trigger and the to1200 region (`anyone_activates`); Dhall's Book and Receiving Gate regions; the 23 containers.
**Ideas.** None — the floor is scene-dense and holds a planar exit.
**Unknown.** What PHAROD and BD_Starting_Quests feed; the Fort portal's activation condition.

## AR0203 Mortuary, 3rd floor

| Field | Value |
|---|---|
| Files | ARE AR0203, WED AR0203, BCS AR0203 |
| Size, exits | 3776x3584; → AR0202 (two pairs) |
| Script and variables | sets alert_3, Respawn_0203; reads alert, walkthrough |
| Verdict | add_neutral — storage floor with churning respawns and two big open regions; no quest NPCs |

**Who is here now.** 6 ARE actors + 26 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | S42, S748, S863, S996, S1221 (Skeleton Worker) | 5 | (739-2906, 917-2535) | UNKNOWN | scripts 0203SW1/SW2/WDEF |
| ARE | MRTGHOST | 1 | (0,0) | UNKNOWN | invulnerable |
| INI | 0203fd1/fd2, 0203md1-3 (Dustmen), zf/zm zombies x8 | 13 | INI points | UNKNOWN | respawn on GLOBAL::Respawn_0203 |
| INI | r_* mirrors x13 | 13 | events/repetitive int=36000 | UNKNOWN | timed re-spawn |

**Existing fights.** None scripted; the skeleton workers defend their stations (INFERRED from 0203WDEF).
**Space.** 6 regions, 2535/3304 cells; two big bands px 0,0-3776,2624 (1639 cells) and px 0,1728-3776,3584 (889); small pockets px 512,2112 (3), 3200,832 (2).
**Do not disturb.** The Furnace Mouth and Storage regions, the 20 containers and 19 items.
**Ideas.** A neutral intruder or a stray undead pair in the storage bands away from the five worker stations —
the floor has room and no scene to compete with.
**Unknown.** Whether 0203WDEF is defensive or patrol (script body not read here).

## AR0205 Gathering Dust Bar

| Field | Value |
|---|---|
| Files | ARE AR0205, WED AR0205, BCS AR0205 |
| Size, exits | 1792x1472; → AR0200 |
| Script and variables | sets AR02050205_Morte, Know_Dustman_Bar; reads visited/current |
| Verdict | leave_alone — faction bar: named Dustmen, Factor Emoric, the two zombie bodyguards |

**Who is here now.** 8 ARE actors + 13 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SERE (Sere the Skeptic), COPPER (Old Coppereyes), EMORIC (Factor Emoric), AWAIT (Awaiting-Death), MORTAI (Mortai Gravesend), NOROCHJ | 6 | bar floor | UNKNOWN | scripts 0205* |
| ARE | ZOMMBOU, ZOMMBOU2 (Zombie Bodyguard) | 2 | (524-628, 503-608) | UNKNOWN | scripts 0205ZB1/2 |
| INI | Dustfbar x3, Dustmbar x5, Zomfbar x3, Zommbar, Skelbar | 13 | INI points, enter trigger | UNKNOWN | spec-list spawns |

**Existing fights.** The bodyguards stand by Norochj (INFERRED from positions); no scripted fight.
**Space.** 1 region, 478/644 cells, px 0,0-1792,1472.
**Do not disturb.** All six named NPCs, the bodyguards, the Morte-related global.
**Ideas.** None — one room, one scene.
**Unknown.** What AR02050205_Morte gates.

## AR0206 Hive, Mortuary Area, Open Tomb

| Field | Value |
|---|---|
| Files | ARE AR0206, WED AR0206, BCS AR0206 |
| Size, exits | 832x896; ← AR0200, AR0201 (Outside_Portal), AR0202 (three entrances) |
| Script and variables | sets visited/current only |
| Verdict | add_neutral — empty tomb with two items and three trigger regions; nothing to compete with |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 1 region, 141/182 cells, px 0,0-832,896.
**Do not disturb.** The three Trigger Point regions and the 2 items in the 1 container.
**Ideas.** A quiet grave-robber or a single undead watcher fits an empty tomb reached by three doors — but check
the trigger regions first (Unknown).
**Unknown.** What Trigger Point 3/4/5 do.

## AR0207 Mausoleum, 1st Section

| Field | Value |
|---|---|
| Files | ARE AR0207, WED AR0207, no area script; **changed in live install (ARE, INI, BCS)** |
| Size, exits | 832x896; → AR0109 (Trigger Point 5) |
| Script and variables | none of its own |
| Verdict | leave_alone — already a fight room (two armored skeletons + a ghoul) and the owner's live install touches it |

**Who is here now.** 3 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | SKELAR (Armored Skeleton) x2 | 2 | (346,443), (520,594) | UNKNOWN | anim=None in the ARE (see Unknown) |
| ARE | GHOUL3 (Ghoul) | 1 | (525,502) | UNKNOWN | anim 0xF01A |

**Existing fights.** The room is the fight (VERIFIED: three hostile-looking undead placed together).
**Space.** 1 region, 128/182 cells, px 0,0-832,896.
**Do not disturb.** Everything; the live install's changes are the owner's.
**Ideas.** None.
**Unknown.** Why the two SKELAR actors carry anim=None; what the live install changed.

## AR0208 Mausoleum, 2nd Section

| Field | Value |
|---|---|
| Files | ARE AR0208, WED AR0208, BCS AR0208 |
| Size, exits | 4480x3520; → AR0200, AR0208 (self-loop a/b), AR0209 |
| Script and variables | sets Doomsday, 0208_Respawn, 0208_Trap_Spawn; creates GSpirit; reads the same |
| Verdict | changed by the optional Mausoleum component (owner, 2026-12-26; see [mausoleum_redo.md](../../encounters/mausoleum_redo.md)); otherwise leave_alone — trap corridors (MisTrap1-4, detectable), trap-skeleton spawns, the Doomsday state |

**Who is here now.** 1 ARE actor + 29 INI sections; 1 script-created (GSpirit).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | GSPIRIT (Guardian Spirit) | 1 | (983,580) | UNKNOWN | script 0208GRDS; also BCS-created |
| INI | skelw1/3/4/5 (skeleton workers) x23, skelg1 x2 | 25 | INI points | UNKNOWN | respawn on GLOBAL::0208_Respawn |
| INI | trap_skel_1-4 (SkelW1/3/4/5) | 4 | events/trap int=15 | UNKNOWN | on GLOBAL::0208_Trap_Spawn |

**Existing fights.** Trap skeletons on the trigger global plus 25 respawns — the section is designed as a fight.
**Space.** 2 regions, 3390/3850 cells; biggest px 0,0-4480,3520; pocket px 0,3008-3072,3520 (170 cells).
**Do not disturb.** MisTrap1-4 regions, the trap spawns, Doomsday, the 12 containers.
**Ideas.** None.
**Unknown.** What Doomsday changes in the section.

## AR0209 Mausoleum, Inner Sanctum

| Field | Value |
|---|---|
| Files | ARE AR0209, WED AR0209, BCS AR0209 |
| Size, exits | 1472x1152; → AR0208 |
| Script and variables | sets 0209_Respawn; reads it |
| Verdict | changed by the optional Mausoleum component (owner, 2026-12-26); otherwise leave_alone — Strahan Runeshadow's sanctum with skeleton respawns |

**Who is here now.** 1 ARE actor + 6 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | STRAHAN (Strahan Runeshadow) | 1 | (500,593) | UNKNOWN | script 0209NECR |
| INI | skelw1/3/4/5 x6 | 6 | INI points | UNKNOWN | respawn on GLOBAL::0209_Respawn |

**Existing fights.** None scripted; the respawns are the garrison (INFERRED).
**Space.** 3 regions, 360/414 cells; biggest px 0,0-1472,1152; pockets px 384,640-448,768 (2), 448,768-512,832 (1).
**Do not disturb.** Strahan and the sanctum. **Ideas.** None. **Unknown.** —

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q21 | AR0200's 18 "Trigger Point" regions and AR0205/AR0206's: what do they gate? | 4 |
| Q22 | AR0207's two SKELAR actors carry anim=None in the ARE — invalid animation id or a parser gap? | 1.4/3 |
| Q23 | What did the owner's live install change in AR0207 (ARE, INI, BCS)? | 2/8 |
| Q24 | `GLOBALModron_Cube` and `GLOBALEscape_Mortuary`: what do they do? | 4 |