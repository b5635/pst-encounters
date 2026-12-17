"""spawn.py — every INI spawn section of an area, resolved: which CRE, how many, where,
which variable controls it, which scripts it gets.

  python -I spawn.py AREA [GAME]    one area, readable dump
  python -I spawn.py all [GAME]     every area -> .cache/spawn/AREA.json and the persistent
                                    planescape/areas/spawn_index.csv
  python -I spawn.py check [GAME]   cross-check counts against area_index.csv, report problems

INI attachment: IESDP (file_formats/ie_formats/ini_spawn.htm) says the INI file follows the
area's WED resource name, but the PST files do not simply agree: 74 areas have an ARE-name INI
with no WED-name counterpart (AR0103C guards, AR0104C Crumple, the AR30xx lettered rooms) and
every lettered room carries its own [nameless] resurrection point, so ARE-name files are the
effective ones here. AR3006D is the mirror case: only a WED-name INI (Vlask's gang) exists for
it. This tool parses the ARE-name INI as primary and also parses a differing WED-name INI,
flagging both. Which file the engine really reads is unresolved (Q13); test in the sandbox.

Attribute reference: IESDP ini_spawn.htm, read 2026-12-16. Booleans are presence-checked;
unknown attributes are kept in "extras" so nothing is dropped silently.

Game-data quirks found while checking (all VERIFIED against pstee_clean):
  - cre_file may be a comma-separated list of CREs; one section, several creatures
    (AR0109 rail1 lists 17, AR1100 animals lists "bird, outlim").
  - AR0203 has a malformed section header, "[repetitive" without a closing bracket; we keep it
    as a section and flag it. The engine's reaction is untested.
  - AR1500 ENTERSPAWN critters lists "gulja.gulka" and "guljb.gulkb" (dots, not commas); the
    [gulja]/[gulka] sections exist but the reference cannot match, so those ghouls do not spawn
    from that group. Reported as unresolved.
"""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "spawn")

BOOL_KEYS = ("ignore_can_see", "check_crowd", "find_safest_point", "save_selected_facing",
             "inc_spawn_point_index", "hold_selected_point_key", "check_view_port",
             "do_not_spawn", "auto_buddy", "death_scriptname", "death_faction", "death_team",
             "disable_renderer", "time_of_day")
SCRIPT_KEYS = ("script_name", "script_override", "script_class", "script_race", "script_general",
               "script_default", "script_area", "script_specifics", "script_special_1",
               "script_team", "script_special_2", "script_combat", "script_special_3",
               "script_movement")
AI_KEYS = ("ai_ea", "ai_general", "ai_race", "ai_class", "ai_gender", "ai_specifics",
           "ai_alignment", "ai_faction", "ai_team")
MOD_KEYS = ("good_mod", "law_mod", "lady_mod", "murder_mod")
OTHER_KEYS = ("cre_file", "create_qty", "spec_qty", "spec_var", "spec", "spec_area",
              "spec_var_inc", "spec_var_value", "spec_var_operation", "area_diff_1", "area_diff_2",
              "area_diff_3", "dialog", "spawn_point", "point_select", "point_select_var",
              "facing", "save_selected_point", "spawn_point_global", "spawn_facing_global",
              "spawn_time_of_day", "control_var", "detail_level", "interval", "critters",
              "enter", "exit", "events", "destare", "point", "state", "partypoint", "partyarea")
KNOWN = set(BOOL_KEYS + SCRIPT_KEYS + AI_KEYS + MOD_KEYS + OTHER_KEYS)


def parse_ini(text):
    """[(name, {key: value}, malformed?)] in file order. Keys lower-cased, values kept as
    written, // and ; comments dropped. A line that starts with [ and never closes is kept as
    a malformed section header (AR0203 has one: "[repetitive"); the engine's reaction to it is
    untested."""
    out = []
    for line in (text or "").splitlines():
        line = re.split(r"//|;", line)[0].strip()
        m = re.match(r"\[([^\]=]*)\]\s*$", line)
        if m:
            out.append((m[1].strip(), {}, False))
        elif line.startswith("[") and "=" not in line:
            m = re.match(r"\[([^\]]*)", line)
            if m:
                out.append((m[1].strip(), {}, True))
        elif "=" in line and out:
            k, v = line.split("=", 1)
            out[-1][1][k.strip().lower()] = v.strip()
    return out


def points(s):
    """spawn_point attribute -> [(x, y, dir|None)]. Consecutive [x.y:dir] blocks are all
    accepted; a few areas write the coordinates comma-separated instead ([3898,1705:8],
    AR1600 wrat sections)."""
    out = []
    for m in re.findall(r"\[([^\]]*)\]", s or ""):
        coord, _, d = m.partition(":")
        nums = [x for x in re.split(r"[.,]", coord) if x.strip()]
        try:
            x = int(nums[0])
            y = int(nums[1]) if len(nums) > 1 else None
            out.append((x, y, int(d) if d.strip() else None))
        except ValueError:
            pass
    return out


