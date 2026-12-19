"""Check the research library. Run at the start and end of every session.

  python -I check.py          links, JSON records, status values; exit 1 if anything is broken
  python -I check.py --todo   also list every document that is not done
  python -I check.py --refs   also check that game:CRE and area references exist in the game files (slower)
"""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKIP = ("iesdp-master", ".venv", ".cache")
LABELS = {"VERIFIED", "PARTIALLY VERIFIED", "INFERRED", "UNKNOWN", "NOT APPLICABLE"}
STATUS = {"skeleton", "in progress", "done"}
AREA_FREE = {"encounter_candidates"}  # record files whose "area" must be a real ARE


def docs():
  for d, sub, files in os.walk(ROOT):
    sub[:] = [s for s in sub if s not in SKIP]
    for f in files:
      if f.endswith(".md"): yield os.path.join(d, f)


def main(a):
  bad, state = [], {}
  for p in docs():
    rel = os.path.relpath(p, ROOT).replace("\\", "/")
    t = open(p, encoding="utf-8").read()
    if rel != "BRIEF.md":
      for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", t):
        if "://" in link: continue
        if not os.path.exists(os.path.join(os.path.dirname(p), link)): bad.append(f"{rel}: broken link {link}")
    m = re.search(r"^\| Status \| (.*?) \|", t, re.M)
    if m and not rel.startswith("templates/"):
      state[rel] = m[1]
      if m[1] not in STATUS: bad.append(f"{rel}: unknown status '{m[1]}'")
      if m[1] == "done" and re.search(r"^_.*_$", t, re.M): bad.append(f"{rel}: marked done but still has skeleton prompts")
  games = {}

  def game(g):
    sys.path.insert(0, HERE)
    from ie import Game
    if g not in games: games[g] = Game(g)
    return games[g]

  for s in glob.glob(os.path.join(ROOT, "schemas", "*.json")):
    sch, name = json.load(open(s, encoding="utf-8")), os.path.basename(s)[:-5]
    for f in glob.glob(os.path.join(ROOT, sch["applies_to"])):
      rel = os.path.relpath(f, ROOT).replace("\\", "/")
      try: recs = json.load(open(f, encoding="utf-8"))
      except ValueError as e: bad.append(f"{rel}: {e}"); continue
      if not isinstance(recs, list): bad.append(f"{rel}: must be a list of records"); continue
      ids = set()
      for i, r in enumerate(recs):
        who = f"{rel}[{i}] {r.get('id') or r.get('name') or r.get('family') or ''}"
        miss = [k for k in sch["required"] if k not in r]
        if miss: bad.append(f"{who}: missing {', '.join(miss)}")
        if r.get("id") in ids: bad.append(f"{who}: duplicate id")
        if r.get("id"): ids.add(r["id"])
        if "label" in sch["required"] and r.get("label") not in LABELS: bad.append(f"{who}: label '{r.get('label')}'")
        if name in AREA_FREE:
          pl = r.get("placement")
          if pl and pl.get("regions") and not pl.get("checked_on"): bad.append(f"{who}: coordinates without checked_on")
        if "--refs" in a:
          if name in AREA_FREE and not game("pstee_clean").where(str(r.get("area")), "ARE"): bad.append(f"{who}: no area {r.get('area')}")
          for g, c in re.findall(r'"(pstee|pstee_clean|bg2ee|iwdee):([\w#!~-]{1,8})"', json.dumps(r)):
            if not game(g).where(c, "CRE"): bad.append(f"{who}: {g} has no {c}.CRE")
      print(f"{len(recs):6} records  {rel}")
  # the ported creatures' shadow table must match the copy PST:EE Forever ships (CLAUDE.md, Forever sync rule)
  ours = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters", "lib", "bamshadow.tsv")
  theirs = "D:/pst-ee-forever/data/bamshadow_mods.tsv"
  if os.path.exists(ours) and os.path.isdir("D:/pst-ee-forever/data"):
    if not os.path.exists(theirs) or open(ours, "rb").read() != open(theirs, "rb").read():
      bad.append("mod/pst_encounters/lib/bamshadow.tsv differs from Forever's data/bamshadow_mods.tsv: copy it there,"
                 " then run Forever's sprite_depth.py shadows")
  n = {s: sum(v == s for v in state.values()) for s in ("done", "in progress", "skeleton")}
  print("documents:", ", ".join(f"{v} {k}" for k, v in n.items()))
  if "--todo" in a:
    for k, v in sorted(state.items()):
      if v != "done": print(f"  {v:12} {k}")
  for b in bad: print("PROBLEM", b)
  print("check:", f"{len(bad)} problems" if bad else "ok")
  return bool(bad)


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
