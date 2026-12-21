"""Every BG2:EE and IWD:EE creature sprite in three local HTML pages (game art, committed by the owner's choice).

  python -I sprites.py            -> ../../docs/sprite_gallery/: sprite_gallery.html (newer sprites),
                                     sprite_gallery_older.html (BG1-era sprites and all character bodies),
                                     sprite_gallery_wrong_size.html and sprite_index.csv,
                                     plus ../creatures/allowed_creatures.md
  python -I sprites.py REGEX      only animations whose name, id or BAM prefix matches, to .cache/sprite_test.html

Needs numpy and Pillow. Sequence tables: IESDP file_formats/ie_formats/ini_anim.htm. All sprites face south-west.
False-colour sprites get the colours (and sprites with weapon overlays get the weapon) that most CREs using them have.
The palette ranges past index 0x57 are INFERRED from how other engines fill them, not from IESDP.
"""
import base64, collections, csv, io, json, os, re, struct, sys, zlib
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game, cstr
from census import ini, ids, OUT
import numpy as np
from PIL import Image

GID = ("bg2ee", "iwdee")
PAGES = (("main", "", "BG2 and Icewind Dale creature sprites", "These are the only BG2 and Icewind Dale sprites the mod may use."),
         ("filtered out", "_older", "Filtered-out sprites", "Older Baldur's Gate 1 sprites, character bodies, and others taken off the list."),
         ("wrong size", "_wrong_size", "Wrong-size sprites", "Good sprites that look too small or too big next to the Nameless One."))
SEQS = ("idle", "ready", "walk", "attack", "cast", "death")
SKIP = {"effect"}
SAME_FILES, OTHER_FILES = 60, 0.3  # how close two sprites must be to share a card (see distance): same BAM prefix and palette, or not
# Which sprites go to the filtered-out page, besides every character body (owner's choice). IESDP ini_anim.htm names most of these types as BG1 ones; the prefixes are BG1 art
# that BG2 reused under a newer type (INFERRED from the shared art), plus the mist that has a single animation.
OLDER_KINDS = {"monster_old", "monster_layered", "monster_layered_spell", "monster_large", "monster_large16", "monster_ankheg",
               "character_old", "ambient", "ambient_static", "town_static", "flying"}
OLDER_PREFIX = {"MWYV", "MWFM", "MSPS", "MMST"}
# Wrong size next to the Nameless One, by card name. Judged from measured body heights (no shadow) and the side-by-side pictures:
# he is 83 px, PST's own people are 0.8 to 1.1 of that and its ghouls 0.88. Small races, animals and creatures that are
# small on purpose stay. Shadows stay because PST's own run from 0.35 to 1.37.
WRONG_SIZE = {
  "Too small": ["Drow", "Drow Female", "Ellesime", "Bodhi", "Pirate", "Vampire", "Vampire Female", "Seer", "Arundel", "Ghast Greater",
                "Ghoul Greater", "Orc Melee", "Orc Elite Melee", "Orc Range", "Orc Elite Range", "Orc Shaman", "Wight Gray", "Wight Green",
                "Wight Barrow", "Lagoon Creature", "Lich", "Lich Black", "Lich White", "Mummy", "Irenicus Robed", "Red Wizard / Nrwz (Unused)",
                "Jon Irenicus", "Shadow Thief", "Mindflayer", "Githyanki", "Ghost", "Wailing Virgin", "Yuan-Ti Priest", "Kuo-Toa", "Rakshasa", "Amnian Soldier",
                "Crusader Soldier", "Sailor Dark", "Sailor Green", "Sailor Man", "Sailor Red",
                # should tower over a man
                "Troll Small", "Troll Ice", "Troll Blue", "Troll Spectral"],  # Djinni, Djinni Legs, Mdjc: back on the list (owner, 2026-12-19)
  "Too big": ["Dragon Aqua", "Dragon Black", "Dragon Blue", "Dragon Brown", "Dragon Green", "Dragon Multicolor", "Dragon Purple",
              "Dragon Red", "Dragon Silver", "Dragon White"]}
