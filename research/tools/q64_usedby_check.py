"""Stage-6 Q64: list where the allowed list's owner-curated "Used by" recognition column disagrees
with the animation-id join that triage actually uses.

allowed_creatures.md's "Used by" column "shows names from the source games and is only there to help
recognise the sprite" (its own note) — it is NOT an authoritative CRE->sprite map. Triage joins on
animation id. Q64: for each allowed sprite, resolve each "Used by" name to its CRE(s) in iwdee/bg2ee
cre_full.csv (matching long_name / short_name / cre resref, case-insensitive), and compare the CRE's
animation id to the sprite's listed animation id(s). Output: creatures/q64_usedby_disagreements.csv
with every used-by name categorised match / disagree / unresolved, so the disagreements can be
reviewed by hand. The animation-id join wins for triage; this list is a data-quality aid only.
Caveat: a handful of anim ids clash in meaning across games (PLAN.md: 0x2000/0xD300/0xD400/0xE000);
comparison here is on the animation-id set (game-agnostic) as a first pass.
"""
import csv, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # research/
CRE = os.path.join(ROOT, "creatures")

def norm_anim(a):
    a = (a or "").strip()
    if a[:2].lower() == "0x":
        a = a[2:]
    return a.upper()

def norm_name(n):
    return re.sub(r"\s+", " ", (n or "").strip().lower())

# --- 1. parse allowed_creatures.md table ---
allowed = []
txt = open(os.path.join(CRE, "allowed_creatures.md"), encoding="utf-8").read()
for line in txt.splitlines():
    if not line.startswith("|"):
        continue
    f = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(f) < 6 or f[0] in ("Creature", "---") or set(f[0]) <= {"-"}:
        continue
    creature, bam, anims, height, noanim, usedby = f[0], f[1], f[2], f[3], f[4], f[5]
    anim_ids = set(norm_anim(m) for m in re.findall(r"0x[0-9A-Fa-f]+", anims))
    if not anim_ids:
        continue
    names = [norm_name(x) for x in usedby.split(",") if x.strip()]
    allowed.append({"creature": creature, "anim_ids": anim_ids, "usedby": names})

# --- 2. build name -> {(game, anim_id)} from cre_full.csv (iwdee + bg2ee) ---
name_map = {}
for game, sub in (("iwdee", "icewind_dale"), ("bg2ee", "baldurs_gate_2")):
    p = os.path.join(CRE, sub, "cre_full.csv")
    if not os.path.exists(p):
        continue
    for r in csv.DictReader(open(p, encoding="utf-8")):
        aid = norm_anim(r.get("animation_id"))
        if not aid:
            continue
        for key in (r.get("long_name"), r.get("short_name"), r.get("cre")):
            k = norm_name(key)
            if k:
                name_map.setdefault(k, set()).add((game, aid))

# --- 3. categorise each used-by name ---
rows = []
counts = {"match": 0, "disagree": 0, "unresolved": 0}
for s in allowed:
    for name in s["usedby"]:
        hits = name_map.get(name, set())
        if not hits:
            cat = "unresolved"
            cre_anims = ""
        else:
            cre_anims = ";".join(sorted(f"{g}:{a}" for g, a in hits))
            hit_anims = set(a for _, a in hits)
            cat = "match" if (hit_anims & s["anim_ids"]) else "disagree"
        counts[cat] += 1
        rows.append({"sprite": s["creature"], "sprite_anim_ids": ";".join(sorted(s["anim_ids"])),
                     "used_by_name": name, "category": cat, "cre_anim_ids": cre_anims})

out = os.path.join(CRE, "q64_usedby_disagreements.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["sprite", "sprite_anim_ids", "used_by_name", "category", "cre_anim_ids"])
    w.writeheader()
    w.writerows(rows)

print(f"allowed sprites parsed: {len(allowed)}")
print(f"used-by names checked: {len(rows)}  ->  {counts}")
print(f"-> {os.path.relpath(out, ROOT)}")
print("\nDISAGREEMENTS (used-by CRE whose anim id != the sprite's):")
for r in rows:
    if r["category"] == "disagree":
        print(f"  {r['sprite']} (sprite anim {r['sprite_anim_ids']}): '{r['used_by_name']}' -> {r['cre_anim_ids']}")
unres = [r for r in rows if r["category"] == "unresolved"]
print(f"\nUNRESOLVED used-by names (not found in iwdee/bg2ee cre_full): {len(unres)}")
for r in unres[:25]:
    print(f"  {r['sprite']}: '{r['used_by_name']}'")
if len(unres) > 25:
    print(f"  ... and {len(unres)-25} more")