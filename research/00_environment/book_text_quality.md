# Book text quality — OCR spot-check (stage 0.4)

| Status | done |
|---|---|
| Checked | 2026-12-16 |
| Method | 3 PDF pages per book (stat blocks first, dense text otherwise), rendered contact sheets in `.cache/books/ocr_spotcheck/<id>.png`, page list in `.cache/books/ocr_spotcheck_pages.json`, compared against `.cache/books/<id>/pNNN.txt` |

Every page image is legible at 1000 px width, so **any page can be verified by eye** with
`book_text.py page ID N OUT.png`. The problems are in the extracted text, not the scans.

## Per-book verdicts

| Id | Pages checked | Verdict |
|---|---|---|
| `psmc1` | 20, 87, 9 | text layer keeps every stat value but puts all labels in one run and all values in another, in a **different column order** than the labels (p20: 8 labels, then 8 values that do not line up positionally). Digit garbles: "50010" = 50%, "1 1,000" = 11,000, "Exceptional (1 5-16)", "30°h" = 30%. Do not pair label/value by position from this text layer |
| `psmc2` | 22, 54, 3 | mixed: `#ocr` page 22 prose is clean; `#text-layer` pages 54 and 3 **drop line starts** ("9d4+18" arrives as "4+ 18", "berk: Don't" as "king of") and garble ("mnncter'r", "negr"). OCR beats the text layer in this book |
| `psmc3` | 15, 4, 25 | `#ocr`: values present but labels and values interleave out of order; the stylized Planescape T is read as "+"/"É" ("ANIMEN+AL", "BZAS+RA", "FRÉQUENCY"). Body prose legible |
| `mm` | 63, 16, 141 | clean. Full stat blocks legible both in text and image (p141 hill giant: AC 3 (5), HD 12+1-2, THAC0 9, 2-16 (2d8) rocks, XP 3,000) |
| `mc1` | 10, 31, 13 | text layer: multi-column stat tables (bat, beholder) legible in image; text shows the same labels-then-values separation as `psmc1` |
| `rl12` | 74, 48, 5 | clean. The print font makes 1 look like l ("ld6/ld6/ld8" for 1d6/1d6/1d8) — expect l/1 swaps in OCR |
| `rl3` | 27, 45, 122 | clean, including the six-column animal-ghost table (p45) |
| `pscs` | 202, 27, 132 | clean; astral searcher stat block fully legible |
| `cage` | 20, 128, 95 | clean; p95 inline stat lines legible ("Maladomini tiger: AC 2; MV 9; HD 4; THAC0 17…"). p128 is the index: three columns of dot leaders OCR into mush, but the index is not cited anywhere |
| `uncaged` | 111, 33, 113 | clean prose |
| `factol` | 106, 161, 63 | clean prose |
| `law` | 4, 309, 120 | p4 and p120 clean; **p309 is a rotated-layout sidebar** — column text runs sideways, OCR cannot be trusted there |
| `conflict` | 216, 217, 243 | p216/217 clean (linqua stat block legible); **p243 "Planar Sects" is a four-column microtext sidebar** — highest-risk page in the library |
| `hellbound` | 44, 60, 46 | clean prose |
| `abyss` | 9, 23, 6 | clean prose |
| `eternal` | 18, 22, 25 | clean prose |
| `wells` | 127, 41, 45 | clean, including Table 2 (sickles/scythes) and inline stat lines |

## Error rate

On `#ocr` pages: roughly one misread character per 100-200 characters of body prose,
concentrated in stylized headings and in l/1 and 0/O swaps; numeric stat fields are mostly
correct. On `#text-layer` pages the defect is **structural, not random**: separated or
reordered label/value runs and dropped line starts. Neither kind is safe to cite blind.

## Rules for stage 7 (book reading)

1. Stat values and table entries: verify against the rendered page image before citing.
   `book_text.py page ID N OUT.png` renders a page for exactly this.
2. Prose: `#ocr` text is fine to quote; `#text-layer` stat columns are not.
3. Tables: use the `#rows` block (straight-across read), not the column-order block.
4. Cite both page numbers: "PDF p. N / printed M" (the first line of each file and the
   page footer give them).
5. Rotated or microtext pages (`law` p309, `conflict` p243): read the image, do not trust
   the text at all.
6. If a page's text looks broken, re-OCR it (`book_text.py build ID`) — about 5 s per page —
   instead of guessing.