# Taken off the main page by hand, by card name, with the reason. "Name [PREFIX]" picks one card when two share a name.
REMOVED = {
  "Removed by the owner": ["Shadow", "Shadow Small", "Zombie Blue", "Zombie Yellow", "Troll Scrag", "Troll Snow", "Svirfneblin Dark Axe",
                           "Svirfneblin Dark Noaxe", "Svirfneblin Pale Axe", "Svirfneblin Pale Noaxe", "Drowned Dead",
                           "Belhifet Priest", "Creeping Doom", "Barbarian Icasaracht", "Barbarian Warrior Brown", "Barbarian Warrior Red",
                           "Barbarian Warrior Tan", "Barbarian Shaman Club", "Barbarian Shaman Hammer", "Barbarian Shaman Staff",
                           "Goblin Axe", "Goblin Bow", "Goblin Captain", "Goblin Elite Axe", "Goblin Elite Bow",
                           "Umber Hulk", "Otyugh", "Yochlol", "Sahuagin"],  # 2026-12-18: the Elder/Vodyanoi hulks and Sahuagin Large stay; 2026-12-19: Belhifet back
  # 2026-12-18. "Golem Iron [MIGO]" drops only the BG2 iron golem; the IWD one (MGIR) stays
  "Opted out by the owner": ["Deer", "Groundhog", "Moose", "Pheasant", "Rabbit", "Boar Arctic", "Boar Wild", "Snake", "Snake Water",
                             "Golem Mini", "Golem Iron [MIGO]"],
  "PST has its own": ["Cornugon", "Glabrezu"]}  # pstee_clean 0xF007 and 0xF01E, see pst_bodies.csv
SPECIAL = {"Demogorgon", "Giant Yaga-Shura", "Melissan", "Raver", "Slayer"}  # made for one story character or plot in the source game
LOOSE = ("MDJC", "NRWZ")  # complete creature BAM sets in the game files that no animation INI names
FRAME_MS = 70
_g = {}


def game(gid):
  if gid not in _g: _g[gid] = Game(gid)
  return _g[gid]


class Bam:
  def __init__(self, d):
    if d[:4] == b"BAMC": d = zlib.decompress(d[12:])
    if d[:8] != b"BAM V1  ": raise ValueError("BAM V2")
    nf, nc, self.rle, fo, po, lo = struct.unpack_from("<HBB3I", d, 8)
    self.d = d
    self.frames = [struct.unpack_from("<HHhhI", d, fo + i * 12) for i in range(nf)]
    cyc = [struct.unpack_from("<HH", d, fo + nf * 12 + i * 4) for i in range(nc)]
    self.cycles = [[f for f in struct.unpack_from(f"<{n}H", d, lo + s * 2) if f < nf] for n, s in cyc]
    p = np.frombuffer(d, np.uint8, 1024, po).reshape(256, 4)
    self.pal = p[:, [2, 1, 0, 3]].copy()
    self.pal[self.pal[:, 3] == 0, 3] = 255  # EE: alpha 0 in a BAM palette means opaque
    green = np.where((self.pal[:, :3] == (0, 255, 0)).all(1))[0]
    self.trans = int(green[0]) if len(green) else 0
    self.cache = {}

  def ok(self, c):
    return c < len(self.cycles) and any(self.frames[f][0] * self.frames[f][1] > 16 for f in self.cycles[c])

  def frame(self, f):
    if f in self.cache: return self.cache[f]
    w, h, _x, _y, off = self.frames[f]
    n, o = w * h, off & 0x7FFFFFFF
    if off >> 31 or not n: a = np.frombuffer(self.d, np.uint8, n, o)
    else:
      out, i, d = bytearray(), o, self.d
      while len(out) < n:
        b = d[i]; i += 1
        if b == self.rle: out += bytes([b]) * (d[i] + 1); i += 1
        else: out.append(b)
      a = np.frombuffer(bytes(out[:n]), np.uint8)
    self.cache[f] = a.reshape(h, w)
    return self.cache[f]


def bam(gid, name, cache):
  if name not in cache:
    d = game(gid).read(name, "BAM") if len(name) <= 8 else None
    try: cache[name] = Bam(d) if d else None
    except ValueError: cache[name] = "V2"
  return cache[name]


