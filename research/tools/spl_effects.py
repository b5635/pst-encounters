"""spl_effects.py — opcode-level effects of every SPL in a game (stage 8, SPL opcode derivation).

  python -I spl_effects.py build [GAME]    every SPL -> items_spells/<sub>/spl_effects.csv
                                           (one row per feature block; spell fields repeat)
  python -I spl_effects.py show NAME       one spell, every extended header and block, decoded
  python -I spl_effects.py check [GAME]    validation: engine anchors, opcode game flags,
                                           projectile field vs PROJECTL.IDS vs .PRO files

Layout (IESDP _data/file_formats/spl_v1 + itm_v1/feature_block.yml, all offsets VERIFIED
against PST:EE files — see research/technical/resource_formats/formats.md):
  SPL header 114 B:  name@0x08 strref, flags@0x18, type@0x1C, school@0x25, min caster level@0x24,
                     level@0x34, ext offset@0x64, ext count@0x68, cast-FB offset@0x6E, count@0x70
  extended header 40 B: location@0x02, target@0x0C, target_count@0x0D, range@0x0E,
                     level_req@0x10, casting_time@0x12 (tenths of a round), fb_count@0x1E,
                     fb_offset@0x20 (absolute), projectile@0x26 (PROJECTL.IDS index)
  feature block 48 B:  opcode@0x00, target@0x02, power@0x03, p1@0x04, p2@0x08, timing@0x0C,
                     dispel@0x0D, duration@0x0E, prob1@0x12, prob2@0x13, res@0x14,
                     dice/maxlvl@0x1C, minlvl@0x20, save_type@0x24, save_bonus@0x28

Reuses itm_spl.py parsing (same directory). Opcode names from opcodes.py cache (IESDP _opcodes).
"""
import csv, os, re, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ie  # noqa: E402
import itm_spl  # noqa: E402
import opcodes  # noqa: E402

TIMING = {0: "instant/limited", 1: "instant/permanent", 2: "instant/while equipped",
          3: "delay/limited", 4: "delay/permanent", 5: "delay/while equipped",
          6: "limited after duration", 7: "permanent after duration", 8: "equipped after duration",
          9: "instant/permanent after death", 10: "instant/limited", 4096: "absolute duration"}
SAVE_BITS = {0: "spells", 1: "breath", 2: "paralyze/poison/death", 3: "wands", 4: "petrify/polymorph"}
SPL_TYPE = {0: "special", 1: "wizard", 2: "priest", 3: "psionic", 4: "innate", 5: "bard song"}
HDR_FLAGS = {0: "not in combat", 9: "breaks sanctuary/invisibility", 10: "hostile",
             13: "outdoors only", 16: "castable when silenced", 24: "can target invisible",
             25: "ignore difficulty"}


def projectl(g):
    """PROJECTL.IDS id -> resref map, and the set of PRO resource names."""
    t = g.text("PROJECTL", "IDS") or ""
    ids = {}
    for line in t.splitlines():
        m = re.match(r"\s*(\d+)\s+(\S+)", line)
        if m:
            ids[int(m.group(1))] = m.group(2).lower()
    pros = {n.lower() for n, e in g.names("PRO")}
    return ids, pros


def fb_extra(rec):
    """The FB fields itm_spl.fb_parse skips: dice/maxlvl, minlvl, save type/bonus."""
    return {"dice_maxlvl": struct.unpack_from("<I", rec, 0x1C)[0],
            "minlvl": struct.unpack_from("<I", rec, 0x20)[0],
            "save_type": struct.unpack_from("<I", rec, 0x24)[0],
            "save_bonus": struct.unpack_from("<I", rec, 0x28)[0]}


