"""cre.py — every CRE field: identity, stats, skills, spells, items, effects, scripts, dialog.

  python -I cre.py dump CRE [CRE..] [GAME]   one creature, readable, IDS-decoded
  python -I cre.py all [GAME]                every CRE -> .cache/cre/<GAME>/CRE.json and
                                             creatures/<sub>/cre_full.csv (persistent index)
  python -I cre.py check [GAME]              parse every CRE, cross-check against creature_seed.csv
  python -I cre.py deps CRE [GAME]           direct resource references and whether they exist

Offsets: IESDP file_formats/ie_formats/cre_v1.htm (cached at .cache/cre_v1.txt), PST:EE-specific
entries included. Effect records are "EFF V2 minus the 8-byte header" (0x108 bytes each):
  opcode 0x08, param1 0x14, param2 0x18, timing 0x1C, probability 0x24, then an 8-byte source
  resref slot at 0x28 for opcodes that carry one (VERIFIED: 1,908/1,939 resref-shaped values
  exist as game resources; BG2 opcode 206 embeds the spell it grants). Anchors for param1/param2/
  timing from the Forever project's binary analysis (src/engine/symbols.h lines 1017-1026,
  read-only). Fields 0x00-0x10 and 0x30+ are kept raw; the full field map is UNVERIFIED.
Version byte at 0x33: 1 = V2 effects (0x108-byte records, 1,088 PST CREs), 0 = V1 effects
(0x30-byte records; ~1,400 IWD:EE creatures carry proficiency/regeneration/invisibility effects
this way, 5 BG2:EE ones carry the byte with zero effects). V1 layout VERIFIED against IESDP
opcode semantics (research/.cache/opcode_names.json, built by tools/opcodes.py from the IESDP
copy): opcode 233 proficiency amounts/types, 98 regeneration, 20 invisibility, 9 glow pulse with
speed in param2 — all consistent.

CRE V1.1 (3PLANEA, ARMOIRE, SPLINT, THORNCO in pstee_clean): parsed with the V1.0 layout;
the version string is the only difference found so far (check mode reports whether the layout
holds for them).
"""
import csv, json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr
import opcodes

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "cre")
CRE_DIR = {"pstee_clean": "planescape", "pstee": "planescape", "pstee_sandbox": "planescape",
           "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}
SLOT_NAMES = ["LeftEarring", "Chest", "RightTattooLower", "Hand", "RightRing", "LeftRing",
              "RightEarring", "LeftTattoo", "Wrist", "Weapon1", "Weapon2", "Weapon3", "Weapon4",
              "Quiver1", "Quiver2", "Quiver3", "Quiver4", "RightTattooUpper", "Quick1", "Quick2",
              "Quick3", "Inv1", "Inv2", "Inv3", "Inv4", "Inv5", "Inv6", "Inv7", "Inv8", "Inv9",
              "Inv10", "Inv11", "Inv12", "Inv13", "Inv14", "Inv15", "Inv16", "MagicWeapon",
              "SelectedWeapon", "SelectedAbility"]

_IDSCACHE = {}


def ids(g, name):
    key = (g.id, name)
    if key not in _IDSCACHE:
        r = {}
        for line in (g.text(name, "IDS") or "").splitlines():
            p = line.split(None, 1)
            if len(p) == 2 and re.match(r"(0x[0-9a-f]+|\d+)$", p[0], re.I):
                r.setdefault(int(p[0], 0), p[1].strip())
        _IDSCACHE[key] = r
    return _IDSCACHE[key]


def ids_g(g, *names):
    for n in names:
        r = ids(g, n)
        if r:
            return r
    return {}


def rs(d, o):
    return d[o:o + 8].split(b"\0")[0].decode("latin1").upper()


def parse(g, name):
    d = g.read(name, "CRE")
    if not d or d[:4] != b"CRE ":
        return None
    if len(d) < 0x2D4:
        return {"cre": name, "error": "file too short (%d bytes)" % len(d)}
    version = d[4:8].decode("latin1")
    h = lambda o: struct.unpack_from("<H", d, o)[0]
    hs = lambda o: struct.unpack_from("<h", d, o)[0]
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    c = {"cre": name, "version": version, "size": len(d),
         "long_name": g.tlk(i(0x08)), "short_name": g.tlk(i(0x0C)),
         "flags": i(0x10), "xp": i(0x14), "power_level": i(0x18), "gold": i(0x1C),
         "status_flags": i(0x20), "hp_cur": h(0x24), "hp_max": h(0x26),
         "animation_id": i(0x28),
         "colors": [d[o] for o in range(0x2C, 0x33)], "eff_version": d[0x33],
         "portrait_small": rs(d, 0x34), "portrait_large": rs(d, 0x3C),
         "reputation": hs(0x44), "hide_in_shadows": d[0x45],
         "ac_natural": hs(0x46), "ac_effective": hs(0x48), "ac_crush": hs(0x4A),
         "ac_missile": hs(0x4C), "ac_pierce": hs(0x4E), "ac_slash": hs(0x50),
         "thac0": d[0x52], "attacks": d[0x53],
         "save_death": d[0x54], "save_wands": d[0x55], "save_poly": d[0x56],
         "save_breath": d[0x57], "save_spells": d[0x58],
         "res_fire": d[0x59], "res_cold": d[0x5A], "res_elec": d[0x5B], "res_acid": d[0x5C],
         "res_magic": d[0x5D], "res_magic_fire": d[0x5E], "res_magic_cold": d[0x5F],
         "res_slash": d[0x60], "res_crush": d[0x61], "res_pierce": d[0x62], "res_missile": d[0x63],
         "detect_illusion": d[0x64], "set_traps": d[0x65], "lore": d[0x66],
         "lockpick": d[0x67], "move_silently": d[0x68], "find_traps": d[0x69],
         "pick_pockets": d[0x6A], "fatigue": d[0x6B], "intoxication": d[0x6C], "luck": d[0x6D],
         "level1": d[0x234], "level2": d[0x235], "level3": d[0x236],
         "sex": d[0x237], "str": d[0x238], "str_bonus": d[0x239], "int": d[0x23A],
         "wis": d[0x23B], "dex": d[0x23C], "con": d[0x23D], "cha": d[0x23E],
         "morale": d[0x23F], "morale_break": d[0x240], "racial_enemy": d[0x241],
         "morale_recovery": h(0x242), "kit": i(0x244),
         "scripts": [rs(d, 0x248 + 8 * k) for k in range(5)],
         "ea": d[0x270], "general": d[0x271], "race": d[0x272], "class": d[0x273],
         "specific": d[0x274], "gender": d[0x275], "object_ids": d[0x276:0x27B].hex(),
         "alignment": d[0x27B], "death_variable": cstr(d[0x280:0x2A0]).strip(),
         "dialog": rs(d, 0x2CC)}
    if g.id.startswith("pstee"):
        c["faction"] = d[0x8F]
        c["team"] = d[0x90]
        c["species"] = d[0x91]
        c["thief_xp"] = i(0x84)
        c["mage_xp"] = i(0x88)
    else:
        c["tracking_target"] = cstr(d[0x84:0xA4]).strip()
    # 0xA4: 100 strrefs (4 bytes each, ending at 0x234 level1); 0xFFFFFFFF = empty slot
    c["soundset_strrefs"] = {k: v for k, v in ((k, i(0xA4 + 4 * k)) for k in range(100))
                             if v not in (0, 0xFFFFFFFF)}
    # sections
    def arr(off, cnt, size, fn):
        o, n = i(off), i(cnt)
        out = []
        for k in range(n):
            rec = d[o + k * size:o + (k + 1) * size]
            if len(rec) < size:
                out.append({"error": "truncated at %d" % k})
                break
            out.append(fn(rec))
        return out
    c["known_spells"] = arr(0x2A0, 0x2A4, 12, lambda r: {
        "spl": cstr(r[0:8]).upper(), "level": struct.unpack_from("<H", r, 8)[0] + 1,
        "type": {0: "priest", 1: "wizard", 2: "innate"}.get(struct.unpack_from("<H", r, 10)[0], "?")})
    c["memorization"] = arr(0x2A8, 0x2AC, 16, lambda r: {
        "level": struct.unpack_from("<H", r, 0)[0] + 1,
        "max": struct.unpack_from("<H", r, 2)[0], "max_after": struct.unpack_from("<H", r, 4)[0],
        "type": {0: "priest", 1: "wizard", 2: "innate"}.get(struct.unpack_from("<H", r, 6)[0], "?"),
        "index": struct.unpack_from("<I", r, 8)[0], "count": struct.unpack_from("<I", r, 12)[0]})
    c["memorized"] = arr(0x2B0, 0x2B4, 12, lambda r: {
        "spl": cstr(r[0:8]).upper(),
        "memorised": bool(struct.unpack_from("<I", r, 8)[0] & 1),
        "disabled": bool(struct.unpack_from("<I", r, 8)[0] & 2)})
    c["items"] = arr(0x2BC, 0x2C0, 20, lambda r: {
        "itm": cstr(r[0:8]).upper(), "expiry": struct.unpack_from("<H", r, 8)[0],
        "qty": [struct.unpack_from("<H", r, 10)[0], struct.unpack_from("<H", r, 12)[0],
                struct.unpack_from("<H", r, 14)[0]],
        "flags": struct.unpack_from("<I", r, 16)[0]})
    so, io2 = i(0x2B8), i(0x2BC)
    nslots = (io2 - so) // 2 if 0 < io2 - so <= 114 else (57 if (c["flags"] >> 15) & 1 else 40)
    nslots = max(0, min(nslots, (len(d) - so) // 2, 57))
    slots = list(struct.unpack_from("<%dH" % nslots, d, so)) if nslots else []
    c["item_slots"] = [{"slot": SLOT_NAMES[k] if k < len(SLOT_NAMES) else "slot%d" % k,
                        "item_index": (v if v != 0xFFFF else None)}
                       for k, v in enumerate(slots) if v != 0xFFFF]
    effs = []
    eo, ec = i(0x2C4), i(0x2C8)
    v1 = c["eff_version"] == 0
    esize = 0x30 if v1 else 0x108
    for k in range(ec):
        rec = d[eo + k * esize: eo + (k + 1) * esize]
        if len(rec) < esize:
            effs.append({"error": "truncated"})
            break
        if v1:
            # 48-byte V1 record, words: opcode 0x00, param1 0x04, param2 0x08, timing 0x0C,
            # probability 0x12 (VERIFIED against IESDP opcode semantics on IWD:EE creatures:
            # 233 proficiency, 98 regeneration, 20 invisibility, 9 glow pulse speed in param2)
            w = struct.unpack_from("<24H", rec, 0)
            effs.append({"opcode": w[0], "param1": w[2], "param2": w[4], "timing": w[6],
                         "probability": w[9], "raw": rec[0x14:0x30].hex()})
        else:
            e = {"opcode": struct.unpack_from("<I", rec, 0x08)[0],
                 "f0c": struct.unpack_from("<I", rec, 0x0C)[0],
                 "param1": struct.unpack_from("<I", rec, 0x14)[0],
                 "param2": struct.unpack_from("<I", rec, 0x18)[0],
                 "timing": struct.unpack_from("<I", rec, 0x1C)[0],
                 "probability": struct.unpack_from("<I", rec, 0x24)[0]}
            b8 = rec[0x28:0x30]
            if b8 and all(32 <= x < 127 or x == 0 for x in b8) and b8.split(b"\0")[0]:
                e["ref"] = cstr(b8).upper()
            e["raw30_40"] = rec[0x30:0x40].hex()
            effs.append(e)
    c["effects"] = effs
    return c


def decode(c, g):
    """IDS-decoded display strings for dump mode."""
    out = []
    nm = lambda t, v: "%s=%d %s" % (t, v, ids(g, t).get(v, "?")) if v else "%s=%d" % (t, v)
    out.append(nm("EA", c["ea"]))
    out.append(nm("GENERAL", c["general"]))
    out.append(nm("RACE", c["race"]))
    out.append(nm("CLASS", c["class"]))
    if "species" in c:
        out.append(nm("RACE(species)", c["species"]))
        out.append(nm("FACTION", c["faction"]))
        out.append(nm("TEAM", c["team"]))
    out.append(nm("ALIGNMEN", c["alignment"]))
    out.append(nm("GENDER", c["gender"]))
    if c.get("specific"):
        out.append(nm("SPECIFIC", c["specific"]))
    return out


def dump(c, g):
    L = []
    p = L.append
    p("// %s  %s  (%d bytes, effects v%d)" % (c["cre"], c.get("long_name", "?"), c.get("size", 0), c.get("eff_version", -1)))
    if c.get("error"):
        p("ERROR: " + c["error"])
        return "\n".join(L)
    p("names: long=%r short=%r" % (c["long_name"], c["short_name"]))
    p("stats: hp %d/%d  ac %d (eff %d)  thac0 %d  attacks %d  xp %d  gold %d"
      % (c["hp_cur"], c["hp_max"], c["ac_natural"], c["ac_effective"], c["thac0"], c["attacks"], c["xp"], c["gold"]))
    p("saves: death %d wand %d poly %d breath %d spell %d" %
      (c["save_death"], c["save_wands"], c["save_poly"], c["save_breath"], c["save_spells"]))
    p("resist: fire %d cold %d elec %d acid %d magic %d (mfire %d mcold %d) slash %d crush %d pierce %d missile %d" %
      (c["res_fire"], c["res_cold"], c["res_elec"], c["res_acid"], c["res_magic"], c["res_magic_fire"],
       c["res_magic_cold"], c["res_slash"], c["res_crush"], c["res_pierce"], c["res_missile"]))
    p("skills: lore %d lockpick %d ms %f ft %f pp %f  detect illusion %d set traps %d" %
      (c["lore"], c["lockpick"], c["move_silently"], c["find_traps"], c["pick_pockets"],
       c["detect_illusion"], c["set_traps"]))
    p("abilities: str %d(+%d%%) int %d wis %d dex %d con %d cha %d  levels %d/%d/%d  morale %d" %
      (c["str"], c["str_bonus"], c["int"], c["wis"], c["dex"], c["con"], c["cha"],
       c["level1"], c["level2"], c["level3"], c["morale"]))
    p("animation: 0x%04X  portraits %s/%s  colors %s" %
      (c["animation_id"], c["portrait_small"], c["portrait_large"], c["colors"]))
    p(" ".join(decode(c, g)))
    p("scripts: " + " ".join(s or "-" for s in c["scripts"]))
    if c["dialog"]:
        p("dialog: " + c["dialog"])
    if c["death_variable"]:
        p("death variable: " + c["death_variable"])
    p("flags: 0x%08X  status: 0x%08X" % (c["flags"], c["status_flags"]))
    if c["known_spells"]:
        p("known spells (%d): %s" % (len(c["known_spells"]),
          ", ".join("%s L%d %s" % (s["spl"], s["level"], s["type"]) for s in c["known_spells"])))
    if c["memorized"]:
        p("memorised (%d): %s" % (len(c["memorized"]),
          ", ".join("%s%s" % (s["spl"], "" if s["memorised"] else " (not)") for s in c["memorized"])))
    if c["items"]:
        p("items (%d): %s" % (len(c["items"]),
          ", ".join("%s x%d" % (it["itm"], it["qty"][0]) for it in c["items"])))
        for s in c["item_slots"]:
            if s["item_index"] is not None and s["item_index"] < len(c["items"]):
                p("  slot %s = %s" % (s["slot"], c["items"][s["item_index"]]["itm"]))
    if c["effects"]:
        opn = opcodes.load()
        p("effects (%d):" % len(c["effects"]))
        for e in c["effects"]:
            if "error" in e:
                p("  truncated effect record (effects section exceeds the file)")
                continue
            nm = opn.get(e["opcode"], {}).get("name", "")
            p("  op %-4d %-42s p1 %d  p2 %d  timing %d  prob %d%s" %
              (e["opcode"], nm[:42], e["param1"], e["param2"], e["timing"], e["probability"],
               "  ref " + e["ref"] if e.get("ref") else ""))
    if c["soundset_strrefs"]:
        p("soundset strrefs: %d nonzero" % len(c["soundset_strrefs"]))
    return "\n".join(L)


CSV_HEAD = ["cre", "game", "version", "long_name", "short_name", "xp", "hp_max", "ac_natural",
            "thac0", "attacks", "animation_id", "animation", "ea", "general", "race", "class",
            "specific", "alignment", "faction", "team", "levels", "str", "int", "wis", "dex",
            "con", "cha", "saves", "resistances", "known_spells", "memorized", "items",
            "equipped", "effects", "scripts", "dialog", "death_variable", "flags"]


def row(c, g):
    nm = ids(g, "ANIMATE")
    saves = "/".join(str(c[k]) for k in ("save_death", "save_wands", "save_poly", "save_breath", "save_spells"))
    res = "/".join(str(c[k]) for k in ("res_fire", "res_cold", "res_elec", "res_acid", "res_magic"))
    eq = ";".join("%s=%s" % (s["slot"], c["items"][s["item_index"]]["itm"])
                  for s in c["item_slots"]
                  if s["item_index"] is not None and s["item_index"] < len(c["items"]))
    return [c["cre"], g.id, c["version"], c["long_name"], c["short_name"], c["xp"], c["hp_max"],
            c["ac_natural"], c["thac0"], c["attacks"], "0x%04X" % c["animation_id"],
            nm.get(c["animation_id"], "?"), c["ea"], ids(g, "GENERAL").get(c["general"], "?"),
            ids(g, "RACE").get(c["race"], "?"), ids(g, "CLASS").get(c["class"], "?"),
            ids(g, "SPECIFIC").get(c["specific"], "?") if c.get("specific") else "",
            ids_g(g, "ALIGNMEN", "ALIGN").get(c["alignment"], "?"),
            ids(g, "FACTION").get(c.get("faction", 0), "?") if "faction" in c else "",
            ids(g, "TEAM").get(c.get("team", 0), "?") if "team" in c else "",
            "%d/%d/%d" % (c["level1"], c["level2"], c["level3"]), c["str"], c["int"], c["wis"],
            c["dex"], c["con"], c["cha"], saves, res,
            ";".join("%s L%d" % (s["spl"], s["level"]) for s in c["known_spells"]),
            ";".join(s["spl"] for s in c["memorized"] if s["memorised"]),
            ";".join("%s x%d" % (it["itm"], it["qty"][0]) for it in c["items"]),
            eq,
            ";".join("op%d %s p1=%d p2=%d t=%d%s" % (e["opcode"],
                    opcodes.load().get(e["opcode"], {}).get("name", "?"),
                    e["param1"], e["param2"], e["timing"],
                    " ref=" + e["ref"] if e.get("ref") else "")
                    for e in c["effects"] if "error" not in e),
            ";".join(s for s in c["scripts"] if s), c["dialog"], c["death_variable"],
            "0x%08X" % c["flags"]]


def check(g):
    problems = []
    rows = {}
    n = 0
    for name, _ in g.names("CRE"):
        c = parse(g, name)
        n += 1
        if c is None:
            problems.append("%s: not a CRE file" % name)
            continue
        if c.get("error"):
            problems.append("%s: %s" % (name, c["error"]))
            continue
        if c["version"] != "V1.0":
            problems.append("%s: version %s (parsed with the V1.0 layout)" % (name, c["version"]))
        # section sanity (sizes: known 12, memorization 16, memorized 12, items 20)
        d = g.read(name, "CRE")
        for sec, off, cnt, size in (("known", 0x2A0, 0x2A4, 12), ("memorization", 0x2A8, 0x2AC, 16),
                                    ("memorized", 0x2B0, 0x2B4, 12), ("items", 0x2BC, 0x2C0, 20)):
            o, k = struct.unpack_from("<II", d, off), struct.unpack_from("<I", d, cnt)[0]
            o = o[0]
            if o and o + k * size > len(d):
                problems.append("%s: %s section runs past the file" % (name, sec))
        eo, ec = struct.unpack_from("<II", d, 0x2C4)
        esize = 0x30 if d[0x33] == 0 else 0x108
        if eo and eo + ec * esize > len(d):
            problems.append("%s: effects section runs past the file" % name)
        so = struct.unpack_from("<I", d, 0x2B8)[0]
        io2 = struct.unpack_from("<I", d, 0x2BC)[0]
        if so and 0 < io2 - so <= 114 and so + (io2 - so) > len(d):
            problems.append("%s: item slots run past the file (off %d, items off %d, len %d)"
                            % (name, so, io2, len(d)))
        rows[name] = c
    # cross-check against the seed index (independent earlier extraction)
    seed = os.path.join(OUT, "creatures", CRE_DIR.get(g.id, ""), "creature_seed.csv")
    mism = 0
    if os.path.exists(seed):
        for r in csv.DictReader(open(seed, newline="", encoding="utf-8")):
            c = rows.get(r["cre"])
            if not c or c.get("error"):
                continue
            pairs = [("long_name", str(c["long_name"])), ("short_name", str(c["short_name"])),
                     ("animation_id", "0x%04X" % c["animation_id"]), ("xp_value", str(c["xp"])),
                     ("max_hp", str(c["hp_max"])), ("ac_natural", str(c["ac_natural"])),
                     ("thac0", str(c["thac0"])), ("attacks_raw", str(c["attacks"]))]
            for k, v in pairs:
                if r.get(k) is not None and r[k] != v:
                    problems.append("%s: seed %s=%r cre.py=%r" % (r["cre"], k, r[k], v))
                    mism += 1
    for p_ in problems:
        print(p_)
    print("check: %d CREs parsed, %d problems (%d seed mismatches)" % (n, len(problems), mism))
    return problems


def deps(g, name):
    c = parse(g, name)
    if c is None or c.get("error"):
        sys.exit("%s: %s" % (name, c and c.get("error") or "not found"))
    refs = []
    add = lambda kind, ref: refs.append((kind, ref, bool(g.where(ref, kind)) if ref and ref != "NONE" else None))
    for s in c["scripts"]:
        add("BCS", s)
    add("DLG", c["dialog"])
    add("BAM", c["portrait_large"])
    add("BMP", c["portrait_small"])
    for s in c["known_spells"]:
        add("SPL", s["spl"])
    for s in c["memorized"]:
        add("SPL", s["spl"])
    for it in c["items"]:
        add("ITM", it["itm"])
    for e in c["effects"]:
        if e.get("ref"):
            add("SPL/ITM/EFF", e["ref"])
    anim_ini = g.text("%04X" % c["animation_id"], "INI")
    if anim_ini:
        refs.append(("INI", "%04X.INI (animation)" % c["animation_id"], True))
        from spawn import parse_ini
        sec = dict((s.lower(), dict(kv)) for s, kv, _ in parse_ini(anim_ini))
        kind = next((s for s in sec if s not in ("general", "sounds")), "")
        ref = sec.get(kind, {}).get("resref", "").upper()
        if ref:
            for b, _ in g.names("BAM"):
                if b.upper().startswith(ref):
                    add("BAM", b)
    seen = set()
    print("// %s direct references (%s)" % (name, g.id))
    for kind, ref, exists in refs:
        if not ref or ref == "NONE" or (kind, ref) in seen:
            continue
        seen.add((kind, ref))
        print("  %-10s %-10s %s" % (kind, ref, {True: "exists", False: "MISSING", None: "-"}[exists]))


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode = argv[0]
    game = "pstee_clean"
    rest = argv[1:]
    if rest and rest[-1] in CRE_DIR and mode != "all":
        game, rest = rest[-1], rest[:-1]
    g = Game(game)
    if mode == "dump":
        for name in rest:
            print(dump(parse(g, name.upper()), g))
            print()
    elif mode == "all":
        game = argv[1] if len(argv) > 1 and argv[1] in CRE_DIR else "pstee_clean"
        g = Game(game)
        cdir = os.path.join(CACHE, game)
        os.makedirs(cdir, exist_ok=True)
        rows = []
        for name, _ in g.names("CRE"):
            c = parse(g, name)
            if c is None or c.get("error"):
                continue
            with open(os.path.join(cdir, name.upper() + ".json"), "w", encoding="utf-8") as f:
                json.dump(c, f, ensure_ascii=False)
            rows.append(row(c, g))
        path = os.path.join(OUT, "creatures", CRE_DIR[game], "cre_full.csv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEAD)
            w.writerows(rows)
        print("%d CREs -> %s and .cache/cre/%s/" % (len(rows), path, game))
    elif mode == "check":
        sys.exit(1 if check(g) else 0)
    elif mode == "deps":
        deps(g, rest[0].upper())
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])