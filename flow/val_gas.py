"""gas3d on the published experiments that the packaged solver is tried on, same dimensions and test values (val_port.py, val_ejector.py, val_sleeve.py say what is printed and what is assumed). In time, three-dimensional; walls without friction.
  python val_gas.py orifice RATIO LEVEL | ejector RUN LEVEL | sleeve in|out OPENING LEVEL      LEVEL 0, 1, 2: cells 1.41 times smaller each"""
import sys, os, json, time, numpy as np, gas3d as g3, cells
HERE = os.path.dirname(os.path.abspath(__file__)); IN = .0254; PSI = 6894.757; ATM = 101325.; LB = .45359237; INW = 249.09; F = {-1: 2., 0: 1.41, 1: 1., 2: .71, 3: .5, 4: .354, 5: .25}
def make(fn, lo, hi, h0, L, n, level, bounds, flat=False, cap=12_000_000):
    "fn(x[1,nx], y[ny,1], z) labels, inches; flat: the same at every z"
    sh = tuple(int(np.ceil((b - a) / h0 - 1e-6)) for a, b in zip(lo, hi)); w = n << L; s = h0 / w; x = lo[0] + (np.arange(sh[0] * w) + .5) * s; y = lo[1] + (np.arange(sh[1] * w) + .5) * s; keep = {}
    def layer(k, z):
        if flat and 0 in keep: return keep[0]
        r = np.stack([np.broadcast_to(fn(x[None], y[:, None], q), (len(y), len(x))).astype(np.uint8) for q in (z[:1] if flat else z)]); r = np.ascontiguousarray(np.broadcast_to(r, (w, len(y), len(x)))) if flat else r; keep[0] = r; return r if flat else keep.pop(0)
    t = time.time(); C = cells.cut(layer, lo, sh, h0, L, n, level, cap); k = IN
    for q, p in (('V', 3), ('X', 1), ('H', 1), ('A', 2)): C[q] = C[q] * k ** p
    G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], bounds, R=287.05, g=1.4); print(f'{G.n} cells, {len(C["a"])} faces, finest {h0 / 2 ** L:.4f} in, smallest piece {(C["V"] / C["H"] ** 3).min():.3f}, cut in {time.time() - t:.0f} s on {G.dev}', flush=True); return C, G
