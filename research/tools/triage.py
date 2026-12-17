"""triage.py — stage 5/6.3: drop every CRE whose animation id is not in allowed_creatures.md.

The owner's allowed_creatures.md lists 105 sprites, each with its animation id(s) per game
("bg2ee 0x7F02", "iwdee 0xE240"). Stage 5.3/6.3 says: FIRST drop every CRE whose animation id is
not in that list; its stats may still be used for a listed sprite that plays that creature. Then
drop party members, townsfolk, cutscene helpers, duplicates and all humanoids a PST body can play
(second pass — this tool flags humanoids but does not auto-drop them).

Method:
  1. Parse allowed_creatures.md -> {game: {anim_id: [creature names]}}.
  2. For each game (iwdee, bg2ee), load creatures/<game>/cre_full.csv.
  3. Per CRE: allowed = animation_id in the game's allowed set. Flag humanoids
     (race/class heuristics) for the second pass. Write creatures/porting_triage.csv.
  4. Print per-game keep/drop summary.

Usage: python -I research/tools/triage.py [iwdee|bg2ee|all]
"""
import csv
import os
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED = os.path.join(ROOT, "creatures", "allowed_creatures.md")
OUT = os.path.join(ROOT, "creatures", "porting_triage.csv")

RE_ANIM = re.compile(r"(bg2ee|iwdee)\s+(0x[0-9A-Fa-f]+)")
# humanoid races a PST body can play (stage-3 ground rule 2: humanoids use PST bodies)
HUMANOID_RACES = {"HUMAN", "ELF", "DWARF", "GNOME", "HALFLING", "HALF-ELF", "HALF ELM",
                  "HALF-ORC", "HALF-ORC", "TIEFLING", "BARIAUR", "GITHZERAI", "GITHYANKI",
                  "DELAY", "MULAHEIM", "DERVOM", "LIZARFOLK"}
# classes that mark a townsperson / non-combatant (second-pass drop candidates)
TOWNSFOLK_CLASSES = {"INNOCENT", "COMMONER", "MERCHANT", "ARISTOCAT", "BEGGAR", "CHILD",
                     "GRIG", "SORCERER"}


def parse_allowed():
    allowed = defaultdict(dict)   # game -> {anim_id_upper: [names]}
    with open(ALLOWED, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 6 or cells[0] in ("Creature", "---"):
                continue
            name, anim_cell = cells[0], cells[2]
            for game, aid in RE_ANIM.findall(anim_cell):
                allowed[game].setdefault(aid.upper(), []).append(name)
    return allowed


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    games = ["iwdee", "bg2ee"] if which == "all" else [which]
    allowed = parse_allowed()
    for g in games:
        print("allowed %s sprites: %d distinct anim ids" % (g, len(allowed[g])))

    rows = []
    summary = {}
    for game in games:
        path = os.path.join(ROOT, "creatures",
                            "icewind_dale" if game == "iwdee" else "baldurs_gate_2",
                            "cre_full.csv")
        if not os.path.isfile(path):
            print("MISSING", path)
            continue
        cre_rows = list(csv.DictReader(open(path, encoding="utf-8")))
        keep = drop = humanoid_flag = 0
        for r in cre_rows:
            aid = (r.get("animation_id") or "").strip().upper()
            ok = aid in allowed[game]
            race = (r.get("race") or "").strip().upper()
            klass = (r.get("class") or "").strip().upper()
            humanoid = race in HUMANOID_RACES
            flag = ""
            if not ok:
                flag = "drop_anim"
                drop += 1
            else:
                keep += 1
                if humanoid:
                    flag = "humanoid_second_pass"
                    humanoid_flag += 1
            rows.append([r.get("cre"), game, r.get("long_name"), race, klass,
                         r.get("animation_id"), r.get("animation"),
                         "yes" if ok else "no", flag])
        summary[game] = (len(cre_rows), keep, drop, humanoid_flag)

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cre", "game", "long_name", "race", "class", "animation_id",
                    "animation", "anim_allowed", "flag"])
        w.writerows(rows)

    print("rows: %d -> %s" % (len(rows), OUT))
    for game, (total, keep, drop, hum) in summary.items():
        print("%s: %d CREs | %d anim-allowed (KEEP pool) | %d dropped (anim not allowed) "
              "| %d of keep-pool are humanoids (second-pass drop candidates)"
              % (game, total, keep, drop, hum))


if __name__ == "__main__":
    main()