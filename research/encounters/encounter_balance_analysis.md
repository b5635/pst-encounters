# Balance

| Status | done |
|---|---|
| Stage | 11 |
| Built from | extractors, Forever repo |
| Done when | each encounter has a difficulty estimate and an XP total with the method shown |

Every candidate in [encounter_candidates.json](encounter_candidates.json) carries a difficulty
estimate and an XP total with its method (the By-encounter table below). Where a number does not
exist in the data, it is written UNKNOWN with the method that would produce it — never invented.

## What the party looks like at each stage

**UNKNOWN — PST's party level/HP/damage curve has not been extracted, and no held source states
it.** What is grounded:

- The party is up to six joinable companions plus Ignus at the Fortress (seven Fortress flags —
  [../planescape/story/companions.md](../planescape/story/companions.md), stage 4.3, VERIFIED).
- The Forever project (which this mod targets) plays with up to eight HD-sprite party members and
  turn-based play must work (PLAN fact 6, VERIFIED against the Forever repo).
- Method to produce the real curve (not built): join the story_timeline XP steps
  ([../planescape/story/story_timeline.md](../planescape/story/story_timeline.md), 12 main steps,
  stage 4.1) with a playthrough save's party state, or extract level/HP from the EE saves' party
  records. Until then, difficulty estimates below compare encounters against **each area's own
  existing density** (stage-3 actor counts), which is the honest baseline available today.

## XP in the original per region, and how much we add

**Original XP per region: UNKNOWN as exact totals** — the join (area actors from `.cache/are/` x
per-CRE xp from `cre_full.csv`) has not been built; it is a tooling task, not a research gap, and
the method is stated here so it is not lost. What is grounded today:

- Relative tiers, VERIFIED heuristic from the triage work (`usage_role_draft.csv` /
  `porting_triage.md`): boss >= 8000 xp, combatant >= 1000 xp, trash < 1000 xp. PST's own CREs
  fit it (HARGRI 1200 = combatant; RAT2 65 = trash; HGUARD 3000 = combatant-plus).
- **What we add** — every candidate's XP total, with method, from the candidates JSON:

| Encounter | Area | XP added | Method |
|---|---|---|---|
| ENC-AR0306B-01 | AR0306B | 530 (sum of cre_full.csv xp x count) | method: compare with AR1600 rat teams |
| ENC-AR0306C-01 | AR0306C | 3x new CRE on pst_body:0xF006 (UNKNOWN; baseline: PST CREs on the same body, set at port time); 1x new CRE on pst_body:0xF05C (UNKNOWN; baseline: PST CREs on the same body, set at port time) | method: xp lookup on the PST CREs the mod's group uses |
| ENC-AR0206-01 | AR0206 | 130 (sum of cre_full.csv xp x count) | method: compare with the AR1500 skeleton plot |
| ENC-AR1402-01 | AR1402 | 1200 (sum of cre_full.csv xp x count) + 3xiwdee:BON8005 at 1300-4000 xp/CRE (family range) | method: family xp_range + PST lookup |
| ENC-AR1403-01 | AR1403 | 4xiwdee:LSKARMMS at 0-4000 xp/CRE (family range) | method: family xp_range |
| ENC-AR1405-01 | AR1405 | 5xiwdee:KTSKT1 at 65-50000 xp/CRE (family range) | method: family xp_range |
| ENC-AR0705-01 | AR0705 | 900 (sum of cre_full.csv xp x count) | method: compare with AR0702's guards |
| ENC-AR0603-01 | AR0603 | UNKNOWN (no creatures) | method: not applicable |
| ENC-AR0606-01 | AR0606 | 1260 (sum of cre_full.csv xp x count) | method: compare with the mod's Shadows group size (3,3) |
| ENC-AR0600-01 | AR0600 | 6120 (sum of cre_full.csv xp x count) | method: compare with existing ward patrols |
| ENC-AR0513-01 | AR0513 | 1x new CRE on pst_body:0xF01F (UNKNOWN; baseline: PST CREs on the same body, set at port time); 1x pst_encounters:XQPLAB (XP already defined by the mod's existing port; not re-derived here) | method: the mod's group already fields XQPLAB |
| ENC-AR3013A-01 | AR3013A | 70 (sum of cre_full.csv xp x count) | method: compare with AR0108 thug clusters |
| ENC-AR3013B-01 | AR3013B | 325 (sum of cre_full.csv xp x count) | small: 5 rats (xp from cre_full) |
| ENC-AR3013C-01 | AR3013C | UNKNOWN (no creatures) | none (scene) |
| ENC-AR3013D-01 | AR3013D | 1xbg2ee:CATJAG01 at 0-420 xp/CRE (family range) | method: family xp_range |
| ENC-AR1301-01 | AR1301 | 1x new CRE on pst_body:0xF02D (UNKNOWN; baseline: PST CREs on the same body, set at port time) | method: one rotation, not 64 fights) |
| ENC-AR1700-01 | AR1700 | 175 (sum of cre_full.csv xp x count) | none (talk): 1 ghoul envoy (xp from cre_full) |
| ENC-AR0108-01 | AR0108 | 140 (sum of cre_full.csv xp x count) | method: compare with the existing six clusters |
| ENC-AR2000-01 | AR2000 | 840 (sum of cre_full.csv xp x count) | method: rare one-shot |
| ENC-AR0903-01 | AR0903 | 1x new CRE on pst_body:0xF00A (UNKNOWN; baseline: PST CREs on the same body, set at port time) | none (talk): 1 townie (xp from cre_full) |
| ENC-AR3004C-01 | AR3004C | 260 (sum of cre_full.csv xp x count) | small: 4 rats (xp from cre_full) |
| ENC-AR3007B-01 | AR3007B | 420 (sum of cre_full.csv xp x count) | method: night gate |
| ENC-AR3008A-01 | AR3008A | 175 (sum of cre_full.csv xp x count) | none (talk): 1 tiefling (xp from cre_full) |
| ENC-AR3011A-01 | AR3011A | 600 (sum of cre_full.csv xp x count) | small: 2 Curst thugs (xp from cre_full) |
| ENC-AR0504-01 | AR0504 | UNKNOWN (no creatures) | none (talk) |
| ENC-AR0300-01 | AR0300 | 105 (sum of cre_full.csv xp x count) | method: compare with the Cutthroats group (3,4) |

