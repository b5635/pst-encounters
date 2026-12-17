"""first_meetings.py — stage 4 Q56: dialog-introduced encounters in add/add_neutral areas.

The stage-3 area docs give each area a verdict (add / add_neutral / leave_alone / unsure) and a
"do not disturb" protect list. Q56 asks: which DIALOGS live in the areas where additions are
allowed? Those dialogs are the first-meeting / quest-dialog encounters new encounters must not
step on.

Method:
  1. Parse the 11 area docs: "## ARxxxx" sections -> verdict from the "| Verdict |" line.
  2. For every add / add_neutral area, collect dialogs from:
       - .cache/area_packets/*.txt  ("ARE actor ... dlg=NAME")
       - planescape/areas/spawn_index.csv  (dialog column)
  3. Write research/planescape/story/first_meetings.csv
       area, verdict, source (are|ini), dlg, actor_or_section
  4. Print a per-area summary.

Usage: python -I research/tools/first_meetings.py
"""
import csv
import glob
import os
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AREAS = os.path.join(ROOT, "planescape", "areas")
PACKETS = os.path.join(ROOT, ".cache", "area_packets")
OUT = os.path.join(ROOT, "planescape", "story", "first_meetings.csv")

DOC_GLOB = os.path.join(AREAS, "*.md")
RE_SECTION = re.compile(r"^##+\s+(AR[0-9A-Za-z-]+)(?:\s|$|[—-])")
RE_VERDICT = re.compile(r"\|\s*Verdict\s*\|\s*(add_neutral|add|leave_alone|unsure)\b", re.I)
# combined verdict lines: "AR3004B/AR3005B/AR3006C leave_alone (...); AR3004C/AR3005C add_neutral (...)"
RE_VERDICT_SEG = re.compile(r"(AR[0-9A-Z-]+(?:/AR[0-9A-Z-]+)*)\s+(add_neutral|add|leave_alone|unsure)\b", re.I)
RE_VERDICT_LINE = re.compile(r"\|\s*Verdict\s*\|(.+)\|")


def expand_area(tok):
    """'AR3013A-D' -> ['AR3013A', 'AR3013B', 'AR3013C', 'AR3013D']; others unchanged."""
    m = re.match(r"^(AR\d+)([A-Z])-([A-Z])$", tok)
    if not m:
        return [tok]
    pre, a, b = m.groups()
    return [pre + chr(c) for c in range(ord(a), ord(b) + 1)]
RE_ACTOR = re.compile(r"ARE actor\s+(.+?)\s+cre=(\S+)\s+\(\s*\d+,\s*\d+\).*?dlg=(\S+)")
RE_CRE = re.compile(r"cre=(\S+)")
RE_SCR = re.compile(r"scr=(\S+)")
RE_DIALOGUE = re.compile(r'Dialogue\(\s*"([^"]+)"', re.I)


