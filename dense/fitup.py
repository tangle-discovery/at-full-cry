#!/usr/bin/env python
"""The fitting shop.  Reads dense/raw/*.npz (shapes as drawn: bolts through undrilled plates), cuts one piece of every declared joint by the other, writes dense/out/*.npz.
    . ~/shop/env.sh; python fitup.py            all of it; what has not changed comes from the cache (dense/raw/.fit.pkl)
    python fitup.py test       planted faults: a piece swallowed, one cut in two, one crowded with holes, a casting in a casting
    python fitup.py films      afterwards: is a skin of metal left across a hole? every fastening is slid out a little and met with the piece it was cut into
Runs last in make.py, and at the end of a subsystem script run by hand. FIT_JOBS processes (4).

joints.json says which pairs are joints: kind, who keeps its shape ("a") and who is cut ("b"). First rule that fits wins. A pair no rule takes is left alone and strict.py reports it as a fault.
What a rule must also pass, measured on the two solids, so that no true collision is cut away unseen:
  round kinds (bolt, rivet, stud, stay, pin, tube ...)  the shared body lies round the fastening's own axis (its middle within `off` of the shank's radius) and is no wider than the shank. A bolt that grazes an edge fails; a head that sinks into the metal deeper than `sink` fails.
  seats (let in, bedded)     mean thickness of the shared body (its volume over half its skin) not above `deep`.
  every kind                 not above `most` cu in where the rule gives it; and never two pieces that move against each other, unless the rule says "moves": then the hole is turned round about the pin, so that no print of one crank position is left.
How it cuts: a round fastening cuts a straight hole of its shank's own outline, made wider by `clearance` all round (one number, joints.json), so its head leaves no print; with its whole shape when its head is let in. Any other piece cuts with its own shape, its skin moved out by the same clearance.
A piece that is cut alike in every place stays one stored solid. Names, order and numbers of the pieces do not change."""
import os, sys, json, time, re, hashlib, pickle, fnmatch, fcntl, collections, math, numpy as np, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit, pick, quick, fitcheck, finish
import manifold3d as m3; M = m3.Manifold
CF = os.path.join(kit.RAW, '.fit.pkl'); LEAST = 1e-4; SAME = 5e-4; VER = 10; CUT = 5; LOSE = .15          # LOSE: greatest share of itself a piece may lose to its joints, unless its kind says otherwise (joints.json)
def inv(T): R = np.eye(4); R[:3, :3] = np.linalg.inv(T[:3, :3]); R[:3, 3] = -R[:3, :3] @ T[:3, 3]; return R
def solid(V, F): return M(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
def digest(V, F): return hashlib.sha1(V.tobytes() + b'|' + F.tobytes()).hexdigest()[:20]
# ------------------------------------------------------------------ one shape: its axis when it has one
def axis(V, F):
    "4x4 whose z is the axis of a turned or hexagon piece, or None. Two equal moments about the middle, and the third apart"
    t = V[F].astype(float); d = np.einsum('ij,ij->i', t[:, 0], np.cross(t[:, 1], t[:, 2])); v = d.sum() / 6
    if abs(v) < 1e-9: return None
    c = (t.sum(1) * d[:, None]).sum(0) / 24 / v; s = t.sum(1); X = (np.einsum('ni,nj,n->ij', s, s, d) + sum(np.einsum('ni,nj,n->ij', t[:, k], t[:, k], d) for k in range(3))) / 120 / v - np.outer(c, c); w, U = np.linalg.eigh(X); g = max(w[2], 1e-12)
    r = np.hypot(V[:, 0], V[:, 1]).max(); own = np.hypot(c[0], c[1]) < .06 * r and np.abs(X[:2, 2]).max() < .02 * g          # kit.py makes every fastening about its own z
    if abs(w[0] - w[1]) < .012 * w[1]: z = U[:, 2]
    elif abs(w[2] - w[1]) < .012 * g: z = U[:, 0]
    elif own: return kit.P()
    else: return None
    if abs(w[0] - w[2]) < .02 * g: z = np.array((0, 0, 1.))
    k = np.argmax(np.abs(z)); z = np.eye(3)[k] if abs(z[k]) > .99999 else z; c = np.where(np.abs(c) < 2e-4, 0, c); T = kit.face(*c, z); return T
def shank(V, F, A):
    "(radius, outline) of the thinnest section between .15 and .8 of the length: of a bolt or rivet its shank"
    X = inv(A); s = solid(V, F).transform(X[:3]); z0, z1 = s.bounding_box()[2], s.bounding_box()[5]; r = []
    for f in np.linspace(.15, .8, 11): q = s.slice(z0 + f * (z1 - z0)); p = q.to_polygons(); r.append((max([float(np.hypot(*np.asarray(x).T[:2]).max()) for x in p] or [0]), len(r), [np.asarray(x)[:, :2] for x in p]))
    return max(min(r)[0], 1e-3), min(r)[2]
G = {}          # shared with the workers by fork
_m = {}; _n = [0]
def shape(h):
    if h not in _m:
        V, F = G['mesh'][h]; _n[0] += len(F)
        if _n[0] > 500000: _m.clear(); _n[0] = len(F)          # a worker keeps half a million triangles at most, however many workers there are
        A = G['axis'][h]; _m[h] = [solid(V, F), None if A is None else inv(A)]
    return _m[h]
def frames(job): return [(h, (A, None if A is None else shank(*G['mesh'][h], A))) for h in job for A in [axis(*G['mesh'][h])]]
def trees(job): return [(h, fitcheck.tree(G['mesh'][h][0].astype(float), G['mesh'][h][1])) for h in job]
def measure(job):
    out = []; TR = G['tree']
    for key, a, b, R in job:          # R carries b into a's frame
        if not G.get('plain') and not quick.share(*TR[a], *TR[b], R, inv(R)): out.append((key, None)); continue
        A, ia = shape(a); B, ib = shape(b); I = A ^ B.transform(R[:3]); v = abs(I.volume())
        if v <= LEAST: out.append((key, None)); continue
        g = I.to_mesh(); W = np.array(g.vert_properties[:, :3], float); r = dict(v=v, skin=I.surface_area(), lo=W.min(0), hi=W.max(0), va=A.volume(), vb=B.volume())
        for w, S, X in (('a', A, ia), ('b', B, None if ib is None else ib @ inv(R))):
            if X is None: continue
            Q = W @ X[:3, :3].T + X[:3, 3]; t = Q[np.array(g.tri_verts)]; d = np.einsum('ij,ij->i', t[:, 0], np.cross(t[:, 1], t[:, 2])); c = (t.sum(1) * d[:, None]).sum(0) / 4 / d.sum(); z0, z1 = Q[:, 2].min(), Q[:, 2].max(); L = S.transform((X @ (np.eye(4) if w == 'a' else R))[:3]); N = L.trim_by_plane((0, 0, 1), z0).trim_by_plane((0, 0, -1), -z1).volume()          # what of the fastening lies between the ends of the shared space, head and all
            r0 = G['shank'][a if w == 'a' else b][0]; zm = (z0 + z1) / 2; e = np.hypot(Q[:, 0], Q[:, 1]) > 1.08 * r0 + .004; st = [float(np.ptp(k)) if len(k) else 0. for k in (Q[e & (Q[:, 2] > zm), 2], Q[e & (Q[:, 2] <= zm), 2])]; u = np.arctan2(Q[:, 1], Q[:, 0])
            r[w] = dict(r=r0, head=max(st) if max(st) or not e.any() else z1 - z0, round=len(np.unique(((u + math.pi) / math.pi * 6).astype(int) % 12)) / 12, off=float(np.hypot(c[0], c[1])), rad=float(np.hypot(Q[:, 0], Q[:, 1]).max()), z=(float(z0), float(z1)), full=v / max(1e-9, N))
        out.append((key, r))
    return out
def pool(f, jobs, n):
    if n < 2 or len(jobs) < 2: return [f(j) for j in jobs]
    with mp.get_context('fork').Pool(n) as p: return list(p.imap(f, jobs))          # in the order given: the result is the same whatever n is
# ------------------------------------------------------------------ all pairs that share space
def near(S, tol=-.002):
    p = np.array(fitcheck.pairs(S.lo, S.hi, np.argsort(S.lo[:, 0]), tol)).reshape(-1, 2); p.sort(1); return p[np.lexsort((p[:, 1], p[:, 0]))]
def pairs(S, C, jobs, say):
    "{(i, j): what the two share}, i < j. Measured once for each two shapes lying alike"
    H = [digest(p['V'], p['F']) for p in S.P]; G['mesh'] = {h: (p['V'], p['F']) for h, p in zip(H, S.P)}; ax = C['axis']
    new = [h for h in G['mesh'] if h not in ax]
    for r in pool(frames, [new[x:x + 50] for x in range(0, len(new), 50)], jobs): ax.update(r)
    G['axis'] = {h: q[0] for h, q in ax.items()}; G['shank'] = {h: q[1] for h, q in ax.items()}; W = C['pair']; todo = {}; keys = []; near_ = near(S); src = np.array(S.src); T = np.array(S.T); Ti = np.linalg.inv(T); lo = np.array([p['V'].min(0) for p in S.P], float); hi = np.array([p['V'].max(0) for p in S.P], float); mid, half = (lo + hi) / 2, (hi - lo) / 2
    for x in range(0, len(near_), 20000):          # each piece's own box, laid in the other's frame
        q = near_[x:x + 20000]; a, b = src[q[:, 0], 0], src[q[:, 1], 0]; R = Ti[q[:, 0]] @ T[q[:, 1]]; Q = Ti[q[:, 1]] @ T[q[:, 0]]; ok = np.ones(len(q), bool)
        for a_, b_, r in ((a, b, R), (b, a, Q)): c = np.einsum('nij,nj->ni', r[:, :3, :3], mid[b_]) + r[:, :3, 3]; h = np.einsum('nij,nj->ni', np.abs(r[:, :3, :3]), half[b_]); ok &= ((c + h > lo[a_] + 1e-3) & (c - h < hi[a_] - 1e-3)).all(1)
        z = np.round(R[:, :3] * 2000).astype(np.int32)
        for n in np.flatnonzero(ok):
            k = (H[a[n]], H[b[n]], z[n].tobytes()); keys.append((int(q[n, 0]), int(q[n, 1]), k))
            if k not in W and k not in todo: todo[k] = (k, k[0], k[1], R[n])
    L = sorted(todo.values(), key=lambda t: (t[1], t[2])); say(f'  {len(near_)} pairs near, {len(keys)} after the turned boxes, {len(L)} to measure')
    need = sorted({t[1] for t in L} | {t[2] for t in L}); G['tree'] = {h: q for r in pool(trees, [need[x:x + 50] for x in range(0, len(need), 50)], jobs) for h, q in r}
    for r in pool(measure, [L[x:x + 100] for x in range(0, len(L), 100)], jobs): W.update(r)
    use = {k for _, _, k in keys}; C['pair'] = {k: v for k, v in W.items() if k in use} if len(W) > 3 * len(use) + 1000 else W
    return H, {(i, j): W[k] for i, j, k in keys if W.get(k)}

# ------------------------------------------------------------------ the rules
def load_rules():
    J = json.load(open(os.path.join(HERE, 'joints.json'))); K = J['kinds']; o = []
    for q in J['joints']:
        if q['kind'] not in K: sys.exit(f"joints.json: no kind {q['kind']}")
        o.append({**K[q['kind']], **q})
    fin = [{**K['skin'], 'a': q['take'], 'b': t, 'kind': 'skin'} if q.get('let_in') else {**K['mark'], 'a': t, 'b': q['take'], 'kind': 'mark'} for q in finish.R for t in q['on']]          # finish.json says it once: a mark loses what lies under the skin of its host, a painted line or a bright face is let into it
    car = [{**K['heap'], 'a': '*/*', 'b': q['take'], 'kind': 'heap'} for q in finish.LOAD]; [q.update(auto=True) for q in fin + car]          # and fuel, water, sand and oil give way to whatever stands in them
    return J, fin + car + o
class Rules:
    def __init__(s): s.J, s.R = load_rules(); s.never = s.J.get('never', []); s.memo = {}; s.used = collections.Counter(); s.met = collections.Counter()
    def of(s, na, nb):
        "rules that could take these two names: (rule number, is the first the one that keeps its shape)"
        if (na, nb) not in s.memo:
            m = fnmatch.fnmatchcase; o = []
            for n, q in enumerate(s.R):
                for x, y, f in ((na, nb, True), (nb, na, False)):
                    if m(x, q['a']) and m(y, q['b']) and not (q.get('same') and x.split('/')[0] != y.split('/')[0]) and not (q.get('general') and any(m(y, t) for t in s.never)) and not any(m(x, t) for t in q.get('aint', [])) and not any(m(x, t) or m(y, t) for t in q.get('but', [])): o.append((n, f))
            s.memo[na, nb] = o
        return s.memo[na, nb]
def allow(q, r, w, moves):
    "None when the measured pair passes the rule, else why not"
    t = 2 * r['v'] / r['skin']
    if moves and not q.get('moves'): return 'they move against each other'
    share = r['v'] / r['vb' if w == 'a' else 'va']
    if share > q.get('lose', LOSE): return f"it would take {100 * share:.0f} % of the piece, the kind may take {100 * q.get('lose', LOSE):.0f} %"
    if q.get('most') and r['v'] > q['most']: return f"{r['v']:.2f} cu in, the rule allows {q['most']}"
    if q.get('deep') and t > q['deep']: return f"{t:.3f} in thick, the rule allows {q['deep']}"
    if q.get('round'):
        x = r.get(w)
        if x is None: return 'the fastening has no axis'
        if q.get('full') and x['full'] < q['full']: return f"only {100 * x['full']:.0f} % of its section stands in the metal"
        if t > q.get('slip', .03) and x['off'] > q.get('off', .25) * x['r'] and (x['round'] < .75 or x['off'] > .6 * x['r']): return f"not round about the axis: {x['off']:.2f} in off, shank radius {x['r']:.2f}; it grazes an edge or misses its hole"
    return None
def decide(S, H, X, U):
    "cuts: {cut piece: [(keeper, its shape, its place in the frame of the cut piece, how)]}, joints and refusals"
    cuts = collections.defaultdict(list); joined = []; refused = []; I = {}; U.heads = []; U.how = {}
    for (i, j), r in X.items():
        na, nb = f'{S.sub[i]}/{S.name[i]}', f'{S.sub[j]}/{S.name[j]}'; why = None; mv = S.node[i] != S.node[j]
        T_ = U.of(na, nb)
        if r['va'] > r['vb']: T_ = sorted(T_, key=lambda q: (q[0], q[1]))          # a rule that fits both ways cuts the larger piece
        for n, first in T_:
            q = U.R[n]; why_ = allow(q, r, 'a' if first else 'b', mv)
            if why_: U.met[n] += 1; why = why or (q['kind'], why_); continue
            U.used[n] += 1; U.met[n] += 1; a, b = (i, j) if first else (j, i); how = ('skin',)
            if q.get('round'):
                x = r['a' if first else 'b']; how = ('turned',) if mv or q.get('turned') else ('whole',) if q.get('whole') or 5e-4 < x['head'] <= q.get('sink', .06) else ('shank',)
            how += (float(q.get('lose', LOSE)),) + (('split',) if q.get('split') else ())
            if how[0] == 'shank' and r['a' if first else 'b']['head'] > .06: U.heads.append((a, b, q['kind'], r['a' if first else 'b']['head']))
            U.how[a, b] = how[0]
            if b not in I: I[b] = inv(S.T[b])
            cuts[b].append((a, H[S.src[a][0]], I[b] @ S.T[a], how, r['v'])); joined.append((a, b, n, r['v'])); break
        else: refused.append((i, j, why, r['v']))
    return cuts, joined, refused
# ------------------------------------------------------------------ cutting
def tool(h, how, c):
    "the solid that cuts, in the frame of the piece that keeps its shape"
    A, X = shape(h); V, F = G['mesh'][h]
    if how[0] == 'skin':
        V = V.astype(float); t = V[F]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; N = np.zeros_like(V)
        for k in range(3): u = t[:, (k + 1) % 3] - t[:, k]; w = t[:, (k + 2) % 3] - t[:, k]; an = np.arccos(np.clip(np.einsum('ij,ij->i', u, w) / np.maximum(np.linalg.norm(u, axis=1) * np.linalg.norm(w, axis=1), 1e-12), -1, 1)); np.add.at(N, F[:, k], n * an[:, None])
        N /= np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None]; B = solid(V + c * N, F); return B if B.status() == m3.Error.NoError and abs(B.volume() - A.volume()) < 3 * c * A.surface_area() + 1e-6 else A
    P = inv(X); r, outline = G['shank'][h]; s = A.transform(X[:3])
    if how[0] == 'turned':          # round, whatever the turn of the pin: its greatest radius just above and just below every step
        z = np.sort(np.array(s.to_mesh().vert_properties[:, 2], float)); z = z[np.r_[True, np.diff(z) > 2e-3]]; far = float(np.hypot(*np.array(s.to_mesh().vert_properties[:, :2], float).T).max()); n = int(np.clip(24 * math.sqrt(far), 36, 256)); L = []
        for k in range(len(z) - 1):
            for x in (z[k] + 1e-3, z[k + 1] - 1e-3): p = s.slice(float(x)).to_polygons(); L.append((max([float(np.hypot(*np.asarray(q).T[:2]).max()) for q in p] or [0]) / math.cos(math.pi / n) + c, float(z[k] - c if x < (z[k] + z[k + 1]) / 2 else z[k + 1] + c)))
        Z = []
        for k in range(0, len(L), 2):          # steps of one radius are one step
            if Z and abs(Z[-1][1][0] - L[k][0]) < 1e-3 and abs(L[k][0] - L[k + 1][0]) < 1e-3 and abs(Z[-1][0][0] - L[k][0]) < 1e-3: Z[-1][1] = (max(Z[-1][1][0], L[k][0], L[k + 1][0]), L[k + 1][1]); Z[-1][0] = (Z[-1][1][0], Z[-1][0][1])
            else: Z.append([L[k], L[k + 1]])
        L = [q for z in Z for q in z]; out = M()
        for k in range(0, len(L), 2):
            if min(L[k][0], L[k + 1][0]) > 2 * c: out = out + M.revolve(m3.CrossSection([[(0, L[k][1]), L[k], L[k + 1], (0, L[k + 1][1])]]), n)
        return out.transform(P[:3])
    f = 1 + c / r
    if how[0] == 'shank' and not stepped(s, r):          # a straight hole of the shank's own outline, and a countersink for a head that is one
        b = s.bounding_box(); D = M.extrude(m3.CrossSection.even_odd([(q * f).tolist() for q in outline]), b[5] - b[2]).translate((0, 0, b[2])); disc = m3.CrossSection.circle(r * 1.001, 96); q0 = m3.CrossSection.even_odd([q.tolist() for q in outline])
        if any(((s.slice(b[2] + x * (b[5] - b[2])) ^ disc) - q0).area() > .003 * r * r for x in np.linspace(.03, .97, 24)): D = D + (s.scale((f, f, 1)) ^ M.cylinder(b[5] - b[2], r * f * 1.001, r * f * 1.001, 96).translate((0, 0, b[2])))          # a shank that is not one section all along (part round, part square)
        for up in (1, -1):
            z = cone(s, r, up)
            if z is not None: h_ = s.scale((f, f, 1)).trim_by_plane((0, 0, up), up * z); D = D + h_ + h_.translate((0, 0, .005 * up))
        return D.transform(P[:3])
    w = s.scale((f, f, 1)); b = s.bounding_box(); top, foot = [max([float(np.hypot(*np.asarray(q).T[:2]).max()) for q in s.slice(z).to_polygons()] or [0]) for z in (b[5] - .02 * (b[5] - b[2]), b[2] + .02 * (b[5] - b[2]))]
    return (w + w.translate((0, 0, .005 if top >= foot else -.005))).transform(P[:3])          # also a little out past the head, so that no film stays over a head that lies flush
