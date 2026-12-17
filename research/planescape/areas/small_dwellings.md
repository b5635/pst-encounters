# Small dwellings and the Dream World

| Status | done |
|---|---|
| Stage | 3k |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR3001_AR3006A_AR3017.txt` (regenerate with `tools/area_dump.py digest`);
the dwelling actors were listed straight from the ARE json cache. Walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR3001 | Small Dwelling (looks like barracks, Curst) | 1920x1600 | 0 | 8 |  | leave_alone |
| AR3002A | Small Dwelling (in Sigil, Hive Marketplace) | 832x704 | 1 | 0 |  | leave_alone |
| AR3003 | Small Dwelling (In Sigil, Hive Marketplace,#2) | 832x704 | 1 | 0 |  | leave_alone |
| AR3004A | Small Dwelling (In Sigil, Ragpicker's Square, w/many Rats) | 832x704 | 5 | 0 |  | leave_alone |
| AR3004B | Small Dwelling (Buried Village) | 832x704 | 1 | 0 |  | leave_alone |
| AR3004C | Small Dwelling (Buried Village) | 832x704 | 0 | 0 |  | add_neutral |
| AR3005A | Small Dwelling (Buried Village, #2, w/many Rats) | 832x704 | 6 | 0 |  | leave_alone |
| AR3005B | ? | 832x704 | 1 | 0 |  | leave_alone |
| AR3005C | ? | 832x704 | 0 | 0 |  | add_neutral |
| AR3006A | Small Dwelling (In Sigil, Ragpicker's Square, #2, Portal Trap) | 832x704 | 0 | 3 |  | leave_alone |
| AR3006C | Small Dwelling (Buried Village, #3, Quint's Home) | 832x704 | 1 | 0 |  | leave_alone |
| AR3006D | Small Dwelling (Alley of Dangerous Angles, Aola's Home) | 832x704 | 1 | 0 |  | leave_alone |
| AR3007A | Small Dwelling (Alley of Dangerous Angles, #2, Gamlin's Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3007B | Small Dwelling (Alley of Dangerous Angles, #2) | 640x512 | 0 | 0 |  | add_neutral |
| AR3007C | Small Dwelling (Alley of Dangerous Angles, #2, Hive Dweller's Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3008A | Small Dwelling (In Sigil, Ragpicker's Square, #3) | 640x512 | 0 | 0 |  | add_neutral |
| AR3008B | Small Dwelling (In Sigil, Clerk's Ward, Boot Shiner's Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3008C | Small Dwelling (In Sigil, Clerk's Ward) | 640x512 | 0 | 0 |  | add_neutral |
| AR3008D | Small Dwelling (In Sigil, Clerk's Ward, Aspiring Sensate Artists' Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3008E | Small Dwelling (In Sigil, Clerk's Ward, Lazy Scribe's Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3008F | Small Dwelling (In Sigil, Clerk's Ward, Harlot's Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3009 | Small Dwelling (In Sigil, Smoldering Corpse Area, Ku'atraa's Home [1st guy in FedEx quest]) | 1472x1152 | 1 | 0 |  | leave_alone |
| AR3010A | Small Dwelling (In Sigil, Ragpicker's Square, #4, Jarym's Home) | 640x512 | 1 | 0 |  | leave_alone |
| AR3010B | Small Dwelling (In Curst) | 640x512 | 0 | 0 |  | add_neutral |
| AR3011A | Small Dwelling (In Curst, #2) | 640x512 | 0 | 0 |  | add_neutral |
| AR3011B | Small Dwelling (In Curst, #2) | 640x512 | 0 | 0 |  | add_neutral |
| AR3011C | Small Dwelling (In Curst, #2) | 640x512 | 0 | 0 |  | add_neutral |
| AR3012 | Small Dwelling (In Sigil, Alley of Dangerous Angles, #3, Rauk's Home [Lim-lim of doom quest]) | 1280x1088 | 6 | 0 |  | leave_alone |
| AR3017 | The Dream World | 4160x3328 | 1 | 20 |  | leave_alone |

## The region in short

Twenty-eight small dwellings and one dream. The dwellings are single-room houses hung off the wards: two in the
Hive Marketplace (AR3002A/AR3003 → AR0300), five in Ragpicker's Square (AR3004A, AR3006A, AR3008A, AR3010A →
AR0101/AR0109), six in the Clerk's Ward (AR3008B-F → AR0600), five in the Alley of Dangerous Angles (AR3006D,
AR3007A-C, AR3012 → AR0301), one in the Smoldering Corpse Area (AR3009 → AR0400), six in the Buried Village
(AR3004B/C, AR3005A-C, AR3006C → AR0109/AR0401) and four in Curst (AR3001, AR3010B, AR3011A-C → AR0700/AR0701).
The Dream World (AR3017) hangs off the Godsmen Foundry (AR0502) and is reached only in dreams (VERIFIED: ARE
exits, travel regions). The player comes here for named NPCs (Quint, Aola, Gamlin, Rauk, Ku'atraa, Jarym), the
Vlask portal trap, the rat nests, and the dream sequence. Lore: who lives in these rooms — UNKNOWN until stage 7
reads `cage`, `uncaged` and `eternal`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `GLOBALSpawn_Vlask`, `GLOBALSpawn_Vlask_Once` | AR3006A BCS; INI specs read | the Vlask gang portal trap (VERIFIED) |
| `GLOBALAR3017_Visited`, `GLOBALCurrent_Area` | AR3017 BCS | the dream-world visit flag (VERIFIED) |
| bracketed spec lists `[0.0.0.0.0.0.21/90-96]` | AR3001 INI (8 CrstGrd enter spawns) | same class as Q45 (AR1201) — per-party-member or per-index spawns (VERIFIED pattern) |

## Areas

## AR3001 Curst barracks dwelling

| Field | Value |
|---|---|
| Files | ARE AR3001, WED AR3001, no area script |
| Size, exits | 1920x1600; ↔ AR0701 |
| Script and variables | none |
| Verdict | leave_alone — a guard barracks: eight CrstGrd enter-spawns on bracketed specs |

**Who is here now.** Nobody placed; 8 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | CrstGrd x8 (spec [0.0.0.0.0.0.21], [0.0.0.0.0.0.90-96]) | 8 | enter points | UNKNOWN | enter/int=1 (Q45 class) |

**Existing fights.** None placed; the guards arrive on entry (INFERRED).
**Space.** 8 regions, 591/750 cells; biggest px 0,0-1920,1600; pockets 15/6/3 cells.
**Do not disturb.** The eight enter-spawn points; the barracks furniture regions.
**Ideas.** None — the room is a guard post.
**Unknown.** What the bracketed specs index (Q45).

## AR3002A / AR3003 Hive Marketplace dwellings

| Field | Value |
|---|---|
| Files | ARE AR3002A (WED AR3002), AR3003 (WED AR3003); scripts AR3002A/AR3003 |
| Size, exits | 832x704 each; both → AR0300 |
| Script and variables | none beyond visited/current |
| Verdict | leave_alone — one hive dweller each, thug scripts (3002ATHG, 3003THG) |

**Who is here now.** 1 ARE actor each.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | HIVEVAG6 (AR3002A), HIVEVAG5 (AR3003) | 2 | each room | UNKNOWN | scripts 3002ATHG/3003THG |

**Existing fights.** None. **Space.** 143 walkable cells each.
**Do not disturb.** The two dwellers. **Ideas.** None. **Unknown.** —

## AR3004A / AR3005A Rat dwellings

| Field | Value |
|---|---|
| Files | ARE AR3004A (WED AR3004, no script), AR3005A (WED AR3005, no script) |
| Size, exits | 832x704 each; AR3004A → AR0101, AR3005A → AR0109 |
| Script and variables | none |
| Verdict | leave_alone — rat nests: five and six cranium rats are the residents |

**Who is here now.** 5 and 6 ARE actors.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | RAT (Cranium Rat) x5 (3004ARAT) / x6 (3005ARAT) | 11 | each room | UNKNOWN | rat scripts |

**Existing fights.** The rat nests are the ambient fight (INFERRED).
**Space.** 143 walkable cells each.
**Do not disturb.** The rats — they are the room's identity. **Ideas.** None. **Unknown.** —

## AR3004B/C, AR3005B/C, AR3006C Buried Village dwellings

| Field | Value |
|---|---|
| Files | ARE AR3004B/C (WED AR3004), AR3005B/C (WED AR3005), AR3006C (WED AR3006) |
| Size, exits | 832x704 each; → AR0109 (AR3005C → AR0401, Dabus's room) |
| Script and variables | none beyond visited/current |
| Verdict | AR3004B/AR3005B/AR3006C leave_alone (named villagers); AR3004C/AR3005C add_neutral (empty shells) |

**Who is here now.** 1 villager each in B/B/C; none in the two empty shells.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BURIEDF1 (AR3004B, 3004BTHG), BURIEDM1 (AR3005B, 3005BTHG), QUINT (AR3006C, Quint, 3006QUNT) | 3 | each room | UNKNOWN | villager scripts |
| — | AR3004C, AR3005C | 0 | — | — | empty |

**Existing fights.** None. **Space.** 143 walkable cells each.
**Do not disturb.** Quint (the buried-village quest NPC), the two villagers; AR3005C's door to AR0401.
**Ideas.** The two empty shells (AR3004C, AR3005C) take one quiet inhabitant at most — they are unoccupied houses
in a village of one-room homes.
**Unknown.** —

## AR3006A Ragpicker's Square portal trap

| Field | Value |
|---|---|
| Files | ARE AR3006A, WED AR3006, BCS AR3006A |
| Size, exits | 832x704; ↔ AR0101 |
| Script and variables | sets Spawn_Vlask, Spawn_Vlask_Once |
| Verdict | leave_alone — the Vlask gang trap: three enter-spawns on Spawn_Vlask |

**Who is here now.** Nobody placed; 3 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | vlask, vthug1, vthug2 | 3 | INI points | UNKNOWN | events/int=15 on GLOBAL::Spawn_Vlask (vlask_gang) |

**Existing fights.** The Vlask gang arrival is the fight (VERIFIED: INI group vlask_gang).
**Space.** 1 region, 119/143 cells, px 0,0-832,704.
**Do not disturb.** The trap trigger, the 1 container and 1 item. **Ideas.** None. **Unknown.** —

## AR3006D / AR3007A-C Alley of Dangerous Angles dwellings

| Field | Value |
|---|---|
| Files | ARE AR3006D (script AR3006D), AR3007A/B/C (WED AR3007, no scripts) |
| Size, exits | 832x704 (AR3006D), 640x512 (AR3007A-C); all → AR0301 |
| Script and variables | none beyond visited/current |
| Verdict | AR3006D/AR3007A/AR3007C leave_alone (named residents); AR3007B add_neutral (empty shell) |

**Who is here now.** 1 named resident each in three rooms; none in AR3007B.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | AOLA (Aola, 3006AOLA), GAMLIN (Gamlin, 3007GMLN), HAODA (Hive Dweller, 3007HAOD) | 3 | each room | UNKNOWN | resident scripts |
| — | AR3007B | 0 | — | — | empty |

**Existing fights.** None. **Space.** 143 (AR3006D) / 110 (AR3007A-C) walkable cells.
**Do not disturb.** Aola, Gamlin, Haoda. **Ideas.** AR3007B takes one quiet inhabitant at most. **Unknown.** —

## AR3008A-F Clerk's Ward dwellings

| Field | Value |
|---|---|
| Files | ARE AR3008A-F (WED AR3008 shared, no scripts) |
| Size, exits | 640x512 each; all → AR0600 |
| Script and variables | none |
| Verdict | AR3008B/D/E/F leave_alone (named residents); AR3008A/C add_neutral (empty shells) |

**Who is here now.** 1 named resident each in four rooms; none in AR3008A/C.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BOOTSHNR (Boot-Shiner, 3008BTSR), ARTIST (Aspiring Sensate Artist, 3008CRAR), LZSCRIBE (Lazy Scribe, 3008LZSB), UCHO1 (Harlot, 3008UCHO) | 4 | each room | UNKNOWN | resident scripts |
| — | AR3008A, AR3008C | 0 | — | — | empty |

**Existing fights.** None. **Space.** 110 walkable cells each.
**Do not disturb.** The four residents — the Clerk's Ward's working-class colour.
**Ideas.** AR3008A/C take one quiet inhabitant at most. **Unknown.** —

## AR3009 Ku'atraa's home

| Field | Value |
|---|---|
| Files | ARE AR3009, WED AR3009, no script |
| Size, exits | 1472x1152; ↔ AR0400 |
| Script and variables | none |
| Verdict | leave_alone — Ku'atraa, the first guy in the FedEx quest |

**Who is here now.** 1 ARE actor.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | KUATRAA (Ku'atraa) | 1 | home | UNKNOWN | script 3009KUAT |

**Existing fights.** None. **Space.** larger than the other dwellings (1472x1152).
**Do not disturb.** Ku'atraa and the FedEx-quest link to AR0400. **Ideas.** None. **Unknown.** —

## AR3010A / AR3010B / AR3011A-C Jarym's home and the empty Curst dwellings

| Field | Value |
|---|---|
| Files | ARE AR3010A (WED AR3010), AR3010B/AR3011A/B/C (WED AR3010/AR3011), no scripts |
| Size, exits | 640x512 each; AR3010A → AR0101, the rest → AR0700 |
| Script and variables | none |
| Verdict | AR3010A leave_alone (Jarym); AR3010B/AR3011A-C add_neutral (empty shells) |

**Who is here now.** 1 actor in AR3010A; none in the four empty rooms.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | JARYM (Jarym) | 1 | home | UNKNOWN | script 3010JARM |
| — | AR3010B, AR3011A/B/C | 0 | — | — | empty |

**Existing fights.** None. **Space.** 110 walkable cells each.
**Do not disturb.** Jarym; the four Curst doors.
**Ideas.** The four empty Curst rooms take one quiet inhabitant at most — Curst houses are occupied in the town's
own logic, so an empty shell reads as a vacant or hidden room.
**Unknown.** —

## AR3012 Rauk's home (Lim-lim of doom)

| Field | Value |
|---|---|
| Files | ARE AR3012, WED AR3012, no script |
| Size, exits | 1280x1088; ↔ AR0301 |
| Script and variables | none |
| Verdict | leave_alone — Rauk and five mage-in-training apprentices |

**Who is here now.** 6 ARE actors.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | RAUK (Rauk) | 1 | home | UNKNOWN | script 3012RAUK |
| ARE | APPRENT1-5 (Mage-in-Training) | 5 | home | UNKNOWN | scripts 3012APR1-5 |

**Existing fights.** None placed; the apprentices are the scene (INFERRED).
**Space.** larger dwelling (1280x1088).
**Do not disturb.** Rauk and the apprentices; the Lim-lim of doom quest link. **Ideas.** None. **Unknown.** —

## AR3017 The Dream World

| Field | Value |
|---|---|
| Files | ARE AR3017, WED AR3017, BCS AR3017 |
| Size, exits | 4160x3328; reached from AR0502 (the foundry) only in dreams |
| Script and variables | sets visited/current |
| Verdict | leave_alone — the dream: one Pillar of Skulls and twenty enter-spawn dream vignettes on five dream triggers |

**Who is here now.** 1 ARE actor + 20 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | PILLAR (Pillar of Skulls) | 1 | (3207,886) | UNKNOWN | no script |
| INI | Trigit x3 (Trig1-3), AbishaR x2, Lemure x3 | 8 | enter points | UNKNOWN | enter/int=1 on Trig/Abishi/Lemure specs |
| INI | dream citizens x12 (crstmal, lwcusf/m/m2/m3, crstfem, chosmage, colthug, cwmimef1, barih, lwtiefm, lwtieff) | 12 | enter points | UNKNOWN | enter/int=1 on named dream specs |

**Existing fights.** None — the dream vignettes are memories, not combat (INFERRED from the spec names).
**Space.** 1 region, 3380/3380 cells (fully open), px 0,0-4160,3328.
**Do not disturb.** the five dream_1-5 trigger regions; the Pillar.
**Ideas.** None — the dream is a scripted sequence.
**Unknown.** What the dream_1-5 triggers play (stage 4 DLG work).

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q49 | The eight empty dwelling shells (AR3004C, AR3005C, AR3007B, AR3008A/C, AR3010B, AR3011A-C): locked, unused, or reachable? (No containers, no actors, no scripts) | 1.1/3 |
| Q50 | AR3017: what do the five dream_1-5 trigger regions play, and who reads the dream specs? | 4 |