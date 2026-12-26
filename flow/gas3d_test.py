"""gas3d against exact answers, and against the five things a cut-cell code gets wrong most easily.   python gas3d_test.py [sod rest cycle shut wall level ...]
sod    shock tube on three meshes                     rest   gas at rest in a cut-up skew box stays at rest
cycle  a closed cylinder, the piston out and back: mass, energy against the work done, pressure against p V^gamma, three meshes
shut   a piston valve that covers its port completely: live steam on one side, what reaches the port; then it opens and shuts again
wall   a plate .3 in thick between 14 bar and 1 bar, cells two to four times as thick as the plate      level  the shock tube through a change of cell size, both ways"""
import sys, json, numpy as np, gas3d as g3, cells, movers; IN = .0254
def line(n): h = 1. / n; X = np.c_[(np.arange(n) + .5) * h, np.zeros(n), np.zeros(n)]; return X, np.full(n, h ** 3), np.full(n, h), np.arange(n - 1), np.arange(1, n), np.full(n - 1, h * h), np.tile([1., 0, 0], (n - 1, 1))
def exact(x, t): p, u, r1, r2 = .30313, .92745, .42632, .26557; a = 1.4 ** .5; s = x / t; return np.where(s < -a, 1., np.where(s < u - (1.4 * p / r1) ** .5, np.clip(2 / 2.4 - .4 / 2.4 / a * s, 0, 2) ** 5, np.where(s < u, r1, np.where(s < 1.75216, r2, .125))))
def gas(C, bounds=(), **k): return g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], list(bounds), **k)
def raster(fn, lo, shape, h0, n, L=0):
    w = n << L; s = h0 / w; x = lo[0] + (np.arange(shape[0] * w) + .5) * s; y = lo[1] + (np.arange(shape[1] * w) + .5) * s
    return lambda k, z: np.stack([np.broadcast_to(fn(x[None], y[:, None], q), (len(y), len(x))).astype(np.uint8) for q in z])
def tot(G): return G.E.numpy().astype(float).sum(0)
def sod():
    for n in (100, 200, 400):
        G = g3.Gas(*line(n), [], R=1.); x = G.Xn[:, 0]; G.start(np.where(x < .5, 1e5, 1e4), np.where(x < .5, 1e5, .1e5 / .125)); m0 = tot(G)[0]; T = .2 / 316.2278
        while G.t < T: G.pr(); G.step(min(G.dt(), T - G.t + 1e-12))
        print(f'sod {n}: mean density miss {np.abs(G.prims()[:, 0] - exact(x - .5, .2)).mean():.5f}, mass drift {tot(G)[0] / m0 - 1:.1e}')
def rest():
    c, q = np.cos(.31), np.sin(.31); fn = lambda x, y, z: (np.abs(c * x + q * y) < .413) & (np.abs(-q * x + c * y + .2 * z) < .271) & (abs(z) < .3333); C = cells.cut(raster(fn, (-.6, -.6, -.4), (12, 12, 8), .1, 4), (-.6, -.6, -.4), (12, 12, 8), .1, n=4)
    G = gas(C); G.start(14e5, 500.); m0 = tot(G)
    for _ in range(300): G.pr(); G.step(G.dt())
    print(f'rest: {G.n} cells, smallest {(C["V"] / C["H"] ** 3).min():.4f} of a cube; fastest gas after 300 steps {np.abs(G.prims()[:, 1:4]).max():.2e} m/s; mass, energy drift {tot(G)[0] / m0[0] - 1:.1e} {tot(G)[4] / m0[4] - 1:.1e}')