def cone(s, r, up):
    "where the countersunk head at the upper (up 1) or lower end begins, or None: a head that widens steadily outward. One with a flat face under it is no countersink"
    b = s.bounding_box(); z = np.unique(np.round(np.array(s.to_mesh().vert_properties[:, 2], float), 4)); z = z[(z - (b[2] + b[5]) / 2) * up > 0][::up]; rad = lambda z: max([float(np.hypot(*np.asarray(q).T[:2]).max()) for q in s.slice(float(z)).to_polygons()] or [0]); at = None; last = r
    for k in range(len(z)):
        i, o = rad(z[k] - 1e-3 * up), rad(z[k] + 1e-3 * up)
        if o > i + .12 * r: return None
        if at is None and max(i, o) > 1.02 * r: at = z[k - 1] if k and i > 1.02 * r else z[k]
        last = max(last, i, o)
    return float(at) if at is not None and last > 1.15 * r else None
def stepped(s, r):
    "is it thinner somewhere than its shank (a shaft with a smaller threaded end, a pin with a groove)? Then no straight hole: its own shape cuts"
    b = s.bounding_box(); return any(max([float(np.hypot(*np.asarray(q).T[:2]).max()) for q in s.slice(b[2] + x * (b[5] - b[2])).to_polygons()] or [0]) < .93 * r for x in np.linspace(.04, .96, 24))
