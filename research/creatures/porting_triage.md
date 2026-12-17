# Porting triage and sprite families (stages 5 and 6)

| Status | done |
|---|---|
| Stage | 5 (BG2) / 6 (IWD) — IWD first per PLAN.md |
| Built from | `creatures/allowed_creatures.md` (owner list, 105 sprites), `creatures/{icewind_dale,baldurs_gate_2}/cre_full.csv` (stage-1 extractor), `creatures/animation_sound_database/animation_seed.csv` |
| Tools | `tools/triage.py` (6.3 first pass), `tools/families.py` (6.4 seed), `tools/cross_game_families.py` (Q66), `tools/q64_usedby_check.py` (Q64) |
| Done when | every keep-pool CRE is triaged (kept/dropped + why) and each surviving sprite family has a 6.4 report (stats, abilities→PST spell or "dropped", AI, sprite, sounds, other creatures the sprite could play) |

## The rule this implements

PLAN.md ground rule 3 and `allowed_creatures.md`: only the owner's 105 sprites may be ported from
BG2:EE / IWD:EE. Stage 5.3/6.3: **first drop every CRE whose animation id is not in that list**
(its stats may still be used for a listed sprite that plays that creature); then drop party
members, townsfolk, cutscene helpers, duplicates and all humanoids a PST body can play. Rule 2:
creatures PST already has are free to use, and humanoids are new CREs on PST bodies
([pst_bodies.csv](planescape/pst_bodies.csv)) — so the humanoid drop here is about *source-game*
humanoid CREs, not about PST's own people.

## Method (reproducible)

1. `triage.py` parses the allowed list's "Animation ids" column into `{game: {anim_id: [names]}}`
   (100 distinct IWD ids, 72 BG2 ids), then joins each game's `cre_full.csv` on `animation_id`.
   A CRE is **kept** iff its animation id is in its game's allowed set; otherwise `drop_anim`.
   Humanoid race/class are flagged (`humanoid_second_pass`) but not auto-dropped.
2. `families.py` groups the keep pool by `(game, animation_id)` — one row per sprite family — and
   attaches the allowed-sprite name, the member CREs, hp/xp/ac ranges, races, aggregated
   `known_spells`, a scripted-CRE count, and sound ids/count (joined from `animation_seed.csv`).

## Triage result (6.3 first pass)

| Game | CREs | KEEP pool (anim allowed) | dropped (anim not allowed) | humanoid flags |
|---|---|---|---|---|
| IWD:EE (stage 6) | 1,062 | **349** | 713 | 0 |
| BG2:EE (stage 5) | 4,735 | **718** | 4,017 | 24 |

Full list: [porting_triage.csv](porting_triage.csv) (5,797 rows; `anim_allowed` yes/no + `flag`).
Join spot-checked: Cyclops `0xE000`→3 IWD CREs, Fire Elemental `0xE24C`→9, Beholder `0x7F02`→2.
The IWD keep pool is entirely monsters (0 humanoids); the 24 BG2 humanoid flags (HUMAN FIGHTER/
MAGE, SKELETON_WARRIOR, INNOCENT, GNOME/ELF NO_CLASS…) use a listed sprite but carry a humanoid
race — second-pass review candidates.

## Sprite families (6.4 seed)

[iwddee_families.csv](iwdee_families.csv) — **73 IWD families**; [bg2ee_families.csv](bg2ee_families.csv) — **61 BG2 families**.
Each row: anim_id, sprite, BAM, CRE count, member CRE list, hp/xp/ac ranges, races, abilities
(aggregated known_spells), scripted-CRE count, sound ids + count.

Largest IWD families: Skeleton Warrior ×22, Lizard Man Elite ×15, **Frost Salamander ×12**
(`0xE910` = the psmc3 MSA2 hook), **Elemental Earth ×11 + ×11** (`0x7300` includes Sunnis = the
psmc3 hook; `0xE24B` = the MELE variant), Umber Hulk Elder ×10, Skeleton Monster ×10.
Largest BG2 families: Imp ×62, Sahuagin ×51, Tanarri ×50, Troll ×49, Golem Clay ×36,
Elemental Fire ×30, Elemental Air ×29, Beholder ×27.

## What remains

