#!/usr/bin/env python
"""Side rods when the driving wheels stand sideways, as on a curve.     . ~/shop/env.sh; python rodcheck.py [--folder raw] [--n 12] [--fine] [--selftest]
curvecheck.py turns the wheels through every angle but leaves the rods in one crank position; here the rods go round.
1. END PLAY  how far each rod can slide on each of its pins, in and out, tried on the solids in steps of .005 in.
2. FIT       each axle stands PLAY to one side or the other: eight ways. A rod is one stiff body; the rear side rod hangs on the knuckle of the front one, the main rod on main pin and crosshead. All pins of a rod must allow its place together, each with only its
             own end play, less what the rod's lean takes at the faces and inside the bush. No place that suits all: a fault.
3. TOUCH     in the outermost and innermost place of each way, at --n crank positions, side rods and main rod against every piece near them: wheels, pins, crosshead, guides, return crank, frame, brakes. More shared volume than as drawn is a fault.
Not covered: the wheels' lean and turn on the curve (under .1 degree over a rod's width), rods bending, worn joints (gearcheck.py --worn), the crosshead's own play sideways (taken as none: the strict side). PLAY is the hub play of curvecheck.py."""
import os, sys, json, argparse, itertools, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit, layout as L, manifold3d as m3, turncheck as TC, curvecheck as CC
from scipy.optimize import linprog
STEP, LIM = .005, .3; WRIST = 129.          # lean of the main rod in the fit; the touch test takes the wrist pin where it stands
SKIN = ('oil film', 'oil thrown', 'oil drop', 'oiled skin', 'grease stick')
RODS = ('siderod_front', 'siderod_rear', 'mainrod')
class Side:
    def __init__(s, sd, folder, extra=()):
        s.sd, s.q = sd, 1 if sd == 'L' else -1; s.P = []; kit.OUT = folder; near = [n for n in L.SUBS if n not in ('tender', 'tendertrucks', 'cab', 'backhead')]
        for p in kit.load_all(near):
            if any(w in p['name'] for w in SKIN) or p.get('loose'): continue
            for T in p['T']:
                V = p['V'] @ T[:3, :3].T + T[:3, 3]; a, b = V.min(0), V.max(0); nd = p.get('node') or ''
                if (b[1] if s.q > 0 else -a[1]) < 25 or a[0] > 140 or b[0] < -125 or b[2] < 8 or a[2] > 72: continue
                if nd.endswith(('_L', '_R')) and not nd.endswith(sd): continue
                s.P.append([p['sub'] + '/' + p['name'], nd, m3.Manifold(m3.Mesh(V.astype(np.float32), (p['F'][:, ::-1] if np.linalg.det(T[:3, :3]) < 0 else p['F']).astype(np.uint32)))])          # a mirrored copy is inside out until its faces are turned round
        s.P += [list(e) for e in extra]; bad = [n for n, _, m in s.P if m.status() != m3.Error.NoError or m.volume() <= 0]
        if bad: sys.exit(f'rodcheck: broken or inside-out solids {sorted(set(bad))[:8]}. Nothing was tested.')
        s.by = {}
        for i, (n, nd, m) in enumerate(s.P): s.by.setdefault(nd, []).append(i)
        for r in RODS:
            if r + '_' + sd not in s.by: sys.exit(f'rodcheck: no pieces on {r}_{sd}. Nothing was tested.')
    def shared(s, a, b, d):
        t = (0, s.q * d, 0); v = 0.
        for i in s.by[a]:
            A = s.P[i][2].translate(t); x = A.bounding_box()
            for j in s.by[b]:
                y = s.P[j][2].bounding_box()
                if all(x[k] < y[k + 3] and y[k] < x[k + 3] for k in range(3)): v += (A ^ s.P[j][2]).volume()
        return v
    def travel(s, a, b):
        "how far a slides on b outward and inward before it bites; None: not stopped within LIM"
        v0 = s.shared(a, b, 0); o = []
        for g in (1, -1): o.append(next((round(k * STEP - STEP, 3) for k in range(1, int(LIM / STEP) + 1) if s.shared(a, b, g * k * STEP) > v0 + .002), None))
        return o