def candidates(kind, r, v, arm):
  """{sequence: [(list of BAMs drawn together, cycle)]} for the south-west direction, best first."""
  q = lambda s: [r + s.format(q=i + 1) for i in range(int(v.get("quadrants", 0) or 0))]
  one = lambda s, *c: [([r + s], i) for i in c]
  if kind == "monster_quadrant":
    return dict(walk=[(q("G1{q}"), 2)], idle=[(q("G2{q}"), 2)], ready=[(q("G2{q}"), 18)], death=[(q("G2{q}"), 50)],
                attack=[(q("G3{q}"), c) for c in (2, 18, 34)], cast=[(q("G3{q}"), 34)] if v.get("caster") == "1" else [])
  if kind in ("multi_new", "monster_multi"):
    big = lambda a, b, c: (q(f"{a}{{q}}{b}2"), c)
    return dict(walk=[big(1, 0, 2), (q("G1{q}1"), 2), (q("G1{q}"), 2)],
                idle=[big(2, 0, 2), (q("G1{q}2"), 20), (q("G1{q}"), 20)],
                ready=[(q("G1{q}"), 11)],
                attack=[big(3, 0, 2), (q("G2{q}"), 2), (q("G2{q}1"), 11), (q("G2{q}"), 11)],
                cast=[big(5, 0, 11), (q("G2{q}6"), 56), (q("G2{q}4"), 56), (q("G2{q}"), 56)],
                death=[big(4, 1, 11), (q("G1{q}4"), 38), (q("G1{q}"), 38)])
  if kind == "monster_ankheg":
    return dict(idle=[([r + "DG1", r + "G1"], 25)], ready=[([r + "DG2", r + "G2"], 1)], attack=[([r + "DG3", r + "G3"], 1)],
                cast=[([r + "DG3", r + "G3"], 9)], death=[([r + "DG1", r + "G1"], 9)], walk=[([r + "DG2", r + "G2"], 9)])
  if kind == "town_static": return dict(idle=one("", 2, 18), death=one("", 50))
  if kind == "character":
    a = str(arm)
    return dict(walk=one(a + "G11", 2) + one(a + "G1", 2), ready=one(a + "G1", 11), idle=one(a + "G12", 20) + one(a + "G1", 20),
                attack=one(a + "A1", 2) + one(a + "A3", 2) + one(a + "A2", 2), cast=one(a + "CA", 2), death=one(a + "G15", 47) + one(a + "G1", 47))
  if kind == "character_old":
    a = str(arm)
    return dict(walk=one(a + "G1", 1), ready=one(a + "G1", 9), idle=one(a + "G1", 17), attack=one(a + "A1", 1) + one(a + "A2", 1),
                cast=one(a + "CA", 1), death=one(a + "G1", 49))
  if kind == "monster":
    return dict(walk=one("G11", 2) + one("G1", 2), ready=one("G1", 11), idle=one("G12", 20) + one("G1", 20) + (one("G1", 0) if r == "MMST" else []),
                attack=one("G2", 2) + one("G21", 11) + one("G2", 11) + one("G22", 20), cast=one("G26", 56) + one("G2", 56) + one("G25", 47) + one("G2", 47),
                death=one("G14", 38) + one("G1", 38))  # MMST has a single cycle
  if kind in ("monster_old", "monster_layered", "monster_layered_spell"):
    cast = one("G2", 17) if kind == "monster_old" else one("G2", 9) if v.get("caster") == "1" else []
    return dict(walk=one("G1", 1), ready=one("G1", 9), idle=one("G1", 17), attack=one("G2", 1, 9), cast=cast, death=one("G1", 33))
  if kind == "monster_large":
    return dict(idle=one("G1", 1), ready=one("G1", 9), walk=one("G1", 17), attack=one("G2", 1, 9), death=one("G3", 17))
  if kind == "monster_large16":
    return dict(walk=one("G1", 2), idle=one("G2", 2), ready=one("G2", 18), death=one("G2", 50), attack=one("G3", 2, 18))
  if kind == "ambient_static": return dict(idle=one("G1", 9, 1), ready=one("G1", 1), death=one("G1", 25))
  if kind == "ambient": return dict(walk=one("G1", 1), ready=one("G1", 9), idle=one("G1", 17), death=one("G1", 33))
  if kind == "flying": return dict(walk=one("", 11), idle=one("", 2))
  if kind == "monster_icewind":
    return dict(idle=one("SD", 1), ready=one("SC", 1), walk=one("WK", 1), attack=one("A1", 1) + one("A2", 1) + one("A3", 1) + one("A4", 1),
                cast=one("CA", 1) + one("SP", 1), death=one("DE", 1))
  raise ValueError(kind)