1. **6.2 usage** — where each keep-pool CRE is used in its own game (areas, scripts, group
   make-up, role). No IWD/BG2 area index exists yet; role can be inferred from levels/hp/xp in the
   family rows meanwhile (high xp + high hp = boss; low = trash).
    **Round-17 interim pass done (2026-12-16)**: `tools/usage_role.py` →
    [usage_role_draft.csv](usage_role_draft.csv) — 134 family rows (IWD 73 + BG2 61) with xp-tier
    roles (boss/elite ≥ 8000, combatant ≥ 1000, trash/ambient below — heuristic, INFERRED) plus
    has_dialog_cres / dialog_cres_s63 merged from [s63_curation.csv](s63_curation.csv): the family
    rows' own scripted_cre column turned out 0 across the board, so dialog info comes from s63.
    Distribution: IWD 24 boss / 25 combat / 24 trash; BG2 39 boss / 17 combat / 5 trash. Sanity:
    Planetar / Deva / Troll = boss, Rabbit = trash or combatant + dialog flag (quest objects),
    Skeleton Warrior = trash. The full usage index (areas, scripts, group make-up) still needs an
    IWD/BG2 area index — a V8/V9 ARE parser (are.py is PST:EE V1.0-only) — flagged as future
    tooling; usage_role_draft.csv is the interim 6.2 artifact.
    **Round-21: full usage index DONE.** The V8/V9 premise was wrong: BG2EE and IWD:EE AREs
    carry the same `AREAV1.0` signature and parse cleanly with are.py as-is
    (`are.py all bg2ee` → 423 areas, `are.py all iwdee` → 173 areas, 0 parse failures; caches
    split into `.cache/are_bg2ee/` and `.cache/are_iwdee/`; the bg2ee dir skips 117 PST leftover
    JSONs against chitin.key). New `tools/usage_index.py` → [usage_index_draft.csv](usage_index_draft.csv):
    2,515 rows (BG2EE 1,990 distinct CREs, IWD 525) with n_areas / n_actors / has_dialog_actor /
    areas_sample per CRE — the area half of 6.2; group make-up = the per-area actor lists in the
    caches. Sanity: DREAM1/GORIOND/SAREVOKD = AR0011 prologue; GOBOBOW = AR1000 ×2.
