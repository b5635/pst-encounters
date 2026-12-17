"""scripts.py — BCS decompiler and script index (stage 1.3).

  python -I scripts.py dump NAME [NAME..]   decompiled script text (BAF-like)
  python -I scripts.py all                  every BCS -> .cache/scripts/NAME.txt
  python -I scripts.py index                planescape/scripts/script_index.csv (+ .cache/scripts/index.json)
  python -I scripts.py users NAME           who runs this script (CRE slots, actors, area script, INI, ChangeAIScript)
  python -I scripts.py grep REGEX           one line per matching block
  python -I scripts.py check                parse every BCS, report failures and missing create targets

Format: IESDP file_formats/ie_formats/bcs.htm (read 2026-12-16) plus PST:EE's object layout,
verified against the game files: an object block holds EA FACTION TEAM GENERAL RACE CLASS SPECIFIC,
then 5 OBJECT.IDS ids (innermost first), then an optional name string. Triggers store
id, int, flags, int, int, string, string, object; actions store id, 3 objects, int, point (x y),
int, int, string, string. BCS files are plain ASCII (not encrypted), VERIFIED on 0400THV1.BCS.

The index answers the two questions stage 3 and 4 need: which scripts CREATE which creatures,
and which globals each script reads (Global triggers) or writes (SetGlobal & friends).
ChangeAIScript targets are followed transitively. INI references come from spawn_index.csv.
"""
import csv, json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "scripts")
INDEX_CSV = os.path.join(OUT, "planescape", "scripts", "script_index.csv")

# action ids that create a creature (PST ACTION.IDS, read 2026-12-16). 246 stores GLOBAL, AREA,
# RESREF, so its creature is the third string; all others store the creature first.
CREATE_ACTIONS = {7, 227, 228, 231, 232, 233, 238, 246, 250, 252, 295, 323, 445}
CREATE_CRE_THIRD = {246}
# actions that write a global: name is the first string
GLOBAL_SET_ACTIONS = {30, 109, 115, 244, 245, 255, 256, 268, 335, 364, 377, 380, 381, 446}
# triggers that read a global (first string = name); GlobalsEqual/GT/LT compare two
GLOBAL_READ_TRIGGERS = {0x400F, 0x4034, 0x4035, 0x403F, 0x4040, 0x4041,
                        0x40B5, 0x40B6, 0x40B7, 0x40E5, 0x4109}
GLOBAL_READ_TWO = {0x4098, 0x4099, 0x409A}
CHANGE_AI_ACTION = 60

_TOK = re.compile(rb'"[^"]*"|-?\d+|[A-Z]{2}')


def ids(g, name):
    r = {}
    for line in (g.text(name, "IDS") or "").splitlines():
        p = line.split(None, 1)
        if len(p) == 2 and re.match(r"(0x[0-9a-f]+|\d+)$", p[0], re.I):
            r.setdefault(int(p[0], 0), p[1].strip())
    return r


