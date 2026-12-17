"""dlg_firstmeet_sweep.py — stage 4 Q56: characterize the dialogs in add/add_neutral areas.

  python -I dlg_firstmeet_sweep.py     first_meetings.csv x .cache/dlg -> first_meetings_dlg.csv

first_meetings.csv (591 rows, 231 unique dialogs) lists WHICH dialogs live in the areas where
additions are allowed. This sweep opens each referenced DLG (cache .cache/dlg/pstee_clean/*.json)
and records what the dialog IS, so do_not_touch.md can grade protection:

  n_states / n_transitions   size of the dialog
  global_sets                globals the dialog writes (SetGlobal / IncrementGlobal /
                             SetGlobalTimer in transition action_text) - a dialog that writes a
                             story global is first-meeting / quest-critical: HARD protect
  has_cutscene               any "Cut_Scene"/"cutscene" token in trigger or action text - HARD protect
  cached                     False when the DLG is not in the cache (owner/Near Infinity gap)

Output: research/planescape/story/first_meetings_dlg.csv
  dlg, areas, n_states, n_transitions, n_global_sets, global_sets, has_cutscene, cached
"""
import csv
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
FM = os.path.join(OUT, "planescape", "story", "first_meetings.csv")
DLG_DIR = os.path.join(OUT, ".cache", "dlg", "pstee_clean")
DST = os.path.join(OUT, "planescape", "story", "first_meetings_dlg.csv")

RE_SET = re.compile(r'\b(SetGlobal|IncrementGlobal|SetGlobalTimer)\(\s*"([^"]+)"')
RE_CUT = re.compile(r'cut[_ ]?scene', re.I)


def main():
    areas = {}
    with open(FM, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            areas.setdefault(r["dlg"], set()).add(r["area"])
    rows = []
    hard = soft = missing = 0
    for dlg in sorted(areas):
        a = sorted(areas[dlg])
        path = os.path.join(DLG_DIR, dlg + ".json")
        n_states = n_trans = 0
        sets, cut = [], False
        cached = os.path.exists(path)
        if cached:
            with open(path, encoding="utf-8") as fh:
                d = json.load(fh)
            states = d.get("states", [])
            trans = d.get("transitions", [])
            n_states, n_trans = len(states), len(trans)
            for t in trans:
                for m in RE_SET.finditer(t.get("action_text") or ""):
                    if m.group(2) not in sets:
                        sets.append(m.group(2))
                blob = (t.get("trigger_text") or "") + "\n" + (t.get("action_text") or "")
                if RE_CUT.search(blob):
                    cut = True
            for s in states:
                blob = s.get("trigger_text") or ""
                if RE_CUT.search(blob):
                    cut = True
        if not cached:
            missing += 1
        elif sets or cut:
            hard += 1
        else:
            soft += 1
        rows.append({"dlg": dlg, "areas": ";".join(a[:6]) + ("..." if len(a) > 6 else ""),
                     "n_states": n_states, "n_transitions": n_trans,
                     "n_global_sets": len(sets),
                     "global_sets": ";".join(sets[:8]) + ("..." if len(sets) > 8 else ""),
                     "has_cutscene": cut, "cached": cached})
    with open(DST, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["dlg", "areas", "n_states", "n_transitions",
                                           "n_global_sets", "global_sets", "has_cutscene",
                                           "cached"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} unique dialogs: {hard} hard-protect (set globals or cutscene flags), "
          f"{soft} soft-protect (ambient), {missing} not in cache -> {os.path.relpath(DST, OUT)}")


if __name__ == "__main__":
    main()