def cycle():
    R, x0, S = .11, .013, .2; g = 1.31          # bore 220 mm, 13 mm of clearance, 200 mm stroke: the gas is nearly at rest and p V^g holds
    for h, T, co in ((.02, .02, .45), (.0141, .02, .45), (.01, .02, .45), (.0141, .02, .225), (.0141, .02, .11), (.02, .08, .45), (.0141, .24, .45)):
        lo = (-.25 * h, -.1217, -.1191); sh = tuple(int(np.ceil(q / h)) + 1 for q in (.25, .243, .24)); C = cells.cut(raster(lambda x, y, z: np.where((x > 0) & (x < .235) & (y * y + z * z < R * R), 100, 0), lo, sh, h, 4), lo, sh, h, n=4)
        G = gas(C, R=288., g=g, co=co); th = .05; pos = lambda t: x0 + S * .5 * (1 - np.cos(2 * np.pi * t / T)) ; z = dict(lab=100, axis=(0., 0.), R=R, prof=([0., th, .4], [1., 1., 1.]), pos=pos); M = movers.Movers(G, C, [z]); G.start(5e5, 600.); m0 = tot(G); V0 = float(G.V.numpy().sum()); w = pm = 0.; G.pr(); Ar = C['V'].sum() / .235; dm = 0.
        while G.t < T:
            G.pr(); dt = min(G.dt(), T - G.t + 1e-9); G.step(dt); e = tot(G)
            if G.steps % 10 == 0: V = G.V.numpy(); p = G.prims()[:, 4]; pe = 5e5 * (V0 / V.sum()) ** g; pm = max(pm, abs((p * V).sum() / V.sum() / pe - 1)); dm = max(dm, abs(e[0] / m0[0] - 1))
            if abs(G.t - T / 2) < dt: mid = e[4] / (m0[4] * (V0 / float(G.V.numpy().sum())) ** (g - 1)) - 1
        wk = 1 - (x0 / (x0 + S)) ** (g - 1); print(f'cycle {h * 1e3:.1f} mm, {60 / T:.0f} rpm, Courant {co}: {G.n} cells, {G.steps} steps, volume {V0 * 1e3:.3f} l (exact {np.pi * R * R * x0 * 1e3:.3f}); worst mass miss {dm:.1e}, pressure against pV^g worst {pm:.2e}, energy at mid stroke against exact {mid:.2e}, energy after the full turn {e[4] / m0[4] - 1:.2e} = {(e[4] / m0[4] - 1) / wk * 100:.2f} % of the work of one stroke')
def valve(h, off=0.):
    "a round valve r 40 mm in a zone, one ring 30 mm long, a slot 20 mm wide all round it into a ring space"
    lo = (-.1 + off, -.0713, -.0709); sh = tuple(int(np.ceil(q / h)) + 1 for q in (.21, .143, .142)); fn = lambda x, y, z: np.where((y * y + z * z < .04 ** 2) & (np.abs(x) < .09), 100, np.where((y * y + z * z < .065 ** 2) & (y * y + z * z >= .04 ** 2) & (np.abs(x) < .01), 1, 0)); return cells.cut(raster(fn, lo, sh, h, 4), lo, sh, h, n=4)
def shut():          # several places of the grid against the slot: a crack shows only at some
    for h, off in ((.01, .0017), (.0071, .0017), (.0071, .0031), (.0071, .0052), (.005, .0017), (.005, .0008), (.0037, .0017)):
        C = valve(h, off); G = gas(C, R=288., g=1.31); T = .01; lift = lambda t: .013 * np.sin(np.pi * max(0., t - T) / T) ** 2 if T < t < 2 * T else 0.
        z = dict(lab=100, axis=(0., 0.), R=.04, prof=([-.3, -.015, -.0149999, .0149999, .015, .3], [.01, .01, 1., 1., .01, .01]), pos=lambda t: .003 + lift(t), edges=[-.01, .01]); M = movers.Movers(G, C, [z]); left = (C['lab'] == 100) & (C['X'][:, 0] < 0); port = C['lab'] == 1; G.start(np.where(left, 14e5, 1e5), 500.); m0 = tot(G); mp = lambda: float(G.E.numpy()[port, 0].astype(float).sum()); a = mp(); hist = []
        while G.t < 3 * T:
            G.pr(); G.step(min(G.dt(), 2e-5))
            if G.t <= T: b = mp()
            if G.t <= 2 * T: c = mp()
        d = mp(); A = M.Z[0]; print(f'shut {h * 1e3:.1f} mm: {G.n} cells, slot area {A["open0"] * 1e4:.3f} cm2 (exact {2 * np.pi * .04 * .02 * 1e4:.3f}, one flow direction counts |cos|+|sin|); shut 10 ms at 14 bar: port mass changes {b / a - 1:.1e}; opens and shuts: x{c / a:.3f}; shut again 10 ms: {d / c - 1:.1e}; whole mass {tot(G)[0] / m0[0] - 1:.1e}')
