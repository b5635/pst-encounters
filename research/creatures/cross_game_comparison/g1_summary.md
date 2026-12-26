# G1 summary — what the research found

| Status | done |
|---|---|
| Stage | 9 |
| Built from | stages 1-9 outputs |
| Done when | the owner can read it in two pages and know what was found and what is being asked |

Plain language, two pages, per PLAN stage 9. Everything here cites a file; nothing is memory.

## The ask, in one paragraph

Planescape: Torment is a city full of planar institutions and nearly empty of planar creatures.
The research question was: can we bring the multiverse's menagerie into PST using sprites, sounds
and stats from BG2:EE and IWD:EE, without porting a single spell, and would it fit the story?
Answer: yes for a chosen list, with the evidence below. PST's own spells are the only spells any
creature casts (owner rule, 2026-12-16), and every creature either already exists in PST or comes
from a sprite the owner approved.

## The numbers

- PST has 1,093 creatures on 47+ bodies (`pst_bodies.csv`): the city's factions and enforcers,
  the Mortuary undead, the lower Baator fiends, modrons, rats. No elementals, no higher fiends,
  no celestials past TRIAS, no constructs, no beasts.
- The owner approved 105 sprites (`allowed_creatures.md`; the file's own header says 93 — the
  discrepancy is unreconciled and the file is owner-only; see "For the owner" below).
- From those sprites: **134 families kept** — 61 in BG2:EE (718 of 4,735 CREs) and 73 in IWD:EE
  (349 of 1,062) — with **40 sprites shared** by both games and zero name mismatches between the
  two lists (Q66). 4,017 + 713 CREs were dropped because their sprite is not on the list, and 374
  more are duplicate stat blocks (`s63_curation.csv`).
- 38 of 73 IWD families and the BG2 families are lore-backed from the books — 76 image-verified
  records in the lore database (`family_report.md`; RESEARCH_STATUS still says 62, it has not been
  updated since 2026-12-17).

## The one question the project depended on

**Q1: do BG2/IWD sprites really run in PST:EE?** Answered 2026-12-17: **yes for 5 tested sprite
types** (goblin, clay golem, otyugh, yuan-ti x2 — the owner ran the port test); **the imp draws
invisible** (`port_test.md`). One sprite of the 105 is known-bad; the rest are untested but the
mechanism (animation remap + CRE conversion + sound ids) is proven on the five that ran. The
scoped encounter mod already ships 16 ported sprites that draw and fight in the sandbox
(RESEARCH_STATUS log, 2026-12-18).

## What can be ported, and how

Every kept family was graded on two axes (`comparison.md` master table, 94 rows;
`porting_feasibility.json`, 94 records):

- **Feasibility** — how much work the port is. Almost everything is `animation_remap +
  cre_conversion + sound_conversion`; a few also need `spell_mapping` (Beholder's rays, the fire
  mephit's breath, the iron golem's gas, the bombardier's acid, the demilich's howl — each maps to
  an existing PST spell; the drafts show which). Nothing is `not_practical` except the Otyugh,
  which is off the allowed list by owner decision, not by engine.
