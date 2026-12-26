"""Read-only Infinity Engine resource reader for every game in this project.

  python -I ie.py games                      configured installs and whether they open
  python -I ie.py census GAME                resource count per type (key + override)
  python -I ie.py find GAME REGEX [EXT]      resource names matching, with where they come from
  python -I ie.py raw GAME NAME.EXT [OUT]    one resource to a file, or its size and signature
  python -I ie.py text GAME NAME.EXT         a text resource (2DA, IDS, INI, LUA), decrypted if needed
  python -I ie.py tlk GAME STRREF            one dialog.tlk string

It opens game files with "rb" only. OUT must not be inside a game folder.
Import it from other tools: g = Game("pstee"); g.read("AR0202", "ARE"); g.names("CRE"); g.tlk(123)
"""
import os, re, struct, sys

# pstee_clean = the 3.2.2.0 data with no content mods: the baseline. pstee = the live install (UB + voices).
# pstee_sandbox = our own copy (stage 0.1), engine_name "PST Encounters Sandbox", for throwaway tests.
GAMES = {
  "pstee_clean": r"D:\GOG Games\Planescape Torment - Enhanced Edition ready to mod",
  "pstee": r"C:\GOG Games\Planescape Torment - Enhanced Edition",
  "pstee_sandbox": r"D:\pst-encounters\sandbox\pstee",
  "bg2ee": r"E:\Baldur's Gate II - Enhanced Edition",
  "iwdee": r"E:\Icewind Dale Enhanced Edition",
}
# On another PC: set PSTEE_DIR to a Planescape: Torment EE folder without mods. The editor needs only that one.
GAMES["pstee_clean"] = os.environ.get("PSTEE_DIR") or GAMES["pstee_clean"]
# KEY resource type codes: IESDP file_formats/general.htm
TYPES = {0x001: "BMP", 0x002: "MVE", 0x004: "WAV", 0x006: "PLT", 0x3e8: "BAM", 0x3e9: "WED", 0x3ea: "CHU",
         0x3eb: "TIS", 0x3ec: "MOS", 0x3ed: "ITM", 0x3ee: "SPL", 0x3ef: "BCS", 0x3f0: "IDS", 0x3f1: "CRE",
         0x3f2: "ARE", 0x3f3: "DLG", 0x3f4: "2DA", 0x3f5: "GAM", 0x3f6: "STO", 0x3f7: "WMP", 0x3f8: "EFF",
         0x3f9: "BS", 0x3fa: "CHR", 0x3fb: "VVC", 0x3fc: "VEF", 0x3fd: "PRO", 0x3fe: "BIO", 0x3ff: "WBM",
         0x400: "FNT", 0x402: "GUI", 0x403: "SQL", 0x404: "PVRZ", 0x405: "GLSL", 0x406: "TOT", 0x407: "TOH",
         0x408: "MENU", 0x409: "LUA", 0x40a: "TTF", 0x40b: "PNG", 0x44c: "BAH", 0x802: "INI", 0x803: "SRC"}
XOR = bytes.fromhex("88a88fba8ad3b9f5edb1cfeaaae4b5fbeb82f990cac9b5e7dc8eb7aceef7e0ca8eeaca80cec5adb7c4d08493d5f0ebc8"
                    "b49dccafa595ba998792d29de391baca")


def cstr(b): return b.split(b"\0")[0].decode("latin1").strip()


