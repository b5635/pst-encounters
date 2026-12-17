"""portkit.py — builds the stage 2.1 port-test files into the sandbox copy (never a real game folder).

  python -I portkit.py build     install the E400/MGO1 goblin test kit into sandbox/pstee/override
  python -I portkit.py check     verify the kit files and the patched CRE in the sandbox
  python -I portkit.py clean     remove the kit files from the sandbox

Test subject (PLAN.md stage 2.1): one monster_icewind animation. IWD:EE E400.INI = MGO1 goblin_axe,
ANIMATE.IDS name GOBLIN_AXE (VERIFIED, iwdee:ANIMATE.IDS). The creature is a copy of PST's THUGV1
(Hive Thug, the only THUGV1 actor in the game, AR0400 at 683,568) with the animation id dword at
CRE offset 0x28 (offset proven by census.py reading every CRE) changed from its PST id to 0xE400.

Files installed into sandbox/pstee/override:
  E400.INI            animation id ini, copied from iwdee unchanged
  MGO1*.BAM           all 24 goblin BAMs from iwdee (12 actions, plain and E variants)
  gobaxe*.WAV         goblin voice/combat sounds referenced by E400.INI [sounds]
  bf_lg0*.WAV         the generic fall sounds E400.INI references
  ANIMATE.IDS         PST's ANIMATE.IDS plus one added line: 0xE400 GOBLIN_AXE
  THUGV1.CRE          patched PST thug, animation id 0xE400

Nothing else changes. The kit is throwaway; `clean` removes it.
"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game

SANDBOX = r"D:\pst-encounters\sandbox\pstee"
OVR = os.path.join(SANDBOX, "override")
ANIM_ID = 0xE400
ANIM_NAME = "GOBLIN_AXE"
CRE = "THUGV1"
ANIM_OFF = 0x28

KIT = ["E400.INI", "ANIMATE.IDS", CRE + ".CRE"]


def build():
    src, dst = Game("iwdee"), Game("pstee_sandbox")
    os.makedirs(OVR, exist_ok=True)
    # 1. animation id ini
    ini = src.read("E400", "INI")
    open(os.path.join(OVR, "E400.INI"), "wb").write(ini)
    # 2. BAMs (all MGO1*, plain and E variants)
    bams = sorted(n for n, _ in src.names("BAM") if n.startswith("MGO1"))
    for n in bams:
        open(os.path.join(OVR, n + ".BAM"), "wb").write(src.read(n, "BAM"))
    # 3. sounds: every WAV the ini references, plus every gobaxe* and bf_lg0* present
    text = src.text("E400", "INI")
    refs = {x.strip().upper() for line in text.splitlines() if "=" in line
            for x in line.split("=", 1)[1].split(",")
            if x.strip() and not x.strip().isdigit() and x.strip().lower() not in ("blank",)}
    refs -= {"E000", "MGO1"}  # animation_type and resref, not sounds
    have = {n.upper() for n, _ in src.names("WAV")}
    wavs = sorted(r for r in refs if r in have)
    wavs += sorted(n.upper() for n, _ in src.names("WAV")
                   if (n.upper().startswith("GOBAXE") or n.upper().startswith("BF_LG0")) and n.upper() not in wavs)
    for n in wavs:
        open(os.path.join(OVR, n + ".WAV"), "wb").write(src.read(n, "WAV"))
    # 4. ANIMATE.IDS: PST's list plus our one line
    g = Game("pstee_clean")
    ids = g.text("ANIMATE", "IDS")
    if not any(l.upper().startswith("0X%04X" % ANIM_ID) for l in ids.splitlines()):
        ids = ids.rstrip("\r\n") + "\r\n0x%04X %s\r\n" % (ANIM_ID, ANIM_NAME)
    open(os.path.join(OVR, "ANIMATE.IDS"), "w", encoding="ascii", newline="").write(ids)
    # 5. patched CRE
    d = bytearray(g.read(CRE, "CRE"))
    old = struct.unpack_from("<I", d, ANIM_OFF)[0]
    struct.pack_into("<I", d, ANIM_OFF, ANIM_ID)
    open(os.path.join(OVR, CRE + ".CRE"), "wb").write(d)
    print("kit installed: E400.INI, %d BAMs, %d WAVs, ANIMATE.IDS (+0x%04X %s), %s.CRE (anim 0x%04X -> 0x%04X)"
          % (len(bams), len(wavs), ANIM_ID, ANIM_NAME, CRE, old, ANIM_ID))


def check():
    g = Game("pstee_sandbox")
    ok = True
    for f in KIT:
        p = os.path.join(OVR, f)
        print("%-14s %s" % (f, "present" if os.path.exists(p) else "MISSING"))
        ok = ok and os.path.exists(p)
    n_bam = len([n for n, _ in g.names("BAM") if n.startswith("MGO1")])
    n_wav = len([n for n, _ in g.names("WAV") if n.upper().startswith(("GOBAXE", "BF_LG0"))])
    print("MGO1 BAMs visible to the sandbox game: %d (expect 24)" % n_bam)
    print("goblin/fall WAVs visible: %d" % n_wav)
    d = g.read(CRE, "CRE")
    if d:
        a = struct.unpack_from("<I", d, ANIM_OFF)[0]
        print("%s.CRE animation id in sandbox: 0x%04X %s" % (CRE, a, "OK" if a == ANIM_ID else "WRONG"))
        ok = ok and a == ANIM_ID
    ids = g.text("ANIMATE", "IDS") or ""
    line = [l for l in ids.splitlines() if l.upper().startswith("0X%04X" % ANIM_ID)]
    print("ANIMATE.IDS override: %d lines, our entry: %s" % (len(ids.splitlines()), line))
    ok = ok and bool(line)
    print("check:", "ok" if ok else "PROBLEMS")
    sys.exit(0 if ok else 1)


def clean():
    g = Game("pstee_sandbox")
    removed = []
    for n, _ in list(g.names("BAM")):
        if n.startswith("MGO1"):
            os.remove(os.path.join(OVR, n + ".BAM")); removed.append(n)
    for n, _ in list(g.names("WAV")):
        if n.upper().startswith(("GOBAXE", "BF_LG0")):
            os.remove(os.path.join(OVR, n + ".WAV")); removed.append(n)
    for f in KIT:
        p = os.path.join(OVR, f)
        if os.path.exists(p):
            os.remove(p); removed.append(f)
    print("removed %d files from override" % len(removed))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    {"build": build, "check": check, "clean": clean}[mode]()