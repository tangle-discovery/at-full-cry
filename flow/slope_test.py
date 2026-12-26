"""Does the solver give the slope of a linear field back in every cell?  A tilted brick of gas cut out of the grid, two sizes of cells; the field a + b.x stands at the middle of the gas of each cell, joined cells as one.  Asked in every cell that has open neighbours in all three directions, down to the smallest share filled.
With the old division (by the volume alone) it must fail.  And once with a flat body pushed into the cells, as valve and piston do.   python slope_test.py      exit 0 if ls passes and old fails"""
import sys, numpy as np, warp as wp, gas3d as g3, cells
B = np.array([[2., -3., 5.]] * 5) * np.array([1., 100., -70., 30., 1e5])[:, None]; TOL = .002
def brick(tilt=.31):
    c, q = np.cos(tilt), np.sin(tilt); n, L, h0, lo = 4, 1, .1, (-.63, -.62, -.41); sh = (13, 13, 9); w = n << L; s = h0 / w; x = lo[0] + (np.arange(sh[0] * w) + .5) * s; y = lo[1] + (np.arange(sh[1] * w) + .5) * s
    def layer(k, z): X, Y = x[None, None], y[None, :, None]; Z = np.asarray(z)[:, None, None]; return ((np.abs(c * X + q * Y) < .413) & (np.abs(-q * X + c * Y + .2 * Z) < .271) & (np.abs(Z + .15 * X) < .2833)).astype(np.uint8)
    return cells.cut(layer, lo, sh, h0, L, n, lambda x, y, z: (np.broadcast_arrays(x, y, z)[0] > .05).astype(int), cap=400_000)
def ask(C, slope, body=False):
    G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], [], slope=slope); V, A, to = G.V, G.A, G.to; Xt = C['X'].copy()
    if body:          # a flat face square to x at x = -.2137: only whole cells are filled by it; cells already cut stay as they are, or go if they lie behind it
        X, H = C['X'], C['H']; lab = C['ix'][:, 0] * C['s'] + C['lo'][0]; xf = -.2137; full = C['V'] > .9999 * H ** 3; k = full & (lab < xf) & (lab + H > xf); v = C['V'].copy(); v[lab + H <= xf] = 0; v[k] *= (lab[k] + H[k] - xf) / H[k]; a = C['A'].copy(); i, j = C['a'], C['b']; ex = C['ex'].mean(1) if C['ex'].ndim > 1 else C['ex']
        for u in (i, j): a[v[u] <= 0] = 0
        side = np.abs(C['N'][:, 0]) < .5; m = np.where(k[i], v[i] / H[i] ** 3, 1.); m = np.minimum(m, np.where(k[j], v[j] / H[j] ** 3, 1.)); a[side] *= m[side]; Xt[k, 0] = (xf + lab[k] + H[k]) / 2; V = wp.array(v, dtype=wp.float32, device=G.dev); A = wp.array(a, dtype=wp.float32, device=G.dev); to = wp.array(g3.merge(v, H, i, j, a), dtype=wp.int32, device=G.dev); C = dict(C, V=v, A=a)
    t = to.numpy(); v = C['V']; gx = np.zeros((G.n, 3)); gv = np.zeros(G.n); np.add.at(gv, t, v); np.add.at(gx, t, v[:, None] * Xt); mid = (gx / np.maximum(gv, 1e-30)[:, None])[t]; at = mid if slope == 'ls' else Xt; W = 1. + at @ B.T; G.W.assign(W.astype(np.float32)); G.G.zero_(); XG, gi = G.slopes(V, V, A, to, 0); g = G.G.numpy()[gi.numpy()]
    lv = v > 0; i, j, a = C['a'], C['b'], C['A']; k = a > 0; op = np.zeros((G.n, 3)); D = np.abs(at[j] - at[i])
    for u in (i, j): np.add.at(op, u[k] if slope != 'ls' else t[u[k]], D[k] > .2 * C['H'][i[k]][:, None])
    op = op if slope != 'ls' else op[t]; ok = lv & (op > 0).all(1); err = np.abs(g - B[None]).max(2) / np.abs(B).max(1); e = err.max(1); r = v / C['H'] ** 3; cut = ok & (r < .999); w = np.argmax(np.where(ok, e, 0)); bad = int((e[ok] > TOL).sum())
    print(f'{slope:4s} {"body pushed in" if body else "brick at rest"}: {lv.sum()} cells, {cut.sum()} cut, smallest share {r[ok].min():.4f}; {(lv & ~ok).sum()} without neighbours in some direction, not asked; slope off by more than {TOL:.1%} in {bad} cells, worst {e[ok].max():.2%} of the slope in a cell {r[w]:.3f} full' + (f'; middles of gas off by {np.abs(XG.numpy() - mid)[lv].max() / .05:.1e} of a small cell' if slope == 'ls' else ''), flush=True); return bad