class Game:
  def __init__(self, gid):
    self.id, self.root = gid, GAMES[gid]
    d = open(os.path.join(self.root, "chitin.key"), "rb").read()
    nbif, nres, obif, ores = struct.unpack_from("<4I", d, 8)
    self.bifs = []
    for i in range(nbif):
      _ln, on, nl, _loc = struct.unpack_from("<IIHH", d, obif + i * 12)
      self.bifs.append(cstr(d[on:on + nl]).replace("\\", "/").replace(":", "/"))
    self.key = {}
    for i in range(nres):
      o = ores + i * 14
      t, loc = struct.unpack_from("<HI", d, o + 8)
      self.key[(cstr(d[o:o + 8]).upper(), TYPES.get(t, hex(t)))] = (loc >> 20, loc & 0x3FFF, (loc >> 14) & 0x3F)
    ov = os.path.join(self.root, "override")
    self.over = {}
    for f in (os.listdir(ov) if os.path.isdir(ov) else []):
      if "." in f: self.over[tuple(f.upper().rsplit(".", 1))] = os.path.join(ov, f)
    self._dir, self._tlk = {}, None

  def names(self, ext=None):
    return sorted(k for k in set(self.key) | set(self.over) if ext is None or k[1] == ext.upper())

  def where(self, name, ext):
    k = (name.upper(), ext.upper())
    if k in self.over: return "override"
    return self.bifs[self.key[k][0]] if k in self.key else None

  def read(self, name, ext, override=True):
    """Bytes, or None when the key and override do not have it. TIS entries come without a header."""
    k = (name.upper(), ext.upper())
    if override and k in self.over: return open(self.over[k], "rb").read()
    if k not in self.key: return None
    b, idx, tile = self.key[k]
    path = os.path.join(self.root, self.bifs[b])
    with open(path, "rb") as f:
      if b not in self._dir:
        h = f.read(20)
        if h[:8] != b"BIFFV1  ": raise ValueError(f"{path}: {h[:8]!r} is not a plain BIF")
        nf, nt, o = struct.unpack_from("<3I", h, 8)
        f.seek(o)
        t = f.read(nf * 16 + nt * 20)
        files = {struct.unpack_from("<I", t, i * 16)[0] & 0x3FFF: struct.unpack_from("<II", t, i * 16 + 4) for i in range(nf)}
        tiles = {}
        for i in range(nt):
          loc, off, n, sz = struct.unpack_from("<4I", t, nf * 16 + i * 20)
          tiles[(loc >> 14) & 0x3F] = (off, n * sz)
        self._dir[b] = (files, tiles)
      files, tiles = self._dir[b]
      off, size = tiles[tile] if k[1] == "TIS" else files[idx]
      f.seek(off)
      return f.read(size)

  def text(self, name, ext):
    d = self.read(name, ext)
    if d is None: return None
    if d[:2] == b"\xff\xff": d = bytes(c ^ XOR[i % 64] for i, c in enumerate(d[2:]))
    return d.decode("latin1")

  def tlk(self, ref):
    if self._tlk is None: self._tlk = open(os.path.join(self.root, "lang", "en_US", "dialog.tlk"), "rb").read()
    n, base = struct.unpack_from("<II", self._tlk, 10)
    if not 0 <= ref < n: return ""
    off, ln = struct.unpack_from("<II", self._tlk, 18 + ref * 26 + 18)
    return self._tlk[base + off:base + off + ln].decode("utf-8", "replace")


def main(a):
  if not a or a[0] in ("-h", "--help"): sys.exit(__doc__)
  if a[0] == "games":
    for g in GAMES:
      try: x = Game(g); print(f"{g:12} ok   {len(x.key)} key, {len(x.over)} override  {x.root}")
      except Exception as e: print(f"{g:12} FAIL {e}")
    return
  g = Game(a[1])
  if a[0] == "census":
    c = {}
    for n, e in g.names():
      r = c.setdefault(e, [0, 0, 0]); r[0] += 1
      r[1] += (n, e) in g.over and (n, e) in g.key
      r[2] += (n, e) in g.over and (n, e) not in g.key
    print("type total replaced_by_override only_in_override")
    for e, r in sorted(c.items(), key=lambda x: -x[1][0]): print(e, *r)
  elif a[0] == "find":
    for n, e in g.names(a[3] if len(a) > 3 else None):
      if re.search(a[2], n, re.I): print(f"{n}.{e}  {g.where(n, e)}")
  elif a[0] in ("raw", "text"):
    n, e = a[2].rsplit(".", 1)
    d = g.read(n, e)
    if d is None: sys.exit("not found")
    if a[0] == "text": print(g.text(n, e))
    elif len(a) > 3:
      out = os.path.abspath(a[3]).lower()
      if any(out.startswith(r.lower()) for r in GAMES.values()): sys.exit("refusing to write inside a game folder")
      open(out, "wb").write(d)
    else: print(len(d), d[:8], g.where(n, e))
  elif a[0] == "tlk": print(g.tlk(int(a[2])))
  else: sys.exit(__doc__)


if __name__ == "__main__":
  main(sys.argv[1:])
