"""area_states.py — stage 4.2: which areas carry story-state variables, and who drives them.

Joins:
  research/planescape/scripts/story_globals.csv  (global -> set_by/read_by scripts+dlgs, scopes)
  research/planescape/scripts/script_index.csv   (script -> users=AREA:xxxx)
  research/planescape/areas/area_index.csv       (area -> iesdp_name, are_actors, area_script)

A "state area" is any area that (a) owns AR-prefixed globals, (b) runs a script that sets a
story global, or (c) is referenced by a dialog that sets an area-scoped global. Output:
research/planescape/story_state/area_states.csv with one row per (area, global) plus a
per-area summary printed to stdout.

Usage: python -I research/tools/area_states.py
"""
import csv
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SG = os.path.join(ROOT, "planescape", "scripts", "story_globals.csv")
SI = os.path.join(ROOT, "planescape", "scripts", "script_index.csv")
AI = os.path.join(ROOT, "planescape", "areas", "area_index.csv")
OUT = os.path.join(ROOT, "planescape", "story_state", "area_states.csv")

# globals that drive area state without an AR prefix (named in PLAN.md 4.2 or found in stage 3)
SYSTEM_STATE = {
    "Undead_Alert", "AR1500Undead_Alert", "Call_MK", "MK_Counter",
    "Curst_Murder", "Curst_Force_Spawn", "Alarm2", "Alarm2_Timer",
    "No_Cube_Here", "Enemy_Dabus",
}


def main():
    # script -> area(s)
    scr_area = defaultdict(set)
    area_names = {}
    with open(SI, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            s = r["script"].strip()
            for u in r["users"].split(";"):
                m = re.match(r"AREA:(\S+)", u.strip())
                if m and s:
                    scr_area[s].add(m.group(1))
    with open(AI, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            area_names[r["area"]] = r["iesdp_name"]

    # global -> (areas affected, setter scripts, setter dlgs, created creatures)
    with open(SG, encoding="utf-8") as f:
        sg = list(csv.DictReader(f))

    # script -> creatures it creates
    scr_creates = defaultdict(set)
    with open(SI, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            s = r["script"].strip()
            for c in r["creates"].split(";"):
                c = c.strip()
                if c:
                    scr_creates[s].add(c.split("(")[0].strip())

    area_globals = defaultdict(lambda: defaultdict(lambda: {"set": set(), "read": set(), "dlgs": set()}))
    for r in sg:
        g = r["global"]
        setters = set(filter(None, r["set_by_scripts"].split(";")))
        readers = set(filter(None, r["read_by_scripts"].split(";")))
        dlgs = set(filter(None, r["set_by_dlgs"].split(";"))) | set(filter(None, r["read_by_dlgs"].split(";")))
        # areas: from setter script users; plus the AR prefix itself; plus area scopes
        areas = set()
        m = re.match(r"^(AR\d{4})", g)
        if m:
            areas.add(m.group(1))
        for s in setters | readers:
            areas |= scr_area.get(s, set())
        for tok in re.findall(r"AR\d{4}", r["scopes"]):
            areas.add(tok)
        is_state = g in SYSTEM_STATE or bool(m) or bool(areas)
        if not is_state:
            continue
        for a in (areas or {"(global)"}):
            entry = area_globals[a][g]
            entry["set"] |= setters
            entry["read"] |= readers
            entry["dlgs"] |= dlgs

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["area", "area_name", "global", "set_by_scripts", "read_by_scripts", "dlgs", "creates"])
        for a in sorted(area_globals):
            for g in sorted(area_globals[a]):
                e = area_globals[a][g]
                creates = set()
                for s in e["set"] | e["read"]:
                    creates |= scr_creates.get(s, set())
                w.writerow([a, area_names.get(a, ""), g,
                            ";".join(sorted(e["set"])), ";".join(sorted(e["read"])),
                            ";".join(sorted(e["dlgs"])), ";".join(sorted(creates))])

    # summary: areas with the most state globals
    top = sorted(area_globals.items(), key=lambda kv: -len(kv[1]))[:25]
    print("state areas: %d; rows written to %s" % (len(area_globals), OUT))
    print("\nTop areas by distinct state globals:")
    for a, gs in top:
        print("  %-8s %-45s %d globals" % (a, (area_names.get(a, "") or "(system)")[:45], len(gs)))


if __name__ == "__main__":
    main()