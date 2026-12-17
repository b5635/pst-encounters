# Trash Warrens, Buried Village, Pharod, Undersigil

| Status | done |
|---|---|
| Stage | 3c |
| Built from | ARE, INI, BCS, DLG, search map; books for lore |
| Done when | every area here has a section from `templates/area_section.md`, a verdict, and a count of creatures by source (ARE, INI, script) |

Seed numbers from [area_index.csv](area_index.csv), clean game. "Live" = files changed in the owner's modded install.
Per-area data packets: `.cache/area_packets/AR0105_…_AR2000.txt` (regenerate with `tools/area_dump.py`);
walkable regions from `tools/map.py comp`.

**Note on attitude/condition:** `cre.py` does not decode the CRE attitude byte (Q17), so every "attitude" cell is
UNKNOWN except where an ARE/INI name states it.

| Area | Name (IESDP) | Size px | ARE actors | INI sections | Live | Verdict |
|---|---|---|---|---|---|---|
| AR0105 | Pharod's Vault | 3968x3776 | 0 | 0 |  | add_neutral |
| AR0108 | Trash Warrens | 4928x3584 | 47 | 0 |  | add_neutral |
| AR0109 | Buried Village | 4480x3456 | 10 | 17 | ARE | leave_alone |
| AR0110 | Pharod's Court | 3264x2432 | 1 | 0 |  | leave_alone |
| AR2000 | Undersigil | 5120x3840 | 6 | 0 |  | add_neutral |

## The region in short

The under-Hive chain: AR0108 (Trash Warrens) links Ragpicker's Square to AR0109 (Buried Village); the village is
the hub with twelve entrances (Ojo's house AR0106, the Seamstress AR0107, Pharod's Court AR0110, and exits to
AR1400, AR0903, AR3004B/C, AR3005A/B, AR3006C); Pharod's Court holds AR0110 and behind it AR0105 (Pharod's Vault);
AR2000 (Undersigil) sits below the rest, reached from AR0600 (VERIFIED: ARE entrances and travel regions). The
player comes here for Pharod and his vault, the village's guard/thug tension (Barr), and the Undersigil's worms and
horse (VERIFIED: ARE actors and BCS globals). Lore: who Pharod is and what the village owes him — UNKNOWN until
stage 7 reads `cage` and `eternal`.

## How it changes with the story

| Variable | Where set | Effect |
|---|---|---|
| `AR0108Trash_Warren_Spawn` | AR0108 BCS | arms the thug reinforcement spawn (7x CreateCreature TWThug1D-J) (VERIFIED) |
| `GLOBALBarr_Dead` | read by AR0109 INI grd5b | a sixth guard spawns when Barr dies (VERIFIED) |
| `GLOBALGate_Guard`, `AR0109Open_Door` | AR0109 BCS | village gate state (VERIFIED) |
| `GLOBALAnnah_Discovers_Pharod`, `GLOBALPharod_Quest` | AR0110 BCS reads | Pharod quest state (VERIFIED) |
| `GLOBALGame_Over` | AR0110 BCS sets | the court is where the game-over beat lives (VERIFIED) |
| `GLOBALNo_Cube_Here` | AR0105 BCS sets | the vault is where the Modron cube is not (VERIFIED; purpose UNKNOWN) |
| `AR2000Destroy_Cattys` + ai_changes AR2000CH | AR2000 BCS | Undersigil destruction state and an AI swap (VERIFIED) |

## Areas

## AR0105 Pharod's Vault

| Field | Value |
|---|---|
| Files | ARE AR0105, WED AR0105, BCS AR0105 |
| Size, exits | 3968x3776; ↔ AR0110 |
| Script and variables | sets visited/current/No_Cube_Here; reads visited/current |
| Verdict | add_neutral — completely empty of creatures (3375 free cells) but a story vault with 24 trigger regions and a portal |

**Who is here now.** Nobody; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| — | — | 0 | — | — | — |

