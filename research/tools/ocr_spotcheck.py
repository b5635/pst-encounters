"""Stage 0.4 OCR spot-check helper: pick stat-block-rich pages per book and
render one contact sheet (3 pages stacked) per book for eyeball comparison.
Output: research/.cache/ocr_spotcheck/<book>.png + ocr_spotcheck_pages.json
Run with research/.venv/Scripts/python. Not part of the research pipeline."""
import json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import book_text
from book_text import BOOKS, CACHE

import pymupdf
from PIL import Image

BOOK_ORDER = ["psmc1", "psmc2", "psmc3", "mm", "mc1", "rl12", "rl3", "pscs", "cage",
              "uncaged", "factol", "law", "conflict", "hellbound", "abyss", "eternal", "wells"]

sel = {}
for b in BOOK_ORDER:
    d = os.path.join(CACHE, b)
    pages = []
    for f in sorted(os.listdir(d)):
        m = re.match(r"p(\d+)\.txt", f)
        if not m:
            continue
        t = open(os.path.join(d, f), encoding="utf-8", errors="replace").read()
        pages.append((int(m.group(1)), t))
    scored = sorted(pages, key=lambda pt: -(pt[1].count("Armor Class") * 10 +
                                             pt[1].count("No. of Encounters")))
    picks = [n for n, t in scored if t.count("Armor Class") > 0][:3]
    if len(picks) < 3:
        # top up with the densest text pages (adventure/setting books have few stat blocks)
        dense = sorted(pages, key=lambda pt: -len(pt[1]))
        for n, t in dense:
            if len(picks) >= 3:
                break
            if n not in picks:
                picks.append(n)
    if not picks:
        picks = [n for n, t in sorted(pages, key=lambda pt: -len(pt[1]))[:3]]
    sel[b] = picks
    print(b, picks)

open(os.path.join(CACHE, "ocr_spotcheck_pages.json"), "w").write(json.dumps(sel))

outdir = os.path.join(CACHE, "ocr_spotcheck")
os.makedirs(outdir, exist_ok=True)
for b in BOOK_ORDER:
    doc = pymupdf.open(os.path.join(book_text.ROOT, BOOKS[b]))
    imgs = []
    for n in sel[b]:
        page = doc[n - 1]
        m = 1000.0 / page.rect.width
        pix = page.get_pixmap(matrix=pymupdf.Matrix(m, m))
        imgs.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    H = sum(i.height for i in imgs) + 8 * (len(imgs) - 1)
    sheet = Image.new("RGB", (1000, H), "white")
    y = 0
    for i in imgs:
        sheet.paste(i, (0, y))
        y += i.height + 8
    sheet.save(os.path.join(outdir, b + ".png"))
    print("sheet", b, sheet.size)