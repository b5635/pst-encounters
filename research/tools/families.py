"""families.py — stage 5/6.4 seed: group the anim-allowed keep pool by sprite family.

Stage 5.4/6.4 wants a family report for what survives triage: stats, abilities with their PST
spell or "dropped", AI, sprite, sounds — plus which other creatures the sprite could play. This
tool produces the family skeleton: one row per (game, animation_id) in the keep pool, with the
allowed-sprite name, the CREs that use it, and a stats range pulled from cre_full.csv.

Usage: python -I research/tools/families.py [iwdee|bg2ee|all]
Output: research/creatures/<game>_families.csv
"""
import csv
import os
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED = os.path.join(ROOT, "creatures", "allowed_creatures.md")
RE_ANIM = re.compile(r"(bg2ee|iwdee)\s+(0x[0-9A-Fa-f]+)")


def parse_allowed():
    """game -> anim_id_upper -> (creature name, BAM prefix)."""
    allowed = defaultdict(dict)
    with open(ALLOWED, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 6 or cells[0] in ("Creature", "---"):
                continue
            name, bam, anim_cell = cells[0], cells[1], cells[2]
            for game, aid in RE_ANIM.findall(anim_cell):
                allowed[game].setdefault(aid.upper(), (name, bam))
    return allowed


def load_sounds():
    """(game, anim_id_upper) -> (ids_name, sounds_in_ini) from the animation sound DB."""
    snd = {}
    p = os.path.join(ROOT, "creatures", "animation_sound_database", "animation_seed.csv")
    if os.path.isfile(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            key = (r.get("game"), (r.get("animation_id") or "").strip().upper())
            snd[key] = (r.get("ids_name") or "", r.get("sounds_in_ini") or "")
    return snd


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    games = ["iwdee", "bg2ee"] if which == "all" else [which]
    allowed = parse_allowed()
    sounds = load_sounds()

    for game in games:
        sub = "icewind_dale" if game == "iwdee" else "baldurs_gate_2"
        cre_rows = list(csv.DictReader(open(os.path.join(
            ROOT, "creatures", sub, "cre_full.csv"), encoding="utf-8")))
        # group allowed CREs by animation_id
        fam = defaultdict(list)
        for r in cre_rows:
            aid = (r.get("animation_id") or "").strip().upper()
            if aid in allowed[game]:
                fam[aid].append(r)

        out_rows = []
        for aid in sorted(fam, key=lambda a: -len(fam[a])):
            members = fam[aid]
            sname, bam = allowed[game][aid]
            hps = [int(r["hp_max"]) for r in members if (r.get("hp_max") or "").strip().isdigit()]
            xps = [int(r["xp"]) for r in members if (r.get("xp") or "").strip().isdigit()]
            acs = [float(r["ac_natural"]) for r in members
                   if (r.get("ac_natural") or "").strip().replace(".", "", 1).isdigit()]
            races = sorted({(r.get("race") or "").strip() for r in members if r.get("race")})
            # abilities: aggregate known_spells across the family (dedup)
            spells = set()
            for r in members:
                for s in re.split(r"[;,]", r.get("known_spells") or ""):
                    s = s.strip()
                    if s:
                        spells.add(s)
            # AI: does any member carry a script?
            scripted = sum(1 for r in members
                           if (r.get("scripts") or "").strip().upper() not in ("", "NONE"))
            ids_name, n_sounds = sounds.get((game, aid), ("", ""))
            out_rows.append([
                game, aid, sname, bam, len(members),
                "; ".join("%s(%s)" % (r.get("cre"), (r.get("long_name") or "")[:20])
                          for r in members[:12]) + ("…" if len(members) > 12 else ""),
                "%d-%d" % (min(hps), max(hps)) if hps else "",
                "%d-%d" % (min(xps), max(xps)) if xps else "",
                ("%.0f-%.0f" % (min(acs), max(acs))) if acs else "",
                ",".join(races),
                "; ".join(sorted(spells)[:10]) + ("…" if len(spells) > 10 else ""),
                "%d/%d" % (scripted, len(members)),
                ids_name, n_sounds,
            ])

        path = os.path.join(ROOT, "creatures", "%s_families.csv" % game)
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["game", "anim_id", "sprite", "bam", "cre_count", "cre_list",
                        "hp_range", "xp_range", "ac_range", "races",
                        "abilities_known_spells", "scripted_cre", "sound_ids_name",
                        "sounds_in_ini"])
            w.writerows(out_rows)
        print("%s: %d sprite families, %d keep-pool CREs -> %s"
              % (game, len(out_rows), sum(r[4] for r in out_rows), path))
        # biggest families
        for r in out_rows[:8]:
            print("   %-10s %-22s %3d CREs (hp %s, xp %s, spells %d, sounds %s)"
                  % (r[1], r[2][:22], r[4], r[6], r[7],
                     len([s for s in r[10].split("; ") if s]), r[13] or "-"))


if __name__ == "__main__":
    main()