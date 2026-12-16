# Original brief (owner's text, unchanged)

Kept word for word so nothing is lost. Where [PLAN.md](PLAN.md) differs from it, PLAN.md wins: it was written
after checking the real files, and it lists every difference in "Changes from the brief".

---

PROJECT: PLANESCAPE: TORMENT — COMPREHENSIVE CREATURE, ENCOUNTER & WORLD RESEARCH
You are the lead research engineer, Infinity Engine specialist, AD&D 2nd Edition researcher, Planescape lore researcher, game-world analyst, and encounter designer for a major Planescape: Torment expansion.
Your assignment is to conduct an extensive, evidence-driven investigation of:

1. Planescape: Torment and its entire world.
2. Baldur's Gate II and Icewind Dale as sources of reusable creatures, animations, sounds, abilities, and encounter designs.
3. AD&D 2nd Edition and Planescape sourcebooks.
4. Infinity Engine architecture, resource formats, creature mechanics, area files, scripting, and WeiDU modding.
5. The existing Planescape: Torment game world, including its maps, creature placements, story progression, factions, and encounter opportunities.

This is a research and planning project. Do not begin implementing the expansion.
The goal is to develop an exceptionally detailed understanding of the original game and its underlying systems, then produce a comprehensive, technically grounded plan for expanding its creatures and encounters without compromising its story, atmosphere, balance, or lore.
Do not rush. Depth, accuracy, completeness, and traceable evidence are more important than speed.
PART 1 — RESEARCH PHILOSOPHY
Follow these principles throughout the project.
1. Investigate before making recommendations
Do not recommend adding a creature simply because it exists in Baldur's Gate II or Icewind Dale.
Investigate:

* What is the creature?
* What is its D&D lore?
* Where does it originate?
* What environments does it inhabit?
* What does it normally do?
* Is it intelligent?
* Is it aggressive, territorial, neutral, organized, or opportunistic?
* Does it have a place in Planescape?
* Would it plausibly appear in this particular location?
* Would its presence make sense at this particular point in the story?

A creature being available in the Infinity Engine does not automatically make it appropriate for Planescape: Torment.
2. Evidence over assumptions
Distinguish between:

* Directly verified game data.
* Information extracted from game resources.
* Information documented in official sourcebooks.
* Information from official manuals.
* Information from community documentation.
* Your own interpretation or recommendation.

Never present an inference as an established fact.
When possible, record the exact source file, resource name, sourcebook title, page number, or relevant code location.
3. Preserve Planescape: Torment's identity
The objective is not to turn PST into Baldur's Gate or Icewind Dale.
Planescape: Torment has its own tone, themes, setting, narrative structure, and creature ecology.
The expansion should make the world feel more inhabited, dangerous, varied, and believable while remaining recognizably Planescape: Torment.
Avoid indiscriminate monster placement, generic dungeon encounters, excessive respawning, and unnecessary combat.
4. Build persistent documentation
You must create actual research documents on disk.
Do not rely on conversation history or a single enormous response.
Organize your discoveries into a permanent research library that future LLMs and developers can understand without repeating the investigation.
Use Markdown for documentation, JSON for structured databases, and CSV where tabular data is useful.
Create indexes and cross-references between documents.
PART 2 — INITIAL ENVIRONMENT AND RESOURCE AUDIT
Before researching, inspect the available directories and determine exactly what material is available.
Identify:

* Planescape: Torment Enhanced Edition installation.
* Baldur's Gate II installation.
* Icewind Dale installation.
* Infinity Engine tools.
* WeiDU installation.
* Near Infinity or other resource editors.
* Existing mod repositories.
* Existing PST:EE Forever source code.
* Downloaded tabletop books.
* PDFs, scanned documents, EPUBs, images, archives, and extracted game resources.

Do not assume every installation is the same version.
Record:

* Game title.
* Edition.
* Version.
* Installation path.
* Operating system.
* Resource formats.
* Available tools.
* Missing tools.
* Potential compatibility problems.

Create:
`research/00_environment/`
Include:

* `environment_inventory.md`
* `game_versions.md`
* `available_tools.md`
* `source_material_inventory.md`
* `research_status.md`

