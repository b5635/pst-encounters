"""story_globals.py — stage 4 aggregation: every story global, who sets it, who reads it.

Inputs (both already indexed by stage 1):
  research/planescape/scripts/script_index.csv   (BCS scripts: globals_read/globals_set, users, via)
  research/dialogues/planescape/dlg_index.csv    (DLGs: globals_set/globals_read as NAME:SCOPE)

Skips script-local scopes (LOCALS*), keeps everything else, and records the scope when given.
Output: research/planescape/scripts/story_globals.csv with columns
  global, set_by_scripts, set_by_dlgs, read_by_scripts, read_by_dlgs
and prints summary stats (top set/read globals by number of sources).

Usage: python -I research/tools/story_globals.py
"""
import csv
import os
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT_IDX = os.path.join(ROOT, "planescape", "scripts", "script_index.csv")
DLG_IDX = os.path.join(ROOT, "dialogues", "planescape", "dlg_index.csv")
OUT = os.path.join(ROOT, "planescape", "scripts", "story_globals.csv")


def parse_list(cell):
    """'A:GLOBAL;B;C:LOCAL' -> [('A','GLOBAL'), ('B',''), ('C','LOCAL')]."""
    out = []
    for part in cell.split(";"):
        part = part.strip()
        if not part:
            continue
        if ":" in part:
            name, scope = part.split(":", 1)
            out.append((name.strip(), scope.strip()))
        else:
            out.append((part, ""))
    return out


def norm_name(name):
    """script_index concatenates the GLOBAL scope onto the name ('GLOBALCall_MK');
    dlg_index keeps 'Call_MK:GLOBAL'. Strip the prefix so both games merge.
    Only strip when followed by a letter (never eats a real name)."""
    for pref in ("GLOBAL", "Global", "global", "GLOBAl", "GlOBAL", "GLObal"):
        if name.startswith(pref) and len(name) > len(pref) and name[len(pref)].isalpha():
            return name[len(pref):]
    return name


def norm_scope(scope):
    s = scope.strip()
    if not s:
        return "?"
    up = s.upper()
    if up == "GLOBAL":
        return "GLOBAL"
    if up.startswith("AR") and up[2:6].isdigit():
        return up
    return s


def main():
    set_by_scr = defaultdict(list)
    read_by_scr = defaultdict(list)
    set_by_dlg = defaultdict(list)
    read_by_dlg = defaultdict(list)
    scope_by_global = defaultdict(set)
    scopes = defaultdict(int)
    skipped_locals = 0

    with open(SCRIPT_IDX, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name = r["script"].strip()
            if not name:
                continue
            for g, scope in parse_list(r["globals_set"]):
                if g.upper().startswith("LOCALS"):
                    skipped_locals += 1
                    continue
                g = norm_name(g)
                scope_by_global[g].add(norm_scope(scope) if scope else "?")
                scopes["script-set:" + (norm_scope(scope) if scope else "?")] += 1
                set_by_scr[g].append(name)
            for g, scope in parse_list(r["globals_read"]):
                if g.upper().startswith("LOCALS"):
                    skipped_locals += 1
                    continue
                g = norm_name(g)
                scope_by_global[g].add(norm_scope(scope) if scope else "?")
                scopes["script-read:" + (norm_scope(scope) if scope else "?")] += 1
                read_by_scr[g].append(name)

    with open(DLG_IDX, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name = r["dlg"].strip()
            if not name:
                continue
            for g, scope in parse_list(r["globals_set"]):
                if g.upper().startswith("LOCALS"):
                    skipped_locals += 1
                    continue
                scope_by_global[g].add(norm_scope(scope))
                scopes["dlg-set:" + norm_scope(scope)] += 1
                set_by_dlg[g].append(name)
            for g, scope in parse_list(r["globals_read"]):
                if g.upper().startswith("LOCALS"):
                    skipped_locals += 1
                    continue
                scope_by_global[g].add(norm_scope(scope))
                scopes["dlg-read:" + norm_scope(scope)] += 1
                read_by_dlg[g].append(name)

    all_g = sorted(set(set_by_scr) | set(read_by_scr) | set(set_by_dlg) | set(read_by_dlg))
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["global", "scopes", "set_by_scripts", "set_by_dlgs", "read_by_scripts", "read_by_dlgs"])
        for g in all_g:
            sc = sorted(scope_by_global.get(g, {"?"}))
            w.writerow([g, ";".join(sc),
                        ";".join(sorted(set(set_by_scr.get(g, [])))),
                        ";".join(sorted(set(set_by_dlg.get(g, [])))),
                        ";".join(sorted(set(read_by_scr.get(g, [])))),
                        ";".join(sorted(set(read_by_dlg.get(g, []))))])

    print("globals: %d (set somewhere: %d, read somewhere: %d)"
          % (len(all_g),
             len(set(set_by_scr) | set(set_by_dlg)),
             len(set(read_by_scr) | set(read_by_dlg))))
    print("skipped LOCALS* entries:", skipped_locals)
    cls = defaultdict(int)
    for k, v in scopes.items():
        src, sc = k.split(":", 1)
        cls[src + "|" + ("GLOBAL" if sc == "GLOBAL" else "AREA" if sc.startswith("AR") else sc)] += v
    print("scope classes:", dict(sorted(cls.items())))
    top_set = sorted(all_g, key=lambda g: -(len(set(set_by_scr.get(g, []))) + len(set(set_by_dlg.get(g, [])))))[:15]
    print("\nMost-set globals (distinct sources):")
    for g in top_set:
        print("  %-40s set by %d script(s)/%d dlg(s); read by %d/%d"
              % (g, len(set(set_by_scr.get(g, []))), len(set(set_by_dlg.get(g, []))),
                 len(set(read_by_scr.get(g, []))), len(set(read_by_dlg.get(g, [])))))
    print("\nWritten to", OUT)


if __name__ == "__main__":
    main()