def fit(E, w, xk):
    "outermost and innermost places [f1, f2, r3, rk, m2] for wheels at w = (w1, w2, w3), or None. E: (out, in) travel of each joint"
    big = 9.; g = lambda k: (big if E[k][0] is None else E[k][0], big if E[k][1] is None else E[k][1]); A, b = [], []; n = 5
    def lim(row, const, k, slope, rad, wide=None, room=None):          # -in <= row.x - const <= out, less rad times the lean, for both signs of the lean
        o, i = g(k)
        for sg in (1, -1): A.append(np.add(row, sg * rad * slope)); b.append(o + const); A.append(np.add(np.negative(row), sg * rad * slope)); b.append(i - const)
    e = np.eye(n); sf, sr, sm = (e[0] - e[1]) / 83., (e[3] - e[2]) / (83. - 14.5), e[4] / WRIST; w1, w2, w3 = w; fk = e[1] - 14.5 * sf
    lim(e[0], w1, 'f1', sf, 4.1); lim(e[1], w2, 'f2', sf, 6.); lim(e[2], w3, 'r3', sr, 4.1); lim(e[3] - fk, 0., 'k', sf - sr, 6.25); lim(e[4], w2, 'm2', sm, 3.5); lim(e[1] - e[4], 0., 'fm', sf - sm, 5.6)
    for sl, room, wide in ((sf, .04, 6.), (sr, .04, 4.72), (sm, .02, 7.), (sf - sr, .02, 2.)):          # lean the bush allows: its clearance over its length, clearances from the solids
        for sg in (1, -1): A.append(sg * sl); b.append(room / wide)
    o = []
    for sg in (-1, 1):
        r = linprog(sg * (e[0] + e[1] + e[2] + e[3] + .1 * e[4]), A_ub=np.array(A), b_ub=np.array(b), bounds=[(-2, 2)] * n)
        if r.status == 2: return None
        if r.status: sys.exit('rodcheck: ' + r.message)
        o.append(r.x)
    return o
def lean(q, x0, y0, x1, y1):
    "sideways y0 at x0 and y1 at x1 in the engine's frame, as drawn"
    D = np.eye(4); k = (y1 - y0) / (x1 - x0); D[1, 0] = q * k; D[1, 3] = q * (y0 - k * x0); return D