Produce a complete inventory of the available source material.
Do not modify original game installations or source files during research.
PART 3 — COMPLETE PLANESCAPE: TORMENT INVESTIGATION
This is one of the most important parts of the project.
You must understand Planescape: Torment as a complete game, not merely as a collection of maps and enemies.
Investigate the entire game.
3.1 Story and narrative
Research:

* Main storyline.
* Every major chapter and progression stage.
* Important side quests.
* Major NPCs.
* Companion stories.
* Factions.
* Important historical events.
* Major locations.
* World-state changes.
* Player decisions and their consequences.
* Areas that become accessible or inaccessible.
* Locations that change based on story progression.
* Important dialogue and narrative triggers.

Understand the relationship between the Nameless One, his incarnations, the companions, the factions, and the major events.
Identify where additional encounters could interfere with:

* Important conversations.
* Character introductions.
* Scripted scenes.
* Quest progression.
* Important revelations.
* Companion interactions.
* Existing combat encounters.
* Story-critical NPCs.

The objective is to understand where additional content could fit naturally without disrupting the original experience.
3.2 Complete area inventory
Inspect every available PST area resource.
Do not restrict yourself to areas that obviously contain combat.
For each area, document:

* Area filename and resource identifier.
* Display name.
* World location.
* Associated district or region.
* Connected areas.
* Entrance and exit locations.
* Area dimensions.
* Walkable regions.
* Walls and obstacles.
* Doors.
* Containers.
* Existing creature placements.
* Existing NPC placements.
* Existing scripts.
* Existing triggers.
* Existing encounters.
* Relevant story conditions.
* Potential encounter locations.
* Potential problems with adding encounters.

Create a master area database.
For every area, produce an individual report.
Suggested structure:
`research/planescape/areas/`
Example:

* `hive.md`
* `ragpickers_square.md`
* `alley_of_dangerous_angles.md`
* `mortuary.md`
* `weeping_stone_catacombs.md`
* `dead_nations.md`
* `warrens_of_thought.md`
* `lower_ward.md`
* `clerk_ward.md`
* `curst.md`
* `outlands.md`
* `baator.md`

These are examples, not an exhaustive list. Discover the actual areas from the game files.
3.3 Map and area file analysis
You must inspect the actual area resources, not just rely on walkthroughs or maps found online.
Investigate the Infinity Engine ARE format.
Extract and analyze:

* Creature placements.
* Creature resource references.
* Coordinates.
* Facing directions.
* Spawn flags.
* Spawn points.
* Doors.
* Containers.
* Triggers.
* Regions.
* Scripts.
* Entrance points.
* Area-specific metadata.

Where possible, generate visual representations of the maps.
Overlay:

* Existing creatures.
* Existing NPCs.
* Doors.
* Entrances.
* Containers.
* Trigger regions.
* Walkable areas.
* Potential encounter positions.

The purpose is to understand how the areas are physically structured and where encounters could realistically be placed.
Do not recommend positions without checking the actual map geometry.
Investigate whether existing creatures are positioned in meaningful groups, patrols, isolated placements, ambush positions, or scripted encounters.
Determine whether existing areas have unused or underutilized spaces.
Produce:
`research/planescape/maps/`
Include:

* Area map images where possible.
* Creature placement overlays.
* Placement inventories.
* Area geometry notes.
* Encounter opportunity reports.

PART 4 — BALDUR'S GATE II CREATURE RESEARCH
Treat Baldur's Gate II as a major source of creature resources.
The objective is to identify creatures that could plausibly be ported into Planescape: Torment.
Do not simply make a list of creature names.
Investigate the actual game resources.
4.1 Creature resource inventory
Inspect the available CRE resources.
For every potentially relevant creature, extract as much information as possible:
Identity

* Creature resource filename.
* Internal creature name.
* Display name.
* Creature type.
* Race.
* Alignment.
* General description.
* Source area or areas.
* Relevant encounter context.

Combat statistics
Extract the actual values rather than estimating them:

* Hit Dice.
* Level.
* Hit points.
* Armor Class.
* THAC0.
* Number of attacks.
* Damage.
* Damage types.
* Saving throws.
* Resistances.
* Immunities.
* Movement speed.
* Morale.
* Intelligence.
* Strength.
* Dexterity.
* Constitution.
* Wisdom.
* Intelligence score.
* Charisma.
* Experience value.
* Alignment.
* Race and class information where applicable.