def spell_rows(g, name, ids, pros):
    """All feature-block rows of one SPL. Returns (rows, problems)."""
    c = itm_spl.parse_spl(g, name)
    if not c:
        return [], [f"{name}: not found or bad signature"]
    problems = []
    d = g.read(name, "SPL")
    # ForceSpell gate = ext0 level_required (VERIFIED via TBC 10.2 anchors; main header 0x24 unused)
    min_lvl = c["ext_headers"][0]["level_required"] if c["ext_headers"] else d[0x24]
    hdr_flags = c["flags"]
    rows = []

    def emit(ext_idx, blk_idx, fb, rec):
        op = fb["opcode"]
        meta = opcodes.load().get(op, {})
        proj = ""
        proj_pro = ""
        if ext_idx is not None:
            pv = exts[ext_idx]["projectile"]
            # VERIFIED: SPL ext+0x26 stores PROJECTL.IDS number + 1 (same off-by-one as BG2,
            # IESDP spl_v1 ext header note). 7 exact spell-name matches confirm for PSTEE:
            # SPWI101 24->23 spwi101, SPWI108 222->221 spwi108, SPWI212 218->217 spwi212,
            # SPWI603 231->230 spwi603, SPWI406 228->227 spwi406, SPWI604 246->245 spwi604,
            # SPWI010 299->298 spwi010. proj 0/1 = no projectile (sentinel).
            if pv and pv > 1:
                eid = pv - 1
                ename = ids.get(eid, "?")
                proj = f"{pv}->{eid}:{ename}"
                proj_pro = ("yes" if ename in pros else "no") if ename != "?" else "no-ids"
            else:
                proj = f"{pv}:none"
        x = exts[ext_idx] if ext_idx is not None else {"target": "", "range": "", "casting_time": "",
                                                        "level_required": ""}
        ex = fb_extra(rec)
        rows.append({
            "spell": name, "name": c["name_unid"], "spell_type": c["spell_type_name"],
            "spell_level": c["spell_level"], "school": c["school"],
            "min_caster_level": min_lvl, "hdr_flags": f"{hdr_flags:#x}",
            "ext": "cast" if ext_idx is None else ext_idx, "block": blk_idx,
            "opcode": op, "op_name": meta.get("name", "?"),
            "op_pstee": "1" if meta.get("pstee") else ("0" if meta else "uncached"),
            "op_pst": "1" if meta.get("pst") else "",
            "target": fb["target"], "power": fb["power"], "param1": fb["param1"], "param2": fb["param2"],
            "timing": fb["timing"], "timing_name": TIMING.get(fb["timing"], "?"),
            "dispel": fb["dispel"], "duration": fb["duration"],
            "prob1": fb["prob1"], "prob2": fb["prob2"], "res": fb["res"],
            "dice_maxlvl": ex["dice_maxlvl"], "fb_minlvl": ex["minlvl"],
            "save_type": f"{ex['save_type']:#x}", "save_bonus": ex["save_bonus"],
            "spell_target": x["target"], "spell_range": x["range"],
            "casting_time": x["casting_time"], "ext_level_req": x["level_required"],
            "projectile": proj, "projectile_pro": proj_pro,
        })

    exts = c["ext_headers"]
    dmap = d
    fbtab = c["fb_table_offset"]
    # VERIFIED (SPPR201 chain 1,3,5,...,45 + SPWI201 single-FB file): the extended-header
    # fb_offset and the header cast-FB offset are FB indices into the table at 0x6A,
    # NOT absolute file offsets (itm_spl.parse_spl treats them as absolute — wrong for SPL).
    for xi, x in enumerate(exts):
        if x.get("error"):
            problems.append(f"{name} ext {xi}: {x['error']}")
            continue
        rec0 = fbtab + x["fb_offset"] * 48
        fbs = itm_spl.fb_parse(d, rec0, x["fb_count"])
        for bi, fb in enumerate(fbs):
            if fb.get("error"):
                problems.append(f"{name} ext {xi} blk {bi}: {fb['error']}")
                continue
            rec = dmap[rec0 + bi * 48: rec0 + (bi + 1) * 48]
            emit(xi, bi, fb, rec)
    rec0 = fbtab + c["cast_fb_offset"] * 48
    fbs = itm_spl.fb_parse(d, rec0, c["cast_fb_count"])
    for bi, fb in enumerate(fbs):
        if fb.get("error"):
            problems.append(f"{name} cast blk {bi}: {fb['error']}")
            continue
        rec = dmap[rec0 + bi * 48: rec0 + (bi + 1) * 48]
        emit(None, bi, fb, rec)
    # opcode sanity: must exist in the IESDP cache; PST:EE range is 0-383 (RE, 3.2.2.0).
    # IESDP front-matter pst/pstee flags are curation, not engine support: opcodes used by
    # PST spells but flagged 0 there (op12 HP:Damage etc.) are an IESDP gap, not an anomaly.
    for r in rows:
        if r["op_pstee"] == "uncached":
            problems.append(f"{name}: opcode {r['opcode']} not in IESDP cache")
        elif r["opcode"] > 383:
            problems.append(f"{name}: opcode {r['opcode']} above PSTEE range 0-383")
    return rows, problems


