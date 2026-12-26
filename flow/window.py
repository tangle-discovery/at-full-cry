"""One release of the engine by itself: the right front end of the cylinder, its port, the valve and that branch of the exhaust passage to the plane y = -10 in, cut from her solids, valve and piston moving, about 30 ms.
Asked: does a coarse grid with a corrected opening give the same release as fine cells at the edge of the port?  Start: the one-dimensional state at that crank angle, gas at rest; the outer end is held at the exhaust pressure of that state.
  python window.py cut GEOMDIR OUT.npz H_EDGE           H_EDGE .2 as in the whole engine; .1 .05 .025: smaller only round the edge of the slot
  python window.py run CELLS.npz STATE.json OUT.npz DEGREES [table.json]
  python window.py run CELLS.npz STATE.json CELLS_break.npz 0      after a breakdown: the last bit again with one thing changed at a time"""
import sys, json, time, os, numpy as np, engine3d as e
IN, X0 = e.IN, e.X0; NAMES = dict(front_R=1, exhaust=2)
def cut(geo, out, h):
    import cells
    K, parts = e.load(geo); ed = e.slots(parts); h0 = .8; L = int(round(np.log2(h0 / h))); n = 4 if h > .15 else 2; w = n << L; s = h0 / w; lo = np.array([X0 - 18.4, -62.4, 25.2]); hi = np.array([X0 + 24, -9.2, 80.]); sh = tuple(int(np.ceil(q / h0)) for q in hi - lo); x = lo[0] + (np.arange(sh[0] * w) + .5) * s; y = lo[1] + (np.arange(sh[1] * w) + .5) * s; fill = e.filler(); ex, fr = parts['exhaust'], parts['front_R']
    def layer(k, z):
        M = np.zeros((w, len(y), len(x)), np.uint8)
        for i, zz in enumerate(z):
            for p, q in ((ex, 2), (fr, 1)):
                P = p.slice(float(zz)).to_polygons()
                if len(P): v = np.concatenate(P).astype(float); fill(M[i], v[:, 0], v[:, 1], np.cumsum([0] + [len(u) for u in P]), q, lo[0], lo[1], s)
            j = M[i] == 2; M[i][j & (x[None] < X0)] = 0; M[i][(M[i] == 2) & (y[:, None] > -10)] = 200
            for yc, zc, R, a, b, q in ((e.YV, e.ZV, e.RV, 2, e.XE['f'], 100), (e.YC, e.ZC, e.RC, -e.XS['b'], e.XS['f'], 101)):
                if abs(zz - zc) < R: half = (R * R - (zz - zc) ** 2) ** .5; M[i][np.ix_(np.abs(y - yc) < half, (x - X0 > a) & (x - X0 < b))] = q
        return M
    def level(X, Y, Z):
        X, Y, Z = np.broadcast_arrays(X, Y, Z); c = X - X0; rv = np.hypot(Y - e.YV, Z - e.ZV); l = np.where(np.hypot(Y - e.YC, Z - e.ZC) < e.RC + .9 * h0, 1, 2); l[(rv < e.RV + .9 * h0) & (c > 1)] = 2; d = np.hypot(np.maximum(np.abs(c - ed['f'][1] + .3) - .4, 0), rv - e.RV)          # round the outer edge of the slot, where the exhaust begins
        for k in range(3, L + 1): l[d < .55 * h0 + 5 * h0 / 2 ** k] = k
        return l
    t = time.time(); C = cells.cut(layer, lo, sh, h0, L, n, level, cap=16_000_000, say=10); C['info'] = json.dumps(dict(h=h, geo=K['source'], slots=ed, flat=e.flat(K), volumes=K['volumes'])); np.savez(out, **C); lab = C['lab']
    print(f"window, {h} in at the edge: {len(lab)} cells {dict(zip(*[q.tolist() for q in np.unique(C['H'].round(3), return_counts=True)]))}, {time.time() - t:.0f} s; port volume of cells / solids {C['V'][lab == 1].sum() / K['volumes']['front_R']:.4f}; open end {C['A'][C['b'] == -1].sum():.1f} sq in", flush=True)
