# Master plan

Written 2026-12-16 after checking the installed games, books and tools. The full request is in [BRIEF.md](BRIEF.md).

## Goal

Make Planescape: Torment feel more inhabited and more dangerous, where that makes sense, without hurting its story or mood.
Encounters must have a reason to be there. New monsters are ported from BG2:EE and IWD:EE with sprites, sounds and stats.
Their magic comes from PST's own spells.

## Phases and gates

| Phase | What | Ends at |
|---|---|---|
| A. Research | Stages 0-9: know the game, the creatures, the books and the engine | **G1**: owner reads the research summary |
| B. Suggestions | Stages 10-12: rosters, encounter proposals, port specs, risks | **G2a**: owner picks what goes in |
| C. Implementation plan | Stage 13: exact build plan for the chosen set | **G2**: owner approves in writing |
| D. Implementation | Stage 14: build, test, package the WeiDU mod | Release |

Until G2 there is no mod code. Small throwaway tests in `sandbox/` are research, not implementation.

## Ground rules

1. **Reason first.** Every creature needs an answer to: why is it here, what is it doing, why now in the story?
2. **Humanoids use PST bodies.** Humans, tieflings, githzerai, Dustmen and so on are new CREs on PST animations: a thug
   as a fighter, a Hive dweller as a spellcaster. Do not port a BG2 or IWD human or elf sprite when a PST body will do. See
   [pst_bodies.csv](creatures/planescape/pst_bodies.csv): 47 bodies have their own casting animation.
3. **Monsters may be ported** when PST has no equal, the lore fits, and the sprite is in
   [allowed_creatures.md](creatures/allowed_creatures.md) (owner, 2026-12-16). That list is the only source of BG2 and IWD sprites. A listed
   sprite may be recolored or play another creature, such as the large shadow as a wraith or an allip.
4. **PST spells only** (owner, 2026-12-16). No SPL is brought over from BG2 or IWD, and none is made from one. Every caster and every
   spell-like ability of a ported monster uses a spell PST already has, chosen from [pst_spells.csv](creatures/planescape/pst_spells.csv).
   Where nothing fits, the ability is dropped and the monster balanced without it.
5. **Source stats stay untouched.** Proposed PST stats go in a separate block next to them.
6. **Books and engine outrank memory.** If you only remember it, label it INFERRED and look it up.
7. **Not every area needs more.** "Leave alone" is a valid and welcome result.
8. No respawn farms, no padding with the same fight twice, nothing that blocks a conversation or a quest.

## Facts that shape the plan

All checked on 2026-12-16 unless labelled otherwise.