def cre_list(raw):
    return [c.strip() for c in (raw or "").split(",") if c.strip()]


def critter_record(name, kv, g=None):
    r = {"section": name, "cre": kv.get("cre_file") or None,
         "cre_list": cre_list(kv.get("cre_file")),
         "create_qty": int(kv["create_qty"]) if kv.get("create_qty", "").isdigit() else None,
         "spec_qty": int(kv["spec_qty"]) if kv.get("spec_qty", "").isdigit() else None,
         "spec_var": kv.get("spec_var"), "spec": kv.get("spec"), "spec_area": kv.get("spec_area"),
         "spec_var_inc": kv.get("spec_var_inc"), "spec_var_value": kv.get("spec_var_value"),
         "spec_var_operation": kv.get("spec_var_operation"),
         "dialog": kv.get("dialog"), "point_select": kv.get("point_select"),
         "point_select_var": kv.get("point_select_var"), "facing": kv.get("facing"),
         "spawn_point": kv.get("spawn_point"), "save_selected_point": kv.get("save_selected_point"),
         "spawn_point_global": kv.get("spawn_point_global"),
         "spawn_facing_global": kv.get("spawn_facing_global")}
    r["points"] = [list(p) for p in points(kv.get("spawn_point"))]
    r["scripts"] = {k[7:]: kv[k] for k in SCRIPT_KEYS if k in kv and kv[k]}
    r["ai"] = {k[3:]: kv[k] for k in AI_KEYS if k in kv and kv[k]}
    r["mods"] = {k[:-4]: kv[k] for k in MOD_KEYS if k in kv and kv[k]}
    r["booleans"] = [k for k in BOOL_KEYS if k in kv]
    r["extras"] = {k: v for k, v in kv.items() if k not in KNOWN}
    if g is not None and r["cre_list"]:
        have = [bool(g.where(c, "CRE")) for c in r["cre_list"]]
        r["cre_exists"] = "yes" if all(have) else ("no" if not any(have) else "partial")
        r["cre_missing"] = [c for c, h in zip(r["cre_list"], have) if not h]
    return r


def parse_spawn_ini(g, ini_name):
    """One INI file -> spawn_main, resolved spawns, orphans, unresolved refs, specials."""
    text = g.text(ini_name, "INI")
    if text is None:
        return None
    secs = parse_ini(text)
    by_lower = {}
    for name, kv, bad in secs:
        by_lower.setdefault(name.lower(), (name, kv))
    res = {"ini": ini_name + ".INI", "sections": len(secs),
           "malformed": [n for n, _, bad in secs if bad],
           "spawn_main": None, "spawns": [], "unresolved": [], "dead_groups": [], "orphans": [],
           "nameless": None, "namelessvar": None, "locals": None}
    # census-comparable counts: every section occurrence with cre_file, and the distinct CREs
    res["n_creature_sections"] = sum(1 for _, kv, _ in secs if "cre_file" in kv)
    res["distinct_cre"] = sorted({c.lower() for _, kv, _ in secs for c in cre_list(kv.get("cre_file"))})
    main = next((kv for name, kv, _ in secs if name.lower() == "spawn_main"), None)
    if main:
        res["spawn_main"] = {k: main.get(k) for k in ("enter", "exit", "events") if main.get(k)}
    triggers, seen_groups = {}, set()
    if main:
        for kind in ("enter", "exit", "events"):
            for grp in [x.strip() for x in main.get(kind, "").split(",") if x.strip()]:
                key = by_lower.get(grp.lower())
                if not key:
                    res["unresolved"].append({"group": grp, "trigger": kind, "cre": None})
                    continue
                gname, gkv = key
                seen_groups.add(gname.lower())
                for cr in [x.strip() for x in gkv.get("critters", "").split(",") if x.strip()]:
                    hit = by_lower.get(cr.lower())
                    if not hit:
                        res["unresolved"].append({"group": gname, "trigger": kind, "cre": cr})
                        continue
                    sname, skv = hit
                    rec = critter_record(sname, skv, g)
                    rec.update({"trigger": kind, "group": gname, "interval": gkv.get("interval")})
                    res["spawns"].append(rec)
    res["dead_groups"] = [name for name, kv, _ in secs
                          if "critters" in kv and name.lower() not in seen_groups]
    reached = {s["section"].lower() for s in res["spawns"]}
    for name, kv, bad in secs:
        if "cre_file" in kv and name.lower() not in reached:
            rec = critter_record(name, kv, g)
            rec.update({"trigger": "ORPHAN", "group": "", "interval": None})
            res["orphans"].append(rec)
    for special in ("nameless", "namelessvar", "locals"):
        res[special] = next((dict(kv) for name, kv, _ in secs if name.lower() == special), None)
    return res