def crack():
    "a valve opens slowly from .05 in of lap to .05 in of opening and shuts again: where the flow begins, how it grows, and whether opening and closing agree"
    g = 1.31; c0 = np.sqrt(g) * (2 / (g + 1)) ** ((g + 1) / 2 / (g - 1)); e = .05 * IN; T = .05
    for h, off in ((.01, .0017), (.0071, .0017), (.0071, .0031), (.0071, .0052), (.005, .0017), (.005, .0008), (.0037, .0017)):
        lo = (-.1 + off, -.0713, -.0709); sh = tuple(int(np.ceil(q / h)) + 1 for q in (.21, .143, .142)); r2 = lambda y, z: y * y + z * z; fn = lambda x, y, z: np.where(x < -.085, np.where(r2(y, z) < .04 ** 2, 200, 0), np.where((r2(y, z) < .04 ** 2) & (np.abs(x) < .09), 100, np.where((r2(y, z) >= .04 ** 2) & (np.abs(x) < .01), np.where(r2(y, z) < .062 ** 2, 1, 201), 0))); C = cells.cut(raster(fn, lo, sh, h, 4), lo, sh, h, n=4)
        G = gas(C, [dict(kind=1, p=14e5, T=500.), dict(kind=2, p=1e5, T=500.)], R=288., g=g); op = lambda t: e * (1 - 2 * abs(1 - t / T)); z = dict(lab=100, axis=(0., 0.), R=.04, prof=([-.3, -.015, -.0149999, .0149999, .015, .3], [.01, .01, 1., 1., .01, .01]), pos=lambda t: .005 + op(t), edges=[-.01, .01]); movers.Movers(G, C, [z]); port = C['lab'] == 1; G.start(np.where((C['lab'] == 100) & (C['X'][:, 0] < 0), 14e5, 1e5), 500.)
        q = lambda: float(G.E.numpy()[port, 0].astype(float).sum() + G.out()[1, 0]); D = [(0., q())]
        for k in range(200): G.run(2 * T * (k + 1) / 200); D.append((G.t, q()))
        D = np.array(D); t = (D[1:, 0] + D[:-1, 0]) / 2; m = np.diff(D[:, 1]) / np.diff(D[:, 0]); o = np.array([op(u) for u in t]); ide = c0 * 14e5 / np.sqrt(288. * 500.) * 2 * np.pi * .04; r = {}
        for nm, i in (('opening', t < T), ('closing', t > T)): j = i & (o > .3 * e); a, b = np.polyfit(o[j], m[j], 1); r[nm] = (-b / a, a / ide, np.abs(m[j] - (a * o[j] + b)).max() / m.max()); r[nm + ' shut'] = np.abs(m[i & (o < -.05 * e)]).max() / m.max()
        up = np.interp(o[t > T][::-1], o[t < T], m[t < T]); dn = m[t > T][::-1]; k = o[t > T][::-1] > .1 * e; print(f'crack {h * 1e3:.1f} mm, off {off * 1e3:.1f}: {G.n} cells; opened .05 in = {e / h:.2f} cell; flow begins at {r["opening"][0] / IN:+.4f} in ({r["opening"][0] / h:+.3f} cell) opening, {r["closing"][0] / IN:+.4f} closing; coefficient {r["opening"][1]:.3f} / {r["closing"][1]:.3f}; worst bend from the straight line {r["opening"][2] * 100:.1f} / {r["closing"][2] * 100:.1f} % of the most; opening against closing worst {np.abs(up - dn)[k].max() / m.max() * 100:.1f} %; while shut {max(r["opening shut"], r["closing shut"]):.1e} of the most', flush=True)
