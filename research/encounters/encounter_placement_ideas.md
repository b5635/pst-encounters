# Encounter and placement ideas (owner brainstorm)

| Status | done |
|---|---|
| Stage | none — owner-requested brainstorm, 2026-12-24 (not a stage deliverable; the formal deliverables it anticipated now exist — stages 10-12 filled 2026-12-24: [region_ecology.md](region_ecology.md), [area_encounter_coverage.md](area_encounter_coverage.md), [encounter_recommendations.md](encounter_recommendations.md), [encounter_balance_analysis.md](encounter_balance_analysis.md), [../final_recommendations/](../final_recommendations/)) |
| Built from | completed research only: stage 3 (area verdicts, [planescape/areas/](../planescape/areas/)), stage 4 ([do_not_touch.md](../planescape/story/do_not_touch.md), [area_states.md](../planescape/story_state/area_states.md)), stages 5/6 ([allowed_creatures.md](../creatures/allowed_creatures.md), [family_report.md](../creatures/family_report.md), [pst_bodies.csv](../creatures/planescape/pst_bodies.csv)), the existing mod ([modgen.py](../tools/mapgen/modgen.py) groups), stage-7 book notes ([dnd/sourcebooks/](../dnd/sourcebooks/)) |
| Rule | **Every line below is an IDEA (INFERRED), not a roster decision.** The formal stage-11 deliverables now exist (filled 2026-12-24 on the owner's instruction) and supersede this brainstorm where they overlap; nothing here is built until the owner picks it at G2a and approves the plan at G2. No stats, counts or XP are promised here — the formal records carry the real numbers. |

## Hard rules these ideas obey

1. Sprites only from [allowed_creatures.md](../creatures/allowed_creatures.md) (owner's list; recolors and
   sprite-reuse as another creature allowed, rule 3/5 there). PST's own creatures and bodies are free
   ([pst_bodies.csv](../creatures/planescape/pst_bodies.csv), 47+ bodies).
2. Humanoids are new CREs on PST bodies — no ported human/elf sprites (PLAN ground rule 2).
3. PST spells only ([pst_spells.csv](../creatures/planescape/pst_spells.csv), 168 spells); no SPL is ported;
   abilities with no PST analogue are dropped, not replicated (PLAN ground rule 4).
4. [do_not_touch.md](../planescape/story/do_not_touch.md) wins: Table A (protect traps/containers in the nine
   `add` rooms), Table B (protect lists in `add_neutral` areas). `leave_alone`/`unsure` areas stay off-limits.
5. No respawn farms, no padding with the same fight twice, nothing that blocks a conversation or a quest
   (PLAN ground rule 8). "Leave alone" is a valid result (ground rule 7).
6. Every idea must pass [story_conflict_analysis.md](story_conflict_analysis.md) (stage 11) before it is built,
   and respect the creature rules in CLAUDE.md (memorised spells, `SEES`, `SELF_HIT`, gender-fitting bodies)
   and turn-based play (PLAN fact 6).

## What already exists — do not re-propose

The owner's scoped G2 (2026-12-17, [RESEARCH_STATUS.md](../RESEARCH_STATUS.md)) produced the Sigil ambush maps
mod: random waylay fights between Sigil areas on generated Hive maps ([modgen.py](../tools/mapgen/modgen.py)).
Its current 11 groups (VERIFIED, modgen.py group table): **1 Cutthroats** (PST's own Hive Thugs),
**2 Collectors**, **3 Hedge wizard** (flavours: animated armour / earth elementals / air elementals),
**5 Xaositects**, **6 Rat swarm** (incl. the wererat rat-priest, our idea), **8 Shadows** (night),
**9 Ghouls** (night), **13 Yuan-ti flesh traders** (level-gated), **14 Tieflings**, **15 Necromancer**
(BG2 skeletons + skeleton priest), **16 Bounty hunters** (orog band / mixed company).

The owner **dropped** these on 2026-12-18 — do not propose them again without asking first: Aoskar faithful
(group 4), Dustman renegade (7), Fiend broker (10), Otyugh (11 — sprite off the allowed list), Foundry golem
(12); and fire elementals inside the hedge-wizard group ("fire left out for now").

## Placement surfaces (stage-3 verdicts, VERIFIED)

- **`add` — the nine empty rooms** (0 actors, 0 INI; protect traps/containers only, do_not_touch Table A):
  AR0306B, AR0306C (Hive, maze-adjacent), AR0513 (Godsmen Foundry cannon room 2), AR3013A-D (Foundry
  bookshelf rooms ×4), AR1402 (Mosaic Crypt), AR1403 (Dismembered Crypt, spike traps).
- **`add_neutral` — additions allowed with protect lists**: Hive AR0100, AR0300, AR0301, AR0400; Mortuary
  AR0200, AR0203, AR0206; Under the Hive AR0105, AR0108, AR2000; Lower Ward AR0500, AR0504, AR0507;
  Clerk's Ward AR0600, AR0603, AR0606, AR0611; Curst/Carceri AR0705, AR0903, AR3015; Catacombs AR1400,
  AR1404, AR1405, AR1700; Outlands AR1100; small dwellings AR3004C, AR3005C, AR3007B, AR3008A, AR3008C,
  AR3010B, AR3011A-C; Rubikon AR1301-AR1364 (the 64 empty maze rooms).
- **`unsure`**: AR0613 (sealed shell, zero entrances — [clerks_ward_and_mazes.md](../planescape/areas/clerks_ward_and_mazes.md)).
- Everything else is `leave_alone` — off-limits by construction.

## Ideas by region

### The Hive

- **Something in the walls (AR0306B/C, `add`).** The two empty maze-adjacent rooms are vermin-nest material:
  a nest of PST's own cranium rats (`RAT*`, `MANY*`, body 0xF008) with one wererat look-out (0xF048). Type:
  fight-or-flee, small. Why: the rooms sit between the Marketplace and the alleys where the existing Rat
  swarm group already operates, so the flavour is continuous. Caution: the two containers in AR0306B and the
  one in AR0306C stay untouched (do_not_touch Table A).
- **The chaos squat (AR0301 or AR0306B/C, idea).** Xaositects squat in the Hive (VERIFIED lore: In the Cage
  pp. 100, 113 — cited in [modgen.py](../tools/mapgen/modgen.py) comments). A squat scene: graffiti, a
  locked-room puzzle, brawlers that fight if provoked (the existing Xaositects group's bodies, PST-based).
  Type: neutral scene → fight if provoked. Why: extends a group the mod already fields into a fixed place.
- **Marketplace flash-fight (AR0300, `add_neutral`).** A Cutthroat-style mugging gone wrong in the crowd —
  PST thug bodies only, no new sprites. Type: short fight in a crowd. Caution: the eight merchants, Dabus,
  the Dustmen presence and Grace/Morte NPCs are protected (do_not_touch Table B, hive row); keep the fight
  out of their trigger footprints; safe distances are UNKNOWN until playtested (Q55).
- **Gang-turf swing (AR0301, `add_neutral`).** The alley already switches gang outcome on
  `0301_Respawn_Good`/`_Bad` (VERIFIED, hive.md respawn table). Idea: a neutral bystander or a looter who
  reacts to which gang won — a story-reactive vignette, not a fight. Caution: Blackrose/Krystall/Rotten
  William dialogs protected.
- **Lost mephit (any Hive alley, idea).** The Imp sprite (`MIMP`) already plays mephits in BG2:EE data
  (VERIFIED, [family_report.md](../creatures/family_report.md) fire-mephit proof of concept); a fire mephit's
  flame breath maps to Fiery Rain `SPWI313` (INFERRED, [bg2_64_mappings_draft.md](../creatures/bg2_64_mappings_draft.md)).
  A mephit that slipped through a portal into the Hive: small fight or cornered-animal scene. Note: the owner
  excluded fire elementals from the hedge-wizard group — this is a different, single-creature idea, but flag
  it at G2a if fire content is unwelcome.
- **Do NOT add near:** AR0400's ambush trigger region and the Annah cutscene flag; AR0100's portal-quest
  scenes (Mhult/Fleece/One-Ear/Porphiron, Dabus respawns) — all protected (do_not_touch Table B).

### Mortuary and Mausoleum (Dustmen HQ — VERIFIED lore: In the Cage ×3, The Factol's Manifesto)

- **The wrong body (AR0206 Open Tomb, `add_neutral`, 0 actors).** A tomb that is already open — something
  got out, or something was left in. PST's own zombie bodies (0xF04B/0x4C) or the Skeleton Worker family
  (0xF03C, `DN_SKEL*`); no new sprite needed. Type: small fight or discovery scene. Caution: the three
  Trigger Point regions and the container/items stay protected.
- **The Dead Truce vignette (AR0200/AR0203, idea).** The Factol's Manifesto says undead spare Dustmen
  (VERIFIED lore cite in [RESEARCH_STATUS.md](../RESEARCH_STATUS.md) stage-7 log: factol p. 50). Idea: a
  crypt where zombies ignore the Dustmen on duty but not the party — a teachable ecology beat, no new
  creature. Type: neutral scene. Caution: Death-of-Names, Pox, Baen, Sev'Tai, the placed Annah and the
  mourners are protected (do_not_touch Table B).
- **Interment-chamber tables (AR0203, idea).** The held 2e adventure module *eternal* (Sigil-set,
  [sourcebooks/eternal.md](../dnd/sourcebooks/eternal.md)) ships Mortuary interment-chamber 1d6 and
  storage-room 1d6 encounter tables (VERIFIED, that note). Idea: reuse the table *style* (roll a room's
  content) for AR0203's 20-container/19-item room — but its Furnace Mouth and Storage regions are
  protected (do_not_touch), so place rolls in the room's free floor only.
- **Alert-reactive Dustmen (AR0200-0203, idea).** The Mortuary alert chain sets one global per floor
  (VERIFIED, [area_states.md](../planescape/story_state/area_states.md) `Undead_Alert`, 51 scripts). Idea:
  after an alert, one extra Dustman patrol (PST Dustman bodies 0xF013/0x14) walks a rail — reaction, not
  respawn. No new creatures.

### Under the Hive

- **What followed you through (AR2000 Undersigil, `add_neutral`).** The Undersigil already holds script
  spawns and Sohmien's horse (protected). Idea: a single creature that arrived on the party's trail — a
  Shadows-group straggler (night) or a lone Collector looking for "stock". Type: rare encounter. Caution:
  the Horse Trigger region, 5 doors, containers stay protected.
- **Trash-warren stash (AR0108, idea).** Six thug clusters already live here (VERIFIED,
  [under_the_hive.md](../planescape/areas/under_the_hive.md)). Idea: one cluster hides a stolen-goods cache
  (a container fight trigger) — loot hook, no new sprite. Caution: Anamoli and the collectors, the Southern
  Trap region and the secret door stay protected.
- **AR0105 Pharod's Vault:** 23 trigger regions — protect-heavy; idea level: **leave alone** unless stage 11
  finds free floor. (Valid per ground rule 7.)

### Catacombs and the Dead Nations

- **Crypt lairs (AR1402/AR1403, `add`).** The two empty crypts are the Catacombs' natural home for the
  Skeleton Monster / Skeleton Warrior / Skeleton Fiend sprite families (VERIFIED allowed: `MSKT` 0xEB00,
  `MSKA` 0xEB10, `MSKB` 0xEB20; family rows in [iwdee_families.csv](../creatures/iwdee_families.csv) /
  [bg2ee_families.csv](../creatures/bg2ee_families.csv)). Idea: a bone-fiend "custodian" or a risen-skeleton
  patrol; the necromancer group's PST skeleton priest (0xF03B, `HARGRI` body) as a boss variant. Type: fight.
  Caution: AR1403's spike-trap regions — either keep enemies off trap cells or let the traps fight too
  (fun, and it uses the room's own shape); AR1402's three detectable traps stay detectable.
- **The sealed crypt (AR1405, `add_neutral`, 0 actors).** Crypt of the Embraced: idea — a crypt that opens
  on a variable (skeleton family inside). 13 Trigger Point regions protected (do_not_touch Table B).
- **Ghoul diplomacy (AR1700, idea).** The Drowned Nations already hold eight dialog ghouls and a wounded
  troglodyte (protected). Idea: a ghoul parley — talk encounter, no fight; the ghouls' existing dialogs are
  the hook. Acaste (ghoul queen) is a named NPC — leave behind (s63 curation, [porting_triage.md](../creatures/porting_triage.md)).
- **AR1400:** seven wererat teams of 15 on `Team_N_Leader` globals already (VERIFIED, stage-3 log) — the
  mod's Rat swarm group covers this flavour; idea level: **leave alone**.

### Lower Ward and the Great Foundry (Godsmen HQ — VERIFIED lore: Factol's Manifesto)

- **The forge test (AR0513 + AR3013A-D, `add`).** Five empty Foundry rooms. Idea: a Godsmen smith's failed
  experiment — heat, soot, and one animated object that walks (the mod's hedge-wizard animated-armour
  flavour uses animated plate; the Dancing Sword sprite `MDSW` is on the allowed list and plays animated
  weapons in both games — VERIFIED family row). Type: small fight or a "it's not hostile, it's lost" scene.
  Caution: the containers in each room stay (Table A). Note: the owner dropped the *Foundry golem group* —
  these ideas avoid golems.
- **Bounty-board scene (AR0504 Marketplace, idea).** Connects to the mod's Bounty hunters group: a posted
  price on the Nameless One (the group's own premise, [modgen.py](../tools/mapgen/modgen.py) comment). Idea:
  a fixer scene in the marketplace — talk, then the group rolls on travel. Caution: the seven merchants and
  shopper dialog families protected.
- **AR0500:** eight scripted spawn families + 16 named NPCs — protect-heavy; idea level: **leave alone**.
- **AR0507:** a 117-cell hallway the stage-3 doc itself calls "nothing worth adding" — **leave alone**.

### Clerk's Ward and the Civic Festhall (Sensates HQ — VERIFIED lore: Factol's Manifesto, In the Cage)

- **Sensorium vision (AR0603, `add_neutral`).** The Public Sensorium plays memories (VERIFIED game data;
  Uncaged notes sensorium victims, [sourcebooks/uncaged.md](../dnd/sourcebooks/uncaged.md)). Idea: a vision
  scene — a memory of a place a ported creature came from (e.g. a BG2 dungeon), pure atmosphere, zero
  mechanics. Type: neutral/talk. Caution: the sensor and the seat rows protected; `Respawn_0603` gates.
- **Mercykiller walk (AR0600, idea).** The ward already runs eight-rail patrols and the `Call_MK` Mercykiller
  summon (VERIFIED, [area_states.md](../planescape/story_state/area_states.md)). Idea: one Harmonium/Mercykiller
  patrol on a rail (PST bodies 0xF057/0xF02B) that checks papers — a talk-or-bribe encounter, not a fight.
  Caution: named merchants, gith, Bedai, rails and rush-crowd gates protected.
- **Cellar below the Brothel (AR0606, `add_neutral`).** 13 Trigger Point regions, 12 items in 1 container
  (protected). Idea: the shadows group (night-gated in the mod) gets a fixed lair here — a daylight-free
  cellar is its natural home. Fight only at night, matching the mod's gate.
- **AR0611 Tailor:** Goncalves + wandering-patron gate protected — idea level: **leave alone**.
- **AR0613 (`unsure`):** sealed shell, zero entrances — needs the owner/sandbox answer before any idea;
  listed here only so it is not forgotten.

### Curst and Carceri

- **The silo (AR0705 Grain Silo, `add_neutral`, 0 actors).** Idea: a Curst stash or an ambush spot — the
  town is murder-dense (`Curst_Murder` ladder, 15 murders slides the town toward Carceri — VERIFIED,
  [area_states.md](../planescape/story_state/area_states.md)); a body in the silo fits the town's own logic.
  Creatures: PST Curst bodies (guards 0xF009, large thugs 0xF054) — no new sprites. Type: discovery → fight.
- **Paracs racket (idea, lore hook).** Planes of Law documents Lord Paracs' counterfeit-invitation racket
  (VERIFIED cite in [RESEARCH_STATUS.md](../RESEARCH_STATUS.md) stage-7 log, law p. 105+ section). Idea: a
  Curst con-artist scene — two "invitations" for the price of one, talk first, blades later. No new creature.
- **Carceri loneliness (AR0903, `add_neutral`).** One villager + protected door. Idea: a single stranded
  planar traveller (PST townie bodies) who does not belong — talk/rumor encounter. Planes of Conflict read
  Carceri's layers in full ([sourcebooks/conflict.md](../dnd/sourcebooks/conflict.md)); use its layer
  flavour (Othrys… Agathys) for rumours only.
- **AR3015 Barracks:** Sohmien + guards protected — **leave alone**.
- **AR1001 Pillar of Skulls:** the Blood War patrol (12 fiends on one global) is story-critical; *Hellbound*
  validates its composition (VERIFIED, stage-7 log). Idea level: **leave alone**; cite it as the model for
  "why is this fight here" reasoning elsewhere.

### Outlands

- **AR1100:** Gronk/Grillig packs respawn on three globals (protected). Idea level: **leave alone**.
- **Lore hooks, not placements:** *Wells* chains Avernus→Sigil portals and warns of gate-town slides
  (Plague-Mort→Abyss) ([sourcebooks/wells.md](../dnd/sourcebooks/wells.md)); *Planes of Law* says Sigil's
  portals shift in a pattern and the Cursed Gate in the Ribcage is the best Baator entry (stage-7 log).
  These are rumour-monger material for Sigil talk encounters — no Outlands placement proposed.

### Rubikon — the biggest empty surface

- **The 64 maze rooms (AR1301-AR1364, `add_neutral`, empty in the clean game — VERIFIED,
  [rubikon.md](../planescape/areas/rubikon.md)).** The stage-3 verdict already suggests "one stray per
  room". Ideas, rotate a few and leave most rooms silent (ground rule 8):
  - a lost modron (PST Modron body 0xF02D / drone bodies 0xF010-0x12; *Planes of Law* has the modron
    hierarchy and the Great March — Nordom absent per stage-7 log),
  - a derelict construct (the room's own engineering flavour; **no** golem groups — owner-dropped),
  - a single stray from the Rubikon menagerie flavour — Greatcat Leopard/Panther sprites (`MGCL` 0x7F0B,
    `MGCP` 0x7F0A, allowed; passive animals per [bg2_64_mappings_draft.md](../creatures/bg2_64_mappings_draft.md)).
  Caution: the four special rooms (engineering modrons, Nordom, MODMDO, CBOSS+CHIGH) are `leave_alone`;
  Q45/Q48 (bracketed rail specs, script-spawn candidates) are open before anything is placed
  ([RESEARCH_STATUS.md](../RESEARCH_STATUS.md)).

### Small dwellings and the Buried Village

- **Nine empty shells (AR3004C, AR3005C, AR3007B, AR3008A/C, AR3010B, AR3011A-C, `add_neutral`).** Idea:
  one vignette each, no two alike — a nest (rats), a hoard (a thug's cache), a lodger (a tiefling on the
  run — PST tiefling bodies 0xF053/0x55 are VERIFIED in the Buried Village and Lower Ward), a haunting
  (shadow, night). Q49 (empty-dwelling semantics) is open; these are the stage-3 doc's own `add_neutral`
  candidates.
- **AR3017 Dream World:** story — **leave alone**.

### Travel and between areas (the existing mod's ground — extensions only)

- The 11 existing groups roll on generated maps when the party travels between Sigil areas (waylay sound,
  level bands, 3 seeded rolls per group per band). Ideas that **extend without re-proposing dropped content**:
  - **Aftermath scene:** arrive to find a Cutthroat/Collector fight already over — loot, witnesses, a
    fleeing survivor who starts the group's roll. Uses existing groups only.
  - ** Rooftop cat:** a Greatcat Panther/Leopard (allowed sprites) crosses the generated map — passive
    animal, ambient, no fight. (Greatcat unique bodies Guenhwyvar/Faldorn/Fell Cat stay behind —
    [family_report.md](../creatures/family_report.md) owner queue.)
  - **Watcher on the wall:** a Wizard Eye sprite (`MEYE` 0x7F38, allowed; psmc2 Observer lore) hovering at
    a map edge — observes, vanishes; a "something saw us" beat, ties to the faction-spy flavour without
    re-proposing the dropped Fiend broker.
  - **Escalation variant:** at the top level band, existing groups get one extra boss — a change to
    modgen rolls, not a new group; needs the owner's yes at G2a.
- Anything faction-flavoured (Dustmen, Fiends, Aoskar) was dropped by the owner on 2026-12-18 — **not**
  proposed here.

## Cross-cutting scenario patterns

1. **Story-state reactions.** 20 event-spawn systems already exist ([area_states.md](../planescape/story_state/area_states.md)
   table: `Undead_Alert`, `Curst_Murder`, `Alarm2`, Carceri difficulty waves, Damsel traps…). Every new
   encounter should be checkable against these at stage 11 (story_conflict_analysis) — react, never overwrite.
2. **Time-of-day gates.** Shadows and ghouls already gate on night in the mod; the cellar (AR0606) and
   maze-room ideas reuse that gate for free.
3. **Talk-first encounters.** PST's strength is dialogue; several ideas above are parley/scene-only
   (ghoul diplomacy, sensorium vision, bounty board, Paracs racket). The brief wants a mix of fights,
   patrols, neutral scenes and talk (PLAN stage 11).
4. **Rare one-shots.** One per region max (Wizard Eye watcher, the wrong body, the silo stash) — scarcity
   keeps them memorable and avoids padding.
5. **Turn-based check.** Every proposed fight must be re-run through the CLAUDE.md creature rules and
   `research/tools/ingame/` test scripts when it is eventually built.

## Creature palette quick reference

- **Allowed-sprite candidates for Sigil-street flavour** (all in [allowed_creatures.md](../creatures/allowed_creatures.md)):
  Imp `MIMP` (plays mephits — rule-3 reuse), Wizard Eye `MEYE` (observer), Dancing Sword `MDSW` (animated
  object), Greatcat Leopard/Panther `MGCL`/`MGCP` (passive animals), Skeleton Monster/Warrior/Fiend
  `MSKT`/`MSKA`/`MSKB` (undead), Yuan-ti `MYU1`/`MYU2` (already a mod group), Troll `MTRO` (passive
  regeneration — [family_report.md](../creatures/family_report.md) proof of concept), Beholder `MBEH`
  (mostly-dropped mapping — signature rays have no PST analogue; owner call at G2a).
- **PST bodies for humanoids** ([pst_bodies.csv](../creatures/planescape/pst_bodies.csv)): Thug 0xF006 /
  Large Thug 0xF054 (gangs), Dustman M/F 0xF013-14, Godsmen 0xF01F, Harmonium 0xF057, Mercykiller 0xF02B,
  Curst Guard/Townie 0xF009-0B, Townie Wizard 0xF05C, Aasimar 0xF059, Tiefling 0xF053/0x55, Wererat 0xF048,
  Cranium Rat 0xF008, Zombie 0xF04B/4C, Skeleton Worker/Priest 0xF03C/3B, Modron/Drone 0xF02D, 0xF010-12.
- **Caster examples, PST-spells-only** (mappings are INFERRED until stage 11; full tables in
  [iwd_64_mappings_draft.md](../creatures/iwd_64_mappings_draft.md) /
  [bg2_64_mappings_draft.md](../creatures/bg2_64_mappings_draft.md)): fire mephit breath → Fiery Rain
  `SPWI313`; iron golem gas → Cloudkill `SPWI501`; bombardier acid cloud → Acid Storm `SPWI701`; demilich
  howl → Power Word, Kill `SPWI909`. Known PST gaps that force drops: polymorph, wind, summon/gate, sleep,
  hallucination, exact level-drain (VERIFIED gap list, iwd draft).

## Book lore hooks (for rumours, flavour and "why is it here")

- **In the Cage:** Mortuary = Hive (×3); Aoskar-PST link (DAOLA "cathedral of Aoskar", the FedEx quest,
  AR3006D `GLOBALAoskar`) — Aoskar-rumour material for Sigil talk scenes (the Aoskar *group* was dropped;
  rumours are not a group). Xaositects squat in the Hive (pp. 100, 113).
- **The Factol's Manifesto:** faction HQs (Dustmen=Mortuary, Bleak Cabal=Gatehouse w/ Mad Bleaker wing,
  Godsmen=Great Foundry, Sensates=Civic Festhall); factol names (Skall the lich, Lhar, Ambar Vergrove,
  Alisohn Nilesia, Erin Darkflame Montgomery, Karan the githzerai); the Dead Truce (undead spare Dustmen,
  p. 50).
- **Uncaged:** p. 129 Locations-by-Ward placement table (reusable as a placement sanity check); Gatehouse
  asylum inmates (fensir-trolls, Xideous the gehreleth) — none on the allowed list, flavour only; the
  Aoskar-resurrection sect (Will of the One via Omott; Fell as proxy) — quest-adjacent, do not disturb.
- **eternal (2e module):** Mortuary encounter tables; Citadel of Fire dungeon ideas (stone-golem statue
  trap, gem-destruction clock) — style references for the `add` rooms' puzzle flavour; its port hooks
  (Lizard Man, Skeleton family, Stone Golem via Golem Clay, Fire Elemental, Efreeti Noble, Demilich) map
  onto allowed sprites.
- **Wells:** Avernus→Sigil portal chain; gate-town slides; tripwire planes (Baator, Carceri, Outlands,
  Abyss, Limbo) — rumour and "why is this monster here" material.
- **Hellbound:** validates AR1001's Blood War composition; the Dark Eight/Malsheem and the Stones of
  Draetilus (Othrys→Sigil gate) — lore only; no yugoloth sprite exists (owner decision).
- **Planes of Law / Conflict:** portal-shift pattern, Cursed Gate in the Ribcage, Paracs' racket, modron
  hierarchy (Nordom absent); Carceri layer names — rumour material.
- **Planescape Monstrous Supplement (psmc1-3):** fiend families (Fiend Red = Pit Fiend, psmc1 p029),
  mephits, the Observer (Wizard Eye), frost salamander (`MSA2`), Archomental→sprite hooks
  ([family_report.md](../creatures/family_report.md) no-source resolution).

## What the owner decides (and when)

1. **Gate G1:** stage 9 (comparison + the 2-page G1 summary) was filled 2026-12-24 on the owner's
   instruction ([comparison.md](../creatures/cross_game_comparison/comparison.md),
   [g1_summary.md](../creatures/cross_game_comparison/g1_summary.md)) — the ideas below are now
   superseded by the formal stage 10-12 deliverables where they overlap.
2. At **G2a**: pick which ideas become stage-11 encounters; re-confirm the dropped-group list stays
   dropped; decide the fire-content question (lost mephit) and the Beholder's mostly-dropped mapping.
3. Open questions that gate specific ideas: Q47/Q48 (Rubikon cube-quest paths, MODMDO), Q49 (empty
   dwellings), Q55 (safe distances — playtest), Q60-Q62 (join location), Q63 (scope semantics) — see
   [RESEARCH_STATUS.md](../RESEARCH_STATUS.md) and
   [../final_recommendations/unresolved_questions.md](../final_recommendations/unresolved_questions.md).