def cut(job):
    "one shape, all its tools at once"
    out = []
    for key, h, L, c in job:
        B, _ = shape(h); v0 = B.volume(); n0 = len(B.decompose()); T = [tool(a, how, c).transform(R[:3]) for a, R, how in L]; least = min(.02, .005 * v0)
        def part(T):
            "the bodies left, the chips, and what is left inside a hollow keeper (the plug in the end of a pipe, the disc in a stay sleeve), which goes too"
            Q = sorted((B - (M.batch_boolean(T, m3.OpType.Add) if len(T) > 1 else T[0])).decompose(), key=lambda q: -q.volume()); chips = [q for q in Q if q.volume() < least]; Q = [q for q in Q if q.volume() >= least]; core = []
            if len(Q) > n0:
                tb = [np.array(t.bounding_box()).reshape(2, 3) for t in T]; inside = lambda q: any((np.array(q.bounding_box()[:3]) > b[0] - .003).all() and (np.array(q.bounding_box()[3:]) < b[1] + .003).all() for b in tb)
                core = [q for q in Q[1:] if inside(q)]; Q = [q for q in Q if not any(q is k for k in core)]
            return Q, chips + core
        Q, chips = part(T); bad = {}; lost = lambda Q: 1 - sum(q.volume() for q in Q) / v0; lim = [how[1] for *_, how in L]; split = any('split' in how for *_, how in L)
        if len(Q) > n0 and not split or lost(Q) > min(lim):          # a joint that spoils the piece is a collision, and is refused: it cuts it in two, or takes more of it than its kind may
            one = [part([t])[0] for t in T]; own = [lost(q) for q in one]; keep = list(range(len(T)))
            for t in list(keep):
                if len(one[t]) > n0 and not split or own[t] > lim[t]: bad[t] = (own[t], len(one[t]) if not split else n0); keep.remove(t)
            while keep:          # what is left, all together: the greediest goes first
                Q, chips = part([T[t] for t in keep])
                if (len(Q) <= n0 or split) and lost(Q) <= max(lim[t] for t in keep): break
                t = max(keep, key=lambda t: own[t]); bad[t] = (lost(Q), len(Q) if not split else n0); keep.remove(t)
            if not keep: Q, chips = B.decompose(), []
        if not Q: out.append((key, None)); continue
        D = M.batch_boolean(Q, m3.OpType.Add) if len(Q) > 1 else Q[0]
        D = D.simplify(2e-4); g = D.to_mesh(); V, F = np.array(g.vert_properties[:, :3], np.float32), np.array(g.tri_verts, np.int32); out.append((key, (V, F, dict(v0=v0, v=D.volume(), n0=n0, n=len(Q), chips=len(chips), chip=sum(q.volume() for q in chips), bad=bad))))
    return out