def main():
    # 1. verdicts from the area docs
    verdict = {}
    for path in sorted(glob.glob(DOC_GLOB)):
        base = os.path.basename(path)
        if base in ("area_index.md", "spawn_index.md"):
            continue
        cur = None
        for line in open(path, encoding="utf-8"):
            m = RE_SECTION.match(line)
            if m:
                cur = m.group(1)
                continue
            mv = RE_VERDICT.search(line)
            if mv and cur:
                for a in expand_area(cur):
                    verdict[a] = mv.group(1).lower()
                continue
            ml = RE_VERDICT_LINE.search(line)
            if ml:
                # combined line: map each area token to the verdict that follows it
                for seg in ml.group(1).split(";"):
                    for ms in RE_VERDICT_SEG.finditer(seg):
                        for a in ms.group(1).split("/"):
                            for e in expand_area(a):
                                verdict[e] = ms.group(2).lower()
    add_areas = {a: v for a, v in verdict.items() if v in ("add", "add_neutral")}
    print("verdicts parsed: %d areas (%d add/add_neutral)" % (len(verdict), len(add_areas)))

    # 2a. dialogs from area packets (ARE actors) + the scripts and CREs present
    are_dlgs = defaultdict(list)   # area -> [(dlg, actor, cre)]
    area_scripts = defaultdict(set)  # area -> {script names}
    area_cres = defaultdict(set)   # area -> {CRE resrefs present}
    for path in glob.glob(os.path.join(PACKETS, "*.txt")):
        text = open(path, encoding="utf-8", errors="replace").read()
        cur = None
        for line in text.splitlines():
            m = re.match(r"=== (AR\S+)", line)
            if m:
                cur = m.group(1)
                continue
            if not cur:
                continue
            if line.startswith("ARE actor"):
                for ms in RE_SCR.finditer(line):
                    if ms.group(1) != "-":
                        area_scripts[cur].add(ms.group(1).upper())
                mc = RE_CRE.search(line)
                if mc:
                    area_cres[cur].add(mc.group(1).upper())
            ma = RE_ACTOR.search(line)
            if ma:
                actor, cre, dlg = ma.groups()
                if dlg and dlg != "-":
                    are_dlgs[cur].append((dlg, actor.strip(), cre))

    # 2b. dialogs from spawn_index (INI sections) + the CREs they spawn
    ini_dlgs = defaultdict(list)   # area -> [(dlg, section, cre)]
    with open(os.path.join(AREAS, "spawn_index.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = (r.get("dialog") or "").strip()
            if d:
                ini_dlgs[r["area"]].append((d, r["section"], r["cre"] or ""))
            for c in (r["cre"] or "").split(","):
                c = c.strip().upper()
                if c:
                    area_cres[r["area"]].add(c)

    # 2d. dialogs attached to the CRE resources themselves (the third source:
    #     the ARE dlg= field is often "-", the DLG rides on the CRE)
    cre_dlg = {}
    with open(os.path.join(ROOT, "creatures", "planescape", "cre_full.csv"),
              encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = (r.get("dialog") or "").strip().upper()
            if d:
                cre_dlg[(r.get("cre") or "").upper()] = d
    cre_dlgs = defaultdict(list)   # area -> [(dlg, cre)]
    for area, cres in area_cres.items():
        for c in sorted(cres):
            d = cre_dlg.get(c)
            if d:
                cre_dlgs[area].append((d, c))

    # 2c. dialogs triggered by the area's scripts (Dialogue() calls in BCS bodies)
    SCR_DIR = os.path.join(ROOT, ".cache", "scripts")
    bcs_dlgs = defaultdict(list)   # area -> [(dlg, script)]
    for area, scripts in area_scripts.items():
        for scr in sorted(scripts):
            p = os.path.join(SCR_DIR, scr + ".txt")
            if not os.path.isfile(p):
                continue
            try:
                text = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for md in RE_DIALOGUE.finditer(text):
                bcs_dlgs[area].append((md.group(1).upper(), scr))

    # 3. write the CSV for add/add_neutral areas
    rows = []
    for area in sorted(add_areas):
        for dlg, actor, cre in are_dlgs.get(area, []):
            rows.append([area, add_areas[area], "are", dlg, "%s (%s)" % (actor, cre)])
        for dlg, section, cre in ini_dlgs.get(area, []):
            rows.append([area, add_areas[area], "ini", dlg, "%s (%s)" % (section, cre)])
        for dlg, cre in cre_dlgs.get(area, []):
            rows.append([area, add_areas[area], "cre", dlg, cre])
        seen_bcs = set()
        for dlg, scr in bcs_dlgs.get(area, []):
            if (dlg, scr) in seen_bcs:
                continue
            seen_bcs.add((dlg, scr))
            rows.append([area, add_areas[area], "bcs", dlg, scr])
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["area", "verdict", "source", "dlg", "actor_or_section"])
        w.writerows(rows)

    # 4. summary
    per_area = defaultdict(set)
    for area, _v, _s, dlg, _x in rows:
        per_area[area].add(dlg)
    print("rows: %d -> %s" % (len(rows), OUT))
    print("add/add_neutral areas with dialogs: %d of %d" % (len(per_area), len(add_areas)))
    for area in sorted(per_area, key=lambda a: -len(per_area[a])):
        dlgs = sorted(per_area[area])
        print("  %-8s %-12s %2d dlgs: %s" % (area, add_areas[area], len(dlgs),
                                             ", ".join(dlgs[:10]) + ("…" if len(dlgs) > 10 else "")))
    no_dlg = sorted(set(add_areas) - set(per_area))
    if no_dlg:
        print("add/add_neutral areas WITHOUT dialogs: %s" % ", ".join(no_dlg))


if __name__ == "__main__":
    main()