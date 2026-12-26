"""Bodies of revolution that run along x inside a round zone of the grid: piston with its rods, piston valve. At every step the exact volume and openings they leave, cell by cell.
The body is a profile: radius against x from its own middle; where the profile reaches the zone's wall it seals (a ring), and nothing passes.  pos(t): place of its middle."""
import numpy as np, warp as wp
f = wp.float32
@wp.func
def at(T: wp.array2d(dtype=f), c: wp.int32, u: f):          # table read with straight lines, held at its ends with the last slope 0/1 by construction
    n = T.shape[1]; q = wp.clamp(u, 0., f(n) - 1.001); i = wp.int32(q); w = q - f(i); return T[c, i] * (1. - w) + T[c, i + 1] * w
@wp.kernel
def k_vol(cell: wp.array(dtype=wp.int32), col: wp.array(dtype=wp.int32), xl: wp.array(dtype=f), V0: wp.array(dtype=f), h: f, T: wp.array2d(dtype=f), o: f, pit: f, a2: f, V: wp.array(dtype=f)):
    k = wp.tid(); u = (xl[k] - o) / pit; c = col[k]; s = at(T, c, u + h / pit) - at(T, c, u); v = V0[k] - s * pit * a2
    if v < 1e-4 * V0[k]: v = 0.
    V[cell[k]] = v
@wp.kernel
def k_x(face: wp.array(dtype=wp.int32), col: wp.array(dtype=wp.int32), x: wp.array(dtype=f), A0: wp.array(dtype=f), T: wp.array2d(dtype=f), o: f, pit: f, a2: f, A: wp.array(dtype=f)):
    k = wp.tid(); u = (x[k] - o) / pit; v = A0[k] - (at(T, col[k], u + .5) - at(T, col[k], u - .5)) * a2
    if v < 1e-4 * A0[k]: v = 0.          # rounding must not leave a crack: cells share across any opening
    A[face[k]] = v
@wp.kernel
def k_side(face: wp.array(dtype=wp.int32), col: wp.array(dtype=wp.int32), xa: wp.array(dtype=f), xb: wp.array(dtype=f), A0: wp.array(dtype=f), T: wp.array2d(dtype=f), o: f, pit: f, A: wp.array(dtype=f)):
    k = wp.tid(); w = xb[k] - xa[k]; s = (at(T, col[k], (xb[k] - o) / pit) - at(T, col[k], (xa[k] - o) / pit)) * pit / w; v = 1. - s
    if v < 1e-4: v = 0.
    A[face[k]] = A0[k] * v
@wp.kernel
def k_ring(face: wp.array(dtype=wp.int32), xa: wp.array(dtype=f), xb: wp.array(dtype=f), A0: wp.array(dtype=f), r0: wp.array(dtype=f), r1: wp.array(dtype=f), p: f, half: wp.array(dtype=wp.int32), scale: wp.vec2, A: wp.array(dtype=f)):
    k = wp.tid(); w = xb[k] - xa[k]; v = w
    for i in range(r0.shape[0]): v = v - wp.max(0., wp.min(xb[k], r1[i] + p) - wp.max(xa[k], r0[i] + p))
    v = v / w
    if v < 1e-4: v = 0.
    A[face[k]] = A0[k] * v * scale[half[k]]          # scale: a throat the grid cannot resolve may be corrected, port by port
@wp.kernel
def k_shut(face: wp.array(dtype=wp.int32), a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), V0: wp.array(dtype=f), V1: wp.array(dtype=f), A: wp.array(dtype=f)):
    k = face[wp.tid()]; i = a[k]; j = b[k]
    if wp.min(V0[i], V1[i]) <= 0.: A[k] = 0.
    if j >= 0:
        if wp.min(V0[j], V1[j]) <= 0.: A[k] = 0.
