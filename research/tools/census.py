"""Seed indexes straight from the game files. Rerun any time; it overwrites only the files it names.

  python -I census.py areas      -> ../planescape/areas/area_index.csv   (pstee_clean, with UB diff flags)
  python -I census.py creatures  -> ../creatures/<game>/creature_seed.csv (identity + a few checked fields)
  python -I census.py bodies     -> ../creatures/planescape/pst_bodies.csv (every PST body: can it cast, attack, talk)
  python -I census.py spells     -> ../creatures/planescape/pst_spells.csv (every PST spell we may give to a creature)
  python -I census.py anims      -> ../creatures/animation_sound_database/animation_seed.csv

Offsets: IESDP file_formats/ie_formats/{are_v1,cre_v1,wed_v1.3}.htm. Seeds are the starting point for the
full extractors (PLAN.md stages 1, 4 and 5), not a replacement for them.
"""
import collections, csv, html, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr

OUT = os.path.dirname(HERE)
CRE_DIR = {"pstee_clean": "planescape", "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}


def ini(text):
  """[(section, {key: value})]; keys lower-cased, // and ; comments dropped, later duplicates kept as given."""
  out = []
  for line in (text or "").splitlines():
    line = re.split(r"//|;", line)[0].strip()
    m = re.match(r"\[([^\]=]*)\]\s*$", line)
    if m: out.append((m[1].strip().lower(), {}))
    elif "=" in line and out:
      k, v = line.split("=", 1); out[-1][1][k.strip().lower()] = v.strip()
  return out


def ids(g, name):
  r = {}
  for line in (g.text(name, "IDS") or "").splitlines():
    p = line.split(None, 1)
    if len(p) == 2 and re.match(r"(0x[0-9a-f]+|\d+)$", p[0], re.I): r.setdefault(int(p[0], 0), p[1].strip())
  return r


def write(rel, head, rows):
  p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
  with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(head); w.writerows(rows)
  print(len(rows), "rows ->", rel)


def areas():
  g, live = Game("pstee_clean"), Game("pstee")
  t = open(os.path.join(OUT, "iesdp-master", "appendices", "area_lists", "pstaref.htm"), encoding="latin1").read()
  names = {a.upper(): html.unescape(re.sub(r"\s+", " ", n)).strip()
           for a, n in re.findall(r"<td>\s*(AR\w+)\s*</td>\s*<td>(.*?)</td>", t, re.S)}
  rows = []
  for n, _ in g.names("ARE"):
    d = g.read(n, "ARE")
    h = lambda o: struct.unpack_from("<H", d, o)[0]
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    wed, w = cstr(d[8:16]).upper(), None
    w = g.read(wed, "WED")
    size = ""
    if w:
      ov = struct.unpack_from("<I", w, 0x10)[0]
      size = "%dx%d" % tuple(64 * v for v in struct.unpack_from("<2H", w, ov))
    sec = ini(g.text(n, "INI"))
    crit = [s for s in sec if "cre_file" in s[1]]
    kinds = {c.strip().lower() for s in crit for c in s[1]["cre_file"].split(",") if c.strip()}
    ub = [e for e in ("ARE", "INI", "BCS") if live.read(n, e) != g.read(n, e)]
    rows.append([n, names.get(n, ""), wed, size, h(0x58), i(0x64), len(crit), len(kinds), h(0x5A), i(0x6C), h(0x74), i(0xA4),
                 cstr(d[0x94:0x9C]).upper(), "yes" if sec else "no", " ".join(ub)])
  write("planescape/areas/area_index.csv", ["area", "iesdp_name", "wed", "size_px", "are_actors", "are_spawn_points",
        "ini_creature_sections", "ini_distinct_cre", "regions", "entrances", "containers", "doors", "area_script", "has_ini",
        "changed_in_live_install"], rows)


CRE_HEAD = ["cre", "long_name", "short_name", "animation_id", "animation", "xp_value", "max_hp", "ac_natural", "ac_effective",
            "thac0", "attacks_raw", "level1", "level2", "level3", "ea", "general", "race", "class", "alignment", "dialog",
            "script_override", "script_class"]


def creature_rows(gid):
  g = Game(gid)
  I = {k: ids(g, k) for k in ("ANIMATE", "EA", "GENERAL", "RACE", "CLASS", "ALIGNMEN")}
  if not I["ALIGNMEN"]: I["ALIGNMEN"] = ids(g, "ALIGN")
  bad = []
  for n, _ in g.names("CRE"):
    d = g.read(n, "CRE")
    if not d or d[:4] != b"CRE " or len(d) < 0x2D4: bad.append(n); continue
    b = lambda o: d[o]
    look = lambda t, v: f"{v}:{I[t].get(v, '?')}"
    a = struct.unpack_from("<I", d, 0x28)[0]
    yield [n, g.tlk(struct.unpack_from("<I", d, 8)[0]), g.tlk(struct.unpack_from("<I", d, 12)[0]), f"0x{a:04X}",
           I["ANIMATE"].get(a, "?"), struct.unpack_from("<I", d, 0x14)[0], struct.unpack_from("<H", d, 0x26)[0],
           *struct.unpack_from("<2h", d, 0x46), b(0x52), b(0x53), b(0x234), b(0x235), b(0x236), look("EA", b(0x270)),
           look("GENERAL", b(0x271)), look("RACE", b(0x272)), look("CLASS", b(0x273)), look("ALIGNMEN", b(0x27B)),
           cstr(d[0x2CC:0x2D4]), cstr(d[0x248:0x250]), cstr(d[0x250:0x258])]
  if bad: print(gid, "unreadable:", *bad)


def creatures():
  for gid, sub in CRE_DIR.items(): write(f"creatures/{sub}/creature_seed.csv", CRE_HEAD, list(creature_rows(gid)))


def anims():
  rows = []
  for gid in CRE_DIR:
    g, use = Game(gid), collections.defaultdict(list)
    for r in creature_rows(gid): use[int(r[3], 16)].append(r[0])
    nm = ids(g, "ANIMATE")
    bams = [n for n, _ in g.names("BAM")]
    for a in sorted(set(nm) | set(use)):
      sec = ini(g.text(f"{a:04X}", "INI"))
      kind = next((s for s, _ in sec if s not in ("general", "sounds")), "")
      v = dict(sec)
      ref = v.get(kind, {}).get("resref", "").upper()
      snd = sorted({x.strip().lower() for x in v.get("sounds", {}).values() for x in x.split(",")
                    if x.strip() and not x.strip().isdigit() and x.strip().lower() != "blank"})
      rows.append([gid, f"0x{a:04X}", nm.get(a, "?"), kind, ref, sum(b.startswith(ref) for b in bams) if ref else "", len(snd),
                   len(use[a]), " ".join(use[a][:6])])
  write("creatures/animation_sound_database/animation_seed.csv", ["game", "animation_id", "ids_name", "ini_class", "bam_prefix",
        "bams_with_prefix", "sounds_in_ini", "cre_count", "example_cre"], rows)


def bodies():
  g, use = Game("pstee_clean"), collections.defaultdict(list)
  for r in creature_rows("pstee_clean"): use[int(r[3], 16)].append(r)
  rows = []
  for a in range(0xF000, 0x10000):
    t = g.text(f"{a:04X}", "INI")
    if not t: continue
    v = dict(ini(t)).get("monster_planescape", {})
    has = lambda p: " ".join(sorted(k for k in v if k.startswith(p)))
    missing = [x for k, x in v.items() if k not in ("bestiary", "armor", "walkscale", "runscale") and not k.startswith("color")
               and len(x) > 4 and not g.where(x + "B", "BAM") and not g.where(x, "BAM")]
    art = sorted({v[k] for k in v if k.startswith("spell") and re.match(r"[a-z]sp", v[k], re.I)})
    human = sum(r[15].endswith(":HUMANOID") for r in use[a])
    rows.append([f"0x{a:04X}", t.strip().splitlines()[0].strip("/ "), len(use[a]), human, "own art" if art else "reuses another sequence" if has("spell") else "no", has("attack"),
                 " ".join(art), "yes" if has("talk") else "no", "yes" if "run" in v else "no", " ".join(missing),
                 " ".join(r[0] for r in use[a][:8])])
  write("creatures/planescape/pst_bodies.csv", ["animation_id", "name", "cre_count", "humanoid_cre", "can_cast", "attack_sequences",
        "cast_bams", "can_talk", "can_run", "values_not_found_as_bam", "example_cre"], rows)


def spells():
  """SPL V1: name +8, type +0x1C, level +0x34, description +0x50, ability headers +0x64/+0x68 (0x28 bytes each)."""
  g, use = Game("pstee_clean"), collections.Counter()
  for n, _ in g.names("CRE"):
    d = g.read(n, "CRE")
    ko, kn, _mo, _mn, so, sn = struct.unpack_from("<6I", d, 0x2A0)
    known = {cstr(d[ko + i * 12:ko + i * 12 + 8]).upper() for i in range(kn)}
    use.update(known | {cstr(d[so + i * 12:so + i * 12 + 8]).upper() for i in range(sn)})
  kinds = {0: "special", 1: "wizard", 2: "priest", 3: "psionic", 4: "innate", 5: "bard song"}
  rows = []
  for n, _ in g.names("SPL"):
    d = g.read(n, "SPL")
    o, c = struct.unpack_from("<IH", d, 0x64)
    h = [struct.unpack_from("<H", d, o + 0x0E)[0], struct.unpack_from("<H", d, o + 0x12)[0]] if c else ["", ""]
    t = struct.unpack_from("<H", d, 0x1C)[0]
    desc = re.sub(r"\s+", " ", g.tlk(struct.unpack_from("<I", d, 0x50)[0]))
    rows.append([n, g.tlk(struct.unpack_from("<I", d, 8)[0]), kinds.get(t, t), struct.unpack_from("<I", d, 0x34)[0], c, *h, use[n],
                 "yes" if desc else "no"])
  write("creatures/planescape/pst_spells.csv", ["spl", "name", "type", "level", "ability_headers", "range_raw", "casting_time",
        "cre_that_have_it", "has_description"], rows)


if __name__ == "__main__":
  jobs = {"spells": spells, "bodies": bodies, "areas": areas, "creatures": creatures, "anims": anims}
  if len(sys.argv) < 2 or sys.argv[1] not in jobs: sys.exit(__doc__)
  for a in sys.argv[1:]: jobs[a]()
