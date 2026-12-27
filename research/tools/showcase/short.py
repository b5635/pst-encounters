"""The steps round a natural-fight Short, for whoever makes the next one. Guide: research/howto/videos.md
    python -I research/tools/showcase/short.py review [CLIP_TAKE ...]     which takes are usable (no name: every take)
    python -I research/tools/showcase/short.py moments CLIP_TAKE          every spell, item and death, in seconds after the fight starts
    python -I research/tools/showcase/short.py plan NAME --song FILE --takes A B C [--seconds N]    first cut list -> natural_shorts.json
    python -I research/tools/showcase/short.py preview NAME               half-size cut, the running-in-place check, frame sheets to look at
    python -I research/tools/showcase/short.py final NAME [--replace]     full render, phone copy, length and loudness checks
    python -I research/tools/showcase/short.py songs [WORD]               the music files, with their length
"""
import argparse, concurrent.futures, glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import in_place
mn = in_place.mn
REC, HERE = mn.REC, os.path.dirname(os.path.abspath(__file__))


def text(path):
    return open(path, encoding='utf-8-sig', errors='replace').read() if os.path.exists(path) else ''


def length(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def verdict(take):  # (usable, why)
    ev = text(f'{REC}/{take}.events.txt')
    log = text(f'{REC}/{take}.forever.log')
    if not os.path.exists(f'{REC}/{take}.mp4'): return False, 'no video (a -Dry run?)'
    if 'TEST FAIL' in log: return False, re.search(r'TEST FAIL.*', log)[0][:110]
    if 'title fight' not in log: return False, 'no fight started: bad spot, or nobody saw the party'
    if 'title fight' not in ev: return False, 'no audio sync: see resync.py'
    if 'title over' not in ev: return False, 'the fight did not end in time'
    a, b = [float(re.search(r'([\d.]+)\s+lua note: natural: title ' + w, ev)[1]) for w in ('fight', 'over')]
    hp = [re.search(r'title ' + w + r'.*\| (.*)', ev)[1] for w in ('fight', 'over')]
    where = re.search(r'group in (\w+ @\d+,\d+): (.*)', ev)
    return True, f'{b - a:.0f} s, party health {hp[0]} -> {hp[1]}' + (f', {where[1]}: {where[2]}' if where else '')


def moments(take):  # [(seconds, kind, who, text)]
    day, out = in_place.day, []
    t0 = day(next(l for l in text(f'{REC}/{take}.forever.log').splitlines() if 'natural: title fight' in l)[:12])
    party = set(re.findall(r'\| AI +(.*?) \([0-9A-F]+\) ', text(f'{REC}/{take}.combat.log')))
    for l in text(f'{REC}/{take}.combat.log').splitlines():
        m = re.match(r'(\d\d:\d\d:\d\d\.\d+) .*?\| (\w+) +(.*)', l)
        if not m or day(m[1]) < t0: continue
        t, body = day(m[1]) - t0, re.sub(r' \([0-9A-F]+\)', '', m[3])
        cast = re.match(r'(.*?) Spell\w*( \(walking\))?$', body)
        if m[2] == 'ACTION' and cast and not cast[2] and cast[1] not in party: out.append((t, 'enemy spell', cast[1], ''))
        elif m[2] == 'AI' and ' uses ' in body:
            out.append((t, 'party', re.split(r' thinks| uses', body)[0], 'uses ' + body.split(' uses ')[1].split(' = ')[0]))
        elif m[2] == 'LEAVE' and body.endswith(' died'): out.append((t, 'death', body[:-5], ''))
    return out


def fight_end(take):
    ev = text(f'{REC}/{take}.events.txt')
    return float(re.search(r'([\d.]+)\s+lua note: natural: title over', ev)[1]) - mn.fight(take)


def need(takes):
    for t in takes:
        ok, why = verdict(t)
        if not ok: sys.exit(f'short: {t} cannot be used: {why}')


def song_path(name):
    hits = [f for f in os.listdir(mn.SONGS) if name.lower() in f.lower()]
    if name in hits: hits = [name]
    if len(hits) != 1: sys.exit(f'short: {len(hits)} songs match "{name}": ' + '; '.join(hits[:10]))
    return hits[0]


def plan(name, song, takes, seconds, replace):
    if name in mn.SHORTS and not replace: sys.exit(f'short: {name} is there already: pick another name, or --replace')
    if name in mn.LOCKED: sys.exit(f'short: {name} is finished, pick another name')
    need(takes)
    song = song_path(song)
    total = seconds or int(length(mn.SONGS + song) * 10) / 10
    if total > 179: sys.exit(f'short: {total:.0f} s is too long for a Short: give --seconds (175 at most)')
    if total > length(mn.SONGS + song) + 0.05: sys.exit('short: the song is shorter than that')
    foot = round(total - mn.CARD, 1)
    n = max(len(takes), round(foot / 4.2))
    each = int(foot / n * 10) / 10
    pools = []
    for t in takes:
        end, bad, seen, pool = fight_end(t), in_place.stretches(t), {}, []
        for at, kind, who, what in [(0.8, 'opening', '', '')] + moments(t):
            seen[kind + who + what] = k = seen.get(kind + who + what, 0) + 1
            score = {'opening': 9, 'enemy spell': 5, 'death': 6, 'party': 3}[kind] - k + (2 if kind == 'death' and at > end - 15 else 0)
            a = round(max(0.0, at - (1.2 if kind == 'death' else 0.3)), 1)
            if a + each > end + 1.5: a = round(end + 1.5 - each, 1)
            if a < 0 or any(b[0] < a + each + mn.XF and b[1] > a for b in bad): continue
            pool.append((-score, a, f'{kind} {who} {what}'.strip()))
        pools.append(sorted(pool))
    got = [[] for _ in takes]
    while sum(map(len, got)) < n:
        before = sum(map(len, got))
        for pool, g in zip(pools, got):
            if sum(map(len, got)) == n: break
            while pool:
                p = pool.pop(0)
                if all(abs(p[1] - q[1]) >= each + 0.3 for q in g): g.append(p); break
        if sum(map(len, got)) == before: sys.exit(f'short: only {before} good moments for {n} segments: give more takes or fewer --seconds')
    segs = [[t, a, each, 0.5, what] for t, g in zip(takes, got) for _, a, what in sorted(g, key=lambda p: p[1])]
    left = round(foot - each * n, 1)
    for i in range(int(round(left * 10))): segs[i][2] = round(segs[i][2] + 0.1, 1)
    path = os.path.join(HERE, 'natural_shorts.json')
    d = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    d[name] = {'song': song, 'seconds': total, 'look': 'eq=gamma=1.2:saturation=1.08', 'segments': segs}
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('{\n' + ',\n'.join(f' {json.dumps(k)}: {{"song": {json.dumps(v["song"])}, "seconds": {v["seconds"]}, "look": {json.dumps(v["look"])}, "segments": [\n'
                + ',\n'.join('  ' + json.dumps(s) for s in v['segments']) + ']}' for k, v in d.items()) + '\n}\n')
    print(f'short: {name}: {n} segments, {total} s with {song} -> research/tools/showcase/natural_shorts.json')


def run(tool, *a):
    return subprocess.run([sys.executable, '-I', os.path.join(HERE, tool), *a]).returncode


def preview(name):
    bad = run('in_place.py', name)
    if run('make_natural.py', name, '--preview'): sys.exit('short: the cut failed')
    out, total = f'{REC}/{name}_short_preview.mp4', mn.SHORTS[name][1]
    for f in glob.glob(f'{REC}/{name}_look_*.jpg'): os.remove(f)
    def sheet(k):  # 48 frames, half a second apart
        p = f'{REC}/{name}_look_{k + 1}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(k * 24), '-t', '24', '-i', out, '-vf', 'fps=2,scale=200:-2,tile=12x4', '-frames:v', '1', p], check=True)
        return p
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for k, p in enumerate(ex.map(sheet, range(int(-(-total // 24))))): print(f'short: look at {p} ({k * 24} to {min(total, k * 24 + 24):.0f} s, two frames a second)')
    at = 0
    for clip, off, n, x in mn.SHORTS[name][3]:
        print(f'  {at:6.1f} s  {clip} from {off}, {n} s, x {x}'); at += n
    print('short: ' + ('SOMEBODY RUNS IN PLACE: move those segments' if bad else 'preview ok, now look at the sheets'))
    sys.exit(bad)


def final(name, replace):
    out, phone = f'{REC}/{name}_short.mp4', f'{REC}/{name}_short_phone.mp4'
    if name in mn.LOCKED: sys.exit(f'short: {name} is finished and approved, leave it')
    if os.path.exists(out) and not replace: sys.exit(f'short: {out} is there already: --replace keeps it as _old')
    if run('in_place.py', name): sys.exit('short: somebody runs in place, not rendered')
    if os.path.exists(out): os.replace(out, f'{REC}/{name}_short_old.mp4')
    if run('make_natural.py', name): sys.exit('short: the cut failed')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'scale=720:-2', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '2100k', '-maxrate', '3500k',
                    '-bufsize', '6000k', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', phone], check=True)
    bad = check(name)
    print(f'short: {out}\nshort: phone copy {phone}\nshort: ' + ('NOT OK: ' + '; '.join(bad) if bad else 'final ok'))
    sys.exit(bool(bad))


def check(name):
    out, phone, bad = f'{REC}/{name}_short.mp4', f'{REC}/{name}_short_phone.mp4', []
    v = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip()
    n = length(out)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-vn', '-af', 'loudnorm=print_format=summary', '-f', 'null', '-'], capture_output=True, text=True).stderr
    loud = float(re.search(r'Input Integrated: +(-?[\d.]+)', e)[1])
    mb = os.path.getsize(phone) / 2 ** 20
    print(f'short: {v}, {n:.1f} s, {loud} LUFS, phone copy {mb:.0f} MB')
    if v != '1080,1920,60/1': bad.append('wrong size or frame rate')
    if abs(n - mn.SHORTS[name][1]) > 0.1: bad.append('wrong length')
    if not -16 <= loud <= -13: bad.append('loudness should be near -14 LUFS')
    if mb > 29: bad.append('phone copy over 29 MB, too big to send')
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('review'); p.add_argument('takes', nargs='*')
    p = sub.add_parser('moments'); p.add_argument('take')
    p = sub.add_parser('plan'); p.add_argument('name'); p.add_argument('--song', required=True); p.add_argument('--takes', nargs='+', required=True)
    p.add_argument('--seconds', type=float); p.add_argument('--replace', action='store_true')
    p = sub.add_parser('preview'); p.add_argument('name')
    p = sub.add_parser('final'); p.add_argument('name'); p.add_argument('--replace', action='store_true')
    p = sub.add_parser('songs'); p.add_argument('word', nargs='?', default='')
    a = ap.parse_args()
    if a.cmd in ('preview', 'final') and a.name not in mn.SHORTS: sys.exit(f'short: no Short "{a.name}": run plan first. There are: ' + ', '.join(mn.SHORTS))
    if a.cmd == 'review':
        for t in a.takes or sorted(os.path.basename(f)[:-11] for f in glob.glob(f'{REC}/*.combat.log')):
            ok, why = verdict(t); print(f'{"OK " if ok else "BAD"} {t:15} {why}')
    elif a.cmd == 'moments':
        need([a.take])
        print(f'fight lasts {fight_end(a.take):.0f} s')
        for t, kind, who, what in moments(a.take): print(f'{t:7.1f}  {kind:12} {who} {what}')
    elif a.cmd == 'plan': plan(a.name, a.song, a.takes, a.seconds, a.replace)
    elif a.cmd == 'preview': preview(a.name)
    elif a.cmd == 'final': final(a.name, a.replace)
    else:
        fs = [f for f in sorted(os.listdir(mn.SONGS)) if a.word.lower() in f.lower() and f.lower().endswith(('.mp3', '.wav', '.ogg', '.m4a', '.flac', '.opus'))]
        with concurrent.futures.ThreadPoolExecutor(8) as ex:
            for f, n in zip(fs, ex.map(lambda f: length(mn.SONGS + f), fs)): print(f'{n:6.1f} s  {f}')


if __name__ == '__main__':
    main()
