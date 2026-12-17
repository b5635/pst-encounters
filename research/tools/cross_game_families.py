"""Stage-6 Q66: IWD:EE / BG2:EE shared-sprite cross-comparison.

Joins iwdee_families.csv + bg2ee_families.csv on animation id (the technical sprite key; the two
Infinity Engine games share animation codes, so the same anim_id is the same sprite animation).
Produces creatures/cross_game_families.csv: one row per sprite, tagged shared / iwd_only / bg2_only,
with each game's sprite name, CRE count, hp and xp ranges. This is the "work on IWD first where both
have the creature, then compare" collapse (PLAN.md) — a single porting vocabulary for stage 6.4.
Note: a few anim ids clash in meaning across games (PLAN.md: 0x2000/0xD300/0xD400/0xE000); those are
flagged by sprite_name_match=no where the two games name the same anim_id differently.
"""
import csv, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # research/
CRE = os.path.join(ROOT, "creatures")

def load(name):
    with open(os.path.join(CRE, name), encoding="utf-8") as f:
        return {r["anim_id"]: r for r in csv.DictReader(f)}

iwd = load("iwdee_families.csv")
bg2 = load("bg2ee_families.csv")
shared = sorted(set(iwd) & set(bg2))
iwd_only = sorted(set(iwd) - set(bg2))
bg2_only = sorted(set(bg2) - set(iwd))

out = os.path.join(CRE, "cross_game_families.csv")
cols = ["presence", "anim_id", "iwd_sprite", "iwd_cre_count", "iwd_hp_range", "iwd_xp_range",
        "bg2_sprite", "bg2_cre_count", "bg2_hp_range", "bg2_xp_range", "sprite_name_match"]
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for a in shared:
        i, b = iwd[a], bg2[a]
        w.writerow(["shared", a, i["sprite"], i["cre_count"], i["hp_range"], i["xp_range"],
                    b["sprite"], b["cre_count"], b["hp_range"], b["xp_range"],
                    "yes" if i["sprite"] == b["sprite"] else "no"])
    for a in iwd_only:
        i = iwd[a]
        w.writerow(["iwd_only", a, i["sprite"], i["cre_count"], i["hp_range"], i["xp_range"],
                    "", "", "", "", ""])
    for a in bg2_only:
        b = bg2[a]
        w.writerow(["bg2_only", a, "", "", "", "",
                    b["sprite"], b["cre_count"], b["hp_range"], b["xp_range"], ""])

print(f"shared={len(shared)}  iwd_only={len(iwd_only)}  bg2_only={len(bg2_only)}  -> {os.path.relpath(out, ROOT)}")
print("\nSHARED sprites (anim_id: IWD name(count) | BG2 name(count)):")
for a in shared:
    i, b = iwd[a], bg2[a]
    flag = "" if i["sprite"] == b["sprite"] else "   <-- NAME DIFFERS"
    print(f"  {a}: IWD {i['sprite']} ({i['cre_count']}) | BG2 {b['sprite']} ({b['cre_count']}){flag}")
mismatch = [a for a in shared if iwd[a]["sprite"] != bg2[a]["sprite"]]
print(f"\nname mismatches among shared: {len(mismatch)}")