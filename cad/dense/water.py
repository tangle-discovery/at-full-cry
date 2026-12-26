"""How much water stands in the boiler, measured on the solids of dense/out. Nothing here is fitted to a printed weight.
    . ~/shop/env.sh; python cad/dense/water.py [LEVEL ...]          measures again and writes cad/dense/water.json; about 6 GB and, on 32 processors, some minutes: it belongs on the farm
The boiler is cut into cubes and water is let in over the crown sheet. It goes wherever a way is open and nowhere else: the rule of dense/leaktight.py, which takes a slit as shut only in a declared tight joint and only up
to .02 in. If water gets out to the fire, the smokebox or the open air there is no answer, only the word LEAKS: no place is filled in from its neighbours. Then the water below the level is counted.
water() gives the kept result as long as boiler, firebox and backhead are the ones it was measured on. When they have changed it measures again on the farm (FARM_CPUS); elsewhere it gives the kept one,
says that it is old, and sets old=True, or gives None when nothing is kept."""
import os, sys, json, hashlib, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DENSE = os.path.join(HERE, '..', '..', 'dense'); KEPT = os.path.join(HERE, 'water.json'); sys.path.insert(0, DENSE); LB = 54.05          # pounds in a cubic foot at 390 F
SUBS = ('boiler', 'firebox', 'backhead')
def mark():
    h = hashlib.sha256()
    for s in SUBS:
        z = np.load(os.path.join(DENSE, 'out', s + '.npz'))
        for k in sorted(z.files): h.update(k.encode()); h.update(np.ascontiguousarray(z[k]).tobytes())
    return h.hexdigest()[:16]
def measure(levels=(), h=.15):
    import pick, paths, leaktight; S = paths.S = pick.Pieces(list(SUBS)); g = S.take('backhead/water in the glass')
    glass = max(float(S.hi[i, 2]) for i in g); no = ('coal', 'clinker', 'firebox/ash', 'lagging', 'jacket', 'water in the glass'); lo, hi = np.array((-262, -47.6, 56.5)), np.array((151, 47.6, 181)); I = [i for i in np.where((S.lo < hi).all(1) & (S.hi > lo).all(1))[0] if not any(q in S.id[i] for q in no)]
    q = leaktight.Tight([(S.id[i], *S.mesh(i)) for i in I]+[(f'plug/plug#{k}', *leaktight.raw(m)) for k, m in enumerate(paths.SMOKE())], lo, hi, h, measure=True); q.let((-150, 0, 146), 3)
    out = [n for n, p in (('fire', (-200, 0, 85)), ('combustion chamber', (-90, 0, 115)), ('smokebox', (149.6, 0, 112))) if q.is_(p, 3)]+[f'open air {f}' for f in q.edge(3)]; o = dict(solids=mark(), cube=h, level=round(glass, 2), leaks=out, slits_shut=len(q.shut), at={})
    for z in sorted({round(glass, 2), *levels}): v, x = q.volume(3, z); o['at'][str(z)] = dict(cu_in=round(v), cu_ft=round(v/1728, 1), lb=round(v/1728*LB), x=round(x, 2))
    return o
def water(h=.15, **_):
    "-> dict(volume cu in, x of its centre, level), or None when there is no boiler or it leaks"
    if not all(os.path.exists(os.path.join(DENSE, 'out', s + '.npz')) for s in SUBS): return None
    o = json.load(open(KEPT)) if os.path.exists(KEPT) else {}
    old = o.get('solids') != mark()
    if not o and not os.environ.get('FARM_CPUS'): print('water: not measured yet; python cad/dense/water.py does it, best on the farm'); return None
    if old and os.environ.get('FARM_CPUS'):
        old = False
        o = measure((147., 148.45), h)
        with open(KEPT, 'w') as f: json.dump(o, f, indent=1)
    if o['leaks']: print('water: LEAKS to', ', '.join(o['leaks']), '- no weight is given'); return None
    if old: print('water: measured on older solids; measure again with python cad/dense/water.py on the farm')
    a = o['at'][str(o['level'])]; return dict(volume=a['cu_in'], x=a['x'], level=o['level'], cube=o['cube'], old=old)
if __name__ == '__main__':
    o = measure([float(a) for a in sys.argv[1:]] or (147., 148.45)); print(json.dumps(o, indent=1))
    with open(KEPT, 'w') as f: json.dump(o, f, indent=1)
    sys.exit(bool(o['leaks']))
