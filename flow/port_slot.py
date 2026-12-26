"""gas3d on a plane section of the K4s's port: the space beside the valve (3.1 in high), the bushing slot (2.1 in wide, .9 in deep), the passage behind it (3.5 in wide), the ring's edge leaving an opening.  Both ways: steam in, exhaust out.
Asked: how much the flow through an opening depends on the number of cells across it, and where the edge falls inside a cell.  Sizes from the solids of 2ae23a7, rounded; plane instead of round, passage straight.
  python port_slot.py in|out OPENING PRESSURE_RATIO CELLS_ACROSS OFF      OFF: shift of the grid, share of a cell"""
import sys, os, json, time, numpy as np, gas3d as g3, cells
HERE = os.path.dirname(os.path.abspath(__file__)); I = .0254; RG, GA, T0 = 288., 1.31, 700.
def case(way, o, pr, n, off=0., tell=True):
    h = o / n; L = max(1, int(np.ceil(np.log2(.35 / h)))) if h < .35 else 1; h0 = h * 2 ** L; ns = 4; w = ns << L; s = h0 / w; X0, X1, Y0, Y1 = -9., 4., -3.1, 9.
    lo = ((np.floor(X0 / h0) - 1) * h0 + off * h, (np.floor(Y0 / h0) - 1) * h0 + off * h * .6, 0.); sh = (int(np.ceil((X1 - lo[0]) / h0)) + 1, int(np.ceil((Y1 - lo[1]) / h0)) + 1, 1); x = lo[0] + (np.arange(sh[0] * w) + .5) * s; y = lo[1] + (np.arange(sh[1] * w) + .5) * s; X, Y = np.meshgrid(x, y)
    M = np.zeros(X.shape, np.uint8); M[(Y > Y0) & (Y <= 0) & (X < o)] = 1; M[(Y > 0) & (Y <= .9) & (X > 0) & (X < 2.1)] = 2; M[(Y > .9) & (np.abs(X - 1.05) < 1.75)] = 2; M[(M == 1) & (X < X0)] = 200; M[(M == 2) & (Y > Y1)] = 201; lay = np.ascontiguousarray(np.broadcast_to(M, (w, *M.shape)))
    def lv(x, y, z):
        x, y = np.broadcast_arrays(x[0], y[0]); l = np.zeros(x.shape, int); d = np.hypot(np.maximum(np.abs(x - o / 2) - o / 2, 0), np.abs(y)); j = (x > -1) & (x < 2.3) & (y > -1) & (y < 2.5)
        for k in range(1, L + 1): hk = h0 / 2 ** k; l[(d < .75 * h0 + 8 * hk) | j & (hk > .09)] = k
        return l[None]
    C = cells.cut(lambda k, z: lay, lo, sh, h0, L, ns, lv, cap=8_000_000)
    for q, p in (('V', 3), ('X', 1), ('H', 1), ('A', 2)): C[q] = C[q] * I ** p
    p0 = 14e5 if way == 'in' else 5e5; p1 = p0 * pr; hi = dict(kind=1, p=p0, T=T0); lo_ = dict(kind=2, p=p1, T=T0); G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], [hi, lo_] if way == 'in' else [lo_, hi], R=RG, g=GA, lab=C['lab'])
    live = (C['X'][:, 1] < 0) == (way == 'in'); G.start(np.where(live, p0, p1), T0); r = max(pr, (2 / (GA + 1)) ** (GA / (GA - 1))); oc = ((x > 0) & (x < o)).sum() * s; full = oc * I * h0 * I * p0 / np.sqrt(RG * T0) * np.sqrt(2 * GA / (GA - 1) * (r ** (2 / GA) - r ** ((GA + 1) / GA))); e = 1 if way == 'in' else 0; T = .004; M = []
    for k in range(12):
        a = G.out()[:, 0].copy(); G.run(G.t + T); q = (G.out()[:, 0] - a) / T; M.append((-q[1 - e] / full, q[e] / full))
        if k > 1 and abs(M[-1][0] / M[-2][0] - 1) < .004 and abs(M[-1][1] / M[-1][0] - 1) < .006: break
    c = float(np.mean([M[-1], M[-2]])); d = dict(way=way, opening=o, cut=float(oc), ratio=pr, across=n, off=off, cells=G.n, C=c, balance=float(M[-1][1] / M[-1][0] - 1), repeat=float(M[-1][0] / M[-2][0] - 1), windows=len(M), steps=G.steps, floors=G.floored(), entropy=G.lawful(), kept=G.kept())
    if tell: print(json.dumps({k: round(v, 4) if isinstance(v, float) else v for k, v in d.items()}), flush=True)
    return d
if __name__ == '__main__':
    a = sys.argv[1:]; out = []
    if a[0] == 'all':
        for n in (.75, 1.5, 3, 6, 12, 20):
            for way, o, pr in (('in', .3, .8), ('out', .3, .3), ('out', .3, .8), ('in', 1., .9), ('out', 1., .8)):
                if o == 1. and n < 1.5: continue
                for off in ((0., .3, .7) if n < 7 else (.3,)): out.append(case(way, o, pr, n, off)); os.makedirs(HERE + '/results', exist_ok=True); json.dump(out, open(HERE + '/results/port_slot.json', 'w'))
    else: case(a[0], *map(float, a[1:5]))