MAIN = ('rods/main bush of side rod', 'rods/main rod front brass', 'rods/main rod back brass')          # bush of the side rod and brasses of the main rod, side by side on the main pin: curvecheck.py leaves this pair to us, so it is named every time
BEARS = .01          # bush and brasses bear on each other sideways: that is their thrust face, and the pair bears by design. Up to this depth; deeper is a fault, as drawn and in every pushed place
JOINT = .13          # what stands this near as drawn, at every crank position, is a joint or a face that belongs to it: its room is the end play above, not a clearance
def run(folder, n, sides='LR', extra=(), say=print, fine=False):
    bad = 0; out = {}; R = TC.poses(n, json.load(open(os.path.join(HERE, 'pose.json')))['reverse_shaft']['rest'][3])
    for sd in sides:
        s = Side(sd, folder, extra); a = lambda r: r + '_' + sd; E = dict(f1=s.travel(a('siderod_front'), 'wheels_drv1'), f2=s.travel(a('siderod_front'), 'wheels_drv2'), r3=s.travel(a('siderod_rear'), 'wheels_drv3'), k=s.travel(a('siderod_rear'), a('siderod_front')), m2=s.travel(a('mainrod'), 'wheels_drv2'), fm=s.travel(a('siderod_front'), a('mainrod')))
        cr = s.travel(a('mainrod'), a('ecc_crank')); E['m2'][0] = min([v for v in (E['m2'][0], cr[0]) if v is not None], default=None); say(f'side {sd}: end play out, in: ' + '; '.join(f'{k} {v[0]} {v[1]}' for k, v in E.items()), flush=True); places = []
        for w in itertools.product((1, -1), repeat=3):
            w = tuple(CC.PLAY * v for v in w); f = fit(E, w, None)
            if f is None: bad += 1; say(f'  FAULT side {sd}: wheels at {tuple(map(float, w))}: no place suits all pins of a rod'); continue
            places += [(w, x) for x in f]
        say(f'  {len(places)} places to try at {n} crank positions', flush=True); hits = {}; t0 = time.time(); near = [0, 0]
        drawn, room = {}, {}; pair = {}; bush = [i for i in s.by[a('siderod_front')] if s.P[i][0] == MAIN[0] or s.P[i][0].startswith('planted/bush')]; brass = [i for i in s.by[a('mainrod')] if s.P[i][0] in MAIN[1:]]
        if not bush or len(brass) < 2: bad += 1; say(f'  FAULT side {sd}: main bush or main rod brasses not found')
        def turn(deg, ps):
            inv = {k: np.linalg.inv(L.pose(k)) for k in ps}
            G = {nd: (ps[nd] @ inv[nd] if nd in ps else np.eye(4)) for nd in s.by}
            def lay(w, x):
                o = {}
                for nd, M in G.items():
                    D = np.eye(4)
                    if nd == a('siderod_front'): p1 = (M @ np.r_[PIN(s, 1), 1])[0]; p2 = (M @ np.r_[PIN(s, 2), 1])[0]; D = lean(s.q, p2, x[1], p1, x[0])
                    elif nd == a('siderod_rear'): p2 = (M @ np.r_[PIN(s, 2) - (14.5, 0, 0), 1])[0]; p3 = (M @ np.r_[PIN(s, 3), 1])[0]; D = lean(s.q, p3, x[2], p2, x[3])
                    elif nd == a('mainrod'): p2 = (M @ np.r_[PIN(s, 2), 1])[0]; D = lean(s.q, p2, x[4], (M @ L.pose(nd))[0, 3], 0.)
                    elif nd in ('wheels_drv1', 'wheels_drv2', 'wheels_drv3'): D[1, 3] = s.q * w[int(nd[-1]) - 1]
                    elif nd == a('ecc_crank'): D[1, 3] = s.q * w[1]
                    o[nd] = D @ M
                return o
            def meet(W):
                X = [m.transform(W[nd][:3]) for _, nd, m in s.P]; B = np.array([x.bounding_box() for x in X]); o = {}
                for r in RODS:
                    for i in s.by[a(r)]:
                        for j in np.where((B[:, :3] < B[i, 3:]).all(1) & (B[:, 3:] > B[i, :3]).all(1))[0]:
                            if s.P[j][1] == a(r) or (s.P[j][1] in map(a, RODS) and j < i): continue
                            Z = X[i] ^ X[j]; v = Z.volume(); near[0] += 1; near[1] += v > 1e-6
                            if v > .001: bb = Z.bounding_box(); o[i, int(j)] = (v, min(bb[k + 3] - bb[k] for k in range(3)), [round((bb[k] + bb[k + 3]) / 2, 1) for k in range(3)])
                return o
            base = meet(lay((0, 0, 0), np.zeros(5)))
            for k, (v, th, at) in base.items():          # two rods never share metal, as drawn either
                if {s.P[k[0]][1], s.P[k[1]][1]} == {a('siderod_front'), a('mainrod')} and v > .01 and th > .012: hits[s.P[k[0]][0], s.P[k[1]][0]] = (round(v, 3), round(th, 3), at, deg, (0, 0, 0), [0] * 5, 0.)
            for w, x in [((0, 0, 0), np.zeros(5))] + places:
                W = lay(w, x)
                for i in bush:
                    for j in brass:
                        X_, Y_ = s.P[i][2].transform(W[s.P[i][1]][:3]), s.P[j][2].transform(W[s.P[j][1]][:3]); Z_ = X_ ^ Y_; v = Z_.volume(); d = X_.min_gap(Y_, 1.) if v < 1e-6 else 0.; bb = Z_.bounding_box() if v >= 1e-6 else None; q = (d, round(v, 4), deg, tuple(map(float, w)), bb[4] - bb[1] if bb else 0.); key = 'as drawn' if not any(w) else 'pushed'; pair[key] = min(pair.get(key, (9.,)), q, key=lambda e: (e[0], -e[4] if len(e) > 1 else 0))
            for w, x in places:
                for k, (v, th, at) in meet(lay(w, x)).items():
                    v0 = base.get(k, (0.,))[0]
                    if v > .01 + 1.5 * v0 and th > .012: key = (s.P[k[0]][0], s.P[k[1]][0]); e = hits.get(key, (0,)); hits[key] = max(e, (round(v, 3), round(th, 3), at, deg, tuple(map(float, w)), np.round(x, 3).tolist(), round(v0, 3)), key=lambda q: q[0])
            for key, q in pair.items():          # neighbours on one pin: contact is their job, depth is not
                if q[4] > BEARS: k_ = (f'{MAIN[0]} (thrust face)', 'main rod brasses'); e = hits.get(k_, (0,)); hits[k_] = max(e, (round(q[1], 3), round(q[4], 3), [], q[2], q[3], [], 0.), key=lambda r: r[0])
            if fine:
                def gaps(W, only=None):
                    X = [m.transform(W[nd][:3]) for _, nd, m in s.P]; B = np.array([x.bounding_box() for x in X]); g = 1.; o = {}
                    for r in RODS:
                        for i in s.by[a(r)]:
                            for j in np.where((B[:, :3] < B[i, 3:] + g).all(1) & (B[:, 3:] > B[i, :3] - g).all(1))[0]:
                                j = int(j)
                                if s.P[j][1] == a(r) or (s.P[j][1] in map(a, RODS) and j < i) or (only and (i, j) not in only): continue
                                o[i, j] = X[i].min_gap(X[j], g)
                    return o
                g0 = gaps(lay((0, 0, 0), np.zeros(5))); drawn[deg] = g0; keep = {k for k, v in g0.items() if v >= .02 or k not in base}
                for w, x in places:
                    for k, v in gaps(lay(w, x), keep).items():
                        if v < room.get((k, deg), (9.,))[0]: room[k, deg] = (v, tuple(map(float, w)))
            say(f'  side {sd}, crank {deg:g}: {len(hits)} kinds so far; {time.time() - t0:.0f} s', flush=True)
        for deg, ps in R: turn(deg, ps)
        if fine:
            def tight():
                "least room of every pair that is no joint: a joint stands within JOINT as drawn at every position tried"
                jn = {k for k in {q for v in drawn.values() for q in v} if all(v.get(k, 9.) < JOINT for v in drawn.values())}; o = {}
                for (k, deg), (v, w) in room.items():
                    if k not in jn and v < o.get(k, (9.,))[0]: o[k] = (v, deg, w)
                return sorted(o.items(), key=lambda q: q[1][0]), jn
            T, jn = tight(); d0 = T[0][1][1]; have = set(drawn); more = [(d, None) for d in np.arange(d0 - 30, d0 + 31, 5) if not any(abs((d - h + 180) % 360 - 180) < .1 for h in have)]
            full = TC.poses(72, json.load(open(os.path.join(HERE, 'pose.json')))['reverse_shaft']['rest'][3]); by = {round(d): p for d, p in full}
            for d, _ in more: turn(float(d % 360), by[round(d % 360)])
            T, jn = tight(); say(f'  side {sd}: tightest at crank {d0:g}, so {len(more)} more positions, 5 degrees apart, 30 to either side; {len(jn)} pairs are joints and left out. Least room, axles and rods pushed the worst way:')
            for (i, j), (v, deg, w) in T[:8]: say(f'     {v:.3f} in  {s.P[i][0]} <-> {s.P[j][0]}, crank {deg:g}, wheels {w}, as drawn {min(q.get((i, j), 9.) for q in drawn.values()):.3f}')
        if pair: say(f"  side {sd}: main bush of side rod <-> main rod brasses: least clearance as drawn {pair['as drawn'][0]:.3f} in; axles {CC.PLAY} in over, rods let out: {pair['pushed'][0]:.3f} in, {pair['pushed'][4]:.4f} deep, shared {pair['pushed'][1]} cu in ({'bears by design, thrust face, up to ' + str(BEARS) + ' deep' if pair['pushed'][4] <= BEARS else 'TOO DEEP'}), crank {pair['pushed'][2]:g}, wheels {pair['pushed'][3]}")
        for k, e in sorted(hits.items(), key=lambda q: -q[1][0]): say(f'  FAULT side {sd}: {k[0]} <-> {k[1]}: {e[0]} cu in, {e[1]} thick at {e[2]}, crank {e[3]:g}, wheels {e[4]}, rods {e[5]}, as drawn {e[6]}')
        say(f'  side {sd}: {near[0]} pairs of pieces looked at, {near[1]} of them in contact')
        if not near[0] or not near[1]: bad += 1; say(f'  FAULT side {sd}: the check saw nothing here; it proves nothing')
        stuck = [k for k, v in E.items() if v == [None, None]]
        if stuck: bad += 1; say(f'  FAULT side {sd}: joints without any stop: {stuck}; pieces missing or not seen')
        bad += len(hits); out[sd] = (E, hits, tuple(near))
    if len(out) == 2:
        a, b = out['L'][2], out['R'][2]
        if min(a[0], b[0]) < .8 * max(a[0], b[0]): bad += 1; say(f'FAULT: left looked at {a[0]} pairs, right at {b[0]}; the sides are mirror images and should be near alike')
    return bad, out
