"""opcodes.py — opcode name cache built from the IESDP copy in research/iesdp-master.

  python -I research/tools/opcodes.py build    parse _opcodes/opNNN.html front matter into
                                               .cache/opcode_names.json
  python -I research/tools/opcodes.py show N   print one opcode's entry

Each _opcodes page carries YAML front matter (n, opname, param1, param2, and per-game flags
bg1/bg2/bgee/iwd1/iwd2/pst/pstee). The cache is derived documentation data, kept local like
the IESDP copy itself.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SRC = os.path.join(OUT, "iesdp-master", "_opcodes")
DST = os.path.join(OUT, ".cache", "opcode_names.json")


def build():
    out = {}
    for p in glob.glob(os.path.join(SRC, "op*.html")):
        t = open(p, encoding="latin1").read()
        m = re.match(r"---\n(.*?)\n---", t, re.S)
        if not m:
            continue
        fm = m.group(1)
        g = lambda k: (re.search(k + r':\s*"([^"]*)"', fm) or [None, ""])[1]
        n = re.search(r"n:\s*(\d+)", fm)
        if not n:
            continue
        out[int(n.group(1))] = {
            "name": g("opname"), "param1": g("param1"), "param2": g("param2"),
            "pst": bool(re.search(r"pst:\s*1", fm)), "pstee": bool(re.search(r"pstee:\s*1", fm)),
            "bg2": bool(re.search(r"bg2:\s*1", fm)), "iwd": bool(re.search(r"iwd1:\s*1", fm)),
        }
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=0)
    print("cached %d opcodes -> %s" % (len(out), DST))
    print("pstee: %d  pst: %d  bg2: %d  iwd: %d" % tuple(
        sum(1 for v in out.values() if v[k]) for k in ("pstee", "pst", "bg2", "iwd")))


def load():
    if os.path.exists(DST):
        with open(DST, encoding="utf-8") as f:
            return {int(k): v for k, v in json.load(f).items()}
    return {}


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "build":
        build()
    elif len(sys.argv) > 2 and sys.argv[1] == "show":
        e = load().get(int(sys.argv[2]))
        print(json.dumps(e, indent=1) if e else "opcode %s not cached (run: build)" % sys.argv[2])
    else:
        sys.exit(__doc__)