"""Stage 3 area research: dump one compact research packet per area, combining
the ARE json cache, spawn_index.csv (INI sections), area_index.csv, script_index.csv
(BCS) and the walkable-region components from map.py.

  python -I research/tools/area_dump.py AR0100 AR0300 ... [GAME]

Writes research/.cache/area_packets/<AREAS>.txt and prints it. Local cache only."""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from ie import Game

ARE_CACHE = os.path.join(ROOT, ".cache", "are")
MAPS = os.path.join(ROOT, ".cache", "maps")
OUT = os.path.join(ROOT, ".cache", "area_packets")
AREAS = os.path.join(ROOT, "planescape", "areas")


def load_rows(name):
    with open(os.path.join(AREAS, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def comp(area, game_sub, ai_row=None, game=None):
    p = os.path.join(MAPS, game_sub, area + "_comp.json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    if game is None:
        return None
    import map as M
    wed = (ai_row or {}).get("wed") or area
    r = M.components(game, area, wed=wed)
    return None if r.get("error") else r


def dump(area, g):
    area = area.upper()
    sub = {"pstee_clean": "planescape", "pstee": "planescape",
           "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}[g.id]
    out = []
    ai = {r["area"]: r for r in load_rows("area_index.csv")}.get(area, {})
    try:
        are = json.load(open(os.path.join(ARE_CACHE, area + ".json"), encoding="utf-8"))
    except FileNotFoundError:
        are = {}
        out.append("=== %s: NO ARE CACHE" % area)
    out.append("=== %s %s" % (area, ai.get("iesdp_name", "?")))
    out.append("files: ARE %s, WED %s, script %s, live=%s"
               % (area, ai.get("wed", "?"), ai.get("area_script") or "-",
                  ai.get("changed_in_live_install") or "no"))
    out.append("size %s; are_actors %s; ini_sections %s (distinct cre %s); regions %s; entrances %s; containers %s; doors %s"
               % (ai.get("size_px"), ai.get("are_actors"), ai.get("ini_creature_sections"),
                  ai.get("ini_distinct_cre"), ai.get("regions"), ai.get("entrances"),
                  ai.get("containers"), ai.get("doors")))
    ent = are.get("entrances") or []
    out.append("exits: " + (", ".join("%s@(%d,%d)" % (e["name"], e["x"], e["y"]) for e in ent) or "-"))
    regs = are.get("regions") or []
    for r in regs:
        out.append("travel region %s -> %s entrance %s flags %s"
                   % (r.get("name"), r.get("destination"), r.get("entrance"),
                      ",".join(r.get("flags") or [])))
    for a in are.get("actors") or []:
        out.append("ARE actor %-14s cre=%-10s (%4d,%4d) anim=%s dlg=%s sched=%s scr=%s%s"
                   % (a["name"], a.get("cre") or "-", a["x"], a["y"], a.get("animation_id"),
                      a.get("dialog") or "-", a.get("schedule"),
                      "/".join(v for v in (a.get("scripts") or {}).values() if v) or "-",
                      (" flags=" + ",".join(a["flags"])) if a.get("flags") else ""))
    for r in load_rows("spawn_index.csv"):
        if r["area"] != area:
            continue
        out.append("INI %-22s trig=%-10s grp=%-12s int=%s cre=%-12s create=%s spec=%s %s dlg=%s ai=%s pts=%s"
                   % (r["section"], r["trigger"], r["group"], r["interval"], r["cre"],
                      r["create_qty"], r["spec_qty"], r["spec_var"] or r["spec"] or "-",
                      r["dialog"] or "-", r["ai"] or "-", r["points"] or "-"))
    scr = ai.get("area_script")
    if scr:
        with open(os.path.join(ROOT, "planescape", "scripts", "script_index.csv"),
                  encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["script"] == scr:
                    out.append("BCS %s: globals_set=%s globals_read=%s creates=%s ai_changes=%s blocks=%s"
                               % (scr, r["globals_set"] or "-", r["globals_read"] or "-",
                                  r["creates"] or "-", r["ai_changes"] or "-", r["blocks"] or "-"))
    c = comp(area, sub, ai, g)
    if c:
        out.append("walk: %d/%d cells free, %d regions; biggest: %s"
                   % (c["walkable"], c["grid"][0] * c["grid"][1], c["n_components"],
                      "; ".join("%d cells px %d,%d-%d,%d" % (k["cells"], *k["bbox_px"])
                                for k in c["components"][:4])))
    else:
        out.append("walk: (no _comp.json — run map.py comp %s)" % area)
    out.append("are extras: containers=%d items=%d ambients=%d doors=%d variables=%s"
               % (len(are.get("containers") or []), len(are.get("items") or []),
                  len(are.get("ambients") or []), len(are.get("doors") or []),
                  ",".join(v if isinstance(v, str) else str(v)
                           for v in (are.get("variables") or [])) or "-"))
    out.append("")
    return out


def digest(area, g):
    """Compact per-area summary: ARE actors and INI sections grouped by (cre, script/trigger).
    Same sources as dump(), for actor-heavy areas where one line per actor floods the page."""
    import collections
    area = area.upper()
    ai = {r["area"]: r for r in load_rows("area_index.csv")}.get(area, {})
    sub = {"pstee_clean": "planescape", "pstee": "planescape",
           "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}[g.id]
    try:
        are = json.load(open(os.path.join(ARE_CACHE, area + ".json"), encoding="utf-8"))
    except FileNotFoundError:
        are = {}
    out = []
    out.append("=== %s %s" % (area, ai.get("iesdp_name", "?")))
    out.append("files: ARE %s, WED %s, script %s, live=%s | size %s | actors %s ini %s (cre %s) regions %s entrances %s containers %s doors %s"
               % (area, ai.get("wed", "?"), ai.get("area_script") or "-",
                  ai.get("changed_in_live_install") or "no", ai.get("size_px"),
                  ai.get("are_actors"), ai.get("ini_creature_sections"),
                  ai.get("ini_distinct_cre"), ai.get("regions"), ai.get("entrances"),
                  ai.get("containers"), ai.get("doors")))
    out.append("exits: " + (", ".join(e["name"] for e in are.get("entrances") or []) or "-"))
    dests = sorted({r.get("destination") for r in are.get("regions") or [] if r.get("destination")})
    out.append("travel to: " + (", ".join(dests) or "-"))
    trigs = sorted({r["name"] for r in are.get("regions") or [] if not r.get("destination")})
    if trigs:
        out.append("trigger regions (%d): %s" % (len(trigs), ", ".join(trigs[:12]) + (" ..." if len(trigs) > 12 else "")))
    groups = collections.OrderedDict()
    for a in are.get("actors") or []:
        key = (a.get("cre") or "-", a["name"],
               "/".join(v for v in (a.get("scripts") or {}).values() if v) or "-",
               a.get("dialog") or "-")
        groups.setdefault(key, []).append((a["x"], a["y"]))
    for (cre, name, scr, dlg), pts in groups.items():
        pos = "(%d,%d)" % pts[0] if len(pts) == 1 else "%d pts %s..%s" % (
            len(pts), "(%d,%d)" % pts[0], "(%d,%d)" % pts[-1])
        out.append("ARE %-28s cre=%-10s x%-2d %s scr=%s dlg=%s" % (name, cre, len(pts), pos, scr, dlg))
    ing = collections.OrderedDict()
    for r in load_rows("spawn_index.csv"):
        if r["area"] != area:
            continue
        key = (r["cre"], r["trigger"], r["group"] or "-", r["interval"] or "-",
               r["spec_var"] or r["spec"] or "-", r["dialog"] or "-")
        ing.setdefault(key, 0)
        ing[key] += int(r["create_qty"] or 1)
    for (cre, trig, grp, itv, spec, dlg), n in ing.items():
        out.append("INI %-10s x%-2d trig=%-8s grp=%-12s int=%-6s spec=%s dlg=%s" % (cre, n, trig, grp, itv, spec, dlg))
    scr = ai.get("area_script")
    if scr:
        with open(os.path.join(ROOT, "planescape", "scripts", "script_index.csv"),
                  encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["script"] == scr:
                    out.append("BCS %s: set=%s" % (scr, r["globals_set"] or "-"))
                    out.append("    read=%s" % (r["globals_read"] or "-"))
                    cr = r["creates"] or "-"
                    if len(cr) > 300:
                        cr = cr[:300] + " ..."
                    out.append("    creates=%s ai=%s blocks=%s" % (cr, r["ai_changes"] or "-", r["blocks"]))
    c = comp(area, sub, ai, g)
    if c:
        out.append("walk: %d/%d cells free, %d regions; biggest: %s"
                   % (c["walkable"], c["grid"][0] * c["grid"][1], c["n_components"],
                      "; ".join("%d cells px %d,%d-%d,%d" % (k["cells"], *k["bbox_px"])
                                for k in c["components"][:4])))
    else:
        out.append("walk: (no _comp.json)")
    out.append("are extras: containers=%d items=%d ambients=%d doors=%d"
               % (len(are.get("containers") or []), len(are.get("items") or []),
                  len(are.get("ambients") or []), len(are.get("doors") or [])))
    out.append("")
    return out


def main(argv):
    mode = "dump"
    if argv and argv[0] in ("dump", "digest"):
        mode, argv = argv[0], argv[1:]
    game = "pstee_clean"
    rest = argv
    if rest and rest[-1] in ("pstee_clean", "pstee", "bg2ee", "iwdee"):
        game, rest = rest[-1], rest[:-1]
    g = Game(game)
    os.makedirs(OUT, exist_ok=True)
    fn = digest if mode == "digest" else dump
    lines = []
    for area in rest:
        lines += fn(area.upper(), g)
    text = "\n".join(lines)
    path = os.path.join(OUT, "_".join(a.upper() for a in rest) + ".txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print("[written to %s]" % path)


if __name__ == "__main__":
    main(sys.argv[1:])