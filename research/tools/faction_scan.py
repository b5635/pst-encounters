"""faction_scan.py — game-side evidence pass for planescape/factions/factions_in_game.md.

Scans the decoded PST data (DLG json, CRE seed, ARE actors, spawn_index, global_values,
BCS text) for the fifteen canonical factions and their nicknames, and writes:

  planescape/factions/faction_mentions.csv   faction, dlg, hits, sample contexts
  planescape/factions/faction_creatures.csv  faction, cre, names, race/class, dialog, areas
  planescape/factions/faction_scripts.csv    faction, script, keyword, hits
  planescape/factions/faction_globals.csv    faction-relevant globals (Join_*, Dead_Truce, ...)

Usage:  python -I research/tools/faction_scan.py
"""
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # research/
CACHE = ROOT / ".cache"
DLG_DIR = CACHE / "dlg" / "pstee_clean"
ARE_DIR = CACHE / "are"
SCRIPT_DIR = CACHE / "scripts"
OUT = ROOT / "planescape" / "factions"

# faction -> regex (case-insensitive). Keep patterns tight; broad words reviewed by hand.
FACTIONS = {
    "Athar":                  r"\bAthar\b|Shattered Temple",
    "Believers of the Source": r"Godsmen|Believers of the Source",
    "Bleak Cabal":            r"Bleak Cabal|\bBleakers?\b",
    "Doomguard":              r"Doomguard|Sinkers?\b|Dissensionists?",
    "Dustmen":                r"\bDustman\b|\bDustmen\b|Dead Truce",
    "Fated":                  r"\bFated\b",
    "Fraternity of Order":    r"Guvners?|Fraternity of Order",
    "Free League":            r"Free League|\bIndeps?\b",
    "Harmonium":              r"Harmonium",
    "Mercykillers":           r"Mercykillers?|Merc'?r-killers?",
    "Revolutionary League":   r"Revolutionary League|Revolutionar",
    "Sign of One":            r"Sign of One|\bSigners?\b",
    "Society of Sensation":   r"Sensates?|Society of Sensation|Sensations?",
    "Transcendent Order":     r"Transcendent|Ciphers?\b",
    "Xaositects":             r"Xaositects?|\bChaosman\b|\bChaosmen\b|Anarchists?",
}

# globals that belong to faction mechanics (not a keyword scan)
GLOBAL_PAT = re.compile(r"^(Join_[A-Za-z0-9_]+|Dead_Truce|F_Ass|G_Test\d)$")


