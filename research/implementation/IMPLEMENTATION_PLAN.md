# Implementation plan

| Status | in progress |
|---|---|
| Stage | 13 |
| Built from | the proposed roster (G2a pick outstanding) |
| Done when | the owner approved it in writing (gate G2) |

**Locked.** Do not fill this in before gate G2a, and do not build anything from it before G2.
*(Filled 2026-12-24 on the owner's direct instruction to complete every document. The plan below is
built on the PROPOSED roster; the owner's G2a pick and the written G2 approval are still pending —
see Approval. Nothing here is built from until G2 passes in writing.)*

## Approved content

**PENDING — nothing is approved until the owner picks at G2a in writing.** What would become the
approved content, once picked:

- **Creatures:** the six ported families in
  [../final_recommendations/recommended_creature_roster.md](../final_recommendations/recommended_creature_roster.md)
  (Skeleton Warrior/Monster/Fiend, Greatcat Panther, Troll, Wizard Eye — each with a spec in
  [../creature_porting/individual_creatures/](../creature_porting/individual_creatures/)) plus the
  nine humanoid placements on PST bodies (Dustmen patrol, Harmonium/Mercykiller, Godsman smith,
  Curst thug, tiefling lodger, Curst traveller, ghoul envoy, Xaositect squat, Hive thug stashes).
  The owner's dropped groups (fire elementals, fiend broker, golems, Otyugh, Aoskar faithful, Dustman
  renegade — modgen.py, 2026-12-18) stay dropped.
- **Encounters:** the 26 candidates in
  [../encounters/encounter_candidates.json](../encounters/encounter_candidates.json), all
  `decision: proposed`; the G2a pick flips them to `picked`. Two are flagged elevated-risk
  (ENC-AR0300-01 marketplace, ENC-AR1700-01 ghoul envoy) and drop first if playtesting disagrees.