def hunt(G, M, C, XI, old, deg, floors=False):
    "a value has gone bad: back to the state kept, step by step to the first bad cell, and what stands round it"
    E, V, t, k = old; G.E.assign(E); G.V.assign(V); G.t = t; M.volumes(t, M.V1); M.areas(t, M.A); M.areas(t, M.J1); lab, a, b, H = C['lab'], C['a'], C['b'], C['H']; W0 = V0 = None
    if floors: G.hit.zero_()
    for q in range(6000):
        G.pr(); W = G.W.numpy(); Vn = G.V.numpy(); live = Vn > 0; w = np.abs(W[:, 1:4]).max(1); fl = floors and G.hit.numpy().sum(1) > 0; bad = live & (W[:, 4] < 5e3) & fl if floors else live & (~np.isfinite(W).all(1) | (W[:, 4] < 2e3) | (w > 1500) | (W[:, 4] > 3e6))
        if bad.any() or q == 5999:
            i = np.where(bad)[0]; v = lambda f: (f(t + 1e-4) - f(t)) / 1e-4 / IN; print(f'valve moves {v(M.Z[0]["pos"]):.1f} in/s; tail: smallest filled cells and those just uncovered are named by their share before and now'); print(f'step {q} after the state kept, {deg(G.t):.4f} deg, dt {dt if q else 0:.3e}: {len(i)} bad cells', flush=True); to = M.to.numpy(); A = M.A.numpy()
            for c in i[:4]:
                show = lambda j, tag, extra='': print(f'  {tag} cell {j} lab {lab[j]} at {np.round(XI[j] - [X0, e.YV, e.ZV], 3).tolist()} r {np.hypot(XI[j, 1] - e.YV, XI[j, 2] - e.ZV):.3f} size {H[j] / IN:.4f} filled {Vn[j] / H[j] ** 3:.4f} with {to[j]}{extra}; now rho,u,v,w,p {np.array2string(W[j], precision=4)}; before {np.array2string(W0[j], precision=4) if W0 is not None else ""} filled {V0[j] / H[j] ** 3 if V0 is not None else 0:.4f}', flush=True); show(c, 'BAD')
                for f in np.where((a == c) | (b == c))[0]: j = b[f] if a[f] == c else a[f]; (show(j, '    face', f' open {A[f] / H[c] ** 2:.4f} of {C["A"][f] / H[c] ** 2:.4f}, normal {np.round(C["N"][f], 2).tolist()}') if j >= 0 else print('    open end'))
                g = np.where(to == to[c])[0]; print('    group', [(int(j), round(float(Vn[j] / H[j] ** 3), 4)) for j in g[:12]], flush=True)
            return
        W0, V0 = W, Vn; dt = G.dt(); G.step(dt)
