# Scope

| Status | done |
|---|---|
| Stage | 12 |
| Built from | all stages |
| Done when | it answers "What does PST actually need?" (brief 16 A) |

Brief 16 A asks six questions; the five sections below answer all six (the "where are additional
enemies appropriate" question is answered inside "Areas with room" and "Where neutral life beats
more fights"). All area counts are the stage-3 verdicts, VERIFIED in the area docs and tabulated in
[../encounters/area_encounter_coverage.md](../encounters/area_encounter_coverage.md).

## Underpopulated areas

Two kinds of underpopulation, both VERIFIED in the stage-3 area docs:

- **Empty by construction (9 `add` rooms, 0 actors today):** the two maze rooms AR0306B/AR0306C
  (1-2 containers each), the forge room AR0513 (1 container), the four foundry bookshelf rooms
  AR3013A-D (5 containers each), and the two empty crypts AR1402/AR1403 (3 trap regions +
  containers; spike traps). These rooms were built and left empty — do_not_touch Table A protects
  their containers and traps.
- **Sparse by design but story-occupied (the `add_neutral` thin spots):** the sealed crypt AR1405
  (0 actors, 13 trigger regions), the Open Tomb AR0206, the silo AR0705, the Undersigil AR2000,
  the Curst villager spot AR0903, and the nine small-dwelling shells AR3004C/AR3005C/AR3007B/
  AR3008A/AR3008C/AR3010B/AR3011A-C (Q49 open). Plus the 64 Rubikon maze rooms AR1301-AR1364 —
  walkable, empty, three shared layouts (rubikon.md); the four special modron rooms stay out.

## Areas with room

35 areas carry the `add_neutral` verdict — room exists, density is low. The candidates place 26
encounters across them and the 9 `add` rooms; the other 26 `add_neutral` areas keep their
clean-game density, because **room is not a need** (PLAN ground rule 8: not every area needs more).
Where additional enemies are appropriate: the `add` rooms (the enemies are the reason the room
exists — crypt custodian, spike gallery, nest, squat, bookshelf strays) and the night/dungeon
thin spots (Brothel cellar, Undersigil). Where they are not: anywhere a Table B protect list or a
named scene stands — that is the 100 `leave_alone` areas below.

## Areas to leave alone

100 areas are `leave_alone`, each with the area doc's own reason (the per-area table in
[../encounters/area_encounter_coverage.md](../encounters/area_encounter_coverage.md) and the
protection lists in [../planescape/story/do_not_touch.md](../planescape/story/do_not_touch.md)).
The pattern across the 100:

- **Named-NPC and scene-dense areas** — quest hubs (AR0101 Marrow-Friend/Yellow-Fingers/Nodd/
  Ratbone), single-NPC scenes (AR0102 Old Mebbeth), markets (AR0300's eight merchants + Dabus +
  Dustmen + Grace/Morte), prison (AR0702's 55 guards + Vhailor + 17 prisoners), Curst streets
  (64/63/50 actors). Every actor carries dialog; adding life means stepping on scenes.
- **Fixed story beats** — the Damsel ambush (AR1000), the Blood War patrol (AR1001), the Fhjull
  assault (AR1101), the Ignus/Vhailor and Incarnation fights (AR1202/AR1203), the ending (AR1204),
  Pharod's court (AR0110, the game-over beat), the Rubikon specials (AR13EN/AR13FD/AR13FY/AR13WZ —
  MODENG/MODMAZ/Nordom/MODMDO/CBOSS), the AR1900 exit, and AR0207 (changed in the owner's live
  install).
- **Sealed and lettered shells** — AR0613 (zero entrances, Q36, verdict `unsure`) and the
  lettered/cut areas (Q6: lettered INIs are spawn + resurrection files; whether the lettered AREs
  are story states needs the sandbox).
- **The Fortress of Regrets and the Dream World** — the most story-locked ground in the game; no
  candidate proposes anything there.

## Where neutral life beats more fights

PST is a dialogue game, and its empty rooms are empty because story lives elsewhere (see
[../encounters/region_ecology.md](../encounters/region_ecology.md)). The candidate set reflects
that: 6 neutral/talk outcomes and 6 territorial lairs against 8 fights, plus scene-first
encounters where the fight is optional — the sensorium vision (AR0603, no creatures), the bounty
board (AR0504, ties to the mod's hunters), the ghoul envoy (AR1700, parley at the edge), the ledger
room (AR3013C, talk), the stranded traveller (AR0903, layer rumours), the tiefling lodger (AR3008A,
a neighbour). The smokeable rat nest (AR0306B) and the feedable greatcat stray (AR3013D) are fights
the player can decline. This is the honest shape of the game: more NPCs and oddities in the thin
areas, not more bodies in the dense ones.

## Story events that should matter

New encounters read story state and stay out of event systems' trigger regions. The event-spawn
systems are VERIFIED in
[../planescape/story_state/area_states.md](../planescape/story_state/area_states.md) (20 systems);
the ones encounters must respect:

- **Undead_Alert** — one global per Mortuary floor; the Dustmen/undead economy (Dead Truce,
  factol p.50). The wrong-body candidate (AR0206) and any Mortuary life read it.
- **Curst_Murder ladder** — 15 murders slides the town toward Carceri. The silo candidate (AR0705)
  is placed inside that logic; encounters in Curst must not add untracked murders.
- **Alarm2 / foundry globals** (Alarm1, Sabotage, Murder, Lady, Good, Law — all set in AR0502's
  BCS) — the Lower Ward's event spine; the forge-test candidate (AR0513) sits beside it.
- **Call_MK** — summons Mercykillers; the AR0600 patrol candidate rides the ward's own rails.
- **Share_Spawn / Barr_Dead / Game_Over** — collector guards (AR0103C), rail-guard swap (AR0109),
  Pharod's court (AR0110). Protected scenes (Table B).
- **Team_N_Leader / HC_Varg / 1500INIT** — the wererat teams (AR1600), the varg hunt (AR1401), the
  skeleton plot (AR1500, Q16 dialogs missing). The catacomb candidates coexist with these.
- **AR0900 Carceri respawn (int=30) + Carceri waves** — the slide's own re-population; untouched.
- **AR1300_Visited / No_Cube_Here** — the maze's globals; the Rubikon rotation reads them.
- **to1200 (Fortress portal, AR0202)** and the Damsel/Fhjull set pieces — fixed beats, no new life.

Every candidate carries its story-state check in the `story_state` field of
[../encounters/encounter_candidates.json](../encounters/encounter_candidates.json), and the
conflict table in [../encounters/story_conflict_analysis.md](../encounters/story_conflict_analysis.md)
is the per-encounter audit against do_not_touch.