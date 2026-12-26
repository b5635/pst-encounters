# -*- coding: utf-8 -*-
"""Generate stage 9-12 data deliverables for the PST encounters project.
Reads ONLY: research/creatures/*.csv, research/creatures/{bg2,iwd}/cre_full.csv,
research/planescape/areas/*.md, research/creatures/planescape/cre_full.csv (read-only).
Writes: research/creature_porting/porting_feasibility.json,
        research/encounters/encounter_candidates.json,
        temp fragments for comparison.md and area_encounter_coverage.md.
No numbers are typed by hand: every count/range/xp comes from the source files.
"""
import csv, json, re, os, sys

R = r"D:\pst-encounters\research"
CRE = os.path.join(R, "creatures")
AREAS = os.path.join(R, "planescape", "areas")
TMP = r"C:\Users\maggi\AppData\Local\Temp"

def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

xf = rd(os.path.join(CRE, "cross_game_families.csv"))
iwdf = {r["anim_id"].upper(): r for r in rd(os.path.join(CRE, "iwdee_families.csv"))}
bg2f = {r["anim_id"].upper(): r for r in rd(os.path.join(CRE, "bg2ee_families.csv"))}
iwdd = {r["anim_id"].upper(): r for r in rd(os.path.join(CRE, "iwd_family_64_draft.csv"))}
bg2d = {r["anim_id"].upper(): r for r in rd(os.path.join(CRE, "bg2_family_64_draft.csv"))}
pst_cre = {}
pst_by_body = {}
with open(os.path.join(CRE, "planescape", "cre_full.csv"), newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        res = (row.get("cre") or "").upper()
        if res:
            pst_cre[res] = row
            body = (row.get("animation_id") or "").strip()
            pst_by_body.setdefault(body, []).append(res)

# ---------- helpers ----------
def fam_id(sprite):
    return "fam-" + re.sub(r"[^a-z0-9]+", "-", sprite.lower()).strip("-")

# named uniques / spirit variants to exclude from representative picks
# (family_report.md owner queue: Guenhwyvar/Faldorn/Fell Cat unique bodies;
#  Iced Bones + Icasaracht's Soul Gem + Panther Spirit are named/special CREs)
REP_BLOCK = ["Guenhwyvar", "Faldorn", "Fell Cat", "Iced Bones", "Panther Spirit",
             "Soul Ge", "Temple Guardian", "Boneguard", "Bladed Skeleton", "Serrated Skeleton"]

def first_cre(row, keyword=None):
    """Representative CRE: prefer keyword match, skip named uniques/spirits."""
    if not row or not row.get("cre_list"):
        return None
    entries = []
    for e in row["cre_list"].split(";"):
        e = e.strip()
        if not e:
            continue
        res, _, name = e.partition("(")
        entries.append((res.strip(), name.strip()))
    ok = [(r, n) for r, n in entries if not any(b.lower() in n.lower() for b in REP_BLOCK)]
    if not ok:
        ok = entries
    if keyword:
        kw = [rn for rn in ok if keyword.lower() in rn[1].lower()]
        if kw:
            return kw[0][0]
    return ok[0][0]

def rng_max(s):
    if not s or "-" not in s:
        return None
    try:
        return int(s.split("-")[1])
    except ValueError:
        return None

def rng_min(s):
    if not s or "-" not in s:
        return None
    try:
        return int(s.split("-")[0])
    except ValueError:
        return None

# ---------- grading dictionaries (judgements; evidence cited in the output) ----------
PST_PRESENCE = {
    "skeleton warrior": "PST has its own skeletons: worker 0xF03C (DN_SKEL*), priest 0xF03B (HARGRI), giant-armoured 0xF03A (SKELG, ROYALGD)",
    "skeleton monster": "PST has its own skeletons: worker 0xF03C (DN_SKEL*), priest 0xF03B (HARGRI), giant-armoured 0xF03A (SKELG, ROYALGD)",
    "skeleton fiend": "PST has its own skeletons: worker 0xF03C (DN_SKEL*), priest 0xF03B (HARGRI), giant-armoured 0xF03A (SKELG, ROYALGD)",
    "shadow large": "PST has shadows: 0xF039 (SHADOW, DSHAD*), Mark II/III 0xF04E/0xF04F (FORTSHAD)",
    "wight yellow": "none - PST has no wight body (pst_bodies.csv)",
    "troll": "none - PST has no troll body (pst_bodies.csv)",
    "imp": "none - the mod plays mephits on this sprite (hedge-wizard group, modgen.py)",
    "beholder": "none (pst_bodies.csv)",
    "beholder small": "none (pst_bodies.csv)",
    "golem iron": "PST has an iron golem body 0xF101 (COAX, IRONGOLM)",
    "golem clay": "none (pst_bodies.csv)",
    "golem ice": "none (pst_bodies.csv)",
    "golem mini": "none (pst_bodies.csv)",
    "greatcat panther": "none (pst_bodies.csv)",
    "greatcat leopard": "none (pst_bodies.csv)",
    "snake": "none (pst_bodies.csv)",
    "rabbit": "none (pst_bodies.csv)",
    "groundhog": "none (pst_bodies.csv)",
    "boar arctic": "none (pst_bodies.csv)",
    "moose": "none (pst_bodies.csv)",
    "deer": "none (pst_bodies.csv)",
    "pheasant": "none (pst_bodies.csv)",
    "dancing sword": "none (pst_bodies.csv)",
    "wizard eye": "none (pst_bodies.csv)",
    "deva monadic": "partial - TRIAS body 0xF044 (deva<->TRIAS match PARTIALLY VERIFIED, uncaged notes)",
    "deva monadic fallen": "partial - TRIAS body 0xF044; the IWD design flip is game-file evidence",
    "planetar": "none (pst_bodies.csv)",
    "planetar fallen": "none (pst_bodies.csv)",
    "solar": "none (pst_bodies.csv)",
    "efreeti noble": "none (pst_bodies.csv)",
    "water weird": "none (pst_bodies.csv)",
    "otyugh": "none - and the sprite is off the allowed list (owner dropped group 11, 2026-12-18)",
    "demilich": "none (pst_bodies.csv)",
    "burning man": "none - game-file-only owner flag",
    "mist creature": "none - mm Vampiric Mist p254 lore record added 2026-12-17",
    "melissan (special)": "named story NPC - leave behind (s63 curation)",
    "demogorgon (special)": "PST has lower fiends only: abishai 0xF000/0xF05A/0xF05B, cornugon 0xF007, lemuure 0xF028, nupperibo 0xF035, gehreleth 0xF018, glabrezu 0xF01E",
    "slayer (special)": "PST has lower fiends only: abishai 0xF000/0xF05A/0xF05B, cornugon 0xF007, lemuure 0xF028, nupperibo 0xF035, gehreleth 0xF018, glabrezu 0xF01E",
    "raver (special)": "PST has lower fiends only: abishai 0xF000/0xF05A/0xF05B, cornugon 0xF007, lemuure 0xF028, nupperibo 0xF035, gehreleth 0xF018, glabrezu 0xF01E",
    "tanarri": "PST has lower fiends only: abishai 0xF000/0xF05A/0xF05B, cornugon 0xF007, lemuure 0xF028, nupperibo 0xF035, gehreleth 0xF018, glabrezu 0xF01E",
    "fiend red": "PST has lower fiends only: abishai 0xF000/0xF05A/0xF05B, cornugon 0xF007, lemuure 0xF028, nupperibo 0xF035, gehreleth 0xF018, glabrezu 0xF01E",
    "fiend green": "PST has lower fiends only: abishai 0xF000/0xF05A/0xF05B, cornugon 0xF007, lemuure 0xF028, nupperibo 0xF035, gehreleth 0xF018, glabrezu 0xF01E",
    "animated plate bronze": "none - the mod plays animated plate on these sprites (hedge-wizard group, XQPLA*)",
    "animated plate dark": "none - the mod plays animated plate on these sprites (hedge-wizard group, XQPLA*)",
    "animated plate green": "none - the mod plays animated plate on these sprites (hedge-wizard group, XQPLA*)",
}
for s in ["lizard man", "lizard man elite", "lizard king", "orog", "orog elite", "orog chieftain",
          "yuan-ti", "yuan-ti elite", "kuo-toa large", "sahuagin", "sahuagin large",
          "ettin", "minotaur", "cyclops", "harpy", "histachii", "tundra yeti",
          "umber hulk", "umber hulk vodyanoi", "remorhaz",
          "giant fire", "giant frost", "giant verbeeg", "salamander fire", "salamander frost"]:
    PST_PRESENCE[s] = "none - PST has no such body; humanoids would go on PST bodies (PLAN rule 2), monsters port (rule 3)"
for s in ["elemental earth", "elemental fire", "elemental air", "elemental water",
          "elemental earth small", "elemental fire small", "elemental air small", "elemental fire purple"]:
    PST_PRESENCE[s] = "none - PST has no elemental body (pst_bodies.csv)"
for s in ["myconid red", "myconid blue", "shrieker", "shambling mound"]:
    PST_PRESENCE[s] = "none (pst_bodies.csv)"

UNDEAD = ["skeleton warrior", "skeleton monster", "skeleton fiend", "shadow large", "wight yellow", "demilich"]
ELEMENTAL = ["elemental earth", "elemental fire", "elemental air", "elemental water",
             "elemental earth small", "elemental fire small", "elemental air small",
             "elemental fire purple", "burning man"]
FIEND = ["tanarri", "fiend red", "fiend green", "slayer (special)", "raver (special)", "demogorgon (special)"]
CELESTIAL = ["deva monadic", "deva monadic fallen", "planetar", "planetar fallen", "solar"]
ANIMAL = ["greatcat panther", "greatcat leopard", "rabbit", "groundhog", "boar arctic", "moose",
          "deer", "pheasant", "snake", "beetle copper", "beetle fire", "beetle black", "beetle rhinoceros"]
FUNGUS = ["myconid red", "myconid blue", "shrieker", "shambling mound"]
AQUATIC = ["sahuagin", "sahuagin large", "water weird"]
OTYUGH = ["otyugh"]
CONSTRUCT = ["golem iron", "golem clay", "golem ice", "golem mini", "animated plate bronze",
             "animated plate dark", "animated plate green", "dancing sword", "wizard eye"]
ABERRATION = ["beholder", "beholder small"]
SPECIAL = ["melissan (special)", "demogorgon (special)", "slayer (special)", "raver (special)"]

def lore_fit(sprite):
    if sprite in UNDEAD:
        return "strong"
    if sprite in ELEMENTAL:
        return "planar_visitor"
    if sprite in FIEND or sprite in SPECIAL:
        return "needs_justification"
    if sprite in CELESTIAL:
        return "needs_justification"
    if sprite in ANIMAL:
        return "specific_environments"
    if sprite in FUNGUS:
        return "needs_justification"
    if sprite in AQUATIC:
        return "specific_environments"
    if sprite in OTYUGH:
        return "specific_environments"
    if sprite in CONSTRUCT:
        return "needs_justification"
    if sprite in ABERRATION:
        return "needs_justification"
    return "planar_visitor"

def lore_why(sprite, cite):
    c = f" ({cite})" if cite else ""
    if sprite in UNDEAD:
        return "PST's Mortuary and Catacombs are undead ground (stage-3 area docs); Dead Truce - undead spare Dustmen (factol p.50 via RESEARCH_STATUS stage-7 log)" + c
    if sprite in ELEMENTAL:
        return "elemental-plane natives (mm pp98-106); Sigil has doors to every plane (Planes-of-Law notes via stage-7 log); note: owner left fire elementals out of the hedge-wizard group (modgen.py comment, 2026-12-18)"
    if sprite in FIEND or sprite in SPECIAL:
        return "Abyss/Baator natives (psmc1; mm)" + c + "; owner dropped the Fiend broker group 2026-12-18 - any fiend needs an owner-approved reason"
    if sprite == "melissan (special)":
        return "named story NPC (Melissan) - leave behind, s63 curation"
    if sprite in CELESTIAL:
        return "good-aligned planars (psmc1 p7/p10); rare in Sigil; PST has TRIAS (deva-like, PARTIALLY VERIFIED match, uncaged notes)"
    if sprite in ANIMAL:
        return "wilds/underdark fauna" + c + "; fits Rubikon and outdoor areas; Sigil streets need justification"
    if sprite in FUNGUS:
        return "underdark/forest fungus" + c + "; no Sigil analogue - dungeons/Rubikon only with a reason"
    if sprite in AQUATIC:
        return "aquatic" + c + "; Sigil has no fitting water - needs a portal/spill reason"
    if sprite in OTYUGH:
        return "underdark filth-feeder" + c + "; REJECTED: sprite off the allowed list (owner dropped group 11, 2026-12-18)"
    if sprite in CONSTRUCT:
        return "constructs need a maker - Godsmen forges fit Sigil (Factol's Manifesto notes); wizard eye = planar spy (psmc2 Observer)" + c
    if sprite in ABERRATION:
        return "wilds-only predator (mm p21); weak Sigil fit; signature rays mostly have no PST analogue (bg2_64_mappings_draft.md)"
    return "multiverse mercenary/exile/refugee - fits Sigil's doors-to-every-plane premise (In-the-Cage notes)" + c

SPELL_MAP = {
    "beholder": "Deathbolt/Horror/Antimagic Shell mapped, rays mostly dropped (bg2_64_mappings_draft.md)",
    "beholder small": "Deathbolt/Horror/Antimagic Shell mapped, rays mostly dropped (bg2_64_mappings_draft.md)",
    "imp": "fire mephit breath -> Fiery Rain SPWI313 (family_report.md proof of concept)",
    "beetle black": "Bombardier acid cloud -> Acid Storm SPWI701 (family_report.md proof of concept)",
    "golem iron": "poison gas breath -> Cloudkill SPWI501 (iwd_64_mappings_draft.md)",
    "umber hulk": "confusion gaze -> Confusion SPWI402 (bg2_64_mappings_draft.md carry-over table)",
    "umber hulk vodyanoi": "confusion gaze -> Confusion SPWI402 (umber hulk type; bg2_64_mappings_draft.md)",
    "demilich": "howl -> Power Word, Kill SPWI909 (family_report.md)",
    "shadow large": "strength drain -> Vampiric Touch SPWI309 (iwd_64_mappings_draft.md)",
    "wight yellow": "energy drain -> Vampiric Touch SPWI309, PARTIAL - no exact level-drain in PST (iwd_64_mappings_draft.md)",
    "troll": "chieftain variant -> priest pool e.g. SPPR303 Prayer (iwd_64_mappings_draft.md)",
    "efreeti noble": "caster variant - design choice (iwd_64_mappings_draft.md owner list)",
    "yuan-ti": "caster variant - design choice (iwd_64_mappings_draft.md owner list)",
    "yuan-ti elite": "caster variant - design choice (iwd_64_mappings_draft.md owner list)",
    "marilith": "caster variant - design choice (iwd_64_mappings_draft.md owner list)",
    "deva monadic": "caster mapping in the drafts (psmc stat pass 2026-12-16/17)",
    "deva monadic fallen": "caster mapping in the drafts (psmc stat pass 2026-12-16/17)",
    "planetar": "caster mapping in the drafts (psmc stat pass 2026-12-16/17)",
    "planetar fallen": "caster mapping in the drafts (psmc stat pass 2026-12-16/17)",
    "solar": "caster mapping in the drafts (psmc stat pass 2026-12-16/17)",
}

# 2026-12-17 no-source resolutions (family_report.md) appended to book entries
RESOLVED = {
    "remorhaz": "mm p301 (2026-12-17)",
    "beetle black": "mm p18 Bombardier/Boring columns (2026-12-17)",
    "boar arctic": "mm p241 Boar, Wild (2026-12-17)",
    "rabbit": "mm p241 Rabbit row (2026-12-17)",
    "fiend red": "psmc1 p029 Pit Fiend (2026-12-17)",
    "greatcat panther": "mm Cat, Great Leopard column (2026-12-17)",
    "greatcat leopard": "mm Cat, Great Leopard column (2026-12-17)",
    "golem mini": "mm-clay-golem proxy (2026-12-17)",
    "beetle copper": "mm p18 generic beetle source (2026-12-17)",
    "deva monadic fallen": "psmc1-deva + IWD game-file flip (2026-12-17)",
    "fiend green": "psmc1 p107 Nabassu, CRE-name verified (2026-12-17)",
    "mist creature": "mm Vampiric Mist p254 (2026-12-17)",
}

def book_entry(sprite, anim):
    d = iwdd.get(anim) or bg2d.get(anim)
    cite = d["cite"].strip() if d else ""
    if cite and "pdf" in cite.lower():
        return cite
    if sprite in RESOLVED:
        return RESOLVED[sprite]
    return "- (no cached book cite; disposition in bg2_64_mappings_draft.md/iwd_64_mappings_draft.md)"

def best_version(row):
    """Heuristic (INFERRED): compare max hp, then max xp; story-unique outliers
    (BG2 Sahuagin hp 8100, Golem Clay hp 6000) can dominate - flagged in prose."""
    ihp, bhp = rng_max(row["iwd_hp_range"]), rng_max(row["bg2_hp_range"])
    ixp, bxp = rng_max(row["iwd_xp_range"]), rng_max(row["bg2_xp_range"])
    if ihp is None and bhp is None:
        return "UNKNOWN"
    if ihp is None:
        return "BG2 (IWD absent)"
    if bhp is None:
        return "IWD (BG2 absent)"
    if ihp != bhp:
        return "IWD" if ihp > bhp else "BG2"
    if ixp is None or bxp is None or ixp == bxp:
        return "tie (same max hp/xp)"
    return "IWD" if ixp > bxp else "BG2"

# ---------- 1. porting_feasibility.json ----------
feas = []
for row in xf:
    anim = row["anim_id"].upper()
    sprite = (row["iwd_sprite"] or row["bg2_sprite"]).strip()
    sl = sprite.lower()
    iwd_row, bg2_row = iwdf.get(anim), bg2f.get(anim)
    shared = row["presence"] == "shared"
    if shared and iwd_row:
        best_src = "iwdee:" + (first_cre(iwd_row) or anim)
    elif iwd_row:
        best_src = "iwdee:" + (first_cre(iwd_row) or anim)
    else:
        best_src = "bg2ee:" + (first_cre(bg2_row) or anim)
    grades = ["animation_remap", "cre_conversion"]
    sounds = 0
    for fr in (iwd_row, bg2_row):
        if fr:
            try:
                sounds = max(sounds, int(fr.get("sounds_in_ini") or 0))
            except ValueError:
                pass
    if sounds > 0:
        grades.append("sound_conversion")
    if sl in SPELL_MAP:
        grades.append("spell_mapping")
    cite = ""
    d = iwdd.get(anim) or bg2d.get(anim)
    if d:
        cite = d["cite"].strip()
    lore_cite = cite if ("pdf" in cite.lower()) else RESOLVED.get(sl, "")
    if sl in OTYUGH:
        why = ("sprite NOT on the allowed list - owner dropped the Otyugh group 2026-12-18 "
               "(modgen.py comment); rejected despite the port mechanism working "
               "(port test verified the otyugh sprite in game, Q1 2026-12-17)")
    else:
        why = ("sprite+anim INI+BAMs on the allowed list (allowed_creatures.md); port mechanism per PLAN "
               "fact 2 (PARTIALLY VERIFIED); port test verified 5 sprite types in game incl. clay golem + "
               "yuan-ti x2 (Q1 answered 2026-12-17); family row "
               + ("iwdee_families.csv" if iwd_row else "") + (" + " if iwd_row and bg2_row else "")
               + ("bg2ee_families.csv" if bg2_row else "")
               + (f"; {sounds} sound id(s) in INI" if sounds else "; no sound ids in family rows")
               + (f"; spells: {SPELL_MAP[sl]}" if sl in SPELL_MAP else "; no spell mapping needed or none found (abilities passive/dropped)"))
    missing = ("search-map positions; in-game test of this exact sprite (port test covered goblin/clay "
               "golem/otyugh/yuan-ti only); representative-CRE choice provisional (owner queue: "
               "porting_triage.md round 16)")
    if sl == "otyugh":
        missing += "; REJECTED: sprite off the allowed list (owner, 2026-12-18)"
    if sl in ("melissan (special)",):
        missing += "; named story NPC - leave behind"
    feas.append({
        "family": fam_id(sprite),
        "best_source": best_src,
        "feasibility": grades,
        "feasibility_why": why,
        "lore_fit": lore_fit(sl),
        "lore_why": lore_why(sl, lore_cite),
        "missing": missing,
        "label": "PARTIALLY VERIFIED",
    })

with open(os.path.join(R, "creature_porting", "porting_feasibility.json"), "w", encoding="utf-8") as f:
    json.dump(feas, f, indent=2, ensure_ascii=False)
print(f"porting_feasibility.json: {len(feas)} records")

# ---------- 2. comparison.md master table fragment ----------
lines = ["| Family | Anim | PST | BG2:EE | IWD:EE | Book entry | Best version | Feasibility | Lore fit |",
         "|---|---|---|---|---|---|---|---|---|"]
for row in xf:
    anim = row["anim_id"]
    sprite = (row["iwd_sprite"] or row["bg2_sprite"]).strip()
    sl = sprite.lower()
    pst = PST_PRESENCE.get(sl, "none found in pst_bodies.csv")
    bg2 = "-" if not row["bg2_sprite"] else f'{row["bg2_cre_count"]} CREs, hp {row["bg2_hp_range"]}, xp {row["bg2_xp_range"]}'
    iwd = "-" if not row["iwd_sprite"] else f'{row["iwd_cre_count"]} CREs, hp {row["iwd_hp_range"]}, xp {row["iwd_xp_range"]}'
    entry = book_entry(sl, anim.upper())
    bv = best_version(row)
    feas_row = next(f for f in feas if f["family"] == fam_id(sprite))
    fs = "+".join(feas_row["feasibility"])
    lines.append(f"| {sprite} | `{anim}` | {pst} | {bg2} | {iwd} | {entry} | {bv} | {fs} | {feas_row['lore_fit']} |")
with open(os.path.join(TMP, "comparison_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print(f"comparison_table.md: {len(lines)-2} rows")

# ---------- 3. area_encounter_coverage.md table fragment ----------
PROPOSED = {
    "AR0306B": "ENC-AR0306B-01", "AR0306C": "ENC-AR0306C-01",
    "AR0206": "ENC-AR0206-01",
    "AR1402": "ENC-AR1402-01", "AR1403": "ENC-AR1403-01", "AR1405": "ENC-AR1405-01",
    "AR0705": "ENC-AR0705-01",
    "AR0603": "ENC-AR0603-01", "AR0606": "ENC-AR0606-01", "AR0600": "ENC-AR0600-01",
    "AR0513": "ENC-AR0513-01",
    "AR3013A": "ENC-AR3013A-01", "AR3013B": "ENC-AR3013B-01",
    "AR3013C": "ENC-AR3013C-01", "AR3013D": "ENC-AR3013D-01",
    "AR1301-AR1364": "ENC-AR1301-01 (rotation over all 64 rooms)",
    "AR1700": "ENC-AR1700-01", "AR0108": "ENC-AR0108-01", "AR2000": "ENC-AR2000-01",
    "AR0903": "ENC-AR0903-01",
    "AR3004C": "ENC-AR3004C-01", "AR3011A": "ENC-AR3011A-01",
    "AR3008A": "ENC-AR3008A-01", "AR3007B": "ENC-AR3007B-01",
    "AR0504": "ENC-AR0504-01", "AR0300": "ENC-AR0300-01",
}
doc_files = sorted(os.listdir(AREAS))
rows_out = []
verdict_counts = {}
seen = set()
for fn in doc_files:
    if not fn.endswith(".md"):
        continue
    with open(os.path.join(AREAS, fn), encoding="utf-8") as f:
        for line in f:
            if not line.startswith("| AR"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 7:
                continue
            area, name, _size, are, ini, _live, verdict = cells[0], cells[1], cells[2], cells[3], cells[4], cells[5], cells[6]
            if verdict not in ("add", "add_neutral", "leave_alone", "unsure"):
                continue
            key = area
            if key in seen:
                continue
            seen.add(key)
            verdict_counts[verdict] = verdict_counts.get(verdict, 0) + 1
            prop = PROPOSED.get(area, "-")
            if prop == "-":
                after = "unchanged"
            else:
                after = f"{are} ARE / {ini} INI + proposed"
            rows_out.append((area, name, verdict, f"{are} / {ini}", prop, after))
rows_out.sort(key=lambda r: r[0])
clines = ["| Area | Name | Verdict | Now (ARE actors / INI sections) | Proposed | After |",
          "|---|---|---|---|---|---|"]
for r in rows_out:
    clines.append("| " + " | ".join(r) + " |")
with open(os.path.join(TMP, "coverage_table.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(clines) + "\n")
print(f"coverage_table.md: {len(rows_out)} area rows; verdict counts: {verdict_counts}")

# verify coverage: expand the AR1301-AR1364 range row, compare against area_index.csv
import csv as _csv
with open(os.path.join(AREAS, "area_index.csv"), newline="", encoding="utf-8") as f:
    index_areas = {r["area"] for r in _csv.DictReader(f)}
covered = set()
for r in rows_out:
    a = r[0]
    m = re.fullmatch(r"AR(\d+)-AR(\d+)", a)
    if m:
        lo, hi = int(m.group(1)), int(m.group(2))
        covered.update(f"AR{i}" for i in range(lo, hi + 1))
    else:
        covered.add(a)
missing = index_areas - covered
extra = covered - index_areas
print(f"coverage check: index={len(index_areas)} covered={len(covered)} missing={sorted(missing)} extra={sorted(extra)}")

# ---------- 4. encounter_candidates.json ----------
def pst_xp(resref):
    row = pst_cre.get(resref.upper())
    if not row:
        return None
    for k in ("xp", "experience"):
        if k in row and row[k]:
            return row[k]
    return None

def fam_xp(anim):
    fr = iwdf.get(anim.upper()) or bg2f.get(anim.upper())
    return (fr.get("xp_range") if fr else None) or "?"

KW = {"0XEB20": "Skeleton", "0XEB10": "Skeleton", "0XEB00": "Skeleton",
      "0X7F0A": "Panther"}

def rep(anim, game):
    fr = (iwdf if game == "iwdee" else bg2f).get(anim.upper())
    return first_cre(fr, KW.get(anim.upper())) or anim

SWAPS = []
def pst_ref(resref, body_hint=None):
    """Resolve a PST resref; if missing, fall back to a real CRE on the same body."""
    if resref.upper() in pst_cre:
        return resref.upper()
    if body_hint and pst_by_body.get(body_hint):
        fb = pst_by_body[body_hint][0]
        SWAPS.append((resref, fb, body_hint))
        return fb
    SWAPS.append((resref, None, body_hint))
    return resref.upper()

# creature refs: (ref, count, role)
def C(anim, count, role, game="iwdee"):
    return {"ref": f"{game}:{rep(anim, game)}", "count": count, "role": role,
            "src_anim": anim, "src_xp": fam_xp(anim),
            "note": f"proposed port, source family {anim} (xp {fam_xp(anim)})"}
def P(resref, count, role, body=None):
    r = pst_ref(resref, body)
    return {"ref": f"pstee_clean:{r}", "count": count, "role": role,
            "xp_each": pst_xp(r)}
def B(body, count, role):
    return {"ref": f"pst_body:{body}", "count": count, "role": role, "new_cre": True,
            "note": "new CRE on a PST body (PLAN rule 2)"}

COMMON_PLACEMENT = None
PLACEMENT_REASON = ("placement null: search-map position check pending (stage-11 tooling, map.py comp "
                    "regions); area + trigger-region footprints from the stage-3 area packets")
TB = ("turn-based: SEES pattern (no See action), SetInterrupt(FALSE) before / (TRUE) after each cast, "
      "memorised spells only, no timer between attack spells; verify with research/tools/ingame/casters*.lua + rats.lua")

def enc(id, title, area, creatures, typ, why, now, diff, dialogue=None, noncombat=None,
        respawn="never (one-shot)", loot=None, deps="", risks="", sources="", tb=TB, label="INFERRED"):
    return {
        "id": id, "title": title, "area": area,
        "placement": COMMON_PLACEMENT, "placement_reason": PLACEMENT_REASON,
        "story_state": "none required (check do_not_touch.md Table B before placement)",
        "creatures": creatures, "type": typ,
        "why_here": why, "why_now": now,
        "difficulty": diff,
        "dialogue": dialogue, "noncombat": noncombat,
        "respawn": respawn, "xp": None, "loot": loot,
        "dependencies": deps, "risks": risks,
        "turn_based": tb, "sources": sources,
        "label": label, "decision": "proposed",
    }

cands = [
    enc("ENC-AR0306B-01", "Nest in the walls", "AR0306B",
        [P("RAT2", 4, "frontline", "0xF008"), P("WERERAT", 1, "leader", "0xF048")],
        "territorial",
        "Hive vermin: PST's own cranium rats (RAT*, MANY*, body 0xF008) and wererats (0xF048) already infest AR1600's seven teams of 15 (stage-3 log); the empty maze-adjacent rooms are the same habitat",
        "the rooms sit empty between the Marketplace and the alleys (verdict add)",
        "small: 4 rats (xp each from cre_full lookup) + 1 wererat; method: compare with AR1600 rat teams",
        noncombat="the nest can be smoked out without fighting (talk/throw torch)",
        loot=None,
        deps="PST CREs RAT2, WERERAT (no port needed)",
        risks="do_not_touch Table A: the two containers in AR0306B stay untouched (verify contents first)",
        sources="hive.md verdict table; pst_bodies.csv 0xF008/0xF048; stage-3 log AR1600 wererat teams"),
    enc("ENC-AR0306C-01", "The chaos squat", "AR0306C",
        [B("0xF006", 3, "frontline"), B("0xF05C", 1, "caster")],
        "faction",
        "Xaositects squat in the Hive (VERIFIED lore: In the Cage pp. 100, 113 - cited in modgen.py comments); the mod's Xaositects group already fields these bodies",
        "a squat that moves in while the party is away; the room is empty (verdict add)",
        "small-medium: 3 thugs + 1 townie wizard; method: xp lookup on the PST CREs the mod's group uses",
        dialogue="chaos rhetoric; provoking the squat starts the fight",
        noncombat="leave an offering and the squat leaves you alone",
        loot="graffiti, a chaos mark, small trinkets (stage-11 loot pass)",
        deps="mod's XQX* CREs (Xaositects group) or new CREs on the same PST bodies",
        risks="do_not_touch Table A: the one container in AR0306C stays",
        sources="modgen.py group 5 comment (cage pp.100/113); hive.md verdict table"),
    enc("ENC-AR0206-01", "The wrong body", "AR0206",
        [P("DN_ZOMM1", 2, "frontline", "0xF04C")],
        "rare",
        "the Open Tomb is already open - something got out or was left in; the Mortuary is Dustmen ground where the Dead Truce holds (undead spare Dustmen, factol p.50)",
        "a body logged as interred is not in its niche (verdict add_neutral, 0 actors)",
        "small: 2 zombies (xp from cre_full); method: compare with the AR1500 skeleton plot",
        noncombat="the zombie is a Dustman's failed collection - a talk scene with the mourners possible",
        loot=None,
        deps="PST CRE DN_ZOMM1 (zombie male, body 0xF04C)",
        risks="do_not_touch Table B: the three Trigger Point regions and the container (2 items) stay protected",
        sources="mortuary.md verdict table; do_not_touch.md Table B; factol p.50 via stage-7 log"),
    enc("ENC-AR1402-01", "Crypt custodian", "AR1402",
        [C("0XEB20", 3, "frontline"), P("HARGRI", 1, "caster", "0xF03B")],
        "miniboss",
        "skeleton lore: mm pp315-317 (Skeleton, Warrior/Monster/Fiend); a bone-fiend custodian guarding the Mosaic Crypt fits the Catacombs' dead (stage-3 verdict add)",
        "the crypt was sealed for a reason; the seal is new (verdict add, 0 actors)",
        "medium: 3 skeleton fiends (IWD family xp range) + skeleton priest (HARGRI xp from cre_full); method: family xp_range + PST lookup",
        dialogue=None,
        noncombat=None,
        loot="the crypt's 1 container + 3 items stay (Table A)",
        deps="proposed port: Skeleton Fiend sprite MSKB 0XEB20 (iwdee family); PST skeleton priest HARGRI (0xF03B)",
        risks="do_not_touch Table A: the three detectable trap regions stay detectable; keep enemies off the trap cells or let the traps fight too",
        sources="catacombs_and_nations.md verdict table; do_not_touch.md Table A; iwd_family_64_draft.csv 0XEB20; mm pp315-317"),
    enc("ENC-AR1403-01", "Spike-trap gallery", "AR1403",
        [C("0XEB10", 4, "frontline")],
        "static",
        "the Dismembered Crypt's own spike traps are the encounter's second antagonist (stage-3 doc: the one crypt with spike traps; verdict add)",
        "a grave-robber team never finished the job (verdict add, 0 actors)",
        "medium: 4 skeleton warriors (IWD family xp range); method: family xp_range",
        noncombat=None,
        loot="the crypt's 1 container + 4 items stay (Table A)",
        deps="proposed port: Skeleton Warrior sprite MSKA 0XEB10 (iwdee family)",
        risks="do_not_touch Table A: the spike-trap regions stay; place enemies off trap cells",
        sources="catacombs_and_nations.md verdict table; do_not_touch.md Table A; iwd_family_64_draft.csv 0XEB10"),
    enc("ENC-AR1405-01", "The sealed crypt", "AR1405",
        [C("0XEB00", 5, "frontline")],
        "static",
        "Crypt of the Embraced: a crypt that opens on a variable (stage-3 verdict add_neutral, 0 actors); skeleton family mm pp315-317",
        "the seal breaks when the party carries the right token (stage-11 design: pick the variable)",
        "medium: 5 skeleton monsters (IWD family xp range); method: family xp_range",
        noncombat=None,
        loot=None,
        deps="proposed port: Skeleton Monster sprite MSKT 0XEB00 (iwdee family); a story variable (stage-11 choice)",
        risks="do_not_touch Table B: the 13 Trigger Point regions, the 1 door and the 2 containers (4 items) stay protected",
        sources="catacombs_and_nations.md verdict table; do_not_touch.md Table B; iwd_family_64_draft.csv 0XEB00"),
    enc("ENC-AR0705-01", "The silo", "AR0705",
        [P("CRSTTHG", 3, "frontline", "0xF054")],
        "ambush",
        "Curst is murder-dense: the Curst_Murder ladder (15 murders slides the town toward Carceri, VERIFIED area_states.md); a body in the empty Grain Silo fits the town's own logic (verdict add_neutral, 0 actors)",
        "the silo is where the town hides what it does not want counted",
        "medium: 3 Curst large thugs (0xF054 body; xp from cre_full); method: compare with AR0702's guards",
        noncombat="a frightened witness in the silo can talk instead of fight",
        loot="the stash the thugs guard (stage-11 loot pass)",
        deps="PST CRE CRSTTHG (Curst thug, body 0xF054)",
        risks="do_not_touch Table B: the Pentragram region in AR0705 stays protected",
        sources="curst_and_carceri.md verdict table; area_states.md Curst_Murder ladder; do_not_touch.md Table B"),
    enc("ENC-AR0603-01", "Sensorium vision", "AR0603",
        [],
        "neutral",
        "the Civic Festhall's Public Sensorium plays memories (stage-3 doc; Uncaged notes sensorium victims, Ly'kritch); a vision of a ported creature's home plane teaches the multiverse without a fight",
        "the sensor is active; a memory is offered (verdict add_neutral)",
        "none (scene); method: not applicable",
        dialogue="a sensorium vision scene - no combat",
        noncombat="vision only; the party can refuse the memory",
        deps=None,
        risks="do_not_touch Table B: the sensor and the seat rows stay protected; Respawn_0603 gates the area",
        sources="clerks_ward_and_mazes.md verdict table; do_not_touch.md Table B; uncaged notes via stage-7 log"),
    enc("ENC-AR0606-01", "Cellar below the Brothel", "AR0606",
        [P("SHADOW", 3, "frontline", "0xF039")],
        "static",
        "a daylight-free cellar is the natural home of the shadows the mod already fields (night-gated group 8); PST shadows exist (0xF039, DSHAD*, FORTSHAD)",
        "the cellar lights go out at night (verdict add_neutral)",
        "medium: 3 shadows (xp from cre_full); method: compare with the mod's Shadows group size (3,3)",
        noncombat=None,
        loot=None,
        deps="PST CRE SHADOW (body 0xF039) or the mod's XQSHAD",
        risks="do_not_touch Table B: the 13 Trigger Point regions, the 1 container and 12 items stay protected; night gate only",
        sources="clerks_ward_and_mazes.md verdict table; do_not_touch.md Table B; pst_bodies.csv 0xF039; modgen.py group 8"),
    enc("ENC-AR0600-01", "Mercykiller walk", "AR0600",
        [P("HGUARD", 2, "guard", "0xF057"), P("SCMKRS", 1, "leader", "0xF02B")],
        "patrol",
        "the ward already runs eight-rail patrols and the Call_MK Mercykiller summon (VERIFIED area_states.md); a Harmonium/Mercykiller paper-check is law-with-a-pocket, not a fight",
        "law is tightening in the ward (patrol density VERIFIED in the area doc)",
        "low (talk): 2 harmonium + 1 mercykiller (xp from cre_full); method: compare with existing ward patrols",
        dialogue="papers, please - bribe or talk out, blades only if resisted",
        noncombat="pay the bribe or talk your way through",
        deps="PST CREs HGUARD (harmonium, 0xF057), SCMKRS (mercykiller, 0xF02B)",
        risks="do_not_touch Table B: named merchants, gith, guards, slaves, Bedai, the rails and the rush-crowd gates stay protected; place on a free rail",
        sources="clerks_ward_and_mazes.md verdict table; area_states.md Call_MK; do_not_touch.md Table B; pst_bodies.csv"),
    enc("ENC-AR0513-01", "The forge test", "AR0513",
        [B("0xF01F", 1, "support"),
         {"ref": "pst_encounters:XQPLAB", "count": 1, "role": "frontline",
          "note": "already built by the mod's hedge-wizard group (animated plate on the 0XE240 sprite family)"}],
        "rare",
        "Godsmen work the Great Foundry (Factol's Manifesto notes); a smith's failed experiment - one animated object that walks - fits the empty cannon room (verdict add)",
        "the room is empty; the test already happened (verdict add, 0 actors)",
        "small: 1 animated plate (the mod's XQPLAB) + 1 godsman; method: the mod's group already fields XQPLAB",
        dialogue="the smith apologises for the experiment; it is not hostile, it is lost",
        noncombat="the object can be redirected instead of destroyed",
        deps="mod's XQPLAB (animated plate, hedge-wizard group); Godsman body 0xF01F",
        risks="do_not_touch Table A: the single container stays; NOTE the owner dropped the Foundry golem group 2026-12-18 - this idea uses animated plate (already in the mod), not golems",
        sources="lower_ward.md verdict table; do_not_touch.md Table A; modgen.py group 3; factol notes via stage-7 log"),
    enc("ENC-AR3013A-01", "Bookshelf room - hidden compartment", "AR3013A",
        [P("BATHUG02", 2, "frontline", "0xF006")],
        "territorial",
        "the four empty Foundry bookshelf rooms (verdict add) are loot-cache rooms by shape (do_not_touch Table A: five containers each); two thugs hoarding a shelf is the room's own logic",
        "the rooms sit empty; someone found them first",
        "small: 2 hive thugs (xp from cre_full); method: compare with AR0108 thug clusters",
        noncombat=None,
        loot="the five containers stay protected; the thugs' own hoard is the loot",
        deps="PST CRE BATHUG02 (hive thug, body 0xF006)",
        risks="do_not_touch Table A: the five containers per room stay (verify contents first)",
        sources="lower_ward.md verdict table; do_not_touch.md Table A"),
    enc("ENC-AR3013B-01", "Bookshelf room - the nest", "AR3013B",
        [P("RAT2", 5, "frontline", "0xF008")],
        "territorial",
        "a rat nest in the shelf block pockets (the room's shape, Table A); Hive vermin habitat as in AR0306B",
        "the room is empty; the nest is not",
        "small: 5 rats (xp from cre_full)",
        noncombat="fire smoke clears the nest without a fight",
        deps="PST CRE RAT2",
        risks="do_not_touch Table A: the five containers stay",
        sources="lower_ward.md verdict table; do_not_touch.md Table A"),
    enc("ENC-AR3013C-01", "Bookshelf room - the ledger", "AR3013C",
        [],
        "neutral",
        "a godsman foreman's ledger hiding in the shelves - a talk/discovery scene, no creatures (the rooms are empty by construction)",
        "someone hid a ledger before the foundry closed its wing",
        "none (scene)",
        dialogue="a hiding godsman will talk before he fights",
        noncombat="hand the ledger over and the foreman owes you",
        deps=None,
        risks="do_not_touch Table A: the five containers stay",
        sources="lower_ward.md verdict table; do_not_touch.md Table A"),
    enc("ENC-AR3013D-01", "Bookshelf room - the stray", "AR3013D",
        [C("0X7F0A", 1, "frontline", "bg2ee")],
        "rare",
        "a greatcat stray that followed a portal into the foundry (BG2 Greatcat Panther family, passive animal per bg2_64_mappings_draft.md; the unique bodies Guenhwyvar/Faldorn/Fell Cat stay behind - family_report.md owner queue)",
        "the room is empty; the stray is not",
        "low: 1 panther (BG2 family xp range); method: family xp_range",
        noncombat="feed the stray and it leaves; it is not a man-eater by default (stage-11 check)",
        deps="proposed port: Greatcat Panther sprite MGCP 0X7F0A",
        risks="do_not_touch Table A: the five containers stay",
        sources="lower_ward.md verdict table; do_not_touch.md Table A; bg2_family_64_draft.csv 0X7F0A; family_report.md"),
    enc("ENC-AR1301-01", "Rubikon stray rotation", "AR1301",
        [B("0xF02D", 1, "frontline")],
        "rare",
        "the 64 maze rooms AR1301-AR1364 are empty in the clean game (verdict add_neutral, 3 layouts, shared script AR1300 - rubikon.md); the stage-3 verdict itself suggests one stray per room: a lost modron (PST modron body 0xF02D, drones 0xF010-12; Planes-of-Law modron hierarchy/Great March, Nordom absent per stage-7 log)",
        "the maze is a machine; occasionally a part goes missing (stage-11 design: rotate 2-3 strays, leave most rooms silent - PLAN ground rule 8)",
        "low: 1 modron or 1 stray per room (xp from cre_full for the PST body; method: one rotation, not 64 fights)",
        noncombat="most rooms stay silent; the stray can be talked to (modron logic)",
        deps="PST modron body 0xF02D / drone bodies; the shared AR1300 script (stage-3: 3 WEDs, 5 BCS, 27 ITM)",
        risks="the four special rooms are leave_alone (rubikon.md: AR13EN engineering room MODENG+MODMAZ, AR13FD Nordom, AR13FY MODMDO+Exit4 region, AR13WZ CBOSS+6 CHIGH); Q47 (which of the 64 rooms the cube quest paths through - all walkable candidates, the AR1300 script has no room list) and Q48 (MODMDO's 'major dome' meaning) open before placement",
        sources="rubikon.md verdict table; area_states.md Q45/Q48; law notes via stage-7 log; pst_bodies.csv 0xF02D/0xF010-12"),
    enc("ENC-AR1700-01", "Ghoul envoy", "AR1700",
        [P("GHOUL2", 1, "leader", "0xF01A")],
        "neutral",
        "the Drowned Nations already hold eight dialog ghouls and a wounded troglodyte (protected, do_not_touch Table B); a ghoul envoy parley extends the ghouls' own politics without spawning near them (Acaste, the ghoul queen, is a named NPC - leave behind, s63 curation)",
        "the ghouls are talking; the party is listened to (verdict add_neutral)",
        "none (talk): 1 ghoul envoy (xp from cre_full)",
        dialogue="ghoul parley - territory, the wounded, the surface world",
        noncombat="talk only; leaving unharmed is the win",
        deps="PST CRE GHOUL2 (ghoul male, 0xF01A); extend via dialogue, not a spawn near the protected eight",
        risks="do_not_touch Table B: the eight dialog ghouls, the wounded troglodyte, 15 containers stay protected - place the envoy at the area's edge",
        sources="catacombs_and_nations.md verdict table; do_not_touch.md Table B; s63 curation (Acaste)"),
    enc("ENC-AR0108-01", "Trash-warren stash", "AR0108",
        [P("BATHUG02", 4, "frontline", "0xF006")],
        "territorial",
        "six thug clusters (CMP1-6) already live in the Trash Warrens (VERIFIED stage-3); one cluster guards a stolen-goods cache - a loot hook with existing bodies",
        "the warrens are crowded; the stash is the one thing worth a fight (verdict add_neutral)",
        "medium: 4 hive thugs (xp from cre_full); method: compare with the existing six clusters",
        noncombat=None,
        loot="the stolen-goods cache (stage-11 loot pass)",
        deps="PST CRE BATHUG02",
        risks="do_not_touch Table B: Anamoli and the collectors, the Southern Trap region and the secret door stay protected",
        sources="under_the_hive.md verdict table + six-cluster note; do_not_touch.md Table B"),
    enc("ENC-AR2000-01", "What followed you through", "AR2000",
        [P("SHADOW", 2, "frontline", "0xF039")],
        "rare",
        "the Undersigil holds script spawns and Sohmien's horse (protected); a single creature that arrived on the party's trail - a night shadow or a lone collector (COLLECT, 0xF005) looking for stock",
        "the party's trail is not the only one in the Undersigil (verdict add_neutral)",
        "low-medium: 2 shadows or 1 collector (xp from cre_full); method: rare one-shot",
        noncombat="the collector can be talked out of collecting the party",
        deps="PST CREs SHADOW (0xF039), COLLECT (0xF005)",
        risks="do_not_touch Table B: the Horse Trigger region, Sohmien, the 5 doors, 14 containers (15 items) stay protected",
        sources="under_the_hive.md verdict table; do_not_touch.md Table B; pst_bodies.csv 0xF005/0xF039"),
    enc("ENC-AR0903-01", "The stranded traveller", "AR0903",
        [B("0xF00A", 1, "support")],
        "neutral",
        "Carceri's loneliness: one villager already here (protected); a stranded planar traveller (Curst townie female body 0xF00A) who does not belong - rumours from the layers (Planes-of-Conflict notes: Othrys..Agathys, via stage-7 log)",
        "the dwelling is small; the traveller is newer than the dirt (verdict add_neutral)",
        "none (talk): 1 townie (xp from cre_full)",
        dialogue="layer rumours; a warning about the guardians",
        noncombat="talk/rumour only",
        deps="PST townie bodies 0xF00A/0xF00B",
        risks="do_not_touch Table B: the villager and the fr0109 door stay protected; the live install's changes matter (stage-3 note)",
        sources="curst_and_carceri.md verdict table; do_not_touch.md Table B; conflict notes via stage-7 log"),
    enc("ENC-AR3004C-01", "Dwelling - the nest", "AR3004C",
        [P("RAT2", 4, "frontline", "0xF008")],
        "territorial",
        "one of the nine empty small-dwelling shells (verdict add_neutral; Q49 open); a rat nest as the smallest story",
        "the shell is empty; the nest is not",
        "small: 4 rats (xp from cre_full)",
        noncombat="smoke the nest out",
        deps="PST CRE RAT2",
        risks="Q49 (empty-dwelling semantics) open; no protected scenes listed for this shell in do_not_touch Table B",
        sources="small_dwellings.md verdict table; RESEARCH_STATUS Q49"),
    enc("ENC-AR3007B-01", "Dwelling - the haunting", "AR3007B",
        [P("DSHAD1", 1, "frontline", "0xF039")],
        "rare",
        "a night-only haunting (shadow, PST 0xF039) in an empty Alley-of-Dangerous-Angles shell; the shadows group is night-gated in the mod already",
        "the shell is empty by day; not by night",
        "low: 1 shadow (xp from cre_full); method: night gate",
        noncombat=None,
        deps="PST CRE DSHAD1 (shadow, 0xF039)",
        risks="Q49 open; night gate only; no protected scenes listed for this shell",
        sources="small_dwellings.md verdict table; modgen.py group 8 (night gate)"),
    enc("ENC-AR3008A-01", "Dwelling - the lodger", "AR3008A",
        [P("BVTIEFM", 1, "support", "0xF055")],
        "neutral",
        "a tiefling on the run lodging in an empty Ragpicker's-Square shell; PST tiefling bodies are VERIFIED in the Buried Village and Lower Ward (LWTIEFM/F, BVTIEFM/F - modgen.py group 14 comment)",
        "the lodger pays for silence (verdict add_neutral)",
        "none (talk): 1 tiefling (xp from cre_full)",
        dialogue="the lodger's news: who is hunting whom in the ward",
        noncombat="talk; sheltering the lodger has consequences (stage-11 design)",
        deps="PST CRE BVTIEFM (tiefling male, 0xF055)",
        risks="Q49 open; no protected scenes listed for this shell",
        sources="small_dwellings.md verdict table; modgen.py group 14 comment; pst_bodies.csv 0xF055"),
    enc("ENC-AR3011A-01", "Dwelling - the hoard", "AR3011A",
        [P("CRSTTHG", 2, "frontline", "0xF054")],
        "territorial",
        "a Curst thug hoard in an empty Curst dwelling shell (verdict add_neutral); Curst bodies 0xF009-0F054",
        "the shell is empty; the hoard is counted twice",
        "small: 2 Curst thugs (xp from cre_full)",
        noncombat=None,
        loot="the hoard (stage-11 loot pass)",
        deps="PST CRE CRSTTHG",
        risks="Q49 open; no protected scenes listed for this shell",
        sources="small_dwellings.md verdict table; curst_and_carceri.md"),
    enc("ENC-AR0504-01", "Bounty board", "AR0504",
        [],
        "neutral",
        "connects to the mod's Bounty hunters group (someone put a price on the Nameless One - modgen.py group 16 comment): a fixer scene in the Lower Ward marketplace",
        "a price is posted while the party shops (verdict add_neutral)",
        "none (talk)",
        dialogue="the fixer describes the hunters - foreshadows the travel-group roll",
        noncombat="talk only",
        deps="the mod's Bounty hunters group (already built)",
        risks="do_not_touch Table B: the seven merchants and the shopper dialog families (help/neuter/angry/clueless) stay protected",
        sources="lower_ward.md verdict table; do_not_touch.md Table B; modgen.py group 16"),
    enc("ENC-AR0300-01", "Marketplace flash-fight", "AR0300",
        [P("BATHUG02", 3, "frontline", "0xF006")],
        "ambush",
        "a Cutthroat-style mugging gone wrong in the crowd - PST thug bodies only, no new sprites (the mod's Cutthroats group fields the same bodies)",
        "the marketplace is crowded; the mugging is opportunistic (verdict add_neutral)",
        "small: 3 hive thugs (xp from cre_full); method: compare with the Cutthroats group (3,4)",
        noncombat="the crowd closes in; the muggers can be talked down",
        deps="PST CRE BATHUG02 or the mod's XQCUT/XQBRAV",
        risks="HIGH: do_not_touch Table B protects the eight merchants, Dabus, the Dustmen presence, Grace/Morte - place on free floor away from stalls; safe distances UNKNOWN until playtested (Q55)",
        sources="hive.md verdict table; do_not_touch.md Table B; modgen.py groups 1-2"),
]

# fill xp totals: numeric where PST CREs are known, ranges where ports are proposed,
# UNKNOWN-with-method for new CREs on PST bodies
for c in cands:
    nums, ranges, news = [], [], []
    for cr in c["creatures"]:
        if cr.get("xp_each") is not None:
            try:
                nums.append(int(cr["xp_each"]) * cr["count"])
                continue
            except ValueError:
                pass
        if cr.get("src_xp") and cr["src_xp"] != "?":
            ranges.append(f'{cr["count"]}x{cr["ref"]} at {cr["src_xp"]} xp/CRE (family range)')
        elif cr.get("new_cre"):
            news.append(f'{cr["count"]}x new CRE on {cr["ref"]} (UNKNOWN; baseline: PST CREs on the same body, set at port time)')
        elif str(cr.get("ref", "")).startswith("pst_encounters:"):
            news.append(f'{cr["count"]}x {cr["ref"]} (XP already defined by the mod\'s existing port; not re-derived here)')
        else:
            news.append(f'{cr["count"]}x {cr["ref"]} (XP UNKNOWN; method: cre_full.csv lookup at port time)')
    parts = []
    if nums:
        parts.append(str(sum(nums)) + " (sum of cre_full.csv xp x count)")
    if ranges:
        parts.append("; ".join(ranges))
    if news:
        parts.append("; ".join(news))
    c["xp"] = " + ".join(parts) if parts else "UNKNOWN (no creatures)"
    c.pop("placement_reason", None)
    c["placement"] = None
    # keep the reason inside risks to stay schema-clean
    c["risks"] = c["risks"] + " | placement: " + PLACEMENT_REASON

with open(os.path.join(R, "encounters", "encounter_candidates.json"), "w", encoding="utf-8") as f:
    json.dump(cands, f, indent=2, ensure_ascii=False)
print(f"encounter_candidates.json: {len(cands)} records")

# ---------- 5. report ----------
print("\n--- PST resref swaps (missing -> fallback on same body) ---")
for s in SWAPS:
    print(f"{s[0]} -> {s[1]} (body {s[2]})")
print("\n--- PST xp lookups ---")
for res in ["RAT2", "WERERAT", "DN_ZOMM1", "HARGRI", "CRSTTHG", "SHADOW", "DSHAD1", "SCMKRS",
            "HGUARD", "BATHUG02", "GHOUL2", "COLLECT", "BVTIEFM"]:
    r = pst_ref(res, {"RAT2": "0xF008", "WERERAT": "0xF048", "DN_ZOMM1": "0xF04C", "HARGRI": "0xF03B",
                      "CRSTTHG": "0xF054", "SHADOW": "0xF039", "DSHAD1": "0xF039", "SCMKRS": "0xF02B",
                      "HGUARD": "0xF057", "BATHUG02": "0xF006", "GHOUL2": "0xF01A",
                      "COLLECT": "0xF005", "BVTIEFM": "0xF055"}.get(res))
    print(f"{res} -> {r}: xp={pst_xp(r)}")
print("\n--- family xp ranges used by candidates ---")
for a in ["0XEB20", "0XEB10", "0XEB00", "0X7F0A"]:
    print(f"{a}: iwd={fam_xp(a) if iwdf.get(a.upper()) else '-'} bg2={fam_xp(a) if bg2f.get(a.upper()) else '-'}")
print("\n--- representative CREs used ---")
for a, g in [("0XEB20", "iwdee"), ("0XEB10", "iwdee"), ("0XEB00", "iwdee"), ("0X7F0A", "bg2ee")]:
    print(f"{a} ({g}): {rep(a, g)}")