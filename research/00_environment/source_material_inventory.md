# Books

| Status | in progress |
|---|---|
| Checked | 2026-12-16 |
| Left to do | publication dates from the title pages, printed page offsets, OCR spot-check (PLAN.md 0.4) |

All PDFs are in `research/`. All are AD&D 2nd Edition products by TSR (the Monstrous Manual is the later premium reprint).

| Id | Title | PDF pages | Text | Priority |
|---|---|---|---|---|
| `pscs` | Planescape Campaign Setting (boxed set) | 294 | text layer, 78 pages without | high |
| `psmc1` | Planescape Monstrous Compendium Appendix | 130 | text layer, 20 pages without | high |
| `psmc2` | Planescape Monstrous Compendium Appendix II | 130 | text layer, 23 pages without | high |
| `psmc3` | Planescape Monstrous Compendium Appendix III | 130 | scan | high |
| `eternal` | The Eternal Boundary (2601) | 40 | scan, low resolution (810 px wide) | high: Hive and Mortuary adventure |
| `wells` | The Well of Worlds (2604) | 130 | scan | high |
| `hellbound` | Hellbound: The Blood War (2621) | 226 | scan | high for Baator and fiends |
| `abyss` | In the Abyss (2605) | 38 | text layer, 8 pages without | medium |
| `mm` | Monstrous Manual | 385 | text layer is scrambled (broken font encoding), so all pages are OCRed. Page images are crisp | high: base stats |
| `mc1` | Monstrous Compendium volume 1 (2102) | 154 | text layer, 9 pages without | low: mostly repeated in `mm` |
| `rl12` | Ravenloft MC Appendices I and II (2162) | 130 | text layer, 6 pages without | low: other setting |
| `rl3` | Ravenloft MC Appendix III: Creatures of Darkness (2153) | 126 | scan | low: other setting |

"Without" means fewer than 20 words in the text layer: covers, art, maps, or pages that need OCR.

Exact duplicates: `In the Abyss 2605-1.pdf` and `Appendix III-2.pdf` (same MD5 as the copies used). `E:\ffDownloads` holds the same books.

Text for each page goes to `.cache/books/<id>/pNNN.txt`. First line says `#text-layer` or `#ocr`. OCR pages hold the text twice:
in column order, then as `#rows` read straight across, which is the one to use for tables.

## Asked for in the brief, not found

Planes of Chaos, Planes of Law, Planes of Conflict, Faces of Evil: The Fiends, A Guide to the Astral Plane, the Dungeon Master's Guide. Also useful and
missing: In the Cage (a guide to Sigil), Uncaged: Faces of Sigil, The Factol's Manifesto. They would help most for Sigil's
daily life and factions.

Game manuals present: BG2:EE (`E:\Baldur's Gate II - Enhanced Edition\Manuals`, `BGManual2.pdf`) and IWD:EE (two PDFs in its folder).
