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


def caster_problems():
  """Rules for the mod's creature scripts and CREs (CLAUDE.md, "Creature rules")"""
  mod, out = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters"), []
  src = open(os.path.join(HERE, "mapgen", "modgen.py"), encoding="utf-8").read()
  self_hit = {int(k): int(v) for k, v in re.findall(r"(\d+): (\d+)", re.search(r"^SELF_HIT = \{(.*?)\}", src, re.M | re.S)[1])}
  scripts = {os.path.basename(f)[:-4]: f for d in ("ai", "tomb", "hive", "tenement", "dust", "collector", "cat", "warrens", "ravel", "alley", "undersigil", "curst", "wererats", "wereratmages", "baator", "escaped", "dead") for f in sorted(glob.glob(os.path.join(mod, "baf", d, "*.baf")))}
  for f in scripts.values():
    name = os.path.basename(f)
    for block in re.split(r"^END\s*$", open(f, encoding="utf-8").read(), flags=re.M):
      if re.search(r"\bSee\(", block): out.append(f"{name}: See fails when the target is not in front of the creature, use LOS (SEES in modgen.py)")
      if "Enemy()" in block and "Continue()" in block: out.append(f"{name}: no Continue() after Enemy(), it is not hostile yet in that pass")
      if "ForceSpell" in block: out.append(f"{name}: casters use Spell with memorised spells, not ForceSpell or ReallyForceSpell")
      far = re.search(r"!Range\(NearestEnemyOf\(Myself\),(\d+)\)", block)
      for sp in {int(s) for s in re.findall(r"\bSpell\(NearestEnemyOf\(Myself\),(\d+)\)", block)}:
        if sp in self_hit and (not far or int(far[1]) < self_hit[sp]):
          out.append(f"{name}: spell {sp} hits its caster too, it needs !Range(..,{self_hit[sp]})")
      for who, sp in re.findall(r'\bSpell\("(\w+)",(\d+)\)', block):
        if sp == "2307":
          if f'InParty("{who}")' not in block or who not in ("Morte", "Vhail"): out.append(f"{name}: Hold Undead on {who}, who is not one of the party's undead")
          continue
        # a buff for an ally: before the fight, on one who stands beside it
        if f'  Range("{who}",4)' not in block or not re.search(r'XQ_HOLD","GLOBAL",1|^  !LOS\(NearestEnemyOf', block, re.M):
          out.append(f"{name}: spell {sp} on {who} must wait for him beside the caster and before the fight, or it runs after him")
        if f"cre('{who}'" not in src: out.append(f"{name}: spell {sp} on {who}, who is no creature of the mod")
  tpa = "".join(open(os.path.join(mod, "lib", f + ".tpa"), encoding="utf-8").read() for f in ("main", "mausoleum", "hive", "tenement", "dustman", "collector", "catacomb", "warrens", "ravel", "alley", "undersigil", "curst", "wererats", "wereratmages", "baator", "escaped", "deadnations"))
  for part in tpa.split("COPY_EXISTING ")[1:]:  # every spell a script casts is memorised by its CRE, and asked for first
    ai = re.search(r"WRITE_ASCII 0x248 ~(\w+)~", part)
    f = scripts.get(ai[1] if ai else "")
    if not f: continue
    has = {(1000 if k == "SPPR" else 2000) + int(n) for k, n in re.findall(r"ADD_MEMORIZED_SPELL ~(SPPR|SPWI)(\d+)~", part)}
    for block in re.split(r"^END\s*$", open(f, encoding="utf-8").read(), flags=re.M):
      for sp in {int(s) for s in re.findall(r"\bSpell\([^\n]*,(\d+)\)", block)}:
        if sp not in has: out.append(f"{ai[1]}: casts {sp} but has not memorised it")
        if f"  HaveSpell({sp})" not in block: out.append(f"{ai[1]}: casts {sp} without HaveSpell({sp})")
  female = {int(x, 16) for x in re.findall(r"0x(\w+)", re.search(r"^FEMALE_BODIES = \{(.*?)\}", src, re.M)[1])}
  for part in tpa.split("COPY_EXISTING ")[1:]:
    anim, sex = re.search(r"WRITE_LONG 0x28 0x(\w+)", part), re.search(r"WRITE_BYTE 0x275 (\d+)", part)
    if anim and int(anim[1], 16) in female and (not sex or sex[1] != "2"):
      out.append(f"{part.split()[0]}: female body 0x{anim[1]} without gender 2 at 0x275: it chants in a male voice")
  return out