def flag_gap_summary(rows):
    gaps = {}
    for r in rows:
        if r["op_pstee"] == "1" or r["op_pst"] == "1":
            continue
        if r["op_name"] != "?":
            gaps[r["opcode"]] = (r["op_name"], gaps.get(r["opcode"], ("", 0))[1] + 1)
    if gaps:
        print(f"{len(gaps)} opcodes used by PST spells but not flagged pst/pstee in IESDP front matter "
              f"(IESDP curation gap; the engine supports them — PST's own data uses them):")
        for op in sorted(gaps):
            print(f"  op{op}: {gaps[op][0]} ({gaps[op][1]} rows)")


def build(gid="pstee_clean"):
    g = ie.Game(gid)
    ids, pros = projectl(g)
    spls = sorted(n for n, e in g.names("SPL"))
    rows, problems = [], []
    for n in spls:
        r, p = spell_rows(g, n, ids, pros)
        rows.extend(r)
        problems.extend(p)
    outdir = os.path.normpath(os.path.join(HERE, "..", "items_spells", "planescape"))
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "spl_effects.csv")
    if rows:
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    print(f"{len(spls)} SPLs -> {len(rows)} feature-block rows -> {out}")
    ops = sorted({r["opcode"] for r in rows})
    print(f"distinct opcodes: {len(ops)}  range {ops[0]}-{ops[-1]}")
    flag_gap_summary(rows)
    print(f"{len(problems)} problems")
    for p in problems[:40]:
        print("  " + p)
    return rows, problems


def show(name, gid="pstee_clean"):
    g = ie.Game(gid)
    ids, pros = projectl(g)
    rows, problems = spell_rows(g, name, ids, pros)
    if not rows:
        print(f"{name}: no feature blocks found")
        return
    r0 = rows[0]
    print(f"{name}  {r0['name']!r}  {r0['spell_type']} lvl {r0['spell_level']} "
          f"min caster lvl {r0['min_caster_level']}  flags {r0['hdr_flags']}")
    for r in rows:
        print(f"  [{r['ext']}:{r['block']}] op{r['opcode']:<4} {r['op_name']:<38} "
              f"tgt{r['target']} pwr{r['power']} p1={r['param1']} p2={r['param2']} "
              f"timing={r['timing']}({r['timing_name']}) dur={r['duration']} "
              f"save={r['save_type']} res={r['res'] or '-'}"
              + (f" proj={r['projectile']} pro={r['projectile_pro']}" if r["ext"] != "cast" else ""))
    for p in problems:
        print("  ! " + p)