**Existing fights.** None. **Space.** 1 region, 3375/3658 cells, px 0,0-3968,3776.
**Do not disturb.** The Portal Trigger region, the 23 other Trigger Point regions, the 10 containers and 12 items.
**Ideas.** Vermin only — rats or a single underground watcher in a corner far from the portal; the vault's emptiness
is the point, so anything added must be small and quiet.
**Unknown.** What the 24 trigger regions gate (Q21 class); what No_Cube_Here means for the Modron cube quest.

## AR0108 Trash Warrens

| Field | Value |
|---|---|
| Files | ARE AR0108, WED AR0108, BCS AR0108 |
| Size, exits | 4928x3584; → AR0101, AR0109, AR0108 (secret-room loop a/b) |
| Script and variables | sets Trash_Warren_Spawn; creates TWThug1D-J x7 on it |
| Verdict | add_neutral — open warrens with six thug clusters and rat packs; additions stay vermin-scale between clusters |

**Who is here now.** 47 ARE actors + 0 INI sections; 7 script-created (on the spawn global).

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | ANAMOLI (Anamoli) | 1 | (803,471) | UNKNOWN | scripts 0108GTHG/0108ANAM |
| ARE | BVCOLL (Collector) | 8 | (793-925,492-578), (3064-3189,1183-1221), (1874,2893) | UNKNOWN | scripts 0108GCOL/0108CMP1-2/0108HANE |
| ARE | BVTIEFF/BVTIEFM/BVTIEFM2 (Buried Villager) | 3 | (2787,1566), (3217-3224,1206-1243) | UNKNOWN | scripts 0108RFTF/0108CMP2 |
| ARE | BISH (Trash Warrens Thug) | 1 | (4055,2428) | UNKNOWN | script 0108BISH |
| ARE | TWTHUG1A-X (Trash Warrens Thug) | 24 | six clusters: (630-826,576-618), (2158-2253,1473-1481), (3401-3663,2749-2820), (4038-4363,2381-2630), (630-693,1736-1782) | UNKNOWN | dialogs DTHUGT1/T2, DTHUGS1, DTHUGB1-3; scripts 0108CMP1-6 |
| ARE | RAT (Cranium Rat) | 9 | (4215-4711,1540-1655) | UNKNOWN | script 0108GRAT |
| ARE | SPELRAT (Spell Rats) | 1 | (4297,1743) | UNKNOWN | script 0108SRAT |
| script | TWThug1D-J | 7 | CreateCreature on AR0108Trash_Warren_Spawn | UNKNOWN | reinforcement wave |

**Existing fights.** Six thug clusters (CMP1-6 script groups) plus the reinforcement wave; the rat pack is ambient
combat (VERIFIED: positions and script groups).
**Space.** 1 region, 3825/4312 cells, px 0,0-4928,3584.
**Do not disturb.** Anamoli and the collectors (quest-adjacent); the Southern Trap region (detectable); the secret
room loop (ToSecretRoom/BackToMain); the 5 containers and 17 items.
**Ideas.** More cranium rats or a single stray in the empty stretches between clusters — the warrens already carry
a rat pack (0108GRAT), so vermin read as native here; keep clear of the six clusters and the trap.
**Unknown.** What Anamoli's scene is; what the secret room holds.

## AR0109 Buried Village

| Field | Value |
|---|---|
| Files | ARE AR0109, WED AR0109, BCS AR0109; **changed in live install (ARE)** |
| Size, exits | 4480x3456; → AR0106, AR0107, AR0108, AR0110, AR1400, AR0903, AR3004B/C, AR3005A/B, AR3006C (12 entrances) |
| Script and variables | sets Gate_Guard, Open_Door; reads them |
| Verdict | leave_alone — village hub: guard/thug tension, Barr_Dead state, rail patrols, live install touches it |