def mixed():
    "a moving zone with cells of two sizes: the closed cylinder with the change of size in the piston's way, and the valve with finer cells round its slot: shut, open, shut"
    R, x0, S, g = .11, .013, .2, 1.31; h = .02; lo = (-.25 * h, -.1217, -.1191); sh = tuple(int(np.ceil(q / h)) + 1 for q in (.25, .243, .24)); C = cells.cut(raster(lambda x, y, z: np.where((x > 0) & (x < .235) & (y * y + z * z < R * R), 100, 0), lo, sh, h, 8), lo, sh, h, 1, 4, lambda x, y, z: np.broadcast_to((x < .1) & (y < .03), np.broadcast_shapes(np.shape(x), np.shape(y), np.shape(z))).astype(int))
    G = gas(C, R=288., g=g); T = .02; pos = lambda t: x0 + S * .5 * (1 - np.cos(2 * np.pi * t / T)); movers.Movers(G, C, [dict(lab=100, axis=(0., 0.), R=R, prof=([0., .05, .4], [1., 1., 1.]), pos=pos)]); G.start(5e5, 600.); m0 = tot(G); V0 = float(G.V.numpy().sum()); dm = pm = vm = 0.; Ar = V0 / x0
    while G.t < T:
        G.pr(); G.step(min(G.dt(), T - G.t + 1e-9)); e = tot(G); dm = max(dm, abs(e[0] / m0[0] - 1))
        if G.steps % 10 == 0: V = G.V.numpy(); p = G.prims()[:, 4]; pm = max(pm, abs((p * V).sum() / V.sum() / (5e5 * (V0 / V.sum()) ** g) - 1)); vm = max(vm, abs(V.sum() / (Ar * pos(G.t)) - 1))
    print(f'mixed, closed cylinder: {G.n} cells of {np.unique(C["H"]).round(4).tolist()} m; mass {dm:.1e}, volume against the piston {vm:.1e}, pressure against pV^g {pm:.2e}, energy after the turn {e[4] / m0[4] - 1:.2e}', flush=True)
    for h, off in ((.01, .0017), (.0071, .0031)):
        lo = (-.1 + off, -.0713, -.0709); sh = tuple(int(np.ceil(q / h)) + 1 for q in (.21, .143, .142)); fn = lambda x, y, z: np.where((y * y + z * z < .04 ** 2) & (np.abs(x) < .09), 100, np.where((y * y + z * z < .065 ** 2) & (y * y + z * z >= .04 ** 2) & (np.abs(x) < .01), 1, 0)); C = cells.cut(raster(fn, lo, sh, h, 16), lo, sh, h, 2, 4, lambda x, y, z: (lambda x, y, z: np.where((np.abs(x) < .018) & (np.abs(np.hypot(y, z) - .04) < .012), 2, np.where((np.abs(x) < .035) & (np.hypot(y, z) > .02), 1, 0)))(*np.broadcast_arrays(x, y, z)))
        G = gas(C, R=288., g=1.31); T = .01; lift = lambda t: .013 * np.sin(np.pi * max(0., t - T) / T) ** 2 if T < t < 2 * T else 0.; movers.Movers(G, C, [dict(lab=100, axis=(0., 0.), R=.04, prof=([-.3, -.015, -.0149999, .0149999, .015, .3], [.01, .01, 1., 1., .01, .01]), pos=lambda t: .003 + lift(t), edges=[-.01, .01])]); port = C['lab'] == 1; G.start(np.where((C['lab'] == 100) & (C['X'][:, 0] < 0), 14e5, 1e5), 500.); m0 = tot(G); mp = lambda: float(G.E.numpy()[port, 0].astype(float).sum()); a = [mp()]
        for t in (T, 2 * T, 3 * T): G.run(t); a.append(mp())
        print(f'mixed, valve: {G.n} cells of {np.unique(C["H"]).round(5).tolist()} m; shut: port mass changes {a[1] / a[0] - 1:.1e}; opens and shuts: x{a[2] / a[1]:.3f}; shut again {a[3] / a[2] - 1:.1e}; whole mass {tot(G)[0] / m0[0] - 1:.1e}', flush=True)