- **Lore fit** — whether the creature belongs in PST's story: `strong` (undead in the Mortuary and
  catacombs), `planar_visitor` (a mercenary or refugee through a gate — fits Sigil's premise),
  `specific_planes`/`specific_environments` (fiends of Baator, aquatic sahuagin), and
  `needs_justification` (constructs, celestials, beholders — each needs a reason on screen).

The PST-spells-only rule costs real abilities: polymorph, wind, summon/gate, sleep, hallucination
and exact level drain have no PST analogue and are dropped, not faked (`family_report.md`). The
Beholder is the clearest example — its signature rays mostly do not survive the rule, which is why
it sits on the waiting list, not the roster.

## What to do with them

Stage 10-12 (filled in after G1, per the owner's 2026-12-24 direction) propose:

- **10 region ecologies** — who lives where and why, from the area docs and the books
  (`region_ecology.md`).
- **26 encounter candidates** across the 9 `add` rooms, the 35 roomy `add_neutral` areas and the
  64-room Rubikon maze — each with creatures, trigger, outcome, XP (real values from `cre_full.csv`
  or family ranges) and a check against the do-not-touch list (`encounter_candidates.json`,
  `encounter_recommendations.md`).
- **A first slice** (milestone 1): one region, 2-3 ported monsters, one PST-body caster, a few
  encounters (`development_roadmap.md`, `IMPLEMENTATION_PLAN.md`).
- The scoped Sigil ambush mod (`mod/pst_encounters`, owner G2 2026-12-17) already proves the
  install path end to end: 11 groups, 46 creatures, travel-map rolls, waylay sound, sandbox-tested.
  The owner dropped 5 of its groups (Aoskar faithful, Dustman renegade, Fiend broker, Otyugh,
  Foundry golem) and fire elementals — those stay dropped; the new proposals avoid them.

## For the owner (decisions, not homework)

1. **G2a roster pick** — the rosters in stage 12 are complete proposals; picking is yours.
2. **Owner queue** (`porting_triage.md` round 16, `family_report.md`): the game-file-only families
   (Burning Man, Dancing Sword, Hakeashar, Nishruu, Groundhog, Animated Plate x3, Golem Ice);
   Beholder (rays mostly dropped); fiends (Fiend broker dropped — any fiend needs a reason);
   unique bodies (Guenhwyvar/Faldorn/Fell Cats); the "Balor" sitting on the Golem-Clay sprite.
3. **Q55** — safe distances between encounters and protected scenes: UNKNOWN until playtested;
   every placement in the candidates carries that caveat.
4. **The 93 vs 105 sprite-count discrepancy** in `allowed_creatures.md` (header vs RESEARCH_STATUS
   log) — the file is owner-only; only you can reconcile it.
5. **Stage 0.2** — the remaining owner question in RESEARCH_STATUS (Near Infinity download).

## Honest status of the other stages

Stages 1, 3, 5, 6 are done. Stage 0 is doing (0.2 owner question), stage 2 doing (port test ran;
HD-sprite look Q9 open), stage 4 doing (Q55 safe distances, Q58 ordering, Q60-62 joining
locations open), stage 7 reading passes complete (17/17; stats work beyond mm is optional),
stage 8 doing (WeiDU docs drafted, sandbox examples blocked pending the owner's machine).
Stages 10-13 were locked behind G1/G2a; the owner's 2026-12-24 direction ("by the time you are
done I expect everything to be done") is why they are filled. The rosters are proposals — picking
them (G2a) and written G2 approval remain owner actions, and `IMPLEMENTATION_PLAN.md` records that
honestly.

## Where everything lives

| What | File |
|---|---|
| Master comparison (94 rows) | [comparison.md](comparison.md) |
| Per-family grades (machine-readable) | [../../creature_porting/porting_feasibility.json](../../creature_porting/porting_feasibility.json) |
| Creature roster proposal | [../../final_recommendations/recommended_creature_roster.md](../../final_recommendations/recommended_creature_roster.md) |
| Port specs (first set) | [../../creature_porting/individual_creatures/](../../creature_porting/individual_creatures/) |
| Encounter candidates (26) | [../../encounters/encounter_candidates.json](../../encounters/encounter_candidates.json) |
| Area coverage (208 areas) | [../../encounters/area_encounter_coverage.md](../../encounters/area_encounter_coverage.md) |
| Ecologies (10 regions) | [../../encounters/region_ecology.md](../../encounters/region_ecology.md) |
| Implementation plan | [../../implementation/IMPLEMENTATION_PLAN.md](../../implementation/IMPLEMENTATION_PLAN.md) |
| Generator behind the data files | [../../tools/gen_phase_b_data.py](../../tools/gen_phase_b_data.py) |