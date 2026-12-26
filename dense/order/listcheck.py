#!/usr/bin/env python
"""Do the order files name every piece as it is drawn now, each once, and nothing else?      python order/listcheck.py [SECTION ...]
Reads raw/SECTION.npz and every order/*.json (a section may leave a piece to another section's step). tender.py, mountings.py and frontend.py call check() at every build,
so a redraw cannot leave old names or numbers behind unseen. Exit status 0 only if every section named agrees."""
import sys, os, json, re, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE)]
def named():
    "piece -> how often it is brought, over all order files"
    n = collections.Counter()
    for f in glob.glob(HERE + '/*.json'):
        try: steps = json.load(open(f))
        except ValueError: continue
        if not isinstance(steps, list): continue
        for e in steps:
            for a in e.get('add', []) if isinstance(e, dict) else []:
                m = re.match(r'(?!bench:)([^/]+/.*)#([\d,\-]+)$', a)
                for r in m[2].split(',') if m else []:
                    x = r.split('-'); n.update((m[1], i) for i in range(int(x[0]), int(x[-1]) + 1))
    return n
def check(sub, have=None):
    "have: {kind: pieces}, else from raw/. Prints and returns the kinds that disagree"
    import kit
    if have is None:
        have = collections.Counter()
        for p in kit.load_all([sub], kit.RAW): have[p['name']] += len(p['T'])
    want = collections.Counter({(f'{sub}/{k}', i): 1 for k, n in have.items() for i in range(n)}); got = collections.Counter({k: v for k, v in named().items() if k[0].startswith(sub + '/')})
    bad = collections.defaultdict(lambda: [0, 0, 0])
    for k in set(want) | set(got):
        if got[k] != want[k]: bad[k[0]][0 if not got[k] else 1 if not want[k] else 2] += 1
    print(f'  -- order of {sub}: ' + ('every piece brought once' if not bad else f'{len(bad)} KINDS DISAGREE with the drawing'))
    for k, (a, b, c) in sorted(bad.items()): print(f'       {k}: {a} in no step, {b} named but not drawn, {c} named twice')
    return dict(bad)
if __name__ == '__main__':
    subs = sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.dirname(HERE) + '/raw/*.npz'))
    sys.exit(bool([s for s in subs if check(s)]))
