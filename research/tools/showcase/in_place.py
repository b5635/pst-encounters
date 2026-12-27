"""Is anybody running in place in a Short's segments? Reads PST:EE Forever's combat.log of each take: a creature that plays its walk
while it stays put ("stuck walking", or held while others get their attack of opportunity).
    python -I research/tools/showcase/in_place.py mausoleum|hive        (every take: all of its bad stretches with --all)
Look at the frames too (sheet.py --every 0.25): a cut can also catch the first steps against a wall."""
import datetime, re, sys
import importlib.util, os
sp = importlib.util.spec_from_file_location('mn', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make_natural.py'))
mn = importlib.util.module_from_spec(sp); sp.loader.exec_module(mn)

def day(t): h, m, s = t.split(':'); return int(h) * 3600 + int(m) * 60 + float(s)

def stretches(clip):  # (from, to, text) in seconds after the fight note
    note = [l for l in open(f'{mn.REC}/{clip}.forever.log', encoding='utf-8', errors='replace') if 'natural: title fight' in l][0]
    t0, out, hold = day(note[:12]), [], {}
    for l in open(f'{mn.REC}/{clip}.combat.log', encoding='utf-8', errors='replace'):
        m = re.match(r'(\d\d:\d\d:\d\d\.\d{3}) .*?\| (\w+) +(.*)', l)
        if not m: continue
        t, text = day(m[1]) - t0, m[3]
        who = text.split(')')[0]
        if 'stuck walking' in text: out.append((t - 30 / 20, t + 0.7, text[:60]))
        elif re.search(r' at \d+,\d+ seq \d+ bump', text): out.append((t, t + 0.1, who + ') stands still walking'))
        elif 'starts to move away' in text: hold[who] = t
        elif 'walks on' in text:
            w = re.search(r'; (.*?\)) walks on', text)
            k = w[1][:-1] if w else None
            if k in hold: out.append((hold.pop(k), t, k + ') waits for an attack of opportunity'))
    return out

def main():
    if len(sys.argv) > 2 and sys.argv[2] == '--all':
        for clip in sorted({s[0] for s in mn.SHORTS[sys.argv[1]][3]}):
            for a, b, w in stretches(clip): print(f'{clip} {a:6.1f} to {b:6.1f}  {w}')
        return
    bad = 0
    for clip, off, length, _ in mn.SHORTS[sys.argv[1]][3]:
        hits = [h for h in stretches(clip) if h[0] < off + length + mn.XF and h[1] > off]
        if hits:
            bad += 1
            print(f'{clip} {off}+{length}: ' + '; '.join(sorted({f"{h[2]} at {h[0] - off:.1f}..{h[1] - off:.1f} s" for h in hits}))[:600])
    print(f'in place: {bad} of {len(mn.SHORTS[sys.argv[1]][3])} segments to look at')
    sys.exit(bad > 0)

if __name__ == '__main__': main()