Record all available fields, even when they are not immediately useful.
Do not assume every creature uses every statistic in the same way.
Abilities
Investigate:

* Innate abilities.
* Spellcasting.
* Special attacks.
* Summoning.
* Area-of-effect abilities.
* Status effects.
* Immunities.
* Regeneration.
* Invisibility.
* Teleportation.
* Weapon abilities.
* Defensive abilities.
* Scripts.
* AI behaviour.

Extract spell and item references and investigate their dependencies.
Visual resources
Identify:

* Animation identifiers.
* Animation type.
* Palette.
* BAM references.
* Paperdoll resources, if applicable.
* Portraits.
* Shadows.
* Weapon animations.
* Attack animations.
* Death animations.
* Casting animations.
* Hit animations.

Determine whether the animation is compatible with PST:EE.
Audio resources
Identify:

* Creature soundset.
* Attack sounds.
* Selection sounds.
* Movement sounds.
* Pain sounds.
* Death sounds.
* Ambient sounds.
* Special ability sounds.
* Voice lines.

Determine which sound resources can be reused and whether they are appropriate for Planescape.
4.2 Creature encounter context
For every creature, investigate how it is actually used in BG2.
Identify:

* Areas where it appears.
* What other creatures accompany it.
* Typical group composition.
* Whether it is a boss, guard, patrol, summoned creature, random encounter, or ordinary enemy.
* Whether it is associated with a faction.
* Its intended difficulty.
* Its environmental context.
* Whether it appears through scripts or static placement.

Do not examine CRE files in isolation.
The surrounding ARE files and scripts are equally important.
4.3 BG2 creature database
Build a searchable database:
`research/creatures/baldurs_gate_2/`
Produce:

* `creature_index.json`
* `creature_index.csv`
* Individual creature reports.
* Animation reference database.
* Soundset reference database.
* Spell dependency database.
* Encounter composition database.

Each creature should have a unique record and traceable source references.
PART 5 — ICEWIND DALE CREATURE RESEARCH
Repeat the same investigation for Icewind Dale.
Icewind Dale is particularly valuable for:

* Monsters.
* Wilderness creatures.
* Undead.
* Elementals.
* Giants.
* Demons.
* Aberrations.
* Dungeon enemies.
* Unusual creature variants.
* Creature animations.
* Creature soundsets.
* Group encounters.

Do not limit the investigation to creatures that are already present in PST.
Identify creatures that are missing from PST but make sense in the Planescape setting.
Investigate the areas and encounters in which these creatures appear.
Extract the same detailed CRE information as BG2.
Pay particular attention to:

* Creature variants.
* Differences between creatures sharing animations.
* Special attacks.
* Spell abilities.
* Resistances.
* Immunities.
* Unique sounds.
* Animation compatibility.

Create:
`research/creatures/icewind_dale/`
Produce:

* `creature_index.json`
* `creature_index.csv`
* Individual creature reports.
* Animation reference database.
* Soundset reference database.
* Spell dependency database.
* Encounter composition database.

PART 6 — CREATURE CROSS-GAME COMPARISON
Now compare PST, BG2, and Icewind Dale.
The objective is to identify creatures that can be ported into PST:EE.
Create a master creature database.
For each creature, determine:

1. Does PST already contain this creature?
2. Does PST contain a similar creature?
3. Does BG2 contain a suitable version?
4. Does Icewind Dale contain a suitable version?
5. Does the creature have a compatible animation?
6. Does the creature have usable sounds?
7. Does it require additional spells, items, or scripts?
8. Are its statistics appropriate for PST?
9. Does it fit Planescape lore?
10. Where could it appear?

Identify duplicate creatures and variants.
Where two games contain the same creature, compare their actual resources.
Do not assume the versions are identical.
Investigate which implementation offers the most appropriate:

* Statistics.
* Abilities.
* Animation.
* Sound.
* AI.
* Equipment.
* Behaviour.

6.1 Creature porting feasibility
Assign every candidate a technical assessment:

* Directly reusable.
* Reusable with CRE conversion.
* Requires animation remapping.
* Requires spell conversion.
* Requires script adaptation.
* Requires sound conversion.
* Requires significant reconstruction.
* Not currently practical.