class P:
    """Token reader for one BCS file."""

    def __init__(self, b, objids):
        self.objids = objids
        self.t = []
        for m in _TOK.finditer(b):
            t = m.group()
            if t[:1] == b'"':
                self.t.append(("s", t[1:-1].decode("latin1")))
            elif t[:1].isdigit() or t[:1] == b"-":
                self.t.append(("n", int(t)))
            else:
                self.t.append(("k", t.decode()))
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def nx(self):
        self.i += 1
        if self.i > len(self.t):
            raise ValueError("end of script")
        return self.t[self.i - 1]

    def kw(self, k):
        v = self.nx()
        if v != ("k", k):
            raise ValueError("expected %s got %r at token %d" % (k, v, self.i))

    def obj(self):
        """OB block -> (rendered text, numbers, strings)."""
        self.kw("OB")
        nums, strs = [], []
        while self.peek() != ("k", "OB"):
            kind, v = self.nx()
            (nums if kind == "n" else strs).append(v)
        self.nx()
        fil = ["%s=%d" % (l, x) for l, x in
               zip(["EA", "FAC", "TEAM", "GEN", "RACE", "CLASS", "SPEC"], nums[:7]) if x]
        r = ""
        for x in [self.objids.get(v, str(v)) for v in nums[7:12] if v]:
            r = x + "(" + r + ")" if r else x
        if strs and strs[0]:
            r = ('"%s"' % strs[0]) if not r else strs[0]
        elif fil:
            r = "[" + ",".join(fil) + "]"
        return (r or "-"), nums, strs

    def trig(self, trg):
        """TR block -> (text, trigger id, strings, ints, negated)."""
        self.kw("TR")
        vals, o = [], None
        while self.peek() != ("k", "TR"):
            if self.peek() == ("k", "OB"):
                o = self.obj()[0]
            else:
                vals.append(self.nx()[1])
        self.nx()
        nums = [v for v in vals if isinstance(v, int)]
        strs = [v for v in vals if isinstance(v, str) and v]
        # file order: id, int1, flags, int2, int3 (VERIFIED on 0400THV1: "16429 50 0 0 0")
        tid = nums[0] if nums else 0
        rest = ([nums[1]] if len(nums) > 1 and nums[1] else []) + [v for v in nums[3:] if v]
        neg = bool(nums[2]) & 1 if len(nums) > 2 else False
        a = ([o] if o and o != "-" else []) + ['"%s"' % s for s in strs] + [str(v) for v in rest if v]
        name = trg.get(tid, "T%x" % tid).split("(")[0]
        return ("!" if neg else "") + name + "(" + ",".join(a) + ")", tid, strs, rest, neg

    def act(self, act):
        """AC block -> (text, action id, strings, ints, objects, override target)."""
        self.kw("AC")
        aid = self.nx()[1]
        objs, vals = [], []
        while self.peek() != ("k", "AC"):
            if self.peek() == ("k", "OB"):
                objs.append(self.obj()[0])
            else:
                vals.append(self.nx()[1])
        self.nx()
        nums = [v for v in vals if isinstance(v, int)]
        strs = [v for v in vals if isinstance(v, str) and v]
        i1, x, y, i2, i3 = (nums + [0] * 5)[:5]
        a = [o for o in objs[1:3] if o != "-"] + ['"%s"' % s for s in strs]
        if x or y:
            a.append("[%d.%d]" % (x, y))
        a += [str(v) for v in (i1, i2, i3) if v]
        name = act.get(aid, "A%d" % aid).split("(")[0]
        pre = ("ActionOverride(%s," % objs[0]) if objs and objs[0] != "-" else ""
        return (pre + name + "(" + ",".join(a) + ")" + (")" if pre else ""), aid, strs, nums, objs)


def parse(b, trg, act, objids):
    """[(triggers [(text, tid, strings, ints, neg)], responses [(weight, [(text, aid, strs, ints, objs)])])]"""
    p = P(b, objids)
    p.kw("SC")
    out = []
    while p.peek() == ("k", "CR"):
        p.nx(); p.kw("CO")
        trs = []
        while p.peek() == ("k", "TR"):
            trs.append(p.trig(trg))
        p.kw("CO"); p.kw("RS")
        resp = []
        while p.peek() == ("k", "RE"):
            p.nx()
            w = p.nx()[1]
            al = []
            while p.peek() == ("k", "AC"):
                al.append(p.act(act))
            p.kw("RE")
            resp.append((w, al))
        p.kw("RS"); p.kw("CR")
        out.append((trs, resp))
    return out


def text(blocks):
    out = []
    for trs, resp in blocks:
        out += ["IF"] + ["  " + t[0] for t in trs] + ["THEN"]
        for w, al in resp:
            out += ["  RESPONSE #%d" % w] + ["    " + a[0] for a in al]
        out.append("END")
    return "\n".join(out)


def load(g, name):
    b = g.read(name, "BCS")
    if b is None:
        return None
    trg, act, objids = load_ids(g)
    return parse(b, trg, act, objids)


_IDS = {}


def load_ids(g):
    if "trg" not in _IDS:
        _IDS["trg"], _IDS["act"], _IDS["obj"] = ids(g, "TRIGGER"), ids(g, "ACTION"), ids(g, "OBJECT")
    return _IDS["trg"], _IDS["act"], _IDS["obj"]


