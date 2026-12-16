"""Book PDFs -> one text file per page, in ../.cache/books/<id>/pNNN.txt (local only, never published).

  ../.venv/Scripts/python -I book_text.py list
  ../.venv/Scripts/python -I book_text.py build [ID ..]     text layer where the page has one, RapidOCR where it has not (~5 s a page)
  ../.venv/Scripts/python -I book_text.py page ID N OUT.png render a page to look at (tables, stat blocks, doubtful OCR)
  ../.venv/Scripts/python -I book_text.py grep REGEX [ID]   search; prints ID, PDF page, line

pNNN is the PDF page, not the printed page number: cite both ("PDF p. 41 / printed 39").
First line of each file says where the text came from: #text-layer or #ocr. Check numbers in #ocr pages by eye.
"""
import os, re, sys
import pymupdf
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "books")
BOOKS = {
  "pscs": "Planescape Boxed Set_ Campaign Setting.pdf",
  "cage": "tsr02609 - In The Cage - A guide to Sigil.pdf",
  "uncaged": "tsr02624 - Uncaged - Faces of Sigil.pdf",
  "factol": "Planescape_ The Factol's Manifesto 2611.00.pdf",
  "law": "tsr02607 - Planes of Law.pdf",
  "conflict": "Planes of Conflict (Advanced Dungeons & Dragons, 2nd Edition_ Planescape, Campaign Expansion 2615) -1.pdf",
  "psmc1": "Monstrous Compendium_ Planescape Appendix I.pdf",
  "psmc2": "Monstrous Compendium_ Planescape Appendix II.pdf",
  "psmc3": "Planescape_ Monstrous Compendium Appendix III.pdf",
  "hellbound": "Planescape_ Hellbound-The Blood War 2621.00.pdf",
  "abyss": "Planescape_ In the Abyss 2605.pdf",
  "eternal": "Planescape_ The Eternal Boundary 2601.00.pdf",
  "wells": "The Well of Worlds (Advanced Dungeons & Dragons _ Planescape Adventures, 2604 Book and Poster Sized Map) .pdf",
  "mm": "Premium 2nd Edition Advanced Dungeons & Dragons Monstrous Manual.pdf",
  "mc1": "tsr02102 - MC 1 Monstrous Compendium_text.pdf",
  "rl12": "Monstrous Compendium_ Ravenloft Appendices I and II 2162.00.pdf",
  "rl3": "Monstrous Compendium Appendix III_ Creatures of Darkness (Advanced Dungeons & Dragons, 2nd Edition, Ravenloft Accessory 2153).pdf",
}


BAD_TEXT = {"mm"}  # text layer is scrambled (broken font encoding): always OCR


def columns(b):
  """Reading order by recursive XY cut. b: [(x0, y0, x1, y1, text)]."""
  if len(b) < 2: return list(b)
  def gap(lo, hi, need):
    s, best, end = sorted(b, key=lambda r: r[lo]), None, None
    for r in s:
      if end is not None and r[lo] - end >= need and (best is None or r[lo] - end > best[0]): best = (r[lo] - end, r[lo])
      end = r[hi] if end is None else max(end, r[hi])
    return best and best[1]
  for lo, hi, need in ((0, 2, 18), (1, 3, 14)):
    c = gap(lo, hi, need)
    if c is not None: return columns([r for r in b if r[lo] < c]) + columns([r for r in b if r[lo] >= c])
  return sorted(b, key=lambda r: (r[1], r[0]))


def rows(b):
  """The same boxes as table rows: left to right, " | " between cells."""
  out = []
  for r in sorted(b, key=lambda r: (r[1] + r[3]) / 2):
    y = (r[1] + r[3]) / 2
    if out and y - out[-1][0] < 11: out[-1][1].append(r)
    else: out.append([y, [r]])
  return [" | ".join(c[4] for c in sorted(v)) for _, v in out]


_ocr = None


def ocr(p):
  global _ocr
  import numpy as np
  if _ocr is None:
    from rapidocr import RapidOCR
    _ocr = RapidOCR()
  z = 1800 / p.rect.width
  x = p.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False, colorspace=pymupdf.csRGB)
  r = _ocr(np.frombuffer(x.samples, np.uint8).reshape(x.h, x.w, 3)[:, :, ::-1])
  if r.txts is None: return "#ocr (no text found: cover, art or map)\n"
  b = [(min(q[0] for q in k), min(q[1] for q in k), max(q[0] for q in k), max(q[1] for q in k), t) for k, t in zip(r.boxes.tolist(), r.txts)]
  return "#ocr\n" + "\n".join(r[4] for r in columns(b)) + "\n\n#rows (same text read straight across, for tables)\n" + "\n".join(rows(b)) + "\n"


def build(bid):
  out = os.path.join(CACHE, bid); os.makedirs(out, exist_ok=True)
  d, n = pymupdf.open(os.path.join(ROOT, BOOKS[bid])), 0
  for i, p in enumerate(d, 1):
    f = os.path.join(out, f"p{i:03}.txt")
    if os.path.exists(f): continue
    t = p.get_text()
    if bid not in BAD_TEXT and len(t.split()) >= 20: t = "#text-layer\n" + t
    else: t = ocr(p); n += 1
    with open(f, "w", encoding="utf-8") as h: h.write(t)
  print(f"{bid}: {len(d)} pages, {n} OCRed now", flush=True)


def main(a):
  if not a: sys.exit(__doc__)
  if a[0] == "list":
    for b, f in BOOKS.items():
      c = os.path.join(CACHE, b)
      print(f"{b:10} {len(os.listdir(c)) if os.path.isdir(c) else 0:4} pages cached  {f}")
  elif a[0] == "build":
    for b in a[1:] or BOOKS: build(b)
  elif a[0] == "page":
    pymupdf.open(os.path.join(ROOT, BOOKS[a[1]]))[int(a[2]) - 1].get_pixmap(dpi=150).save(a[3])
  elif a[0] == "grep":
    for b in a[2:] or BOOKS:
      c = os.path.join(CACHE, b)
      for f in sorted(os.listdir(c)) if os.path.isdir(c) else []:
        for ln in open(os.path.join(c, f), encoding="utf-8"):
          if re.search(a[1], ln, re.I): print(b, f[:-4], ln.strip()[:160])
  else: sys.exit(__doc__)


if __name__ == "__main__": main(sys.argv[1:])
