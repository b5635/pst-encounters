"""conditions.py — stage 4 Q57: extract the global VALUES that mark story steps.

Sources (all local caches, read-only):
  research/.cache/dlg/pstee_clean/*.json   DLG state/transition trigger_text + action_text
  research/.cache/scripts/*.txt            decompiled BCS bodies (IF/THEN/END)

Output: research/planescape/scripts/global_values.csv
  source, file, kind, global, scope, op, value, context
    kind: state_trigger | transition_trigger | dlg_action | bcs_if | bcs_then
    op:   = | > | < (reads) | SET (writes) | EX (existence); a leading '!' flags a
            negated test (Q57(c), 2026-12-16)

Also prints the value ladder for every global that is compared with more than one
distinct (op, value) — the "variable and value that marks it" data stage 4.1 needs.

Usage: python -I research/tools/conditions.py [LADDER_LIMIT]
"""
import csv
import glob
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DLG_DIR = os.path.join(ROOT, ".cache", "dlg", "pstee_clean")
SCR_DIR = os.path.join(ROOT, ".cache", "scripts")
OUT = os.path.join(ROOT, "planescape", "scripts", "global_values.csv")

# Q57(c): the leading '!' group flags negated tests (!Global / !GlobalGT / !GlobalLT)
RE_COND = re.compile(r'(!?)\b(Global|GlobalGT|GlobalLT)\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(-?\d+|"[^"]*")\s*\)')
RE_COND2 = re.compile(r'(!?)\bGlobal\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*\)')   # 2-arg string-scope test
RE_G2N = re.compile(r'(!?)\b(Global|GlobalGT|GlobalLT)\(\s*"([^"]+)"\s*,\s*(-?\d+)\s*\)')  # 2-arg numeric (no scope)
RE_G1 = re.compile(r'(!?)\bGlobal\(\s*"([^"]+)"\s*\)')                        # 1-arg existence test
RE_SET = re.compile(r'\bSetGlobal\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(-?\d+|"[^"]*")\s*\)')
RE_SET2N = re.compile(r'\bSetGlobal\(\s*"([^"]+)"\s*,\s*(-?\d+|"[^"]*")\s*\)')         # 2-arg numeric
RE_SET1 = re.compile(r'\bSetGlobal\(\s*"([^"]+)"\s*\)')                                  # 1-arg = implicit 1
RE_INC = re.compile(r'\bIncrementGlobal\(\s*"([^"]+)"\s*,\s*(-?\d+)\s*\)')
RE_TIMER = re.compile(r'\bSetGlobalTimer\(\s*"([^"]+)"\s*,\s*(-?\d+)\s*\)')
OP = {"Global": "=", "GlobalGT": ">", "GlobalLT": "<"}


def negop(neg, base):
    """Q57(c): prefix '!' on the op of a negated test (!Global etc.)."""
    return ("!" if neg else "") + base
RE_GLOBAL_PREFIX = re.compile(r"^GLOBAL(?=[A-Za-z_])")


def norm_name(g):
    """Strip the concatenated GLOBAL prefix BCS/scripts carry (story_globals.py rule)."""
    return RE_GLOBAL_PREFIX.sub("", g)