2. **6.3 second pass — programmatic first pass done 2026-12-16** (`tools/s63_curation.py` →
   [s63_curation.csv](s63_curation.csv)): all **134 keep-pool families** (IWD 73 + BG2 61) analyzed.
   **374 redundant CREs** (exact duplicate stat blocks beyond the first) across 80 families — the
   biggest: Sahuagin 0x7F09 (34), Imp 0x7F03 (27), Tanarri 0x1100 (22), Golem Clay 0x7F07 (18),
   Troll 0x7F00 (17). 58 families contain dialog creatures. The **24 `humanoid_second_pass` flags**
   (all BG2) split on a first pass into:
   - **7 named story NPCs → leave alone** (ground rule: named NPCs/story characters stay behind):
     Bhaal (BHAAL01), Alianna (D1GHOST), Melissan (FINMEL01 + OHB4MLSN), Slayer (OHBBSLAY), Avatar
     of Rillifane (SUAVATAR), Yaga-Shura (YAGA01).
   - **17 monster/animal variants on allowed sprites → review** (likely story/quest-specific; port
     only if generic): Lizard Man Shaman ×3 (BAZLIZ01/02, OHBLIZ03), Demon (DPDEM01),
     Seeker/Sentinel/Vigilant ×3 (EYES*, on the Wizard Eye sprite), Helmite Ghost ×4 (FSSPIR*,
     on 0x7320), Skeleton Warrior ×2 (RIFTCR02, SKELSU11), arena animals ×4 (SENANI Moose/Deer/
     Rabbit/Pheasant).
   Still judgment-heavy: true townsfolk/cutscene calls, and the representative-per-family choice
   (the highest-xp default picks outliers — e.g. a "Balor" sitting on the Golem-Clay sprite 0x7F07 —
   so a better representative rule is needed).
    **Round-16 judgments (2026-12-16)** on the 17 monster/animal variants: **leave behind** - Helmite
    Ghost x4 (FSSPIR2/A/B/C on 0x7320: quest spirits, story-specific); **drop as redundant duplicates**
    - Lizard Man Shaman BAZLIZ02 + OHBLIZ03 (same stat block as rep BAZLIZ01) and Skeleton Warrior
    RIFTCR02 (0xEB10) + SKELSU11 (0xEB00) (duplicates of the family reps); **keep as family variants** -
    Demon DPDEM01 (generic demon on the Tanarri sprite), Seeker/Sentinel/Vigilant EYESEK01/EYESNT01/
    EYEVIG01 (eye variants already covered by the Wizard Eye block in bg2_64_mappings_draft.md), arena
    animals SENANI01/02/04/05 (the animal families' own reps; passive per the BG2 draft's animals block;
    the Rabbit family's quest objects leave behind). Net: leave 11 (7 named NPCs + 4 quest spirits),
    drop 4, keep 9. The representative-rule outlier ("Balor" on Golem-Clay 0x7F07) stays an owner call.
3. **6.4 family report** — per surviving family: stats, abilities with their PST spell or
   "dropped" (cross-ref [pst_spells.csv](planescape/pst_spells.csv) — PST spells only, rule 6),
   AI, sprite, sounds, and which other creatures the sprite could play (each with a source,
   per allowed_creatures.md rule 5). This feeds `creature_porting/porting_feasibility.json`
   (stage 12, Phase B). **Report home + method + a 3-family proof of concept (Beholder / Troll /
   Fire Mephit) are now in [family_report.md](family_report.md)** — Q65 scoped the mapping as a
   per-family judgment (map / dropped / passive), not an opcode trace.
   **DONE 2026-12-17**: [family_report.md](family_report.md) status done; both mapping drafts
   ([iwd](iwd_64_mappings_draft.md) / [bg2](bg2_64_mappings_draft.md)) cover all 134 families.

## Close-out (2026-12-17) — stages 5 and 6

The "Done when" bar is met:

- **Every keep-pool CRE is triaged.** IWD 349 / BG2 718 keep-pool CREs: anim-id triage
  (porting_triage.csv) + s63 curation (374 redundant CREs) + the 24 humanoid flags judged
  (11 leave / 4 drop / 9 keep, round 16) + the carry-over caster spot-checks (rounds 23/26:
  caster_variants_bg2.csv / caster_variants_iwd.csv) + the 6.2 usage index (usage_index_draft.csv,
  round 21) + the 6.4 family dispositions (both mapping drafts, 2026-12-17). Nothing in the keep
  pools is untriaged.
- **Every surviving family has a 6.4 report.** All 134 families (IWD 73 + BG2 61) carry a family
  row in [family_report.md](family_report.md) with stats, abilities→PST-spell (map/dropped/
  passive), AI, sprite, sounds and rule-3 reuse candidates; the per-family detail tables live in
  the two mapping drafts. The no-source families are dispositioned (5 printed sources found this
  pass; 3 proxies; 6 game-file-only owner flags — see the drafts and OWNER_REVIEW.md).

What remains is **owner review** (INFERRED choices + the game-file-only family calls in
[OWNER_REVIEW.md](../OWNER_REVIEW.md)) and gate G1 — not stage work. Stage 7 (book research)
continues in parallel; the optional abyss/psmc tail is unchanged.

## Open questions (stages 5/6)

1. **Q64 — ANSWERED 2026-12-16**: `tools/q64_usedby_check.py` →
   [q64_usedby_disagreements.csv](q64_usedby_disagreements.csv) resolved all **256 "Used by" names**
   against iwdee/bg2ee cre_full.csv (matching long_name / short_name / cre resref, case-insensitive).
   Result: **all 256 match the animation-id join — 0 disagreements, 0 unresolved.** The owner's
   recognition column is fully consistent with the triage join; no hand-review list is needed.
   (Caveat: any-intersect on the anim-id set, game-agnostic first pass; a few anim ids clash across
   games per PLAN.md — 0x2000/0xD300/0xD400/0xE000.)
2. **Q65 — scoped 2026-12-16** (`.cache/q65_scope.py` + `q65_scope2.py`): the CRE `effects` column
   holds only **passive modifiers** (already-parsed `opNNN name p1 p2 t` — movement / proficiency /
   protection displays), never active spell-like abilities. Beholder / Death-Tyrant rays are **not**
   in effects or known_spells — they ride on **equipped ability items** (BEHOLDER ring / BEHOLD
   weapon slot, `SelectedAbility=BEHOLDER`) and/or class scripts (BEHOLD01; the Frost Salamander's
   frost = its SAFROST script). `known_spells` is populated only for true casters (dragons carry
   SPWI*). Counts: iwdee 470/1062 CREs have effects, 193 known_spells; bg2ee 1387/4735 effects,
   1648 known_spells. **But PST-spells-only (rule 6) means no replication** — 6.4 is a per-family
   *judgment*: each family's signature ability (cited from book lore / a game file) maps to the
   nearest spell in [pst_spells.csv](planescape/pst_spells.csv) (168: wizard/priest/innate/special)
   or is marked "dropped". Game items/scripts confirm the abilities; lore is the primary source
   (book-first rule). Scope: a manageable per-family judgment, not a full opcode/items trace.
3. **Q66 — ANSWERED 2026-12-16**: the per-sprite cross-game comparison is computed —
   `tools/cross_game_families.py` → [cross_game_families.csv](cross_game_families.csv):
   **40 sprites shared** by IWD:EE + BG2:EE (same anim_id, **0 name mismatches** — Elementals
   Earth/Fire/Air + Small, Shambling Mound, Troll, Beholder, Imp, Golem Iron/Clay/Ice, Greatcat
   Panther/Leopard, Snake, Dancing Sword, Wizard Eye, Deva Monadic, Efreeti Noble, Ettin, Minotaur,
   Lizard Man Elite, Myconid Red/Blue, Orog line, Salamander Fire/Frost, Shrieker, Skeleton
   Monster/Warrior/Fiend, Yuan-Ti line, Water Weird, …), **33 IWD-only**, **21 BG2-only**. The two
   family tables now collapse into one porting vocabulary; for the 40 shared sprites the IWD and BG2
   stats/abilities can be cross-referenced directly in stage 6.4.