"""book_entries.py — extract monster-entry skeletons from a cached book text.

Works on the #text-layer/#ocr caches in research/.cache/books/<id>/pNNN.txt.
Finds entry boundaries by the FREQUENCY label (tolerating OCR variants like
FRÉQUENCY), then pulls, per entry:
  - the page(s) it starts on
  - a name candidate: the running head's second element when present, else the
    first word of the overview paragraph
  - the overview paragraph's first sentence (verbatim, trimmed)
  - a frequency match and an organization match from the stat region

Stat VALUES are deliberately not paired with labels here: psmc1/mc1 text layers
separate and reorder them (book_text_quality.md), and pairing by position would
invent data. The digest is a reading aid; the notes file cites pages, and stat
transcription happens in a separate image-verified pass.

Usage:  python -I research/tools/book_entries.py BOOK [LAST_PAGE]
Writes research/.cache/books/<id>_entries.txt and prints it.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "books")

FREQ_RE = re.compile(r"F[Rr][EÉ][QqUuÜ]*[Ee][Nn][Cc]")
FREQ_VAL_RE = re.compile(r"\b(Very rare|Uncommon|Common|Rare)\b(\s*\([^)]*\))?")
ORG_VAL_RE = re.compile(
    r"\b(Solitary|Army|Clan|Flock|School|Pack|Herd|Tribe|Covey|Band|Colony|"
    r"Hoard|Family|Pair|Horde|Swarm|Congregation|Troop|Gang|Lair|Quest|"
    r"Monstrous\s+horde|Groove|Spring|Cove|Betti)\b")
# Overview paragraph: first line that starts with a capital, runs 6+ words,
# is not a label line, and contains a plain verb or an appositive comma.
OVERVIEW_RE = re.compile(
    r"^[A-Z][A-Za-z'\-]+[,\s].*\b(are|is|appear|appears|serve|serves|only|"
    r"have|has|live|lives|form|forms|found|come|comes|remain|remains)\b", re.I)


def pages(book, last=None):
    d = os.path.join(CACHE, book)
    out = []
    for i in range(1, (last or 999) + 1):
        p = os.path.join(d, "p%03d.txt" % i)
        if os.path.exists(p):
            out.append((i, open(p, encoding="utf-8").read().splitlines()))
    return out


def entry_starts(ps):
    """Return [(page, line_index)] of FREQUENCY label lines, de-duplicated
    (a stray prose 'frequency' inside 2 lines of another hit is dropped)."""
    hits = []
    for pg, lines in ps:
        for i, ln in enumerate(lines):
            if FREQ_RE.search(ln) and len(ln.strip()) < 40:
                if hits and hits[-1][0] == pg and i - hits[-1][1] < 3:
                    continue
                hits.append((pg, i))
    return hits


def running_head(lines):
    """Line 2 of a page is usually '<family> - <creature>'."""
    if len(lines) > 1:
        m = re.match(r"^([a-z][a-z \-/']*)\s*-\s*([A-Za-z][A-Za-z \-]*)\s*$",
                     lines[1].strip())
        if m:
            return m.group(2).strip()
    return None


def overview_and_name(block_lines):
    for ln in block_lines:
        s = ln.strip()
        if not s or s.endswith(":") or len(s.split()) < 6:
            continue
        if OVERVIEW_RE.search(s):
            sent = re.split(r"(?<=\.)\s", s)[0]
            return s.split()[0].strip(",:;"), sent[:240]
    return None, None


def main():
    book = sys.argv[1]
    last = int(sys.argv[2]) if len(sys.argv) > 2 else None
    ps = pages(book, last)
    starts = entry_starts(ps)
    by_page = dict(ps)
    out = []
    for n, (pg, i) in enumerate(starts):
        if n + 1 < len(starts):
            end_pg, end_i = starts[n + 1]
        else:
            end_pg, end_i = pg + 3, 10 ** 9
        block = []
        for p2 in range(pg, end_pg + 1):
            lines = by_page.get(p2)
            if lines is None:
                continue
            if p2 == pg:
                block += lines[i:]
            elif p2 == end_pg:
                block += lines[:end_i]
            else:
                block += lines
        # overview paragraph = first line that looks like prose opening
        ov_i = None
        for j, ln in enumerate(block):
            s = ln.strip()
            if s and not s.endswith(":") and len(s.split()) >= 6 and OVERVIEW_RE.search(s):
                ov_i = j
                break
        stat_text = "\n".join(block[:ov_i]) if ov_i is not None else "\n".join(block)
        name_c, sent = overview_and_name(block[ov_i:]) if ov_i is not None else (None, None)
        head = running_head(by_page.get(pg, []))
        freq = FREQ_VAL_RE.search(stat_text)
        org = ORG_VAL_RE.search(stat_text)
        out.append("p%03d | head=%s | name=%s | freq=%s | org=%s | %s"
                   % (pg, head or "-", name_c or "?",
                      freq.group(0) if freq else "?",
                      org.group(1) if org else "?",
                      sent or "(no overview found)"))
    text = "\n".join(out)
    path = os.path.join(CACHE, "%s_entries.txt" % book)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print("[%d entries, written to %s]" % (len(out), path))


if __name__ == "__main__":
    main()