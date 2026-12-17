"""caster_variants_check.py — stage 6.3 spot check: hidden casters in carry-over families.

  python -I caster_variants_check.py [bg2ee|iwdee]   default bg2ee

porting_triage.md 6.3 open item: "Spot-check carry-over families' representative CREs for hidden
BG2 caster variants." The family rows' abilities column only reflects what the lore/mapping draft
saw; a family row can hide CREs that cast spells even when the representative does not. The BG2/IWD
CRE CSVs carry `known_spells` and `memorized` columns, so the check is data-driven:

  carry-over families = cross_game_families.csv rows with presence == "shared"
  hidden caster       = CRE of the given game whose animation_id is in that set AND
                        known_spells or memorized is non-empty

Output: research/creatures/caster_variants_<game>.csv
  anim_id, sprite, cre, long_name, xp, hp_max, known_spells, memorized, dialog
(known_spells truncated to 80 chars; the CSV is the evidence, not the mapping).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
CRE = {"bg2ee": os.path.join(OUT, "creatures", "baldurs_gate_2", "cre_full.csv"),
       "iwdee": os.path.join(OUT, "creatures", "icewind_dale", "cre_full.csv")}
FAM = os.path.join(OUT, "creatures", "cross_game_families.csv")


def main():
    game = sys.argv[1] if len(sys.argv) > 1 else "bg2ee"
    if game not in CRE:
        sys.exit(f"unknown game {game!r}; expected one of {sorted(CRE)}")
    suffix = {"bg2ee": "bg2", "iwdee": "iwd"}[game]   # matches the round-23 doc filename
    dst = os.path.join(OUT, "creatures", f"caster_variants_{suffix}.csv")
    with open(FAM, newline="", encoding="utf-8") as fh:
        shared = {r["anim_id"].upper(): (r["bg2_sprite"] or r["iwd_sprite"])
                  for r in csv.DictReader(fh) if r["presence"].strip().lower() == "shared"}
    rows, families_hit = [], set()
    with open(CRE[game], newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            anim = (r.get("animation_id") or "").upper()
            if anim not in shared:
                continue
            ks, mem = (r.get("known_spells") or "").strip(), (r.get("memorized") or "").strip()
            if not ks and not mem:
                continue
            families_hit.add(anim)
            rows.append({"anim_id": anim, "sprite": shared[anim], "cre": r["cre"],
                         "long_name": r["long_name"], "xp": r["xp"], "hp_max": r["hp_max"],
                         "known_spells": ks[:80], "memorized": mem[:80],
                         "dialog": r.get("dialog") or ""})
    rows.sort(key=lambda r: (r["anim_id"], -int(r["xp"] or 0)))
    with open(dst, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else
                           ["anim_id", "sprite", "cre", "long_name", "xp", "hp_max",
                            "known_spells", "memorized", "dialog"])
        w.writeheader()
        w.writerows(rows)
    print(f"{game}: shared families: {len(shared)}; families with a hidden caster: "
          f"{len(families_hit)}; caster CREs: {len(rows)} -> {os.path.relpath(dst, OUT)}")
    per = {}
    for r in rows:
        per.setdefault(r["anim_id"], []).append(r)
    for anim, rs in sorted(per.items()):
        top = max(rs, key=lambda r: int(r["xp"] or 0))
        print(f"  {anim} {rs[0]['sprite']}: {len(rs)} caster CREs, top {top['cre']} "
              f"({top['long_name']}, xp {top['xp']})")


if __name__ == "__main__":
    main()