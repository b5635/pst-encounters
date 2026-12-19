"""x4 HD masters for every mod map, with PST:EE Forever's SeedVR2 recipe (D:/pst-ee-forever/tools/hires/upscale.py,
run read-only). Skips maps that already have E:/pst-mapgen/hd/<AREA>-x4.png.

Maps are shared out over several ComfyUI servers, one map at a time each. The helper PCs (192.168.1.17 and .168, see
PST:EE Forever's CLAUDE.md) start their ComfyUI when upscale.py asks for it. A server whose run fails gives the map back
and drops out.

  python -I hd_batch.py [--servers URL=COLSxROWS,...]
"""
import argparse, os, queue, subprocess, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapset

UP = 'D:/pst-ee-forever/tools/hires/upscale.py'
# grid per server: 2x2 pieces for 12-16 GB cards, 3x3 for the 8 GB card
DEFAULT = 'http://127.0.0.1:8199=2x2,http://192.168.1.17:8188=2x2,http://192.168.1.168:8188=3x3'


def worker(server, grid, todo, lock):
    while True:
        try:
            ar, art = todo.get_nowait()
        except queue.Empty:
            return
        out = f'E:/pst-mapgen/hd/{ar}-x4.png'
        with lock:
            print(ar, '->', server, flush=True)
        r = subprocess.run([sys.executable, '-I', UP, art, out, '--grid', *grid, '--server', server],
                           capture_output=True, text=True)
        with lock:
            if r.returncode == 0 and os.path.exists(out):
                print(ar, 'done on', server, flush=True)
                continue
            print(ar, 'FAILED on', server, (r.stderr or r.stdout)[-400:], flush=True)
        todo.put((ar, art))
        return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--servers', default=DEFAULT)
    a = ap.parse_args()
    todo = queue.Queue()
    for ar, st, kind, seed, art, prior in mapset.maps():
        if not os.path.exists(f'E:/pst-mapgen/hd/{ar}-x4.png'):
            todo.put((ar, art))
    lock = threading.Lock()
    ts = []
    for s in a.servers.split(','):
        url, g = s.split('=')
        t = threading.Thread(target=worker, args=(url, g.split('x'), todo, lock))
        t.start(); ts.append(t)
    for t in ts:
        t.join()
    left = todo.qsize()
    print('left', left)
    sys.exit(1 if left else 0)


if __name__ == '__main__':
    main()
