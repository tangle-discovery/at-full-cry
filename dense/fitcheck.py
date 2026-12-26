#!/usr/bin/env python
"""The fitter.  Puts all of dense/out/*.npz together and says what floats and what passes through what.
    . ~/shop/env.sh; python slot.py geo python fitcheck.py --focus rods [--sub rods,frame] [--n 15]
Points are laid over every piece (its corners and about one point to each half inch of skin) and each is measured against the pieces near it: distance, and inside or outside.
  floats    a piece, or a small group, that nothing of the engine comes within .1 in of.  With the distance to the nearest thing.
  passes    pieces that stand deeper than .1 in inside another.  Bolts, studs, rivets and pins in an undrilled hole are counted apart: they cannot be seen.
Limits: the pose of the photograph, one crank position; a thin piece can pass between points."""
import sys, os, re, json, hashlib, pickle, time, argparse, collections, numpy as np, numba as nb, finish
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit
FAST = re.compile(r'\b(\w*bolt|stud|rivet|nut|pin|cotter|screw|washer|dowel|key|wire|stay|plug|ferrule)s?\b')
TOUCH, DEEP = .1, .1

# ---- a tree of boxes over the triangles of one mesh, and the nearest point on it with its side
@nb.njit(cache=True)
def grow(lo, hi, leaf):
    c = (lo + hi) / 2; m_ = len(lo); idx = np.arange(m_); N = 4 * m_ // leaf + 8; L = np.empty((N, 3)); H = np.empty((N, 3)); A = np.zeros(N, np.int64); B = np.zeros(N, np.int64); S = np.empty((200, 3), np.int64); n = 1; top = 1; S[0] = (0, 0, m_)
    while top:
        top -= 1; k, a, b = S[top]
        for x in range(3): L[k, x] = lo[idx[a:b], x].min(); H[k, x] = hi[idx[a:b], x].max()
        if b - a <= leaf: A[k] = a; B[k] = -b; continue
        ax = 0
        for x in range(1, 3):
            if H[k, x] - L[k, x] > H[k, ax] - L[k, ax]: ax = x
        s = idx[a:b].copy(); idx[a:b] = s[np.argsort(c[s, ax])]; q = (a + b) // 2; A[k] = n; B[k] = n + 1; S[top] = (n, a, q); S[top + 1] = (n + 1, q, b); top += 2; n += 2
    return L[:n].copy(), H[:n].copy(), A[:n].copy(), B[:n].copy(), idx
