"""Stage 6.3 second pass (programmatic first pass): curate the keep pool for the 6.4 family report.

Per family (game + anim_id) in the keep pool (porting_triage anim_allowed=yes):
  - cre_count and exact-duplicate stat groups (redundant CREs to collapse);
  - dialog-creature count (story/town candidate signal — heuristic, not definitive);
  - a default representative CRE (highest xp — adjustable by judgment);
  - any humanoid_second_pass flags.
Also lists the 24 humanoid_second_pass flags for case-by-case categorisation.
Output: creatures/s63_curation.csv. Judgment-heavy parts (true townsfolk/cutscene, representative
choice) are flagged for review, not auto-decided.
"""
import csv, os
from collections import defaultdict

CRE = r"D:\pst-encounters\research\creatures"

tri = list(csv.DictReader(open(os.path.join(CRE, "porting_triage.csv"), encoding="utf-8")))
keep = [r for r in tri if r["anim_allowed"] == "yes"]

def loadcre(game_sub):
    return {r["cre"]: r for r in csv.DictReader(open(os.path.join(CRE, game_sub, "cre_full.csv"), encoding="utf-8"))}
DB = {"iwdee": loadcre("icewind_dale"), "bg2ee": loadcre("baldurs_gate_2")}

def statkey(r):
    return tuple(r.get(k, "") for k in ("hp_max", "xp", "ac_natural", "str", "int", "wis", "dex", "con", "cha"))

# group keep CREs by (game, anim_id)
fam = defaultdict(list)
for r in keep:
    fam[(r["game"], r["animation_id"])].append(r)

rows = []
dup_total = 0
for (game, anim), crelist in sorted(fam.items()):
    db = DB[game]
    full = [db.get(c["cre"]) for c in crelist]
    full = [f for f in full if f]
    # exact-duplicate stat groups
    groups = defaultdict(list)
    for f in full:
        groups[statkey(f)].append(f["cre"])
    dup_groups = {k: v for k, v in groups.items() if len(v) > 1}
    dup_extra = sum(len(v) - 1 for v in dup_groups.values())   # redundant CREs beyond the first
    dup_total += dup_extra
    # dialog-creature count
    dlg = sum(1 for f in full if (f.get("dialog") or "").strip() not in ("", "NONE"))
    # default representative = highest xp
    rep = max(full, key=lambda f: int(f.get("xp") or 0)) if full else None
    flags = [c["cre"] for c in crelist if c["flag"].strip()]
    rows.append({
        "game": game, "anim_id": anim, "cre_count": len(crelist),
        "dup_stat_groups": len(dup_groups), "redundant_cres": dup_extra,
        "dialog_cres": dlg, "representative_cre": rep["cre"] if rep else "",
        "representative_name": rep["long_name"] if rep else "",
        "humanoid_flags": ";".join(flags),
    })

out = os.path.join(CRE, "s63_curation.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"keep-pool families: {len(rows)}  -> {os.path.relpath(out, os.path.dirname(CRE))}")
print(f"total redundant CREs (exact duplicate stat blocks beyond first): {dup_total}")
print(f"families with duplicates: {sum(1 for r in rows if r['dup_stat_groups'])}")
print(f"families with dialog creatures: {sum(1 for r in rows if r['dialog_cres'])}")

print("\n=== top families by redundant (duplicate) CREs ===")
for r in sorted(rows, key=lambda x: -x["redundant_cres"])[:12]:
    if r["redundant_cres"]:
        print(f"  [{r['game']}] {r['anim_id']} {r['cre_count']} CREs, {r['redundant_cres']} redundant, rep={r['representative_cre']} '{r['representative_name']}'")

print("\n=== the 24 humanoid_second_pass flags (need categorisation) ===")
for r in tri:
    if r["flag"] == "humanoid_second_pass":
        print(f"  [{r['game']}] {r['cre']:10} '{r['long_name']}' anim={r['animation_id']}")