1. **About half of the placed creatures are in INI files, not in ARE files.** The 208 areas hold 1,135 ARE actors, and another 1,052
   creature sections sit in `AR####.INI` spawn files (count, position list, script, respawn variable). 180 areas have an INI. An
   area study that reads only the ARE misses about half of the creatures. ARE spawn points are unused (0).
   A third source, scripts that call CreateCreature and similar, is not counted yet. VERIFIED,
   [area_index.csv](planescape/areas/area_index.csv). Format: IESDP `file_formats/ie_formats/ini_spawn.htm`.
   IESDP also says the EE engine uses only the last group listed in `events=`. Test before relying on timed spawns.
   **Update from `spawn.py` (2026-12-16, VERIFIED against pstee_clean):** 60 creature sections are orphans — no group ever runs them
   (AR0400 drunk1/fright1/fright2, the AR0300 merchants); 10 areas list several groups in `events=` (Q4); `cre_file` may be a
   comma-separated list of CREs; AR1500 `ENTERSPAWN` has a typo (`gulja.gulka`) so two ghouls never spawn from it; AR0203 has a
   malformed `[repetitive` header. **Update from `scripts.py` (same day, VERIFIED):** 360 script names referenced by CRE slots,
   ARE actors or INI `script_name` have no BCS file in the game (clean or live) — e.g. AR0109's rail guards reference 0109GRD2/3/4
   while only GRD1 and GRD5 exist (Q14). 84 scripts create creatures (the AR2000 Under-the-Hive spawns are script-made, confirming
   Q5's inference); 931 scripts set globals (stage 4 material). **INI attachment is not settled (Q13):** IESDP says the INI follows the WED name, but 74 areas
   have ARE-name INIs with no WED-name counterpart (AR0103C, AR0104C, the AR30xx lettered rooms) and AR3006D has only a WED-name
   one. `spawn.py` reads the ARE-name file as primary and flags conflicts. Test in the sandbox before stage 3 trusts the counts.
2. **The PST:EE engine still has the BG and IWD animation code.** `CGameAnimationType::SetAnimationType` picks a class from
   the top digit of the id: `0x1` multi/dragon, `0x7` monster, `0x9`/`0xA` large, `0xE` Icewind, `0xF` Planescape. BG2:EE and
   IWD:EE use the same `<ID>.INI` files as PST:EE (for example `E400.INI`). So porting looks like: copy the BAMs, the id
   INI, the sounds, and add an ANIMATE.IDS line. PARTIALLY VERIFIED: read in the Linux build of 3.2.2.0, never run.
   **Stage 2 proves or kills this, before any large creature work.**
3. **Only a few animation ids clash**: 0x2000, 0xD300, 0xD400, 0xE000. VERIFIED by ANIMATE.IDS comparison.
4. **Resource names clash a lot.** Against PST: 108 BG2 and 107 IWD SPL names (`SPWI###` means a different spell in each game), and
   91/160 WAV, 42/43 BAM, 15/6 CRE. Every ported file gets a new prefixed name. Never copy one over. VERIFIED.
   **Trap:** a BG2 or IWD creature that knows `SPWI107` would cast whatever PST calls `SPWI107`, with no error. Clear all spell references
   on import and add the chosen PST spells back one by one. Scripts and items that name spells need the same.
5. **PST spells are partly hardcoded.** PST has 168 SPL files, 81 of them on at least one creature, and projectiles such as Swarm Curse are engine
   classes (`CPsSpell*`). One more reason not to port spells. Whether BG2/IWD weapon effects (opcodes on an ITM) run in PST:EE is UNKNOWN.
   Stage 2 tests it.
   `D:\pst-ee-forever\docs\TBC_RESEARCH.md` says PST:EE has no PRO files, but the game data has 54. Find out what they do.
6. **The owner plays with turn-based combat** (`D:\pst-ee-forever`): BG3-style turns, up to 8 party members, HD sprites
   and lighting. Encounters must work in real time and in turns. Ported sprites have no HD or depth data in that mod, so check
   how they look beside upscaled ones.
7. **The live install is modded**: PST-UB-Reloaded 2.5 and the owner's voice mod (18,108 WAVs). It changes 21 areas (see the last
   column of area_index.csv). Use `pstee_clean` as the baseline and compare with `pstee`.
8. **Books**: 17 unique titles. 7 are scans without text, and the Monstrous Manual's text layer is unusable. `book_text.py` handles both. Planes of Chaos, Faces of Evil,
   the Astral guide and the DMG are **not** here. Do not cite them as read.

## Changes from the brief

- Creature spawns are read from INI and scripts as well as ARE (fact 1).
- A port test (stage 2) comes early, because the whole project depends on it.
- **Area reports are grouped**: every area gets a section, areas that matter get their own file. The 64 random Rubikon maze
  rooms share one report. The brief itself forbids piles of shallow files.
- **Creature reports are per family** (for example "trolls": all variants, one report). Every single CRE is in the JSON/CSV.
- Humanoid policy (ground rule 2) and PST spells only (ground rule 4) were added by the owner after the brief. Where the brief asks for spell
  conversion or a spell dependency database, do a **spell mapping** instead: source ability to PST spell, or dropped.
- Phases C and D were added by the owner: research, then suggestions, then a plan, then the build.
- The "maps", "animation" and "book text" outputs live in `.cache/`. Book text stays local; area maps and decoded game data are committed (owner, 2026-12-16).

## Order of work

```
0 setup -> 1 extractors -> 2 port test --------------+
                |                                     |
                +-> 3 PST areas -> 4 PST story state -+-> 9 compare -> G1 -> 10 ecology -> 11 encounters -> 12 specs -> G2a -> 13 -> G2 -> 14
                +-> 5 BG2 / 6 IWD creatures ----------+
   7 books (any time after 0) ------------------------+
   8 engine, WeiDU, mods (any time after 1) ----------+
```

Stages 3, 5, 6, 7 and 8 do not depend on each other. One chat at a time may write to a given folder.

---

## Phase A: research

### Stage 0. Setup (mostly done)

Done: audit, resource reader, seed indexes, book text tool, this library. Left:

- 0.1 Make the sandbox: copy `pstee_clean` (3.2 GB) to `D:\pst-encounters\sandbox\pstee`. In the **copy**, change
  `engine_name` in `engine.lua` so its saves and settings go to their own Documents folder. Check that it starts and the
  owner's saves are untouched.
