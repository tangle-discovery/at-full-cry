"""Why gas3d's sharp orifice passes too much at low pressure ratio: same test, one thing changed at a time.   python orifice_look.py RATIO"""
import sys, numpy as np, val_gas as v, gas3d as g3
IN, ATM = v.IN, v.ATM; ratio = float(sys.argv[1]); d, t = .625, 1 / 16; T0 = 294.; p0 = ratio * ATM; r = max(1 / ratio, .5283); full = np.pi * d * d / 4 * IN ** 2 * p0 / np.sqrt(287.05 * T0) * np.sqrt(7 * (r ** (2 / 1.4) - r ** (2.4 / 1.4)))
def go(name, level, sym=True, order=2, fix=None, box=(3, 6, 3), t0=.006, t1=.018):
    h0 = .3125 * v.F[level]; R, X1, U = box; lo = -np.ceil(R / h0 + 1) * h0 if not sym else 0.; r2 = lambda y, z: y * y + z * z
    fn = lambda x, y, z: np.where(x < -U, 200, np.where(x > X1, 201, np.where((x > 0) & (x < t), r2(y, z) < d * d / 4, np.where(r2(y, z) < R * R, 1, np.where(x <= 0, 0, 201)))))
    lv = lambda x, y, z: (lambda y, z: np.where((np.abs(x - .3) < .5) & (y < .5) & (z < .5), 3, np.where((np.abs(x - 1) < 1.6) & (y < .95) & (z < .95), 2, np.where((x > -2) & (y < 1.6) & (z < 1.6), 1, 0))))(np.abs(y), np.abs(z))
    C, G = v.make(fn, (-U - h0, lo, lo), (X1 + h0, R + h0, R + h0), h0, 3, 4, lv, [dict(kind=1, p=p0, T=T0), dict(kind=2, p=ATM, T=T0)]); X = C['X'] / IN; G.order = order
    if fix is not None: G.fix = fix
    G.start(np.where(X[:, 0] < t / 2, p0, ATM), T0); G.run(t0); rr = np.hypot(X[:, 1], X[:, 2]); hh = C['H'] / IN; base = (X[:, 0] > t) & (X[:, 0] < t + 1.2 * hh) & (rr > d / 2 + .05) & (rr < d); thr = (np.abs(X[:, 0] - t / 2) < .6 * hh) & (rr < d / 2); A = np.bincount(C['a'], C['A'], len(X)); q = [G.out()[:, 0].copy()]; pb = []; N = 60; k4 = 4 if sym else 1
    for k in range(N): G.run(t0 + (t1 - t0) * (k + 1) / N); q.append(G.out()[:, 0].copy()); pb.append(G.prims()[base, 4].mean())
    m = np.diff(q, axis=0) / ((t1 - t0) / N) * k4; i = -m[:, 0]; print(f'{name}: ratio {ratio}, level {level}, {G.n} cells: coefficient from inflow {i.mean() / full:.3f}, from outflow {m[:, 1].mean() / full:.3f}; swing of inflow {np.ptp(i) / i.mean():.2f}, outflow {np.ptp(m[:, 1]) / i.mean():.2f}; thirds {[round(float(x.mean() / full), 3) for x in np.split(i, 3)]}; pressure behind the plate {(np.mean(pb) - ATM) / (p0 - ATM):+.3f} of the drop, swing {np.ptp(pb) / (p0 - ATM):.2f}', flush=True)
def edge(name, h, L, n=4):
    "finer only round the edge of the hole: the bubble there is about .02 in thick"
    h0 = h * 2 ** L; r2 = lambda y, z: y * y + z * z; fn = lambda x, y, z: np.where(x < -3, 200, np.where(x > 6, 201, np.where((x > 0) & (x < t), r2(y, z) < d * d / 4, np.where(r2(y, z) < 9, 1, np.where(x <= 0, 0, 201)))))
    def lv(x, y, z):
        x, y, z = np.broadcast_arrays(x, y, z); r = np.hypot(y, z); l = np.zeros(x.shape, int); q = np.hypot(np.maximum(np.abs(x - .05) - .05, 0), np.maximum(np.abs(r - .29) - .03, 0))
        for k in range(1, L + 1): b = .06 + 3.2 * h * 2 ** (L - k + 1) if k > 2 else 0.; l[q < b if k > 2 else ((x > -2) & (r < 1.6) if k == 1 else (np.abs(x - 1) < 1.6) & (r < .95))] = k
        return l
    C, G = v.make(fn, (-3 - h0, 0, 0), (6 + h0, 3 + h0, 3 + h0), h0, L, n, lv, [dict(kind=1, p=p0, T=T0), dict(kind=2, p=ATM, T=T0)]); X = C['X'] / IN; G.start(np.where(X[:, 0] < t / 2, p0, ATM), T0); t0, t1 = .006, .012; G.run(t0); N = 60; q = [G.out()[:, 0].copy()]
    for k in range(N): G.run(t0 + (t1 - t0) * (k + 1) / N); q.append(G.out()[:, 0].copy())
    m = np.diff(q, axis=0) / ((t1 - t0) / N) * 4; i = -m[:, 0]; print(f'{name}: ratio {ratio}, {h * 1000:.1f} thousandths at the edge, {G.n} cells: coefficient from inflow {i.mean() / full:.3f}, from outflow {m[:, 1].mean() / full:.3f}; thirds {[round(float(x.mean() / full), 3) for x in np.split(i, 3)]}; {G.steps} steps', flush=True)
if len(sys.argv) > 2:
    for h, L in ((.0391, 3), (.0195, 4), (.0098, 5), (.0049, 6)): edge('edge', h, L)
    sys.exit()
go('as tested', 1); go('whole hole, not a quarter', 1, sym=False); go('first order', 1, order=1); go('without low-speed mend', 1, fix=1.); go('wide box', 1, box=(6, 12, 6)); go('whole hole, finer', 2, sym=False); go('whole hole, coarser', 0, sym=False)
