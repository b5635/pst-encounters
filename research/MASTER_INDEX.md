# Master index

Working in Duet or another cloud agent: [DUET.md](DUET.md).

`python -I research/tools/check.py --todo` lists which of these are still skeletons.

## Start here

| File | What |
|---|---|
| [howto/README.md](howto/README.md) | how to change the mod: steps, what to edit, pitfalls, owner decisions |
| [HANDOFF.md](HANDOFF.md) | how to continue the research in a new chat |
| [PLAN.md](PLAN.md) | phases, stages, gates, key facts |
| [RESEARCH_STATUS.md](RESEARCH_STATUS.md) | progress, next tasks, open questions |
| [CONVENTIONS.md](CONVENTIONS.md) | labels, citations, ids, grades |
| [BRIEF.md](BRIEF.md) | the owner's original request, word for word |
| `templates/`, `schemas/` | report templates, required fields of the JSON files |

## Data that exists now

| File | Rows | What |
|---|---|---|
| [area_index.csv](planescape/areas/area_index.csv) | 208 | every PST area: size, creatures by source, doors, exits, changed by mods |
| [spawn_index.csv](planescape/areas/spawn_index.csv) | 1,089 | every INI spawn section: trigger group, CRE, qty, control variable, scripts, points, orphan flag |
| [script_index.csv](planescape/scripts/script_index.csv) | 2,582 | every script PST references: who runs it, what it creates, which globals it reads or sets, ChangeAIScript chains |
| [PST creature_seed.csv](creatures/planescape/creature_seed.csv) | 1,093 | name, animation, level, HP, AC, THAC0, XP, class, scripts |
| [BG2 creature_seed.csv](creatures/baldurs_gate_2/creature_seed.csv) | 4,735 | same |
| [IWD creature_seed.csv](creatures/icewind_dale/creature_seed.csv) | 1,062 | same |
| [PST cre_full.csv](creatures/planescape/cre_full.csv) | 1,093 | every CRE field: names, stats, skills, abilities, known and memorised spells, items and slots, effects with opcodes/params/refs, scripts, dialog. JSON per CRE in `.cache/cre/pstee_clean/` (local) |
| [BG2 cre_full.csv](creatures/baldurs_gate_2/cre_full.csv) | 4,735 | same |
| [IWD cre_full.csv](creatures/icewind_dale/cre_full.csv) | 1,062 | same |
| [PST itm_spl_index.csv](items_spells/planescape/itm_spl_index.csv) | 898 | every ITM and SPL: names, type, price, abilities with damage and charges, spell level/type, icon and effect references. JSON per file in `.cache/itm_spl/pstee_clean/` (local) |
| [BG2 itm_spl_index.csv](items_spells/baldurs_gate_2/itm_spl_index.csv) | 4,515 | same |
| [IWD itm_spl_index.csv](items_spells/icewind_dale/itm_spl_index.csv) | 3,082 | same |
| [PST dlg_index.csv](dialogues/planescape/dlg_index.csv) | 854 | every DLG: states/transitions/actions counts, journal entries, globals set and read, creatures created, next-DLG chains, function names used. JSON per file in `.cache/dlg/pstee_clean/` (local) |
| [BG2 dlg_index.csv](dialogues/baldurs_gate_2/dlg_index.csv) | 2,884 | same |
| [IWD dlg_index.csv](dialogues/icewind_dale/dlg_index.csv) | 212 | same |
| [PST bam_index.csv](animations/planescape/bam_index.csv) | 2,704 | every BAM: version (V1/V2/BAMC-wrapped), frame count, cycles (= animation sequences) with their frame-index ranges, frame sizes, compressed-frame count. JSON per file in `.cache/bam/pstee_clean/` (local); `tools/bam.py preview NAME` renders a sheet |
| [BG2 bam_index.csv](animations/baldurs_gate_2/bam_index.csv) | 17,188 | same |
| [IWD bam_index.csv](animations/icewind_dale/bam_index.csv) | 20,764 | same |
| [animation_seed.csv](creatures/animation_sound_database/animation_seed.csv) | 1,077 | every animation id in the three games: class, BAM prefix, sounds, users |
| [allowed_creatures.md](creatures/allowed_creatures.md) | 105 | the only BG2 and IWD creature sprites the mod may use, with the rules for reusing them |
| [sprite_index.csv](../docs/sprite_gallery/sprite_index.csv) | 1,327 | every BG2 and IWD creature sprite, which page it is on, size. `tools/sprites.py` also builds three HTML galleries in `docs/sprite_gallery/`, committed for the GitHub Pages site |
| [pst_bodies.csv](creatures/planescape/pst_bodies.csv) | 103 | PST bodies: who can cast, attack, talk, run |
| [pst_spells.csv](creatures/planescape/pst_spells.csv) | 168 | every PST spell file: the only spells creatures may use |
| [spl_effects.csv](items_spells/planescape/spl_effects.csv) | 2,185 | every SPL effect block: opcode, target, power, parameters, timing, save, duration, level gates, projectile (PROJECTL.IDS number−1 + PRO availability). Built by `tools/spl_effects.py`; supersedes itm_spl_index's ability summary for spell effects |
| [porting_triage.csv](creatures/porting_triage.csv) | 5,797 | stage 5/6 triage: every BG2/IWD CRE tagged keep/drop by anim-id join against PST's casting bodies + the allowed-sprite list |
| [iwdee_families.csv](creatures/iwdee_families.csv) | 73 | IWD:EE creature families grouped by animation id: CRE count, hp/xp/ac ranges, races, known spells, scripted count, sounds |
| [bg2ee_families.csv](creatures/bg2ee_families.csv) | 61 | same for BG2:EE |
| [cross_game_families.csv](creatures/cross_game_families.csv) | 94 | Q66: IWD/BG2 families joined on anim id — 40 shared sprites / 33 IWD-only / 21 BG2-only (one porting vocabulary) |
| [q64_usedby_disagreements.csv](creatures/q64_usedby_disagreements.csv) | 256 | Q64: every allowed-list "Used by" name vs the anim-id join — 0 disagreements (the owner's recognition column is fully consistent) |
| [s63_curation.csv](creatures/s63_curation.csv) | 134 | stage 6.3 first pass: per-family keep-pool curation — 374 redundant CREs, dialog counts, default representative, humanoid flags |
| [iwd_family_64_draft.csv](creatures/iwd_family_64_draft.csv) | 73 | stage 6.4 IWD pass: family→lore-record match (matcher run — the manual [iwd_64_mappings_draft.md](creatures/iwd_64_mappings_draft.md) is authoritative and DONE 2026-12-17: all 73 families dispositioned — 59 lore-backed rows + the 14 no-source resolved: 5 printed sources, 3 proxies, 6 game-file-only owner flags) |
| [bg2_family_64_draft.csv](creatures/bg2_family_64_draft.csv) | 61 | stage 6.4 BG2 pass: family→lore match (rough first pass — the manual [bg2_64_mappings_draft.md](creatures/bg2_64_mappings_draft.md) is authoritative and DONE 2026-12-17: all 61 families dispositioned; the 4 no-cached-source families resolved — Fiend Red = psmc1 p029 Pit Fiend, Golem Mini → mm-clay-golem proxy, Greatcat Panther → mm Cat Great + game file; Burning Man / Dancing Sword game-file-only owner flags) + grab-bag flag (27/61 heterogeneous, classified in family_report.md) |
| [usage_index_draft.csv](creatures/usage_index_draft.csv) | 2,515 | stage 6.2 usage index (round 21, 2026-12-16): per-CRE area usage in BG2EE/IWD:EE — game, cre, animation_id, n_areas, n_actors, has_dialog_actor, areas_sample — built from the are.py V1.0 ARE caches (423 + 173 areas, 0 parse failures); group make-up = per-area actor lists in `.cache/are_bg2ee/` / `.cache/are_iwdee/` |
| [clean_vs_live.csv](mods/clean_vs_live.csv) | 18,318 | stage 8.4: every file the installed mods (UB-Reloaded 2.5, Revoiced 1.0, Forever) added or changed between pstee_clean and the live PST:EE install — name, ext, status, stem, sizes. Built by `tools/inst_diff.py`; chitin.key is byte-identical between the two installs |

## Environment

[inventory](00_environment/environment_inventory.md), [game versions](00_environment/game_versions.md), [tools](00_environment/available_tools.md), [books](00_environment/source_material_inventory.md), [book text quality](00_environment/book_text_quality.md)

## Planescape: Torment

- Areas: [Hive](planescape/areas/hive.md), [Mortuary](planescape/areas/mortuary.md), [under the Hive](planescape/areas/under_the_hive.md),
  [catacombs and nations](planescape/areas/catacombs_and_nations.md), [Lower Ward](planescape/areas/lower_ward.md),
  [Clerk's Ward and mazes](planescape/areas/clerks_ward_and_mazes.md), [Curst and Carceri](planescape/areas/curst_and_carceri.md),
  [Outlands and Baator](planescape/areas/outlands_and_baator.md), [Fortress of Regrets](planescape/areas/fortress_of_regrets.md),
  [Rubikon](planescape/areas/rubikon.md), [small dwellings](planescape/areas/small_dwellings.md); [maps](planescape/maps/README.md)
- Story: [timeline](planescape/story/story_timeline.md), [do not touch](planescape/story/do_not_touch.md), [companions](planescape/story/companions.md),
  [area states](planescape/story_state/area_states.md), [factions](planescape/factions/factions_in_game.md)
- [Existing encounters](planescape/existing_encounters/existing_encounters.md)

## Creatures

[PST roster](creatures/planescape/existing_roster.md), [humanoid kit](creatures/planescape/humanoid_kit.md), [BG2](creatures/baldurs_gate_2/README.md),
[IWD](creatures/icewind_dale/README.md), [comparison](creatures/cross_game_comparison/comparison.md),
[animations and sounds](creatures/animation_sound_database/README.md), [porting triage](creatures/porting_triage.md),
[family report (6.4)](creatures/family_report.md), [IWD ability→PST-spell mappings draft (6.4)](creatures/iwd_64_mappings_draft.md), [BG2 ability→PST-spell mappings draft (6.4)](creatures/bg2_64_mappings_draft.md), [Owner review package — Phase A open judgments (round 19)](OWNER_REVIEW.md)

## Books

[catalogue](dnd/sourcebook_catalog.md), [lore](dnd/planescape_lore.md), [ecology](dnd/planar_ecology.md), [encounter tables](dnd/random_encounter_tables.md),
[scenarios](dnd/adventure_scenarios.md), [factions](dnd/faction_research.md), [editions](dnd/edition_differences.md), [notes per book](dnd/sourcebooks/README.md),
[creature_lore_database.json](dnd/creature_lore_database.json)

## Technical

- [PST:EE differences](technical/infinity_engine/pstee_differences.md), [formats](technical/resource_formats/formats.md),
  [creatures](technical/creature_system/creature_system.md), [spawning](technical/area_system/spawning.md),
  [animation](technical/animation_system/animation_system.md), [port test](technical/animation_system/port_test.md),
  [sound](technical/sound_system/sound_system.md), [scripting](technical/scripting/scripting.md)
- WeiDU: [overview](technical/weidu/weidu_overview.md), [TP2](technical/weidu/tp2_reference.md), [creatures](technical/weidu/creature_installation.md),
  [areas](technical/weidu/area_patching.md), [scripts](technical/weidu/script_integration.md), [animations](technical/weidu/animation_installation.md),
  [sounds](technical/weidu/sound_installation.md), [compatibility](technical/weidu/compatibility_strategy.md), [testing](technical/weidu/installation_testing.md)
- Mods: [existing](mods/existing_mods.md), [compatibility](mods/compatibility.md), [conflicts](mods/resource_conflicts.md)

## Suggestions (phase B)

[ecology](encounters/region_ecology.md), [recommendations](encounters/encounter_recommendations.md), [coverage](encounters/area_encounter_coverage.md),
[story conflicts](encounters/story_conflict_analysis.md), [balance](encounters/encounter_balance_analysis.md),
[encounter_candidates.json](encounters/encounter_candidates.json), [creatures worth porting](creature_porting/recommended_creatures.md),
[porting_feasibility.json](creature_porting/porting_feasibility.json), [port specs](creature_porting/individual_creatures/README.md)

Final: [scope](final_recommendations/project_scope.md), [creatures](final_recommendations/recommended_creature_roster.md),
[encounters](final_recommendations/recommended_encounter_roster.md), [architecture](final_recommendations/implementation_architecture.md),
[roadmap](final_recommendations/development_roadmap.md), [risks](final_recommendations/risks.md), [unresolved](final_recommendations/unresolved_questions.md)

## Implementation (phases C and D, locked)

[IMPLEMENTATION_PLAN.md](implementation/IMPLEMENTATION_PLAN.md)
