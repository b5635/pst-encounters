"""inst_diff.py — what the mods changed: pstee_clean vs the live PST:EE install.

  python -I inst_diff.py            -> writes research/mods/clean_vs_live.csv + a summary

Compares the two installs' chitin.key resource lists and override folders. Every file that
differs gets a row with its name stem (the leading letters — the mod's naming prefix).
Built 2026-12-17 for stage 8.4 (resource_conflicts.md / compatibility_strategy.md).
"""
import csv, hashlib, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game

OUT = os.path.join(os.path.dirname(HERE), "mods", "clean_vs_live.csv")

def stem(name):
    m = re.match(r"[A-Za-z0-9!#]+", name)
    s = m.group(0) if m else name
    # strip trailing digits so CSTCPR1/CSTCPR2 group as CSTCPR
    return re.sub(r"\d+$", "", s)

def main():
    clean, live = Game("pstee_clean"), Game("pstee")

    # key sanity: mods do not edit chitin.key — verify, don't assume
    hk = lambda g: hashlib.sha256(open(os.path.join(g.root, "chitin.key"), "rb").read()).hexdigest()[:16]
    key_same = hk(clean) == hk(live)
    print(f"chitin.key: clean {hk(clean)}  live {hk(live)}  identical={key_same}")
    kc = collections.Counter(t for _, t in clean.key)
    kl = collections.Counter(t for _, t in live.key)
    added_key = sorted(set(live.key) - set(clean.key))
    removed_key = sorted(set(clean.key) - set(live.key))
    print(f"key resources: clean {len(clean.key)}  live {len(live.key)}  "
          f"added {len(added_key)}  removed {len(removed_key)}")
    if added_key:
        print("  added to key:", [f"{n}.{t}" for n, t in added_key[:20]])
    if removed_key:
        print("  removed from key:", [f"{n}.{t}" for n, t in removed_key[:20]])

    # override diff
    ck, lk = set(clean.over), set(live.over)
    rows = []
    for k in sorted(ck | lk):
        name, ext = k
        in_c, in_l = k in ck, k in lk
        if in_c and in_l:
            sc, sl = os.path.getsize(clean.over[k]), os.path.getsize(live.over[k])
            status = "changed" if sc != sl else "same"
        elif in_l:
            status, sc, sl = "added", None, os.path.getsize(live.over[k])
        else:
            status, sc, sl = "removed", os.path.getsize(clean.over[k]), None
        if status == "same":
            continue
        rows.append({"name": name, "ext": ext, "status": status, "stem": stem(name),
                     "size_clean": sc if sc is not None else "", "size_live": sl if sl is not None else ""})

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["name", "ext", "status", "stem", "size_clean", "size_live"])
        w.writeheader()
        w.writerows(rows)
    print(f"\noverride: clean {len(ck)}  live {len(lk)}  -> {len(rows)} differing files -> {OUT}")

    by_status = collections.Counter(r["status"] for r in rows)
    print("by status:", dict(by_status))
    by_ext = collections.Counter(r["ext"] for r in rows if r["status"] != "same")
    print("by ext:", dict(by_ext.most_common(12)))
    # stems with >1 file = naming families (mod namespaces)
    stems = collections.Counter(r["stem"] for r in rows if r["status"] != "same")
    fam = {s: c for s, c in stems.items() if c > 1}
    print(f"distinct stems: {len(stems)}; families (>1 file): {len(fam)}")
    print("top families:", sorted(fam.items(), key=lambda x: -x[1])[:25])
    # prefix candidates for OUR mod: short stems not present in either install
    used = set(s.upper() for s in stems) | set(s.upper() for s in
            (stem(n) for n, _ in clean.names()) ) | set(s.upper() for s in (stem(n) for n, _ in live.names()))
    cands = [p for p in ("PSTX", "ENCM", "PEEC", "XTOR", "PSEN") if p not in used]
    print("prefix candidates not in use (any game resource or mod file):", cands)

if __name__ == "__main__":
    main()