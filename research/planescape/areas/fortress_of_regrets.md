# Fortress of Regrets

| Status | done |
|---|---|
| Stage | 3i |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR1200_…_AR1204.txt` (regenerate with `tools/area_dump.py digest`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR1200 | Fortress of Regrets, Entrance | 4672x2368 | 1 | 0 |  | leave_alone |
| AR1201 | Fortress of Regrets, Main Hall | 5120x3840 | 0 | 45 |  | leave_alone |
| AR1202 | Fortress of Regrets, Crystal Room ("Trial of Impulse") | 1856x1920 | 0 | 2 |  | leave_alone |
| AR1203 | Fortress of Regrets, Incarnation Room ("Maze of Reflections") | 1792x1408 | 3 | 1 |  | leave_alone |
| AR1204 | Fortress of Regrets, Fortress Roof (TTO's area) | 2560x2048 | 0 | 0 |  | leave_alone |

## The region in short

The endgame dungeon, reached only from the Mortuary (AR0202's Fortress of Regrets portal → AR1200, the mortuary doc).
AR1200 (Entrance) holds Deionarra; AR1201 (Main Hall) is the shadow army and the Ignus/Vhailor battle staging with
28 clock, machine and info-trigger regions; AR1202 (Crystal Room, "Trial of Impulse") is where Ignus and Vhailor are
created; AR1203 (Incarnation Room, "Maze of Reflections") holds the three Incarnations and a Deionarra beat; AR1204
(Fortress Roof, "TTO's area") is the ending cutscene stage that reads Absorb and Quit_Game (VERIFIED: ARE entrances,
travel regions, BCS globals). The player comes here to finish the game. Lore: what the Fortress is and whose regrets
it holds — UNKNOWN until stage 7 reads `eternal`, `conflict` and `cage`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `GLOBALModron_Cube`, `GLOBALStinger_Sound_1200` | AR1200 BCS | the cube marker and the entrance stinger (VERIFIED) |
| `GLOBAL1201_Shadow_1`…`_5` | AR1201 BCS; INI specs read | the five shadow waves (int=900) (VERIFIED) |
| `GLOBAL1202_Ignus_Created`, `GLOBAL1202_Vhailor_Created` | AR1201 BCS; AR1202 INI specs read | the Ignus and Vhailor battles (VERIFIED) |
| `GLOBALFortress_Ignus`, `Fortress_Vhailor`, `Fortress_Ignus_Battle`, `Fortress_Vhailor_Battle` | AR1201 BCS sets; AR1202/AR1204 BCS reads | battle state (VERIFIED) |
| `GLOBALDead_Truce`, `GLOBALDeath`, `GLOBALMachine` | AR1201 BCS reads | truce, Death and the machine gates (VERIFIED) |
| `GLOBAL1203_Deionarra` | AR1203 BCS; INI spec reads | the Deionarra beat in the Incarnation Room (VERIFIED) |
| `GLOBAL1204_Absorb_Cutscene`, `GLOBALAbsorb`, `GLOBALQuit_Game`, `GLOBALFortress_Annah/Dakkon/Grace/Morte/Nordom/Party_Roof` | AR1204 BCS | the ending: who is on the roof and the absorb cutscene (VERIFIED) |
| `GLOBALNo_Cube_Here` | AR1201-1204 BCS | the cube's absence markers (VERIFIED) |

## Areas

## AR1200 Fortress of Regrets, Entrance

| Field | Value |
|---|---|
| Files | ARE AR1200, WED AR1200, BCS AR1200 |
| Size, exits | 4672x2368; ↔ AR0202 (Mortuary portal), AR1201 |
| Script and variables | sets visited/current/Modron_Cube/Stinger_Sound_1200 |
| Verdict | leave_alone — Deionarra's scene at the fortress door |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | DEIONS (Deionarra) | 1 | (3962,2101) | UNKNOWN | script 1200DEIO |

**Existing fights.** None. **Space.** 1 region, 2611/2701 cells, px 0,0-4672,2368.
**Do not disturb.** Deionarra, the DoorTrigger, the Mortuary portal link.
**Ideas.** None — the entrance is a single-NPC scene.
**Unknown.** —

## AR1201 Fortress of Regrets, Main Hall

| Field | Value |
|---|---|
| Files | ARE AR1201, WED AR1201, BCS AR1201 |
| Size, exits | 5120x3840; ↔ AR1200, AR1202 |
| Script and variables | sets the five shadow globals, Ignus/Vhailor created and battle flags; reads Dead_Truce, Death, Machine |
| Verdict | leave_alone — the shadow army: 45 INI sections, 28 clock/machine/info-trigger regions |

**Who is here now.** Nobody placed; 45 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | fortshad enter_spawn x24 (spec = bracketed party-index lists) | 24 | enter points | UNKNOWN | enter/int=1; specs [0.0.0.0.0.0.21], [0.0.0.0.0.0.90-124] (Q45) |
| INI | fortshad spawn x15 (waves 1-5) | 15 | INI points | UNKNOWN | events/int=900 on 1201_Shadow_1-5 |
| INI | shadow3 x7 (dakkon_cut_spawn) | 7 | INI points | UNKNOWN | events/int=15 on GLOBAL::Spawn_Dakkon_Shadow |
| INI | fortshad ORPHAN x9 | 9 | INI points | UNKNOWN | orphan sections, no trigger |

**Existing fights.** The five shadow waves and the Dakkon cut spawn are the fights (VERIFIED: INI groups spawn/dakkon_cut_spawn).
**Space.** 7 regions, 4178/4800 cells; biggest px 0,0-5120,3840; pockets 6/2/2 cells.
**Do not disturb.** The 28 DClock/DMack/Info Trigger regions, the Machine and Death gates.
**Ideas.** None — the hall is a scripted battle staging.
**Unknown.** What the bracketed spec lists index (Q45, same class as Q25).

## AR1202 Fortress of Regrets, Crystal Room ("Trial of Impulse")

| Field | Value |
|---|---|
| Files | ARE AR1202, WED AR1202, BCS AR1202 |
| Size, exits | 1856x1920; ↔ AR1201 |
| Script and variables | sets visited/current/No_Cube_Here; reads Fortress_Ignus/Vhailor_Battle |
| Verdict | leave_alone — the Trial of Impulse: Ignus and Vhailor are created here |

**Who is here now.** Nobody placed; 2 INI sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| INI | IgnusF | 1 | enter point | UNKNOWN | enter/int=1 on 1202_Ignus_Created |
| INI | VhailF | 1 | enter point | UNKNOWN | enter/int=1 on 1202_Vhailor_Created |

**Existing fights.** The Ignus and Vhailor battles are the fights (VERIFIED: INI specs + battle globals).
**Space.** 2 regions, 742/870 cells; biggest px 0,0-1856,1920; 1-cell pocket px 1408,1088-1472,1152.
**Do not disturb.** Cloud_trigger and the Info Trigger regions; the 2 containers and 5 items.
**Ideas.** None. **Unknown.** —

## AR1203 Fortress of Regrets, Incarnation Room ("Maze of Reflections")

| Field | Value |
|---|---|
| Files | ARE AR1203, WED AR1203, BCS AR1203 |
| Size, exits | 1792x1408; no exits (one-way scene) |
| Script and variables | sets 1203_Deionarra, visited/current/No_Cube_Here |
| Verdict | leave_alone — the three Incarnations and the Deionarra beat |

**Who is here now.** 3 ARE actors + 1 INI section.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | INCAR1-3 (Incarnation One/Two/Three) | 3 | (549-1176, 382-754) | UNKNOWN | scripts 1203INC1-3 |
| INI | DeionS | 1 | INI point | UNKNOWN | events/int=15 on 1203_Deionarra |

**Existing fights.** None placed; the Incarnations are the scene (INFERRED).
**Space.** 1 region, 585/616 cells, px 0,0-1792,1408.
**Do not disturb.** The Incarnations, Info Trigger One. **Ideas.** None. **Unknown.** —

## AR1204 Fortress of Regrets, Fortress Roof (TTO's area)

| Field | Value |
|---|---|
| Files | ARE AR1204, WED AR1204, BCS AR1204 (21 blocks — the largest BCS in the batch) |
| Size, exits | 2560x2048; ↔ AR1202 |
| Script and variables | sets 1204_Absorb_Cutscene and the six Fortress_Party globals; reads Absorb, Quit_Game, the battle flags |
| Verdict | leave_alone — the ending roof: the absorb cutscene and the party state |

**Who is here now.** Nobody placed; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 1 region, 1220/1280 cells, px 0,0-2560,2048.
**Do not disturb.** Spawn_Trans, the absorb cutscene globals. **Ideas.** None.
**Unknown.** What "TTO's area" means in the IESDP name (The Nameless One?).

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q45 | AR1201's bracketed spec lists ([0.0.0.0.0.0.N], N=21, 90-124): what do they index? Same class as Q25 (AR0109 rails) and AR1900's spec=50 | 1.2/4 |
| Q46 | AR1201's nine ORPHAN fortshad sections: dead sections or a fallback wave? | 1.2 |