def round_body(h, xs=(.003, .0071, .0123)):
    "how wrong the estimated middle of the gas is beside round bodies: valve of 80 mm with its ring and 20 mm rods in the grid; true middle of each cell from 20^3 points.  A number, no pass or fail"
    import gas3d_test as gt, movers
    for x0 in xs:
        C = gt.valve(h, .0017); G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], [], lab=C['lab']); M = movers.Movers(G, C, [dict(lab=100, axis=(0., 0.), R=.04, prof=([-.3, -.015, -.0149999, .0149999, .015, .3], [.01, .01, 1., 1., .01, .01]), pos=lambda t: x0, edges=[-.01, .01])])
        V, A, to = M(0., 1e-9); v = V.numpy().astype(float); t = to.numpy(); H = C['H']; corner = C['lo'] + C['ix'] * C['s']; Xt = C['X'].copy(); m = 20; q = (np.arange(m) + .5) / m
        for i in np.where((C['lab'] == 100) & (v > 0) & (v < .9999 * C['V']))[0]:
            x, y, z = np.meshgrid(*(corner[i, d] + q * H[i] for d in range(3)), indexing='ij'); r = np.hypot(y, z); g = (r < .04) & (np.abs(x) < .09) & (r > np.where(np.abs(x - x0) < .015, 1., .01))
            if g.any(): Xt[i] = [x[g].mean(), y[g].mean(), z[g].mean()]
        gx = np.zeros((G.n, 3)); gv = np.zeros(G.n); np.add.at(gv, t, v); np.add.at(gx, t, v[:, None] * Xt); mid = (gx / np.maximum(gv, 1e-30)[:, None])[t]; B = np.array([[2., -3., 5.]] * 5) * np.array([1., 100., -70., 30., 1e5])[:, None]; G.W.assign((1. + mid @ B.T).astype(np.float32)); G.G.zero_(); XG, gi = G.slopes(V, V, A, to, 0); g = G.G.numpy()[gi.numpy()]
        lv = v > 0; e = (np.abs(g - B[None]).max(2) / np.abs(B).max(1)).max(1); k = np.zeros(G.n, bool); a = A.numpy() > 0; i, j = C['a'][a], C['b'][a]; hit = lv & (np.abs(XG.numpy() - mid).max(1) > 1e-3 * H); k |= hit; k[i[hit[j]]] = True; k[j[hit[i]]] = True; off = np.linalg.norm(XG.numpy() - mid, axis=1) / H; w = np.argmax(np.where(lv, e, 0))
        print(f'round valve, cells {h * 1e3:.0f} mm, at {x0 * 1e3:.1f} mm: {lv.sum()} cells, middle estimated wrong by over .1 % of a cell in {hit.sum()}, worst {off[lv].max():.3f} of a cell; slope there and next to it: worst {e[k & lv].max() if (k & lv).any() else 0:.1%} off, 99 of 100 under {np.quantile(e[k & lv], .99) if (k & lv).any() else 0:.1%}, middle {np.median(e[k & lv]) if (k & lv).any() else 0:.1%}; worst cell {v[w] / H[w] ** 3:.3f} full at {np.round(C["X"][w] * 1e3, 1).tolist()} mm; elsewhere worst {e[lv & ~k].max():.1%}', flush=True)
if __name__ == '__main__': C = brick(); q = {(s, b): ask(C, s, b) for s in ('ls', 'room', 'old') for b in (False, True)}; ok = q['ls', False] == 0 and q['ls', True] == 0 and q['old', False] > 0; print('passed: ls gives every slope back, the old division fails' if ok else 'FAILED'); [round_body(h) for h in (.01, .005)]; sys.exit(not ok)