def bmp_palette(gid, name):
  d = game(gid).read(name, "BMP") if name else None
  if not d or struct.unpack_from("<H", d, 28)[0] != 8: return None
  o = 14 + struct.unpack_from("<I", d, 14)[0]
  n = min(256, (struct.unpack_from("<I", d, 10)[0] - o) // 4)  # some palettes hold fewer than 256 colours
  p = np.frombuffer(d, np.uint8, n * 4, o).reshape(n, 4)[:, [2, 1, 0, 3]].copy()
  p[p[:, 3] == 0, 3] = 255
  return p


def false_colour(gid, pal, cols):
  g = game(gid)
  ramp = np.asarray(Image.open(io.BytesIO(g.read("MPALETTE", "BMP"))).convert("RGB"))
  rows = [l.split() for l in g.text("RANDCOLR", "2DA").splitlines()[3:]]
  rnd = {int(h): int(f) for h, f in zip(rows[0][1:], rows[1][1:])}
  for i, c in enumerate(cols):
    c = rnd.get(c, c)
    pal[4 + i * 12:16 + i * 12, :3] = ramp[c if c < len(ramp) else 0]
  metal, minor, major, skin, leather = 0x05, 0x11, 0x1D, 0x29, 0x35
  for at, src in ((0x58, minor), (0x60, major), (0x68, minor), (0x70, metal), (0x78, leather), (0x80, leather), (0x88, minor),
                  *((i, leather) for i in range(0x90, 0xB0, 8)), (0xB0, skin), *((i, leather) for i in range(0xB8, 0x100, 8))):
    pal[at:at + 8, :3] = pal[src:src + 8, :3]


def compose(layers, cyc, pals, blend, translucent):
  """RGBA frames of one cycle and the row of the ground point; layers are BAMs drawn over each other, aligned on their frame centres."""
  n = max(len(b.cycles[cyc]) for b in layers)
  parts = []
  for i in range(n):
    for b, p in zip(layers, pals):
      c = b.cycles[cyc]
      if c:
        f = c[min(i, len(c) - 1)]; w, h, x, y, _ = b.frames[f]
        if w * h > 1: parts.append((i, b, p, f, -x, -y, w, h))
  if not parts: return None, 0
  x0, y0 = min(p[4] for p in parts), min(p[5] for p in parts)
  W, H = max(p[4] + p[6] for p in parts) - x0, max(p[5] + p[7] for p in parts) - y0
  out = np.zeros((n, H, W, 4), np.uint8)
  for i, b, p, f, x, y, w, h in parts:
    a = b.frame(f); src = p[a].copy()
    src[a == b.trans, 3] = 0
    if b.trans != 1: src[a == 1] = (0, 0, 0, 110)  # index 1 is the shadow
    if blend: src[..., 3] = np.minimum(src[..., 3], src[..., :3].max(-1))
    dst = out[i, y - y0:y - y0 + h, x - x0:x - x0 + w]
    use = (src[..., 3] > 110) | (dst[..., 3] == 0)
    dst[use & (src[..., 3] > 0)] = src[use & (src[..., 3] > 0)]
  if translucent: out[..., 3] = (out[..., 3] * 0.65).astype(np.uint8)
  ys, xs = np.where(out[..., 3].any(0))
  return (out[:, ys.min():ys.max() + 1, xs.min():xs.max() + 1], int(-y0 - ys.min())) if len(ys) else (None, 0)


def look(fr):
  """Size plus the average frame as a 24x24 thumbnail: the same for copies that start at another frame or are cropped differently."""
  a = fr[..., 3:].astype(float) / 255
  m = np.concatenate([fr[..., :3] * a, a * 255], -1).mean(0)
  t = [np.asarray(Image.fromarray(m[..., i].astype(np.float32)).resize((24, 24), Image.BOX)) for i in range(4)]
  return fr.shape[2], fr.shape[1], np.stack(t)


def distance(a, b, shape):
  """How different two sprites look in their worst shared sequence, 0 = same. shape: compare outlines only, not colours."""
  worst, both = 0, set(a) & set(b)
  if not both or (not shape and set(a) != set(b)): return 999
  for s in both:
    (w, h, x), (w2, h2, y) = a[s], b[s]
    if abs(w - w2) > max(4, w * .12) or abs(h - h2) > max(4, h * .12): return 999
    d = np.abs(x - y)
    worst = max(worst, float((d[3:] if shape else d).mean() / max(8, x[3].mean()) * 100))
  return worst


def joined(names):
  """'Cleric Male Elf', 'Thief Male Elf' -> 'Cleric / Thief Male Elf'."""
  m = [re.fullmatch(r"(\w+) (Male|Female) (\w+)", n) for n in names]
  if all(m) and len({x[2] for x in m}) == 1:
    return f"{' / '.join(dict.fromkeys(x[1] for x in m))} {m[0][2]} {' / '.join(dict.fromkeys(x[3] for x in m))}"
  w = [n.split() for n in names]; k = 0
  while len(w) > 1 and all(len(x) > k + 1 for x in w) and len({x[-1 - k].lower() for x in w}) == 1: k += 1
  return " / ".join(" ".join(x[:len(x) - k]) for x in w) + (" " + " ".join(w[0][-k:]) if k else "")


def height(fr):
  """Body height in pixels without the shadow, median over the frames."""
  rows = [np.where((f[..., 3] > 125).sum(1) > 1)[0] for f in fr]
  rows = [x for x in rows if len(x)] or [np.where((f[..., 3] > 20).sum(1) > 1)[0] for f in fr]
  return int(np.median([x[-1] - x[0] + 1 for x in rows if len(x)] or [0]))


def webp(fr, once):
  keep, dur = [], []
  for f in fr:
    if keep and (f == keep[-1]).all(): dur[-1] += FRAME_MS
    else: keep.append(f); dur.append(FRAME_MS)
  if once: dur[-1] += 1400
  im = [Image.fromarray(f, "RGBA") for f in keep]
  b = io.BytesIO()
  big = fr.shape[1] * fr.shape[2] > 110 * 110
  im[0].save(b, "WEBP", save_all=True, append_images=im[1:], duration=dur, loop=0, lossless=not big, quality=82 if big else 60, method=4,
             minimize_size=False)
  return b.getvalue()


def render(job):
  gid, kind, r, arm, v, gen, cols, weapon = job
  cache, seqs, sig, v2 = {}, {}, {}, False
  blend = gen.get("brightest") == "1" or gen.get("multiply_blend") == "1"
  for s, cand in candidates(kind, r, v, arm).items():
    for names, cyc in cand:
      bs = [(n, bam(gid, n, cache)) for n in names]
      v2 |= any(b == "V2" for _, b in bs)
      bs = [(n, b) for n, b in bs if isinstance(b, Bam) and b.ok(cyc)]
      if not bs: continue
      pals = []
      for n, b in bs:
        rest = n[len(r):]
        alt = next((p for p in (bmp_palette(gid, v.get("palette" + rest[1:2], "") if rest[:1] == "G" else ""), bmp_palette(gid, gen.get("new_palette", "")),
                                bmp_palette(gid, gen.get("new_palette", "") and gen["new_palette"] + rest[:1])) if p is not None), None)
        p = b.pal.copy() if alt is None else np.concatenate([alt, b.pal[len(alt):]])
        if v.get("false_color") == "1" and alt is None: false_colour(gid, p, cols)
        pals.append(p)
      if weapon:
        w = bam(gid, r + weapon + names[0][len(r):], cache)
        if isinstance(w, Bam) and w.ok(cyc):
          p = w.pal.copy()
          if v.get("false_color") == "1": false_colour(gid, p, cols)
          bs.append(("w", w)); pals.append(p)
      fr, ground = compose([b for _, b in bs], cyc, pals, blend, v.get("translucent") == "1")
      if fr is None: continue
      sig[s] = look(fr)
      seqs[s] = (webp(fr, s == "death"), fr.shape[2], fr.shape[1], len(fr), ground, height(fr))
      break
  return seqs, sig, v2


def nameless():
  """The Nameless One standing, for scale: pstee_clean:F032.INI stand=dstdnof. PST standing BAMs hold S, SW, W, NW, N."""
  b = Bam(game("pstee_clean").read("DSTDNOFB", "BAM"))
  fr, ground = compose([b], 1, [b.pal], False, False)
  return [base64.b64encode(webp(fr, False)).decode(), fr.shape[2], fr.shape[1], len(fr), ground, height(fr)]


def cre_use(gid):
  """animation id -> creature names, colour sets, equipped weapon looks. CRE V1 +0x28, +0x2C..0x32, +0x2B8/+0x2BC; ITM +0x22."""
  anim = ids(game(gid), "ANIMATE")
  g, use, look = game(gid), collections.defaultdict(lambda: (collections.Counter(), collections.Counter(), collections.Counter())), {}
  for n, _ in g.names("CRE"):
    d = g.read(n, "CRE")
    if not d or d[:8] != b"CRE V1.0" or len(d) < 0x2D4: continue
    a = struct.unpack_from("<I", d, 0x28)[0]
    name = g.tlk(struct.unpack_from("<I", d, 8)[0]).strip() or g.tlk(struct.unpack_from("<I", d, 12)[0]).strip()
    nm, col, wep = use[a]
    nm[name if name and not name.startswith("<") else n] += 1
    # A creature named like its animation (an Xvart on KOBOLD_XVART) counts a bit more.
    col[tuple(d[0x2C:0x33])] += 1.5 if name and name.split()[-1].upper() in anim.get(a, "").split("_") else 1
    so, io_ = struct.unpack_from("<II", d, 0x2B8)
    for s in range(9, 13):
      if so + s * 2 + 2 > len(d): break
      i = struct.unpack_from("<h", d, so + s * 2)[0]
      if i < 0 or io_ + i * 20 + 8 > len(d): continue
      it = cstr(d[io_ + i * 20:io_ + i * 20 + 8]).upper()
      if it not in look:
        x = g.read(it, "ITM"); look[it] = cstr(x[0x22:0x24]).upper() if x else ""
      if look[it]: wep[look[it][0]] += 1; break
  return {a: tuple(u) for a, u in use.items()}


def group(kind, r):
  if kind.startswith("character"): return "Character bodies"
  if r[:1] == "A" or kind in ("flying",): return "Animals"
  if r[:1] == "M": return "Monsters"
  return "People"


def jobs(rx):
  uses = {g: cre_use(g) for g in GID}
  out, missing = [], []
  for gid in GID:
    g = game(gid); nm = ids(g, "ANIMATE"); bams = {n for n, _ in g.names("BAM")}
    for a in sorted(int(n, 16) for n, _ in g.names("INI") if re.fullmatch(r"[0-9A-E][0-9A-F]{3}", n)):
      sec = dict(ini(g.text(f"{a:04X}", "INI")))
      kind = next((s for s in sec if s not in ("general", "sounds")), "")
      v = sec.get(kind, {}); r = v.get("resref", "").upper()
      if not r or kind in SKIP: continue
      if kind == "monster_layered": v = {"false_color": "1", **v}  # gnoll, hobgoblin and kobold INIs leave the flag out
      title = nm.get(a, f"0x{a:04X}")
      if rx and not re.search(rx, f"{title} {a:04X} {r}", re.I): continue
      if not any(b.startswith(r) for b in bams): missing.append((gid, f"0x{a:04X}", title, r)); continue
      col = sum((uses[x].get(a, ({}, collections.Counter(), {}))[1] for x in GID), collections.Counter())
      cols = col.most_common(1)[0][0] if col else (30, 37, 57, 12, 23, 28, 0)
      w = ""
      if kind in ("monster_icewind", "monster_layered", "monster"):
        have = lambda l: any(r + l + s in bams for s in ("WK", "G1", "G11"))
        wep = sum((uses[x].get(a, ({}, {}, collections.Counter()))[2] for x in GID), collections.Counter())
        w = next((l for l, _ in wep.most_common() if have(l)), "")
        if not w: w = next((l for l in [v.get(k, "")[:1].upper() for k in ("resref_weapon1", "resref_weapon2")] + list("SACMWFHQBD") if l and have(l)), "")
      arms = range(1, int(v.get("armor_max_code", 1) or 1) + 1) if kind.startswith("character") else (0,)
      for arm in arms:
        rr = r
        if kind == "character" and v.get("resref_armor_specific"):
          sp = r[:-1] + v["resref_armor_specific"].upper()
          if any(sp + str(arm) + s in bams for s in ("G1", "G11")): rr = sp
        if arm and not any(rr + str(arm) + s in bams for s in ("G1", "G11")): continue
        out.append(((gid, kind, rr, arm, v, sec.get("general", {}), cols if v.get("false_color") == "1" else None, w), a, title, uses[gid].get(a, ({},))[0]))
    for r in LOOSE:
      if r + "G1" in bams and (not rx or re.search(rx, r, re.I)):
        out.append(((gid, "monster", r, 0, {}, {}, None, ""), None, r + " (unused)", {}))
  return out, missing


def allowed(cards):
  """Write creatures/allowed_creatures.md, the only BG2/IWD sprites the mod may use."""
  tno = nameless()[5]
  rows = []
  for d in cards:
    s = d["s"].get("ready") or d["s"].get("idle") or d["s"].get("walk")
    where = "<br>".join(f"{g} {', '.join(i for i in u)}" for g, u in d["u"].items())
    rows.append(f"| {d['t']}{' (special)' if d['t'] in SPECIAL else ''} | {d['r']}{', ' + d['p'] if d['p'] else ''} | {where} | {s[5] / tno:.2f} | "
                f"{', '.join(x for x in SEQS if x not in d['s']) or ''} | {', '.join(n.replace('|', '/') for n in d['n'][:4])} |")
  text = open(os.path.join(HERE, "allowed_creatures_template.txt"), encoding="utf-8").read()
  with open(os.path.join(OUT, "creatures", "allowed_creatures.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write(text.replace("{{COUNT}}", str(len(cards))).replace("{{ROWS}}", "\n".join(rows)))
  print(len(cards), "rows -> creatures/allowed_creatures.md")


def main(rx=None):
  todo, missing = jobs(rx)
  key = lambda j: json.dumps(j, sort_keys=True)
  uniq = {key(j[0]): j[0] for j in todo}
  with ProcessPoolExecutor(int(os.environ.get("SPRITES_WORKERS", 0)) or min(16, os.cpu_count() or 4)) as ex:  # lower SPRITES_WORKERS on MemoryError
    done = dict(zip(uniq, ex.map(render, uniq.values(), chunksize=2)))
  cards, empty, near = [], [], []
  for j, a, title, names in todo:
    seqs, sig, v2 = done[key(j)]
    gid, kind, r, arm, v, gen, cols, w = j
    a = "none" if a is None else f"0x{a:04X}"
    if not seqs: empty.append((gid, a, title, r, "BAM V2" if v2 else "no usable frames")); continue
    # One card per look. Recoloured copies look different, so they keep their own card.
    # False-colour bodies are coloured per creature, so their colours do not count.
    me, c = (r, arm, gen.get("new_palette", ""), v.get("palette1", "")), None
    for x in cards:
      same = me == x["me"]
      d = distance(sig, x["sig"], same)
      if d < (SAME_FILES if same else OTHER_FILES): c = x
      if same and (c is not x or d > 8): near.append((round(d, 1), gid, title, r, *list(x["use"].values())[0].values(), "merged" if c is x else "kept apart"))
      if c: break
    if c and c["me"] == me and (len(seqs), sum(x[3] for x in seqs.values())) > (len(c["seqs"]), sum(x[3] for x in c["seqs"].values())):
      c.update(seqs=seqs, sig=sig, weapon=w)  # show the copy with more animations or frames
    if not c:
      c = dict(me=me, seqs=seqs, sig=sig, res=[], arm=[], kind=kind, group=group(kind, r), weapon=w, recolour=cols is not None, pal=gen.get("new_palette", ""), use={}, names=collections.Counter())
      cards.append(c)
    if r not in c["res"]: c["res"].append(r)
    if arm and arm not in c["arm"]: c["arm"].append(arm)
    c["use"].setdefault(gid, {})[a] = title
    c["names"].update(names)
  data, rows = [], []
  for c in cards:
    titles = list(dict.fromkeys(t for u in c["use"].values() for t in u.values()))
    pretty = lambda t: re.sub(r"^(Static|Iwd) ", "", t.replace("_", " ").title()) if not t.startswith("0x") else t
    names = [pretty(t) for t in titles if t != "DONOT_USE"] or [pretty(titles[0])]
    names = list(dict.fromkeys(re.sub(r" (Low|Medium|High|Bg1|Iwd)$", "", t) for t in names))
    title = names[0] if names[0].endswith("(unused)") else joined(names)
    sq = {s: [base64.b64encode(c["seqs"][s][0]).decode(), *c["seqs"][s][1:]] for s in SEQS if s in c["seqs"]}
    old = c["group"] == "Character bodies" or c["kind"] in OLDER_KINDS or c["res"][0] in OLDER_PREFIX
    gone = next((k for k, v in REMOVED.items() if title in v or f"{title} [{c['res'][0]}]" in v), "")
    size = "" if gone or old else next((k for k, v in WRONG_SIZE.items() if title in v), "")
    why = gone or ("Character body" if c["group"] == "Character bodies" else "Older sprite") * bool(gone or old) or size
    data.append(dict(o=1 if old or gone else 2 if size else 0, z=size, y=why, t=title, g=c["group"], r=" / ".join(c["res"]), a=" / ".join(map(str, sorted(c["arm"]))), k=c["kind"], w=c["weapon"], p=c["pal"], f=int(c["recolour"]), u=c["use"],
                     n=[n for n, _ in c["names"].most_common(14)], nn=len(c["names"]), s=sq))
  order = ["Monsters", "Animals", "People", "Character bodies"]
  data.sort(key=lambda d: (order.index(d["g"]), d["t"], d["r"], d["a"]))
  for d in data:
    for gid, u in d["u"].items():
      for i, t in u.items(): rows.append([gid, i, t, d["t"], PAGES[d["o"]][0], d["y"], d["g"], d["k"], d["r"], d["a"] or "", d["w"], d["p"], " ".join(d["s"]), d["s"][next(iter(d["s"]))][1], d["s"][next(iter(d["s"]))][2]])
  for m in missing: rows.append([m[0], m[1], m[2], "", "", "", "NO BAM IN THIS GAME", "", m[3]] + [""] * 6)
  for m in empty: rows.append([m[0], m[1], m[2], "", "", "", "NOT DRAWN: " + m[4], "", m[3]] + [""] * 6)
  out = os.path.join(OUT, ".cache") if rx else os.path.join(os.path.dirname(OUT), "docs", "sprite_gallery")
  os.makedirs(out, exist_ok=True)
  page = open(os.path.join(HERE, "sprite_gallery_template.html"), encoding="utf-8").read()
  page = page.replace("/*NAMELESS*/null", json.dumps(nameless()))
  stem = "sprite_test" if rx else "sprite_gallery"
  count = collections.Counter(d["o"] for d in data)
  for i, (name, suffix, title, note) in enumerate(PAGES):
    part = [d for d in data if d["o"] == i]
    f = os.path.join(out, stem + suffix + ".html")
    links = " ".join(f'<a href="{stem}{x[1]}.html">{x[0].capitalize()} ({count[j]})</a>' for j, x in enumerate(PAGES) if j != i)
    t = page.replace("{{TITLE}}", title).replace("{{NOTE}}", note).replace("{{LINKS}}", links)
    with open(f, "w", encoding="utf-8") as h: h.write(t.replace("/*DATA*/[]", json.dumps(part, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")))
    print(len(part), name, dict(collections.Counter(d["z"] if i == 2 else d["g"] for d in part)), f"{os.path.getsize(f) / 1e6:.1f} MB ->", f)
  if rx is None:
    for t, page_no in [(t, 2) for v in WRONG_SIZE.values() for t in v] + [(t, 1) for v in REMOVED.values() for t in v] + [(t, 0) for t in SPECIAL]:
      if not any(t in (d["t"], f'{d["t"]} [{d["r"].split(" / ")[0]}]') and d["o"] == page_no for d in data): sys.exit(f"WRONG_SIZE, REMOVED or SPECIAL name matches no card: {t}")  # one name may cover a BG2 and an IWD card
    allowed([d for d in data if d["o"] == 0])
  if not rx:
    with open(os.path.join(out, "sprite_index.csv"), "w", newline="", encoding="utf-8") as h:
      w = csv.writer(h); w.writerow(["game", "animation_id", "ids_name", "card", "page", "reason", "group", "ini_class", "bam_prefix", "armor", "weapon_overlay", "palette", "sequences", "width", "height"]); w.writerows(rows)
  print("per game:", {g: sum(g in d["u"] for d in data) for g in GID}, "both:", sum(len(d["u"]) == 2 for d in data))
  if rx is None: print("close pairs:", *sorted(near, key=lambda n: n[0]), sep="\n  ")
  print("no BAM in that game:", len(missing), "| not drawn:", empty)


if __name__ == "__main__":
  if "-h" in sys.argv or "--help" in sys.argv: sys.exit(__doc__)
  main(sys.argv[1] if len(sys.argv) > 1 else None)