def PIN(s, k):
    "the middle of crank pin k as drawn, in the engine's frame"
    return L.pose('siderod_front_' + s.sd)[:3, 3] + np.array(({1: 83., 2: 0., 3: -83.}[k], 0, 0))
def ring(p, y0, y1, ro, ri): return (kit.tube(2 * ro, 2 * ri, y1 - y0, 'y')).translate((p[0], (y0 + y1) / 2, p[2]))
def selftest(folder):
    "a rod without end play must fail; a bar only a rod pushed outward can reach must be named; a bar further out must not"
    f, W1, W2, M_ = 'siderod_front_L', 'wheels_drv1', 'wheels_drv2', 'mainrod_L'; s = Side('L', folder); ok = True; X = {}
    def edge(nd, name, k): return next(b for b in (np.array(s.P[i][2].bounding_box()) for i in s.by[nd] if s.P[i][0] == name) if abs((b[0] + b[3]) / 2 - PIN(s, k)[0]) < 5)
    b1, b2 = edge(f, 'rods/end bush of side rod', 1), edge(f, 'rods/main bush of side rod', 2); h1, h2 = (edge(w, 'drivers/crank boss face, machined', k)[4] for w, k in ((W1, 1), (W2, 2))); c1 = edge(W1, 'drivers/side rod crank pin', 1)[4]; c2 = edge(M_, 'rods/main rod front brass', 2)[1]
    G = lambda k, a, b, ro, ri: ['planted/ring', f, ring(PIN(s, k), a, b, ro, ri)]          # rings on the rod's own bushes, out to the faces of boss, collar and main rod brass
    X['a rod with no end play'] = [G(1, h1, b1[1] + .05, 4.0, 3.45), G(1, b1[4] - .05, c1, 3.6, 3.1), G(2, h2, b2[1] + .05, 5.6, 4.65), G(2, b2[4] - .05, c2, 5.6, 4.65)]
    t = Side('L', folder, X['a rod with no end play']); left = [t.travel(f, W1), [t.travel(f, M_)[0], t.travel(f, W2)[1]]]; print('planted rod, end play left at pins 1 and 2:', left)
    if any(v is None or v > .006 for q in left for v in q): print('SELF-TEST FAILED: the planted rod still has end play'); return 1
    x, z = PIN(s, 1)[0] - 41.5, PIN(s, 1)[2]; c = kit.box(1., 60., .6, 0).translate((x, 30., z)); face = max((s.P[i][2] ^ c).bounding_box()[4] for i in s.by[f] if not (s.P[i][2] ^ c).is_empty()); D = TC.poses(1, json.load(open(os.path.join(HERE, 'pose.json')))['reverse_shaft']['rest'][3])[0][1][f][:3, 3] - L.pose(f)[:3, 3]          # from the drawn place to crank 0, where it is tried
    mid = lambda g: [['planted/bar', '', kit.box(1., .5, .6, 0).translate((x + D[0], face + g + .25, z + D[2]))]]
    print(f'face of the front side rod between its pins at |y| {face:.2f}'); X['a bar .05 outside the front side rod'] = mid(.05); X['a bar .60 outside it'] = mid(.6); X['the main bush .1 longer toward the main rod'] = [['planted/bush', f, ring(PIN(s, 2), b2[4] - .02, b2[4] + .1, 5.6, 4.65)]]
    for what, extra in X.items():
        log = []; run(folder, 1, 'L', extra, lambda t, **k: log.append(t)); word = 'no place' if 'end play' in what else 'planted'; mine = [t for t in log if 'FAULT' in t and word in t]; good = bool(mine) == ('.60' not in what); ok &= good; print(('caught  ' if mine else 'silent  ') + ('as it should' if good else 'WRONG') + ': ' + what + (': ' + mine[0].strip() if mine else ''), flush=True)
    print('SELF-TEST ' + ('passed' if ok else 'FAILED')); return 0 if ok else 1
def main():
    p = argparse.ArgumentParser(); p.add_argument('--folder', default='raw'); p.add_argument('--n', type=int, default=12); p.add_argument('--fine', action='store_true', help='least room of all pairs that are no joint, and 5 degree steps round the tightest place'); p.add_argument('--selftest', action='store_true'); a = p.parse_args()
    if a.selftest: return selftest(a.folder)
    bad, _ = run(a.folder, a.n, fine=a.fine); print('NO FAULT' if not bad else f'{bad} FAULTS', f'with the axles {CC.PLAY} in to either side, eight ways, {a.n} crank positions'); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main())