Exact-PST-XP subtotal across the candidates: **13,266 XP** (the rest are ported-creature family
ranges, shown per record). For scale: one HGUARD is 3000 XP, so the whole 26-candidate set is
roughly four-and-a-half harmonium guards spread over 208 areas — padding is not the design (PLAN
ground rule 8).

## Real time against turn-based

Turn-based play must work (PLAN fact 6). The creature rules below are the project's hard-won list
(CLAUDE.md; the first three are `check.py` failures — VERIFIED, from the v0.2 bug report):

- Casters have spells **memorised** in the CRE and cast with `HaveSpell(n)` + `Spell` (as PST's own
  Hargrimm does, `1500HARG.BCS`), so they run out — never `ForceSpell`/`ReallyForceSpell`.
  In real time a caster whittles; in turn-based the same depletion is visible per round. This is
  the single biggest real-time-vs-turn-based difference the design must respect: an encounter's
  casters are a budget, not a well.
- `SetInterrupt(FALSE)` before and `(TRUE)` after every cast; no `Continue()` after `Enemy()`; no
  timer between attack spells (`Spell` waits for the caster's round by itself).
- No `See` action — PST creatures only see what is in front of them; use `SEES` (LOS + not
  invisible). Casters whose target stood beside them ran up to melee (v0.2 bug).
- Blast-everyone spells (Call Lightning, Ice Knife, Force Missiles) get a `SELF_HIT` row per
  `D:\pst-ee-forever\docs\SPELL_AREAS.md`, so they are cast only at range.
- Gender must fit the body (the casting voice goes by it); new female bodies go into `FEMALE_BODIES`.
- After any caster change: run `research/tools/ingame/casters.lua`, `casters_own.lua`,
  `casters_approach.lua`, `rats.lua` — real time **and** turn-based (run lines in their headers).

Per-encounter, the candidates' `turn_based` field carries these notes; the two PST-body casters in
the set (HARGRI as skeleton priest in ENC-AR1402-01; the townie-wizard body in ENC-AR0306C-01) are
the ones the casters.lua scripts must cover first.

## Respawn and farming limits

- **PLAN ground rule 8: no respawn farms, no padding.** Every one of the 26 candidates is
  `respawn: never (one-shot)` — the set adds zero new respawns to the game.
- The game's own respawn systems stay untouched: the Mortuary's `repetitive` int=36000 mirrors
  (AR0201/02/03), Curst's int=30 denizen respawn (AR0900), and the other eight event-spawn systems
  ([../planescape/story_state/area_states.md](../planescape/story_state/area_states.md) respawn
  table, VERIFIED). New encounters are placed **off** those systems' trigger regions (Table B).
- The existing scoped mod's travel-map rolls are 3 seeded rolls per group per level band per map
  (`modgen.roll`) — bounded by construction, no farming (RESEARCH_STATUS log, 2026-12-18). Any
  future waylay-style encounters follow the same bounded pattern.
- Q55 (safe distances to protected scenes) is UNKNOWN until playtested; it is a placement-safety
  question, not a balance one, and every candidate carries it.

## Audit of the installed components (2026-12-30)

Averages per spawn point from the CREs, weighted by the spawn odds: hit points / damage per round if everything hits / XP. Party levels are read from the
owner's saves: the Nameless One's level, then the party's median average. Both are VERIFIED counts; the verdicts are INFERRED.

| Component | Level in saves | Original | Now | Verdict |
|---|---|---|---|---|
| Mausoleum | 3-4, 3.7 | skeleton workers, 10-15 hp | level 7 necromancer at the last door | hard at the end, owner's own redo |
| Hive, Dustmen, Collectors, Alley, Trash Warrens, Tenement, Wererats | 3-8 | - | - | fine |
| Catacombs | 6-7, 5.9 | two empty crypts | two level 9 bosses; three Skeleton Fiends at 45 hp (60 before 2026-12-31) | hard, but optional; owner's choice |
| Ravel's Maze | 11-12, 8.6 | Trigit 49 hp, 750 XP | one in four: about 81 hp, 6,000 XP | harder, well paid, fine |
| Curst | 12-13, 9.6-10.8 | Guard 55 hp, 3,250 XP | Officer 36 hp, 3,250 XP (900 before 2026-12-31), casts | dies faster than the guard, pays the same |
| Undersigil | no save; AR0600 next door 9-11, 8.1 | 360 / 65 / 25,000 | level 6-7 about 165 / 26 / 6,000; level 8-9 about 265 / 50 / 13,500 | a bit easier than the original (first version: 128 / 21 / 4,000) |
| Baator, with Annah or Grace | 14, 11 | 249 / 37 / 26,800 | 226 / not redone / 24,000 | fine; the pit fiend and marilith left the random squads |
| Baator, without them | 14, 11 | 139 / 12 / 10,100 | 138 / not redone / 11,300 | fine |
