# Architecture

| Status | done |
|---|---|
| Stage | 12 |
| Built from | all stages |
| Done when | it answers brief 16 D and E |

Brief 16 D asks what is technically feasible (porting, animation reuse, sound reuse, spell
dependencies, CRE conversion, ARE modification, BCS scripting, WeiDU installation, PST:EE and mod
compatibility). Brief 16 E asks for a recommended maintainable architecture — documented, **not
implemented** ("Do not implement this architecture yet. Document the recommended design."). The
existing scoped mod (`mod/pst_encounters`, G2 2026-12-17) is the proof the path works; this
document describes how the encounter expansion rides it.

## What is feasible, from the port test

**Proven (VERIFIED):**

- **Porting + animation reuse + CRE conversion:** the port test (2026-12-17) ran a goblin body in
  PST:EE and drew it; five sprite types run (goblin, clay golem, otyugh, yuan-ti x2); 16 ported
  sprites draw and fight in the sandbox (RESEARCH_STATUS log 2026-12-18). The mechanism is
  animation remap + CRE conversion + sound conversion — exactly the three feasibility grades in
  [../creature_porting/porting_feasibility.json](../creature_porting/porting_feasibility.json).
- **Sound reuse:** `ports.py` skips WAVs PST already has and copies only what is missing
  (638 port files + XQWAYLAY.WAV committed, log 2026-12-20).
- **Spell dependencies:** settled — no spell is ported; every creature casts PST's own 168
  (CLAUDE.md). The caster pattern is proven on PST bodies (HARGRI's memorised pool, 1500HARG.BCS).
- **ARE modification:** PST:EE reads `<ARE>.INI` (ENGINE_MODE 3 — Q13 resolved at code level,
  2026-12-17); INI is re-read every area load and never serialized to GAM (Q7 resolved) — new INI
  sections appear in visited areas and old saves.
- **WeiDU installation:** the existing mod installs (WeiDU 2.49, `lib/main.tpa` copying
  ports/sounds, GitHub workflow packaging, v0.1 tagged). The path is proven end to end.
- **BCS scripting:** missing BCS = silently empty slot, no fallback, no crash (Q14 resolved at code
  level, 2026-12-17) — script swaps are safe.

**Open (these gate specific roster items, not the architecture):**

- Q1 residual: the imp draws invisible — avoid the imp sprite or accept an invisible creature.
- Q9: ported sprites beside the Forever HD sprites — look, light and shadow (Forever ships the
  shadow table; `bamshadow.tsv` sync is mandatory when `ports.py` changes).
- Q10: BG2:EE's sprite copies differ from IWD:EE's by one byte (E400 move_scale); the port test ran
  the IWD copy — which source game to ship is an owner call.
- Q11: casting sequences on ported bodies (wizard eye, troll chieftain, skeleton-monster caster
  variants) — untested.
- Q2: BG2/IWD weapon opcodes in PST:EE (the skeleton fiend's 2 attacks, the troll's 3).
- Q15: 240 PST + 81 BG2 + 50 IWD resources are missing (mostly icons); ported items need a check.
- Sound: ids exist in the source INIs but nothing has been heard in game yet (log 2026-12-18).

## From JSON records to a WeiDU install

The pipeline the existing mod already proves, extended to encounter data:

1. **Records.** [../encounters/encounter_candidates.json](../encounters/encounter_candidates.json)
   (20 fields; `placement` null until the search-map position check) and
   [../creature_porting/porting_feasibility.json](../creature_porting/porting_feasibility.json)
   (8 fields) are the machine-readable truth. The owner's G2a pick flips `decision` from
   `proposed` to `picked`.
2. **Generators.** `modgen.py` (the mod's pattern: groups -> CREs with XQ* names, CASTERS /
   SELF_HIT / FEMALE_BODIES tables, BCS, ARE/INI patches, BAF waylays) turns picked records into
   resources. Data documents regenerate from CSVs via `research/tools/gen_phase_b_data.py` and
   `gen_phase_b_stage11_fragments.py` — re-running them must reproduce the same output.
3. **Mod tree.** `mod/pst_encounters/` (lib/ports/sounds, XQ* resources) stays as-is; new encounter
   components add under it. `check.py` validates the result (schema; its first three failures are
   the CLAUDE.md creature rules).
4. **WeiDU.** One tp2 component per region (install order = region order, each component
   self-contained beyond the shared lib), WeiDU 2.49 pinned, GitHub workflow zips the result
   (log 2026-12-20). Coexistence with other mods is checked by `inst_diff.py` ->
   `clean_vs_live.csv` and [../mods/resource_conflicts.md](../mods/resource_conflicts.md).
5. **What the player's own files do.** Nothing is redistributed: the mod ships only its own XQ*
   ports and sounds; BG2/IWD files stay in the player's installations (brief 16's copyright rule,
   BRIEF.md line 1198).

