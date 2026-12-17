"""dlg.py — dialogue structure per NPC: states, transitions, triggers, actions, globals.

  python -I dlg.py dump NAME... [GAME]    the dialogue tree, readable: actor text, player
                                          options, triggers and actions per transition
  python -I dlg.py all [GAME]             every DLG -> .cache/dlg/<GAME>/NAME.json and
                                          dialogues/<sub>/dlg_index.csv (persistent index)
  python -I dlg.py check [GAME]           parse every DLG; cross-check CRE dialog references
  python -I dlg.py globals [GAME]         per-DLG globals read/set and creatures created
                                          (stage 4 story-state material)

Layout: IESDP dlg_v1 (inline tables in the HTML page; cached at .cache/dlg_v1.txt).
  Header 0x34: states count/offset, transitions count/offset, state-trigger table,
    transition-trigger table, action table, hostile-action flags.
  State (16 bytes): text strref, first transition index, transition count, trigger index
    (0xFFFFFFFF = none).
  Transition (36 bytes): flags (bit0 text, bit1 trigger, bit2 action, bit3 terminates,
    bit4 journal), text strref, journal strref, trigger index, action index, next-DLG
    resref[8], next-state index.
  Trigger/action tables: (offset, count) pairs into string data.

VERIFIED 2026-12-16 on PST:EE, BG2:EE and IWD:EE: trigger and action strings are PLAIN TEXT,
not binary BCS tokens — one function call per \\r\\n line, e.g. 'Enemy()\\r\\nForceAttack(
Protagonist,Myself)\\r\\n' and 'SetGlobal("OHB_ARZOL_TALK","GLOBAL",1)\\r\\n'. The IESDP page
points at the AI-script docs for the function semantics, not the encoding.
"""
import csv, json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "dlg")
SUB = {"pstee_clean": "planescape", "pstee": "planescape", "pstee_sandbox": "planescape",
       "bg2ee": "baldurs_gate_2", "iwdee": "icewind_dale"}

RE_SETGLOBAL = re.compile(r'SetGlobal(?:Timer)?\s*\(\s*"([^"]+)"\s*,\s*"([^"]+)"', re.I)
RE_GLOBAL = re.compile(r'\bGlobal(?:GT|LT)?\s*\(\s*"([^"]+)"\s*,\s*"([^"]+)"', re.I)
RE_CREATE = re.compile(r'\bCreateCreature(?:AtLocation|Object)?\s*\(\s*"([^"]+)"', re.I)
RE_FUNC = re.compile(r'([A-Za-z_][A-Za-z0-9_]*)\s*\(')


def _string_at(d, off, idx):
    o, n = struct.unpack_from("<II", d, off + idx * 8)
    return d[o:o + n].decode("latin1").strip()