def parse_area_spawns(g, area):
    d = g.read(area, "ARE")
    wed = cstr(d[8:16]).upper() if d else area
    are_ini, wed_ini = area.upper(), wed
    primary = parse_spawn_ini(g, are_ini)
    other = parse_spawn_ini(g, wed_ini) if wed_ini != are_ini else None
    out = {"area": area, "wed": wed, "conflict": False}
    if primary is None and other is not None:
        out.update({"has_ini": True, "primary": other, "primary_role": "wed-name",
                    "wed_ini": None, "wed_ini_detail": None})
        return out
    if primary is None:
        out.update({"has_ini": False, "primary": None, "wed_ini": None, "wed_ini_detail": None})
        return out
    out.update({"has_ini": True, "primary": primary, "primary_role": "are-name"})
    if other is not None:
        same = g.text(are_ini, "INI") == g.text(wed_ini, "INI")
        out["wed_ini"] = {"ini": other["ini"], "same_content": same}
        out["wed_ini_detail"] = other if not same else None
        out["conflict"] = not same
    else:
        out["wed_ini"] = None
        out["wed_ini_detail"] = None
    return out


# ---- output ------------------------------------------------------------------
def render(a):
    L = []
    p = L.append
    p("%s  WED %s" % (a["area"], a["wed"]))
    if not a["has_ini"]:
        p("  no INI file")
        return "\n".join(L)
    pr = a["primary"]
    if a["conflict"]:
        p("  WARNING: %s and WED-name %s differ (Q13); WED-name sections listed after the primary"
          % (pr["ini"], a["wed_ini"]["ini"]))
    for tag, r in (("PRIMARY (%s)" % a["primary_role"], pr), ("WED-NAME", a.get("wed_ini_detail"))):
        if r is None:
            continue
        p("  [%s] %s, %d sections (%d with cre_file), spawn_main: %s%s"
          % (tag, r["ini"], r["sections"], r["n_creature_sections"], r["spawn_main"],
             "  MALFORMED: " + ",".join(r["malformed"]) if r["malformed"] else ""))
        for sp in r["spawns"]:
            pts = ",".join("%d,%d%s" % (x, y if y is not None else 0, ":%d" % d if d is not None else "")
                           for x, y, d in sp["points"]) or sp.get("spawn_point") or "-"
            miss = ""
            if sp.get("cre_exists") == "no":
                miss = "MISSING-CRE " + ",".join(sp.get("cre_missing", []))
            elif sp.get("cre_exists") == "partial":
                miss = "CRE-MISSING " + ",".join(sp.get("cre_missing", []))
            p("    %-14s %-7s %-8s x%-2s var %-28s pts %-20s %s%s" %
              (sp["group"], sp["trigger"], sp["cre"] or "?", sp["create_qty"] or 1,
               sp["spec_var"] or "-", pts[:20], miss,
               " dlg " + sp["dialog"] if sp["dialog"] else ""))
        for o in r["orphans"]:
            p("    ORPHAN       %-14s %-8s var %-28s (not in any critters list)" %
              (o["cre"] or "?", "", o["spec_var"] or "-"))
        for u in r["unresolved"]:
            p("    UNRESOLVED   %s trigger %s -> no section %s" %
              (u["group"], u["trigger"], u["cre"] or "(group)"))
        for dg in r["dead_groups"]:
            p("    DEAD GROUP   %s (never run from spawn_main)" % dg)
        if r["nameless"]:
            p("    [nameless] %s" % r["nameless"])
        if r["namelessvar"]:
            p("    [namelessvar] %s" % r["namelessvar"])
        if r["locals"]:
            p("    [locals] %s" % r["locals"])
    return "\n".join(L)


CSV_HEAD = ["area", "wed", "ini", "file_role", "trigger", "group", "interval", "section", "cre",
            "cre_exists", "cre_missing", "create_qty", "spec_qty", "spec_var", "spec_var_op",
            "spec_var_val", "spec_var_inc", "spec", "dialog",
            "scripts", "ai", "points", "point_select", "booleans", "extras"]


def csv_row(area, wed, role, r, sp):
    pts = ";".join("%d.%d%s" % (x, y if y is not None else 0, ":%d" % d if d is not None else "")
                   for x, y, d in sp["points"]) or (sp["spawn_point"] or "")
    return [area, wed, r["ini"], role, sp["trigger"], sp["group"], sp.get("interval") or "",
            sp["section"], sp["cre"] or "", sp.get("cre_exists") or "",
            ",".join(sp.get("cre_missing", [])), sp["create_qty"] or 1, sp["spec_qty"] or "",
            sp["spec_var"] or "", sp.get("spec_var_operation") or "",
            sp.get("spec_var_value") or "", sp.get("spec_var_inc") or "",
            sp["spec"] or "", sp["dialog"] or "",
            " ".join("%s:%s" % kv for kv in sp["scripts"].items()),
            " ".join("%s:%s" % kv for kv in sp["ai"].items()),
            pts, sp["point_select"] or "", ",".join(sp["booleans"]),
            json.dumps(sp["extras"]) if sp["extras"] else ""]


