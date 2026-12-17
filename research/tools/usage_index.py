"""6.2 usage index: per-CRE area usage from the cached ARE dumps (stage 6.2).

  python -I usage_index.py     BG2EE + IWD:EE -> creatures/usage_index_draft.csv + summary

Source: `are.py all <game>` caches one JSON per area under research/.cache/are_<game>/
(round-21 run: 423 BG2EE areas, 173 IWD:EE areas, 0 parse failures - the V1.0 ARE layout
holds for BG2EE and IWD:EE exactly as for PST:EE; the "V8/V9 parser" idea was wrong and is
withdrawn). JSONs whose resref is not in the game's chitin.key resource list are skipped -
the bg2ee cache dir may still hold PST:EE leftovers from before the caches were split.

Columns: game, cre, animation_id, n_areas, n_actors, has_dialog_actor, areas_sample
(areas_sample = first 8 areas by resref, then "..." when truncated).
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from ie import Game

CACHE = os.path.join(OUT, ".cache")
SRC = [("bg2ee", "are_bg2ee"), ("iwdee", "are_iwdee")]
DST = os.path.join(OUT, "creatures", "usage_index_draft.csv")
FIELDS = ["game", "cre", "animation_id", "n_areas", "n_actors", "has_dialog_actor",
          "areas_sample"]


def main():
    rows = []
    for gid, dirname in SRC:
        cdir = os.path.join(CACHE, dirname)
        valid = {n for n, _ in Game(gid).names("are")}
        skipped = 0
        areas_seen = 0
        agg = {}
        for fn in sorted(os.listdir(cdir)):
            if not fn.endswith(".json"):
                continue
            area = fn[:-5]
            if area not in valid:
                skipped += 1
                continue
            areas_seen += 1
            with open(os.path.join(cdir, fn), encoding="utf-8") as fh:
                a = json.load(fh)
            for x in a.get("actors", []):
                cre = x.get("cre")
                if not cre:
                    continue
                e = agg.setdefault(cre, {"anim": x.get("animation_id"), "areas": set(),
                                         "actors": 0, "dialog": False})
                e["areas"].add(area)
                e["actors"] += 1
                if x.get("dialog"):
                    e["dialog"] = True
        for cre, e in sorted(agg.items(), key=lambda kv: (-len(kv[1]["areas"]), kv[0])):
            areas = sorted(e["areas"])
            rows.append({"game": gid, "cre": cre, "animation_id": e["anim"],
                         "n_areas": len(areas), "n_actors": e["actors"],
                         "has_dialog_actor": e["dialog"],
                         "areas_sample": ";".join(areas[:8])
                         + ("..." if len(areas) > 8 else "")})
        print(f"{gid}: {areas_seen} areas used, {skipped} cache files skipped "
              f"(not in chitin.key), {len(agg)} distinct CREs")
    with open(DST, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {os.path.relpath(DST, OUT)}")


if __name__ == "__main__":
    main()