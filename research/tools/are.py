"""ARE reader: everything in an area file, for PST:EE (ARE V1.0 layout).

  python -I are.py AREA [GAME]     one area, human-readable dump
  python -I are.py all [GAME]      every ARE -> .cache/are/AREA.json, plus a summary
  python -I are.py check [GAME]    parse every ARE and cross-check the counts against
                                   planescape/areas/area_index.csv; report any failure

Offsets: iesdp-master/file_formats/ie_formats/are_v1.htm, corrected against the real files
(AR0400, 2026-12-16):
  - PST:EE ARE is V1.0. Actor scripts are General/Class/Race/Default/Specific, not the
    BG2 combat/movement/team slots.
  - The doc's V9.1 header does not apply; the V1.0 header below is what the files hold.
  - Door offset is 0xA8 and door count 0xA4; 0x9C/0xA0 (explored size/offset) are 0/vestigial
    in PST:EE - the explored mask lives in the save, not the ARE.
  - PST:EE automap notes are 48 bytes (x word, y word, tlk strref, location) and text lives
    in dialog.tlk, not the 500-byte inline text the doc shows for the original PST.
  - Entrance stride is 0x68 (32 name + 2 x + 2 y + 2 orientation + 66 unused), container
    stride 0xC0, door stride 0xC8, animation stride 0x4C, note stride 48.
Section order in the file varies; every section is found by its header offset.
"""
import json, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr

OUT = os.path.dirname(HERE)
CACHE = os.path.join(OUT, ".cache", "are")

# ---- named bits -------------------------------------------------------------
# IESDP says actor bit 0 is "CRE attached (0=yes,1=no)"; in all 1,135 PST:EE actors bit 0 is
# set exactly when a CRE resref is present, so here bit 0 = CRE attached (VERIFIED 2026-12-16).
ACTOR_FLAGS = {0: "cre_attached", 1: "has_seen_party", 2: "invulnerable", 3: "override_script_name"}
# ARE V1.0 doc's PST area-type bits. The game's AREATYPE.IDS only lists the classic BG bits and
# does not match: AR1000 = bit 5 (Baator) and AR1200 = bit 7 (Fortress of Regrets) confirm the
# doc layout (VERIFIED 2026-12-16). Bit 1 on PST = Hive night, per the doc (INFERRED, untested).
AREA_TYPE_BITS = {0: "hive", 1: "hive_night", 2: "clerks_ward", 3: "lower_ward", 4: "ravels_maze",
                  5: "baator", 6: "rubikon", 7: "fortress_of_regrets", 8: "curst", 9: "carceri",
                  10: "outdoors"}
REGION_FLAGS = {0: "key_required", 1: "reset_trap", 2: "party_required", 3: "detectable", 4: "npc_activates",
                5: "tutorial_only", 6: "anyone_activates", 7: "no_string", 8: "deactivated", 9: "party_only",
                10: "alternative_point", 11: "door_closed"}
REGION_TYPES = {0: "proximity_trigger", 1: "info_point", 2: "travel_region"}
CONTAINER_FLAGS = {0: "locked", 1: "disable_if_no_owner", 2: "magically_locked", 3: "trap_resets", 4: "remove_only", 5: "disabled"}
CONTAINER_TYPES = {0: "n/a", 1: "bag", 2: "chest", 3: "drawer", 4: "pile", 5: "table", 6: "shelf", 7: "altar",
                   8: "nonvisible", 9: "spellbook", 10: "body", 11: "barrel", 12: "crate"}
DOOR_FLAGS = {0: "open", 1: "locked", 2: "reset_trap", 3: "trap_detectable", 4: "broken", 5: "cant_close",
              6: "linked", 7: "hidden", 8: "found", 9: "no_block_los", 10: "remove_key", 11: "ignore_obstacles"}
AMBIENT_FLAGS = {0: "enabled", 1: "no_environmental_effects", 2: "global", 3: "random_pick", 4: "low_mem_sounds"}
ITEM_FLAGS = {0: "identified", 1: "unstealable", 2: "stolen", 3: "undroppable"}
ANIM_FLAGS = {0: "enabled", 1: "blended", 2: "non_self_illuminated", 3: "partial_animation", 4: "synchronized",
              5: "random_start_frame", 6: "wall_doesnt_hide", 7: "disabled_on_slow", 8: "alt_blending",
              9: "play_all_frames", 10: "use_palette_bitmap", 11: "mirrored", 12: "show_in_combat", 16: "cover_animations"}
