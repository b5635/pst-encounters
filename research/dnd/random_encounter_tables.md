# Encounter tables from the books

| Status | in progress |
|---|---|
| Stage | 7 |
| Built from | `book_text.py` passes recorded in the sourcebook notes (`dnd/sourcebooks/*.md`) |
| Done when | every encounter table in the Planescape books is listed with page, roll ranges and conditions |

The index below lists every table found in the pages read across the 17 books. Roll ranges and
conditions are given only where the notes actually recorded them; tables whose contents were not
transcribed are marked, and the unread long tail (which may hold more tables) is listed at the end.
Nothing here is copied verbatim from the books — values are summarized (copyright rule), pages cited.

## Index

| Book | Page (PDF / printed) | Table | Environment / type | Roll | Conditions recorded? | Read state |
|---|---|---|---|---|---|---|
| eternal | PDF 20 / printed 19 | Interment-chambers table | Mortuary dungeon, Area 5 | 1d6 | yes (5 outcomes listed for a 1d6 — PARTIALLY VERIFIED) | read |
| eternal | PDF 21 / printed 20 | Storage-rooms table | Mortuary dungeon, Area 9 | 1d6 | yes (notes truncate mid-list) | read |
| eternal | PDF 21 / printed 20 | Vault options + treasure rolls | Mortuary dungeon, Area 10 | choice + 10% / 5% / 1d20 | yes | read |
| eternal | PDF 23 / printed 22 | Dormitory class/race tables | Mortuary dungeon, Area 18 | 1d6 class × 1d6 race | yes | read |
| eternal | PDF 36 | MONSTER GROUPS stat page | Mortuary dungeon groups | — | stat values NOT transcribed (image pass pending) | page read |
| cage | PDF 68 / printed 67 | Faction roll table snippet | Sigil street encounters | 1d6 | yes | read |
| cage | PDF 112 / printed 111 | Forged Document Prices table (Retzz) | Clerk's Ward forgery services | — | values OCR-garbled (ocr) | read |
| cage | (page not recorded in the notes) | 2d6 random location table | Sigil locations | 2d6 | NO — mentioned in RESEARCH_STATUS but never recorded; re-read needed | not recorded |
| hellbound | PDF 25 / printed 25 | Sigil rumors table | Sigil rumors | unknown | NO — "not yet read in full" | unread |
| hellbound | PDF 113 / printed 80 | "SPOILERS" vulnerability table | baatezu / tanar'ri / yugoloth vulnerabilities | — | n/a (a vulnerability chart, not an encounter table) | read |
| mm | pp. 377-378 | Monster Summoning tables | summoning by creature type | — | contents NOT transcribed | index only |
| mc1 | pp. 4-7 | Terrain Guide; Monster Summoning I-VIII; Aquatic Monster Summoning; Conjured Animals; regional wilderness tables (arctic, inhabited/patrolled, waterborne) | generic AD&D tables | — | contents NOT transcribed; printed-page offset UNKNOWN (edition status unconfirmed — see edition_differences.md) | front matter read |
| rl12 | (Ravenloft book) | worked-example d6 encounter chart | Ravenloft demo only — NOT Sigil lore | d6 | no values recorded | design guidance only |
| factol | — | none found | — | — | scene material only (speech formats, PDF pages in the notes) | read |
| law / abyss / wells / conflict | — | none found in the pages read | — | — | — | — |

## Tables

Roll ranges and conditions as recorded in the sourcebook notes (summarized, not quoted):

- **Interment-chambers table** (eternal, Mortuary Area 5, PDF p. 20 / printed 19): 1d6 —
  nothing / funeral decorations (Upper Plane colors or "infernal trappings") / a prepared body /
  two passive cleaning zombies / a 1d4-Dustmen interment party that apprehends intruders. The notes
  list five outcomes for a 1d6 roll — PARTIALLY VERIFIED; the sixth outcome is not recorded.
- **Storage-rooms table** (eternal, Area 9, PDF p. 21 / printed 20): 1d6 — empty / supplies /
  food+drink+rats / weapons+armor / (notes truncate the last entry) — PARTIALLY VERIFIED.
- **Vault options** (eternal, Area 10, PDF p. 21 / printed 20): a spectre and 1d6 wraiths with a
  flee chance; niche treasure rolled at 10% / 5% / 1d20 — VERIFIED as recorded.
