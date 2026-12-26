# Encounter roster

| Status | done |
|---|---|
| Stage | 12 |
| Built from | all stages |
| Done when | it answers brief 16 C |

Brief 16 C asks for a substantial encounter proposal covering the entire game — ordinary
encounters, faction encounters, patrols, ambushes, rare encounters and memorable scripted
scenarios — without padding it with repetitive variations of the same fight. The proposal is the
26 candidates in [../encounters/encounter_candidates.json](../encounters/encounter_candidates.json)
(self-contained summary in [../encounters/encounter_recommendations.md](../encounters/encounter_recommendations.md)).
All are `decision: proposed`; picking is the owner's at G2a. Coverage: all 208 areas appear in
[area_encounter_coverage.md](../encounters/area_encounter_coverage.md) with verdicts; the 100
`leave_alone` areas get nothing by design.

## By region

| Region | Candidates | What they are |
|---|---|---|
| Hive | ENC-AR0300-01, ENC-AR0306B-01, ENC-AR0306C-01 | marketplace flash-fight (ambush, flagged high-risk), rat nest in the walls (territorial, smokeable), Xaositect squat (faction, talk-or-fight) |
| Mortuary and Mausoleum | ENC-AR0206-01 | the wrong body — a rare one-shot zombie in the Open Tomb; can become a mourners' talk scene |
| Under the Hive | ENC-AR0108-01, ENC-AR2000-01 | trash-warren stash (territorial, loot), what-followed-you-through (rare shadow or collector in the Undersigil) |
| Catacombs and Nations | ENC-AR1402-01, ENC-AR1403-01, ENC-AR1405-01, ENC-AR1700-01 | the region's quartet: crypt custodian (miniboss, skeleton port + priest), spike-trap gallery (static, traps fight too), sealed crypt (static, variable-gated), ghoul envoy (neutral parley at the edge) |
| Lower Ward | ENC-AR0504-01, ENC-AR0513-01, ENC-AR3013A-D-01 | bounty board (neutral, ties to the mod's hunters), forge test (rare, animated object + smith), four bookshelf vignettes (thug stash, rat nest, ledger talk, greatcat stray) |
| Clerk's Ward and mazes | ENC-AR0600-01, ENC-AR0603-01, ENC-AR0606-01 | Mercykiller paper-check (patrol, bribe-or-talk), sensorium vision (neutral scene, no creatures), cellar below the Brothel (static shadows, night) |
| Curst and Carceri | ENC-AR0705-01, ENC-AR0903-01 | the silo (ambush, guarded stash + witness), the stranded traveller (neutral, layer rumours) |
| Outlands and Baator | none proposed | the region is set-piece territory (Damsel, Blood War patrol, Fhjull assault) — protected packs; no candidate fits without touching story beats |
| Rubikon | ENC-AR1301-01 | stray rotation over the 64 empty rooms (rare, most rooms silent; Q47/Q48 caveat) |
| Fortress of Regrets | none proposed | fixed story beats (shadow waves, Incarnations, ending) — left alone by design |
| Small dwellings | ENC-AR3004C-01, ENC-AR3007B-01, ENC-AR3008A-01, ENC-AR3011A-01 | four of the nine empty shells: nest, night haunting, tiefling lodger, thug hoard (Q49 open) |

Type coverage (brief 16 C's list): ordinary = 3 static + 6 territorial; faction = 1 (Xaositect
squat; the mod's 11 travel groups add faction encounters on the roads); patrol = 1 (Mercykiller
walk); ambush = 2 (silo, marketplace); rare = 6 (wrong body, forge test, bookshelf stray, Rubikon
stray, Undersigil, haunting); memorable scripted scenarios = sensorium vision, ghoul envoy,
sealed crypt, bounty board, ledger — five scene-first encounters where the "fight" is optional.
No two candidates are the same fight: every one uses different bodies, a different trigger, or a
different outcome (smokeable, talkable, bribeable, variable-gated).

## Suggested first set

The vertical slice (PLAN stage 13: one region, 2-3 ported monsters, one PST-body caster, a few
encounters) — the Catacombs batch, because it is the game's emptiest verdict-`add` ground, its
lore is fully sourced, and it exercises every part of the pipeline at once:

1. **ENC-AR1402-01 crypt custodian** — Skeleton Fiend port x3 + PST HARGRI priest (the caster
   test: memorised pool, SELF_HIT row for Call Lightning, casters.lua runs).
2. **ENC-AR1403-01 spike-trap gallery** — Skeleton Warrior port x4, traps as second antagonist.
3. **ENC-AR1405-01 sealed crypt** — Skeleton Monster port x5, variable-gated (optional troll
   guardian add-on for the owner).
4. **ENC-AR0206-01 the wrong body** — zero ports (PST zombies), the Mortuary story hook, proves
   the one-shot pattern away from the catacombs.

Why this slice first: three port families share one sprite-lineage (the skeleton port is tested
once, reused three ways), the priest caster is the riskiest script pattern and gets tested early,
the trap crypts are verdict-`add` (empty by construction — nothing to displace), and the whole set
is one-shot (no respawn farming). If the slice passes, the roadmap continues
([development_roadmap.md](development_roadmap.md)).