def tree(V, F, leaf=6): T = V[F].astype(np.float64); L, H, A, B, idx = grow(T.min(1), T.max(1), leaf); return L, H, A, B, T[idx].copy()
@nb.njit(cache=True)
def near(px, py, pz, L, H, A, B, T, cap, st):
    """squared distance to the nearest triangle (at most cap) and the sign there: +1 outside, -1 inside"""
    n = 1; st[0] = 0; best = cap; s0 = 0.; sb = -1.
    while n:
        n -= 1; k = st[n]; d = 0.
        q = L[k, 0] - px if px < L[k, 0] else px - H[k, 0] if px > H[k, 0] else 0.; d += q * q
        q = L[k, 1] - py if py < L[k, 1] else py - H[k, 1] if py > H[k, 1] else 0.; d += q * q
        q = L[k, 2] - pz if pz < L[k, 2] else pz - H[k, 2] if pz > H[k, 2] else 0.; d += q * q
        if d > best * 1.000001 + 1e-12: continue
        if B[k] >= 0:
            l, r_ = A[k], B[k]; x = (L[l, 0] + H[l, 0]) / 2 - px; y = (L[l, 1] + H[l, 1]) / 2 - py; z = (L[l, 2] + H[l, 2]) / 2 - pz; u = (L[r_, 0] + H[r_, 0]) / 2 - px; v = (L[r_, 1] + H[r_, 1]) / 2 - py; w = (L[r_, 2] + H[r_, 2]) / 2 - pz
            if x * x + y * y + z * z < u * u + v * v + w * w: st[n] = r_; st[n + 1] = l
            else: st[n] = l; st[n + 1] = r_
            n += 2; continue
        for t in range(A[k], -B[k]):
            ax, ay, az = T[t, 0, 0], T[t, 0, 1], T[t, 0, 2]; bx, by, bz = T[t, 1, 0] - ax, T[t, 1, 1] - ay, T[t, 1, 2] - az; cx, cy, cz = T[t, 2, 0] - ax, T[t, 2, 1] - ay, T[t, 2, 2] - az; x, y, z = px - ax, py - ay, pz - az
            d1 = bx * x + by * y + bz * z; d2 = cx * x + cy * y + cz * z; bb = bx * bx + by * by + bz * bz; bc = bx * cx + by * cy + bz * cz; cc = cx * cx + cy * cy + cz * cz; d3 = d1 - bb; d4 = d2 - bc; d5 = d1 - bc; d6 = d2 - cc; vc = d1 * d4 - d3 * d2; vb = d5 * d2 - d1 * d6; va = d3 * d6 - d5 * d4
            if d1 <= 0 and d2 <= 0: v = 0.; w = 0.
            elif d3 >= 0 and d4 <= d3: v = 1.; w = 0.
            elif d6 >= 0 and d5 <= d6: v = 0.; w = 1.
            elif vc <= 0 and d1 >= 0 and d3 <= 0: v = d1 / (d1 - d3) if d1 != d3 else 0.; w = 0.
            elif vb <= 0 and d2 >= 0 and d6 <= 0: w = d2 / (d2 - d6) if d2 != d6 else 0.; v = 0.
            elif va <= 0 and d4 - d3 >= 0 and d5 - d6 >= 0: w = (d4 - d3) / ((d4 - d3) + (d5 - d6)) if (d4 - d3) + (d5 - d6) else 0.; v = 1. - w
            else:
                u = va + vb + vc
                if u == 0: continue
                v = vb / u; w = vc / u
            rx = x - bx * v - cx * w; ry = y - by * v - cy * w; rz = z - bz * v - cz * w; e = rx * rx + ry * ry + rz * rz
            if e <= best * 1.000001 + 1e-12:
                nx = by * cz - bz * cy; ny = bz * cx - bx * cz; nz = bx * cy - by * cx; nn = np.sqrt(nx * nx + ny * ny + nz * nz)
                if nn < 1e-12: continue
                g = (rx * nx + ry * ny + rz * nz) / nn; g_ = abs(g)
                if e < best * .999999 - 1e-12 or g_ > sb: sb = g_; s0 = g          # of triangles equally near, the one most square to the point gives the side
                best = min(best, e)
    return best, (1. if s0 >= 0 else -1.)
@nb.njit(cache=True)
def measure(Q, L, H, A, B, T, cap):
    d = np.empty(len(Q)); s = np.empty(len(Q)); st = np.empty(256, np.int64)
    for i in range(len(Q)): d[i], s[i] = near(Q[i, 0], Q[i, 1], Q[i, 2], L, H, A, B, T, cap, st)
    return d, s
@nb.njit(cache=True)
def meets(Q, L, H, A, B, T, cap):
    "does any point come within the square root of cap of the skin, or lie inside?  stops at the first that does"
    st = np.empty(256, np.int64)
    for i in range(len(Q)):
        if near(Q[i, 0], Q[i, 1], Q[i, 2], L, H, A, B, T, cap, st)[0] < cap * .999: return True
    return near(Q[0, 0], Q[0, 1], Q[0, 2], L, H, A, B, T, 1e9, st)[1] < 0
@nb.njit(cache=True)
def pairs(lo, hi, order, tol):
    out = []; n = len(order)
    for i in range(n):
        a = order[i]
        for j in range(i + 1, n):
            b = order[j]
            if lo[b, 0] > hi[a, 0] + tol: break
            if lo[b, 1] <= hi[a, 1] + tol and lo[a, 1] <= hi[b, 1] + tol and lo[b, 2] <= hi[a, 2] + tol and lo[a, 2] <= hi[b, 2] + tol: out.append((a, b))
    return out