def slide(job):
    "a film left across a hole: a fastening that is free in place meets, on its way out along its axis, the same thin skin all the way. What grows as it goes is no film: the bottom of a blind hole, or the head on the far side"
    out = []
    for i, b, L in job:
        B, _ = shape(b); Q = [(j, shape(a)[0].transform(R[:3]), R[:3, :3] @ inv(shape(a)[1])[:3, 2]) for j, a, R in L]; V = collections.defaultdict(dict)
        for d in (0, .02, .1, .3, -.02, -.1, -.3):
            U = M.batch_boolean([T.translate(tuple(z * d)) for _, T, z in Q], m3.OpType.Add) ^ B
            if abs(U.volume()) < 1e-6: continue
            P = [np.array(q.bounding_box()) for q in U.decompose() if abs(q.volume()) > 1e-7]
            for n, (j, T, z) in enumerate(Q):
                t = np.array(T.translate(tuple(z * d)).bounding_box())
                if any((p[:3] <= t[3:]).all() and (p[3:] >= t[:3]).all() for p in P): V[n][d] = abs((T.translate(tuple(z * d)) ^ B).volume())
        for n, v in V.items():
            g = lambda d: v.get(d, 0.); way = min((1, -1), key=lambda s: g(.3 * s))
            if g(0) > 1e-6: out.append((Q[n][0], i, 'in place', g(0), g(.02 * way), g(.1 * way), g(.3 * way)))
            elif min(g(.02 * way), g(.1 * way)) > 1e-6 and max(g(.02 * way), g(.1 * way)) < 1.5 * min(g(.02 * way), g(.1 * way)): out.append((Q[n][0], i, 'film', g(0), g(.02 * way), g(.1 * way), g(.3 * way)))
    return out
