# Roadmap

| Status | done |
|---|---|
| Stage | 12 |
| Built from | all stages |
| Done when | milestones with a test for each |

Every milestone below has its test. The tests are the project's own gates: `check.py`, the four
ingame caster/rat scripts, the sandbox draw test, the story-conflict re-audit, and the owner's
playtest. No milestone ships mod code before the owner passes G2 in writing (PLAN gate rule) —
this roadmap is the plan G2 approves, not a licence to start.

## Milestones

**M0 — owner picks (G2a).** The owner reads
[recommended_creature_roster.md](recommended_creature_roster.md) and
[recommended_encounter_roster.md](recommended_encounter_roster.md) and picks the roster and the
first encounter set in writing. *Test:* the written pick exists; `decision` fields flip from
`proposed` to `picked` in the JSONs; nothing builds before it.

**M1 — vertical slice: the Catacombs.** ENC-AR1402-01 (crypt custodian: Skeleton Fiend port x3 +
PST HARGRI priest), ENC-AR1403-01 (spike-trap gallery: Skeleton Warrior port x4), ENC-AR1405-01
(sealed crypt: Skeleton Monster port x5, variable-gated; optional troll guardian), plus
ENC-AR0206-01 (the wrong body: PST zombies, zero ports). *Test:* `check.py` green; casters.lua /
casters_own.lua / casters_approach.lua / rats.lua run (the priest's Call Lightning SELF_HIT row
verified); sandbox draw test for 0xEB00/0xEB10/0xEB20; story-conflict re-audit (Table A: crypt
traps/containers untouched); owner playtest incl. an old save (Q7).

**M2 — Hive and Mortuary.** ENC-AR0306B-01 (nest), ENC-AR0306C-01 (squat), ENC-AR0108-01 (stash),
ENC-AR3004C-01/AR3007B-01 (dwelling shells), optionally ENC-AR0300-01 (marketplace — flagged
elevated-risk, drops first if playtesting disagrees). *Test:* same automated set + Q55 safe-distance
playtest around the AR0300 scenes and the AR0108 protected cells.

**M3 — Rubikon rotation.** ENC-AR1301-01, after Q47 (cube-quest room paths) and Q48 (MODMDO's
meaning) are answered. *Test:* maze-path playtest (the rotation must not block or desync the cube
quest); the four special rooms (AR13EN/AR13FD/AR13FY/AR13WZ) verified untouched; most rooms
silent (ground rule 8).

**M4 — Clerk's Ward and Lower Ward.** ENC-AR0600-01 (Mercykiller walk), ENC-AR0603-01 (sensorium
vision), ENC-AR0606-01 (cellar shadows, night), ENC-AR0504-01 (bounty board), ENC-AR0513-01 (forge
test), ENC-AR3013A-D-01 (bookshelf vignettes incl. the greatcat stray). *Test:* night gate verified
in both modes; sensor/seat/sensorium scenes protected (Table B); the forge test's animated object
uses the mod's existing XQPLAB family (no new port); casters runs if the bookshelf ledger gains a
caster.

**M5 — Curst, Carceri, Outlands and dwellings.** ENC-AR0705-01 (silo), ENC-AR0903-01 (traveller),
ENC-AR3008A-01 (lodger), ENC-AR3011A-01 (hoard), ENC-AR2000-01 (Undersigil), ENC-AR1700-01 (ghoul
envoy — flagged elevated-risk). *Test:* the Curst_Murder ladder is not polluted by new untracked
murders; AR0900's int=30 respawn untouched; the eight AR1700 ghouls and the wounded troglodyte
verified untouched.

**M6 — travel-map extension.** Waylay-style encounters on the roads, extending the mod's existing
bounded groups (3 seeded rolls per group per band). *Test:* roll bounds verified (`modgen.roll`);
no farming loop reproducible; the XQWAYLAY sound pattern reused, not duplicated.

Each milestone ends with: `check.py` green, generators reproducible, `inst_diff.py` re-run against
the live install, bamshadow synced if `ports.py` changed, and the owner's playtest signed off.

## First slice

PLAN stage 13 defines the first slice as **one region, 2-3 ported monsters, one PST-body caster, a
few encounters**. That is M1: the Catacombs — three skeleton port families (one sprite lineage,
tested once and reused three ways), the HARGRI priest (the riskiest script pattern, tested early),
four encounters, all one-shot, all in verdict-`add`/`add_neutral` ground with fully sourced lore
(mm pp315-317). If M1 passes the owner's playtest, the pipeline is proven and M2-M6 are repetition
with new bodies. If M1 fails, the failure is in the pipeline, not the content — and the pipeline is
cheaper to fix than 26 encounters.