- **Out of scope, permanently:** no new mod code before G2 (PLAN gate rule); no respawn farms or
  padding (ground rule 8); no ported spells (PST's 168 only); no sprite ports for humanoids
  (rule 2 — new CREs on PST bodies).

## Mod name, prefix, folder layout

- **Mod name:** `pst_encounters` — the existing scoped mod (G2 2026-12-17, v0.1 tagged); the
  encounter expansion rides it, it does not replace it.
- **Prefix:** `XQ` (VERIFIED — XQOROC, XQPLAG, XQGOLM, XQYUAE, XQSHAD, XQPLAB, XQWAYLAY). New
  resources follow it: XQSKW/XQSKM/XQSKF (skeletons), XQCMP (panther), XQTROL (troll), XQWEYE
  (wizard eye), and ENC-`<area>`-NN for encounter ids.
- **Folder layout** (the existing mod's, unchanged — VERIFIED):
  `mod/pst_encounters/lib/` (tpa libraries, `main.tpa`, `bamshadow.tsv`),
  `mod/pst_encounters/ports/` (ported animation files),
  `mod/pst_encounters/sounds/` (WAVs only where PST lacks them),
  `mod/pst_encounters/lang/` (tp2 + English strings). Encounter components add under the same tree;
  no layout change is proposed.

## How the player's own BG2/IWD files are used (we ship none)

Nothing from BG2:EE or IWD:EE ships. The mod carries only its own converted, renamed XQ* ports and
sounds; the player's installations are never referenced at install or runtime. The owner's BG2/IWD
copies were used during research only (extractors read them locally — CLAUDE.md; the copyright rule
in BRIEF.md line 1198: "Do not redistribute copyrighted game assets or sourcebook material"; the
owner struck the local-only clause for the mod's own bundled ports/sounds on 2026-12-16/20, which
covers files this project converted, not the originals). If a player owns neither game, the mod
still installs and runs — that is the point of shipping converted ports.

## Data files and the generator

Inputs (all local, all committed or git-ignored per CLAUDE.md):

| File | Role |
|---|---|
| `cross_game_families.csv`, `iwdee_families.csv`, `bg2ee_families.csv` | family stats, sounds, races, ability candidates |
| `cre_full.csv` x3 (planescape/bg2/iwd) | per-CRE stats and XP — the source of every number quoted |
| `pst_spells.csv`, `pst_bodies.csv`, `allowed_creatures.md` | PST's 168 spells, body table, the owner's sprite list |
| the 11 area docs + `area_states.md` + `do_not_touch.md` | verdicts, story state, protection lists |
| `porting_feasibility.json` (94), `encounter_candidates.json` (26) | the machine-readable records |

Generators (all under `research/tools/`, all reproducible — re-running must give identical output):

- `gen_phase_b_data.py` — the two JSONs + the comparison/coverage table fragments.
- `gen_phase_b_stage11_fragments.py` — the stage-11 fragments (left-alone reasons, by-region/type,
  conflict and XP tables).
- `modgen.py` (the mod's) — turns picked records into CREs/BCS/ARE-INI patches/BAF, with the
  CASTERS / SELF_HIT / FEMALE_BODIES tables.
- `ports.py` — ported-creature shadow table (`bamshadow.tsv`); sync to Forever when it changes.
- `check.py` — validation (the other worker runs it at session end, per owner).

## Components and install order

One WeiDU component per roadmap milestone, in roadmap order, each self-contained beyond the shared
`lib/`:

1. `pst_encounters` core (existing — ports/sounds/lib, v0.1).
2. `catacombs` (M1 slice: skeleton ports + priest + four encounters).
3. `hive_mortuary` (M2), 4. `rubikon` (M3, after Q47/Q48), 5. `wards` (M4), 6. `curst_outlands_
dwellings` (M5), 7. `travel` (M6).

WeiDU 2.49 pinned (the mod's existing pin); `lib/main.tpa` copies ports/sounds; no component depends
on another component (only on the shared lib), so any subset installs cleanly. Coexistence with the
owner's live install and with Forever is checked by `inst_diff.py` -> `clean_vs_live.csv` and the
clean-install matrix (clean / live / Forever) per release.

## Milestones

M0 owner pick (G2a, written) -> M1 Catacombs slice -> M2 Hive/Mortuary -> M3 Rubikon rotation ->
M4 Clerk's/Lower Ward -> M5 Curst/Carceri/Outlands/dwellings -> M6 travel extension. Each milestone
carries its test (the test plan below) and ends with `check.py` green, generators reproducible,
`inst_diff.py` re-run, bamshadow synced if `ports.py` changed, and the owner's playtest signed off.
Full detail in [../final_recommendations/development_roadmap.md](../final_recommendations/development_roadmap.md).

## Milestone 1, the slice

The Catacombs, per PLAN stage 13's definition (one region, 2-3 ported monsters, one PST-body
caster, a few encounters):

- ENC-AR1402-01 crypt custodian — Skeleton Fiend port x3 + PST HARGRI priest (the caster test:
  memorised pool SPPR102/103/202/204/301/401, SELF_HIT row for Call Lightning, casters.lua runs).
- ENC-AR1403-01 spike-trap gallery — Skeleton Warrior port x4, the crypt's own traps as second
  antagonist.
- ENC-AR1405-01 sealed crypt — Skeleton Monster port x5, variable-gated; optional troll guardian
  (owner's call).
- ENC-AR0206-01 the wrong body — PST zombies, zero ports; proves the one-shot pattern outside the
  catacombs.

Why first: verdict-`add` ground (empty by construction — nothing to displace), fully sourced lore
(mm pp315-317), one sprite lineage tested once and reused three ways, the riskiest script pattern
(the priest) tested early, and the whole set one-shot (no farming). If M1 fails, the failure is in
the pipeline — cheaper to fix than 26 encounters.

## Test plan

Per release, in order:

1. `python -I research/tools/check.py` — schema + the first three creature rules (other worker
   runs it at session end).
2. Caster changes: `casters.lua`, `casters_own.lua`, `casters_approach.lua`, `rats.lua` — real time
   and turn-based (run lines in their headers).
3. `bamshadow.tsv` sync to Forever (`data/bamshadow_mods.tsv` + `sprite_depth.py shadows` +
   `pytest tests/tools/test_sprite_depth.py`) whenever `ports.py` changes; `check.py` fails while
   the copies differ.
4. Sandbox draw test per new sprite (the Q1 pattern) before any area ships.
5. Generator reproducibility: re-run; identical output or a reviewed diff.
6. Story-conflict re-audit against `do_not_touch.md` Tables A/B for every touched area.
7. Owner playtest: Q55 safe distances, turn-based behaviour, and an old save from before the
   install (Q7: new INI sections appear in visited areas and old saves — verify a mid-quest save is
   not broken).
8. Clean-install matrix: clean PST:EE / owner's live install / Forever, via `inst_diff.py`.

## Release and rollback

- **Versioning:** the existing mod is v0.1 (tagged); the encounter expansion releases as v0.2+
  under the same mod name. The GitHub workflow zips exactly what `check.py` validated (WeiDU 2.49
  pinned).
- **Rollback by design:** the mod writes INI-side changes only — no GAM-side state (Q7: INI is
  re-read every area load and never serialized). Uninstalling removes the new INI sections on the
  next area load, so uninstall is clean by construction — verified per release with an old-save
  test.
- **Rollback procedure:** WeiDU's backup folder restores any patched ARE/INI; the component design
  (self-contained, lib-only shared) means removing one component never breaks another.
- **What rollback cannot fix:** a save that already progressed past a changed scene with a new
  spawn in it — hence the old-save test in the test plan gates every area that touches a protected
  scene.

## Approval

**PENDING.** Gate G2a (the owner's written roster pick) has not happened; gate G2 (the owner's
written approval of this plan) has not happened. The owner's 2026-12-24 instruction to complete
every document directed the filling of this file — it is not a gate approval, and this document's
"Done when" (the owner approved it in writing) is therefore not met. Status stays **in progress**.

To approve: the owner (1) picks the roster and first encounter set in writing (G2a — flips the
`decision` fields), then (2) approves this plan in writing (G2), after which Milestone 1 may be
built. Until both are on record, nothing here is built from.