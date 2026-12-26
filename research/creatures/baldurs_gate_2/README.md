# Baldur's Gate II: creature research

| Status | done |
|---|---|
| Stage | 5 |
| Built from | `creature_seed.csv`, then `cre.py`, `are.py`, `scripts.py` |
| Done when | the index holds every CRE, triage covers every CRE, and each kept family has a report |

Files: `creature_seed.csv` (now), `creature_index.json` and `.csv`, `animations.json`, `sounds.json`, `spell_mapping.json` (source ability to PST spell, or dropped), `encounter_groups.json` (stage output), `families/` (reports from `templates/creature_family.md`).

Only sprites in [allowed_creatures.md](../allowed_creatures.md) can be kept.

## Triage

Method and full detail: [porting_triage.md](../porting_triage.md); per-CRE rows in
[porting_triage.csv](../porting_triage.csv). Every CRE's animation id was joined against
[allowed_creatures.md](../allowed_creatures.md) (the owner's sprite list; the file's header says 93
sprites while RESEARCH_STATUS's log says 105 — the two counts are not reconciled here, both are
quoted as written). VERIFIED counts (RESEARCH_STATUS stage 5, 2026-12-17):

- 4,735 BG2:EE CREs → **718 kept** (animation id allowed) / **4,017 dropped** (`drop_anim` —
  animation id not in the allowed list). Their stats may still back a listed sprite.
- 24 `humanoid_second_pass` flags (humanoid race on a listed sprite), judged in the round-16 pass:
  **11 leave behind** (7 named story NPCs — Bhaal, Alianna, Melissan, Slayer, Avatar of Rillifane,
  Yaga-Shura — + 4 Helmite Ghost quest spirits) / **4 dropped as redundant duplicates** / **9 kept
  as family variants**. [s63_curation.csv](../s63_curation.csv)
- Second pass (6.3): [s63_curation.csv](../s63_curation.csv) flags **374 redundant CREs** (exact
  duplicate stat blocks) across 80 keep-pool families in both games; the biggest BG2 ones:
  Sahuagin `0x7F09` (34), Imp `0x7F03` (27), Tanarri `0x1100` (22), Golem Clay `0x7F07` (18),
  Troll `0x7F00` (17).
- Join spot-check (VERIFIED): Beholder `0x7F02` → 2 CREs; Q64: all 256 allowed-list "Used by" names
  match the animation-id join, 0 disagreements ([q64_usedby_disagreements.csv](../q64_usedby_disagreements.csv)).

Nothing in the 718-CRE keep pool is untriaged (close-out, [porting_triage.md](../porting_triage.md)).

## Kept families

**61 BG2 sprite families** ([bg2ee_families.csv](../bg2ee_families.csv)), all dispositioned —
"each kept family has a report" is met by [family_report.md](../family_report.md) (consolidated,
status done) + [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) (per-family stats,
abilities → PST-spell map/dropped/passive, AI, sprite, sounds, rule-3 reuse candidates; 61/61).

| Family (largest first) | Anim id | CREs | Report |
|---|---|---|---|
| Imp | `0x7F03` | 62 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Sahuagin | `0x7F09` | 51 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Tanarri | `0x1100` | 50 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Troll | `0x7F00` | 49 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Golem Clay | `0x7F07` | 36 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Elemental Fire | `0x7310` | 30 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Elemental Air | `0x7320` | 29 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| Beholder | `0x7F02` | 27 | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |
| … 53 more | — | — | [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) |

Notes:

- 26 of the 61 carry over from the IWD draft by creature type (same creature can use a different
  sprite per game, e.g. IWD Sahuagin `0xE261` ≠ BG2 Sahuagin `0x7F09`).
- Cross-game: [cross_game_families.csv](../cross_game_families.csv) — 40 sprites shared with
  IWD:EE / 21 BG2-only (of 94 rows total: 40 shared / 33 IWD-only / 21 BG2-only), 0 name mismatches.
- No-source families resolved 2026-12-17 ([family_report.md](../family_report.md),
  [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md)): **Fiend Red** → psmc1 p029 Pit Fiend
  (printed source found); **Golem Mini** → mm-clay-golem proxy (CRE race GOLEM_CLAY, "Lesser Clay
  Golem"); **Greatcat Panther** → mm Cat, Great (Leopard column) + game-file CREs; **Burning Man**
  and **Dancing Sword** → no printed source in any held book, game-file-only owner flags.

## Group make-up

UNKNOWN. Which BG2:EE creatures appear together, in what counts and where, is not recorded in the
stage-5/6 files above. It would come from:

- `encounter_groups.json` (this folder) — a stage-11 output placeholder, not written yet;
- the per-area actor lists in the BG2:EE ARE caches (`.cache/are_bg2ee/`, 423 areas parsed —
  [porting_triage.md](../porting_triage.md) round 21), which
  [usage_index_draft.csv](../usage_index_draft.csv) summarizes per CRE (1,990 distinct BG2EE CREs,
  area counts and samples) but not per group.

Do not invent groupings here; fill this from those sources when stage 11 runs.

## Open questions

1. Owner review of the INFERRED map/dropped/passive choices in
   [bg2_64_mappings_draft.md](../bg2_64_mappings_draft.md) (the draft's own gate; also
   [OWNER_REVIEW.md](../../OWNER_REVIEW.md)).
2. Game-file-only BG2 families await an owner call (drop vs port-from-game-file vs supply a held
   book): Burning Man, Dancing Sword, Hakeashar, Nishruu. Plus the rule-4 specials
   (Demogorgon / Raver / Slayer), the "Balor on Golem-Clay `0x7F07`" representative-rule outlier,
   and the SNAKEG01 ambiguity / Boalisk stat-bulking flags ([family_report.md](../family_report.md)
   owner queue).
3. Q10: are BG2:EE's copies of the shared IWD sprites the same files as IWD:EE's? Stage 2.1 found
   `E400.INI` differs by one byte (`move_scale`); the general answer stays open
   ([RESEARCH_STATUS.md](../../RESEARCH_STATUS.md)).
4. Q17: the CRE attitude byte is not decoded, so attitude/condition cells stay UNKNOWN
   ([RESEARCH_STATUS.md](../../RESEARCH_STATUS.md)).