def rs(d, o):
    return d[o:o + 8].split(b"\0")[0].decode("latin1").upper()


def build_index(g):
    """{script: {...}} for every BCS, plus every script name referenced anywhere."""
    trg, act, objids = load_ids(g)
    rec = {}

    def ent(name):
        return rec.setdefault(name, {"script": name, "exists": False, "users": [], "via": [],
                                     "creates": [], "globals_read": [], "globals_set": [],
                                     "ai_changes": [], "blocks": 0, "parse_error": None})

    # 1. every BCS file that exists
    bcs_names = sorted(n.upper() for n, _ in g.names("BCS"))
    for n in bcs_names:
        ent(n)["exists"] = True
    # 2. users: CRE script slots, ARE actor script slots, area scripts
    for n, _ in g.names("CRE"):
        d = g.read(n, "CRE")
        if not d or d[:8] != b"CRE V1.0":
            continue
        for i in range(5):
            s = rs(d, 0x248 + 8 * i)
            if s and s != "NONE":
                ent(s)["users"].append(n)
    for a, _ in g.names("ARE"):
        d = g.read(a, "ARE")
        if not d or d[:4] != b"AREA":
            continue
        are_script = rs(d, 0x94)
        if are_script and are_script != "NONE":
            ent(are_script)["users"].append("AREA:" + a)
        off, cnt = struct.unpack_from("<IH", d, 0x54)
        for i in range(cnt):
            o = off + i * 0x110
            who = rs(d, o + 0x80)
            for j in range(6):
                s = rs(d, o + 0x50 + 8 * j)
                if s and s != "NONE":
                    ent(s)["users"].append("%s@%s" % (who, a))
    # 3. users: INI sections (from the spawn index)
    spi = os.path.join(OUT, "planescape", "areas", "spawn_index.csv")
    if os.path.exists(spi):
        for r in csv.DictReader(open(spi, newline="", encoding="utf-8")):
            for tok in (r["scripts"] or "").split():
                _, _, v = tok.partition(":")
                if v:
                    ent(v.upper())["users"].append("INI:%s[%s]" % (r["section"], r["area"]))
    # 4. parse every script, follow ChangeAIScript
    todo, seen = list(bcs_names), set()
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        r = ent(s)
        b = g.read(s, "BCS")
        if b is None:
            continue
        try:
            blocks = parse(b, trg, act, objids)
        except ValueError as e:
            r["parse_error"] = str(e)
            continue
        r["blocks"] = len(blocks)
        for trs, resp in blocks:
            for t in trs:
                _, tid, strs, _, _ = t
                if tid in GLOBAL_READ_TRIGGERS and strs:
                    r["globals_read"].append(strs[0])
                elif tid in GLOBAL_READ_TWO:
                    r["globals_read"].extend(x for x in strs[:2])
            for _, al in resp:
                for a in al:
                    _, aid, strs, _, objs = a
                    if aid in CREATE_ACTIONS:
                        cre = strs[2] if aid in CREATE_CRE_THIRD and len(strs) > 2 else (strs[0] if strs else None)
                        if cre:
                            r["creates"].append((cre, act.get(aid, "A%d" % aid).split("(")[0]))
                    elif aid in GLOBAL_SET_ACTIONS and strs:
                        r["globals_set"].append(strs[0])
                    elif aid == CHANGE_AI_ACTION and strs:
                        tgt = strs[0].upper()
                        r["ai_changes"].append(tgt)
                        if tgt not in seen:
                            todo.append(tgt)
    return rec


CSV_HEAD = ["script", "exists", "users", "via", "creates", "globals_read", "globals_set",
            "ai_changes", "blocks", "parse_error"]


