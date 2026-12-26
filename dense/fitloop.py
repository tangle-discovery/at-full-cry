#!/usr/bin/env python
"""The fitter's round, over and over while the crew builds:   . ~/shop/env.sh; nohup python fitloop.py &
Each turn: read the files of dense/out that have changed, measure the pairs not met before, write ~/render/fit/<sub>.txt (what runs through what, what floats, how to look at it), dense/fit.json, dense/BUILD.md, and the cut set for the changed files.
It holds one CAD place while it works and rests in between.   python fitloop.py once  does a single turn;   python fitloop.py once frozen  judges the frozen set;   python fitloop.py once after  judges dense/out as the state after the frozen set (fit_after.json)."""
import os, sys, json, time, traceback; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import slot, fitcheck, assemble, cutset
D = os.path.expanduser('~/render/fit'); os.makedirs(D, exist_ok=True); REST = 60
def put(f, t): open(f + '.part', 'w').write(t); os.replace(f + '.part', f)
def turn(M, cutwhen, breath):
    ch = M.load(); say = lambda *a, **k: print(' ', *a, **k); print(time.strftime('%H:%M:%S', time.gmtime()), 'changed:', ' '.join(ch), flush=True)
    if not cutwhen and not os.path.exists(os.path.join(D, 'ALL.txt')):          # first turn: one subsystem after another, each written as soon as it is judged
        for s in [] if 'once' in sys.argv else sorted(ch, key=lambda s: ('smokebox mountings boiler cylinders brakes'.split().index(s) if s in 'smokebox mountings boiler cylinders brakes' else 9, sum(len(p['T']) for p in M.sub[s]))): r1 = M.judge({s}, breath=breath, say=say); put(os.path.join(D, s + '.txt'), fitcheck.lines(r1, s, least=.3)); print('  written', s, time.strftime('%H:%M:%S', time.gmtime()), flush=True)
    rep = M.judge(breath=breath, say=say); after = 'after' in sys.argv; froz = os.path.basename(M.folder) == 'frozen'
    if after: rep['bad'] = [f"{p['sub']}/{p['name']}" for q in M.sub.values() for p in q if not len(p['F']) or not p.setdefault('closed', assemble.closed(p['F']))]
    json.dump(rep, open(os.path.join(HERE, 'fit_after.json' if after else 'fit_frozen.json' if froz else 'fit.json'), 'w'), indent=1)
    for s in M.sub: put(os.path.join(D, s + '.txt'), fitcheck.lines(rep, s))
    cutwhen.setdefault('', 0); tot = sum(rep['pieces'].values()); after or assemble.main([p for q in M.sub.values() for p in q], say=False, rep=rep, folder=os.path.basename(M.folder)); L = [f"{'subsystem':14s}{'pieces':>8s}{'kinds':>7s}{'through':>9s}{'floating':>10s}   saved"]
    for s in M.sub: L.append(f"{s:14s}{rep['pieces'].get(s, 0):8,d}{rep['kinds'].get(s, 0):7d}{sum(1 for x in rep['passes'] if x['a'].startswith(s + '/') or x['b'].startswith(s + '/')):9d}{sum(f['n'] * f['times'] for f in rep['floats'] if f['sub'] == s):10d}   {rep['files'].get(s)}")
    put(os.path.join(D, 'ALL.txt'), '\n'.join(L + [f"{'all':14s}{tot:8,d}{sum(rep['kinds'].values()):7d}{len(rep['passes']):9d}{sum(f['n'] * f['times'] for f in rep['floats']):10d}   judged {time.strftime('%H:%M:%S', time.gmtime())} UTC"]) + '\n'); print('  written', time.strftime('%H:%M:%S', time.gmtime()), flush=True)
    if not froz and not after and os.path.exists(D + '/strict.json'): import owners; owners.write()
    todo = [s for s in M.sub if cutwhen.get(s) != M.when[s]] if not froz and not after and 'once' not in sys.argv else []
    if todo: cutset.main(['--only', ','.join(todo)]); cutwhen.update({s: M.when[s] for s in todo})
def line():
    "how many builds wait for a CAD place"
    d = os.path.expanduser('~/slots'); return sum(1 for f in slot._waiting(d, 'geo'))
def main():
    while line() >= 4 and 'once' not in sys.argv: time.sleep(5)          # builds go first
    M = fitcheck.Machine(os.path.join(HERE, 'frozen') if 'frozen' in sys.argv else None); cutwhen = {}; last = None
    while True:
        try:
            now = M.files(); pause = os.path.exists(os.path.join(D, 'PAUSE'))          # the pictures need the processors
            if now != last and (not pause or 'once' in sys.argv) and (line() < 4 or 'once' in sys.argv):          # builds go first
                held = [slot.slot('geo')]; held[0].__enter__()
                def breath():          # after 150 s let the next in line have the place
                    held.pop().__exit__(None, None, None); time.sleep(1)
                    while line() >= 4: time.sleep(5)
                    held.append(slot.slot('geo')); held[0].__enter__()
                try: turn(M, cutwhen, None if 'once' in sys.argv else breath); last = dict(M.when); os.environ.pop('SLOT_PRIO', None)          # the front of the line for the first lists only
                finally: held and held.pop().__exit__(None, None, None)
        except Exception: traceback.print_exc()
        if 'once' in sys.argv: break
        sys.stdout.flush(); time.sleep(REST if now == last else 10)
if __name__ == '__main__': main()
