# Master index

`python -I research/tools/check.py --todo` lists which of these are still skeletons.

## Start here

| File | What |
|---|---|
| [HANDOFF.md](HANDOFF.md) | how to continue in a new chat |
| [PLAN.md](PLAN.md) | phases, stages, gates, key facts |
| [RESEARCH_STATUS.md](RESEARCH_STATUS.md) | progress, next tasks, open questions |
| [CONVENTIONS.md](CONVENTIONS.md) | labels, citations, ids, grades |
| [BRIEF.md](BRIEF.md) | the owner's original request, word for word |
| `templates/`, `schemas/` | report templates, required fields of the JSON files |

## Data that exists now

| File | Rows | What |
|---|---|---|
| [area_index.csv](planescape/areas/area_index.csv) | 208 | every PST area: size, creatures by source, doors, exits, changed by mods |
| [PST creature_seed.csv](creatures/planescape/creature_seed.csv) | 1,093 | name, animation, level, HP, AC, THAC0, XP, class, scripts |
| [BG2 creature_seed.csv](creatures/baldurs_gate_2/creature_seed.csv) | 4,735 | same |
| [IWD creature_seed.csv](creatures/icewind_dale/creature_seed.csv) | 1,062 | same |
| [animation_seed.csv](creatures/animation_sound_database/animation_seed.csv) | 1,077 | every animation id in the three games: class, BAM prefix, sounds, users |
| [allowed_creatures.md](creatures/allowed_creatures.md) | 110 | the only BG2 and IWD creature sprites the mod may use, with the rules for reusing them |
| [sprite_index.csv](creatures/sprite_gallery/sprite_index.csv) | 1,327 | every BG2 and IWD creature sprite, which page it is on, size. `tools/sprites.py` also builds three local HTML galleries next to it (not in git) |
| [pst_bodies.csv](creatures/planescape/pst_bodies.csv) | 103 | PST bodies: who can cast, attack, talk, run |
| [pst_spells.csv](creatures/planescape/pst_spells.csv) | 168 | every PST spell file: the only spells creatures may use |

## Environment

[inventory](00_environment/environment_inventory.md), [game versions](00_environment/game_versions.md), [tools](00_environment/available_tools.md), [books](00_environment/source_material_inventory.md)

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
[animations and sounds](creatures/animation_sound_database/README.md)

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