def films(jobs=None):
    "python fitup.py films: every round joint of dense/out, its fastening slid .02, .1 and .3 in out along its axis, the freer way"
    t = time.time(); S = pick.Pieces(folder=kit.OUT); U = Rules(); J = json.load(open(os.path.join(kit.OUT, 'joined.json')))['joints']; H = [digest(p['V'], p['F']) for p in S.P]; G['mesh'] = {h: (p['V'], p['F']) for h, p in zip(H, S.P)}; G['axis'], G['shank'], L = {}, {}, collections.defaultdict(list); seen = {}; n_ = 0
    for a, b, _, _, h_ in J:
        if a not in S.ix or b not in S.ix or h_ != 'shank': continue          # stays, countersunk heads, tubes and turned seats are headed over or let in: they do not come straight out
        i, j = S.ix[b], S.ix[a]; ka = H[S.src[j][0]]
        if seen.setdefault(S.src[i][0], i) != i: continue          # places of one stored solid are cut alike
        if ka not in G['axis']: A = axis(*G['mesh'][ka]); G['axis'][ka] = A; G['shank'][ka] = None if A is None else shank(*G['mesh'][ka], A)
        if G['axis'][ka] is not None: L[i].append((j, ka, inv(S.T[i]) @ S.T[j])); n_ += 1
    for i in L: G['axis'].setdefault(H[S.src[i][0]], None)
    W = sorted(((i, H[S.src[i][0]], q[x:x + 60]) for i, q in L.items() for x in range(0, len(q), 60)), key=lambda q: q[1]); say = print; say(f'  {n_} joints in {len(L)} shapes, {time.time() - t:.0f} s to read', flush=True); R = [r for q in pool(slide, [W[x:x + 10] for x in range(0, len(W), 10)], jobs or int(os.environ.get('FIT_JOBS', 4))) for r in q]; K = collections.defaultdict(dict)
    for j, i, w, *v in R: K[w, S.id[j].split('#')[0], S.id[i].split('#')[0]][j, i] = v
    n_f = sum(len(e) for k, e in K.items() if k[0] == 'film'); print(f'{n_} joints slid, {time.time() - t:.0f} s; {n_f} with a film across the hole, {sum(len(e) for e in K.values()) - n_f} share metal in place already (heads that stand in the metal; see strict.py). cu in at 0, .02, .1, .3 in out:')
    for (w, a, b), e in sorted(K.items(), key=lambda q: (q[0][0] != 'film', -max(max(v) for v in q[1].values()))): (j, i), v = max(e.items(), key=lambda q: max(q[1])); print(f'  {w:8s} {len(e):4d}  ' + ' '.join('%.6f' % x for x in v) + f'  {S.id[j]} | {S.id[i]}')
    return 1 if n_f else 0