def check(gid="pstee_clean"):
    """Engine anchors from D:\\pst-ee-forever docs/TBC_RESEARCH.md (all VERIFIED there on 3.2.2.0)."""
    g = ie.Game(gid)
    ids, pros = projectl(g)
    ok = True

    def block_of(spl, opcode, want=None):
        rows, _ = spell_rows(g, spl, ids, pros)
        return [r for r in rows if r["opcode"] == opcode and (want is None or want(r))]

    # 1. Adder's Kiss SPWI201: op374, duration 3, delayed (TBC 11.1 "3 ticks out (type 7)";
    #    raw FB timing byte = 4 = Delay/Permanent — TBC's "type 7" is its own engine label)
    b = block_of("SPWI201", 374)
    print(f"SPWI201 op374 blocks: {len(b)}")
    for r in b:
        hit = r["timing"] == 4 and r["duration"] == 3
        ok &= hit
        print(f"   ext={r['ext']} timing={r['timing']} dur={r['duration']} -> "
              f"{'MATCH' if hit else 'NO MATCH'} (TBC: 3 ticks out)")
    # 2. Aid SPPR201: op369 dur 5 (per-level ext FBs), op174 dur 15 (casting FB) (TBC 11.2)
    b = block_of("SPPR201", 369)
    hit = len(b) == 23 and all(r["duration"] == 5 and r["timing"] == 4 for r in b)
    ok &= hit
    print(f"SPPR201 op369 (sparkle): {len(b)} blocks (TBC: 5 s delay) -> {'MATCH' if hit else 'NO MATCH'}")
    b = [r for r in block_of("SPPR201", 174) if r["ext"] == "cast"]
    hit = len(b) == 1 and b[0]["duration"] == 15
    ok &= hit
    print(f"SPPR201 op174 casting FB (sound): {len(b)} (TBC: 15 s later) -> {'MATCH' if hit else 'NO MATCH'}")
    # 3. Cloudkill SPWI501 / Cone of Cold SPWI502: min caster level 9 (TBC 10.2).
    #    VERIFIED: the gate is the EXTENDED header level_required@0x10 (ext0), NOT the main
    #    header 0x24 "Min Level" — the latter is unused (all zeros) in PST SPLs, as the IESDP
    #    yml "unused: 1" marker says.
    for spl, nm in (("SPWI501", "Cloudkill"), ("SPWI502", "Cone of Cold")):
        c = itm_spl.parse_spl(g, spl)
        if c and c["ext_headers"]:
            ml = c["ext_headers"][0]["level_required"]
            hit = ml == 9
            ok &= hit
            print(f"{spl} ({c['name_unid']!r}): ext0 level_required {ml} -> "
                  f"{'MATCH' if hit else 'NO MATCH'} (TBC: 9)")
    # 4. projectile field: SPL ext+0x26 = PROJECTL.IDS number + 1 (off-by-one, VERIFIED —
    #    see emit() comment for the 7 exact-match anchors). Classify every ext header.
    cls = {"none(0/1)": 0, "PRO": 0, "IDS-no-PRO": 0, "no-IDS-entry": 0}
    noids = set()
    for n, e in g.names("SPL"):
        c = itm_spl.parse_spl(g, n)
        if not c:
            continue
        for x in c["ext_headers"]:
            pv = x.get("projectile", 0)
            if not pv or pv <= 1:
                cls["none(0/1)"] += 1
            elif pv - 1 in ids:
                cls["PRO" if ids[pv - 1] in pros else "IDS-no-PRO"] += 1
            else:
                cls["no-IDS-entry"] += 1
                noids.add(f"{n}:{pv}")
    print(f"projectile field (off-by-one rule): {cls}")
    print(f"  no-IDS-entry fields ({len(noids)}): {', '.join(sorted(noids))}")
    # 5. PROJECTL coverage: entries with/without PRO files; PRO files no SPL field resolves to
    have = {i: n for i, n in ids.items() if n in pros}
    resolved = set()
    for n, e in g.names("SPL"):
        c = itm_spl.parse_spl(g, n)
        if not c:
            continue
        for x in c["ext_headers"]:
            pv = x.get("projectile", 0)
            if pv and pv > 1 and pv - 1 in ids:
                resolved.add(ids[pv - 1])
    orphans = sorted(pros - resolved)
    print(f"PROJECTL entries {len(ids)}, with a PRO file {len(have)}, without {len(ids) - len(have)}")
    print(f"PRO files {len(pros)}, resolved by no SPL field: {orphans}")
    print("RESULT:", "all anchors match" if ok else "ANCHOR MISMATCH — investigate")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if a[0] == "build":
        build(a[1] if len(a) > 1 else "pstee_clean")
    elif a[0] == "show":
        show(a[1].upper(), a[2] if len(a) > 2 else "pstee_clean")
    elif a[0] == "check":
        check(a[1] if len(a) > 1 else "pstee_clean")
    else:
        sys.exit(__doc__)