def flows(G, T0, T1, N=40):
    "mean flow out through every boundary from T0 to T1 in kg/s, and its wobble over N pieces"
    G.run(T0); q = [G.out()[:, 0].copy()]
    for k in range(N): G.run(T0 + (T1 - T0) * (k + 1) / N); q.append(G.out()[:, 0].copy())
    r = np.diff(q, axis=0) / ((T1 - T0) / N); return r.mean(0), np.ptp(r, axis=0), r[N // 2:].mean(0) - r[:N // 2].mean(0)
def settled(G, T, i, tol=.005, least=4, cap=24, N=20):
    """windows of T seconds.  The answer is the mean over the last half of them; it stands when the last quarter alone gives the same within tol, and what goes in comes out within tol over that half; at most cap windows.
    Returned beside it: the spread of the windows in that half, how far the shorter span moves the mean, the swing inside the last window"""
    M = []; t = G.t; ok = False
    while len(M) < cap and not ok:
        m, w, tr = flows(G, t, t + T, N); t += T; M.append((m[i], m.sum() / m[i], w[i] / m[i])); a = np.array(M); n = len(M); H, Q = a[n // 2:], a[n - max(1, n // 4):]; bal, mov = H[:, 1].mean(), Q[:, 0].mean() / H[:, 0].mean() - 1; ok = n >= least and n % 4 == 0 and abs(bal) < tol and abs(mov) < tol
    return H[:, 0].mean(), dict(windows=n, balance=float(bal), moved_by_half_the_span=float(mov), spread=float(H[:, 0].std() / H[:, 0].mean()), swing_inside=float(a[-1, 2]), good=bool(ok))
def orifice(ratio, level):
    d, t = .625, 1 / 16; h0 = .3125 * F[level]; T0 = 294.; p0 = ratio * ATM; fn = lambda x, y, z: np.where(x < -3, 200, np.where(x > 6, 201, np.where((x > 0) & (x < t), y * y + z * z < d * d / 4, np.where(x <= 0, np.where(y * y + z * z < 9, 1, 0), np.where(y * y + z * z < 9, 1, 201)))))
    lv = lambda x, y, z: np.where((np.abs(x - .3) < .5) & (y < .5) & (z < .5), 3, np.where((np.abs(x - 1) < 1.6) & (y < .95) & (z < .95), 2, np.where((x > -2) & (y < 1.6) & (z < 1.6), 1, 0)))          # a quarter: planes y = 0 and z = 0 are planes of symmetry
    C, G = make(fn, (-3 - h0, 0, 0), (6 + h0, 3 + h0, 3 + h0), h0, 3, 4, lv, [dict(kind=1, p=p0, T=T0), dict(kind=2, p=ATM, T=T0)]); up = C['X'][:, 0] < t / 2 * IN; G.start(np.where(up, p0, ATM), T0); m, w, tr = flows(G, .012, .024)
    r = max(1 / ratio, .5283); A = np.pi * d * d / 4 * IN ** 2 / 4; ideal = A * p0 / np.sqrt(287.05 * T0) * np.sqrt(7 * (r ** (2 / 1.4) - r ** (2.4 / 1.4))); pj = max(ATM, p0 * .5283); Tj = T0 * (pj / p0) ** (.4 / 1.4); V = np.sqrt(2 * 1004.7 * (T0 - Tj)); Re = pj / 287.05 / Tj * V * d * IN / (1.458e-6 * Tj ** 1.5 / (Tj + 110.4)); e = .151 * ratio + .44 if ratio < 2.09 else .060 * ratio + .656; Ct = e * (.948 + 4.83 / (Re * 1e-4 + 53.8))
    c = m[1] / ideal; return dict(kind='orifice', ratio=ratio, level=level, cells=G.n, C=c, C_test=Ct, miss=c / Ct - 1, wobble=w[1] / m[1], trend=tr[1] / m[1], imbalance=(m[0] + m[1]) / m[1], steps=G.steps, floors=G.floored(), entropy=G.lawful(), kept=G.kept())
def yb0(x, xw, yw): return np.interp(x, xw, yw)          # wall at x; the gas starts with the measured flow spread evenly, only to save time
def ejector(run, level, width=1.92):
    import val_ejector as v; R = v.RUNS[run]; dy = R['dy']; h0 = .24 * F[level]; xw, yw = v.T1.T; yw = yw - dy; xi, yi = np.array(v.IN).T; ot = np.array(v.OUT)[::-1]; xo, yo = ot.T; pb = R['pb'] * PSI; po = pb + v.P[run][-1] * INW
    def fn(x, y, z):
        a = np.abs(y); jet = a < np.interp(x, xi, yi); met = (a < np.interp(x, xo, yo)) & ~jet & (x < 0); wall = np.where(x < -3, 7.5, np.interp(x, xw, yw)); r = np.where((a < wall) & ~met, 1, 0); r = np.where((x < -7) & jet, 200, r); r = np.where(((x < -7) & ~met & ~jet) | ((x < -3) & (a >= 7.5)), 201, r); return np.where(x > 23, np.where(a < np.interp(23., xw, yw), 202, 0), r)
    lv = lambda x, y, z: np.where((x > -.4) & (x < .9) & (np.abs(y) < .24), 4, np.where((x > -1.4) & (x < 5) & (np.abs(y) < .5), 3, np.where((x > -3.4) & (np.abs(y) < 5) & ((x > -1) | (np.abs(y) > 1.2) | (x < 0)), np.where((x > -2) & (x < 14) & (np.abs(y) < 2.9), 3, 2), 1)))
    H = 7.5 + h0; ny = int(np.ceil(2 * H / h0 / 2)) * 2; C, G = make(fn, (-7 - h0, -ny * h0 / 2, 0), (23 + h0, ny * h0 / 2, max(1, round(width / h0)) * h0), h0, 4, 2, lv, [dict(kind=1, p=R['pN'] * PSI, T=R['TN'] / 1.8), dict(kind=1, p=pb, T=R['Ta'] / 1.8), dict(kind=2, p=po, T=R['Ta'] / 1.8)], flat=True, cap=16_000_000)
    X = C['X'] / IN; jet = (X[:, 0] < 0) & (np.abs(X[:, 1]) < np.interp(X[:, 0], xi, yi)); Tj = np.where(jet, R['TN'], R['Ta']) / 1.8; Aw = 2 * yb0(X[:, 0], xw, yw) * IN * 1.; u0 = np.where((X[:, 0] > -3) & ~jet & (np.abs(X[:, 1]) < yb0(X[:, 0], xw, yw)), (R['Wm'] * LB / IN) * 287.05 * Tj / pb / np.maximum(Aw, 1e-3), 0.); G.start(np.where(jet, R['pN'] * PSI, pb), Tj, np.c_[np.minimum(u0, 200.), u0 * 0, u0 * 0]); W = X[:, 2].max() + C['H'][np.argmax(X[:, 2])] / IN / 2
    tap = []; yb = np.interp(X[:, 0], xw, yw); near = np.where((np.abs(X[:, 1]) > yb - 1.2 * C['H'] / IN) & (X[:, 0] > -3) & (C['V'] > .1 * C['H'] ** 3))[0]
    for x in v.TAP: k = near[np.abs(X[near, 0] - x) < .06 + .6 * C['H'][near] / IN]; tap.append(k)
    G.run(.010); M = []; tol = .01
    for w in range(6):          # windows of 10 ms until the entrained air repeats within 1 %
        T1, T2 = G.t, G.t + .010; sm = []; a0 = G.out()[:, 0].copy(); q = []
        for k in range(40): G.run(T1 + (T2 - T1) * (k + 1) / 40); p = G.prims()[:, 4]; sm.append([p[t].mean() for t in tap]); q.append(G.out()[:, 0].copy())
        M.append(-(q[-1][1] - a0[1]) / (T2 - T1) / W / LB); print(f'window {w + 1}: entrained {M[-1]:.4f}, printed {R["Wm"] - R["Wn"]:.4f}; in less out {(q[-1] - a0).sum() / (q[-1][2] - a0[2]):+.3f}', flush=True)
        if w and abs(M[-1] / M[-2] - 1) < tol: break
    r = np.diff([a0] + q, axis=0) / ((T2 - T1) / 40) / W / LB; m = r.mean(0); g = (np.mean(sm, 0) - pb) / INW; e = g - v.P[run]; Ws = R['Wm'] - R['Wn']; rms = float(np.sqrt((e[:-1] ** 2).mean()))
    return dict(run=run, level=level, cells=G.n, width_in=float(W), Wn=-m[0], Wn_test=R['Wn'], Ws=-m[1], Ws_test=Ws, miss_entrained=-m[1] / Ws - 1, halves=[float(-r[:20, 1].mean() / Ws - 1), float(-r[20:, 1].mean() / Ws - 1)], windows=M, swing=float(np.ptp(r[:, 1]) / -m[1]), x=v.TAP, p=g.tolist(), p_test=v.P[run].tolist(), p_rms_in=rms, p_rms_share_of_depth=rms / -v.P[run].min(), steps=G.steps, floors=G.floored(), entropy=G.lawful(), kept=G.kept())
def sleeve(way, op, level):
    from matplotlib.path import Path; import val_sleeve as v; o = v.outline(); s = o * (1, -1); s[:, 1] -= op; h0 = .2667 * F[level] * (1. if op < .15 else 1.41); hit = {}
    def ports(x, y):
        if 0 not in hit: X, Y = np.broadcast_arrays(x, y); q = np.c_[Y.ravel(), -X.ravel()]; k = (np.abs(q[:, 0]) < 1.) & (np.abs(q[:, 1]) < 1.6); r = []; [(z := np.zeros(len(q), bool), z.__setitem__(np.where(k)[0], Path(p).contains_points(q[k])), r.append(z.reshape(X.shape))) for p in (o, s)]; hit[0] = r
        return hit[0]
    def fn(x, y, z):
        cy, sl = ports(x, y); r2 = y * y + z * z; up = z > 0; f = (r2 < v.RB ** 2) & (x > -v.SH['plug']) | up & (r2 >= v.RB ** 2) & (r2 < v.RS_ ** 2) & sl | up & (r2 >= v.RS_ ** 2) & (r2 < v.RO ** 2) & cy | up & (r2 >= v.RO ** 2) & (x * x + y * y < .875 ** 2) & (z < v.TOP); r = np.where(f, 1, 0)
        if z >= v.TOP: R2 = x * x + y * y + (z - v.TOP) ** 2; r = np.where(R2 < 9, 1, 200)
        return np.where((x > 4.5), np.where(r2 < v.RB ** 2, 201, 0) if z < v.RB else 0, r) if z < v.TOP else r
    lv = lambda x, y, z: np.where((np.abs(x + op / 2) < .27 + op / 2) & (np.abs(y) < .95) & (np.abs(z - 2.25) < .4), 4, np.where((np.abs(x) < .8) & (np.abs(y) < 1.1) & (z > 1.3) & (z < 3.1), 3, np.where((np.abs(x) < 1.6) & (np.abs(y) < 1.7) & (z > 0) & (z < v.TOP + .4), 2, 1)))
    T0 = 294.; P0 = (14.7 if way == 'in' else 34.7) * PSI; pts = v.TEST[way, op]; p2 = [P0 - d * PSI if way == 'in' else P0 * 14.7 / (14.7 + d) for d, _ in pts]; A = area(o, s); B = lambda p: [dict(kind=1, p=P0, T=T0), dict(kind=2, p=p, T=T0)][::1 if way == 'in' else -1]
    C, G = make(fn, (-3.2, -3.2, -2.6), (4.5 + h0, 3.2, v.TOP + 3.2), h0, 4, 2, lv, B(p2[0])); room = C['X'][:, 2] > 2.3 * IN; G.start(np.where(room == (way == 'in'), P0, p2[0]), T0); out = []; t = 0.; e = 1 if way == 'in' else 0
    for (d, c), p in zip(pts, p2): G.bound('p', [b['p'] for b in B(p)]); m, how = settled(G, .006, e); q = m / LB / v.ideal(P0 / PSI, p / PSI, T0 * 1.8, A); out.append(dict(drop_psi=d, C=q, C_test=c, miss=q / c - 1, **how)); print({k: round(float(x), 4) for k, x in out[-1].items()}, flush=True)
    return dict(kind='sleeve', way=way, opening=op, level=level, cells=G.n, area_sq_in=A, cells_across=op / (h0 / 16), points=out, steps=G.steps, floors=G.floored(), entropy=G.lawful(), kept=G.kept())
def area(o, s): from matplotlib.path import Path; q = (np.stack(np.meshgrid(np.arange(-1, 1, .001), np.arange(-.4, .1, .0005)), -1) + .00025).reshape(-1, 2); return float((Path(o).contains_points(q) & Path(s).contains_points(q)).sum() * .001 * .0005)
if __name__ == '__main__':
    t = time.time(); a = sys.argv[1:]; r = orifice(float(a[1]), int(a[2])) if a[0] == 'orifice' else ejector(int(a[1]), int(a[2])) if a[0] == 'ejector' else sleeve(a[1], float(a[2]), int(a[3])); r['seconds'] = round(time.time() - t); fl = lambda v: float(v) if isinstance(v, np.floating) else v; r = {k: fl(v) for k, v in r.items()}
    os.makedirs(HERE + '/results', exist_ok=True); json.dump(r, open(f'{HERE}/results/gas_{"_".join(a)}.json', 'w'), default=float); print(json.dumps({k: v for k, v in r.items() if k not in ('x', 'p', 'p_test', 'points')}, default=float))