def parse(g, name):
    """Full parse with trigger/action strings resolved."""
    d = g.read(name, "DLG")
    if not d or d[:4] != b"DLG ":
        return None
    i = lambda o: struct.unpack_from("<I", d, o)[0]
    c = {"dlg": name, "version": d[4:8].decode("latin1").strip(), "size": len(d),
         "hostile_flags": i(0x30)}
    n_states, states_off = i(0x08), i(0x0C)
    n_trans, trans_off = i(0x10), i(0x14)
    strig_off, n_strig = i(0x18), i(0x1C)
    ttrig_off, n_ttrig = i(0x20), i(0x24)
    act_off, n_act = i(0x28), i(0x2C)
    for label, off, cnt, size in (("states", states_off, n_states, 16),
                                  ("transitions", trans_off, n_trans, 32)):
        if off and off + cnt * size > len(d):
            c["error"] = "%s table runs past the file" % label
            return c
    c["states"] = []
    for k in range(n_states):
        sr, t0, tn, ti = struct.unpack_from("<IIII", d, states_off + k * 16)
        s = {"text": g.tlk(sr), "strref": sr, "first": t0, "count": tn, "trigger": None}
        if ti != 0xFFFFFFFF:
            s["trigger"] = ti
            if ti < n_strig:
                s["trigger_text"] = _string_at(d, strig_off, ti)
        c["states"].append(s)
    c["transitions"] = []
    for k in range(n_trans):
        rec = d[trans_off + k * 32: trans_off + (k + 1) * 32]
        fl, tref, jref, ti, ai = struct.unpack_from("<IIIII", rec, 0)
        nxt = cstr(rec[20:28]).upper().strip("\xff")
        t = {"flags": fl, "text": g.tlk(tref) if fl & 1 else "",
             "journal": g.tlk(jref) if fl & 16 else "",
             "next": nxt if not fl & 8 else "", "next_state": struct.unpack_from("<I", rec, 28)[0]}
        if fl & 2 and ti < n_ttrig:
            t["trigger_text"] = _string_at(d, ttrig_off, ti)
        if fl & 4 and ai < n_act:
            t["action_text"] = _string_at(d, act_off, ai)
        c["transitions"].append(t)
    c["counts"] = {"states": n_states, "transitions": n_trans, "state_triggers": n_strig,
                   "transition_triggers": n_ttrig, "actions": n_act}
    # analysis
    gset, gread, creates, funcs = set(), set(), set(), set()
    for line in _all_text(c):
        for m in RE_SETGLOBAL.finditer(line):
            gset.add("%s:%s" % (m.group(1), m.group(2)))
        for m in RE_GLOBAL.finditer(line):
            gread.add("%s:%s" % (m.group(1), m.group(2)))
        for m in RE_CREATE.finditer(line):
            creates.add(m.group(1).upper())
        for m in RE_FUNC.finditer(line):
            funcs.add(m.group(1))
    c["globals_set"] = sorted(gset)
    c["globals_read"] = sorted(gread)
    c["creates"] = sorted(creates)
    c["functions"] = sorted(funcs)
    c["next_dlgs"] = sorted({t["next"] for t in c["transitions"] if t["next"] and t["next"] != "NONE"})
    return c


def _all_text(c):
    for s in c["states"]:
        yield s.get("trigger_text", "")
        yield s["text"]
    for t in c["transitions"]:
        yield t.get("trigger_text", "")
        yield t.get("action_text", "")
        yield t["text"]
        yield t["journal"]


def dump(c, g):
    if c is None:
        return "// not a DLG"
    L = []
    p = L.append
    if c.get("error"):
        return "// %s ERROR: %s" % (c["dlg"], c["error"])
    p("// %s  (%d states, %d transitions, %d actions, hostile flags 0x%X)" %
      (c["dlg"], c["counts"]["states"], c["counts"]["transitions"], c["counts"]["actions"],
       c["hostile_flags"]))
    for k, s in enumerate(c["states"]):
        p("[state %d]%s %s" % (k, ("  trigger: " + s["trigger_text"].replace("\r\n", " & "))
                               if s.get("trigger_text") else "", s["text"][:300]))
        for j in range(s["count"]):
            t = c["transitions"][s["first"] + j] if s["first"] + j < len(c["transitions"]) else None
            if not t:
                break
            p("    [%d]%s %s" % (s["first"] + j,
              ("  -> " + t["next"] + " state %d" % t["next_state"]) if t["next"] else "  (end)",
              t["text"][:200]))
            if t.get("trigger_text"):
                p("        when: " + t["trigger_text"].replace("\r\n", " & ")[:200])
            if t.get("action_text"):
                p("        does: " + t["action_text"].replace("\r\n", " & ")[:200])
    if c["globals_set"]:
        p("sets: " + ", ".join(c["globals_set"]))
    if c["globals_read"]:
        p("reads: " + ", ".join(c["globals_read"]))
    if c["creates"]:
        p("creates: " + ", ".join(c["creates"]))
    if c["next_dlgs"]:
        p("continues in: " + ", ".join(c["next_dlgs"]))
    return "\n".join(L)


CSV_HEAD = ["dlg", "game", "states", "transitions", "state_triggers", "transition_triggers",
            "actions", "journal_entries", "globals_set", "globals_read", "creates", "next_dlgs",
            "functions", "problems"]