@wp.kernel
def k_join(cell: wp.array(dtype=wp.int32), start: wp.array(dtype=wp.int32), nbr: wp.array(dtype=wp.int32), nf: wp.array(dtype=wp.int32), across: wp.array(dtype=f), Aold: wp.array(dtype=f), A: wp.array(dtype=f), V0: wp.array(dtype=f), V1: wp.array(dtype=f), H: wp.array(dtype=f), small: f, to: wp.array(dtype=wp.int32)):
    k = wp.tid(); i = cell[k]; h3 = H[i] * H[i] * H[i]; me = V1[i] / h3; to[i] = i
    if me >= small or (me <= 0. and V0[i] <= 0.): return
    best = i; sc = f(0.)
    for q in range(start[k], start[k + 1]):
        j = nbr[q]; o = V1[j] / (H[j] * H[j] * H[j]); w = wp.max(A[nf[q]], Aold[nf[q]]) / (H[i] * H[i])
        if w > 0. and o > me: v = wp.min(o, small) * (.2 + w) * across[q]          # partner on its own side of a throat first
        else: v = 0.
        if v > sc: sc = v; best = j
    to[i] = best
@wp.kernel
def k_jump(cell: wp.array(dtype=wp.int32), src: wp.array(dtype=wp.int32), to: wp.array(dtype=wp.int32)): i = cell[wp.tid()]; to[i] = src[src[i]]
class Movers:
    """zones: list of dict(lab, axis (y, z), R, prof=(xi, r), pos=f(t), edges=[x of slot edges, exact], mid=x between two ports, scale=f(t) -> (factor behind mid, factor ahead of it)); G: gas3d.Gas is made from the returned cells first, then set G.mover = Movers(...)"""
    def __init__(s, G, C, zones, small=.5, sub=16):
        s.G, s.Z, s.small = G, [], small; dev = s.dev = G.dev; W = lambda q, t=f: wp.array(np.asarray(q), dtype=t, device=dev); a, b, lab = C['a'], C['b'], C['lab']; sp, n = C['s'], None; mv = np.zeros(len(lab), bool); s.err = {}
        zc = [np.where(lab == z['lab'])[0] for z in zones]; todo = [(z, c, hh) for z, c in zip(zones, zc) for hh in np.unique(C['H'][c])]          # a zone may hold cells of several sizes: each size has its own tables
        for c in zc: mv[c] = True
        for z, cells_, h in todo:
            cells = cells_[C['H'][cells_] == h]; first = h == C['H'][cells_].min()
            n = int(round(h / sp)); yz = C['ix'][cells][:, 1:]; key = yz[:, 0].astype(np.int64) * 1_000_000 + yz[:, 1]; cols, inv = np.unique(key, return_inverse=True); cj, ck = cols // 1_000_000, cols % 1_000_000; pit = h / 8
            t = (np.arange(n) + .5); y = C['lo'][1] + (cj[:, None] + t) * sp - z['axis'][0]; zz = C['lo'][2] + (ck[:, None] + t) * sp - z['axis'][1]; r = np.sqrt(y[:, None, :] ** 2 + zz[:, :, None] ** 2); R = z['R']; xi, pr = map(np.asarray, z['prof'])
            o = xi[0] - 1.5 * pit; nt = int(np.ceil((xi[-1] - xi[0]) / pit)) + 4; q = o + (np.arange(nt - 1)[:, None] + (np.arange(sub) + .5) / sub) * pit; rb = np.where((q < xi[0]) | (q > xi[-1]), 0., np.interp(q, xi, pr)); seal = rb >= R - 1.5 * sp; rb = np.where(seal, 1e9, rb)
            def table(rs):          # rs [m, samples]: radius of each sample, inf where it is outside the zone; share of the samples covered, summed along x
                rs = rs.reshape(len(rs), -1); u, iu = np.unique(rb, return_inverse=True); iu = iu.reshape(rb.shape); T = np.zeros((len(rs), nt))
                for k0 in range(0, len(rs), 4096): rr = rs[k0:k0 + 4096]; cov = np.stack([((rr < v) & (rr < 1e8)).mean(1) for v in u], 1); T[k0:k0 + 4096, 1:] = np.cumsum(np.stack([cov[:, iu[:, m]] for m in range(sub)]).mean(0), 1)
                return T
            ins = np.where(r < R, r, np.inf); TV = table(ins); d = dict(z, o=o, pit=pit, h=h, TV=W(TV), cell=W(cells, wp.int32), col=W(inv, wp.int32), xl=W(C['ix'][cells][:, 0] * sp + C['lo'][0]), V0=W(C['V'][cells]), n=len(cells))
            colof = np.full(len(lab), -1); colof[cells] = inv; b1 = np.maximum(b, 0); both = (b >= 0) & (lab[a] == z['lab']) & (lab[b1] == z['lab']) & (np.minimum(C['H'][a], C['H'][b1]) == h)          # a face belongs to the finer of its two cells
            own = lambda k: np.where(C['H'][a[k]] == h, a[k], b[k]); fx = np.where(both & (C['d'] == 0))[0]; d['fx'] = W(fx, wp.int32); d['fxc'] = W(colof[own(fx)], wp.int32); d['fxx'] = W(C['ex'][fx, 0]); d['fxA'] = W(C['A'][fx]); d['nx'] = len(fx)
            fs = np.where(both & (C['d'] > 0))[0]; ca, cb = colof[a[fs]], colof[b[fs]]; k2 = (ca.astype(np.int64) + 1) * (len(cols) + 1) + cb + 1; u, iu = np.unique(k2, return_inverse=True); ua, ub = u // (len(cols) + 1) - 1, u % (len(cols) + 1) - 1; sy = np.zeros(len(u), bool); sy[iu] = C['d'][fs] == 1
            ra = np.where(sy[:, None], ins[ua][:, :, -1], ins[ua][:, -1, :]); rc = np.where(sy[:, None], ins[ub][:, :, 0], ins[ub][:, 0, :]); ra = np.where((ua < 0)[:, None], rc, ra); rc = np.where((ub < 0)[:, None], ra, rc); m = np.isfinite(ra) & np.isfinite(rc); T2 = table(np.where(m, np.minimum(ra, rc), np.inf)) / np.maximum(m.mean(1), 1e-9)[:, None] if len(u) else np.zeros((1, nt)); xo = C['ix'][own(fs)][:, 0] * sp + C['lo'][0]
            d['fs'] = W(fs, wp.int32); d['fsA'] = W(C['A'][fs]); d['fsc'] = W(iu, wp.int32); d['fsa'] = W(xo); d['fsb'] = W(xo + h); d['TS'] = W(T2); d['ns'] = len(fs)
            inz = lab[a] == z['lab']; jnz = (b >= 0) & (lab[b1] == z['lab']); io = np.where(inz ^ jnz)[0] if first else np.zeros(0, int); io = io[(C['d'][io] > 0) & (b[io] >= 0)]; xa, xb = C['ex'][io].T.copy(); A0 = C['A'][io].copy()
            for e in z.get('edges', []) if len(io) else []:          # only the end of the slot itself is moved to its exact place: the plane where the ring faces begin or stop, not a plane between two of them
                ka, kb = np.round(xa / sp * 8).astype(int), np.round(xb / sp * 8).astype(int); end = np.setxor1d(ka, kb); end = end[np.abs(end * sp / 8 - e) < .75 * sp]
                if len(end) == 0: raise ValueError(f'no end of a slot within .75 of a sample of x {e:.5f}')
                k = end[np.argmax(np.abs(end * sp / 8 - e))]; m1, m2 = np.isin(ka, end), np.isin(kb, end); w = xb - xa; lost = np.abs(k * sp / 8 - e) if ((xb[m2] < e - 1e-9).any() or (xa[m1] > e + 1e-9).any()) else 0.; s.err.setdefault('sliver lost at a slot edge, cells', []).append(round(float(lost / h), 3))
                xa[m1] = e; xb[m2] = e; A0 = A0 * np.maximum(xb - xa, 0) / w; no = xb - xa < 1e-3 * sp; xb[no] = xa[no] + sp; A0[no] = 0.
            C['A'][io] = A0; d['open0'] = float(A0.sum()); d['io'] = io
            on = (pr >= .9999 * R).astype(int); up = np.where(np.diff(on) == 1)[0]; dn = np.where(np.diff(on) == -1)[0]; cr = lambda i: xi[i] + (R - pr[i]) / (pr[i + 1] - pr[i]) * (xi[i + 1] - xi[i]); d['r0'], d['r1'] = W([cr(i) for i in up]), W([cr(i) for i in dn])          # rings by their exact edges: the moment a port opens hangs on them
            d['fr'] = W(io, wp.int32); d['fra'] = W(xa); d['frb'] = W(xb); d['frA'] = W(A0); d['nr'] = len(io); d['half'] = W((.5 * (xa + xb) > z.get('mid', -1e9)).astype(int), wp.int32); s.Z.append(d)
        import gas3d          # still cells may only join still ones; those too small on their own are looked at anew each step, like the cells of the zones
        b0 = np.maximum(b, 0); still = np.where(mv[a] | mv[b0] | (b < 0), 0., C['A']); H3 = C['H'] ** 3; base = gas3d.merge(np.where(mv, H3, C['V']), C['H'], a, b, still, small); tot = np.zeros(len(lab)); np.add.at(tot, base, C['V']); lone = ~mv & (tot[base] < small * H3); base[lone | mv] = np.where(lone | mv)[0]; mv = mv | lone
        s.cells = np.where(mv)[0]; b0 = np.maximum(b, 0); touched = np.where(mv[a] | ((b >= 0) & mv[b0]))[0]; s.nt = len(touched); s.tf = W(touched, wp.int32); fi = touched[b[touched] >= 0]; x = np.r_[a[fi], b[fi]]; y = np.r_[b[fi], a[fi]]; ff = np.r_[fi, fi]; k = mv[x]; x, y, ff = x[k], y[k], ff[k]; o = np.argsort(x, kind='stable'); st = np.searchsorted(x[o], np.r_[s.cells, len(lab)]); s.cl, s.st, s.nbr, s.nf = W(s.cells, wp.int32), W(st, wp.int32), W(y[o], wp.int32), W(ff[o], wp.int32); s.across = W(np.where(lab[x[o]] != lab[y[o]], 1e-3, 1.))
        G.A.assign(C['A'].astype(np.float32)); s.A = wp.clone(G.A); s.J0 = wp.clone(G.A); s.J1 = wp.clone(G.A); s.V1 = wp.clone(G.V); s.base = W(base, wp.int32); s.to = wp.clone(s.base); s.t1 = wp.clone(s.base); s.t2 = wp.clone(s.base); s.volumes(0., G.V); s.volumes(0., s.V1); s.areas(0., s.A); s.areas(0., s.J0); s.areas(0., s.J1); s.join(s.V1); G.to = wp.clone(s.to); G.mover = s
    def volumes(s, t, V):
        for z in s.Z: wp.launch(k_vol, z['n'], [z['cell'], z['col'], z['xl'], z['V0'], z['h'], z['TV'], z['o'] + float(z['pos'](t)), z['pit'], z['h'] ** 2], [V], device=s.dev)
    def areas(s, t, A):
        for z in s.Z: o = z['o'] + float(z['pos'](t)); wp.launch(k_x, z['nx'], [z['fx'], z['fxc'], z['fxx'], z['fxA'], z['TV'], o, z['pit'], z['h'] ** 2], [A], device=s.dev); wp.launch(k_side, z['ns'], [z['fs'], z['fsc'], z['fsa'], z['fsb'], z['fsA'], z['TS'], o, z['pit']], [A], device=s.dev); wp.launch(k_ring, z['nr'], [z['fr'], z['fra'], z['frb'], z['frA'], z['r0'], z['r1'], float(z['pos'](t)), z['half'], wp.vec2(*(z['scale'](t) if 'scale' in z else (1., 1.)))], [A], device=s.dev)
    def join(s, V0): n = len(s.cells); wp.launch(k_join, n, [s.cl, s.st, s.nbr, s.nf, s.across, s.J0, s.J1, V0, s.V1, s.G.H, s.small], [s.t1], device=s.dev); [wp.launch(k_jump, n, [s.cl, *q], device=s.dev) for q in ((s.t1, s.t2), (s.t2, s.t1), (s.t1, s.t2), (s.t2, s.to))]
    def __call__(s, t, dt):
        s.volumes(t + dt, s.V1); s.areas(t + .5 * dt, s.A); wp.launch(k_shut, s.nt, [s.tf, s.G.a, s.G.b, s.G.V, s.V1], [s.A], device=s.dev)
        s.J0, s.J1 = s.J1, s.J0; s.areas(t + dt, s.J1); s.join(s.G.V); return s.V1, s.A, s.to          # cells join over what is open at the start or at the end of the step: one just uncovered, or just swallowed, still finds its neighbour
