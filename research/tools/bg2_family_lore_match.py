"""Stage 6.4 (BG2 pass) support — the BG2 counterpart of iwd_family_lore_match.py, plus a
heterogeneity flag. BG2 keep-pool families are grab-bags more often than IWD's (one sprite can carry
many creature types: Golem Clay spans Clay/Stone/Flesh/Juggernaut/Sand/Brain golems; Tanarri spans
Balor/Nabassu/...; Imp spans mephits/Quasit), so a single best-match lore record can mislead.

For every family in bg2ee_families.csv:
  1. fuzzy-match (token overlap >= 0.40) to a creature_lore_database record (like IWD);
  2. count DISTINCT long_names in the bg2ee keep pool (porting_triage.csv, anim_allowed=yes) for that
     anim_id — a high count flags a grab-bag family that needs per-CRE (not per-family) lore handling.
Output: creatures/bg2_family_64_draft.csv + a coverage/heterogeneity summary.
"""
import csv, json, os, re
from collections import defaultdict

CRE = r"D:\pst-encounters\research\creatures"
DB = r"D:\pst-encounters\research\dnd\creature_lore_database.json"
TRIAGE = os.path.join(CRE, "porting_triage.csv")

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).split()

# --- lore records indexed by normalized name ---
recs = json.load(open(DB, encoding="utf-8"))
lore = [{"name": (r.get("name") or r.get("creature") or ""), "tokens": set(norm(r.get("name") or r.get("creature") or "")), "rec": r} for r in recs]

# --- heterogeneity: distinct long_names per anim_id in the bg2ee keep pool ---
names_by_anim = defaultdict(set)
for r in csv.DictReader(open(TRIAGE, encoding="utf-8")):
    if r["game"] == "bg2ee" and r["anim_allowed"] == "yes":
        names_by_anim[r["animation_id"].upper()].add(r["long_name"])

fams = list(csv.DictReader(open(os.path.join(CRE, "bg2ee_families.csv"), encoding="utf-8")))
print(f"BG2 families: {len(fams)}   lore records: {len(lore)}")

THRESH = 0.40
GRAB_BAG = 5
matched, unmatched = [], []
out_rows = []
for f in fams:
    ftoks = set(norm(f["sprite"]))
    best, best_score = None, 0.0
    for L in lore:
        if not ftoks or not L["tokens"]:
            continue
        score = len(ftoks & L["tokens"]) / len(ftoks | L["tokens"])
        if score > best_score:
            best, best_score = L, score
    hit = best if best_score >= THRESH else None
    r = hit["rec"] if hit else None
    st = (r or {}).get("stats") or {}
    abilities = "; ".join(x for x in (st.get("special_attacks"), st.get("special_defenses")) if x and x != "See below")
    cite = f"mm pdf p{r.get('pdf_page')}" if r else ""
    distinct = len(names_by_anim.get(f["anim_id"].upper(), set()))
    out_rows.append({
        "anim_id": f["anim_id"], "sprite": f["sprite"], "cre_count": f["cre_count"],
        "hp_range": f["hp_range"], "xp_range": f["xp_range"], "ac_range": f["ac_range"],
        "races": f["races"], "sounds": f["sound_ids_name"],
        "lore_match": hit["name"] if hit else "", "lore_score": round(best_score, 2),
        "abilities": abilities, "cite": cite,
        "status": "lore-backed" if hit else "NEEDS LORE LOOKUP",
        "distinct_names": distinct,
        "grab_bag": "GRAB-BAG" if distinct >= GRAB_BAG else "",
    })
    (matched if hit else unmatched).append(f["sprite"])

out = os.path.join(CRE, "bg2_family_64_draft.csv")
with open(out, "w", newline="", encoding="utf-8") as fp:
    w = csv.DictWriter(fp, fieldnames=list(out_rows[0].keys()))
    w.writeheader()
    w.writerows(out_rows)

print(f"\nlore-backed families: {len(matched)}/{len(fams)}  -> {os.path.relpath(out, os.path.dirname(CRE))}")
print(f"NEED a lore lookup first: {len(unmatched)}/{len(fams)}")
grab = [r for r in out_rows if r["grab_bag"]]
print(f"\nGRAB-BAG families (>= {GRAB_BAG} distinct CRE names — need per-CRE lore handling): {len(grab)}")
for r in sorted(grab, key=lambda x: -x["distinct_names"]):
    print(f"  {r['sprite']:22} {r['distinct_names']:3} names  {r['cre_count']:>3} CREs  lore:{r['lore_match'] or '(none)'}")
print("\nLORE-BACKED (family -> lore record, score):")
for r in out_rows:
    if r["status"] == "lore-backed":
        print(f"  {r['sprite']:22} -> {r['lore_match']:22} ({r['lore_score']})  [{r['cite']}]")
print("\nNEEDS LORE (no mm lore-DB record):")
print("  " + ", ".join(sorted(set(unmatched))))