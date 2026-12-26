"""gas3d on a supersonic turn round a sharp edge: steam-like gas leaves a room through a slot beside a wall and opens out along the back of the wall (the place where the port window broke down on 24 December 2026). Plane, one layer of cells.
Measured is the law of entropy: p / rho^gamma may not fall below that of the gas that feeds the place; and both floors.   python corner_test.py N [RATIO SKEW key=value ...]
N cells across the opening of 1 in, on one size of cell; RATIO outer over inner pressure; SKEW 1: the wall's back leans so that it cuts cells; keys order co fix"""
import sys, time, numpy as np, gas3d as g3, cells
RG, GA, P0, T0 = 288., 1.31, 5e5, 780.
def case(N, ratio=.24, skew=0, say=True, tt=6., **kw):
    h = 1. / N; n = 4; s = h / n; X0, X1, Y1 = -2., 4., 3.; sh = (int((X1 - X0) * N), int(Y1 * N) , 1); lo = (X0 + .37 * h, 0., 0.); x = lo[0] + (np.arange(sh[0] * n) + .5) * s; y = (np.arange(sh[1] * n) + .5) * s; X, Y = np.meshgrid(x, y)
    lab = np.where(X < X0 + 3 * h, 200, np.where(X > X1 - 3 * h, 201, 1)); lab[(X > -.5) & (X < (.15 * (Y - 1) if skew else 0.)) & (Y > 1)] = 0; lay = np.ascontiguousarray(np.broadcast_to(lab.astype(np.uint8), (n, *lab.shape)))
    C = cells.cut(lambda k, z: lay, lo, sh, h, 0, n, lambda x, y, z: np.zeros(np.broadcast(x, y, z).shape, int), cap=6_000_000); I = .0254
    for q, p in (('V', 3), ('X', 1), ('H', 1), ('A', 2)): C[q] = C[q] * I ** p
    G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], [dict(kind=1, p=P0, T=T0), dict(kind=2, p=P0 * ratio, T=T0)], R=RG, g=GA, **kw); G.start(np.where(C['X'][:, 0] < -.25 * I, P0, P0 * ratio), T0 * np.where(C['X'][:, 0] < -.25 * I, 1., ratio ** ((GA - 1) / GA)))          # same entropy everywhere at the start
    c = np.sqrt(GA * RG * T0); end = tt * I / c; t0 = time.time(); m = []
    while G.t < end:
        G.pr(); G.step(min(G.dt(), end - G.t + 1e-13))
        if G.steps % 20 == 0:
            G.pr(); G.watch()
            if not np.isfinite(G.E.numpy()).all(): print('BROKE at step', G.steps); break
        if G.t > .5 * end and not m: m = [G.t, G.out()[0, 0]]
    W = G.prims(); w = (-(G.out()[0, 0] - m[1]) / (G.t - m[0])) if m else 0; full = I * h * I * P0 / np.sqrt(RG * T0) * np.sqrt(GA) * (2 / (GA + 1)) ** ((GA + 1) / 2 / (GA - 1)); l = G.lawful()
    if say: print(f'N {N} ratio {ratio} skew {skew} {kw}: {G.n} cells, {G.steps} steps, {time.time() - t0:.0f} s; flow / choked flow of the opening {w / full:.4f}; least p {W[:, 4].min():.0f} Pa, most Mach {np.sqrt((W[:, 1:4] ** 2).sum(1) * W[:, 0] / GA / W[:, 4]).max():.2f}; floors {G.floored()}; entropy {l}; kept {G.kept()}', flush=True)
    return G, W, l
if __name__ == '__main__': a = [q for q in sys.argv[1:] if '=' not in q]; case(int(a[0]), *([float(a[1])] if len(a) > 1 else []), *([int(a[2])] if len(a) > 2 else []), **{k: (int if k == 'order' else str if k == 'slope' else float)(v) for k, v in (q.split('=') for q in sys.argv[1:] if '=' in q)})
