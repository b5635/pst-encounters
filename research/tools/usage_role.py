"""6.2 interim usage/role inference from the family rows (stage 6.2).

  python -I usage_role.py            both games -> creatures/usage_role_draft.csv + summary

The full 6.2 usage index (areas, scripts, group make-up) needs an IWD/BG2 area index; no
V8/V9 ARE parser exists yet (are.py is PST:EE V1.0-only - see are.py header). Stage 6.2
sanctions the interim: "role can be inferred from levels/hp/xp in the family rows
(high xp + high hp = boss; low = trash)". This script applies that inference and labels
the result INFERRED (curation heuristic, not a game fact).

Rules (heuristic, INFERRED) - xp tiers only; dialog presence is a separate
has_dialog_cres column merged from s63_curation.csv (a single dialog CRE does not make
a whole combat family a story family):
  xp_max >= 8000     -> boss/elite
  xp_max >= 1000     -> combatant
  else               -> trash/ambient
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SRC = [("iwdee", os.path.join(OUT, "creatures", "iwdee_families.csv")),
       ("bg2ee", os.path.join(OUT, "creatures", "bg2ee_families.csv"))]
DST = os.path.join(OUT, "creatures", "usage_role_draft.csv")


def span(field):
    """'min-max' -> (min, max); missing/blank -> (None, None)."""
    if not field or "-" not in field:
        return None, None
    lo, _, hi = field.partition("-")
    try:
        return int(lo), int(hi)
    except ValueError:
        return None, None


def role(xp_max):
    """xp tiers only - dialog presence is a separate column (has_dialog_cres), because a
    single dialog CRE does not make a whole combat family a story family (round-17 fix)."""
    if xp_max is None:
        return "unknown"
    if xp_max >= 8000:
        return "boss/elite"
    if xp_max >= 1000:
        return "combatant"
    return "trash/ambient"


def main():
    # s63_curation.csv carries per-family dialog_cres (the family rows' scripted_cre is 0
    # across the board); merge it on (game, anim_id), case-normalised.
    dialog = {}
    s63 = os.path.join(OUT, "creatures", "s63_curation.csv")
    with open(s63, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            try:
                dialog[(r["game"].lower(), r["anim_id"].lower())] = int(r.get("dialog_cres") or 0)
            except ValueError:
                dialog[(r["game"].lower(), r["anim_id"].lower())] = 0
    rows = []
    for game, path in SRC:
        with open(path, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                xp_lo, xp_hi = span(r.get("xp_range"))
                hp_lo, hp_hi = span(r.get("hp_range"))
                scripted = r.get("scripted_cre") or ""
                try:
                    scripted_n = int(scripted) if scripted else 0
                except ValueError:
                    scripted_n = 0
                dialog_n = dialog.get((game.lower(), (r.get("anim_id") or "").lower()), 0)
                rows.append({
                    "game": game,
                    "anim_id": r.get("anim_id"),
                    "sprite": r.get("sprite"),
                    "cre_count": r.get("cre_count"),
                    "xp_min": xp_lo,
                    "xp_max": xp_hi,
                    "hp_min": hp_lo,
                    "hp_max": hp_hi,
                    "scripted_cre": scripted_n,
                    "dialog_cres_s63": dialog_n,
                    "has_dialog_cres": dialog_n > 0,
                    "role_inferred": role(xp_hi),
                })
    with open(DST, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {os.path.relpath(DST, OUT)}")
    for game in ("iwdee", "bg2ee"):
        counts = {}
        for r in rows:
            if r["game"] == game:
                counts[r["role_inferred"]] = counts.get(r["role_inferred"], 0) + 1
        print(game, dict(sorted(counts.items())))


if __name__ == "__main__":
    main()