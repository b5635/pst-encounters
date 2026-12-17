"""spell_text.py — stage 6.4 support: PST:EE spell names/descriptions from SPL + dialog.tlk.

  python -I spell_text.py SPWI201 SPWI119 ...

OWNER_REVIEW.md C leaves spell effects inferred from names only (Adder's Kiss, Submerge the
Will, Tasha's Laughter). PST:EE stores each spell as an SPL resource; the human-readable name
and description live in dialog.tlk as strrefs referenced from the SPL header. This tool walks
the first dwords of each SPL, resolves every plausible strref through ie.py's tlk reader, and
prints the strings - enough to verify an effect before finalising a creature mapping.

Usage: python -I spell_text.py RESREF [RESREF...]   (default game pstee_clean)
"""
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ie import Game

RE_WORD = re.compile(r"[A-Za-z]")


def strings(d, g, limit=0x200):
    out = []
    for off in range(0, min(len(d), limit) - 3, 4):
        ref = struct.unpack_from("<I", d, off)[0]
        try:
            t = g.tlk(ref)
        except Exception:
            continue
        if t and len(t) > 3 and RE_WORD.search(t):
            out.append((off, t))
    return out


def main():
    refs = sys.argv[1:] or ["SPWI201", "SPWI119", "SPWI308"]
    g = Game("pstee_clean")
    for ref in refs:
        d = g.read(ref, "spl")
        if d is None:
            print(f"{ref}: NOT FOUND")
            continue
        print(f"== {ref} (spl {len(d)} bytes)")
        for off, t in strings(d, g)[:6]:
            print(f"   @0x{off:02X}: {t[:220]}")


if __name__ == "__main__":
    main()