def row(c, g):
    problems = [] if not c.get("error") else [c["error"]]
    nj = sum(1 for t in c["transitions"] if t.get("journal"))
    return [c["dlg"], g.id, c["counts"]["states"], c["counts"]["transitions"],
            c["counts"]["state_triggers"], c["counts"]["transition_triggers"],
            c["counts"]["actions"], nj, ";".join(c["globals_set"]), ";".join(c["globals_read"]),
            ";".join(c["creates"]), ";".join(c["next_dlgs"]), ";".join(c["functions"]),
            ";".join(problems)]


def check(g):
    problems = []
    n = 0
    refs = {}
    for name, _ in g.names("DLG"):
        c = parse(g, name)
        n += 1
        if c is None:
            continue
        if c.get("error"):
            problems.append("%s: %s" % (name, c["error"]))
            continue
        for nd in c["next_dlgs"]:
            refs.setdefault(nd, []).append(name)
    # cross-check CRE dialog references
    seed = os.path.join(OUT, "creatures", SUB.get(g.id, ""), "cre_full.csv")
    missing_cre = []
    if os.path.exists(seed):
        have = {x for x, _ in g.names("DLG")}
        for r in csv.DictReader(open(seed, newline="", encoding="utf-8")):
            dg = (r.get("dialog") or "").strip().upper()
            if dg and dg != "NONE" and dg not in have:
                missing_cre.append("%s->%s" % (r["cre"], dg))
    for x in sorted(refs):
        if x not in {y for y, _ in g.names("DLG")}:
            problems.append("%s: referenced as a next-DLG by %s but missing" % (x, ",".join(refs[x][:3])))
    for m in missing_cre[:20]:
        print("CRE dialog missing: " + m)
    if len(missing_cre) > 20:
        print("... and %d more" % (len(missing_cre) - 20))
    for p_ in problems:
        print(p_)
    print("check: %d DLGs parsed, %d missing next-DLG refs, %d CRE dialog refs missing (%d total problems)"
          % (n, sum(1 for x in refs if x not in {y for y, _ in g.names('DLG')}), len(missing_cre),
             len(problems) + len(missing_cre)))
    return problems


def globals_mode(g):
    rows = []
    for name, _ in g.names("DLG"):
        c = parse(g, name)
        if not c or c.get("error"):
            continue
        if c["globals_set"] or c["globals_read"] or c["creates"]:
            rows.append([name, ";".join(c["globals_set"]), ";".join(c["globals_read"]),
                         ";".join(c["creates"])])
    print("dlg,game,globals_set,globals_read,creates")
    for r in rows:
        print(",".join(r))
    print("# %d of the dialogues touch globals or create creatures" % len(rows), file=sys.stderr)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode = argv[0]
    game = "pstee_clean"
    rest = argv[1:]
    if rest and rest[-1] in SUB and mode in ("dump", "check", "globals"):
        game, rest = rest[-1], rest[:-1]
    g = Game(game)
    if mode == "dump":
        for name in rest:
            print(dump(parse(g, name.upper()), g))
            print()
    elif mode == "all":
        game = argv[1] if len(argv) > 1 and argv[1] in SUB else "pstee_clean"
        g = Game(game)
        cdir = os.path.join(CACHE, game)
        os.makedirs(cdir, exist_ok=True)
        rows = []
        for name, _ in g.names("DLG"):
            c = parse(g, name)
            if not c:
                continue
            with open(os.path.join(cdir, name.upper() + ".json"), "w", encoding="utf-8") as f:
                json.dump(c, f, ensure_ascii=False)
            rows.append(row(c, g))
        path = os.path.join(OUT, "dialogues", SUB[game], "dlg_index.csv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEAD)
            w.writerows(rows)
        print("%d DLGs -> %s and .cache/dlg/%s/" % (len(rows), path, game))
    elif mode == "check":
        sys.exit(1 if check(g) else 0)
    elif mode == "globals":
        globals_mode(g)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])