def check(g):
    idx = {r["area"]: r for r in csv.DictReader(
        open(os.path.join(OUT, "planescape", "areas", "area_index.csv"), newline="", encoding="utf-8"))}
    problems, stats = [], {"areas_with_ini": 0, "sections": 0, "refs": 0, "orphans": 0,
                           "unresolved": 0, "missing_cre": 0, "conflicts": 0, "multi_events": 0,
                           "dead_groups": 0, "malformed": 0}
    for n, _ in g.names("ARE"):
        a = parse_area_spawns(g, n)
        if not a["has_ini"]:
            continue
        stats["areas_with_ini"] += 1
        pr = a["primary"]
        stats["sections"] += pr["n_creature_sections"]
        stats["refs"] += len(pr["spawns"])
        stats["orphans"] += len(pr["orphans"])
        stats["unresolved"] += len(pr["unresolved"])
        stats["dead_groups"] += len(pr["dead_groups"])
        stats["malformed"] += len(pr["malformed"])
        for m in pr["malformed"]:
            problems.append("%s: %s malformed section header [%s (Q13 notes)" % (n, pr["ini"], m))
        for s in pr["spawns"] + pr["orphans"]:
            if s.get("cre_exists") in ("no", "partial"):
                stats["missing_cre"] += 1
                problems.append("%s: %s spawns %s; missing CRE %s" %
                                (n, s["section"], ",".join(s["cre_list"]), ",".join(s["cre_missing"])))
        for u in pr["unresolved"]:
            problems.append("%s: %s trigger %s -> no section %s" % (n, u["group"], u["trigger"], u["cre"] or "(group)"))
        if a["conflict"]:
            stats["conflicts"] += 1
            problems.append("%s: %s differs from WED-name %s (Q13)" % (n, pr["ini"], a["wed_ini"]["ini"]))
        if pr["spawn_main"] and pr["spawn_main"].get("events") and "," in pr["spawn_main"]["events"]:
            stats["multi_events"] += 1
            problems.append("%s: events=%s lists several groups; EE may use only the last (Q4)"
                            % (n, pr["spawn_main"]["events"]))
        r = idx.get(n)
        if r:
            if pr["n_creature_sections"] != int(r["ini_creature_sections"]):
                problems.append("%s: %d creature sections != area_index %s"
                                % (n, pr["n_creature_sections"], r["ini_creature_sections"]))
            if len(pr["distinct_cre"]) != int(r["ini_distinct_cre"]):
                problems.append("%s: %d distinct CRE != area_index %s"
                                % (n, len(pr["distinct_cre"]), r["ini_distinct_cre"]))
    for x in problems:
        print(x)
    print("check: %d areas with INI, %d creature sections, %d group refs, %d orphans, "
          "%d unresolved refs, %d sections with missing CRE, %d WED-name conflicts, "
          "%d multi-group events, %d dead groups, %d malformed headers"
          % (stats["areas_with_ini"], stats["sections"], stats["refs"], stats["orphans"],
             stats["unresolved"], stats["missing_cre"], stats["conflicts"], stats["multi_events"],
             stats["dead_groups"], stats["malformed"]))
    return problems


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode, game = argv[0], argv[1] if len(argv) > 1 else "pstee_clean"
    g = Game(game)
    if mode == "check":
        sys.exit(1 if check(g) else 0)
    if mode == "all":
        os.makedirs(CACHE, exist_ok=True)
        rows, n = [], 0
        for name, _ in g.names("ARE"):
            a = parse_area_spawns(g, name)
            with open(os.path.join(CACHE, name + ".json"), "w", encoding="utf-8") as f:
                json.dump(a, f, ensure_ascii=False)
            if a["has_ini"]:
                n += 1
                for role, r in ((a["primary_role"], a["primary"]), ("wed-name", a.get("wed_ini_detail"))):
                    if r:
                        rows.extend(csv_row(name, a["wed"], role, r, sp)
                                    for sp in r["spawns"] + r["orphans"])
        path = os.path.join(OUT, "planescape", "areas", "spawn_index.csv")
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEAD)
            w.writerows(rows)
        print("%d rows -> planescape/areas/spawn_index.csv" % len(rows))
        print("%d areas with INI -> .cache/spawn/" % n)
        return
    print(render(parse_area_spawns(g, mode.upper())))


if __name__ == "__main__":
    main(sys.argv[1:])