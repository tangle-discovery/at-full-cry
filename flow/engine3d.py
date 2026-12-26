"""The running engine by gas3d: both piston valves and both pistons moving in the spaces cut from her own solids (engine_geom.py), through nozzle, smokebox and stack, the fire answering the draught.
Given: total pressure ahead of the chests over the turn (beats.mjs), the resistances and volume of tubes, bed and ash pan (physics/boiler.mjs), 1 atm outside the stack.  One perfect gas, R 288, gamma 1.31, steam at the temperature that gives it its true p v.
Not solved: friction on walls, heat to walls and condensation, leakage past rings, throttle to chest; the cover is a flat end that keeps the clearance volume of the solids.
LIMIT FOR THE DRAUGHT, written on 24 December 2026 before the first run on the solids of 8bfa189 (what the port alone does to it, +1.5 to +6.5 % by the one-dimensional model, was known already):
  a mean smokebox draught is stated only if the two finest meshes of the engine differ by less than 5 % in it, the last turn from the one before by less than 2 %, and always with an error band that adds up, not averages, four parts:
  the port's cells, the engine's mesh, one gas for two (+4.7 %, twogas.py), and the ejector's miss in entrained gas against its published test (9 % and more).
  Wrong against right setting: a change in draught is claimed only if it is more than twice the change between those two meshes.  The coarse run on .4 in cells claims nothing about draught.
  python engine3d.py cut GEOMDIR OUT.npz H      H finest cell, in: ports, valves, jet; cylinders and exhaust twice, smokebox four times that
  python engine3d.py run CELLS.npz STATE.json OUTDIR TURNS [COURANT [TABLE.json]]      goes on from OUTDIR/save.npz; FLOW_FROM: see run"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); IN = .0254; ATM = 101325.; RS, GA = 288., 1.31
X0, YC, ZC, YV, ZV = 184., -44.5, 41., -50.5, 67.; RV, RC, XE = 6.025, 13.51, dict(f=24.63, b=24.70); XA, XB = 12.005, 14.995; XS = dict(f=17.5, b=17.7); ROD = dict(f=1.75, b=2.25); STROKE = 27.9688; CLEAR = dict(f=1287., b=1262.)          # commit 8bfa189. Clearance with the room round the rod up to the packing (1259 and 1211 to the plugs of the leak test): steam fills it. XE: flat ends of the chest that hold the volume of the real ones, which run to about 25.5 round a small nose at the spindle
EDGE = dict(f=(13.32, 15.44), b=(-15.38, -13.32))          # edges of the bushing slots, from the solids: read again by slots() and refused if they differ
PV = [(0, 2.9), (7.5, 2.9), (8.5, 3.0), (9.5, 3.26), (10, 3.51), (10.5, 3.76), (11, 4.2), (11.3, 4.47), (11.6, 4.9), (XA, 5.25)]; AREA = {e: np.pi * (RC ** 2 - ROD[e] ** 2) for e in 'fb'}
LAB = dict(steam_R=1, steam_L=2, front_R=3, front_L=4, back_R=5, back_L=6, exhaust=7); ZONE = dict(valve_R=100, valve_L=101, cyl_R=102, cyl_L=103); BND = dict(steam_R=200, steam_L=201, stacktop=202, tubes=203)
def flat(K): return {e: (CLEAR[e] - K['volumes'][n + '_R']) / AREA[e] for e, n in (('f', 'front'), ('b', 'back'))}          # gap at dead centre between a flat cover and the piston
def load(geo):
    import manifold3d as m3
    K = json.load(open(geo + '/engine.json')); P = {}
    for k in LAB: z = np.load(f'{geo}/{k}.npz'); P[k] = m3.Manifold(m3.Mesh(vert_properties=z['v'], tri_verts=z['t']))
    return K, P
def slots(P):
    "x of the slot edges in each valve bushing, from the port solids just outside the valve bore"
    o = {}
    for e, k in (('f', 'front_R'), ('b', 'back_R')): m = P[k].to_mesh(); v = np.asarray(m.vert_properties)[:, :3]; on = np.abs(np.hypot(v[:, 1] - YV, v[:, 2] - ZV) - RV) < .004; o[e] = (float(v[on, 0].min() - X0), float(v[on, 0].max() - X0))
    return o
def filler():
    import numba as nb
    @nb.njit
    def fill(M, X, Y, st, q, x0, y0, s):          # even-odd along rows
        c = np.empty(4000)
        for j in range(M.shape[0]):
            yy = y0 + (j + .5) * s; m = 0
            for i in range(len(st) - 1):
                p, e = st[i], st[i + 1]
                for k in range(p, e):
                    k2 = k + 1 if k + 1 < e else p
                    if (Y[k] <= yy) != (Y[k2] <= yy): c[m] = X[k] + (yy - Y[k]) / (Y[k2] - Y[k]) * (X[k2] - X[k]); m += 1
            if m == 0: continue
            d = np.sort(c[:m])
            for i in range(0, m - 1, 2):
                u = max(0, int(np.ceil((d[i] - x0) / s - .5))); v = min(M.shape[1], int(np.ceil((d[i + 1] - x0) / s - .5)))
                for k in range(u, v): M[j, k] = q
    return fill
def cut(geo, out, h):
    import numba as nb, cells
    K, parts = load(geo); ed = slots(parts); print('slot edges', ed); B = np.array([p.bounding_box() for p in parts.values()]); lo, hi = B[:, :3].min(0), B[:, 3:].max(0); L = 2; h0 = 4 * h; n = 4; xt = K['K']['X0'] - 2.95; top = hi[2]; zs = parts['steam_R'].bounding_box()[5]
    a = np.array([min(lo[0], X0 - XE['b']) - h0, 0, min(lo[2], ZC - RC) - .013]); ny = int(np.ceil(max(hi[1], -YC + RC) / h0)) + 1; a[1] = -ny * h0; q = np.linspace(0, h, 400, endpoint=False); sl = np.min([(lambda u: u if k else 1 - u)(((X0 + ed[e][k] - a[0] + q) / h) % 1) for e in 'fb' for k in (0, 1)], 0); a[0] -= q[np.argmax(sl)]; print(f'grid moved {q[np.argmax(sl)]:.3f} in: every slot edge has at least {sl.max():.2f} of a cell of slot beside it')          # a sliver of slot in a cell opens late
    sh = (int(np.ceil((max(hi[0], X0 + XE['f']) + h0 - a[0]) / h0)), 2 * ny, int(np.ceil((top + h0 - a[2]) / h0))); w = n << L; s = h0 / w; x = a[0] + (np.arange(sh[0] * w) + .5) * s; y = a[1] + (np.arange(sh[1] * w) + .5) * s; bb = {k: p.bounding_box() for k, p in parts.items()}
    fill = filler()
    def layer(k, z):
        M = np.zeros((w, len(y), len(x)), np.uint8)
        for i, zz in enumerate(z):
            for nm, p in parts.items():
                if not bb[nm][2] < zz < bb[nm][5]: continue
                P = p.slice(float(zz)).to_polygons()
                if len(P): q = np.concatenate(P).astype(float); fill(M[i], q[:, 0], q[:, 1], np.cumsum([0] + [len(u) for u in P]), LAB[nm], a[0], a[1], s)
            for nm, q in ZONE.items():
                sg = 1 if nm[-1] == 'R' else -1; yc, zc, R, e0, e1 = (YV, ZV, RV, -XE['b'], XE['f']) if nm[0] == 'v' else (YC, ZC, RC, -XS['b'], XS['f'])
                if abs(zz - zc) < R: half = (R * R - (zz - zc) ** 2) ** .5; M[i][np.ix_(np.abs(y - sg * yc) < half, (x - X0 > e0) & (x - X0 < e1))] = q
            O = M[i] == 0; mid = np.abs(x - X0) < 8
            if zs < zz < zs + h0: M[i][O & (y[:, None] < -30) & mid] = 200; M[i][O & (y[:, None] > 30) & mid] = 201
            if zz > top: M[i][:] = 202
            elif zz > 82: M[i][:, x < xt] = 203
        return M
    def level(X, Y, Z):
        q = np.abs(Y); near = lambda yc, zc, r: np.hypot(q + yc, Z - zc) < r + .9 * h0; X, q, Z = np.broadcast_arrays(X, q, Z); l = np.zeros(X.shape, int); r = np.hypot(X - X0, q); c = X - X0
        l[(Z < 84) | (r < 15) & (Z < 184)] = 1; port = (np.abs(np.abs(c) - 15.5) < 4.5) & (q > 30) & (Z > 41) & (Z < 78); cyl = near(YC, ZC, RC) & (np.abs(c) < XS['b'] + h0); l[port & ~cyl] = 2; l[near(YV, ZV, RV) & (np.abs(c) < XE['f'] + h0) & ~cyl] = 2; l[(r < 6.4 + .11 * np.maximum(Z - 100, 0)) & (Z > 92) & (Z < 126)] = 2; return l
    t = time.time(); C = cells.cut(layer, a, sh, h0, L, n, level, cap=int(6e6 * (.2 / h) ** 3) + 400_000, say=20); sec = time.time() - t; C['info'] = json.dumps(dict(h=h, geo=K['source'], volumes=K['volumes'], areas=K['areas'], flat=flat(K), slots=ed, seconds=sec)); np.savez(out, **C); b, V, lab = C['b'], C['V'], C['lab']
    print(f'{len(V)} cells, {len(b)} faces, {sec:.0f} s; volume of cells / of solids:', {k: round(float(V[lab == q].sum() / K['volumes'][k]), 4) for k, q in LAB.items()}, 'zones', {k: round(float(V[lab == q].sum()), 1) for k, q in ZONE.items()}, 'levels per zone', {k: np.unique(C['H'][lab == q]).round(3).tolist() for k, q in ZONE.items()})
    print('open to the boundaries, sq in:', {k: round(float(C['A'][b == -1 - (q - 200)].sum()), 1) for k, q in BND.items()}, 'solids', {k: round(K['areas'].get(k, 0), 1) for k in BND})
    for q in (0, 1): i = (b >= 0) & (np.minimum(lab[C['a']], lab[np.maximum(b, 0)]) != np.maximum(lab[C['a']], lab[np.maximum(b, 0)])); u, k = np.unique(np.stack([np.minimum(lab[C['a']], lab[np.maximum(b, 0)])[i], np.maximum(lab[C['a']], lab[np.maximum(b, 0)])[i]], 1), axis=0, return_inverse=True); print('spaces that touch (labels, sq in as |cos|+|sin|):', {tuple(map(int, p)): round(float(C['A'][i][k.ravel() == j].sum()), 1) for j, p in enumerate(u)}); break
def fourier(v, n=16): c = np.fft.rfft(v) / len(v); c[n:] = 0; k = np.arange(1, n); return lambda d: float(np.real(c[0] + 2 * np.sum(c[1:n] * np.exp(1j * k * np.radians(d)))))
def motion(setting, gear): M = json.load(open(next(q for q in (HERE + '/geom/valve_motion.json', HERE + '/../dense/valve_motion.json') if os.path.exists(q))))['settings'][setting]['gears'][gear]['sides']; return {q: (fourier(np.array(M[n]['piston_in'])), fourier(np.array(M[n]['valve_in']))) for q, n in (('R', 'right'), ('L', 'left'))}
def ports(v, ed, h, table):
    "factor behind and ahead of the middle: each port is open to steam on its inner edge or to exhaust on its outer, never both"
    o = []
    for k, g in (('b', -1), ('f', 1)): a, b = sorted(g * q for q in ed[k]); u = g * v; i, x = XA + u - a, b - XB - u; w = 'in' if i > 0 else 'out'; o.append(float(np.interp(min(max(i, x, 0.), b - a) / h, table['across'], table[w])))
    return o
def zones(info, mo, deg, table=None):
    "table: {across: [openings in cells], in: [...], out: [...]}: factor on the opening where the grid is too coarse for its throat (made by port_slot.py; steam in through the inner edge, exhaust through the outer)"
    fl, ed = info['flat'], info['slots']; Z = []; e = 1e-4; pv = [(-50, 1.), (-XB - e, 1.), (-XB, 99.), (-XA, 99.), (-XA + e, 5.25)] + [(-x, r) for x, r in PV[-2:0:-1]] + PV[:-1] + [(XA - e, 5.25), (XA, 99.), (XB, 99.), (XB + e, 1.), (50, 1.)]; b, f = -XS['b'] + fl['b'], XS['f'] - fl['f'] - STROKE; pc = [(b - 40, ROD['b']), (b - e, ROD['b']), (b, 99.), (f, 99.), (f + e, ROD['f']), (f + 40, ROD['f'])]; I = lambda p: ([x * IN for x, _ in p], [r * IN for _, r in p])
    for q, sg in (('R', 1), ('L', -1)):
        p, v = mo[q]; Z.append(dict(lab=ZONE['valve_' + q], axis=(sg * YV * IN, ZV * IN), R=RV * IN, prof=I(pv), pos=lambda t, v=v: (X0 + v(deg(t))) * IN, edges=[(X0 + x) * IN for k in 'bf' for x in ed[k]], mid=X0 * IN, **({'scale': (lambda t, v=v: ports(v(deg(t)), ed, info['h'], table))} if table else {}))); Z.append(dict(lab=ZONE['cyl_' + q], axis=(sg * YC * IN, ZC * IN), R=RC * IN, prof=I(pc), pos=lambda t, p=p: (X0 + p(deg(t))) * IN))
    return Z, .5 * (b + f)
GROUPS = ['steam_R', 'steam_L', 'front_R', 'front_L', 'back_R', 'back_L', 'exhaust', 'live_R', 'live_L', 'cyl_bR', 'cyl_bL', 'cyl_fR', 'cyl_fL', 'nozzle', 'choke', 'box']
def groups(C):
    X = C['X']; lab = C['lab']; g = np.full(len(lab), -1); g2 = g.copy()
    for k, q in LAB.items(): g[lab == q] = q - 1
    for k, n in (('valve_R', 'live_R'), ('valve_L', 'live_L'), ('cyl_R', 'cyl_bR'), ('cyl_L', 'cyl_bL')): g[lab == ZONE[k]] = GROUPS.index(n)
    r = np.hypot(X[:, 0] - X0, X[:, 1]); ex = lab == LAB['exhaust']; top = lambda z: np.abs(X[:, 2] - z) < C['H'] / 2 * .999
    g2[ex & top(97.03) & (r < 5)] = GROUPS.index('nozzle'); g2[ex & top(120.03) & (r < 9.5)] = GROUPS.index('choke'); g2[ex & (X[:, 0] > 200) & (X[:, 2] > 105)] = GROUPS.index('box'); return g.astype(np.int32), g2.astype(np.int32)
def planes(C, n=(320, 200)):
    "cells under the points of the three pictures: each cylinder with its valve (plane through both axes) and the middle of the front end"
    from scipy.spatial import cKDTree
    T = cKDTree(C['X']); out = {}; d = np.array([0, YV - YC, ZV - ZC]); d /= np.linalg.norm(d); xs = X0 + np.linspace(-24, 24, n[0]); u = np.linspace(-15, 38, n[1])
    P = {'side_' + q: np.array([X0, sg * YC, ZC])[None, None] + (xs[None, :, None] - X0) * np.array([1., 0, 0]) + u[:, None, None] * d * (1, sg, 1) for q, sg in (('R', 1), ('L', -1))}; P['middle'] = np.stack(np.broadcast_arrays(np.linspace(145, 232, n[0])[None, :], .03, np.linspace(66, 182, n[0])[:, None]), -1)
    for k, p in P.items():
        q = p.reshape(-1, 3); D, i = T.query(q, k=12); lo = C['lo'] + C['ix'][i] * C['s']; inside = ((q[:, None] >= lo - 1e-9) & (q[:, None] < lo + C['H'][i][..., None])).all(-1); j = np.argmax(inside, 1); out[k] = np.where(inside.any(1), i[np.arange(len(q)), j], -1).reshape(p.shape[:2])
    return out
def steam_T():
    "true temperature of steam from pressure and T* = p v / R, by physics/steam.mjs (flow/geom/state/steam_T.json, written by steam_table.mjs)"
    q = json.load(open(HERE + '/geom/state/steam_T.json')); p, T, S = np.array(q['p']), np.array(q['T']), np.array(q['Tstar'])
    def f(pp, ts): i = min(max(np.searchsorted(p, pp) - 1, 0), len(p) - 2); u = (pp - p[i]) / (p[i + 1] - p[i]); return float(np.interp(ts, S[i] * (1 - u) + S[i + 1] * u, T))
    return f
def run(cellfile, statefile, out, turns, co=.45, table=None, frames=180, every=16):          # surroundings FLOW_NOTE: a line kept in the head of every result; FLOW_GAS: the tubes' resistance times this, to see what the gas side does to the beats
    import warp as wp, gas3d as g3, movers
    f = wp.float32; dd = wp.float64; os.makedirs(out, exist_ok=True); z = np.load(cellfile); C = {k: z[k] for k in z.files}; info = json.loads(str(C.pop('info'))); st = json.load(open(statefile)); w = 6. * st['rpm']; deg = lambda t: st['start'] + w * t; mo = motion(st['setting'], st['gear']); Z, mid = zones(info, mo, deg, json.load(open(table)) if table else None); gi, g2 = groups(C); pic = planes(C); g = st['gas']; g['kT'] *= float(os.environ.get('FLOW_GAS', 1)); info['note'] = os.environ.get('FLOW_NOTE', ''); T1 = 60. / st['rpm']; lab = C['lab']; XI = C['X'].copy()
    for k, p in (('X', 1), ('V', 3), ('H', 1), ('A', 2), ('ex', 1), ('lo', 1)): C[k] = C[k] * IN ** p
    C['s'] = float(C['s']) * IN; At = float(C['A'][C['b'] == -4].sum()); p0 = [st['chest'][d]['p'] for d in (0, 1)]; bd = [dict(kind=1, p=p0[0], T=st['T_steam']), dict(kind=1, p=p0[1], T=st['T_steam']), dict(kind=2, p=ATM, T=g['Tsb'], cls=1), dict(kind=3, T=g['Tsb'], m=st['mt'] / At, cls=1)]
    G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], bd, R=RS, g=GA, co=co, lab=lab, cls=(lab == LAB['exhaust']) & (XI[:, 2] >= 97)); la, lb = np.minimum(lab[C['a']], lab[C['b']]), np.maximum(lab[C['a']], lab[C['b']]); G.set_gate(np.where((C['b'] >= 0) & (la >= 3) & (la <= 6) & (lb >= 100) & (lb <= 101))[0]); M = movers.Movers(G, C, Z); n = G.n; dev = G.dev
    @wp.kernel
    def k_sum(W: wp.array(dtype=g3.f5), V: wp.array(dtype=f), H: wp.array(dtype=f), X: wp.array(dtype=wp.vec3), a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), pm: wp.vec2, S: wp.array2d(dtype=dd)):
        i = wp.tid(); v = V[i]
        if v <= 0.: return
        q = W[i]; m = a[i]
        if m == 9 or m == 10:
            if X[i][0] > pm[m - 9]: m = m + 2
        if m >= 0: wp.atomic_add(S, m, 0, dd(v)); wp.atomic_add(S, m, 1, dd(q[0] * v)); wp.atomic_add(S, m, 2, dd(q[4] * v)); wp.atomic_add(S, m, 3, dd(q[0] * q[3] * v / H[i]))
        k = b[i]
        if k >= 0: wp.atomic_add(S, k, 0, dd(v)); wp.atomic_add(S, k, 1, dd(q[0] * v)); wp.atomic_add(S, k, 2, dd(q[4] * v)); wp.atomic_add(S, k, 3, dd(q[0] * q[3] * v / H[i]))
    # heat to the walls by a handbook figure (switch FLOW_WALLS=1): the law of physics/engine.mjs, hCyl (p / 5 bar)^.8 on heads, bore and passage, iron held at the temperature the one-dimensional model settles at; taken evenly from the gas of each cylinder end with its port
    walls = os.environ.get('FLOW_WALLS') == '1'; END = dict(fR=(2, 11), bR=(4, 9), fL=(3, 12), bL=(5, 10)); Tt = steam_T() if walls else None; hp = json.load(open(HERE + '/geom/state/steam_T.json')) if walls else {}; Qe = np.zeros(4); law = np.zeros(4); info['walls'] = 'heat to the walls by a handbook figure' if walls else 'no heat to the walls'
    @wp.kernel
    def k_heat(E: wp.array(dtype=g3.d5), V: wp.array(dtype=f), X: wp.array(dtype=wp.vec3), a: wp.array(dtype=wp.int32), pm: wp.vec2, q: wp.vec4, S: wp.array(dtype=dd)):          # q: J of this step per m3 of each end
        i = wp.tid(); m = a[i]; k = -1
        if m == 9 or m == 10:
            if X[i][0] > pm[m - 9]: m = m + 2
        if m == 2 or m == 11: k = 0
        if m == 4 or m == 9: k = 1
        if m == 3 or m == 12: k = 2
        if m == 5 or m == 10: k = 3
        if k >= 0 and V[i] > 0.: h = dd(q[k] * V[i]); w = E[i]; w[4] = w[4] - h; E[i] = w; wp.atomic_add(S, k, h)
    took = wp.zeros(4, dtype=dd, device=dev); vol = np.ones(4)
    def heat_law(s):
        for k, (nm, (a_, b_)) in enumerate(END.items()): V_, m_ = s[a_, 0] + s[b_, 0], s[a_, 1] + s[b_, 1]; p_ = (s[a_, 2] + s[b_, 2]) / V_; A_ = AREA[nm[0]] * IN ** 2; Aw = 2 * A_ + np.pi * 27 * IN * max(V_ - CLEAR[nm[0]] * IN ** 3, 0.) / A_ + hp['Apass']; Qe[k] = hp['hCyl'] * (p_ / 5e5) ** .8 * Aw * (Tt(p_, p_ * V_ / (m_ * RS)) - st['Tw'][k]); vol[k] = V_
    ga, gb = wp.array(gi, dtype=wp.int32, device=dev), wp.array(g2, dtype=wp.int32, device=dev); S = wp.zeros((len(GROUPS), 4), dtype=dd, device=dev); pt = lambda t: [mo[q][0](deg(t)) + X0 + mid for q in 'RL']
    def sums(): S.zero_(); wp.launch(k_sum, n, [G.W, G.V, G.H, G.X, ga, gb, wp.vec2(*[x * IN for x in pt(G.t)])], [S], device=dev); return S.numpy()
    P = np.full(n, ATM + st['ps']); T = np.full(n, g['Tsb']); val = lambda i, p, t: (P.__setitem__(i, p), T.__setitem__(i, t)); x = XI[:, 0]; ex = lab == LAB['exhaust']; val(ex & (XI[:, 2] < 97), st['pe'], st['T_exh'])
    for d, q in enumerate('RL'):
        val(lab == LAB['steam_' + q], p0[d], st['T_steam']); i = lab == ZONE['valve_' + q]; vx = X0 + mo[q][1](st['start']); live = np.abs(x - vx) < .5 * (XA + XB); val(i & live, p0[d], st['T_steam']); val(i & ~live, st['exh'][d], st['T_exh']); px = pt(0.)[d]
        for e, nm in (('f', 'front'), ('b', 'back')): c = st['cyl'][2 * d + (e == 'b')]; val((lab == LAB[f'{nm}_{q}']) | (lab == ZONE['cyl_' + q]) & ((x > px) == (e == 'f')), c['p'], c['T'])
    U0 = None; src = os.environ.get('FLOW_FROM')
    if src and not os.path.exists(f'{out}/save.npz'):          # FLOW_FROM=CELLS.npz,SAVE.npz: start from the state of another grid at the end of a whole turn: each cell takes the gas of the nearest cell of the other grid in the same space
        from scipy.spatial import cKDTree; cz, sv = (np.load(q) for q in src.split(',')); ts = float(sv['t']); assert abs(ts / T1 - round(ts / T1)) < 1e-4, 'the other run does not stand at the end of a turn'; W0 = sv['E'] / np.maximum(sv['V'], 1e-30)[:, None]; live0 = sv['V'] > 1e-3 * (cz['H'] * IN) ** 3
        def space(X, L):
            k = L.astype(int) * 4
            for d, q in enumerate('RL'):
                i = L == ZONE['valve_' + q]; c = X[i, 0] - X0 - mo[q][1](st['start']); k[i] += np.where(c < -.5 * (XA + XB), 0, np.where(c > .5 * (XA + XB), 2, 1)); i = L == ZONE['cyl_' + q]; k[i] += X[i, 0] > pt(0.)[d]
            return k
        ka, kb_ = space(cz['X'], cz['lab']), space(XI, lab); j = np.full(n, -1)
        for k in np.unique(kb_): i0 = np.where((ka == k) & live0)[0]; i1 = np.where(kb_ == k)[0]; j[i1] = i0[cKDTree(cz['X'][i0]).query(XI[i1])[1]]
        rho = W0[j, 0]; U0 = W0[j, 1:4] / rho[:, None]; P = (GA - 1) * (W0[j, 4] - .5 * rho * (U0 ** 2).sum(1)); T = P / rho / RS; st = dict(st); st['mt'], st['pf'] = float(sv['ode'][0]), float(sv['ode'][1]); info['from'] = f'started from the state of {src}, turn {round(ts / T1)}'
    G.start(P, T, U0); m, pf = st['mt'], st['pf']; ser, fr = [], []; nxt = 0.; save = f'{out}/save.npz'; tl = 0.; Fl = np.zeros((4, 5)); mass0 = float(G.E.numpy()[:, 0].sum())
    if os.path.exists(save):
        q = np.load(save); G.E.assign(q['E']); G.V.assign(q['V']); G.F.assign(q['F']); G.t = float(q['t']); G.steps = int(q['steps']); m, pf, nxt, tl, mass0 = map(float, q['ode']); Fl = q['Fl']; ser = q['ser'].tolist(); G.remark(q); law += q['law'] if 'law' in q.files else 0.; took.assign(q['took'] if 'took' in q.files else np.zeros(4)); M.volumes(G.t, M.V1); M.areas(G.t, M.A); M.areas(G.t, M.J1); print(f'goes on from turn {G.t / T1:.3f}', flush=True)
    tq = G.t; names = ['t', 'deg', 'dt', 'm_tubes', 'pf', 'p_tubes', 'out_R', 'out_L', 'out_stack', 'out_tubes', 'h_stack', 'q_fR', 'q_bR', 'q_fL', 'q_bL'] + [f'{a}_{b}' for a in GROUPS for b in ('V', 'm', 'p', 'fz')]; cyc = {}; clock = last = time.time(); G.pr(); dt = G.dt()
    while G.t < turns * T1:
        if walls: heat_law(sums())
        for _ in range(every):
            dt = G.dt(); G.step(dt)
            if walls: law += Qe * dt; wp.launch(k_heat, n, [G.E, G.V, G.X, ga, wp.vec2(*[x * IN for x in pt(G.t)]), wp.vec4(*(Qe * dt / vol)), took], device=dev)
            G.pr()          # G.W is that of the state just reached
        G.watch()
        Fo = G.F.numpy() / 2; el = G.t - tl; ps = abs(Fo[3, 1] - Fl[3, 1]) / el / At - ATM; ns = max(1, int(el / 2e-5)); h = el / ns
        for _ in range(ns):          # tubes, bed and ash pan: In dm/dt = pf - ps - kT m|m|;  Cf dpf/dt = air + coal - m;  air by kA a2 + kB a1.8 = -pf
            lo_, hi_ = 0., 60.
            for _ in range(24): a = .5 * (lo_ + hi_); lo_, hi_ = (a, hi_) if g['kA'] * a * a + g['kB'] * a ** 1.8 < abs(pf) else (lo_, a)
            pf += h / g['Cf'] * ((a if pf < 0 else -a) + g['coal'] - m); m = (m + h / g['In'] * (pf - ps)) / (1 + h / g['In'] * g['kT'] * abs(m))
        G.bound('m', [0, 0, 0, max(m, 0.) / At]); dg = deg(G.t); q = [float(np.interp(dg % 360, st['deg'], st['chest_p'][d])) for d in (0, 1)]; G.bound('p', [*q, ATM, 0]); s = sums(); V = np.maximum(s[:, 0], 1e-12); dF = (Fo[:, 0] - Fl[:, 0]) / el; ser.append([G.t, dg, dt, m, pf, ps, *dF, (Fo[2, 4] - Fl[2, 4]) / el, *Qe] + np.stack([s[:, 0], s[:, 1], s[:, 2] / V, s[:, 3]], 1).ravel().tolist()); Fl, tl = Fo, G.t
        if G.t >= nxt:
            W = G.W.numpy(); Vn = G.V.numpy(); k = int(round(nxt / T1 * frames)); nxt = (k + 1) * T1 / frames; A = {}
            for nm, i in pic.items(): j = np.maximum(i, 0); A[nm] = np.where(((i >= 0) & (Vn[j] > 0))[..., None], W[j], np.nan).astype(np.float16 if False else np.float32)
            np.savez_compressed(f'{out}/f{k:05d}.npz', t=G.t, deg=dg, **A)
        if not np.isfinite(ser[-1][names.index('box_p')]) or dt < 1e-9: raise RuntimeError(f'the run broke down at turn {G.t / T1:.4f}, step {dt:.2e}')
        if time.time() - last > 600 or G.t >= turns * T1 or int(4 * G.t / T1) > int(4 * tq / T1):          # at the latest every quarter turn
            last = time.time(); tq = G.t; tot = float(G.E.numpy()[:, 0].sum()); gone = float(G.F.numpy()[:, 0].sum() / 2); np.savez(save + '.tmp.npz', E=G.E.numpy(), V=G.V.numpy(), F=G.F.numpy(), t=G.t, steps=G.steps, ode=[m, pf, nxt, tl, mass0], Fl=Fl, law=law, took=took.numpy(), **G.marks(), ser=np.array(ser)); os.replace(save + '.tmp.npz', save); np.savez(f'{out}/series.npz', names=names, ser=np.array(ser), state=json.dumps(st | dict(deg=0, chest_p=0, nozzle_kg_s=0)), info=json.dumps(info), cells=n)
            print(f'turn {G.t / T1:.4f}, {G.steps} steps, {time.time() - clock:.0f} s, step {dt * 1e6:.2f} us; mass {tot:.5f} kg, unaccounted {(tot + gone - mass0) / tot:.1e}; draught in box {-(s[15, 2] / V[15] - ATM) / 249.09:.2f} in, on the fire {-pf / 249.09:.2f} in; cylinders psi {[round((s[k, 2] / V[k] - ATM) / 6894.757, 1) for k in (11, 9, 12, 10)]}; fastest cell {float(np.abs(G.W.numpy()[:, 1:4]).max()):.0f} m/s' + f'; floors {G.floored()}; entropy {G.lawful()}; kept {G.kept()}' + (f'; heat to walls by the law {law.sum():.1f} J, taken from the gas {took.numpy().sum():.1f} J' if walls else ''), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'cut': cut(sys.argv[2], sys.argv[3], float(sys.argv[4]))
    else: run(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), *(float(q) for q in sys.argv[6:7]), *sys.argv[7:8])