def script_problems():
  """Each optional part installs on its own, so it must compile the mod's scripts its creatures use (howto/pitfalls.md)."""
  mod, out = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters"), []
  for f in sorted(glob.glob(os.path.join(mod, "lib", "*.tpa"))):
    tpa, own = open(f, encoding="utf-8").read(), set()
    for d in re.findall(r"^COMPILE ~pst_encounters/(baf/\w+)~", tpa, re.M):
      own |= {os.path.basename(b)[:-4] for b in glob.glob(os.path.join(mod, d, "*.baf"))}
    for ai in sorted(set(re.findall(r"WRITE_ASCII 0x248 ~(XQ\w+)~", tpa)) - own):
      out.append(f"lib/{os.path.basename(f)}: creatures use {ai}, which this component does not compile")
  return out


def facing_problems(g):
  """A Mausoleum creature on the spot of one of the game's own faces the same way (CLAUDE.md, creature rules)."""
  sys.path.insert(0, os.path.join(HERE, "mapgen"))
  import modgen
  bad = []
  for area, t in modgen.TOMB.items():
    was = {}
    for x, y, f in re.findall(r"^spawn_point\s*=\s*\[(\d+)\.(\d+):(\d+)\]", g.text(area, "INI"), re.M): was.setdefault((int(x), int(y)), int(f))
    ours = [e for _, group in t["groups"] for e in group if not isinstance(e, str)] + t["trap"]
    if not any((e[2], e[3]) in was for e in ours): bad.append(f"{area}: no spawn point of the game matches modgen.TOMB, facing not checked")
    for res, spec, x, y, facing in ours:
      if was.get((x, y), facing) != facing: bad.append(f"{area}: {res} at {x},{y} faces {facing}, the one it replaces faced {was[x, y]}")
  return bad


def roster_problems(g):
  """Slips in modgen.py's tables that build without an error and only show in game (research/howto/pitfalls.md)."""
  sys.path.insert(0, os.path.join(HERE, "mapgen"))
  import modgen
  bad, made = [], {os.path.basename(f)[:-4] for f in glob.glob(os.path.join(modgen.MOD, "baf", "*", "*.baf"))}
  for x in modgen.G:
    bad += [f"group {x['id']} ({x['name']}): {r} is not in C, nobody would appear" for r in modgen.members(x) if r not in modgen.C]
  for area, t in modgen.TOMB.items():  # the Mausoleum also uses the game's own creatures
    ours = {e[0] for _, group in t["groups"] for e in group if not isinstance(e, str)} | {e[0] for e in t["trap"]}
    bad += [f"{area}: no creature {r}, nobody would appear" for r in sorted(ours) if r not in modgen.C and not g.where(r, "CRE")]
  for r, c in modgen.C.items():
    if len(r) > 8: bad.append(f"{r}: a creature's code has 8 characters at most")
    if c["ai"] not in made and not g.where(c["ai"], "BCS"):
      bad.append(f"{r}: no script {c['ai']}, it would just stand there (casters need a row in CASTERS)")
    if not c["keep"] and c["wpn"] and not g.where(c["wpn"], "ITM"): bad.append(f"{r}: the game has no weapon {c['wpn']}")
    if not g.where(c["tpl"], "CRE"): bad.append(f"{r}: the game has no template creature {c['tpl']}")
  return bad