def skin(V, F, rng):
    T = V[F]; n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); a = np.linalg.norm(n, axis=1) / 2; k = int(np.clip(a.sum() / .25, 150, 6000)); i = rng.choice(len(F), k, p=a / a.sum()); r = rng.random((k, 2)); f = r.sum(1) > 1; r[f] = 1 - r[f]
    c = T.mean(1); c = c[rng.choice(len(c), min(len(c), 1200), replace=False)]; v = V if len(V) <= 1500 else V[rng.choice(len(V), 1500, replace=False)]
    return np.vstack([T[i, 0] + (T[i, 1] - T[i, 0]) * r[:, :1] + (T[i, 2] - T[i, 0]) * r[:, 1:], v, c])
FIT = re.compile(r'bush|brass|bearing|liner|joint|gasket|packing|swab|union|coupling|collar|clip|clamp|sleeve|thread|babbitt|\bring\b|tyre|tire|lagging', re.I)          # made to sit tight in or on another: a shallow overlap is the fit itself
LOOSE = ('coal', 'fire', 'soot'); LOOSEN = re.compile(r'^(ash|clinker|cinders?|embers?|sand|coal,|(glowing|broken) coal)(?![a-z])(?! ?pan| ?pit| ?trap| ?pipe| ?box| ?dome| ?hook| ?hoe)', re.I)
CF = os.path.expanduser('~/render/fit_cache2.pkl')
fast = lambda n: bool(FAST.search(n.lower()))
def hull(V):
    "only the outermost corners: they give the same box however the piece is turned"
    try: from scipy.spatial import ConvexHull; return V[ConvexHull(V).vertices]
    except Exception: return V