Do not assume that a creature can simply be copied between games.
Investigate differences in:

* CRE versions.
* Animation identifiers.
* Spell resources.
* Item resources.
* 2DA files.
* AI scripts.
* Sound references.
* Game-specific engine behaviour.

6.2 Planescape suitability
Create a separate lore assessment for every candidate.
Use these categories:

* Strong Planescape fit.
* Plausible planar visitor.
* Appropriate only in specific planes.
* Appropriate only in specific environments.
* Requires narrative justification.
* Poor fit.
* Incompatible with established lore.

Explain the reasoning.
A creature's existence in D&D does not automatically mean it belongs in Sigil.
PART 7 — DEEP DIVE INTO D&D AND PLANESCAPE BOOKS
You have access to a collection of downloaded tabletop books.
You must systematically investigate this collection.
Do not merely search the filenames or skim the first few pages.
7.1 Document processing
Inventory every available document.
Determine:

* Title.
* Edition.
* Publisher.
* Publication date.
* Sourcebook type.
* Number of pages.
* Whether it contains selectable text.
* Whether it is image-based.
* Whether OCR is necessary.
* Whether tables, diagrams, or illustrations need separate inspection.

For scanned PDFs, use OCR.
For documents with existing text, extract the text directly.
For difficult documents, inspect page images to ensure OCR has not lost important information.
Pay particular attention to:

* Monster descriptions.
* Encounter tables.
* Random encounter tables.
* Planar encounter tables.
* Environmental descriptions.
* Creature ecology.
* Faction descriptions.
* Locations.
* Adventure scenarios.
* Dungeon encounters.
* NPCs.
* Planar geography.
* Special abilities.
* Creature statistics.

Do not discard tables or sidebars. They may contain some of the most useful encounter material.
7.2 Sourcebook research
Prioritize material relevant to Planescape and AD&D 2nd Edition.
Investigate the available equivalents of:

* Planescape Campaign Setting.
* Monstrous Compendium Outer Planes Appendix.
* Planes of Chaos.
* Planes of Law.
* Planes of Conflict.
* Faces of Evil: The Fiends.
* A Guide to the Astral Plane.
* Other Planescape supplements.
* AD&D 2E Monster Compendiums.
* AD&D 2E Dungeon Master's Guide.
* Relevant adventure modules.

Also investigate relevant later-edition Planescape material where it offers useful additional information.
Keep edition differences clearly documented.
Do not silently mix 2E, 3E, and 5E creature statistics.
7.3 Extract usable information
For every relevant creature or encounter, document:

* Name.
* Sourcebook.
* Page number.
* Edition.
* Creature description.
* Habitat.
* Behaviour.
* Intelligence.
* Motivation.
* Social structure.
* Combat abilities.
* Special abilities.
* Relationships with other creatures.
* Environmental requirements.
* Encounter examples.
* Relevant Planescape lore.

For every useful encounter table, record:

* Sourcebook.
* Page.
* Table title.
* Environment.
* Encounter frequency, if provided.
* Roll ranges.
* Encounter result.
* Number of creatures.
* Special conditions.

Preserve the original reference information so a developer can return to the exact source.
Do not reproduce entire copyrighted sourcebooks in your generated documents. Produce original summaries, structured research notes, and short factual extracts with proper references.
7.4 Adventure and scenario analysis
Identify useful scenarios from the books.
Investigate how they can inspire encounters in PST.
Look for:

* Wandering monsters.
* Patrols.
* Territorial creatures.
* Faction disputes.
* Ambushes.
* Environmental hazards.
* Prisoner encounters.
* Planar travelers.
* Rare creatures.
* Unique named encounters.
* Small quest opportunities.
* Multi-stage encounters.

Create a reusable encounter-design library.
Store this under:
`research/dnd/`
Create:

* `sourcebook_catalog.md`
* `planescape_lore.md`
* `creature_lore_database.json`
* `random_encounter_tables.md`
* `adventure_scenarios.md`
* `planar_ecology.md`
* `faction_research.md`
* `edition_differences.md`
* Individual sourcebook research documents.