def trace(G, M, C, XI, br, deg, span=.09, only=None):
    "from the state kept before the breakdown, the same .09 degree of crank again and again with one thing changed; watched is s = p / rho^gamma, which friction, shocks and mixing can only raise: below the lowest s of the gas that feeds the place it is an error of the solver"
    q = np.load(br); E, V, t = q['E'], q['V'], float(q['t']); g = G.g; lab, H = C['lab'], C['H']; mv = G.mover; base = dict(co=G.co, order=G.order, fix=G.fix, slope='old', keep=False)
    def ent(W, k): return W[k, 4] / W[k, 0] ** g
    def back():
        G.E.assign(E); G.V.assign(V); G.t = t; G.steps = 0; G.hit.zero_(); G.looks = 0; [setattr(G, k, v) for k, v in base.items()]; G.mask = None; G.still = False; M.small = .5; G.mover = mv; M.volumes(t, M.V1); M.areas(t, M.A); M.areas(t, M.J1); M.join(G.V)
    back(); W = G.prims(); live = V > 0; s0 = ent(W, live); print('s of all gas at the start: least, 1 in 10000, 1 in 100, middle', np.round([s0.min(), *np.quantile(s0, [1e-4, .01, .5])]).tolist()); w = np.where(live)[0][np.argsort(s0)[:6]]; print('lowest:', [(int(i), int(ent(W, [i])[0]), np.round(XI[i] - [X0, e.YV, e.ZV], 3).tolist(), round(float(V[i] / H[i] ** 3), 3)) for i in w], flush=True)
    for nm, kw in (('as it was', {}), ('first order', dict(order=1)), ('half the step', dict(co=.225)), ('low-speed correction off', dict(fix=1.)), ('valve and piston held still', dict(still=1)), ('first order, half the step', dict(order=1, co=.225)), ('slopes in cut cells mended', dict(slope='room')), ('slopes by room and the law kept', dict(slope='room', keep=True)), ('least squares', dict(slope='ls')), ('least squares and the law kept', dict(slope='ls', keep=True)), ('the law kept, old slopes', dict(keep=True)), ('no slopes in cells that touch a wall', dict(wall=1)), ('cells of 40 % stand alone', dict(small=.4)), ('no cell of 30 % and more joined, no slopes at walls', dict(small=.3, wall=1))):
        if only and not any(o in nm for o in only): continue
        back(); [setattr(G, k, v) for k, v in kw.items() if k in base]
        if 'small' in kw: M.small = kw['small']
        if 'wall' in kw: A = M.A.numpy(); o = np.bincount(C['a'], A, len(V)) + np.bincount(C['b'][C['b'] >= 0], A[C['b'] >= 0], len(V)); mask = o > (1 - 1e-3) * 6 * H ** 2; import warp as wp; G.mask = wp.array(mask.astype(np.float32), dtype=wp.float32, device=G.dev)
        if 'still' in kw: G.pr(); M(t, 1e-12); wp_copy(G, M); G.mover = None
        hist = []; end = t + span / (6. * 60); t0 = time.time(); bad = None
        while G.t < end:
            G.pr(); G.step(min(G.dt(), end - G.t + 1e-13))
            if G.steps % 25 == 0 or G.t >= end:
                W = G.prims(); Vn = G.V.numpy(); k = np.where(Vn > 0)[0]; x = ent(W, k)
                if not np.isfinite(W[k]).all(): bad = deg(G.t); break
                j = k[np.argmin(x)]; hist.append((deg(G.t), float(x.min()), int(j), float(W[j, 4]), float(np.linalg.norm(W[j, 1:4]) / np.sqrt(g * W[j, 4] / W[j, 0])), int((x < .7 * np.quantile(s0, .01)).sum()), float(W[k, 4].min())))
        print(f'--- {nm}: ' + (f'BROKE at {bad:.4f} deg' if bad else 'ran through') + f', {G.steps} steps, {time.time() - t0:.0f} s, floors {G.floored()}, kept {G.kept()}'); print('  deg, least s, cell, its p, its Mach, cells with s under .7 of the 1-in-100 value, least p of all'); [print('  ', [round(float(v), 4) for v in h]) for h in hist[::max(1, len(hist) // 8)] + hist[-1:]]; sys.stdout.flush()
def wp_copy(G, M):
    "hold every wall where it is"
    import warp as wp; G.A = wp.clone(M.A); G.to = wp.clone(M.to)
def run(cf, sf, out, span, table=None, co=.45):
    import gas3d as g3, movers
    z = np.load(cf); C = {k: z[k] for k in z.files}; info = json.loads(str(C.pop('info'))); st = json.load(open(sf)); clock = lambda t: st['start'] + 6. * st['rpm'] * t; deg = clock; mo = e.motion(st['setting'], st['gear'])
    if os.environ.get('FLOW_HOLD'):          # valve and piston stand still where the port is open by so many inches; start pressures as they are in the state
        from scipy.optimize import brentq; ed = info['slots']['f']; d0 = brentq(lambda d: ed[1] - (e.XB + mo['R'][1](d)) - float(os.environ['FLOW_HOLD']), st['start'], st['start'] + 14); deg = lambda t: d0; print(f'held still at {d0:.3f} deg')
    Z, mid = e.zones(info, mo, deg, json.load(open(table)) if table and not out.endswith('_break.npz') else None); lab = C['lab']; XI = C['X'].copy(); v = mo['R'][1]
    for k, p in (('X', 1), ('V', 3), ('H', 1), ('A', 2), ('ex', 1), ('lo', 1)): C[k] = C[k] * IN ** p
    C['s'] = float(C['s']) * IN; Zv, Zc = dict(Z[0], lab=100), dict(Z[1], lab=101); Zv['edges'] = [q for q in Zv['edges'] if q > X0 * IN]; es, ee = info['slots']['f']; op = lambda t: max(0., min(ee - es, ee - (e.XB + v(deg(t)))))
    G = g3.Gas(C['X'], C['V'], C['H'], C['a'], C['b'], C['A'], C['N'], [dict(kind=2, p=st['exh'][0], T=st['T_exh'])], R=e.RS, g=e.GA, co=co, lab=lab); M = movers.Movers(G, C, [Zv, Zc]); G.set_gate(np.where((C['b'] >= 0) & (np.minimum(lab[C['a']], lab[C['b']]) == 1) & (np.maximum(lab[C['a']], lab[C['b']]) == 100))[0]); n = G.n; P = np.full(n, st['exh'][0]); T = np.full(n, st['T_exh']); c = XI[:, 0] - X0; i = (lab == 100) & (c < .5 * (e.XA + e.XB) + v(deg(0.))); P[i], T[i] = st['chest'][0]['p'], st['T_steam']; px = mo['R'][0](deg(0.)) + mid; i = (lab == 1) | (lab == 101) & (c > px); P[i], T[i] = st['cyl'][0]['p'], st['cyl'][0]['T']; j = (lab == 101) & (c < px); P[j], T[j] = st['cyl'][1]['p'], st['cyl'][1]['T']; G.start(P, T)
    if out.endswith('_break.npz'): return trace(G, M, C, XI, out, deg, only=table.split('|') if table else None)
    end = span / (6. * st['rpm']); head = (lab == 1) | (lab == 101) & (c > px - 6) ; src = os.environ.get('FLOW_START')
    if src: q = np.load(src); G.E.assign(q['E']); G.V.assign(q['V']); G.t = float(q['t']); M.volumes(G.t, M.V1); M.areas(G.t, M.A); M.areas(G.t, M.J1)          # from a saved state
    ser = []; t0 = time.time(); m0 = float(G.E.numpy()[:, 0].sum()); kept = None; fc = (lab == 101) & (c > mid + mo['R'][0](st['start'] + span) + mo['R'][0](st['start']) * 0 + 1); nxt = 0.
    while G.t < end:
        if G.steps % 1000 == 0:
            En = G.E.numpy()
            if not np.isfinite(En).all(): print(f'broke down before step {G.steps}; floors {G.floored()}'); np.savez(cf[:-4] + '_break.npz', E=kept[0], V=kept[1], t=kept[2], steps=kept[3]); hunt(G, M, C, XI, kept, deg); sys.exit(3)
            if kept and G.hit.numpy().sum(): print(f'a floor acted before step {G.steps}: {G.floored()}', flush=True); np.savez(cf[:-4] + '_floor.npz', E=kept[0], V=kept[1], t=kept[2], steps=kept[3]); hunt(G, M, C, XI, kept, deg, True); sys.exit(4)
            kept = (En.copy(), G.V.numpy().copy(), G.t, G.steps)
        G.pr(); G.step(min(G.dt(), end - G.t + 1e-12))
        if G.steps % 50 == 0: G.pr(); G.watch()
        if G.t >= nxt or G.t >= end:
            nxt += end / 300; W = G.prims(); V = G.V.numpy(); E = G.E.numpy()[:, 0]; k = fc & (V > 0); pt = lab == 1; ser.append([clock(G.t), op(G.t), (W[k, 4] * V[k]).sum() / V[k].sum(), (W[pt, 4] * V[pt]).sum() / V[pt].sum(), E[head | (lab == 101) & (c > px)].sum(), float(G.out()[0, 0]), float(G.out()[0, 1]), float(E.sum() + G.out()[0, 0] - m0)])
    S = np.array(ser); np.savez(out, ser=S, names=['deg', 'opening_in', 'p_cyl', 'p_port', 'm_end', 'm_out', 'mom_out', 'unaccounted'], info=json.dumps(info), state=json.dumps({k: st[k] for k in ('setting', 'gear', 'rpm', 'start')}), corrected=bool(table)); f = lambda d, k: float(np.interp(d, S[:, 0], S[:, k]))
    print(json.dumps(dict(edge=info['h'], corrected=bool(table), cells=n, steps=G.steps, seconds=round(time.time() - t0), unaccounted=S[-1, 7] / m0, floors=G.floored(), entropy=G.lawful(), kept=G.kept(), at_deg=[round(st['start'] + span * q, 2) for q in (.25, .5, .75, 1)], opening=[round(f(st['start'] + span * q, 1), 3) for q in (.25, .5, .75, 1)], p_cyl_psi=[round(f(st['start'] + span * q, 2) / 6894.757 - 14.7, 2) for q in (.25, .5, .75, 1)], left_end_lb=[round((S[0, 4] - f(st['start'] + span * q, 4)) / .45359237, 4) for q in (.25, .5, .75, 1)], out_lb=[round(f(st['start'] + span * q, 5) / .45359237, 4) for q in (.25, .5, .75, 1)])), flush=True)
if __name__ == '__main__': cut(sys.argv[2], sys.argv[3], float(sys.argv[4])) if sys.argv[1] == 'cut' else run(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), *sys.argv[6:7])
