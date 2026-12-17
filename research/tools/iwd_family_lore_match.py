"""Stage 6.4 (IWD pass) support: match each IWD keep-pool sprite family to a creature_lore_database
record, so the family report can cite image-verified abilities instead of guessing.

For every family in iwdee_families.csv, fuzzy-match (token overlap >= 0.40) against the 59 lore-DB
records. Emit:
  - creatures/iwd_family_64_draft.csv  (structured: family stats + lore match + abilities + cite)
  - a coverage summary (how many families have mm lore support vs need a lore lookup first)
The ability->PST-spell mapping and "sprite could also play" reuse stay judgment (flagged), per the
Q65 scope finding; this tool only assembles the cited-ability head start + sizes the lore gap.
"""
import csv, json, os, re
from collections import defaultdict

CRE = r"D:\pst-encounters\research\creatures"
DB = r"D:\pst-encounters\research\dnd\creature_lore_database.json"

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).split()

# load lore records, indexed by normalized name
recs = json.load(open(DB, encoding="utf-8"))
lore = []
for r in recs:
    nm = r.get("name") or r.get("creature") or ""
    lore.append({"name": nm, "tokens": set(norm(nm)), "rec": r})

fams = list(csv.DictReader(open(os.path.join(CRE, "iwdee_families.csv"), encoding="utf-8")))
print(f"IWD families: {len(fams)}   lore records: {len(lore)}")

THRESH = 0.40
matched, unmatched = [], []
out_rows = []
for f in fams:
    ftoks = set(norm(f["sprite"]))
    best, best_score = None, 0.0
    for L in lore:
        if not ftoks or not L["tokens"]:
            continue
        inter = ftoks & L["tokens"]
        score = len(inter) / len(ftoks | L["tokens"])
        if score > best_score:
            best, best_score = L, score
    hit = best if best_score >= THRESH else None
    r = hit["rec"] if hit else None
    st = (r or {}).get("stats") or {}
    abilities = "; ".join(x for x in (st.get("special_attacks"), st.get("special_defenses")) if x and x != "See below")
    cite = f"{r.get('source_book') or r.get('book') or 'mm'} pdf p{r.get('pdf_page')}" if r else ""
    out_rows.append({
        "anim_id": f["anim_id"], "sprite": f["sprite"], "cre_count": f["cre_count"],
        "hp_range": f["hp_range"], "xp_range": f["xp_range"], "ac_range": f["ac_range"],
        "races": f["races"], "sounds": f["sound_ids_name"],
        "lore_match": hit["name"] if hit else "", "lore_score": round(best_score, 2),
        "abilities": abilities, "cite": cite,
        "status": "lore-backed" if hit else "NEEDS LORE LOOKUP",
    })
    (matched if hit else unmatched).append(f["sprite"])

out = os.path.join(CRE, "iwd_family_64_draft.csv")
with open(out, "w", newline="", encoding="utf-8") as fp:
    w = csv.DictWriter(fp, fieldnames=list(out_rows[0].keys()))
    w.writeheader()
    w.writerows(out_rows)

print(f"\nlore-backed families: {len(matched)}/{len(fams)}  -> {os.path.relpath(out, os.path.dirname(CRE))}")
print(f"NEED a lore lookup first: {len(unmatched)}/{len(fams)}")
print("\nLORE-BACKED (family -> lore record, score):")
for row in out_rows:
    if row["status"] == "lore-backed":
        print(f"  {row['sprite']:24} -> {row['lore_match']:22} ({row['lore_score']})  [{row['cite']}]")
print("\nNEEDS LORE (no mm lore-DB record):")
print("  " + ", ".join(sorted(unmatched)))