def main():
    ladder_limit = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rows = []
    ladder = defaultdict(set)   # global -> {(op, value, scope)}
    setters = defaultdict(set)  # global -> {(value, scope, file)}

    # --- DLG JSONs ---
    for p in sorted(glob.glob(os.path.join(DLG_DIR, "*.json"))):
        name = os.path.basename(p)[:-5]
        try:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
        except (json.JSONDecodeError, OSError):
            continue
        for i, s in enumerate(d.get("states", [])):
            tt = s.get("trigger_text")
            if not tt:
                continue
            for line in tt.splitlines():
                for m in RE_COND.finditer(line):
                    neg, fn, g, scope, val = m.groups()
                    g = norm_name(g)
                    op = negop(neg, OP[fn])
                    rows.append(["dlg", name, "state_trigger", g, scope, op, val, line.strip()[:120]])
                    ladder[g].add((op, val, scope))
        for i, t in enumerate(d.get("transitions", [])):
            tt = t.get("trigger_text")
            if tt:
                for line in tt.splitlines():
                    for m in RE_COND.finditer(line):
                        neg, fn, g, scope, val = m.groups()
                        g = norm_name(g)
                        op = negop(neg, OP[fn])
                        rows.append(["dlg", name, "transition_trigger", g, scope, op, val, line.strip()[:120]])
                        ladder[g].add((op, val, scope))
            at = t.get("action_text")
            if at:
                for line in at.splitlines():
                    for m in RE_SET.finditer(line):
                        g, scope, val = m.groups()
                        g = norm_name(g)
                        rows.append(["dlg", name, "dlg_action", g, scope, "SET", val, line.strip()[:120]])
                        setters[g].add((val, scope, name))

    # --- BCS bodies ---
    for p in sorted(glob.glob(os.path.join(SCR_DIR, "*.txt"))):
        name = os.path.basename(p)[:-4]
        if name == ".txt":
            continue
        try:
            with open(p, encoding="utf-8", errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        in_then = False
        for line in text.splitlines():
            ls = line.strip()
            if re.match(r'^THEN\b', ls, re.I):
                in_then = True
                continue
            if re.match(r'^END\b', ls, re.I):
                in_then = False
                continue
            kind = "bcs_then" if in_then else "bcs_if"
            for m in RE_COND.finditer(line):
                neg, fn, g, scope, val = m.groups()
                g = norm_name(g)
                op = negop(neg, OP[fn])
                rows.append(["bcs", name, kind, g, scope, op, val, ls[:120]])
                if not in_then:
                    ladder[g].add((op, val, scope))
            for m in RE_G2N.finditer(line):
                neg, fn, g, val = m.groups()
                g = norm_name(g)
                op = negop(neg, OP[fn])
                rows.append(["bcs", name, kind, g, "(def)", op, val, ls[:120]])
                if not in_then:
                    ladder[g].add((op, val, "(def)"))
            for m in RE_COND2.finditer(line):
                neg, g, scope = m.groups()
                g = norm_name(g)
                op = negop(neg, "EX")
                rows.append(["bcs", name, kind, g, scope, op, "", ls[:120]])
                if not in_then:
                    ladder[g].add((op, "", scope))
            for m in RE_G1.finditer(line):
                neg, g = m.groups()
                g = norm_name(g)
                op = negop(neg, "EX")
                rows.append(["bcs", name, kind, g, "(def)", op, "", ls[:120]])
                if not in_then:
                    ladder[g].add((op, "", "(def)"))
            for m in RE_INC.finditer(line):
                g, val = m.groups()
                g = norm_name(g)
                rows.append(["bcs", name, kind, g, "", "INC", val, ls[:120]])
                if in_then:
                    setters[g].add((val, "", name))
            for m in RE_TIMER.finditer(line):
                g, val = m.groups()
                g = norm_name(g)
                rows.append(["bcs", name, kind, g, "", "TIMER", val, ls[:120]])
            for m in RE_SET.finditer(line):
                g, scope, val = m.groups()
                g = norm_name(g)
                rows.append(["bcs", name, kind, g, scope, "SET", val, ls[:120]])
                if in_then:
                    setters[g].add((val, scope, name))
            for m in RE_SET2N.finditer(line):
                g, val = m.groups()
                g = norm_name(g)
                rows.append(["bcs", name, kind, g, "(def)", "SET", val, ls[:120]])
                if in_then:
                    setters[g].add((val, "(def)", name))
            for m in RE_SET1.finditer(line):
                g = norm_name(m.group(1))
                rows.append(["bcs", name, kind, g, "(def)", "SET", "1", ls[:120]])
                if in_then:
                    setters[g].add(("1", "(def)", name))

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "file", "kind", "global", "scope", "op", "value", "context"])
        w.writerows(rows)

    print("rows written: %d -> %s" % (len(rows), OUT))
    multi = [(g, v) for g, v in ladder.items() if len(v) > 1]
    multi.sort(key=lambda x: -len(x[1]))
    print("globals compared with >1 distinct (op,value): %d" % len(multi))
    for g, v in multi[:ladder_limit]:
        vs = sorted(v, key=lambda x: (x[2], x[0], x[1]))
        print("  %-34s %s" % (g, ", ".join("%s%s@%s" % (op, val, sc) for op, val, sc in vs[:8])))


if __name__ == "__main__":
    main()