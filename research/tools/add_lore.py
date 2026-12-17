"""Append lore records to research/dnd/creature_lore_database.json.

Usage:
  ../.venv/Scripts/python -I add_lore.py RECORDS.json

RECORDS.json is a JSON array (or a single object) of lore records in the
database schema. Records whose "id" already exists are skipped.

The file is rewritten with the SAME formatting it already has (indent width,
ensure_ascii, trailing newline are auto-detected by re-dumping the current
data and comparing). If no formatting reproduces the file exactly, the tool
aborts without writing, so the append can be done another way. Prints the
added/skipped ids and the new total.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "dnd", "creature_lore_database.json")


def detect_format(orig, data):
    """Return (indent, ensure_ascii, tail) that reproduces `orig` from `data`."""
    for indent in (1, 2, 4):
        for ensure_ascii in (False, True):
            base = json.dumps(data, indent=indent, ensure_ascii=ensure_ascii)
            for tail in ("\n", "\r\n", ""):
                if base + tail == orig:
                    return indent, ensure_ascii, tail
    return None


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    recs = json.load(open(sys.argv[1], encoding="utf-8"))
    if isinstance(recs, dict):
        recs = [recs]

    orig = open(DB, encoding="utf-8").read()
    data = json.loads(orig)
    fmt = detect_format(orig, data)
    if fmt is None:
        print("ABORT: no formatting reproduces the current file; not writing.")
        print("  file len", len(orig), "records", len(data))
        sys.exit(1)
    indent, ensure_ascii, tail = fmt

    ids = {r.get("id") for r in data}
    added, skipped = [], []
    for r in recs:
        rid = r.get("id")
        if rid in ids:
            skipped.append(rid)
            continue
        data.append(r)
        ids.add(rid)
        added.append(rid)

    if added:
        out = json.dumps(data, indent=indent, ensure_ascii=ensure_ascii) + tail
        with open(DB, "w", encoding="utf-8") as h:
            h.write(out)
    print(f"format: indent={indent} ensure_ascii={ensure_ascii} tail={tail!r}")
    print(f"added {len(added)}: {added}")
    if skipped:
        print(f"skipped (dup id): {skipped}")
    print(f"total {len(data)} records")


if __name__ == "__main__":
    main()