- 0.2 Ask the owner whether to download Near Infinity (Java 21 is installed). It is a second opinion for our extractors, not required.
- 0.3 Done: the owner added five books on 2026-12-16.
- 0.4 Spot-check the OCR: 3 pages of each scanned book against the page image, stat blocks first. Record the error rate.
  Done 2026-12-16: 51 pages (3 per book), contact sheets in `.cache/books/ocr_spotcheck/`. All page images are legible;
  the extracted text is the weak part — `#text-layer` stat blocks separate labels from values in a different column
  order (psmc1, mc1) or drop line starts (psmc2), and `#ocr` text interleaves labels/values and misreads the stylized
  Planescape T as "+" (psmc3). Findings and the citation rules for stage 7 are in
  [book_text_quality.md](00_environment/book_text_quality.md).

### Stage 1. Extractors

Grow `research/tools/`, on top of `ie.py`. Offsets come from `iesdp-master`. Each extractor is checked against a second source
(Near Infinity, the game itself, or a known creature) and the check is written down.

- 1.1 `are.py`: everything in an ARE: actors with schedule and flags, regions, entrances, containers, doors, ambients, variables, songs, rest.
- 1.2 `spawn.py`: every INI section resolved: which CRE, how many, where, which variable, which script.
- 1.3 `scripts.py`: BCS to readable text with PST's IDS files, then an index: who creates which creature, who reads or sets
  which global. Look at `D:\pst-ee-forever\tools\bcs.py`, `world_scripts.py` and `dlg_checks.py` first.