def wall():
    t = .3 * IN; q = np.tan(.35)
    for h in (.0305, .0152):
        lo = (-.2, -.2, -.1); sh = tuple(int(round(u / h)) for u in (.4, .4, .2)); d = lambda x, y: (x + q * y) / (1 + q * q) ** .5; fn = lambda x, y, z: np.where(np.abs(d(x, y)) < t / 2, 0, 1); C = cells.cut(raster(fn, lo, sh, h, max(4, int(np.ceil(h / t * 2.5)))), lo, sh, h, n=max(4, int(np.ceil(h / t * 2.5)))); G = gas(C); L = d(C['X'][:, 0], C['X'][:, 1]) < 0; G.start(np.where(L, 14e5, 1e5), 450.); m0 = G.E.numpy()[L, 0].astype(float).sum()
        for _ in range(400): G.pr(); G.step(G.dt())
        print(f'wall {h * 1e3:.1f} mm cells, plate {t * 1e3:.1f} mm, askew: {G.n} cells; live side loses {G.E.numpy()[L, 0].astype(float).sum() / m0 - 1:.1e} of its mass in 400 steps, fastest gas {np.abs(G.prims()[:, 1:4]).max():.1e} m/s; mean pressure of the cold side {G.prims()[~L, 4].mean():.0f} Pa')
def level():
    for n in (50, 100):
        for fine in (0, 1, 2):
            h = 1. / n; lo = (0., 0., 0.); sh = (n, 2, 2); lv = (lambda x, y, z: (x > .3) & (x < .75)) if fine == 1 else (lambda x, y, z: ~((x > .3) & (x < .75))) if fine == 2 else None; C = cells.cut(raster(lambda x, y, z: np.ones_like(x), lo, sh, h, 2, 1), lo, sh, h, L=1, n=2, level=lv); G = gas(C, R=1.); x = C['X'][:, 0]; G.start(np.where(x < .5, 1e5, 1e4), np.where(x < .5, 1e5, .1e5 / .125)); m0 = tot(G); T = .2 / 316.2278
            while G.t < T: G.pr(); G.step(min(G.dt(), T - G.t + 1e-12))
            W = G.prims(); print(f'level {n} coarse cells, {("all coarse", "fine in the middle", "coarse in the middle")[fine]}: mean density miss {(np.abs(W[:, 0] - exact(x - .5, .2)) * C["V"]).sum() / C["V"].sum():.5f}, mass drift {tot(G)[0] / m0[0] - 1:.1e}, sideways gas {np.abs(W[:, 2:4]).max():.2f} m/s of 293')
def speed():
    import time
    for n in (64, 128, 200):
        lo = (0., 0., 0.); sh = (n,) * 3; C = cells.cut(raster(lambda x, y, z: (x - .5) ** 2 + (y - .5) ** 2 + (z - .5) ** 2 < .24, lo, sh, 1. / n, 2), lo, sh, 1. / n, n=2, cap=n ** 3 + 1000); G = gas(C); G.start(np.where(C['X'][:, 0] < .5, 5e5, 1e5), 400.); [(G.pr(), G.step(G.dt())) for _ in range(5)]; t = time.time(); [(G.pr(), G.step(G.dt())) for _ in range(100)]; G.E.numpy(); t = (time.time() - t) / 100
        print(f'speed: {G.n} cells on {G.dev}: {t * 1e3:.2f} ms a step, {G.n / t / 1e6:.0f} million cells a second')
if __name__ == '__main__': [globals()[q]() for q in (sys.argv[1:] or ['sod', 'rest', 'cycle', 'shut', 'wall', 'level'])]
