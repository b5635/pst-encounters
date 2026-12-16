# Tools

| Status | done |
|---|---|
| Checked | 2026-12-16 |

## Ours (`research/tools/`)

| Script | Does | State |
|---|---|---|
| `ie.py` | Opens any of the four games, read only: census, find, raw, text, tlk | works on all four |
| `census.py` | Rebuilds the seed tables: `areas`, `creatures`, `anims`, `bodies`, `spells` | works; spot-checked against the files, not against Near Infinity |
| `book_text.py` | Books to text per page, OCR where needed, search, page images. Run with `.venv\Scripts\python` | works |
| `check.py` | Checks links, JSON records, status values, unfinished skeletons | works |

## Installed

| Tool | Where |
|---|---|
| Python 3.13 with PyMuPDF, pypdf, Pillow, numpy, pandas | on PATH |
| RapidOCR 3 (ONNX, CPU) | `research\.venv` |
| WeiDU 251 | `D:\pst-voiceover-engine\weidu\weidu.exe`, also in `D:\pst-ee-forever\resources\EEex-Torment-main\tools\weidu` |
| Java 21, Node, git, gh, ffmpeg, pdftotext 4.00 | on PATH |
| 7-Zip | `C:\Program Files\7-Zip\7z.exe` |
| IDA 9.1 | `C:\Program Files\IDA Professional 9.1` |
| Readers worth copying from | `D:\pst-ee-forever\tools\`: `ieres.py`, `bcs.py`, `world_scripts.py`, `dlg_checks.py` |

## Missing

| Tool | Needed for | Plan |
|---|---|---|
| Near Infinity | second opinion on our extractors, quick looks | ask the owner, then download the official release |
| DLTCEP | nothing we cannot do otherwise | skip |
| Tesseract | nothing. RapidOCR reads these scans well; Windows' own OCR does not | skip |