def alike(L, reps, box):
    "the group whose tools lie as these do, to SAME of an inch at every corner of the tool"
    k = tuple(sorted((a, how) for _, a, _, how, _ in L))
    for g in reps.get(k, []):
        ok = True; left = list(range(len(g['L'])))
        for _, a, R, how, _ in L:
            q = box[a]; hit = None
            for t in left:
                _, a2, R2, how2, _ = g['L'][t]
                if a2 == a and how2 == how and abs(R2[:3, 3] - R[:3, 3]).max() < 1e-2 + 0 and np.abs((R2 - R)[:3, :3] @ q.T + (R2 - R)[:3, 3:]).max() < SAME: hit = t; break
            if hit is None: ok = False; break
            left.remove(hit)
        if ok: return g
    g = dict(L=L, at=[]); reps.setdefault(k, []).append(g); return g
def main(jobs=None, say=lambda *a: print(*a, flush=True)):
    t = time.time(); jobs = jobs or int(os.environ.get('FIT_JOBS', 4)); os.makedirs(kit.OUT, exist_ok=True); lock = open(os.path.join(kit.RAW, '.lock'), 'w'); nxt = open(os.path.join(kit.RAW, '.next'), 'w')
    try: fcntl.flock(nxt, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: fcntl.flock(nxt, fcntl.LOCK_SH); fcntl.flock(nxt, fcntl.LOCK_UN); fcntl.flock(lock, fcntl.LOCK_SH); say('  another fit-up, begun after your files were written, has taken them in'); return
    fcntl.flock(lock, fcntl.LOCK_EX); fcntl.flock(nxt, fcntl.LOCK_UN)          # one at a time, one waiting; whoever comes third is served by the one that waits
    try: C = pickle.load(open(CF, 'rb')); assert C['ver'] == VER
    except Exception: C = dict(ver=VER, axis={}, pair={}, cut={})
    S = pick.Pieces(folder=kit.RAW); H, X = pairs(S, C, jobs, say); t1 = time.time(); U = Rules(); c = U.J['clearance']; cuts, joined, refused = decide(S, H, X, U); say(f'  {len(S.id)} pieces, {len(X)} pairs share space as drawn: {len(joined)} are declared joints, {len(refused)} are not   ({time.time() - t:.0f} s)')
    box = {h: np.array([[x, y, z] for x in (V[:, 0].min(), V[:, 0].max()) for y in (V[:, 1].min(), V[:, 1].max()) for z in (V[:, 2].min(), V[:, 2].max())], float) for h, (V, F) in G['mesh'].items()}; plan = []; todo = {}; at = 0; use = set()
    for k, p in enumerate(S.P):          # places of one stored solid that are cut alike stay together
        reps = {}; whole = []; order = []; n = len(p['T'])
        for i in range(n):
            L = cuts.get(at + i)
            if not L: g = reps.setdefault(None, [dict(L=None, at=[])])[0]
            else: L = sorted(L, key=lambda q: (q[1], q[3], q[2][:3].round(2).ravel().tolist())); g = alike(L, reps, box)
            if not g['at']: order.append(g)
            g['at'].append(i)
        for g in order:
            if g['L'] is None: g['key'] = None; continue
            z = hashlib.sha1(H[k].encode()); [z.update(a.encode() + repr(how).encode() + np.round(R[:3] * 10000).astype(np.int32).tobytes()) for _, a, R, how, _ in g['L']]; z.update(repr((c, CUT)).encode()); g['key'] = z.hexdigest(); use.add(g['key'])
            if g['key'] not in C['cut']: todo[g['key']] = (g['key'], H[k], [(a, R, how) for _, a, R, how, _ in g['L']], c)
        plan.append((k, at, order)); at += n
    J_ = sorted(todo.values(), key=lambda q: -len(G['mesh'][q[1]][1]) - 40 * len(q[2])); say(f'  {len(use)} shapes to cut, {len(J_)} of them new')
    for r in pool(cut, [[q] for q in J_[:200]] + [J_[x:x + 16] for x in range(200, len(J_), 16)], jobs): C['cut'].update(r)
    out = collections.defaultdict(list); notes = []; stat = collections.Counter(); undo = {}
    for k, at, order in plan:
        p = S.P[k]; num = [int(S.id[at + i].rsplit('#', 1)[1]) for i in range(len(p['T']))]
        for g in order:
            V, F = p['V'], p['F']; r = C['cut'].get(g['key']) if g['key'] else None
            if g['key'] and r is None: notes.append(dict(what='nothing left', id=S.id[at + g['at'][0]], n=len(g['at'])))
            if r:
                V, F, q = r
                for t_ in q['bad']:
                    _, a, R, how, _ = g['L'][t_]
                    share, n_ = q['bad'][t_]
                    for i in g['at']: undo[min((abs(R2[:3, 3] - R[:3, 3]).max(), i2) for i2, a2, R2, how2, _ in cuts[at + i] if a2 == a and how2 == how)[1], at + i] = (f"it would cut the piece into {n_} bodies, was {q['n0']}, and take {100 * share:.0f} % of it" if n_ > q['n0'] else f"it would take {100 * share:.0f} % of the piece, the kind may take {100 * how[1]:.0f} %")
                stat['cut'] += len(g['at']); stat['gone'] += (q['v0'] - q['v']) * len(g['at']); stat['chips'] += q['chips'] * len(g['at'])
                if q['n'] > q['n0'] and not any('split' in how for *_, how, _ in g['L']): notes.append(dict(what=f"falls into {q['n']} bodies, was {q['n0']}", id=S.id[at + g['at'][0]], n=len(g['at'])))
                if q['v'] < .5 * q['v0'] and not any(how[1] > .9 for *_, how, _ in g['L']): notes.append(dict(what=f"loses {100 * (1 - q['v'] / q['v0']):.0f} % of itself", id=S.id[at + g['at'][0]], n=len(g['at'])))
            out[p['sub']].append(dict(name=p['name'], mat=p['mat'], node=p['node'], cut=p['cut'], tag=p['tag'], n=len(g['at']), V=V, F=F, T=p['T'][g['at']], K=np.array([num[i] for i in g['at']], np.int32)))
    refused += [(a, b, (U.R[n]['kind'], undo[a, b]), v) for a, b, n, v in joined if (a, b) in undo]; joined = [q for q in joined if q[:2] not in undo]
    for sub, Q in out.items():
        d = {'meta': np.array(json.dumps([dict({k: q[k] for k in ('name', 'mat', 'node', 'cut', 'tag', 'n')}, tri=len(q['F'])) for q in Q]))}
        for i, q in enumerate(Q): d[f'V{i}'], d[f'F{i}'], d[f'T{i}'], d[f'K{i}'] = q['V'], q['F'], q['T'], q['K']
        z = hashlib.sha1(); [z.update(np.asarray(v).tobytes()) for v in d.values()]; f = os.path.join(kit.OUT, sub + '.npz')
        if C.setdefault('wrote', {}).get(sub) == z.hexdigest() and os.path.exists(f): continue          # unchanged: its date stays, so the other tools' caches hold
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f); C['wrote'][sub] = z.hexdigest()
    for f in os.listdir(kit.OUT):
        if f.endswith('.npz') and '.tmp' not in f and f[:-4] not in out: os.remove(os.path.join(kit.OUT, f))
    C['cut'] = {k: v for k, v in C['cut'].items() if k in use}; pickle.dump(C, open(CF + '.part', 'wb'), protocol=5); os.replace(CF + '.part', CF); kinds = [f"{q['kind']}" for q in U.R]
    json.dump(dict(_='written by fitup.py: every joint that was fitted [keeper, cut piece, kind in joints.json, cu in, tool], what was refused and why, pieces that suffered', joints=[[S.id[a], S.id[b], kinds[n], round(v, 4), U.how[a, b]] for a, b, n, v in joined], refused=[[S.id[a], S.id[b], w, round(v, 4)] for a, b, w, v in refused], notes=notes, heads=[[S.id[a], S.id[b], k, round(float(h), 3)] for a, b, k, h in U.heads]), open(os.path.join(kit.OUT, 'joined.json'), 'w'))
    old = sum(len(p['F']) for p in S.P); new = sum(len(q['F']) for Q in out.values() for q in Q); say(f"  fitted: {stat['cut']} pieces cut, {stat['gone']:.0f} cu in taken out, {stat['chips']} loose chips swept up; stored solids {len(S.P)} to {sum(len(Q) for Q in out.values())}, triangles {old} to {new}; drawn {sum(len(p['F']) * len(p['T']) for p in S.P)} to {sum(len(q['F']) * q['n'] for Q in out.values() for q in Q)}")
    by = collections.Counter(kinds[n] for _, _, n, _ in joined); say('  joints: ' + ', '.join(f'{a} {b}' for a, b in by.most_common())); idle = [n for n in range(len(U.R)) if not U.met[n] and not U.R[n].get('auto')]
    names = {f'{a}/{b}' for a, b in zip(S.sub, S.name)}; hit = lambda p: any(fnmatch.fnmatchcase(n, p) for n in names); gone = [n for n in idle if not (hit(U.R[n]['a']) and hit(U.R[n]['b']))]; idle = [n for n in idle if n not in gone]
    if gone: say(f'  {len(gone)} rules name pieces that do not exist (renamed? then mend joints.json): ' + '; '.join(f"{U.R[n]['a']} | {U.R[n]['b']}" for n in gone))
    if idle: say(f'  {len(idle)} rules have nothing to do, their pieces share no space as drawn: ' + '; '.join(f"{U.R[n]['a']} | {U.R[n]['b']}" for n in idle[:12]))
    left = collections.Counter(s for i, j, _, v in refused if v > .001 for s in {S.sub[i], S.sub[j]}); say(f"  not declared, over .001 cu in, as drawn: {sum(v > .001 for *_, v in refused)} pairs; " + ', '.join(f'{a} {b}' for a, b in left.most_common()))
    if notes: say(f'  {len(notes)} shapes to look at (dense/out/joined.json, notes): ' + '; '.join(f"{q['id']} x{q['n']} {q['what']}" for q in notes[:10]))
    say(f'  fit-up {time.time() - t:.0f} s'); return S, X, U, joined, refused, notes
