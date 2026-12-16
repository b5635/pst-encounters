# Conventions

## Evidence labels

| Label | Use it when |
|---|---|
| VERIFIED | You read it in the game file, the book page, or saw it happen in the game |
| PARTIALLY VERIFIED | Some of the claim is checked. Say which part is not |
| INFERRED | Your conclusion from evidence. Name the evidence |
| UNKNOWN | Not found yet. Add it to the open questions |
| NOT APPLICABLE | The field makes no sense here |

## How to cite

- Game: `pstee_clean:AR0400.INI [abashai]`, `iwdee:E400.INI`, `bg2ee:TROLL01.CRE+0x28`. Game ids are those in `tools/ie.py`.
- Book: `psmc1 PDF p. 41 / printed 39`. Book ids are those in `tools/book_text.py`. Add `(ocr)` if the text came from OCR and was not
  checked against the page image.
- Engine: function name and binary, for example `CGameAnimationType::SetAnimationType (Linux 3.2.2.0)`.
- Our own notes: a relative link. Community pages: the URL and the date read.

## Ids

| Thing | Form | Example |
|---|---|---|
| Creature record | `game:CRE` | `iwdee:SS3TRL8` |
| Creature family | `fam-` + name | `fam-troll` |
| Encounter | `ENC-` + area + number | `ENC-AR0400-01` |
| Open question | `Q` + number, never reused | `Q12` |

## Records

Field lists are in `schemas/*.json`; `tools/check.py` enforces the required ones. Data files are JSON lists of records. A fact that can be
doubted is written `{"value": 14, "label": "VERIFIED", "source": "iwdee:XYZ.CRE+0x26"}`. Values dumped by an extractor can
be plain if the record has an `extracted_by` field.

Source stats go under `source_stats` and are never edited. Our proposal goes under `pst_proposal` with a reason.

## Grades

- **Feasibility**: direct / cre_conversion / animation_remap / spell_mapping (its abilities become PST spells) / script_adaptation / sound_conversion /
  reconstruction / not_practical. Several may apply; list them all.
- **Lore fit**: strong / planar_visitor / specific_planes / specific_environments / needs_justification / poor / incompatible.
- **Area verdict**: add / add_neutral / leave_alone / unsure.

## Skeletons

A skeleton starts with a table holding `Status`. Values: `skeleton`, `in progress`, `done`. Set `done` only when the "Done when" line is true.
Reports copy a file from `templates/`.

## Editions

Everything is AD&D 2nd Edition unless marked `[3E]` or `[5E]`. Other editions may add flavour, never stats.

## Copyright

Short facts and our own summaries only. No long quotes, no book scans, no game art in anything that could be published.