PART 8 — INFINITY ENGINE TECHNICAL RESEARCH
You must become thoroughly familiar with the Infinity Engine and PST:EE's implementation.
Research the formats and systems used by the game.
Do not rely solely on general Infinity Engine documentation. Verify how PST:EE actually uses each resource.
Investigate:
8.1 Resource formats

* ARE.
* CRE.
* BAM.
* BCS.
* BAF.
* DLG.
* ITM.
* SPL.
* EFF.
* 2DA.
* IDS.
* WED.
* TIS.
* MOS.
* WAV.
* CHR.
* SAV.
* Other relevant formats.

For each format, document:

* Purpose.
* Internal structure.
* Relevant fields.
* Resource dependencies.
* Version differences.
* Tools that can inspect or modify it.
* Potential risks when modifying it.

8.2 Creature implementation
Understand exactly how creatures work in PST:EE.
Investigate:

* Creature resource structure.
* CRE statistics.
* Animation references.
* Soundset references.
* Spellcasting.
* Inventory.
* Equipment.
* AI scripts.
* Creature scripts.
* Spawn mechanics.
* Creature placement in ARE files.
* Death behaviour.
* Experience rewards.
* Loot.
* Faction and allegiance.
* Dialogue interactions.

Determine how to introduce a new creature safely.
8.3 Area implementation
Investigate:

* ARE structure.
* WED structure.
* Area transitions.
* Creature placements.
* Trigger regions.
* Scripted spawns.
* Spawn points.
* Area scripts.
* Global scripts.
* Story-state conditions.
* Persistent area state.

Determine how new encounters can be installed without corrupting existing areas or breaking other mods.
8.4 Animation system
This is especially important.
Investigate:

* Infinity Engine animation types.
* Animation identifiers.
* BAM structure.
* Creature animation sequences.
* Directional animations.
* Palette handling.
* Shadows.
* Weapon animations.
* Death animations.
* Special effects.
* Animation compatibility between PST, BG2, and Icewind Dale.

Determine exactly which animations can be reused in PST:EE and what conversion or remapping is necessary.
8.5 Sound system
Investigate:

* Creature soundsets.
* WAV resources.
* Sound references.
* Soundset identifiers.
* Voice and effect playback.
* Differences between games.
* Resource naming conventions.

Determine how to bring creature sounds into PST:EE without breaking existing sound references.
PART 9 — WEIDU AND MOD INSTALLATION RESEARCH
Conduct a thorough investigation of WeiDU.
This expansion should be designed as a proper Infinity Engine mod.
Research:

* WeiDU installation architecture.
* TP2 syntax.
* COPY.
* COPY_EXISTING.
* COPY_EXISTING_REGEXP.
* REPLACE_TEXTUALLY.
* APPEND.
* EXTEND_TOP.
* EXTEND_BOTTOM.
* INSERT.
* ADD_CRE_ITEM.
* SAY.
* PATCH_IF.
* READ_BYTE.
* READ_SHORT.
* READ_LONG.
* WRITE_BYTE.
* WRITE_SHORT.
* WRITE_LONG.
* Binary patching.
* Resource installation.
* Tra file localization.
* Component organization.
* Mod dependencies.
* Installation order.
* Uninstallation.
* Compatibility with other mods.
* WeiDU backup and restoration behaviour.

Investigate established mods to understand real-world practices.
Pay particular attention to:

* How existing mods add creatures.
* How they patch ARE files.
* How they add scripts.
* How they install new BAM resources.
* How they handle conflicts.
* How they avoid overwriting other mods.
* How they handle different game versions.

Produce practical documentation and examples.
Create:
`research/technical/weidu/`
Include:

* `weidu_overview.md`
* `tp2_reference.md`
* `creature_installation.md`
* `area_patching.md`
* `script_integration.md`
* `animation_installation.md`
* `sound_installation.md`
* `compatibility_strategy.md`
* `installation_testing.md`

Do not write the actual expansion installer yet.
PART 10 — EXISTING PST:EE MOD RESEARCH
Investigate the existing PST:EE mod ecosystem.
Prioritize:

* PST-UB-Reloaded.
* Qwinn's Fixpack.
* Existing creature and encounter modifications.
* Existing area modifications.
* Existing PST:EE script modifications.
* Existing WeiDU projects.