def index_rows(rec):
    rows = []
    for name in sorted(rec):
        r = rec[name]
        rows.append([name, "yes" if r["exists"] else "no",
                     ";".join(sorted(set(r["users"]))), ";".join(sorted(set(r["via"]))),
                     ";".join("%s(%s)" % (c, w) for c, w in r["creates"]),
                     ";".join(sorted(set(r["globals_read"]))), ";".join(sorted(set(r["globals_set"]))),
                     ";".join(sorted(set(r["ai_changes"]))), r["blocks"], r["parse_error"] or ""])
    return rows


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        sys.exit(__doc__)
    mode = argv[0]
    game = argv[1] if len(argv) > 1 and argv[1] in ("pstee_clean", "pstee", "pstee_sandbox") else "pstee_clean"
    g = Game(game)
    trg, act, objids = load_ids(g)
    if mode == "dump":
        for n in argv[1:]:
            b = g.read(n.upper(), "BCS")
            if b is None:
                sys.exit("%s.BCS not found in %s" % (n.upper(), game))
            print("// %s.BCS" % n.upper())
            print(text(parse(b, trg, act, objids)))
    elif mode == "all":
        os.makedirs(CACHE, exist_ok=True)
        ok = bad = 0
        for n, _ in g.names("BCS"):
            b = g.read(n, "BCS")
            try:
                with open(os.path.join(CACHE, n.upper() + ".txt"), "w", encoding="utf-8") as f:
                    f.write("// %s.BCS\n%s\n" % (n.upper(), text(parse(b, trg, act, objids))))
                ok += 1
            except ValueError as e:
                bad += 1
                print("%s: %s" % (n, e))
        print("%d scripts -> .cache/scripts/, %d failed" % (ok, bad))
    elif mode == "index":
        rec = build_index(g)
        os.makedirs(os.path.dirname(INDEX_CSV), exist_ok=True)
        with open(INDEX_CSV, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CSV_HEAD)
            w.writerows(index_rows(rec))
        os.makedirs(CACHE, exist_ok=True)
        with open(os.path.join(CACHE, "index.json"), "w", encoding="utf-8") as f:
            json.dump({k: {kk: (vv if kk != "creates" else [[a, b] for a, b in vv])
                           for kk, vv in v.items()} for k, v in rec.items()}, f)
        print("%d scripts -> planescape/scripts/script_index.csv" % len(rec))
    elif mode == "users":
        rec = build_index(g)
        r = rec.get(argv[1].upper())
        if not r:
            sys.exit("no script named %s" % argv[1])
        print("%s: exists %s, %d blocks" % (r["script"], r["exists"], r["blocks"]))
        for u in sorted(set(r["users"])):
            print("  user:", u)
        for v in sorted(set(r["via"])):
            print("  via:", v)
        for c, w in r["creates"]:
            print("  creates %s (%s)%s" % (c, w, "" if g.where(c, "CRE") else "  [CRE NOT FOUND]"))
        print("  reads globals:", ";".join(sorted(set(r["globals_read"]))) or "-")
        print("  sets globals:", ";".join(sorted(set(r["globals_set"]))) or "-")
        for a in sorted(set(r["ai_changes"])):
            print("  ChangeAIScript ->", a)
    elif mode == "grep":
        rx = re.compile(argv[1], re.I)
        for n, _ in sorted(g.names("BCS")):
            b = g.read(n, "BCS")
            try:
                blocks = parse(b, trg, act, objids)
            except ValueError:
                continue
            for trs, resp in blocks:
                line = " & ".join(t[0] for t in trs) + " => " + \
                    " | ".join("; ".join(a[0] for a in al) for _, al in resp)
                if rx.search(line):
                    print("%-9s %s" % (n, line[:220]))
    elif mode == "check":
        rec = build_index(g)
        bad = {k: v["parse_error"] for k, v in rec.items() if v["parse_error"]}
        missing_cre = set()
        for r in rec.values():
            for c, _w in r["creates"]:
                if not g.where(c, "CRE"):
                    missing_cre.add((r["script"], c))
        for k in sorted(bad):
            print("PARSE FAIL %s: %s" % (k, bad[k]))
        for s, c in sorted(missing_cre):
            print("CREATE of missing CRE: %s -> %s" % (s, c))
        used = sum(1 for v in rec.values() if v["users"])
        print("check: %d scripts referenced (%d exist, %d missing), %d parse failures, "
              "%d create targets missing, %d scripts with users, %d blocks total"
              % (len(rec), sum(1 for v in rec.values() if v["exists"]),
                 sum(1 for v in rec.values() if not v["exists"]), len(bad), len(missing_cre),
                 used, sum(v["blocks"] for v in rec.values())))
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])