**Who is here now.** 10 ARE actors + 17 INI sections; 0 script-created.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | BVTIEFM/BVTIEFF (Buried Villager couple) | 2 | (627-654,589) | UNKNOWN | scripts 0109GCPL/0109CPLM/F |
| ARE | BVCOLL (Collector), UHIR, RADINE, KUU | 4 | (2020-3541,1488-3002) | UNKNOWN | scripts 0109GCOL/0109UHIR/0109RADN |
| ARE | BVTHUG5-7 (Village Thug) | 3 | (2141-2186,1851-1882) | UNKNOWN | scripts 0109GTHG/0109THG5 |
| ARE | BARR (Barr) | 1 | (3733,2952) | UNKNOWN | scripts 0109GGD2/0109BARR |
| INI | bvguard1-5 (populate, int=75) | 5 | INI points | UNKNOWN | spec scripts 0109grd1-5; grd5b on GLOBAL::Barr_Dead |
| INI | bvthug1-3 (populate) | 3 | INI points | UNKNOWN | spec scripts 0109thug1-3 |
| INI | buriedm1-6 (populate) | 6 | INI points | UNKNOWN | spec scripts 0109bum1-6 |
| INI | rail1, rail2 (events, int=600) | 2 | (577,492), (640,492) | UNKNOWN | CRE list of 17 buried*/bvcoll; patrol or wave (UNKNOWN) |

**Existing fights.** Guard-vs-thug placement around Barr (INFERRED from positions and the Barr_Dead swap).
**Space.** 2 regions, 3500/3780 cells; biggest px 0,0-4480,3456; 1-cell pocket px 1088,1536.
**Do not disturb.** Uhir, Radine, Kuu, Barr, the couple; the gate regions; the rail sections; the live install's changes.
**Ideas.** None — the village is a social hub with a built-in tension arc and twelve doors.
**Unknown.** What rail1/rail2 actually spawn (17-CRE list with create=1); what the live install changed.

## AR0110 Pharod's Court

| Field | Value |
|---|---|
| Files | ARE AR0110, WED AR0110, BCS AR0110 |
| Size, exits | 3264x2432; ↔ AR0109, AR0105 |
| Script and variables | sets Annah_Discovers_Pharod, Game_Over; reads Pharod_Quest, AR0403_Visited |
| Verdict | leave_alone — Pharod alone in his court; the game-over beat lives here |

**Who is here now.** 1 ARE actor; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | PHAROD (Pharod) | 1 | (2184,841) | UNKNOWN | script 0110PHAR |

**Existing fights.** None. **Space.** 4 regions, 1593/1938 cells; biggest px 0,0-3264,2432; three 1-2-cell pockets.
**Do not disturb.** Pharod, Trigger Point 3, the Game_Over logic. **Ideas.** None.
**Unknown.** —

## AR2000 Undersigil

| Field | Value |
|---|---|
| Files | ARE AR2000, WED AR2000, BCS AR2000 |
| Size, exits | 5120x3840; ↔ AR0600 (two entrances) |
| Script and variables | sets AR2000Destroy_Cattys; ai_changes AR2000CH |
| Verdict | add_neutral — huge open plane, five worms and a horse; room for ambient encounters away from the worm cluster |

**Who is here now.** 6 ARE actors; 0 INI creature sections.

| Source | CRE | Count | Position | Attitude | Condition |
|---|---|---|---|---|---|
| ARE | WORM (Larval Worm) | 5 | (972-1064,719-799) | UNKNOWN | script 2000WRMS |
| ARE | HORSE (Sohmien) | 1 | (4908,2850) | UNKNOWN | no script; Horse Trigger region |

**Existing fights.** The worm cluster (VERIFIED: five actors in one pen); no scripted fight.
**Space.** 3 regions, 4441/4800 cells; biggest px 0,0-5120,3840; two 1-cell pockets at the top edge.
**Do not disturb.** Sohmien and the Horse Trigger region; Door Infotext; the 14 containers and 15 items; the 5 doors.
**Ideas.** The Undersigil is black-barbed country (lore UNKNOWN until stage 7): if anything is added it should be
small, few, and far from the worm pen and the horse — the emptiness reads as deliberate.
**Unknown.** What AR2000Destroy_Cattys destroys and when AR2000CH swaps in.

## Open questions

| Id | Question | Stage |
|---|---|---|
| Q25 | AR0109 rail1/rail2: a 17-CRE list with create=1 — patrol route, wave, or a parser artifact? | 1.2/4 |
| Q26 | AR0105's 24 Trigger Point regions and Portal Trigger: what do they gate? | 4 |
| Q27 | AR2000: what are "cattys" (AR2000Destroy_Cattys) and what does ai_changes AR2000CH swap? | 4 |