Determine:

* What creatures have already been restored?
* What encounters have already been added?
* What areas have been modified?
* Which resources are already used?
* Which areas are already heavily modified?
* Which scripts are commonly patched?
* Which existing mods may conflict with the proposed expansion?

Inspect the actual mod files where available.
Do not duplicate restored content.
Produce a compatibility and overlap report.
PART 11 — ENCOUNTER DESIGN AND WORLD ECOLOGY
Now combine everything you have learned.
The objective is to identify opportunities to make PST feel more alive.
Do not simply scatter monsters throughout the game.
Build a coherent encounter ecology.
11.1 Encounter categories
Investigate opportunities for:

* Static encounters.
* Wandering encounters.
* Patrols.
* Ambushes.
* Territorial creatures.
* Faction conflicts.
* Creature migrations.
* Environmental encounters.
* Rare encounters.
* Named enemies.
* Mini-bosses.
* Reinforcement encounters.
* Scripted encounters.
* Story-dependent encounters.
* Optional combat.
* Non-hostile encounters.

11.2 Location-specific ecology
For every PST area, investigate:

* Which creatures plausibly inhabit it?
* Why are they there?
* What do they eat?
* What are they doing?
* Are they protecting territory?
* Are they affiliated with a faction?
* Are they hunting?
* Are they scavenging?
* Are they guarding something?
* Are they fighting another group?
* Would they attack the player?
* Could they be negotiated with?
* Could they flee?
* Could they react to player actions?

Think about the world as an interconnected ecosystem.
Examples of questions to investigate:

* How do the Rat Collective and cranium rats interact?
* What creatures would plausibly inhabit the Hive?
* Which creatures would enter the Lower Ward?
* What types of undead would exist near the Dead Nations?
* Which creatures could plausibly inhabit the Warrens of Thought?
* How should Curst's encounters change after its transformation?
* What would a devil patrol look like in Baator?
* What creatures might be encountered in the Outlands?
* Which planar creatures would be visitors rather than permanent inhabitants?

These are research questions, not predetermined answers.
11.3 Story-state awareness
Investigate how encounter populations should change depending on the player's progression.
Examples:

* Before and after major faction events.
* Before and after the Curst transformation.
* Changes in faction control.
* Areas affected by companion quests.
* Changes caused by major player decisions.
* Areas that should become more dangerous or safer.

Never introduce an encounter that contradicts an established story event.
11.4 Encounter composition
Investigate the actual combat capabilities of the available creatures.
Design potential encounter groups using:

* Frontline enemies.
* Ranged attackers.
* Spellcasters.
* Support creatures.
* Summoners.
* Leaders.
* Guards.
* Scouts.
* Ambushers.

Consider the implications of the BG3-style turn-based combat system being developed for PST:EE Forever.
Analyze:

* Number of combatants.
* Initiative.
* Movement.
* Battlefield dimensions.
* Ability ranges.
* Area-of-effect abilities.
* Reinforcements.
* Morale.
* Retreat.
* Encounter duration.
* Difficulty.
* Party composition.

Do not blindly import BG2 encounter sizes or difficulty.
An encounter that works in real-time-with-pause may behave very differently in turn-based combat.
PART 12 — ENCOUNTER OPPORTUNITY DATABASE
Create a master database of potential encounters.
Every proposed encounter must have:

* Unique identifier.
* Location.
* Area resource.
* Exact proposed placement or placement region.
* Story-state requirements.
* Creature composition.
* Creature resource references.
* Lore justification.
* Narrative justification.
* Encounter type.
* Expected difficulty.
* Combat roles.
* Potential dialogue.
* Potential noncombat outcomes.
* Respawn behaviour.
* XP implications.
* Loot implications.
* Technical dependencies.
* Compatibility risks.
* Supporting source references.

Create:
`research/encounters/encounter_candidates.json`
Also create:

* `encounter_candidates.csv`
* `encounter_recommendations.md`
* `area_encounter_coverage.md`
* `story_conflict_analysis.md`
* `encounter_balance_analysis.md`

Do not fabricate exact map coordinates. Only provide coordinates after examining the actual map resources.
PART 13 — FUTURE CREATURE PORTING SPECIFICATIONS
For every creature recommended for eventual porting, create a detailed technical specification.
Example:
`research/creature_porting/creature_name.md`
Each report must include:
Original source