def test():
    "python fitup.py test: a small machine with planted faults, through the whole of fitup.py and strict.py, in a folder of its own"
    global CF; import tempfile, strict; keep = kit.RAW, kit.OUT, CF, strict.D, strict.CF; d = tempfile.mkdtemp(); kit.RAW, kit.OUT, strict.D = [os.path.join(d, q) for q in ('raw', 'out', 'fit')]; [os.makedirs(q) for q in (kit.RAW, kit.OUT, strict.D)]; CF = os.path.join(kit.RAW, '.fit.pkl'); strict.CF = os.path.join(strict.D, 'strict.pkl')
    C_ = M.cylinder; box = lambda *q: M.cube(q, True); bolt = lambda r, l: C_(l, r, r, 32) + C_(.4, 1.7 * r, 1.7 * r, 6).translate((0, 0, l)); at = lambda s, x: s.translate((x, 0, 0)); g = lambda s: (np.array(s.to_mesh().vert_properties[:, :3], np.float32), np.array(s.to_mesh().tri_verts, np.int32))
    P = [('deck', box(4, 4, 1), 60), ('flush rivet', C_(2, .4, .4, 32).translate((0, 0, -1.6)) + C_(.3, .4, .7, 32).translate((0, 0, .2)) + C_(.3, .7, .7, 16).translate((0, 0, -1.6)), 60),          # countersunk above, button head below: taken
         ('plate', box(4, 4, 1), 0), ('good bolt', bolt(.5, 2).translate((0, 0, -1.5)), 0),                                           # a hole: taken
         ('swallowed plate', box(1.3, 1.3, 1), 10), ('greedy bolt', bolt(.6, 2).translate((0, 0, -1.5)), 10),                          # the bolt takes 67 % of it: refused
         ('split clip', box(.25, 6, .25), 20), ('split bolt', bolt(.3, 2).translate((0, 0, -1)), 20),                                 # cut in two, only 10 % gone: refused
         ('crowded plate', box(3.4, 1.2, 1), 30)] + [('crowd bolt', C_(2, .45, .45, 32).translate((x, 0, -1)), 30) for x in (-1.1, 0, 1.1)] + [   # each 16 %, together 47 %: one refused, two stay
         ('solid nut', C_(1, .866, .866, 6), 40), ('nut bolt', bolt(.5, 3).translate((0, 0, -1)), 40),                                 # a nut drawn without its hole: taken
         ('sheet rivet', C_(3, .41, .41, 32).translate((0, 0, -1.5)), 70), ('stray stud', C_(3, .375, .375, 32).translate((0, 0, -1)), 70),      # a stud on a rivet's axis: no thread, refused
         ('casting', box(2, 2, 2), 50), ('other casting', box(2, 2, 2).translate((1, 0, 0)), 50)]                                    # nobody's joint: refused
    Q = [(n, g(at(s, x))) for n, s, x in P]; z = {'meta': np.array(json.dumps([dict(name=n, mat='steel', node='body', cut=None, tag=None, n=1, tri=len(F)) for n, (V, F) in Q]))}
    for i, (n, (V, F)) in enumerate(Q): z[f'V{i}'], z[f'F{i}'], z[f'T{i}'] = V, F, np.eye(4)[None]
    np.savez(os.path.join(kit.RAW, 'test.npz'), **z); S, X, U, joined, refused, notes = main(1); S2, X2 = strict.run(jobs=1); left = sorted(tuple(sorted((S2.name[i], S2.name[j]))) for i, j in X2); ok = left == sorted(tuple(sorted(q)) for q in (('swallowed plate', 'greedy bolt'), ('split clip', 'split bolt'), ('crowded plate', 'crowd bolt'), ('sheet rivet', 'stray stud'), ('casting', 'other casting')))
    [print('  refused:', S.id[i], '|', S.id[j], '|', w, round(v, 3)) for i, j, w, v in refused]; print('left in strict:', left); print('PASS' if ok and len(joined) == 5 else 'FAIL'); kit.RAW, kit.OUT, CF, strict.D, strict.CF = keep; return 0 if ok and len(joined) == 5 else 1
if __name__ == '__main__': sys.exit(films() if sys.argv[1:] == ['films'] else test() if sys.argv[1:] == ['test'] else main() and 0)
