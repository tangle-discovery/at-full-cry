"""gas3d against free-streamline theory: gas at rest leaves through a plane slot in a thin wide wall under a small pressure difference.  Contraction exactly pi / (pi + 2) = .6110 (no friction, no weight, gas hardly squeezed).
Round room of 14 half-widths: total pressure given on one side, pressure on the other. Half-width a = 1 in; finest cell a / N within reach of the edges.   python slot_test.py all | N OFF TURN_DEG THICK [order fix co]
The flow is measured through both ends of the room; upstream of the slot nothing may lose total pressure, behind the wall the pressure must be the outer one."""
import sys, numpy as np, gas3d as g3, cells
EX = np.pi / (np.pi + 2); R0 = 14.; PO, DP, T0, RG, GA = 101325., 2000., 294., 287.05, 1.4
def case(N, off, turn, thick, order=2, fix=0., co=.45, n=4, tell=True, wedge=False):
    L = max(1, int(np.ceil(np.log2(N)))); h = 1. / N; h0 = h * 2 ** L; c, s_ = np.cos(np.radians(turn)), np.sin(np.radians(turn)); m = int(np.ceil((R0 + 1) / h0)); lo = (-m * h0 + off * h, -m * h0 + off * h * .7, 0.); sh = (2 * m, 2 * m, 1); w = n << L; s = h0 / w; x = lo[0] + (np.arange(sh[0] * w) + .5) * s; y = lo[1] + (np.arange(sh[1] * w) + .5) * s; X, Y = np.meshgrid(x, y); u = c * X + s_ * Y; v = -s_ * X + c * Y; t = thick
    lab = np.where(X * X + Y * Y > R0 * R0, np.where(u < t / 2, 200, 201), 1); wall = (u > 0) & (u < t) & (np.abs(v) > 1 + (u if wedge else 0)); lab = np.where(wall, 0, lab).astype(np.uint8); lay = np.ascontiguousarray(np.broadcast_to(lab, (w, *lab.shape)))
    def lv(x, y, z):
        x, y = np.broadcast_arrays(x[0], y[0]); u = c * x + s_ * y; v = -s_ * x + c * y; l = np.zeros(x.shape, int); d = np.hypot(np.maximum(np.abs(u - t / 2) - t / 2, 0), np.abs(np.abs(v) - 1)); jet = (u > -1.5) & (u < 3) & (np.abs(v) < 1.6)
        for k in range(1, L + 1): hk = h0 / 2 ** k; l[(d < .75 * h0 + 10 * hk) | jet & (hk > .11)] = k
        return l[None]
    C = cells.cut(lambda k, z: lay, lo, sh, h0, L, n, lv, cap=6_000_000); I = .0254
    for q, p in (('V', 3), ('X', 1), ('H', 1), ('A', 2)): C[q] = C[q] * I ** p
    G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], [dict(kind=1, p=PO + DP, T=T0), dict(kind=2, p=PO, T=T0)], R=RG, g=GA, order=order, fix=fix, co=co); X = C['X'] / I; u = c * X[:, 0] + s_ * X[:, 1]; v = -s_ * X[:, 0] + c * X[:, 1]; G.start(np.where(u < t / 2, PO + DP, PO), T0)
    U = np.sqrt(2 * DP / 1.2); tt = 2 * I / U; t0, t1 = 30 * tt, 60 * tt; G.run(t0); q = [G.out()[:, 0].copy()]; keep = np.zeros((G.n, 5)); K = 60
    for k in range(K): G.run(t0 + (t1 - t0) * (k + 1) / K); q.append(G.out()[:, 0].copy()); keep += G.prims() / K
    r = PO / (PO + DP); full = 2 * I * h0 * I * (PO + DP) / np.sqrt(RG * T0) * np.sqrt(2 * GA / (GA - 1) * (r ** (2 / GA) - r ** ((GA + 1) / GA))); m = np.diff(q, axis=0) / ((t1 - t0) / K); i, o = -m[:, 0] / full, m[:, 1] / full
    W = keep; ma2 = (W[:, 1:4] ** 2).sum(1) / (GA * W[:, 4] / W[:, 0]); pt = W[:, 4] * (1 + .2 * ma2) ** 3.5; up = (u < -.02) & (np.hypot(X[:, 0], X[:, 1]) < 5); near = up & (np.abs(np.abs(v) - 1) < .5) & (u > -.5); back = (u > t + 1.5 * h) & (u < t + .5) & (np.abs(v) > 1.2) & (np.abs(v) < 3); mid = (np.abs(v) < .1) & (np.abs(u) < 2); vol = C['V']; f = lambda k: ((pt[k] - PO - DP) * vol[k]).sum() / vol[k].sum() / DP
    if tell: print(f'a/h {N}, off {off:.2f}, turned {turn:g}, wall {thick:g} a{" bevelled" if wedge else ""}, order {order}, low-speed floor {fix:g}, Courant {co:g}: {G.n} cells; contraction {i.mean():.4f} in, {o.mean():.4f} out, miss {(i.mean() / EX - 1) * 100:+.1f} %; swing {np.ptp(i):.3f}; total pressure lost, share of the drop: ahead of the slot {-f(up):+.4f}, by the edges {-f(near):+.4f}, along the middle {-f(mid):+.4f}; pressure behind the wall {((W[back, 4] - PO) * vol[back]).sum() / vol[back].sum() / DP:+.4f}; floors {G.floored()}; entropy {G.lawful()}; kept {G.kept()}', flush=True)
    return i.mean()
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] != 'all': case(int(a[0]), *map(float, a[1:4]), *([int(a[4]), *map(float, a[5:])] if len(a) > 4 else []))
    else:
        for k in (dict(order=1), dict(fix=1.), dict(fix=.3), dict(co=.2)): case(16, 0., 0., .125, **k)
        for N in (8, 16): case(N, .37, 0., .125); case(N, .37, 27., .125); case(N, 0., 0., .25); case(N, 0., 0., .5); case(N, 0., 0., .25, wedge=True)
        for q in ((0., 0., .125), (.37, 27., .125), (0., 0., .5)): case(32, *q)
