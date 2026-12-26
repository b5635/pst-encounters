# -*- coding: utf-8 -*-
"""Stage-11 fragments: left-alone reasons (from area docs) + tables derived from
encounter_candidates.json (by region, by type, story conflicts, added XP)."""
import csv, json, os, re, io

R = r"D:\pst-encounters\research"
AREAS = os.path.join(R, "planescape", "areas")
TMP = r"C:\Users\maggi\AppData\Local\Temp"

# ---- 1. per-area verdict reasons + do-not-disturb lines from the 11 area docs ----
reasons = {}   # area -> (verdict_reason, dnd_line)
cur = None
for fn in sorted(os.listdir(AREAS)):
    if not fn.endswith(".md"):
        continue
    with io.open(os.path.join(AREAS, fn), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^## (AR[0-9A-Z]+)\b", line)
            if m:
                cur = m.group(1)
                continue
            if cur is None:
                continue
            mv = re.match(r"^\| Verdict \| (.+?) \|", line)
            if mv:
                txt = mv.group(1).strip()
                # "leave_alone — reason" or "Verdict: ..." forms
                reasons.setdefault(cur, [txt, ""])[0] = txt
            md = re.search(r"\*\*Do not disturb\.\*\* (.+?) \*\*Ideas", line)
            if md:
                reasons.setdefault(cur, ["", ""])[1] = md.group(1).strip()

# ---- 2. leave-alone table ----
cands = json.load(io.open(os.path.join(R, "encounters", "encounter_candidates.json"), encoding="utf-8"))
cand_areas = {c["area"] for c in cands}

# verdicts from the coverage fragment
verdict_of = {}
with io.open(os.path.join(TMP, "coverage_table.md"), encoding="utf-8") as f:
    for line in f:
        if line.startswith("| AR"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            verdict_of[cells[0]] = cells[2]

la = []
for area, verdict in sorted(verdict_of.items()):
    if verdict != "leave_alone":
        continue
    vr, dnd = reasons.get(area, ["", ""])
    # strip the "leave_alone" prefix from the reason
    vr = re.sub(r"^leave_alone\s*[—-]\s*", "", vr)
    why = vr if vr else (dnd if dnd else "- (see the area doc's section)")
    la.append((area, why))
lines = ["| Area | Why left alone (from the area doc's own verdict / do-not-disturb) |", "|---|---|"]
for a, w in la:
    w = w.replace("|", "/")
    lines.append(f"| {a} | {w} |")
with io.open(os.path.join(TMP, "left_alone_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print(f"left_alone_table.md: {len(la)} rows")

# ---- 3. by-region + by-type tables from the candidates ----
def region_of(area):
    if area in ("AR0105", "AR0108", "AR0109", "AR0110", "AR2000"):
        return "Under the Hive"
    if area.startswith("AR02"):
        return "Mortuary and Mausoleum"
    if area.startswith("AR3013") or area.startswith("AR05"):
        return "Lower Ward"
    if area.startswith(("AR14", "AR15", "AR16", "AR17", "AR18")):
        return "Catacombs and Nations"
    if area.startswith("AR06") or area.startswith("AR19"):
        return "Clerk's Ward and mazes"
    if area.startswith("AR07") or area.startswith("AR09"):
        return "Curst and Carceri"
    if area.startswith("AR10") or area.startswith("AR11"):
        return "Outlands and Baator"
    if area.startswith("AR13"):
        return "Rubikon"
    if area.startswith("AR12"):
        return "Fortress of Regrets"
    if area.startswith("AR30"):
        return "Small dwellings (across wards)"
    if area.startswith(("AR01", "AR03", "AR04")):
        return "Hive"
    return "other"

by_region = {}
by_type = {}
for c in cands:
    by_region.setdefault(region_of(c["area"]), []).append(c)
    by_type.setdefault(c["type"], []).append(c)

rl = ["| Region | Id | Area | Title | Type | XP |", "|---|---|---|---|---|---|"]
for reg in sorted(by_region):
    for c in by_region[reg]:
        rl.append(f'| {reg} | {c["id"]} | {c["area"]} | {c["title"]} | {c["type"]} | {c["xp"]} |')
with io.open(os.path.join(TMP, "by_region_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(rl) + "\n")
print(f"by_region_table.md: {len(rl)-2} rows; regions: {sorted(by_region)}")

tl = ["| Type | Count | Ids |", "|---|---|---|"]
for t in sorted(by_type):
    tl.append(f'| {t} | {len(by_type[t])} | {", ".join(c["id"] for c in by_type[t])} |')
with io.open(os.path.join(TMP, "by_type_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(tl) + "\n")
print(f"by_type_table.md: {len(tl)-2} rows; types: {sorted(by_type)}")

# ---- 4. story-conflict table from the candidates ----
cl = ["| Encounter | Area | Protected scenes nearby (do_not_touch) | What the encounter does about it |",
      "|---|---|---|---|"]
for c in cands:
    risks = c["risks"]
    prot = risks.split(" | placement:")[0]
    # mitigation = the non-risk part of the record: noncombat/dialogue/dependencies summary
    mit = []
    if c.get("noncombat"):
        mit.append("noncombat path: " + c["noncombat"])
    if c.get("dialogue"):
        mit.append("talk path: " + c["dialogue"])
    if c.get("respawn") and c["respawn"] != "never (one-shot)":
        mit.append("respawn: " + c["respawn"])
    mit_s = "; ".join(mit) if mit else "one-shot; placement held off protected cells (search-map check pending, Q55)"
    cl.append(f'| {c["id"]} | {c["area"]} | {prot} | {mit_s} |')
with io.open(os.path.join(TMP, "conflict_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(cl) + "\n")
print(f"conflict_table.md: {len(cl)-2} rows")

# ---- 5. added-XP table for the balance doc ----
xl = ["| Encounter | Area | XP added | Method |", "|---|---|---|---|"]
for c in cands:
    xl.append(f'| {c["id"]} | {c["area"]} | {c["xp"]} | {c["difficulty"].split(";")[-1].strip()} |')
with io.open(os.path.join(TMP, "xp_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(xl) + "\n")
total = 0
for c in cands:
    m = re.match(r"^(\d+)", c["xp"] or "")
    if m:
        total += int(m.group(1))
print(f"xp_table.md: {len(xl)-2} rows; exact-PST-XP subtotal: {total}")