NEIGHBOR_BITS = {0: "party_required", 1: "party_enabled"}


def flags(v, names):
  """names maps bit position -> name."""
  return [n for b, n in names.items() if v >> b & 1]


def ids_flags(v, idstab):
  """Decode a value against an IDS table whose keys are masks (1, 2, 4, ...)."""
  return [idstab.get(1 << b, "?bit%d" % b) for b in range(32) if v >> b & 1]


def hours(mask):
  """24-bit appearance schedule -> 'always' / 'never' / merged 30-min-offset hour ranges."""
  if mask is None: return ""
  if mask >= 0xFFFFFF: return "always"
  if not mask: return "never"
  on = [b for b in range(24) if mask >> b & 1]
  out, start, prev = [], on[0], on[0]
  for b in on[1:] + [-99]:
    if b == prev + 1: prev = b; continue
    fmt = lambda m: "%02d:%02d" % (m // 60 % 24, m % 60)
    out.append("%s-%s" % (fmt(30 + 60 * start), fmt(30 + 60 * (prev + 1))))
    if b == -99: break
    start = prev = b
  return ",".join(out)


def ids(g, name):
  r = {}
  for line in (g.text(name, "IDS") or "").splitlines():
    p = line.split(None, 1)
    if len(p) == 2 and re.match(r"(0x[0-9a-f]+|\d+)$", p[0], re.I):
      r.setdefault(int(p[0], 0), p[1].strip())
  return r


def s8(b): return cstr(b)


# ---- sections ---------------------------------------------------------------
def parse_actor(d, o, g):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  f = i(0x28)
  cre = s8(d[o + 0x80:o + 0x88])
  return {
    "name": s8(d[o:o + 32]), "x": i(0x20, "<H"), "y": i(0x22, "<H"),
    "dest_x": i(0x24, "<H"), "dest_y": i(0x26, "<H"),
    "flags": flags(f, ACTOR_FLAGS), "flags_raw": f,
    "random_monster": i(0x2C, "<H"), "cre": cre or None,
    "animation_id": "0x%04X" % i(0x30) if i(0x30) else None, "orientation": i(0x34, "<H"),
    "removal_timer": i(0x38, "<i"), "move_restriction": i(0x3C, "<H"),
    "schedule": hours(i(0x40)), "schedule_raw": i(0x40),
    "dialog": s8(d[o + 0x48:o + 0x50]) or None,
    "scripts": {"override": s8(d[o + 0x50:o + 0x58]), "general": s8(d[o + 0x58:o + 0x60]),
                "class": s8(d[o + 0x60:o + 0x68]), "race": s8(d[o + 0x68:o + 0x70]),
                "default": s8(d[o + 0x70:o + 0x78]), "specific": s8(d[o + 0x78:o + 0x80])},
    "embedded_cre": {"offset": i(0x88), "size": i(0x8C)} if i(0x8C) else None,
  }


def parse_region(d, o, g):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from(t := "<H", d, o + f)[0]
  info = i(0x64)
  return {
    "name": s8(d[o:o + 32]), "type": REGION_TYPES.get(i(0x20, "<H"), i(0x20, "<H")),
    "vertices": i(0x2A, "<H"), "vertex_index": i(0x2C), "trigger_value": i(0x30),
    "destination": s8(d[o + 0x38:o + 0x40]) or None, "entrance": s8(d[o + 0x40:o + 0x60]) or None,
    "flags": flags(i(0x60), REGION_FLAGS), "info_strref": info or None,
    "info_text": g.tlk(info) if info else None,
    "trap_detect": h(0x68), "trap_remove": h(0x6A), "trapped": h(0x6C),
    "key": s8(d[o + 0x74:o + 0x7C]) or None, "script": s8(d[o + 0x7C:o + 0x84]) or None,
    "sound": s8(d[o + 0xAC:o + 0xB4]) or None,
    "speaker_strref": i(0xB8) or None,
    "speaker": g.tlk(i(0xB8)) if i(0xB8) else None,
    "dialog": s8(d[o + 0xBC:o + 0xC4]) or None,
  }


def parse_spawn(d, o):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  cre = [s8(d[o + 0x24 + 8 * k:o + 0x2C + 8 * k]) for k in range(10)]
  return {"name": s8(d[o:o + 32]), "x": h(0x20), "y": h(0x22),
          "creatures": [c for c in cre if c], "count": h(0x74), "base_number": h(0x76),
          "frequency": h(0x78), "method": h(0x7A), "removal_timer": i(0x7C, "<i"),
          "max_creatures": h(0x84), "enabled": h(0x86), "schedule": hours(i(0x88)),
          "probability_day": h(0x8C), "probability_night": h(0x8E)}


def parse_entrance(d, o):
  return {"name": s8(d[o:o + 32]), "x": struct.unpack_from("<H", d, o + 0x20)[0],
          "y": struct.unpack_from("<H", d, o + 0x22)[0],
          "orientation": struct.unpack_from("<H", d, o + 0x24)[0]}


def parse_item(d, o):
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  return {"resref": s8(d[o:o + 8]) or None, "expires": h(0x08), "qty": [h(0x0A), h(0x0C), h(0x0E)],
          "flags": flags(struct.unpack_from("<I", d, o + 0x10)[0], ITEM_FLAGS)}


def parse_container(d, o, item_off, g):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  n, first = i(0x44), i(0x40)
  items = [parse_item(d, item_off + (first + k) * 0x12) for k in range(n)] if item_off else []
  return {"name": s8(d[o:o + 32]), "x": h(0x20), "y": h(0x22),
          "type": CONTAINER_TYPES.get(h(0x24), h(0x24)), "lock_difficulty": h(0x26),
          "flags": flags(i(0x28), CONTAINER_FLAGS), "trapped": h(0x30),
          "items": items, "trap_script": s8(d[o + 0x48:o + 0x50]) or None,
          "owner": s8(d[o + 0x58:o + 0x78]) or None, "key": s8(d[o + 0x78:o + 0x80]) or None,
          "break_difficulty": i(0x80), "lockpick_strref": i(0x84) or None}


def parse_ambient(d, o):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  snd = [s8(d[o + 0x30 + 8 * k:o + 0x38 + 8 * k]) for k in range(h(0x80))]
  return {"name": s8(d[o:o + 32]), "x": h(0x20), "y": h(0x22), "radius": h(0x24), "height": h(0x26),
          "sounds": [s for s in snd if s], "base_time": i(0x84), "deviation": i(0x88),
          "schedule": hours(i(0x8C)), "flags": flags(i(0x90), AMBIENT_FLAGS)}


def parse_variable(d, o):
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  types = {0: "int", 1: "float", 2: "script", 3: "resref", 4: "strref", 5: "dword"}
  t = h(0x20)
  v = {"name": s8(d[o:o + 32]), "type": types.get(t, t)}
  if t == 0: v["value"] = struct.unpack_from("<i", d, o + 0x28)[0]
  elif t == 5: v["value"] = struct.unpack_from("<I", d, o + 0x24)[0]
  elif t == 2: v["value"] = s8(d[o + 0x34:o + 0x54])
  else: v["value"] = struct.unpack_from("<I", d, o + 0x24)[0]
  return v


def parse_door(d, o, g):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  spk = i(0xB4)
  return {"name": s8(d[o:o + 32]), "id": s8(d[o + 0x20:o + 0x28]),
          "flags": flags(i(0x28), DOOR_FLAGS), "hp": h(0x54), "ac": h(0x56),
          "trapped": h(0x70), "key": s8(d[o + 0x78:o + 0x80]) or None,
          "script": s8(d[o + 0x80:o + 0x88]) or None, "secret_difficulty": i(0x88),
          "lock_difficulty": i(0x8C),
          "lockpick_strref": i(0x98) or None, "lockpick_text": g.tlk(i(0x98)) if i(0x98) else None,
          "travel_trigger": s8(d[o + 0x9C:o + 0xB4]) or None,
          "speaker_strref": spk or None, "speaker": g.tlk(spk) if spk else None,
          "dialog": s8(d[o + 0xB8:o + 0xC0]) or None}


def parse_anim(d, o):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  return {"name": s8(d[o:o + 32]), "x": h(0x20), "y": h(0x22), "schedule": hours(i(0x24)),
          "bam": s8(d[o + 0x28:o + 0x30]) or None, "sequence": h(0x30), "frame": h(0x32),
          "flags": flags(i(0x34), ANIM_FLAGS), "height": h(0x38), "transparency": h(0x3A),
          "start_frame": h(0x3C), "palette": s8(d[o + 0x40:o + 0x48]) or None}


def parse_songs(d, o, songs):
  i = lambda f: struct.unpack_from("<i", d, o + f)[0]
  r = lambda f: s8(d[o + f:o + f + 8]) or None
  song = {k: songs.get(v, v) for k, v in (("day", i(0)), ("night", i(4)), ("win", i(8)),
                                          ("battle", i(12)), ("lose", i(16)))}
  return {"songs": song, "alt_music": [i(0x14 + 4 * k) for k in range(5)],
          "day_ambient": [r(0x28), r(0x30)], "day_ambient_volume": i(0x38),
          "night_ambient": [r(0x3C), r(0x44)], "night_ambient_volume": i(0x4C), "reverb": i(0x50)}


def parse_rest(d, o, g):
  i = lambda f, t="<I": struct.unpack_from(t, d, o + f)[0]
  h = lambda f: struct.unpack_from("<H", d, o + f)[0]
  n = h(0x98)
  return {"name": s8(d[o:o + 32]),
          "creatures": [s8(d[o + 0x48 + 8 * k:o + 0x50 + 8 * k]) for k in range(min(n, 10))],
          "count": n, "difficulty": h(0x9A), "removal_time": i(0x9C), "max_creatures": h(0xA4),
          "enabled": h(0xA6), "probability_day": h(0xA8), "probability_night": h(0xAA),
          "texts": [g.tlk(i(0x20 + 4 * k)) for k in range(10) if i(0x20 + 4 * k)]}


def parse_note(d, o, g):
  x, y = struct.unpack_from("<2H", d, o)
  ref, loc = struct.unpack_from("<2I", d, o + 4)
  return {"x": x, "y": y, "strref": ref, "text": g.tlk(ref) if ref else None,
          "colour": "game" if loc & 1 else "user"}


# ---- whole file -------------------------------------------------------------
STRIDE = {"actors": 0x110, "regions": 0xC4, "spawn_points": 0xC8, "entrances": 0x68,
          "containers": 0xC0, "items": 0x12, "ambients": 0xD4, "variables": 0x54,
          "doors": 0xC8, "animations": 0x4C, "tiled_objects": 0x68, "songs": 0x90,
          "rest": 0xE4, "notes": 48}


def parse_area(g, name):
  d = g.read(name, "ARE")
  if d is None: return None
  if d[:8] != b"AREAV1.0": raise ValueError("%s: unexpected signature/version %r" % (name, d[:8]))
  i = lambda f, t="<I": struct.unpack_from(t, d, f)[0]
  h = lambda f: struct.unpack_from("<H", d, f)[0]
  areaflag = ids(g, "AREAFLAG")
  songs = ids(g, "SONGS") or ids(g, "MUSICLI")
  af, at = i(0x14), h(0x48)
  a = {"area": name, "wed": s8(d[8:16]), "last_saved": i(0x10),
       "area_flags": ids_flags(af, areaflag) or None,
       "area_flags_raw": af,
       "area_type": [AREA_TYPE_BITS[b] for b in range(16) if at >> b & 1],
       "area_type_raw": at,
       "neighbours": {}, "area_script": s8(d[0x94:0x9C]) or None}
  for side, off in (("north", 0x18), ("east", 0x24), ("south", 0x30), ("west", 0x3C)):
    res = s8(d[off:off + 8])
    if res: a["neighbours"][side] = {"area": res, "flags": flags(i(off + 8), NEIGHBOR_BITS)}
  secs = {"actors": (i(0x54), h(0x58)), "regions": (i(0x5C), h(0x5A)),
          "spawn_points": (i(0x60), i(0x64)), "entrances": (i(0x68), i(0x6C)),
          "containers": (i(0x70), h(0x74)), "items": (i(0x78), h(0x76)),
          "vertices": (i(0x7C), h(0x80)), "ambients": (i(0x84), h(0x82)),
          "variables": (i(0x88), i(0x8C)), "doors": (i(0xA8), i(0xA4)),
          "animations": (i(0xB0), i(0xAC)), "tiled_objects": (i(0xB8), i(0xB4)),
          "songs": (i(0xBC), 1 if i(0xBC) else 0), "rest": (i(0xC0), 1 if i(0xC0) else 0),
          "notes": (i(0xC4), i(0xC8))}
  for k, (o, n) in secs.items():
    if o and n and o + n * STRIDE.get(k, 4) > len(d):
      raise ValueError("%s: %s section (%d at 0x%X) runs past the %d-byte file" % (name, k, n, o, len(d)))
  at2 = lambda k: (secs[k][0], secs[k][1])
  a["actors"] = [parse_actor(d, at2("actors")[0] + k * STRIDE["actors"], g) for k in range(at2("actors")[1])]
  a["regions"] = [parse_region(d, at2("regions")[0] + k * STRIDE["regions"], g) for k in range(at2("regions")[1])]
  a["spawn_points"] = [parse_spawn(d, at2("spawn_points")[0] + k * STRIDE["spawn_points"])
                       for k in range(at2("spawn_points")[1])]
  a["entrances"] = [parse_entrance(d, at2("entrances")[0] + k * STRIDE["entrances"])
                    for k in range(at2("entrances")[1])]
  a["containers"] = [parse_container(d, at2("containers")[0] + k * STRIDE["containers"], at2("items")[0], g)
                     for k in range(at2("containers")[1])]
  a["items"] = [parse_item(d, at2("items")[0] + k * STRIDE["items"]) for k in range(at2("items")[1])]
  a["ambients"] = [parse_ambient(d, at2("ambients")[0] + k * STRIDE["ambients"]) for k in range(at2("ambients")[1])]
  a["variables"] = [parse_variable(d, at2("variables")[0] + k * STRIDE["variables"]) for k in range(at2("variables")[1])]
  a["doors"] = [parse_door(d, at2("doors")[0] + k * STRIDE["doors"], g) for k in range(at2("doors")[1])]
  a["animations"] = [parse_anim(d, at2("animations")[0] + k * STRIDE["animations"]) for k in range(at2("animations")[1])]
  a["songs"] = parse_songs(d, at2("songs")[0], songs) if at2("songs")[0] else None
  a["rest"] = [parse_rest(d, at2("rest")[0], g)] if at2("rest")[0] else []
  a["notes"] = [parse_note(d, at2("notes")[0] + k * STRIDE["notes"], g) for k in range(at2("notes")[1])]
  a["file_size"] = len(d)
  return a


# ---- reporting ---------------------------------------------------------------
def render(a):
  L = []
  p = L.append
  p("%s  WED %s  script %s  %d bytes" % (a["area"], a["wed"], a["area_script"], a["file_size"]))
  p("  area flags: 0x%04X %s   type: 0x%04X %s" % (a["area_flags_raw"], a["area_flags"],
    a["area_type_raw"], a["area_type"]))
  for side, n in a["neighbours"].items(): p("  %s: %s %s" % (side, n["area"], n["flags"] or ""))
  if a["songs"]:
    s = a["songs"]["songs"]
    p("  music: day %s / night %s / battle %s / win %s / lose %s  reverb %s" %
      (s["day"], s["night"], s["battle"], s["win"], s["lose"], a["songs"]["reverb"]))
  p("  actors (%d):" % len(a["actors"]))
  for x in a["actors"]:
    sc = [("%s:%s" % (k, v)) for k, v in x["scripts"].items() if v]
    p("    %-24s (%4d,%4d) cre %-8s anim %s sch %-14s %s %s%s" %
      (x["name"], x["x"], x["y"], x["cre"] or "-", x["animation_id"] or "-", x["schedule"],
       ",".join(x["flags"]), "dlg " + x["dialog"] if x["dialog"] else "",
       " scripts " + " ".join(sc) if sc else ""))
  p("  regions (%d):" % len(a["regions"]))
  for x in a["regions"]:
    extra = []
    if x["destination"]: extra.append("-> %s entrance %s" % (x["destination"], x["entrance"]))
    if x["script"]: extra.append("script " + x["script"])
    if x["trapped"]: extra.append("TRAPPED det %s rm %s" % (x["trap_detect"], x["trap_remove"]))
    if x["key"]: extra.append("key " + x["key"])
    if x["dialog"]: extra.append("dlg " + x["dialog"])
    if x["info_text"]: extra.append("info %r" % x["info_text"][:60])
    p("    %-24s %-16s trig %-10s %s" % (x["name"], x["type"], x["trigger_value"], " ".join(extra)))
  p("  spawn points (%d):" % len(a["spawn_points"]))
  for x in a["spawn_points"]:
    p("    %-24s (%4d,%4d) %s %s enabled %s" % (x["name"], x["x"], x["y"], ",".join(x["creatures"]),
      "x%d per %ds" % (x["count"], x["frequency"]) if x["frequency"] else "", x["enabled"]))
  p("  entrances (%d):" % len(a["entrances"]))
  for x in a["entrances"]: p("    %-24s (%4d,%4d) dir %d" % (x["name"], x["x"], x["y"], x["orientation"]))
  p("  containers (%d):" % len(a["containers"]))
  for x in a["containers"]:
    p("    %-24s (%4d,%4d) %-10s %s %d items%s" % (x["name"], x["x"], x["y"], x["type"],
      ",".join(x["flags"]), len(x["items"]), " TRAPPED" if x["trapped"] else ""))
    for it in x["items"]:
      if it["resref"]: p("        %-8s x%s %s" % (it["resref"], it["qty"][0], ",".join(it["flags"])))
  p("  doors (%d):" % len(a["doors"]))
  for x in a["doors"]:
    p("    %-24s id %-8s %s%s%s" % (x["name"], x["id"], ",".join(x["flags"]),
      " locked %d" % x["lock_difficulty"] if "locked" in x["flags"] else "",
      " script " + x["script"] if x["script"] else ""))
  p("  ambients (%d):" % len(a["ambients"]))
  for x in a["ambients"]:
    p("    %-24s (%4d,%4d) r%-5d %s %s" % (x["name"], x["x"], x["y"], x["radius"],
      ",".join(x["sounds"]), x["schedule"]))
  p("  variables (%d):" % len(a["variables"]))
  for x in a["variables"]: p("    %-32s %s = %s" % (x["name"], x["type"], x["value"]))
  p("  area animations (%d):" % len(a["animations"]))
  for x in a["animations"]:
    p("    %-24s (%4d,%4d) %s seq %d frame %d %s" % (x["name"], x["x"], x["y"], x["bam"],
      x["sequence"], x["frame"], ",".join(x["flags"])))
  if a["rest"]:
    for x in a["rest"]:
      p("  rest interruptions: %s %s day %d%% night %d%%" % (x["name"], ",".join(x["creatures"]),
        x["probability_day"], x["probability_night"]))
  if a["notes"]:
    p("  automap notes (%d):" % len(a["notes"]))
    for x in a["notes"]: p("    (%4d,%4d) %-6s %s" % (x["x"], x["y"], x["colour"], (x["text"] or "")[:70]))
  return "\n".join(L)


def main(argv):
  if not argv or argv[0] in ("-h", "--help"): sys.exit(__doc__)
  mode, game = argv[0], argv[1] if len(argv) > 1 else "pstee_clean"
  g = Game(game)
  if mode != "all" and mode != "check":
    a = parse_area(g, mode.upper())
    if a is None: sys.exit("no ARE " + mode)
    print(render(a))
    return
  names = [n for n, _ in g.names("ARE")]
  fails, out = [], {}
  for n in names:
    try: out[n] = parse_area(g, n)
    except Exception as e: fails.append((n, str(e)))
  if mode == "all":
    os.makedirs(CACHE, exist_ok=True)
    for n, a in out.items():
      with open(os.path.join(CACHE, n + ".json"), "w", encoding="utf-8") as f:
        json.dump(a, f, ensure_ascii=False)
    print("%d areas parsed, %d json written to .cache/are/" % (len(out), len(out)))
  # check: counts against area_index.csv + section fit
  import csv
  idx = {}
  with open(os.path.join(OUT, "planescape", "areas", "area_index.csv"), newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f): idx[r["area"]] = r
  bad = 0
  for n, a in sorted(out.items()):
    r = idx.get(n)
    if not r:
      print("%s: not in area_index.csv" % n); bad += 1; continue
    checks = [("actors", len(a["actors"]), int(r["are_actors"])), ("regions", len(a["regions"]), int(r["regions"])),
              ("entrances", len(a["entrances"]), int(r["entrances"])), ("containers", len(a["containers"]), int(r["containers"])),
              ("doors", len(a["doors"]), int(r["doors"])), ("spawn_points", len(a["spawn_points"]), int(r["are_spawn_points"]))]
    for what, got, want in checks:
      if got != want:
        print("%s: %s %d != area_index %d" % (n, what, got, want)); bad += 1
    # sections must not overlap: sort non-empty by offset, each must fit before the next
  for n, e in fails: print("FAIL %s: %s" % (n, e))
  print("check: %d areas, %d failures, %d count mismatches" % (len(names), len(fails), bad))
  sys.exit(1 if fails or bad else 0)


if __name__ == "__main__":
  main(sys.argv[1:])