## Checks and automated tests

Per release, in this order:

- `python -I research/tools/check.py` — schema + the first three creature rules (owner: the other
  worker runs it at session end).
- Caster changes require `research/tools/ingame/casters.lua`, `casters_own.lua`,
  `casters_approach.lua`, `rats.lua` — real time and turn-based (run lines in their headers).
- `bamshadow.tsv` sync to Forever (`data/bamshadow_mods.tsv` + `sprite_depth.py shadows` +
  `pytest tests/tools/test_sprite_depth.py`) whenever `ports.py` changes — `check.py` fails while
  the copies differ.
- Sandbox draw test per new sprite (the Q1 pattern) before any area ships.
- Generator reproducibility: re-run the generators; identical output or a reviewed diff.
- Story-conflict re-audit against [do_not_touch.md](../planescape/story/do_not_touch.md) Tables A/B
  for every area touched (the per-encounter audit lives in
  [../encounters/story_conflict_analysis.md](../encounters/story_conflict_analysis.md)).
- Owner playtest: Q55 safe distances, turn-based behaviour, old saves (Q7: new INI sections appear
  in visited areas and old saves — test a save from before the install).
- Compatibility: clean-install matrix (clean PST:EE / owner's live install / Forever) via
  `inst_diff.py`.

## Recommended architecture (brief 16 E — documented, not implemented)

1. **Structured JSON encounter definitions** — the 20-field `encounter_candidates.json` schema
   as-is; `placement` filled by a search-map tool (map.py comp regions), never hand-typed.
2. **Creature resource manifests** — `allowed_creatures.md` (owner-managed) + the family CSVs +
   `porting_feasibility.json` are the manifest; a creature ships only if it is on the list and has
   both grades.
3. **Reusable creature templates** — the HARGRI caster pattern (memorised pool, HaveSpell+Spell,
   SetInterrupt, SELF_HIT rows), PST's body table (`pst_bodies.csv`), XQ* naming, and the
   CASTERS/SELF_HIT/FEMALE_BODIES tables in `modgen.py`.
4. **Area-specific encounter definitions** — `ENC-<area>-NN` ids bound to the stage-3 verdicts;
   the coverage table is the index.
5. **Story-state conditions** — the `story_state` field per candidate, globals from
   `area_states.md`, and do_not_touch as a hard constraint the generator refuses to violate.
6. **WeiDU installation generation** — `modgen.py` -> tp2 components per region; each component
   self-contained; lib shared.
7. **Resource validation** — `check.py` + JSON schema validation in the generators (a record that
   fails the schema never reaches the mod tree).
8. **Compatibility checks** — `inst_diff.py` against clean and live installs; the resource-conflict
   list re-run per release.
9. **Automated tests** — the check/test list above, run in order per release; the owner's sandbox
   draw test and Q55 playtest gate every area that touches a protected scene.

This is the design the first slice (below) will exercise end to end. See
[development_roadmap.md](development_roadmap.md) and
[../implementation/IMPLEMENTATION_PLAN.md](../implementation/IMPLEMENTATION_PLAN.md).