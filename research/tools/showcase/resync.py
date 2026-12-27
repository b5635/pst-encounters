"""Repairs a take for which record.ps1 said "no audio sync": ffmpeg sometimes writes the first frame's time into the middle of another
log line. Finds it anyway, puts the sound in and writes .events.txt.   python -I resync.py TAKE.mp4 AUDIO_START (from record.ps1's line)"""
import datetime, os, re, subprocess, sys
mp4, a0 = sys.argv[1], float(sys.argv[2])
stem = mp4[:-4]
v0 = float(re.search(r'pts_time:(\d+\.\d+)', open(stem + '.ffreport.log', encoding='utf-8', errors='replace').read())[1])
out = stem + '.sync.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-ss', f'{max(0, v0 - a0):.3f}', '-i', stem + '.audio.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', out], check=True)
os.replace(out, mp4)
first, ev = datetime.datetime.fromtimestamp(v0), []
for l in open(stem + '.forever.log', encoding='utf-8', errors='replace'):
    m = re.match(r'(\d\d):(\d\d):(\d\d)\.(\d{3}) (lua note: .*|voice: .*|tbc: .* turn.*)$', l.rstrip())
    if m:
        s = (first.replace(hour=int(m[1]), minute=int(m[2]), second=int(m[3]), microsecond=int(m[4]) * 1000) - first).total_seconds()
        if s >= -5: ev.append(f'{s:8.2f}  {m[5]}')
open(stem + '.events.txt', 'w', encoding='utf-8').write('\n'.join(ev) + '\n')
print(f'resync: {mp4}: sound {1000 * (v0 - a0):.0f} ms cut, {len(ev)} events')