- 1.4 `cre.py`: all CRE fields, items, known and memorised spells, effects, scripts, dialog. Include the 4 CRE V1.1 files.
  Done 2026-12-16: all 6,890 CREs parse (1,093 PST + 4,735 BG2 + 1,062 IWD), 0 mismatches against creature_seed.csv (an
  independent earlier extraction), `deps` works on one creature per game. Effects come in two layouts, both VERIFIED against
  IESDP opcode semantics through a new opcode-name cache (`tools/opcodes.py` builds 442 opcodes from the IESDP copy into
  `.cache/opcode_names.json`): V2 = 0x108-byte records (opcode@0x08, param1@0x14, param2@0x18, timing@0x1C, probability@0x24,
  8-byte source resref@0x28 — anchors from the Forever project's symbols.h), V1 = 0x30-byte word records (opcode@0x00,
  param1@0x04, param2@0x08, timing@0x0C, probability@0x12; ~1,400 IWD:EE creatures carry proficiency/regeneration/invisibility
  effects this way). Quirks: the 4 V1.1 files parse with the V1.0 layout (3PLANEA, ARMOIRE, SPLINT, THORNCO — unused test
  creatures; 3PLANEA uses animation 0xE001, an IWD-class id with no entry in PST's ANIMATE.IDS); HARGRI is the only PST CRE
  with V1 effects; GENEK has an empty effects section placed after its items; THUGV1 carries item RNDTRE01, which does not
  exist in PST. The soundset block is 100 strrefs (0xA4-0x234), not 400 — the doc's "4*100" means 4 bytes x 100.
- 1.5 `itm_spl.py`: ITM, SPL, EFF, PRO, VVC with all references, so a full dependency chain can be listed for any creature.
  Done 2026-12-16: 9,495 ITM+SPL parsed with 0 layout problems (offsets from the IESDP `_data/file_formats` YAML tables,
  which DO exist locally — an earlier note saying they were empty was wrong). FB index semantics verified across all PST
  files: ITM `fb_index` is an index in 48-byte units into the FB segment (729 header + 425 ability groups fit under
  `fb_offset + index*48 + count*48`, the byte reading never wins); SPL ext/cast FB offsets are absolute bytes. Standalone
  EFF V2 body = CRE-embedded layout + 8 (opcode@0x10 etc., matches the Forever anchors exactly). VVC fixed 0x1EC. Findings:
  PST quest items keep only the identified name (strref 0x0C; 313 of 730 ITMs have no unidentified name); Q12 answered —
  the 59 nameless PST SPLs are internal mechanics (Black-Barbed Dungeon cluster BDD*/BDC*, BDBUMP, BDRMITEM, CDDETEVL...);
  new Q15: 240 PST / 81 BG2 / 50 IWD files reference resources that do not exist (whole `INT_12*` icon family, `Z_GEN2A`,
  `Z_CLOTH3/4`, `Z_DAGGR1/2`, `MISC56`); IWD's `#BONECIR.SPL` has a corrupted signature (`SPL\x03V1`) and no users.
- 1.6 `dlg.py`: dialogue text, triggers and actions per NPC. Done 2026-12-16: 3,950 DLGs parsed (854/2,884/212),
  0 layout problems. KEY FINDING: trigger and action strings are PLAIN TEXT in all three games (one function call per
  `\r\n`, e.g. `SetGlobal("OHB_ARZOL_TALK","GLOBAL",1)`), not binary BCS tokens — verified on DTHUGV1/OHBARZOL/CDDAEN,
  so globals read/set and CreateCreature targets extract with plain regexes (591 PST dialogues touch globals). Transition
  records are 32 bytes (the IESDP field table sums to 0x20; confirmed by DTHUGV1's table offsets: 148 + 19x32 = 756 =
  state-trigger offset). Cross-checks: 0 missing next-DLG refs anywhere; 30 PST CREs reference 4 missing DDN* dialogs
  (Q16, the AR1500 skeleton family created by `1500INIT`); BG2's 649 missing CRE→DLG refs are a convention (dialog field
  = the CRE's own resref with no file; the engine tolerates it).
- 1.7 `map.py`: area picture from TIS/PVRZ, search map for walkable ground, overlays. Output to `.cache/maps/`.
  Done 2026-12-16: renders WED V1.3 tilemaps through headerless TIS to PVRZ pages (zlib -> PVR v3 -> DXT1/DXT5 in
  pure Python, own PNG encoder) with a walkable-cell overlay; verified on AR1500/AR0100/AR0500 by eye. All 123/400/173
  WED, 125/460/234 TIS and 6,392 PVRZ parse with 0 problems. Deviations from the IESDP pages (VERIFIED): EE TIS has no
  header; WED doors are 26-byte records and wall polygons 18-byte; PVRZ carries a 4-byte prefix before the zlib stream.
  The walk mask (wall polygons + closed door cells) is INFERRED — the engine's pathfinding rules are untested (stage 8).
- 1.8 `bam.py`: animation frames per sequence, sheet previews. Written 2026-12-16; all 40,656 BAMs indexed into
  `animations/<sub>/bam_index.csv` (2,704 / 17,188 / 20,764). VERIFIED formats: BAMC = 12-byte header + zlib(BAM)
  (the "BAMCV1" files that dominate BG2/IWD); BAM V1 frame entries are 12 bytes (w, h, cx, cy words + offset dword,
  bit 31 = RLE flag) — the IESDP page says 8, but 24 + 40x12 + 2x4 = 512 = the palette offset on A001ABJN settles it;
  BAM V2 frames reference MOS%04d.PVRZ pages through 24-byte data blocks. `preview NAME` renders a frame sheet;
  `check` parses every BAM and decodes the first cycle of each. This also fixed a DXT5 alpha-interpolation bug in
  `map.py` ((8-j) overflowed past 255; the correct step is ((7-j)*a0 + j*a1)/7).

Done when: all 208 areas and all 6,890 CREs parse with no unexplained failure, and `deps` on one PST, one BG2 and one IWD creature
lists every file it needs.

### Stage 2. Port test (go or no-go)

Throwaway work, sandbox only. One creature per engine class, smallest set first. Choose test subjects from
[animation_seed.csv](creatures/animation_sound_database/animation_seed.csv).

- 2.1 One `monster_icewind` (0xE...), one `monster` (0x7...), one `monster_old`, one `multi_new` or large one.
- 2.2 For each: does it load, stand, walk, attack, get hit, die, throw its shadow, use its palette, play its sounds, get selected?
- 2.3 A ported monster given PST spells: does it cast them, does its body have a casting sequence, does the effect show?
- 2.3b One ported weapon or claw with an unusual on-hit effect. Which opcodes work?
- 2.4 Same creatures with the Forever mod on: turn order, portrait card, HD neighbours.
- 2.5 A thug made into a fighter/mage with PST spells: does the casting animation play, does the AI cast?
- 2.6 Save and load with the new creature on the map. Then load that save without the mod.

Write the results to `technical/animation_system/port_test.md`, with screenshots in `.cache/`. If sprites fail, stop and tell the
owner: the project would then lean on PST bodies.

### Stage 3. PST areas and existing encounters (brief part 3)

Batches, each one chat or less. Use the skeletons in `planescape/areas/`.

| Batch | Areas |
|---|---|
| 3a Hive | AR01xx surface, AR03xx, AR04xx |
| 3b Mortuary and mausoleum | AR02xx |
| 3c Under the Hive | AR0105, AR0108-0110, AR2000 |
| 3d Catacombs and Nations | AR14xx, AR15xx, AR16xx, AR17xx, AR18xx |
| 3e Lower Ward and Foundry | AR05xx, AR3013A-D |
| 3f Clerk's Ward and Ravel's maze | AR06xx, AR0706, AR0706B, AR1900 |
| 3g Curst and Carceri | AR07xx, AR0800, AR09xx, AR3014-3016 |
| 3h Outlands and Baator | AR10xx, AR11xx |
| 3i Fortress of Regrets | AR12xx |
| 3j Rubikon | AR13xx (68) |
| 3k Small dwellings, the dream | the other AR30xx, AR3017 |

Per area: who is there now and from which source (ARE, INI, script), when, hostile or not, fights that already exist, free
walkable space, what must not be disturbed. Every area ends with one verdict: `add`, `add neutral`, `leave alone` or `unsure`, and why.

### Stage 4. Story and world state (brief 3.1)

- 4.1 Quest and story timeline with the real global variables that mark each step.
- 4.2 Area states: what changes, on which variable (Curst sliding into Carceri, the Mortuary alert, the respawn variables).
- 4.3 Factions and companions: who reacts to what.
- 4.4 "Do not touch" list: scenes, introductions and reveals, with area, trigger region and variable.

### Stages 5 and 6. BG2 and IWD creatures (brief parts 4 and 5)

- 5.1/6.1 Full `creature_index.json` and `.csv` from the extractor: 4,735 and 1,062 CREs.
- 5.2/6.2 Where each is used: areas, scripts, group make-up, role.
- 5.3/6.3 Triage: first drop every CRE whose animation id is not in [allowed_creatures.md](creatures/allowed_creatures.md). Its stats may
  still be used for a listed sprite that plays that creature. Then drop party members, townsfolk, cutscene helpers, duplicates and all humanoids a PST body can play. Keep the
  list of what was dropped and why.
- 5.4/6.4 Family reports for what is left: stats, abilities with their PST spell or "dropped", AI, sprite, sounds. Add which other creatures the sprite
  could play, with a source for each.

IWD:EE and BG2:EE share many sprites. Work on IWD first where both have the creature, then compare.

### Stage 7. Books (brief part 7)

Order: `psmc1`, `psmc2`, `psmc3`, `pscs`, `cage`, `factol`, `uncaged`, `eternal`, `wells`, `hellbound`, `law` (Baator first), `conflict` (Carceri and
Outlands first), `abyss`, `mm`, `mc1`, `rl12`, `rl3`.
`python -I tools/book_text.py grep` finds things; reading finds what you did not know to search for, so read the Planescape books
through. Check every number from an OCR page against the page image. Ravenloft is another setting: use it for stats and
ideas, not as proof that something lives in Sigil.

### Stage 8. Engine, WeiDU and mods (brief parts 8, 9, 10)

- 8.1 Formats: one page per format with only what this project needs, pointing to IESDP for the rest. Mark what was tested on PST:EE.
- 8.2 How a creature gets on the map: ARE actor, INI section or script. Which one is safest to add, and what happens in an old save?
- 8.3 WeiDU: patching ARE, adding INI sections without replacing the file, extending scripts, adding IDS lines. Study PST-UB-Reloaded's TP2.
- 8.4 Other mods: what they change, what would collide. Look for mods already made (PST:EE creature or encounter mods, IWD-in-BG2 ports).

### Stage 9. Comparison (brief part 6)

One master table over the three games and the books: what PST lacks, what could fill it, how hard it is, how well it fits.
Feasibility and lore are two separate grades. Write the **G1 summary** for the owner: 2 pages, plain language.

## Phase B: suggestions

### Stage 10. Ecology (brief 11.1-11.3)

Who lives where and why, per region, before any fight is designed. Includes what should change with the story.

### Stage 11. Encounters (brief 11.4 and part 12)

Fill `encounters/encounter_candidates.json`. Positions are checked against the search map. Each encounter names its source creature, its trigger,
what happens after, what it pays, and how it plays in turns. Mix of fights, patrols, neutral scenes and talk.

### Stage 12. Port specs and final report (brief parts 13 and 16)

One spec per chosen creature in `creature_porting/individual_creatures/`, and the six reports in `final_recommendations/`.
**G2a**: the owner picks the roster from a short list with a recommendation for each.

## Phase C: implementation plan

### Stage 13

Write `implementation/IMPLEMENTATION_PLAN.md` from its skeleton: mod layout, prefix, data format, generator, components, test plan,
milestones. First milestone is a vertical slice: one region, 2-3 ported monsters, one PST-body caster, a few encounters, start to finish.
**G2**: written approval.

## Phase D: implementation

### Stage 14

Follow the approved plan. Work in a separate mod folder, test in `sandbox/`, and install in the live game only when the owner says so.