* Source game.
* CRE resource.
* Source area.
* Sourcebook references.

Creature data

* Complete extracted statistics.
* Abilities.
* Spell references.
* Inventory.
* Scripts.
* AI.
* Experience.
* Loot.

Visual resources

* Animation identifier.
* BAM dependencies.
* Directional sequences.
* Palette.
* Shadows.
* Portraits.
* Compatibility notes.

Audio resources

* Soundset.
* WAV dependencies.
* Sound mapping.
* Compatibility notes.

PST adaptation

* Recommended PST creature statistics.
* Any necessary mechanical adjustments.
* Required resource conversions.
* Lore justification.
* Proposed PST locations.
* Encounter compositions.
* Story-state requirements.

Technical implementation

* Required files.
* Resource naming.
* WeiDU installation approach.
* Dependency list.
* Potential conflicts.
* Testing requirements.

Important: Preserve the original source statistics as a separate reference. Any proposed PST balancing changes must be documented separately. Never silently alter the source creature's values.
PART 14 — RESEARCH QUALITY AND VALIDATION
You must validate your work.
Do not assume that a resource is compatible because it can be extracted.
Do not assume a creature's animation works because the identifier exists.
Do not assume a spell works because its resource file exists.
Investigate dependencies.
For each candidate creature, determine whether its complete dependency chain is available.
Where possible, perform non-destructive technical tests in a separate working directory.
Validate:

* Resource readability.
* CRE extraction.
* Animation references.
* Sound references.
* Spell dependencies.
* Script references.
* Area placement references.
* WeiDU installation feasibility.

Maintain a list of unresolved questions.
Never invent missing data.
Use explicit labels:

* VERIFIED
* PARTIALLY VERIFIED
* INFERRED
* UNKNOWN
* NOT APPLICABLE

PART 15 — REQUIRED RESEARCH DOCUMENTATION STRUCTURE
Build the following persistent directory:
research/
│
├── README.md
├── MASTER_INDEX.md
├── RESEARCH_STATUS.md
│
├── 00_environment/
│ ├── environment_inventory.md
│ ├── game_versions.md
│ ├── available_tools.md
│ └── source_material_inventory.md
│
├── planescape/
│ ├── story/
│ ├── factions/
│ ├── areas/
│ ├── maps/
│ ├── existing_encounters/
│ └── story_state/
│
├── creatures/
│ ├── planescape/
│ ├── baldurs_gate_2/
│ ├── icewind_dale/
│ ├── cross_game_comparison/
│ └── animation_sound_database/
│
├── dnd/
│ ├── sourcebook_catalog.md
│ ├── planescape_lore.md
│ ├── creature_lore_database.json
│ ├── planar_ecology.md
│ ├── random_encounter_tables.md
│ ├── adventure_scenarios.md
│ ├── faction_research.md
│ └── sourcebooks/
│
├── technical/
│ ├── infinity_engine/
│ ├── resource_formats/
│ ├── creature_system/
│ ├── area_system/
│ ├── animation_system/
│ ├── sound_system/
│ ├── scripting/
│ └── weidu/
│
├── mods/
│ ├── existing_mods.md
│ ├── compatibility.md
│ └── resource_conflicts.md
│
├── encounters/
│ ├── encounter_candidates.json
│ ├── encounter_candidates.csv
│ ├── encounter_recommendations.md
│ ├── area_encounter_coverage.md
│ ├── story_conflict_analysis.md
│ └── encounter_balance_analysis.md
│
├── creature_porting/
│ ├── recommended_creatures.md
│ ├── porting_feasibility.json
│ └── individual_creatures/
│
└── final_recommendations/
├── project_scope.md
├── recommended_creature_roster.md
├── recommended_encounter_roster.md
├── implementation_architecture.md
├── development_roadmap.md
└── unresolved_questions.md
You may expand this structure as necessary.
The directory structure is a starting point, not a restriction.
PART 16 — FINAL DELIVERABLES
At the conclusion of research, produce a comprehensive report answering the following questions.
A. What does PST actually need?