def tenement_problems(g):
  """The Tenement of Thugs replaces actors the game has, and more recruits must stand on walkable ground."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import are, editor_data, modgen
  bad = []
  for area, t in modgen.TENEMENT.items():
    a = are.parse_area(g, area)
    have = {}
    for x in a["actors"]:
      have.setdefault((x["cre"] or "").upper(), set()).add((x["x"], x["y"]))
    for old, new, x, y, _spec in t["replace"]:
      if (x, y) not in have.get(old, set()):
        bad.append(f"{area}: the game has no {old} at {x},{y} for the Tenement component to replace")
      if new not in modgen.C:
        bad.append(f"{area}: replace {old} at {x},{y} uses unknown creature {new}")
    for cre, spots in t["groups"]:
      if cre not in modgen.C:
        bad.append(f"{area}: recruit group uses unknown creature {cre}")
      for x, y, _face in spots:
        if not editor_data.walkable(area, x, y):
          bad.append(f"{area}: recruit spot {x},{y} is not walkable")
  return bad


def catacomb_problems(g):
  """The Catacombs component places its creatures in AR1402/AR1403 and replaces actors in AR1404."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import are, editor_data, modgen
  bad = []
  for area, spots in modgen.CAT_SPAWN.items():
    for cre, x, y, _face in spots:
      if cre not in modgen.C:
        bad.append(f"{area}: catacomb spawn uses unknown creature {cre}")
      elif not editor_data.walkable(area, x, y):
        bad.append(f"{area}: {cre} spawn at {x},{y} is not walkable")
  for area, old, new, x, y, _face in modgen.CAT_ARE_REPLACE:
    have = [(a['cre'] or "").upper() for a in are.parse_area(g, area)['actors']
            if (a['x'], a['y']) == (x, y)]
    if old not in have:
      bad.append(f"{area}: the game has no {old} at {x},{y} for the Catacombs component to replace")
    if new not in modgen.C:
      bad.append(f"{area}: replace {old} at {x},{y} uses unknown creature {new}")
  if not re.search(r"^cre_file[ \t]*=[ \t]*Varg[ \t\r]*$", g.text("AR1400", "INI"), re.M | re.I):
    bad.append("AR1400.INI: no Varg cre_file sections for the Catacombs component to change")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("cat"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Catacombs component and must not be in an ambush")
  return bad


def trash_problems(g):
  """Six thug actors in AR0108 and three Village Thug spawn sections in AR0109 that the component changes."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import are, modgen
  bad = []
  for area, reps in modgen.TRASH_ARE.items():
    a = are.parse_area(g, area)
    have = {}
    for x in a["actors"]:
      have.setdefault((x["cre"] or "").upper(), set()).add((x["x"], x["y"]))
    for old, new, x, y in reps:
      if (x, y) not in have.get(old, set()):
        bad.append(f"{area}: the game has no {old} at {x},{y} for the Trash Warrens thugs component to replace")
      if new not in modgen.C:
        bad.append(f"{area}: replace {old} at {x},{y} uses unknown creature {new}")
  for area, thugs in modgen.VILLAGE_THUGS.items():
    ini = g.text(area, "INI")
    for tmpl in thugs:
      n = len(re.findall(rf"^cre_file[ \t]*=[ \t]*{tmpl}[ \t\r]*$", ini, re.M | re.I))
      if n != 1:
        bad.append(f"{area}.INI: found {n} cre_file lines for {tmpl}, the Village Mage spawns need exactly one")
  for r in modgen.VILLAGE_CRE:
    if r not in modgen.C:
      bad.append(f"the Village Mage spawns use unknown creature {r}")
  return bad


def ravel_problems(g):
  """Ravel's Maze component: the 5min_tree_spawn trigit sections it changes must be in the game's AR0610.INI."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import editor_data, modgen
  bad = []
  for area, t in modgen.RAVEL_ONCE.items():
    if sorted(s[0] for s in t["spots"]) != sorted(modgen.RAVEL_POOL): bad.append(f"{area}: not one of each new creature is placed")
    for r, x, y, _f in t["spots"]:
      if not editor_data.walkable(area, x, y): bad.append(f"{area}: {r} at {x},{y} is not walkable")
  for area, sections in modgen.RAVEL.items():
    if {r for i in range(len(sections)) for r in modgen.ravel_list(i)} != set(modgen.RAVEL_POOL):
      bad.append(f"{area}: not every creature of the pool is in a section's list")
    text = g.text(area, "INI")
    group = re.search(r"^\[5min_tree_spawn\][^\[]*^critters[ \t]*=[ \t]*([^\r\n]*)", text, re.M | re.S | re.I)
    crit = [x.strip().lower() for x in (group[1].split(",") if group else [])]
    for section in sections:
      if not re.search(r"^\[" + re.escape(section) + r"\][^\[]*^cre_file[ \t]*=[ \t]*trigit[ \t\r]*$",
                       text, re.M | re.S | re.I):
        bad.append(f"{area}.INI: the game has no trigit [{section}] for the Ravel's Maze component")
      if section.lower() not in crit:
        bad.append(f"{area}.INI: [{section}] is not one of the 5min_tree_spawn critters")
    for new in modgen.RAVEL_POOL:
      if new not in modgen.C:
        bad.append(f"{area}: the Ravel's Maze pool uses unknown creature {new}")
      elif not modgen.C[new].get("rav"):
        bad.append(f"{area}: the Ravel's Maze pool uses {new}, which is not a Ravel's Maze creature")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("rav"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Ravel's Maze component and must not be in an ambush")
  return bad


def alley_problems(g):
  """Alley of Dangerous Angles component: its leaders and all the gang spawn sections must be in the clean game."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import are, modgen
  bad = []
  a = are.parse_area(g, modgen.ALLEY)
  for old, new, x, y in modgen.ALLEY_LEADERS:
    if not any((p["cre"] or "").upper() == old and (p["x"], p["y"]) == (x, y) for p in a["actors"]):
      bad.append(f"{modgen.ALLEY}: the game has no {old} at {x},{y} for the Alley component")
    if new not in modgen.C:
      bad.append(f"{modgen.ALLEY}: leader replace uses unknown creature {new}")
    elif not modgen.C[new].get("alley") or modgen.C[new]["tpl"] != old:
      bad.append(f"{modgen.ALLEY}: {new} must be an Alley creature built on {old}")
  text = g.text(modgen.ALLEY, "INI")
  for prefix, mage in modgen.ALLEY_GANGS:
    found = re.findall(rf"^cre_file[ \t]*=[ \t]*({prefix}[0-9]*)[ \t\r]*$", text, re.M | re.I)
    if len(found) != modgen.ALLEY_SECTIONS[prefix]:
      bad.append(f"{modgen.ALLEY}.INI: found {len(found)} {prefix} cre_file lines, the game has "
                 f"{modgen.ALLEY_SECTIONS[prefix]} for the Alley component")
    if mage not in modgen.C:
      bad.append(f"{modgen.ALLEY}: gang mage {mage} is not a creature")
    elif not modgen.C[mage].get("alley") or modgen.C[mage]["tpl"] != prefix.upper():
      bad.append(f"{modgen.ALLEY}: gang mage {mage} must be an Alley creature built on {prefix.upper()}")
  for r, c in modgen.C.items():
    if c.get("alley") and (c["tpl"] not in ("KRYSTALL", "RWILL", "GATHUG", "BATHUG")):
      bad.append(f"{modgen.ALLEY}: {r} has unexpected template {c['tpl']}")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("alley"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Alley component and must not be in an ambush")
  mod = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  tpa = open(os.path.join(mod, "lib", "alley.tpa"), encoding="utf-8").read()
  for prefix, mage in modgen.ALLEY_GANGS:
    ratio = f"cre_file = \\1,\\1,\\1,{mage.lower()}\\2"
    if ratio not in tpa:
      bad.append(f"{modgen.ALLEY}.INI: the installer does not put {prefix} three times and {mage} once")
  for r in ("XQKRYST", "XQRWILL"):
    for item in modgen.C[r].get("items", ()):
      if f"ADD_CRE_ITEM ~{item}~ #1 #0 #0" not in tpa:
        bad.append(f"{modgen.ALLEY}: {r}'s {item} is not installed with one charge")
  return bad


def loot_problems(g):
  """`items` are items of the game that can be used, and nobody who respawns or ambushes has any (the Alley's leaders use theirs)."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import struct
  import modgen
  again = {r for x in modgen.G for r in modgen.members(x)} | {r for e in modgen.UNDER_ENCOUNTERS for r in e[5]} \
    | {r for sq in modgen.BAAT_SQUADS.values() for *_, codes in sq for r in codes} | set(modgen.RAVEL_POOL)
  bad = []
  for r, c in modgen.C.items():
    if c["items"] and r in again: bad.append(f"{r} has items but comes again and again: they could be farmed")
    for i in c["items"]:
      d = g.read(i, "ITM")
      if d is None: bad.append(f"{r}: the game has no item {i}")
      elif not struct.unpack_from("<H", d, 0x68)[0]: bad.append(f"{r}: {i} has no ability, it cannot be used")
  return bad


def part_problems():
  """modgen.PARTS (the editor's modded filter) lists every area the written component files change, and no other."""
  import glob, re
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import modgen
  mod, bad = os.path.join(HERE, "..", "..", "mod", "pst_encounters"), []
  tp2 = open(os.path.join(mod, "pst_encounters.tp2"), encoding="utf-8").read()
  files = {int(n): f for n, f in re.findall(r"DESIGNATED (\d+)\s+(?:(?!BEGIN).)*?INCLUDE ~pst_encounters/lib/(\w+)\.tpa~", tp2, re.S)}
  parts = {n: set(areas) for n, _t, areas in modgen.PARTS}
  for n, f in files.items():
    if n < 10: continue
    if n not in parts:
      bad.append(f"component {n} ({f}.tpa) is not in modgen.PARTS: the editor would call its areas untouched")
      continue
    text = open(os.path.join(mod, "lib", f + ".tpa"), encoding="utf-8").read()
    names = set(re.findall(r"~(AR\d{4})\.(?:ARE|INI|BCS)~", text))
    for d in re.findall(r"COMPILE ~pst_encounters/(baf/\w+)~", text):
      for b in glob.glob(os.path.join(mod, d, "*.baf")):
        m = re.match(r"(AR\d{4})\w*\.baf$", os.path.basename(b))
        names |= {m[1]} if m else set()
    for b in re.findall(r"EXTEND_TOP ~BALDUR\.BCS~ ~pst_encounters/([\w/]+\.baf)~", text):
      names |= set(re.findall(r'AreaCheck\("(AR\d{4})"\)', open(os.path.join(mod, b), encoding="utf-8").read()))
    if names != parts[n]:
      bad.append(f"modgen.PARTS {n}: lists {sorted(parts[n])}, but {f}.tpa changes {sorted(names)}")
  return bad


def spawn_name_problems():
  """Every creature of ours that a spawn list or script names is one the mod builds. The game skips a wrong name without a word:
  until 2026-12-30 the wererat lists said xqwrshm for XQWSHM, and one wererat in four was simply missing."""
  import glob, re
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import modgen
  mod, bad = os.path.join(HERE, "..", "..", "mod", "pst_encounters"), []
  have = {c.upper() for c in modgen.C}
  for f in glob.glob(os.path.join(mod, "lib", "*.tpa")):  # and the copies of them, such as the Mausoleum's trap skeletons
    have |= {n.upper() for n in re.findall(r"override/(\w+)\.CRE", open(f, encoding="utf-8").read(), re.I)}
  for f in glob.glob(os.path.join(mod, "lib", "*.tpa")) + glob.glob(os.path.join(mod, "baf", "**", "*.baf"), recursive=True):
    text = open(f, encoding="utf-8", errors="replace").read()
    names = set(re.findall(r'CreateCreature\w*\("(xq\w+)"', text, re.I))
    for line in text.splitlines():
      if "cre_file" in line.lower():
        names |= set(re.findall(r"(?<=[,=~ ])(xq\w+)", line.split("cre_file")[-1], re.I))
    for n in sorted({n.upper() for n in names} - have):
      bad.append(f"{os.path.relpath(f, mod)}: spawns {n}, which the mod does not build")
  return bad


def scope_problems():
  """An area's own variable written as a GLOBAL one is another variable, which the game never reads (Undersigil, 2026-12-30)."""
  import glob, re
  bad = []
  for f in glob.glob(os.path.join(HERE, "..", "..", "mod", "pst_encounters", "baf", "**", "*.baf"), recursive=True):
    for v in sorted(set(re.findall(r'"(AR\d{4}[A-Za-z]\w*|GLOBAL\w+)","GLOBAL"', open(f, encoding="utf-8").read()))):
      bad.append(f'{os.path.basename(f)}: {v} names its scope twice: write ("{v[6:]}","{v[:6]}")')
  return bad


def under_problems(g):
  """Undersigil component: the fixed points are the game's, every offset is walkable, and nobody moves into an ambush."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import editor_data, modgen, scripts
  bad = []
  for name, spec in modgen.UNDER_SCRIPTS.items():
    blocks = scripts.load(g, name)
    if blocks is None:
      bad.append(f"{name}: the game has no script for the Undersigil component")
      continue
    text = scripts.text(blocks)
    for x, y in modgen.UNDER_SPOTS[spec["spots"]]:
      if f"[{x}.{y}]" not in text:
        bad.append(f"{name}: the game has no spawn point {x},{y} for the Undersigil component")
  for enc in modgen.UNDER_ENCOUNTERS:
    name, _w, _lo, _hi, _deep, codes = enc
    if len(codes) not in modgen.UNDER_FORM:
      bad.append(f"Undersigil encounter {name}: no formation for {len(codes)} creatures")
      continue
    for code in codes:
      if code not in modgen.C and not g.where(code, "CRE"):
        bad.append(f"Undersigil encounter {name}: unknown creature {code}")
  for name, spec in modgen.UNDER_SCRIPTS.items():
    for band in (6, 7, 8, 9):
      if not any(e[2] <= band <= e[3] and (spec["deep"] or not e[4]) for e in modgen.UNDER_ENCOUNTERS):
        bad.append(f"{name}: no Undersigil encounter at party level band {band}")
    for _ename, _w, _lo, _hi, _deep, codes in modgen.UNDER_ENCOUNTERS:
      if not (_deep and not spec["deep"]):
        for x, y in modgen.UNDER_SPOTS[spec["spots"]]:
          for code, (dx, dy) in zip(codes, modgen.UNDER_FORM.get(len(codes), [])):
            if not editor_data.walkable(modgen.UNDER, x + dx, y + dy):
              bad.append(f"{name}: Undersigil spawn {code} at {x + dx},{y + dy} is not walkable")
  used = {code for *_, codes in modgen.UNDER_ENCOUNTERS for code in codes}
  for var, _t, spots in modgen.UNDER_ONCE:
    for r, x, y, _f in spots:
      if r in used: bad.append(f"{var}: {r} is placed once and must not be in the random squads")
      if not editor_data.walkable(modgen.UNDER, x, y): bad.append(f"{var}: {r} at {x},{y} is not walkable")
  used |= {s[0] for *_, spots in modgen.UNDER_ONCE for s in spots}
  unused = set(modgen.UNDER_UNUSED)
  for r in modgen.UNDER_CRE:
    if r in unused:
      if r in used:
        bad.append(f"Undersigil creature {r} is in an encounter but marked unused")
    elif r not in used:
      bad.append(f"Undersigil creature {r} is in no encounter")
  for r in unused:
    if r not in modgen.UNDER_CRE:
      bad.append(f"Undersigil unused creature {r} is not in UNDER_CRE")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("under"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Undersigil component and must not be in an ambush")
  mod = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  tpa = open(os.path.join(mod, "lib", "undersigil.tpa"), encoding="utf-8").read()
  for r in modgen.UNDER_CRE:
    if f"~override/{r}.CRE~" not in tpa:
      bad.append(f"Undersigil: {r} is not installed by lib/undersigil.tpa")
  for name in list(modgen.UNDER_SCRIPTS) + list(modgen.UNDER_AI):
    if not os.path.exists(os.path.join(mod, "baf", "undersigil", name + ".baf")):
      bad.append(f"Undersigil: no script {name}.baf was generated")
  return bad


def wrat_problems(g):
  """Wererat shamans component: the 22 generic wererats of AR1600, not the named guards, and nobody comes in an ambush."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import modgen
  bad = []
  text = g.text(modgen.WRAT, "INI")
  sections = {}
  for m in re.finditer(r"^\[wererat(\d+)\][^\n]*\n(.*?)(?=^\[|\Z)", text, re.M | re.S):
    n, body = int(m.group(1)), m.group(2)
    sp = re.search(r"^spec[ \t]*=[ \t]*\[0\.0\.0\.0\.0\.0\.(\d+)\]", body, re.M)
    cf = re.search(r"^cre_file[ \t]*=[ \t]*([^\r\n]+)", body, re.M)
    sections[n] = (int(sp.group(1)) if sp else None, cf.group(1).strip().lower() if cf else "",
                   bool(re.search(r"^dialog[ \t]*=", body, re.M | re.I)))
  got = {n: s for n, (s, _cf, _d) in sections.items() if s is not None}
  if got != modgen.WRAT_SHM:
    bad.append(f"{modgen.WRAT}.INI: the generic wererat sections/specs differ from WRAT_SHM: {got}")
  for n in modgen.WRAT_SHM:
    if n not in sections or not sections[n][1].startswith("wrat"):
      bad.append(f"{modgen.WRAT}.INI: wererat{n} has no wrat cre_file")
  for n in (8, 9):
    if n not in sections or not sections[n][2]:
      bad.append(f"{modgen.WRAT}.INI: named guard wererat{n} is missing or has no dialogue")
  if 8 in modgen.WRAT_SHM or 9 in modgen.WRAT_SHM:
    bad.append("WRAT_SHM includes a named guard (wererat8/9)")
  for r in modgen.WRAT_CRE:
    if not modgen.C.get(r, {}).get("wshm"):
      bad.append(f"Wererat shamans: {r} has no wshm marker")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("wshm"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Wererat shamans component and must not be in an ambush")
  mod = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  tpa = open(os.path.join(mod, "lib", "wererats.tpa"), encoding="utf-8").read()
  for r in modgen.WRAT_CRE:
    if f"~override/{r}.CRE~" not in tpa:
      bad.append(f"Wererat shamans: {r} is not installed by lib/wererats.tpa")
  if not os.path.exists(os.path.join(mod, "baf", "wererats", "XQWSHM.baf")):
    bad.append("Wererat shamans: no script baf/wererats/XQWSHM.baf was generated")
  return bad


def wrmg_problems(g):
  """Wererat mages component: three of AR0508's ten wererats are at the spots the installer changes, and nobody comes in an ambush."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE]
  import are, modgen
  bad = []
  a = are.parse_area(g, modgen.WRMG)
  have = {}
  for x in a["actors"]:
    have.setdefault((x["cre"] or "").upper(), set()).add((x["x"], x["y"]))
  for old, new, x, y in modgen.WRMG_ARE:
    if (x, y) not in have.get(old, set()):
      bad.append(f"{modgen.WRMG}: the game has no {old} at {x},{y} for the Wererat mages component")
    if new not in modgen.C:
      bad.append(f"{modgen.WRMG}: Wererat mage replace uses unknown creature {new}")
    elif not modgen.C[new].get("wrmg"):
      bad.append(f"{modgen.WRMG}: {new} is not a Wererat mages component creature")
  n = sum(1 for x in a["actors"] if (x["cre"] or "").upper() == "WERERAT")
  if n != 10:
    bad.append(f"{modgen.WRMG}: found {n} WERERAT actors, expected 10 for the Wererat mages component")
  for r in modgen.WRMG_CRE:
    if not modgen.C.get(r, {}).get("wrmg"):
      bad.append(f"Wererat mages: {r} has no wrmg marker")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("wrmg"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Wererat mages component and must not be in an ambush")
  mod = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  tpa = open(os.path.join(mod, "lib", "wereratmages.tpa"), encoding="utf-8").read()
  for r in modgen.WRMG_CRE:
    if f"~override/{r}.CRE~" not in tpa:
      bad.append(f"Wererat mages: {r} is not installed by lib/wereratmages.tpa")
  if not os.path.exists(os.path.join(mod, "baf", "wereratmages", "XQWRMG.baf")):
    bad.append("Wererat mages: no script baf/wereratmages/XQWRMG.baf was generated")
  return bad


def newpart_problems(g):
  """Escaped prisoners and Dead Nations: the actors they replace are in the clean game, the added ones stand on walkable ground, every
  creature is installed and used, and none of them comes in an ambush."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import are, editor_data, modgen
  bad, mod = [], os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  for title, area, rows, add, codes, lib in (("Escaped prisoners", modgen.ESC, modgen.ESC_ARE, modgen.ESC_ADD, modgen.ESC_CRE, "escaped"),
                                             ("Dead Nations", modgen.DEAD, modgen.DEAD_ARE, {}, modgen.DEAD_CRE, "deadnations")):
    have = [((x["cre"] or "").upper(), x["x"], x["y"]) for x in are.parse_area(g, area)["actors"]]
    for old, _new, x, y in rows:
      if have.count((old, x, y)) != 1: bad.append(f"{title}: the game has no single {old} at {x},{y} in {area}")
    used = {new for _old, new, _x, _y in rows}
    for t in add.values():
      for r, x, y, _f in t["spots"]:
        used.add(r)
        if not editor_data.walkable(area, x, y): bad.append(f"{title}: {r} at {x},{y} in {area} is not on walkable ground")
    if used != set(codes): bad.append(f"{title}: creatures placed and creatures made differ: {sorted(used ^ set(codes))}")
    tpa = open(os.path.join(mod, "lib", lib + ".tpa"), encoding="utf-8").read()
    for r in codes:
      if f"~override/{r}.CRE~" not in tpa: bad.append(f"{title}: {r} is not installed by lib/{lib}.tpa")
  n = sum(1 for x in are.parse_area(g, modgen.DEAD)["actors"] if re.fullmatch(r"DN_SKEL\d", (x["cre"] or "").upper()))
  if n != 17: bad.append(f"Dead Nations: found {n} generic skeletons, expected 17")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("part"): bad.append(f"group {x['id']} ({x['name']}): {r} belongs to an optional component and must not be in an ambush")
  return bad


def baat_problems(g):
  """Baator and Outlands component: the fixed points are the game's, every spot is walkable, the squads exist, no ambush has its creatures."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import editor_data, modgen, scripts
  bad, mod = [], os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  for name, spec in modgen.BAAT_SCRIPTS.items():
    blocks = scripts.load(g, name)
    text = scripts.text(blocks) if blocks is not None else ""
    out = open(os.path.join(mod, "baf", "baator", name + ".baf"), encoding="utf-8").read()
    if f'SetGlobal("Spawn_Set","AR1000",{spec["next"]})' not in out:
      bad.append(f"{name}: does not advance AR1000's own Spawn_Set")
    for x, y in modgen.BAAT_SPOTS[spec["spots"]]:
      if f"[{x}.{y}]" not in text:
        bad.append(f"{name}: the game has no spawn point {x},{y} for the Baator component")
      for _n, _w, codes in modgen.BAAT_SQUADS[spec["hard"]]:
        if codes and not editor_data.walkable(modgen.BAAT, x, y):
          bad.append(f"{name}: Baator spawn {codes[0]} at {x},{y} is not walkable")
        for r in codes:
          if r in modgen.C: bad.append(f"{name}: {r} is placed once and must not be in Baator's random squads")
  used = {c for sq in modgen.BAAT_SQUADS.values() for *_, codes in sq for c in codes}
  for area, rows in modgen.BAAT_ONCE.items():
    for var, _t, spots in rows:
      for r, x, y, _f in spots:
        used.add(r)
        if not editor_data.walkable(area, x, y):
          bad.append(f"{var}: {area} spawn {r} at {x},{y} is not walkable")
  used.add("XQBPTF")  # the attack on Fhjull: one Cornugon in the clean INI, which the scenes find by its script name
  corn = re.findall(r"^\[corn\][^\[]*", g.text(modgen.FHJU, "INI"), re.M | re.I)
  if len(corn) != 1 or not re.search(r"^cre_file\s*=\s*Cornug\s*$", corn[0], re.M) or not re.search(r"^script_name\s*=\s*Corn\s*$", corn[0], re.M):
    bad.append("AR1101.INI: no Cornugon named Corn in the attack on Fhjull for the Baator component to change")
  for hard, sq in modgen.BAAT_SQUADS.items():
    if sum(w for _n, w, _c in sq) != 100:
      bad.append(f"Baator squads ({'hard' if hard else 'light'}): the weights do not add up to 100")
  for r in used:
    if r not in modgen.C and not g.where(r.upper(), "CRE"):
      bad.append(f"Baator component: unknown creature {r}")
  tpa = open(os.path.join(mod, "lib", "baator.tpa"), encoding="utf-8").read()
  for r in modgen.BAAT_CRE:
    if r not in used:
      bad.append(f"Baator creature {r} never appears")
    if f"~override/{r}.CRE~" not in tpa:
      bad.append(f"Baator: {r} is not installed by lib/baator.tpa")
    if modgen.C[r]["rearm"] and not g.where(modgen.C[r]["rearm"], "ITM"):
      bad.append(f"{r}: the game has no weapon {modgen.C[r]['rearm']}")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("baat"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Baator component and must not be in an ambush")
  return bad


def curst_problems(g):
  """Curst component: its replaced and removed actors are in the clean game, its added pair stands on walkable ground,
  and none of its creatures can come in an ambush."""
  sys.path[:0] = [os.path.join(HERE, "mapgen"), HERE, os.path.join(HERE, "editor")]
  import are, editor_data, modgen
  bad = []
  for area, reps in modgen.CURST_ARE.items():
    a = are.parse_area(g, area)
    have = {}
    for x in a["actors"]:
      have.setdefault((x["cre"] or "").upper(), set()).add((x["x"], x["y"]))
    for old, new, x, y in reps:
      if (x, y) not in have.get(old, set()):
        bad.append(f"{area}: the game has no {old} at {x},{y} for the Curst component")
      if new not in modgen.C:
        bad.append(f"{area}: Curst replace uses unknown creature {new}")
      elif not modgen.C[new].get("curst"):
        bad.append(f"{area}: {new} is not a Curst component creature")
    for old, x, y in modgen.CURST_GONE.get(area, []):
      if (x, y) not in have.get(old, set()):
        bad.append(f"{area}: the game has no {old} at {x},{y} for the Curst component to remove")
  for area, t in modgen.CURST_ADD.items():
    for cre, x, y, _face in t["spots"]:
      if cre not in modgen.C and not g.where(cre, "CRE"):
        bad.append(f"{area}: Curst add uses unknown creature {cre}")
      if not editor_data.walkable(area, x, y):
        bad.append(f"{area}: Curst add {cre} at {x},{y} is not walkable")
  for r, c in modgen.C.items():
    if c.get("curst") and r not in modgen.CURST_CRE:
      bad.append(f"Curst creature {r} is not in CURST_CRE")
  for r in modgen.CURST_CRE:
    if not modgen.C.get(r, {}).get("curst"):
      bad.append(f"Curst creature {r} has no curst marker")
  for x in modgen.G:
    for r in modgen.members(x):
      if modgen.C.get(r, {}).get("curst"):
        bad.append(f"group {x['id']} ({x['name']}): {r} belongs to the Curst component and must not be in an ambush")
  mod = os.path.join(os.path.dirname(ROOT), "mod", "pst_encounters")
  tpa = open(os.path.join(mod, "lib", "curst.tpa"), encoding="utf-8").read()
  baf = open(os.path.join(mod, "baf", "curst", "XQCRST.baf"), encoding="utf-8").read()
  for area, t in modgen.CURST_ADD.items():
    for cre, x, y, face in t["spots"]:
      if f'CreateCreature("{cre}",[{x}.{y}],{face})' not in baf:
        bad.append(f"{area}: baf/curst/XQCRST.baf does not create {cre} at {x},{y} with facing {face}")
  if "EXTEND_TOP ~BALDUR.BCS~ ~pst_encounters/baf/curst/XQCRST.baf~" not in tpa:
    bad.append("Curst: lib/curst.tpa does not put XQCRST.baf on BALDUR.BCS")
  if "XQCRSGON" not in tpa:
    bad.append("Curst: lib/curst.tpa does not use the removal script XQCRSGON")
  return bad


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
  bad += caster_problems()
  bad += script_problems()
  bad += facing_problems(game("pstee_clean"))
  bad += roster_problems(game("pstee_clean"))
  bad += tenement_problems(game("pstee_clean"))
  bad += catacomb_problems(game("pstee_clean"))
  bad += trash_problems(game("pstee_clean"))
  bad += ravel_problems(game("pstee_clean"))
  bad += alley_problems(game("pstee_clean"))
  bad += under_problems(game("pstee_clean"))
  bad += scope_problems()
  bad += part_problems()
  bad += spawn_name_problems()
  bad += curst_problems(game("pstee_clean"))
  bad += wrat_problems(game("pstee_clean"))
  bad += wrmg_problems(game("pstee_clean"))
  bad += baat_problems(game("pstee_clean"))
  bad += loot_problems(game("pstee_clean"))
  bad += newpart_problems(game("pstee_clean"))
  n = {s: sum(v == s for v in state.values()) for s in ("done", "in progress", "skeleton")}
  print("documents:", ", ".join(f"{v} {k}" for k, v in n.items()))
  if "--todo" in a:
    for k, v in sorted(state.items()):
      if v != "done": print(f"  {v:12} {k}")
  for b in bad: print("PROBLEM", b)
  print("check:", f"{len(bad)} problems" if bad else "ok")
  return bool(bad)


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
