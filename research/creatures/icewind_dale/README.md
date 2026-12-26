# Icewind Dale: creature research

| Status | done |
|---|---|
| Stage | 6 |
| Built from | `creature_seed.csv`, then `cre.py`, `are.py`, `scripts.py` |
| Done when | the index holds every CRE, triage covers every CRE, and each kept family has a report |

Files: `creature_seed.csv` (now), `creature_index.json` and `.csv`, `animations.json`, `sounds.json`, `spell_mapping.json` (source ability to PST spell, or dropped), `encounter_groups.json` (stage output), `families/` (reports from `templates/creature_family.md`).

Only sprites in [allowed_creatures.md](../allowed_creatures.md) can be kept.

## Triage

Method and full detail: [porting_triage.md](../porting_triage.md); per-CRE rows in
[porting_triage.csv](../porting_triage.csv). Every CRE's animation id was joined against
[allowed_creatures.md](../allowed_creatures.md) (the owner's sprite list; the file's header says 93
sprites while RESEARCH_STATUS's log says 105 — the two counts are not reconciled here, both are
quoted as written). VERIFIED counts (RESEARCH_STATUS stage 6, 2026-12-16):

- 1,062 IWD:EE CREs → **349 kept** (animation id allowed) / **713 dropped** (`drop_anim` —
  animation id not in the allowed list). Their stats may still back a listed sprite.
- **0 humanoid flags** — the IWD keep pool is entirely monsters, so the humanoid second pass that
  the BG2 side needed (24 flags) has no IWD rows ([porting_triage.md](../porting_triage.md)).
- Join spot-checks (VERIFIED): Cyclops `0xE000` → 3 CREs, Fire Elemental `0xE24C` → 9,
  Beholder `0x7F02` → 2. Q64: all 256 allowed-list "Used by" names match the animation-id join,
  0 disagreements ([q64_usedby_disagreements.csv](../q64_usedby_disagreements.csv)).
- Second pass (6.3): [s63_curation.csv](../s63_curation.csv) flags **374 redundant CREs** (exact
  duplicate stat blocks) across 80 keep-pool families in both games, and 58 families contain dialog
  creatures; the IWD families' roles were tiered meanwhile in [usage_role_draft.csv](../usage_role_draft.csv)
  (IWD 24 boss / 25 combat / 24 trash, xp-tier heuristic — INFERRED).

Nothing in the 349-CRE keep pool is untriaged (close-out, [porting_triage.md](../porting_triage.md)).

## Kept families

**73 IWD sprite families** ([iwdee_families.csv](../iwdee_families.csv)), all dispositioned —
"each kept family has a report" is met by [family_report.md](../family_report.md) (consolidated,
status done) + [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) (per-family stats,
abilities → PST-spell map/dropped/passive, AI, sprite, sounds, rule-3 reuse candidates; 73/73;
lore-coverage history in [iwd_family_64_draft.csv](../iwd_family_64_draft.csv)).

| Family (largest first) | Anim id | CREs | Report |
|---|---|---|---|
| Skeleton Warrior | `0xEB10` | 22 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Lizard Man Elite | `0xE500` | 15 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Salamander Frost | `0xE910` | 12 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Lizard Man | `0xE510` | 11 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Elemental Earth (MELE variant) | `0xE24B` | 11 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Elemental Earth (incl. Sunnis) | `0x7300` | 11 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Tundra Yeti | `0xE25D` | 10 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Salamander Fire | `0xE900` | 10 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Umber Hulk Elder | `0xE0D0` | 10 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| Skeleton Monster | `0xEB00` | 10 | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |
| … 63 more | — | — | [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) |

Book hooks noted in the family rows: Frost Salamander `0xE910` = the psmc3 MSA2 hook; Elemental
Earth `0x7300` includes Sunnis = the psmc3 hook.

Notes:

- Cross-game: [cross_game_families.csv](../cross_game_families.csv) — 94 rows: **40 sprites shared**
  with BG2:EE (same anim_id, 0 name mismatches) / **33 IWD-only** / 21 BG2-only. One porting
  vocabulary (Q66).
- No-source families resolved 2026-12-17 ([family_report.md](../family_report.md),
  [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md)): of the 14 IWD no-source families,
  **5 got printed sources** (Remorhaz → mm p301; Beetle Black → mm p18 Bombardier/Boring columns;
  Boar Arctic → mm p241; Rabbit → mm p241; Fiend Red → psmc1 p029 Pit Fiend), **3 by proxy**
  (Greatcat Panther → mm Cat, Great Leopard column; Deva Monadic Fallen → psmc1-deva + the IWD
  game-file flip; Beetle Copper → mm p18 table as the generic beetle source), **6 stay
  game-file-only owner flags** (Groundhog, Dancing Sword, Animated Plate Bronze/Green/Dark,
  Golem Ice).

## Group make-up

UNKNOWN. Which IWD:EE creatures appear together, in what counts and where, is not recorded in the
stage-5/6 files above. It would come from:

- `encounter_groups.json` (this folder) — a stage-11 output placeholder, not written yet;
- the per-area actor lists in the IWD:EE ARE caches (`.cache/are_iwdee/`, 173 areas parsed —
  [porting_triage.md](../porting_triage.md) round 21), which
  [usage_index_draft.csv](../usage_index_draft.csv) summarizes per CRE (525 IWD CREs with area
  counts and samples) but not per group.

Do not invent groupings here; fill this from those sources when stage 11 runs.

## Open questions

1. Owner review of the INFERRED map/dropped/passive choices in
   [iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md), including the design-choice caster
   lists (Troll chieftain, Yuan-ti, Efreeti, Marilith) — [family_report.md](../family_report.md)
   owner queue; also [OWNER_REVIEW.md](../../OWNER_REVIEW.md).
2. The 6 game-file-only IWD families (Groundhog, Dancing Sword, Animated Plate Bronze/Green/Dark,
   Golem Ice) await an owner call (drop vs port-from-game-file vs supply a held book), and the
   Greatcat Panther unique bodies (Guenhwyvar / Faldorn / Fell Cat: leave behind vs rule-4 recolor).
3. PST-native spell effects (Adder's Kiss, Submerge the Will, Tasha's Derisive Laughter) are
   inferred from names only — check the spell descriptions before finalizing any mapping that leans
   on them ([iwd_64_mappings_draft.md](../iwd_64_mappings_draft.md) caveat).
4. Q10: are BG2:EE's copies of the shared IWD sprites the same files as IWD:EE's? Stage 2.1 found
   `E400.INI` differs by one byte (`move_scale`); the general answer stays open
   ([RESEARCH_STATUS.md](../../RESEARCH_STATUS.md)).
