"""Party level, class and HP of the installed saves (read only), to pick one for footage: python -I save_levels.py [LO HI]
GAM V1.1 (PST): party NPC count 0x24, offset 0x20, current area 0x5C; NPC entry: CRE offset +4, size +8, area +0x18.
CRE V1.2 (PST): hp 0x24, max hp 0x26, levels 0x234-0x236."""
import glob, os, struct, sys
lo, hi = (int(v) for v in sys.argv[1:3]) if len(sys.argv) > 2 else (7, 8)
root = os.path.expanduser('~/Documents/Planescape Torment - Enhanced Edition/save')
for d in sorted(os.listdir(root)):
    g = glob.glob(os.path.join(root, d, '*.gam'))
    if not g:
        continue
    b = open(g[0], 'rb').read()
    off, n = struct.unpack_from('<II', b, 0x20)
    row = []
    for i in range(min(n, 8)):
        e = off + i * (352 if b[4:8] != b'V2.0' else 352)
        co, cs = struct.unpack_from('<II', b, e + 4)
        c = b[co:co + cs]
        if c[:4] != b'CRE ':
            row.append('?'); continue
        hp, mx = struct.unpack_from('<HH', c, 0x24)
        row.append((max(c[0x234:0x237]), tuple(c[0x234:0x237]), hp, mx))
        area = b[e + 0x18:e + 0x20].rstrip(b'\0').decode('latin1')
    if row and row[0] != '?' and lo <= row[0][0] <= hi:
        print(d[:44].ljust(44), area, b[4:8].decode(), ' '.join(f'{r[1]}hp{r[2]}/{r[3]}' if r != '?' else '?' for r in row))