PIPE = re.compile(r'\b(pipe|hose|conduit|cable)(,.*| \d+|s)?$', re.I); OPENEND = re.compile(r'drain|overflow|waste|tail|vent|exhaust|drip|blow-?down|sprinkler|sand pipe|syphon|open', re.I)
def tips(V, F):
    "the two ends of a long bent piece: middle, radius and a ring of points of each"
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra; from scipy.spatial import cKDTree
    u, i = np.unique(np.round(V, 3), axis=0, return_inverse=True); f = i.reshape(-1)[F]; e = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); e = np.vstack([e, cKDTree(u).query_pairs(.6, output_type='ndarray')]) if len(u) < 4000 else e; e = np.unique(np.sort(e[e[:, 0] != e[:, 1]], axis=1), axis=0); g = coo_matrix((np.linalg.norm(u[e[:, 0]] - u[e[:, 1]], axis=1) + 1e-9, (e[:, 0], e[:, 1])), shape=(len(u),) * 2).tocsr(); g = g.maximum(g.T)
    a = int(np.nan_to_num(dijkstra(g, indices=0), posinf=0).argmax()); da = np.nan_to_num(dijkstra(g, indices=a), posinf=0); b = int(da.argmax()); db = np.nan_to_num(dijkstra(g, indices=b), posinf=0); L = da[b]; out = []
    for d in (da, db):          # the far corner of each end, then all corners about level with it
        x = int(d.argmin()); near_ = u[d < min(L * .2, 6)]; w = u[int(np.argmin(np.abs(d - min(L * .25, 8))))] - u[x]; w /= max(1e-9, np.linalg.norm(w)); q = near_[(near_ - u[x]) @ w < .3]; c = q.mean(0); out.append((c, float(np.linalg.norm(q - c, axis=1).max()), q[:: max(1, len(q) // 24)]))
    return L, out
def _do(c): return _WORK(c)
class Machine:
    """All pieces, kept between turns; only files that have changed are read again, and only pairs not met before are measured."""
    def __init__(s, folder=None):
        s.folder = folder or kit.OUT; s.when = {}; s.sub = {}
        try: s.C = pickle.load(open(CF, 'rb'))
        except Exception: s.C = {}
    def files(s): return {f[:-4]: os.stat(os.path.join(s.folder, f)).st_mtime for f in sorted(os.listdir(s.folder)) if f.endswith('.npz') and '.tmp' not in f}
    def load(s, only=None):
        now = {k: t for k, t in s.files().items() if not only or k in only}; changed = [k for k, t in now.items() if s.when.get(k) != t]
        for k in list(s.sub):
            if k not in now: del s.sub[k], s.when[k]
        for k in changed:
            Q = []
            for p in kit.load_all([k], s.folder):
                V = p['V'].astype(float); T = p['T'].astype(float); lo = np.empty((len(T), 3)); hi = lo.copy(); U = hull(V) if len(T) > 3 and len(V) > 60 else V
                for i, t in enumerate(T): W = U @ t[:3, :3].T + t[:3, 3]; lo[i], hi[i] = W.min(0), W.max(0)
                p.update(V=V, T=T, lo=lo, hi=hi, sha=hashlib.md5(np.round(V, 4).tobytes() + p['F'].tobytes()).digest()[:10], loose=p['mat'] in LOOSE or bool(LOOSEN.search(p['name'])) or p['name'].endswith('(cut face)')); Q.append(p)
            s.sub[k] = Q; s.when[k] = now[k]
        return changed
    def judge(s, focus=None, breath=None, contacts=False, say=print):
        """measure what is new, then say what floats and what passes through what, for the whole machine"""
        t0 = time.time(); rng = np.random.default_rng(1737); P = [p for q in s.sub.values() for p in q]; C = s.C; count = collections.Counter(); kinds = collections.defaultdict(set)
        fin = [f"{p['sub']}/{p['name']}" for p in P]; isfin = [bool(finish.of(q)) for q in fin]          # paint, marks, films (finish.json): no pieces. They may lie in their host and hold nothing together
        for p, x in zip(P, fin):
            if finish.part(x): count[p['sub']] += len(p['T']); kinds[p['sub']].add(p['name'])
        K = np.concatenate([np.full(len(p['T']), k) for k, p in enumerate(P)]); T = np.concatenate([p['T'] for p in P]); lo = np.concatenate([p['lo'] for p in P]); hi = np.concatenate([p['hi'] for p in P]); inv = np.linalg.inv(T); n = len(K); loose = np.array([p['loose'] for p in P])[K]; size = np.prod(np.maximum(hi - lo, .05), axis=1); dad = np.arange(n)
        def root(i):
            while dad[i] != i: dad[i] = dad[dad[i]]; i = dad[i]
            return i
        pr = np.array(pairs(lo, hi, np.argsort(lo[:, 0]), TOUCH), np.int64).reshape(-1, 2); pr = pr[~(loose[pr[:, 0]] & loose[pr[:, 1]])]
        if focus: f = np.array([p['sub'] in focus for p in P])[K]; pr = pr[f[pr[:, 0]] | f[pr[:, 1]]]; o = np.where(~f)[0]; dad[o] = o[0] if len(o) else 0
        if contacts: pr = pr[(lo[pr, 1] < -4).all(1)]          # for the cut set: only the near side is asked about
        w = size[pr[:, 0]] > size[pr[:, 1]]; pr[w] = pr[w][:, ::-1]; R = np.round(np.einsum('nij,njk->nik', inv[pr[:, 1]], T[pr[:, 0]])[:, :3] + 0., 3).astype(np.float32) + 0.; sha = [p['sha'] for p in P]
        ks = [(sha[K[i]], sha[K[j]], r.tobytes()) for (i, j), r in zip(pr, R)]; todo = {}; [todo.setdefault(k, p) for k, p in zip(ks, pr) if k not in C]; todo = sorted(todo.items(), key=lambda q: (K[q[1][1]], q[1][1], K[q[1][0]])); say(f'{n} pieces, {len(pr)} pairs near, {len(todo)} to measure; {time.time() - t0:.0f} s', flush=True)
        TR, SK, WS = {}, {}, {}
        def tr(k):
            if k not in TR:
                if len(TR) > 400: TR.clear()
                TR[k] = tree(P[k]['V'], P[k]['F'])
            return TR[k]
        def sk(k):
            if k not in SK:
                if len(SK) > 1500: SK.clear()
                SK[k] = skin(P[k]['V'], P[k]['F'], np.random.default_rng(int.from_bytes(P[k]['sha'], 'little'))); SK[k] = SK[k][::3] if fa[k] and len(SK[k]) > 900 else SK[k]
            return SK[k]
        def hit(i, j, cap, quick=False):          # points of i against the skin of j
            if i in WS: W, ax = WS[i]
            else:
                W = sk(K[i]) @ T[i, :3, :3].T + T[i, :3, 3]; ax = int((hi[i] - lo[i]).argmax()); W = W[W[:, ax].argsort()]
                if len(W) > 400:
                    if len(WS) > 40: WS.clear()
                    WS[i] = W, ax
            x0, x1 = np.searchsorted(W[:, ax], (lo[j, ax] - cap, hi[j, ax] + cap)); W = W[x0:x1]; W = W[((W > lo[j] - cap) & (W < hi[j] + cap)).all(1)]
            if not len(W): return 9., 0., None
            if quick: return meets(np.ascontiguousarray(W @ inv[j, :3, :3].T + inv[j, :3, 3]), *tr(K[j]), cap * cap)
            Q = W @ inv[j, :3, :3].T + inv[j, :3, 3]; d, g = measure(np.ascontiguousarray(Q), *tr(K[j]), 1.); d = np.sqrt(d); q = np.where(g < 0, d, 0.); w = int(q.argmax()); return float(d.min()), float(q[w]), W[w]
        fa = [fast(p['name']) for p in P]; t1 = time.time()
        def one_pair(i, j):
            fi, fj = fa[K[i]], fa[K[j]]; one = hit(j, i, TOUCH, True) if fj and not fi else hit(i, j, TOUCH, True); d, q, w = 9., 0., None
            if one is True and (fi or fj): d = 0.          # a fastening is only asked whether it touches
            elif one is True or hit(j, i, TOUCH, True) is True:
                if fi and fj: d = 0.
                elif not (fi or fj):
                    d, q, w = hit(i, j, TOUCH)
                    if q < DEEP:
                        d2, q2, w2 = hit(j, i, TOUCH); d = min(d, d2)
                        if q2 > q: q, w = q2, w2
            return (d, q, None if w is None else inv[j, :3, :3] @ w + inv[j, :3, 3], None)
        global _WORK; _WORK = lambda c: [(k, one_pair(i, j)) for k, (i, j) in c]; WJ = int(os.environ.get('FIT_JOBS', 4))          # several processors; the pairs are the same and so is what is asked of each
        if len(todo) > 1500 and WJ > 1:
            import multiprocessing as mp; z = max(200, len(todo) // (WJ * 8)); near(0., 0., 0., *tree(P[0]['V'], P[0]['F']), 1., np.empty(256, np.int64)); done = 0
            with mp.get_context('fork').Pool(WJ) as pool:
                for r in pool.imap_unordered(_do, [todo[i:i + z] for i in range(0, len(todo), z)]):
                    C.update(r); done += len(r)
            say(f'   {done} pairs measured by {WJ} processes, {time.time() - t1:.0f} s', flush=True)
        else: C.update(_WORK(todo))
        if breath: breath()
        import manifold3d as m3; SO = {}
        def solid(k):
            if k not in SO:
                if len(SO) > 300: SO.clear()
                SO[k] = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(P[k]['V'], np.float32), tri_verts=np.ascontiguousarray(P[k]['F'], np.uint32)))
            return SO[k]
        deep = {}
        for (i, j), k in zip(pr, ks):
            d, q, w, v = C[k]
            fi_, fj_ = isfin[K[i]], isfin[K[j]]; host = (fi_ or fj_) and (finish.lies(fin[K[i]], fin[K[j]]) or finish.lies(fin[K[j]], fin[K[i]]))
            if (d <= TOUCH or q > .02) and not (loose[i] or loose[j]) and (host or not (fi_ or fj_)): dad[root(i)] = root(j)
            if q <= DEEP or contacts or host: continue
            A, B = P[K[i]], P[K[j]]
            if fa[K[i]] or fa[K[j]] or q < .25 and (FIT.search(A['name']) or FIT.search(B['name'])) or (A['loose'] or B['loose']) and q < .4: continue
            if v is None:          # the shared volume, exactly
                try: X = solid(K[i]).transform((inv[j] @ T[i])[:3]) ^ solid(K[j]); v = X.volume(); v = (round(v, 3), round(100 * v / max(1e-9, min(solid(K[i]).volume(), solid(K[j]).volume())), 1), [round(float(e), 2) for e in np.add(X.bounding_box()[:3], X.bounding_box()[3:]) / 2] if v > 0 else None)
                except Exception: v = (0., 0., None)
                C[k] = (d, q, w, v)
            if v[0] < .05 or v[1] < 2 and v[0] < 3: continue
            at = T[j, :3, :3] @ (w if w is not None else v[2]) + T[j, :3, 3]; kk = tuple(sorted(((A['sub'], A['name']), (B['sub'], B['name'])))); moves = (A['node'] or '') != (B['node'] or ''); e = deep.get(kk); z = min(q, 1.) * v[0] ** .5 * (3 if moves else 1)
            if e is None: e = deep[kk] = dict(a='/'.join(kk[0]), b='/'.join(kk[1]), n=0, score=-1.)
            e['n'] += 1
            if z > e['score']: e.update(score=round(z, 3), depth=round(q, 2), volume=v[0], percent=v[1], at=np.round(at, 1).tolist(), moves=moves)
        re_ = s.__dict__.setdefault('again', set())
        for (i, j), k in zip(pr, ks):          # what seems loose is measured once more, with points all over it, before it is called so
            if C[k][0] <= TOUCH or k in re_ or loose[i] or loose[j] or root(i) == root(j): continue
            if (isfin[K[i]] or isfin[K[j]]) and not (finish.lies(fin[K[i]], fin[K[j]]) or finish.lies(fin[K[j]], fin[K[i]])): continue
            re_.add(k)
            if hit(i, j, TOUCH, True) is True or hit(j, i, TOUCH, True) is True: C[k] = (0.,) + tuple(C[k][1:]); dad[root(i)] = root(j)
        s.keep(); g = collections.defaultdict(list); r0 = None
        for i in np.where(loose)[0]: r0 = root(i) if r0 is None else r0; dad[root(i)] = r0          # coal, ash and embers lie where they fall
        [g[root(i)].append(i) for i in range(n)]; G = sorted(g.values(), key=len, reverse=True); main = np.where(~loose)[0]; G = [q for q in G if not (loose[q[0]] and loose[q].all())]
        if focus: G.sort(key=lambda q: f[q].all())
        if contacts: at = [(p['sub'], k, i) for q in s.sub.values() for k, p in enumerate(q) for i in range(len(p['T']))]; s.groups = [[at[i] for i in q] for q in G[1:]]; return
        fl = {}
        for q in sorted(G[1:], key=len, reverse=True):          # a group that hangs together but touches nothing else is one fault, named by its biggest piece
            q = np.array(q); b = max(q, key=lambda i: (not fast(P[K[i]]['name']), size[i])); p = P[K[b]]; k = (p['sub'], p['name'], len(q))
            if k in fl: fl[k]['times'] += 1; continue
            e = fl[k] = dict(sub=p['sub'], name=p['name'], n=len(q), times=1, gap=None, nearest=None, at=np.round((lo[b] + hi[b]) / 2, 1).tolist(), size=np.round(hi[b] - lo[b], 1).tolist())
            if len(fl) > 400: continue
            o = np.setdiff1d(main, q); q_ = q[np.argsort(-size[q])[:150]]; gap = np.sqrt((np.maximum(0, np.maximum(lo[o][None] - hi[q_][:, None], lo[q_][:, None] - hi[o][None])) ** 2).sum(2)); best = (9e9, None)
            for x in np.argpartition(gap, min(12, gap.size - 1), axis=None)[:12]:
                r_, c = np.unravel_index(x, gap.shape); u, v = q_[r_], o[c]
                if gap[r_, c] > best[0]: continue
                for i, j in ((u, v), (v, u)):
                    W = sk(K[i]) @ T[i, :3, :3].T + T[i, :3, 3]; d, _ = measure(np.ascontiguousarray(W @ inv[j, :3, :3].T + inv[j, :3, 3]), *tr(K[j]), 1e6); d = float(np.sqrt(d.min()))
                    if d < best[0]: best = (d, P[K[v]]['sub'] + '/' + P[K[v]]['name'])
            e['gap'] = round(best[0], 2); e['nearest'] = best[1]; e['held'] = best[0] <= TOUCH + .006          # measured with all its points it does touch
        fl = {k: e for k, e in fl.items() if not e.pop('held', False)}; openends = []; TI = s.__dict__.setdefault('TI', {})
        for k, p in enumerate(P):          # a pipe has to end in something
            if not PIPE.search(p['name']) or OPENEND.search(p['name']) or p['loose'] or focus and p['sub'] not in focus: continue
            if p['sha'] not in TI:
                try: TI[p['sha']] = tips(p['V'], p['F'])
                except Exception: TI[p['sha']] = (0, [])
            L, E = TI[p['sha']]
            for i in np.where(K == k)[0]:
                for c, r, q in E:
                    if L < 8 * r: continue
                    W = np.vstack([c, q]) @ T[i, :3, :3].T + T[i, :3, 3]; c_ = W[0]; near_ = np.where(((lo < c_ + r + 1.5) & (hi > c_ - r - 1.5)).all(1) & (np.arange(n) != i))[0]; best = (9., None)
                    for j in near_[np.argsort(-size[near_])][:60]:
                        d, g_ = measure(np.ascontiguousarray(W @ inv[j, :3, :3].T + inv[j, :3, 3]), *tr(K[j]), 4.); d = float(np.where(g_ < 0, 0, np.sqrt(d)).min())
                        if d < best[0]: best = (d, P[K[j]]['sub'] + '/' + P[K[j]]['name'])
                        if d < .3: break
                    if best[0] > .3: openends.append(dict(sub=p['sub'], name=p['name'], at=np.round(c_, 1).tolist(), gap=round(best[0], 2) if best[1] else None, nearest=best[1]))
        say(f'{len(openends)} pipe ends lead nowhere')
        say(f'{len(deep)} kinds of pass-through, {sum(e["n"] * e["times"] for e in fl.values())} pieces float in {sum(e["times"] for e in fl.values())} groups; {time.time() - t0:.0f} s', flush=True)
        return dict(_='written by fitcheck.py; the pose of the photograph; inches', files={k: time.strftime('%H:%M:%S', time.gmtime(t)) for k, t in s.when.items()}, pieces=dict(count), kinds={k: len(v) for k, v in kinds.items()}, floats=list(fl.values()), openends=openends, passes=sorted(deep.values(), key=lambda e: -e['score']))
    def keep(s):
        try: old = pickle.load(open(CF, 'rb')); old.update(s.C); s.C = old          # another run may have saved in the meantime
        except Exception: pass
        if len(s.C) > 2500000: s.C = dict(list(s.C.items())[-2000000:])
        pickle.dump(s.C, open(CF + f'.{os.getpid()}', 'wb')); os.replace(CF + f'.{os.getpid()}', CF)
def lines(rep, s, n=30, least=.05):
    """one subsystem's page: what to mend first, and the command that shows it"""
    F = sorted([f for f in rep['floats'] if f['sub'] == s], key=lambda f: -(f['n'] * f['times']) ** .5 * max(.2, min(5, f['gap'] or 1))); X = [x for x in rep['passes'] if x['volume'] >= least and (x['a'].startswith(s + '/') or x['b'].startswith(s + '/'))]
    def view(at, subs, k): y = at[1]; return f"./view.sh ~/render/fit/{s}_{k}.png {','.join(sorted(set(subs)))} {-60 if y < 0 else 60} 15 900 {':'.join(f'{v - 14:.0f}' for v in at)} {':'.join(f'{v + 14:.0f}' for v in at)} cut=y:{y:.1f}"
    L = [f"{s}: {rep['pieces'].get(s, 0):,} pieces, {rep['kinds'].get(s, 0)} kinds. {len(X)} kinds of pass-through, {sum(f['n'] * f['times'] for f in F)} pieces floating in {sum(f['times'] for f in F)} groups.", f"Judged {time.strftime('%H:%M:%S', time.gmtime())} UTC; {s}.npz was saved at {rep['files'].get(s)}. Other files: " + ', '.join(f'{k} {t}' for k, t in rep['files'].items() if k != s) + '.', f'Places in inches, engine frame. Fastenings in their holes, threads, tight fits under 1/4 in and loose coal are left out{', and here also everything under ' + str(least) + ' cu in' if least > .05 else ''}. Moving parts are judged in the pose of the photograph only; MOVES marks two pieces that move against each other.', '', 'RUN THROUGH EACH OTHER, worst first' if X else 'Nothing runs through anything else.']
    for k, x in enumerate(X[:n], 1): L += [f"{k:2d}. {x['a']}  <->  {x['b']}" + (f"  ({x['n']} places)" if x['n'] > 1 else '') + ('  MOVES' if x['moves'] else ''), f"    {x['volume']} cu in, {x['percent']} % of the smaller, {x['depth']}{' or more' if x['depth'] >= 1 else ''} in deep, at {x['at']}", '    ' + view(x['at'], (x['a'].split('/')[0], x['b'].split('/')[0]), k)]
    if len(X) > n: L.append(f'    ... and {len(X) - n} smaller')
    L += ['', 'HELD BY NOTHING (no contact with any neighbour, not even through a bolt; the nearest thing is more than .1 in off)' if F else 'Nothing floats.']
    for k, f in enumerate(F[:n], 1): L += [f"{k:2d}. {f['name']}, size {f['size']}" + (f", with {f['n'] - 1} pieces fixed to it" if f['n'] > 1 else '') + (f", {f['times']} times" if f['times'] > 1 else ''), f"    {f['gap']} in from {f['nearest']}, at {f['at']}", '    ' + view(f['at'], (s, (f['nearest'] or s + '/').split('/')[0]), f'f{k}')]
    if len(F) > n: L.append(f'    ... and {len(F) - n} more')
    E = [e for e in rep.get('openends', []) if e['sub'] == s]; L += ['', f'PIPE ENDS THAT LEAD NOWHERE ({len(E)}); drains and exhausts are left out' if E else 'Every pipe ends in something.']
    for k, e in enumerate(E[:n], 1): L += [f"{k:2d}. {e['name']}, end at {e['at']}: " + (f"{e['gap']} in from {e['nearest']}" if e['nearest'] else 'nothing within 2 in'), '    ' + view(e['at'], (s,), f'e{k}').rsplit(' cut=', 1)[0]]
    return '\n'.join(L) + '\n'
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--sub', default=''); ap.add_argument('--focus', default='', help='one subsystem against all the rest'); ap.add_argument('--folder', default=None); ap.add_argument('--n', type=int, default=15); ap.add_argument('--out', default=os.path.join(HERE, 'fit.json')); ap.add_argument('--threads', help='no longer used'); a = ap.parse_args()
    M = Machine(a.folder); M.load(a.sub.split(',') if a.sub else None); rep = M.judge(set(a.focus.split(',')) if a.focus else None); json.dump(rep, open(a.out, 'w'), indent=1)
    for s in (a.focus.split(',') if a.focus else M.sub): print('\n' + lines(rep, s, a.n))
if __name__ == '__main__': main()
