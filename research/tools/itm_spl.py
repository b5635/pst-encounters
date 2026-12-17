"""itm_spl.py — ITM, SPL, EFF, VVC with every reference, for full creature dependency chains.

  python -I itm_spl.py dump NAME... [GAME]    readable dump (ITM/SPL/EFF/VVC, auto-detected)
  python -I itm_spl.py all [GAME]             every ITM+SPL -> .cache/itm_spl/<GAME>/NAME.json
                                              and items_spells/<sub>/itm_spl_index.csv
  python -I itm_spl.py check [GAME]           parse everything, report odd files and missing refs
  python -I itm_spl.py deps NAME [GAME]       dependency chain: creature -> its items/spells -> refs
  python -I itm_spl.py unnamed [GAME]         Q12: SPLs with no name string and what they look like

Layouts (IESDP _data/file_formats, VERIFIED against known PST files):
  ITM V1: 114-byte header, 56-byte extended headers (abilities), 48-byte feature blocks.
  SPL V1: 114-byte header, 40-byte extended headers, 48-byte feature blocks (same as ITM's);
          casting-FB offset at 0x6E is a WORD, unlike the ITM FB offset.
  EFF V2.0 standalone: 8-byte header, then opcode@0x10, target@0x14, power@0x18, param1@0x1C,
          param2@0x20, timing word@0x24, duration@0x28, probability@0x2C/0x2E, resource@0x30.
          (CRE-embedded effects are this minus 8 — matches cre.py and the Forever anchors.)
  VVC V1.0: fixed 0x1EC bytes: BAM@0x08, palette@0x44, sequences@0x68/0x6C/0x70/0x90,
          WAVC sounds@0x78/0x80/0x94.
  PRO V1.0: no table in the IESDP data; only signature checked here (stage 8.1 / Q3).
Feature block (48 bytes, ITM and SPL): opcode word@0x00, target char@0x02, power char@0x03,
  param1@0x04, param2@0x08, timing char@0x0C, dispel char@0x0D, duration@0x0E, prob1/prob2
  chars@0x12/0x13, resource resref@0x14, dice/max level@0x1C, dice/min level@0x20,
  save type@0x24, save bonus@0x28, stacking@0x2C.
"""
import csv, json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr
import opcodes

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "itm_spl")
SUB = {"pstee_clean": "planescape", "pstee": "planescape", "pstee_sandbox": "planescape",
       "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}

ITMTYPES = None


def itm_types():
    global ITMTYPES
    if ITMTYPES is None:
        ITMTYPES = {}
        p = os.path.join(OUT, "iesdp-master", "_data", "file_formats", "item_types.yml")
        if os.path.exists(p):
            code = None
            for line in open(p, encoding="utf-8"):
                m = re.match(r"- code: '(0x[0-9a-f]+)'", line)
                if m:
                    code = int(m.group(1), 16)
                m = re.match(r"\s+type: (.*)", line)
                if m and code is not None:
                    ITMTYPES[code] = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    return ITMTYPES


SPLTYPES = {0: "Special", 1: "Wizard", 2: "Priest", 3: "Psionic", 4: "Innate", 5: "Bard song"}
PST_CAST_GFX = {35: "Abjuration", 36: "Alteration", 37: "Conjuration", 38: "Enchantment",
                39: "Divination", 40: "Illusion", 41: "Invocation", 42: "Necromancy",
                44: "Special (Innate) Skill"}
ITM_FLAGS0 = {0: "unsellable", 1: "two-handed", 2: "droppable", 3: "displayable", 4: "cursed",
              5: "no-scribe", 6: "magical", 7: "left-handed"}
ITM_FLAGS1 = {0: "silver", 1: "cold-iron", 2: "off-hand", 3: "conversable",
              5: "forbid-off-hand", 6: "usable-in-inventory", 7: "adamantine"}
ATK_TYPES = {0: "none", 1: "melee", 2: "ranged", 3: "magical", 4: "launcher"}
EXT_LOC = {0: "none", 1: "weapon", 2: "spell", 3: "item", 4: "innate"}
EXT_TARGET = {0: "invalid", 1: "living actor", 2: "inventory", 3: "dead actor",
              4: "point in range", 5: "caster", 6: "crash", 7: "caster (instant)"}
DAMAGE_TYPES = {0: "none/crush", 1: "piercing", 2: "crushing", 3: "slashing", 4: "missile",
                5: "fist", 6: "pierce/crush", 7: "pierce/slash", 8: "crush/slash", 9: "blunt missile"}
OPN = None


def opn():
    global OPN
    if OPN is None:
        OPN = opcodes.load()
    return OPN


def rs(d, o):
    return cstr(d[o:o + 8]).upper()


def fb_parse(d, off, n):
    out = []
    for k in range(n):
        rec = d[off + k * 48: off + (k + 1) * 48]
        if len(rec) < 48:
            out.append({"error": "truncated FB %d" % k})
            break
        e = {"opcode": struct.unpack_from("<H", rec, 0)[0],
             "target": rec[2], "power": rec[3],
             "param1": struct.unpack_from("<I", rec, 4)[0],
             "param2": struct.unpack_from("<I", rec, 8)[0],
             "timing": rec[0xC], "dispel": rec[0xD],
             "duration": struct.unpack_from("<I", rec, 0xE)[0],
             "prob1": rec[0x12], "prob2": rec[0x13],
             "res": rs(rec, 0x14)}
        out.append(e)
    return out


def parse_itm(g, name):
    d = g.read(name, "ITM")
    if not d or d[:4] != b"ITM ":
        return None
    h = lambda o: struct.unpack_from("<H", d, o)[0]
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    c = {"res": name, "type": "ITM", "version": d[4:8].decode("latin1").strip(),
         "name_unid": g.tlk(i(0x08)), "name_id": g.tlk(i(0x0C)) if i(0x0C) != 0xFFFFFFFF else "",
         "drop_or_replace": rs(d, 0x10), "flags": i(0x18),
         "itemtype": h(0x1C), "itemtype_name": itm_types().get(h(0x1C), "?"),
         "usability": d[0x1E:0x22].hex(), "animation": d[0x22:0x24].decode("latin1").strip(),
         "min_level": h(0x24), "min_str": h(0x26), "price": i(0x34), "stack": h(0x38),
         "icon": rs(d, 0x3A), "lore": h(0x42), "ground_icon": rs(d, 0x44), "weight": i(0x4C),
         "desc_unid": g.tlk(i(0x50)), "desc_id": g.tlk(i(0x54)) if i(0x54) != 0xFFFFFFFF else "",
         "desc_icon": rs(d, 0x58), "enchantment": i(0x60),
         "ext_offset": i(0x64), "ext_count": h(0x68),
         "fb_offset": i(0x6A), "fb_index": h(0x6E), "fb_count": h(0x70)}
    exts = []
    for k in range(c["ext_count"]):
        rec = d[c["ext_offset"] + k * 56: c["ext_offset"] + (k + 1) * 56]
        if len(rec) < 56:
            exts.append({"error": "truncated ext %d" % k})
            break
        e = {"attack_type": rec[0], "attack_name": ATK_TYPES.get(rec[0], "?"),
             "id_req": rec[1], "location": rec[2], "location_name": EXT_LOC.get(rec[2], "?"),
             "use_icon": rs(rec, 4), "target": rec[0xC], "target_name": EXT_TARGET.get(rec[0xC], "?"),
             "target_count": rec[0xD], "range": struct.unpack_from("<H", rec, 0xE)[0],
             "launcher": rec[0x10], "speed_factor": rec[0x12],
             "thac0_bonus": struct.unpack_from("<h", rec, 0x14)[0],
             "dice_sides": rec[0x16], "school": rec[0x17], "dice_thrown": rec[0x18],
             "secondary": rec[0x19], "damage_bonus": struct.unpack_from("<H", rec, 0x1A)[0],
             "damage_type": struct.unpack_from("<H", rec, 0x1C)[0],
             "fb_count": struct.unpack_from("<H", rec, 0x1E)[0],
             "fb_index": struct.unpack_from("<H", rec, 0x20)[0],
             "max_charges": struct.unpack_from("<H", rec, 0x22)[0],
             "depletion": struct.unpack_from("<H", rec, 0x24)[0],
             "flags": struct.unpack_from("<I", rec, 0x26)[0],
             "projectile": struct.unpack_from("<H", rec, 0x2A)[0],
             "melee_anim": list(struct.unpack_from("<3H", rec, 0x2C)),
             "arrow": struct.unpack_from("<H", rec, 0x32)[0],
             "bolt": struct.unpack_from("<H", rec, 0x34)[0],
             "bullet": struct.unpack_from("<H", rec, 0x36)[0]}
        e["damage_name"] = DAMAGE_TYPES.get(e["damage_type"], "?")
        # fb_index is an index in 48-byte units into the FB segment at fb_offset
        # (VERIFIED: all 729 header and 425 ability FB groups in PST fit the file under
        # fb_offset + index*48 + count*48; the byte-offset reading never wins)
        e["feature_blocks"] = fb_parse(d, c["fb_offset"] + e["fb_index"] * 48, e["fb_count"])
        exts.append(e)
    c["ext_headers"] = exts
    c["equip_feature_blocks"] = fb_parse(d, c["fb_offset"] + c["fb_index"] * 48, c["fb_count"])
    c["feature_blocks"] = c["equip_feature_blocks"]
    return c


def parse_spl(g, name):
    d = g.read(name, "SPL")
    if not d or d[:4] != b"SPL ":
        return None
    h = lambda o: struct.unpack_from("<H", d, o)[0]
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    c = {"res": name, "type": "SPL", "version": d[4:8].decode("latin1").strip(),
         "name_unid": g.tlk(i(0x08)),
         "name_id": g.tlk(i(0x0C)) if i(0x0C) != 0xFFFFFFFF else "",
         "completion_sound": rs(d, 0x10), "flags": i(0x18),
         "spell_type": h(0x1C), "spell_type_name": SPLTYPES.get(h(0x1C), "?"),
         "exclusion": i(0x1E), "casting_graphics": h(0x22),
         "school": d[0x25], "secondary": d[0x27],
         "spell_level": i(0x34), "book_icon": rs(d, 0x3A),
         "desc_unid": g.tlk(i(0x50)),
         "ext_offset": i(0x64), "ext_count": h(0x68),
         "fb_table_offset": i(0x6A), "cast_fb_offset": h(0x6E), "cast_fb_count": h(0x70)}
    if g.id.startswith("pstee") and c["casting_graphics"] in PST_CAST_GFX:
        c["casting_graphics_name"] = PST_CAST_GFX[c["casting_graphics"]]
    exts = []
    for k in range(c["ext_count"]):
        rec = d[c["ext_offset"] + k * 40: c["ext_offset"] + (k + 1) * 40]
        if len(rec) < 40:
            exts.append({"error": "truncated ext %d" % k})
            break
        e = {"form": rec[0], "friendly": bool(rec[1] & 4),
             "location": struct.unpack_from("<H", rec, 2)[0],
             "icon": rs(rec, 4), "target": rec[0xC], "target_name": EXT_TARGET.get(rec[0xC], "?"),
             "target_count": rec[0xD],
             "range": struct.unpack_from("<H", rec, 0xE)[0],
             "level_required": struct.unpack_from("<H", rec, 0x10)[0],
             "casting_time": struct.unpack_from("<H", rec, 0x12)[0],
             "times_per_day": struct.unpack_from("<H", rec, 0x14)[0],
             "fb_count": struct.unpack_from("<H", rec, 0x1E)[0],
             "fb_offset": struct.unpack_from("<H", rec, 0x20)[0],
             "projectile": struct.unpack_from("<H", rec, 0x26)[0]}
        e["location_name"] = EXT_LOC.get(e["location"], "?")
        # SPL fb_offset is an absolute byte offset into the file
        # (VERIFIED: all 531 ability and 42 casting FB groups in PST fit under offset + count*48)
        e["feature_blocks"] = fb_parse(d, e["fb_offset"], e["fb_count"])
        exts.append(e)
    c["ext_headers"] = exts
    c["feature_blocks"] = fb_parse(d, c["cast_fb_offset"], c["cast_fb_count"])
    return c


def parse_eff(g, name):
    d = g.read(name, "EFF")
    if not d or d[:8] != b"EFF V2.0":
        return None
    h = lambda o: struct.unpack_from("<H", d, o)[0]
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    return {"res": name, "type": "EFF", "version": d[4:8].decode("latin1").strip(),
            "opcode": i(0x10), "target": i(0x14), "power": i(0x18),
            "param1": i(0x1C), "param2": i(0x20), "timing": h(0x24),
            "duration": i(0x28), "prob1": h(0x2C), "prob2": h(0x2E), "resource": rs(d, 0x30)}


def parse_vvc(g, name):
    d = g.read(name, "VVC")
    if not d or d[:4] != b"VVC ":
        return None
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    return {"res": name, "type": "VVC", "version": d[4:8].decode("latin1").strip(),
            "bam": rs(d, 0x08), "palette": rs(d, 0x44),
            "seq_intro": i(0x68), "seq_duration": i(0x6C), "seq_current": i(0x70), "seq_end": i(0x90),
            "wavc1": rs(d, 0x78), "wavc2": rs(d, 0x80), "wavc3": rs(d, 0x94),
            "name": cstr(d[0x60:0x68]).strip()}


def parse(g, name, ext=None):
    if ext:
        return {"ITM": parse_itm, "SPL": parse_spl, "EFF": parse_eff, "VVC": parse_vvc}[ext](g, name)
    for fn, e in ((parse_itm, "ITM"), (parse_spl, "SPL"), (parse_eff, "EFF"), (parse_vvc, "VVC")):
        c = fn(g, name)
        if c:
            return c
    return None


def dump(c, g):
    L = []
    p = L.append
    p("// %s  %s  %s" % (c["res"], c["type"], c["version"]))
    if c["type"] == "ITM":
        p("names: %r / %r" % (c["name_unid"], c["name_id"]))
        p("type %s (%s)  anim %r  flags 0x%08X (%s)" %
          (hex(c["itemtype"]), c["itemtype_name"], c["animation"], c["flags"],
           ",".join(ITM_FLAGS0[b] for b in sorted(ITM_FLAGS0) if c["flags"] & (1 << b)) or "-"))
        p("price %d  weight %d  stack %d  min level %d  lore %d" %
          (c["price"], c["weight"], c["stack"], c["min_level"], c["lore"]))
        p("icons: %s / ground %s / desc %s   drop-or-replace: %s" %
          (c["icon"], c["ground_icon"], c["desc_icon"], c["drop_or_replace"] or "-"))
        for k, e in enumerate(c["ext_headers"]):
            if "error" in e:
                p("ability %d: %s" % (k, e["error"]))
                continue
            p("ability %d: %s as %s, target %s%s range %d, %dd%d+%d %s, thac0 %+d, speed %d, charges %d" %
              (k, e["attack_name"], e["location_name"], e["target_name"],
               " x%d" % e["target_count"] if e["target_count"] > 1 else "", e["range"],
               e["dice_thrown"], e["dice_sides"], e["damage_bonus"], e["damage_name"],
               e["thac0_bonus"], e["speed_factor"], e["max_charges"]))
            if e["fb_count"]:
                for fb in e["feature_blocks"]:
                    p("    fb: %s" % fb_line(fb))
        p("equipping feature blocks: %d" % c["fb_count"])
        for fb in c["equip_feature_blocks"]:
            p("    fb: %s" % fb_line(fb))
    elif c["type"] == "SPL":
        p("name: %r / %r" % (c["name_unid"], c["name_id"]))
        p("type %s, level %d, flags 0x%08X, casting gfx %d %s" %
          (c["spell_type_name"], c["spell_level"], c["flags"], c["casting_graphics"],
           c.get("casting_graphics_name", "")))
        p("book icon %s, completion sound %s" % (c["book_icon"], c["completion_sound"] or "-"))
        for k, e in enumerate(c["ext_headers"]):
            if "error" in e:
                p("ext %d: %s" % (k, e["error"]))
                continue
            p("ext %d: location %s%s, target %s%s, range %d, cast %d/10 round, %d/day, lvl %d, %d fbs at %d" %
              (k, e["location_name"], " friendly" if e["friendly"] else "", e["target_name"],
               " x%d" % e["target_count"] if e["target_count"] > 1 else "", e["range"],
               e["casting_time"], e["times_per_day"], e["level_required"], e["fb_count"], e["fb_offset"]))
        p("casting feature blocks: %d at %d" % (c["cast_fb_count"], c["cast_fb_offset"]))
        for fb in c["feature_blocks"]:
            p("    fb: %s" % fb_line(fb))
    elif c["type"] == "EFF":
        nm = opn().get(c["opcode"], {}).get("name", "?")
        p("opcode %d %s  target %d  power %d  p1 %d  p2 %d  timing %d  duration %d  res %s" %
          (c["opcode"], nm, c["target"], c["power"], c["param1"], c["param2"],
           c["timing"], c["duration"], c["resource"] or "-"))
    elif c["type"] == "VVC":
        p("bam %s  palette %s  wavcs %s/%s/%s  seqs %d/%d/%d/%d" %
          (c["bam"], c["palette"], c["wavc1"], c["wavc2"], c["wavc3"],
           c["seq_intro"], c["seq_duration"], c["seq_current"], c["seq_end"]))
    return "\n".join(L)


def fb_line(fb):
    if "error" in fb:
        return fb["error"]
    nm = opn().get(fb["opcode"], {}).get("name", "?")
    return "op %-4d %-38s tgt %d p1 %d p2 %d timing %d dur %d res %s" % (
        fb["opcode"], nm[:38], fb["target"], fb["param1"], fb["param2"],
        fb["timing"], fb["duration"], fb["res"] or "-")


def refs_of(c, g):
    """All resource references a parsed ITM/SPL contains, with existence."""
    refs = []
    def add(kind, ref, kinds=None):
        if not ref or ref == "NONE":
            return
        if kinds is None:
            kinds = [kind]
        exists = any(g.where(ref, k) for k in kinds)
        refs.append((kind, ref, exists))
    if c["type"] == "ITM":
        for r in (c["icon"], c["ground_icon"], c["desc_icon"]):
            add("BAM", r)
        add("ITM/WAV", c["drop_or_replace"], ["ITM", "WAV"])
        for e in c["ext_headers"]:
            if "error" in e:
                continue
            add("BAM", e["use_icon"])
    elif c["type"] == "SPL":
        add("WAV", c["completion_sound"])
        add("BAM", c["book_icon"])
        for e in c["ext_headers"]:
            if "error" in e:
                continue
            add("BAM", e["icon"])
    return refs


CSV_HEAD = ["res", "game", "type", "version", "name", "itemtype", "spell_type", "level",
            "price", "weight", "stack", "icon", "ext_count", "abilities", "refs", "problems"]


def row(c, g):
    problems = [e.get("error", "") for e in c.get("ext_headers", []) if "error" in e]
    if c["type"] == "ITM":
        name = c["name_unid"] or c["name_id"]
        ab = []
        for e in c["ext_headers"]:
            if "error" in e:
                continue
            ab.append("%s/%s %dd%d+%d %s thac0%+d ch%d" %
                      (e["attack_name"], e["location_name"], e["dice_thrown"], e["dice_sides"],
                       e["damage_bonus"], e["damage_name"], e["thac0_bonus"], e["max_charges"]))
        refs = sorted({r for _, r, _ in refs_of(c, g) if r and r != "NONE"})
        return [c["res"], g.id, "ITM", c["version"], name, c["itemtype_name"], "", "",
                c["price"], c["weight"], c["stack"], c["icon"], c["ext_count"],
                "; ".join(ab), ";".join(refs), ";".join(problems)]
    name = c["name_unid"] or c["name_id"]
    ab = []
    for e in c["ext_headers"]:
        if "error" in e:
            continue
        ab.append("%s tgt=%s rng=%d cast=%d/day=%d" %
                  (e["location_name"], e["target_name"], e["range"], e["casting_time"], e["times_per_day"]))
    refs = sorted({r for _, r, _ in refs_of(c, g) if r and r != "NONE"})
    return [c["res"], g.id, "SPL", c["version"], name, "", c["spell_type_name"], c["spell_level"],
            "", "", "", c["book_icon"], c["ext_count"], "; ".join(ab), ";".join(refs),
            ";".join(problems)]


def check(g):
    problems = []
    n = {"ITM": 0, "SPL": 0, "EFF": 0, "VVC": 0}
    missing = {}
    for ext in ("ITM", "SPL"):
        for name, _ in g.names(ext):
            d = g.read(name, ext)
            if d and d[:8].decode("latin1").strip() not in ("%s V1" % ext, "%s V1.1" % ext):
                problems.append("%s.%s: odd signature %r" % (name, ext, d[:8]))
            c = parse(g, name, ext)
            n[ext] += 1
            if not c:
                continue
            if c.get("error"):
                continue
            for kind, ref, exists in refs_of(c, g):
                if exists is False:
                    missing.setdefault("%s.%s" % (name, ext), []).append("%s %s" % (kind, ref))
            for e in c.get("ext_headers", []):
                if "error" in e:
                    problems.append("%s.%s: %s" % (name, ext, e["error"]))
            if c["type"] == "ITM" and c["fb_offset"] + c["fb_count"] * 48 > len(d):
                problems.append("%s.ITM: equipping FBs run past the file" % name)
            if c["type"] == "SPL" and c["cast_fb_offset"] + c["cast_fb_count"] * 48 > len(d):
                problems.append("%s.SPL: casting FBs run past the file" % name)
    for name, _ in g.names("EFF"):
        if parse(g, name, "EFF"):
            n["EFF"] += 1
    for name, _ in g.names("VVC"):
        if parse(g, name, "VVC"):
            n["VVC"] += 1
    for k, v in list(missing.items())[:20]:
        print("%s: missing %s" % (k, ", ".join(v)))
    if len(missing) > 20:
        print("... and %d more files with missing refs" % (len(missing) - 20))
    for p_ in problems:
        print(p_)
    print("check: %d ITM, %d SPL, %d EFF, %d VVC parsed; %d files reference missing resources; %d layout problems"
          % (n["ITM"], n["SPL"], n["EFF"], n["VVC"], len(missing), len(problems)))
    return problems


def deps(g, name):
    c = None
    for ext in ("CRE", "ITM", "SPL", "EFF", "VVC"):
        c = parse(g, name, None if ext == "CRE" else ext) if ext != "CRE" else None
        if c:
            break
    if c is None:
        import cre
        cc = cre.parse(g, name)
        if not cc:
            sys.exit("%s: not found" % name)
        print("// %s (CRE) full chain" % name)
        seen = set()
        def walk_spells(spells, depth):
            for s in spells:
                spl = s if isinstance(s, str) else s.get("spl", "")
                if not spl or spl in seen:
                    continue
                seen.add(spl)
                sc = parse(g, spl, "SPL")
                if not sc:
                    print("  %sSPL %s MISSING" % ("  " * depth, spl))
                    continue
                print("  %sSPL %s %r (%s)" % ("  " * depth, spl, sc["name_unid"], sc["spell_type_name"]))
                for kind, ref, exists in refs_of(sc, g):
                    if ref and ref != "NONE":
                        print("  %s  %s %s %s" % ("  " * depth, kind, ref,
                              {True: "exists", False: "MISSING", None: "-"}[exists]))
                for e in sc.get("ext_headers", []):
                    if "error" in e:
                        continue
                    for fb in e.get("feature_blocks", []):
                        if fb.get("res"):
                            print("  %s  fb op%d res %s %s" % ("  " * (depth + 1), fb["opcode"], fb["res"],
                                  "exists" if g.where(fb["res"], "BAM") or g.where(fb["res"], "SPL")
                                  or g.where(fb["res"], "ITM") or g.where(fb["res"], "WAV") or g.where(fb["res"], "EFF") else "MISSING"))
        walk_spells(cc["known_spells"] + cc["memorized"], 1)
        for it in cc["items"]:
            itm = it["itm"]
            if itm in seen:
                continue
            seen.add(itm)
            ic = parse(g, itm, "ITM")
            if not ic:
                print("  ITM %s MISSING" % itm)
                continue
            print("  ITM %s %r (%s)" % (itm, ic["name_unid"], ic["itemtype_name"]))
            for kind, ref, exists in refs_of(ic, g):
                if ref and ref != "NONE":
                    print("    %s %s %s" % (kind, ref, {True: "exists", False: "MISSING", None: "-"}[exists]))
            for e in ic.get("ext_headers", []):
                if "error" in e:
                    continue
                for fb in e.get("feature_blocks", []):
                    if fb.get("res"):
                        print("    fb op%d res %s" % (fb["opcode"], fb["res"]))
        return
    print("// %s (%s)" % (name, c["type"]))
    print(dump(c, g))
    for kind, ref, exists in refs_of(c, g):
        if ref and ref != "NONE":
            print("  ref: %s %s %s" % (kind, ref, {True: "exists", False: "MISSING", None: "-"}[exists]))


def unnamed(g):
    n = 0
    print("// %s SPLs with no name string (Q12)" % g.id)
    for name, _ in g.names("SPL"):
        c = parse(g, name, "SPL")
        if not c:
            continue
        if c["name_unid"] or c["name_id"]:
            continue
        n += 1
        d = g.read(name, "SPL")
        sr = struct.unpack_from("<I", d, 0x08)[0]
        if n <= 25:
            print("  %-10s strref=%-10d type=%-8s lvl=%d ext=%d castfb=%d" %
                  (name, sr, c["spell_type_name"], c["spell_level"], c["ext_count"], c["cast_fb_count"]))
    print("total: %d" % n)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode = argv[0]
    game = "pstee_clean"
    rest = argv[1:]
    if rest and rest[-1] in SUB and mode in ("dump", "deps", "check", "unnamed"):
        game, rest = rest[-1], rest[:-1]
    g = Game(game)
    if mode == "dump":
        for name in rest:
            c = parse(g, name.upper())
            print(dump(c, g) if c else "%s: not an ITM/SPL/EFF/VVC" % name)
            print()
    elif mode == "all":
        game = argv[1] if len(argv) > 1 and argv[1] in SUB else "pstee_clean"
        g = Game(game)
        cdir = os.path.join(CACHE, game)
        os.makedirs(cdir, exist_ok=True)
        rows = []
        for ext in ("ITM", "SPL"):
            for name, _ in g.names(ext):
                c = parse(g, name, ext)
                if not c:
                    continue
                with open(os.path.join(cdir, name.upper() + ".json"), "w", encoding="utf-8") as f:
                    json.dump(c, f, ensure_ascii=False)
                rows.append(row(c, g))
        path = os.path.join(OUT, "items_spells", SUB[game], "itm_spl_index.csv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEAD)
            w.writerows(rows)
        print("%d files -> %s and .cache/itm_spl/%s/" % (len(rows), path, game))
    elif mode == "check":
        sys.exit(1 if check(g) else 0)
    elif mode == "deps":
        deps(g, rest[0].upper())
    elif mode == "unnamed":
        unnamed(g)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])