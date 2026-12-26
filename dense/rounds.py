#!/usr/bin/env python
"""One round of the whole-engine checks for everybody, again and again:   . ~/shop/env.sh; nohup python rounds.py > ~/render/fit/rounds.log 2>&1 &        python rounds.py once
Waits until raw/ or joints.json has changed and has then been quiet for 40 s (but not longer than 5 min), then: fitup.py, strict.py, fitloop.py once, order/join.py. It holds one geo place while it works and stands first in line.
Results: ~/render/fit/<sub>.txt (loose pieces, pipe ends, overlaps), strict_<sub>.txt (shared space, bolts included), ROUND.txt (when, from which files, the totals). It judges whole files as they stand on disk, committed or not."""
import os, sys, glob, time, subprocess, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/render/fit'); os.makedirs(D, exist_ok=True); env = dict(os.environ, SLOT_PRIO='1', FIT_JOBS=os.environ.get('FIT_JOBS', '4'), OMP_NUM_THREADS='1')
def state(): return tuple((os.path.basename(f), os.stat(f).st_mtime) for f in sorted(glob.glob(HERE + '/raw/*.npz')) + [HERE + '/joints.json'] if '.tmp' not in f)
JOBS = [('fitup', ['fitup.py']), ('strict', ['strict.py']), ('fitloop', ['fitloop.py', 'once']), ('join', ['order/join.py'])]
def turn(st, JOBS=JOBS):
    os.environ['SLOT_PRIO'] = '1'; import slot; L = [f"Round begun {time.strftime('%H:%M:%S', time.gmtime())} UTC on the parts as drawn at: " + ', '.join(f"{n[:-4]} {time.strftime('%H:%M:%S', time.gmtime(t))}" for n, t in st if n.endswith('.npz'))]
    with slot.slot('geo'):
        for n, c in JOBS:
            t = time.time(); p = subprocess.run([sys.executable] + c, cwd=HERE, env=dict(env, SLOT_HELD='1'), capture_output=True, text=True); out = (p.stdout + p.stderr).strip().split('\n'); L += [f'---- {n}: exit {p.returncode}, {time.time() - t:.0f} s'] + out[-25:]
    L.append(f"Round ended {time.strftime('%H:%M:%S', time.gmtime())} UTC" + ('' if state() == st else '; parts have changed since it began, the next round takes them')); open(D + '/ROUND.part', 'w').write('\n'.join(L) + '\n'); os.replace(D + '/ROUND.part', D + '/ROUND.txt'); print(L[-1], flush=True)
GAP = float(os.environ.get('ROUND_GAP', 0)); LOOSE = float(os.environ.get('ROUND_LOOSE', 0)); done = 0; loose = 0      # seconds between two rounds; seconds between two long looks for loose pieces
last = None
while True:
    st = state(); t0 = time.time()
    if st != last and time.time() - done >= GAP:
        while 'once' not in sys.argv and time.time() - t0 < 300 and time.time() - max(t for _, t in st) < 40: time.sleep(5); st = state()
        long = time.time() - loose >= LOOSE
        try: turn(st, JOBS if long else [j for j in JOBS if j[0] in ('fitup', 'strict')]); last = st; done = time.time(); loose = done if long else loose
        except Exception as e: print('round failed', repr(e), flush=True); time.sleep(30)
    if 'once' in sys.argv: break
    time.sleep(15)