* Which areas feel underpopulated?
* Which areas have room for additional encounters?
* Which locations should remain largely untouched?
* Where are additional enemies appropriate?
* Where would additional NPCs or neutral creatures be more appropriate?
* Which story events should influence encounters?

B. What creatures should be ported?
Produce a thoroughly researched list of candidates from BG2 and Icewind Dale.
For each creature explain:

* Why it belongs in Planescape.
* Where it could appear.
* Which original game resources should be used.
* Whether its animation works.
* Whether its sounds work.
* Whether its abilities work.
* What adjustments are needed.
* What its technical dependencies are.

C. What encounter content should be added?
Produce a substantial encounter proposal covering the entire game.
Include ordinary encounters, faction encounters, patrols, ambushes, rare encounters, and memorable scripted scenarios.
Avoid padding the list with repetitive variations of the same fight.
D. What is technically feasible?
Provide a detailed technical assessment of:

* Creature porting.
* Animation reuse.
* Sound reuse.
* Spell dependencies.
* CRE conversion.
* ARE modification.
* BCS scripting.
* WeiDU installation.
* Compatibility with PST:EE and existing mods.

E. What should the development architecture look like?
Recommend a maintainable architecture for authoring and installing encounters.
Consider:

* Structured JSON encounter definitions.
* Creature resource manifests.
* Reusable creature templates.
* Area-specific encounter definitions.
* Story-state conditions.
* WeiDU installation generation.
* Resource validation.
* Compatibility checks.
* Automated tests.

Do not implement this architecture yet. Document the recommended design.
F. What are the risks?
Identify:

* Lore conflicts.
* Story conflicts.
* Resource incompatibilities.
* Animation problems.
* Sound problems.
* Balance problems.
* Experience farming.
* Respawn exploits.
* Area modification conflicts.
* Installation order problems.
* Performance concerns.
* Potential save-game problems.

Be candid and specific.
PART 17 — WORK EXECUTION STRATEGY
This is a large research project.
Work in stages.
Do not attempt to read every book, inspect every creature, analyze every map, and write every report in one context window.
Use persistent files.
Maintain `RESEARCH_STATUS.md` continuously.
At the beginning of each work session:

1. Read the master index.
2. Read the research status.
3. Identify incomplete research.
4. Resume from the highest-priority unfinished task.

At the end of each session:

1. Save all findings.
2. Update the relevant databases.
3. Update the master index.
4. Update the research status.
5. Record unresolved questions.
6. Record the next concrete research tasks.

If context becomes limited, stop at a sensible point, save progress, and continue in a fresh context.
Do not repeatedly regenerate documents that already exist. Update them incrementally.
Do not create hundreds of shallow, repetitive documents just to inflate the document count. Every document must contain useful, verifiable research.
Prioritize completeness of the underlying data.
PART 18 — STRICT RULES

1. Do not begin implementing the mod.
2. Do not modify original game installations.
3. Do not overwrite existing resources.
4. Do not invent creature statistics.
5. Do not invent map coordinates.
6. Do not invent sourcebook page references.
7. Do not assume compatibility between Infinity Engine games.
8. Do not confuse different D&D editions.
9. Do not recommend creatures solely because they are available.
10. Do not compromise PST's established narrative.
11. Do not ignore existing PST mods.
12. Do not skip the actual game resource analysis.
13. Do not rely exclusively on internet descriptions when local game files are available.
14. Do not stop after producing a preliminary list.
15. Do not treat the first research pass as complete.
16. Do not redistribute copyrighted game assets or sourcebook material as part of public research documentation. Keep original assets in their respective installations and use the research library for references, extracted metadata, and original analysis.

When evidence is missing, investigate further or explicitly document the uncertainty.
FIRST ACTION
Begin by auditing the available environment and source material.
Determine what games, installations, books, tools, and repositories are accessible.
Then create the research directory and initial documentation.
Produce a research execution plan identifying the major investigation stages and their dependencies.
Do not immediately start recommending monsters.
The first objective is to establish what material is available and how to systematically investigate it.
The end goal is to understand Planescape: Torment, its world, its story, its creatures, its maps, the Infinity Engine, and the available D&D material deeply enough that we can design a large, coherent, technically sound encounter and creature expansion based on evidence rather than guesswork.