def contexts(text, pat, limit=3, width=110):
    """First `limit` matches with surrounding context, whitespace collapsed."""
    out = []
    for m in list(re.finditer(pat, text))[:limit]:
        s = max(0, m.start() - width // 2)
        e = min(len(text), m.end() + width // 2)
        snip = re.sub(r"\s+", " ", text[s:e]).strip()
        out.append(snip)
    return out


def main():
    pats = {f: re.compile(p, re.IGNORECASE) for f, p in FACTIONS.items()}
    mention_rows = []
    script_rows = []
    cre_hits = defaultdict(list)   # faction -> [cre resref]
    dlg_areas = defaultdict(set)   # dlg resref -> areas (from first_meetings.csv)
    cre_dialog = {}                # cre resref -> dialog field
    cre_names = {}                 # cre resref -> (long, short, race, class)

    # ---------- 1. dlg mention scan ----------
    for f in sorted(DLG_DIR.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8", errors="replace"))
        # gather all text: state texts + transition texts
        chunks = []
        for st in data.get("states", []):
            if st.get("text"):
                chunks.append(st["text"])
            if st.get("trigger_text"):
                chunks.append(st["trigger_text"])
        for tr in data.get("transitions", []):
            if tr.get("text"):
                chunks.append(tr["text"])
            if tr.get("trigger_text"):
                chunks.append(tr["trigger_text"])
        blob = "\n".join(chunks)
        for fac, pat in pats.items():
            n = len(pat.findall(blob))
            if n:
                mention_rows.append({
                    "faction": fac, "dlg": f.stem, "hits": n,
                    "contexts": " || ".join(contexts(blob, pat)),
                })

    # ---------- 2. dlg -> area map from first_meetings.csv ----------
    fm = ROOT / "planescape" / "story" / "first_meetings.csv"
    if fm.exists():
        with fm.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                if row.get("dlg"):
                    dlg_areas[row["dlg"].upper()].add(row["area"])

    # ---------- 3. CRE scan (names) + cre->areas ----------
    seed = ROOT / "creatures" / "planescape" / "creature_seed.csv"
    with seed.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            cre = row["cre"].upper()
            cre_names[cre] = (row["long_name"], row["short_name"], row["race"], row["class"])
            if row.get("dialog"):
                cre_dialog[cre] = row["dialog"].upper()
            name_blob = row["long_name"] + " " + row["short_name"]
            for fac, pat in pats.items():
                if pat.search(name_blob):
                    cre_hits[fac].append(cre)

    # cre -> areas: ARE actors + spawn_index
    cre_areas = defaultdict(set)
    for f in sorted(ARE_DIR.glob("*.json")):
        area = f.stem.upper()
        try:
            data = json.loads(f.read_text(encoding="utf-8", errors="replace"))
        except json.JSONDecodeError:
            continue
        for a in data.get("actors", []):
            if a.get("cre"):
                cre_areas[a["cre"].upper()].add(area)
    sp = ROOT / "planescape" / "areas" / "spawn_index.csv"
    with sp.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row.get("cre"):
                cre_areas[row["cre"].upper()].add(row["area"])

    cre_rows = []
    for fac in sorted(cre_hits):
        for cre in sorted(set(cre_hits[fac])):
            long, short, race, cls = cre_names.get(cre, ("", "", "", ""))
            areas = sorted(cre_areas.get(cre, ()))
            dlg = cre_dialog.get(cre, "")
            dlg_area_hits = sorted(dlg_areas.get(dlg, ())) if dlg else []
            cre_rows.append({
                "faction": fac, "cre": cre, "long_name": long, "short_name": short,
                "race": race, "class": cls, "dialog": dlg,
                "are_areas": ";".join(areas), "dlg_first_meet_areas": ";".join(dlg_area_hits),
            })
    with (OUT / "faction_creatures.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cre_rows[0].keys()) if cre_rows else
                           ["faction", "cre", "long_name", "short_name", "race", "class",
                            "dialog", "are_areas", "dlg_first_meet_areas"])
        w.writeheader()
        w.writerows(cre_rows)

    # ---------- 4. dlg mention rows with area mapping ----------
    for row in mention_rows:
        row["areas"] = ";".join(sorted(dlg_areas.get(row["dlg"], ())))
    mention_rows.sort(key=lambda r: (r["faction"], -r["hits"], r["dlg"]))
    with (OUT / "faction_mentions.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["faction", "dlg", "hits", "areas", "contexts"])
        w.writeheader()
        w.writerows(mention_rows)

    # ---------- 5. script text scan ----------
    for f in sorted(SCRIPT_DIR.glob("*.txt")):
        text = f.read_text(encoding="utf-8", errors="replace")
        for fac, pat in pats.items():
            n = len(pat.findall(text))
            if n:
                script_rows.append({"faction": fac, "script": f.stem, "keyword_hits": n,
                                    "contexts": " || ".join(contexts(text, pat, 2))})
    script_rows.sort(key=lambda r: (r["faction"], -r["keyword_hits"], r["script"]))
    with (OUT / "faction_scripts.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["faction", "script", "keyword_hits", "contexts"])
        w.writeheader()
        w.writerows(script_rows)

    # ---------- 6. faction globals ----------
    gv = ROOT / "planescape" / "scripts" / "global_values.csv"
    g_rows = defaultdict(lambda: {"files": set(), "values": set(), "kinds": set()})
    with gv.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            g = row["global"]
            if GLOBAL_PAT.match(g):
                e = g_rows[g]
                e["files"].add(row["file"])
                e["values"].add(row["value"])
                e["kinds"].add(row["kind"])
    with (OUT / "faction_globals.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["global", "files", "values_seen", "kinds"])
        for g in sorted(g_rows):
            e = g_rows[g]
            w.writerow([g, ";".join(sorted(e["files"])), ";".join(sorted(e["values"])),
                        ";".join(sorted(e["kinds"]))])

    # ---------- console summary ----------
    fac_dlg = defaultdict(int)
    for r in mention_rows:
        fac_dlg[r["faction"]] += 1
    fac_cre = {f: len(set(v)) for f, v in cre_hits.items()}
    fac_scr = defaultdict(int)
    for r in script_rows:
        fac_scr[r["faction"]] += 1
    print(f"{'faction':26} {'dlgs':>5} {'crees':>5} {'scripts':>7}")
    for fac in FACTIONS:
        print(f"{fac:26} {fac_dlg.get(fac,0):>5} {fac_cre.get(fac,0):>5} {fac_scr.get(fac,0):>7}")
    print(f"\nwrote {len(mention_rows)} mention rows, {len(cre_rows)} creature rows, "
          f"{len(script_rows)} script rows, {len(g_rows)} globals")


if __name__ == "__main__":
    sys.exit(main())