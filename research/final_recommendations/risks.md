# Risks

| Status | done |
|---|---|
| Stage | 12 |
| Built from | all stages |
| Done when | it answers brief 16 F with a plan for each risk |

Brief 16 F lists twelve risks: lore conflicts, story conflicts, resource incompatibilities,
animation problems, sound problems, balance problems, experience farming, respawn exploits, area
modification conflicts, installation order problems, performance concerns, and potential
save-game problems. Each below has its plan. Code-level resolutions from the 2026-12-17 engine log
(Q3/Q4/Q7/Q13/Q14) are folded in where they change the picture.

## Lore and story

**Lore conflicts** — ported creatures from other planes need a reason to be in Sigil. The feasibility
work grades every family (comparison.md: undead = strong, elementals = planar_visitor, fiends/
celestials/constructs/aberrations = needs_justification, animals/aquatic = specific_environments).
The owner has already dropped fire elementals, fiend brokers, golems, the Otyugh, the Aoskar
faithful and the Dustman renegade (modgen.py, 2026-12-18) — those stay dropped.
*Plan:* the roster respects every exclusion; each placement cites its lore (mm/psmc pages or PST's
own CREs); anything `needs_justification` waits for an owner-approved reason.

**Story conflicts** — protected scenes (do_not_touch Tables A/B) and safe distances (Q55, UNKNOWN
until playtested). The marketplace flash-fight (AR0300) and the ghoul envoy (AR1700) are flagged
elevated-risk in
[../encounters/story_conflict_analysis.md](../encounters/story_conflict_analysis.md).
*Plan:* every candidate is audited per encounter (the conflict table); placements go off protected
cells; Q55 playtests before any placement ships; the two flagged candidates are first to drop if
playtesting disagrees.

## Technical

**Resource incompatibilities** — 240 PST + 81 BG2 + 50 IWD resources are missing (Q15, mostly
icons; BG2's missing CRE->DLG refs are a tolerated convention — Q16 context). Ported creatures
bring their own items (e.g. BON8005's RING95/B1-10M2, CDTROLL1's TROLL01/TROLLREG/TROLLIMM/
TROLLBOO/MONHP1).
*Plan:* check every ported item against the missing-resource list; sandbox-test the items the
roster actually uses (the troll's regeneration items first — Q11-adjacent).

**Animation problems** — the imp draws invisible (Q1, the port test's only failure); HD sprites
beside Forever (Q9, open); THUGV1/fighter bodies get a CON hp bonus at spawn, so book pages
underestimate hp (log 2026-12-18).
*Plan:* sandbox draw test per new sprite before shipping; hp taken from the actual spawn, not the
book; the imp sprite is avoided or accepted-invisible by owner decision.

**Sound problems** — sound ids exist in the source INIs (counts per family) but nothing has been
heard in game yet (log 2026-12-18: armor-hit sounds "not yet heard in game"); `ports.py` skips WAVs
PST already has.
*Plan:* an owner sound pass per milestone; RESDATA `[anim-0xF000]`-style section checks where a
ported body replaces an animation.

## Balance and exploits

**Balance problems** — PST's party level/HP/damage curve is not extracted anywhere in the research
(UNKNOWN — method in
[../encounters/encounter_balance_analysis.md](../encounters/encounter_balance_analysis.md)); the
skeleton fiend (AC -4, thac0 9, 2 attacks) is a real step above PST's own skeletons; trash-tier
XP (4x56) must not out-shine the story point it guards.
*Plan:* difficulty estimates compare against each area's own existing density (the honest baseline
available today); the fiend trio is playtested against the party at the catacombs point of the
story; XP totals are real (`cre_full.csv` / family ranges) and published per encounter.

**Experience farming** — PLAN ground rule 8: no respawn farms, no padding.
*Plan:* all 26 candidates are `respawn: never (one-shot)`; the set adds zero new respawn systems;
the mod's travel-map waylays stay bounded (3 seeded rolls per group per level band per map —
`modgen.roll`); the whole 26-candidate XP total is ~4.5 harmonium guards spread over 208 areas.

**Respawn exploits** — the game's own respawn/event systems (10 documented, incl. the Mortuary
int=36000 mirrors and Curst's int=30 denizens — area_states.md) must keep running untouched.
*Plan:* placements sit off those systems' trigger regions (Table B); Q7 resolved at code level —
INI is re-read every area load and never serialized, so new INI sections appear in visited areas
and old saves; that is the mechanic encounters ride, and the old-save test (below) confirms it
does not break a mid-quest save.

## Installs and saves

**Area modification conflicts** — ARE/INI edits; PST:EE reads `<ARE>.INI` (Q13 resolved:
ENGINE_MODE 3 keeps the ARE resref; AR3006D needs a fresh INI); the lettered/cut areas (Q6 partial —
lettered INIs are spawn + resurrection files; ARE-vs-WED semantics need the sandbox); the owner's
live install already changes AR0207 and others (clean_vs_live.csv).
*Plan:* patch `<ARE>.INI`; stay out of lettered areas except where a verdict says `add`; re-run
`inst_diff.py` against the live install per release; the 74 ARE-name conflicts spawn.py flagged are
reviewed before any patch touches them.

**Installation order problems** — WeiDU components must not depend on each other beyond the shared
lib; the existing mod and Forever coexist.
*Plan:* one self-contained component per region, install order = region order; clean-install matrix
(clean PST:EE / live install / Forever) per release; WeiDU 2.49 pinned; the GitHub workflow zips
exactly what `check.py` validated.

**Performance concerns** — 208 areas touched in theory, 64-room maze, HD sprites + Forever (Q9).
*Plan:* the Rubikon design is a rotation, not 64 fights (most rooms silent — PLAN ground rule 8);
spawns are bounded and one-shot; no new per-frame scripts; the maze rooms share one script today
and gain nothing heavier.

**Potential save-game problems** — new encounters appearing in old saves (Q7: they will — INI is
re-read every load); a save mid-quest meeting a new spawn in a room it already cleared; uninstall
leaving residue.
*Plan:* the owner's old-save test per milestone (a save from before the install, loaded into an
area the mod touches); uninstall rollback documented in
[../implementation/IMPLEMENTATION_PLAN.md](../implementation/IMPLEMENTATION_PLAN.md) (Release and
rollback section); no GAM-side state is written by the mod (INI-only changes), so uninstall is
clean by construction — verified per release.