- **Dormitory class/race tables** (eternal, Area 18, PDF p. 23 / printed 22): 1d6 class
  (Fighter/Thief/Priest/Mage) × 1d6 race (Human/Githzerai/Tiefling/Other) — a quick NPC generator —
  VERIFIED as recorded.
- **Faction roll table snippet** (cage, PDF p. 68 / printed 67): roll 1d6 — 1-3 = Fraternity of
  Order, 4-5 = Harmonium, 6 = Fated — VERIFIED as recorded. (The snippet covers only three
  factions; the full table, if any, is on an unread page.)
- **Forged Document Prices** (cage, PDF p. 112 / printed 111): Retzz's forgery-service price list —
  values OCR-garbled (ocr); a price list, not an encounter table — PARTIALLY VERIFIED.

Not transcribed (page recorded, contents not read): the **MONSTER GROUPS stat page** (eternal,
PDF p. 36 — stat values pending the image pass); the **mm Monster Summoning tables** (pp. 377-378);
the **mc1 front-matter tables** (pp. 4-7); the **hellbound Sigil rumors table** (PDF p. 25 /
printed 25 — unread); the **cage 2d6 random location table** (page not recorded — re-read needed).

## What they tell us about numbers and mixes

- **The reusable generators are the small per-room 1d6 tables** (eternal's Mortuary tables, PDF
  pp. 20-23): a room is empty, decorated, stocked, guarded by 1d4-2 undead/Dustmen, or holds a
  keyed encounter. These are portable for a PST Mortuary/Hive mod without touching stats (INFERRED,
  from the notes' own assessment).
- **Typical 2e Sigil module group sizes** (eternal Hive flavor-encounter list, PDF p. 10 /
  printed 9): a Harmonium patrol of **five 0-level fighters**; a beggar + 1st-level-thief cutpurse
  duo; a beggar with **10 more** who pelt garbage if stiffed; a gang of **ten 0-level thugs**
  shaking down 1d6 gp/character; sedan-chair VIP with guards. The pattern: **small mobs of 0-level
  mooks plus one elite or special** (VERIFIED as recorded; the "mooks + leader" reading is
  INFERRED).
- **Undead mixes**: the Mortuary vault option pairs **a spectre with 1d6 wraiths** (flee chance);
  the catacomb suggestion is "ghouls, mummies, or wraiths" (PDF p. 19 / printed 18); the wandering
  suggestion is the same trio. PST's own Mortuary already fields these (the area docs list
  skeleton/wight/wraith groups — see [area_states.md](../planescape/story_state/area_states.md) and
  the Mortuary area doc) — the book tables match PST's actual mixes (PARTIALLY VERIFIED).
- **Which factions show up on Sigil streets**: the cage snippet (1-3 Guvners / 4-5 Harmonium /
  6 Fated) says street encounters lean Guvner/Harmonium — matching PST's own street spawns
  (Harmonium patrols and Guvner-flavored dialogue dominate the add areas — VERIFIED game-side via
  the area docs + [factions_in_game.md](../planescape/factions/factions_in_game.md)).
- **Generic AD&D summoning tables** (mm pp. 377-378; mc1 pp. 4-7) are **not Sigil-specific** —
  usable for portal-leak or summoning encounters, but they belong to the generic monster manual
  layer, not to Planescape street life (INFERRED).
- **rl12's d6 encounter chart is Ravenloft demo material** — design guidance only, no Sigil lore
  value (the notes argue against reading it as a source).

## Remaining (why this is `in progress`)

1. The **hellbound Sigil rumors table** (PDF p. 25 / printed 25) — listed but not read in full.
2. The **cage 2d6 random location table** — mentioned in RESEARCH_STATUS but never recorded; page
   not identified. Re-read the cage ward chapters.
3. **mm / mc1 summoning-table contents** — index-only; transcribing them is an image-pass task.
4. The **cage unread long tail** (pp. 13-127, listed in the cage notes) may hold further tables —
   the notes' own "Encounter tables and scenes" section says none were found *in the pages read*.
5. The **eternal MONSTER GROUPS stat page** (PDF p. 36) — stat values pending the image pass.