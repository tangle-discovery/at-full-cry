"""The steam and gas spaces of the whole machine from the two chests to the top of the stack, cut out of her own solids: what stands still.
Both cylinder castings through dense/passages.py, the exhaust pipe, nozzle with its lugs, smokebox and stack through front_geom.py, joined at the saddle.
Every opening towards a moving part ends on an exact cylinder: r 6.025 in round a valve (its bushing bore is 6.02), r 13.51 in round a piston. What moves inside those cylinders is meshed by engine_mesh.py.
Closed: gaps up to .2 in that dense/passages.py names, indicator plugs, drains, oil holes, vacuum relief valves. Cylinder covers: what lies inside r 13.51 is replaced by a flat end that keeps the clearance volume of the solids.
  python engine_geom.py OUTDIR [steam]    engine.stl and engine.json (inches in, metres out); steam: without the smokebox"""
import sys, os, json, numpy as np
HERE0 = os.getcwd()          # the imports below change the folder
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import port_geom as g
Q, M, m3 = g.Q, g.M, g.m3; un = g.un; X0, YC, ZC, YV, ZV = g.X0, g.YC, g.ZC, g.YV, g.ZV; RV, RC, XE = 6.025, 13.51, 22.3; CACHE = os.path.expanduser(os.environ.get('FLOW_GEOM', '~/flowrun/geom'))
if os.environ.get('FLOW_SOLIDS'): g.kit.RAW = os.path.abspath(os.environ['FLOW_SOLIDS'])          # every solid from this folder, cylinders too (until 24 December 2026, 19 h, only the front end was: the cylinders came from the shared folder)
if len(sys.argv) > 1 and __name__ == '__main__' and not os.environ.get('FLOW_SOLIDS'): sys.exit('FLOW_SOLIDS: name the folder of solids built from one commit; the shared folder changes under a run')
flip = lambda m: m.scale((1, -1, 1))
def save(p, m): q = m.to_mesh(); np.savez(p, v=q.vert_properties, t=q.tri_verts)
def load(p): z = np.load(p); return M(m3.Mesh(vert_properties=z['v'], tri_verts=z['t']))
def casting(right):
    c = f'{CACHE}/{"R" if right else "L"}.npz'; src = g.kit.RAW + '/cylinders.npz'; os.makedirs(CACHE, exist_ok=True)
    if os.path.exists(c) and os.path.getmtime(c) > os.path.getmtime(src): return load(c)
    s = Q.Side(g.kit.RAW, right); st = un([s.solid(i) for i in s.fixed()]); save(c, st); return st
def side(right, say=print):
    "right-hand places; spaces outside the two cylinders, by name"
    st = casting(right); pl = [p for p in Q.plugs(None) if p.volume() < 5000] + [Q.cx(RV, -XE, XE, YV, ZV, 256), Q.cx(6.66, 22.3, 30, YV, ZV), Q.cx(6.66, -30, -22.3, YV, ZV), Q.cx(RC, -26, 26, n=256)]
    pl += [Q.cx(6.66, *sorted((k * a, k * b)), YV, ZV) - Q.cx(6.1, -40, 40, YV, ZV) for k in (1, -1) for a, b in ((7.5, 12.5), (15.9, 17.5))]
    B = M.cube(tuple(Q.HI - Q.LO)).translate(tuple(Q.LO)) - (st + un(pl)); P = [p for p in B.decompose() if p.volume() > .5]; N = {}
    def at(name, pts):          # the space that holds one of these points
        for c in pts:
            i = next((i for i, p in enumerate(P) if (p ^ M.sphere(.04, 8).translate(c)).volume() > 1e-6), None)
            if i is not None: N[name] = i; return
        raise RuntimeError(f'{name}: no space found')
    import math
    ring = lambda r, x, y, z: [(X0 + x, y + r * math.cos(a), z + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 73)[:-1]]
    at('steam', [(184, YV, 77.5)]); at('exhaust', [(184, -2, 70)]); at('front', ring(RV + .15, 14.3, YV, ZV)); at('back', ring(RV + .15, -14.3, YV, ZV)); open_ = [i for c in ((154, -63, 21), (184, -15, 67)) for i, p in enumerate(P) if (p ^ M.sphere(.04, 8).translate(c)).volume() > 1e-6]
    if len(set(N.values())) != 4 or any(i in open_ for i in N.values()): raise RuntimeError(f'spaces joined: {N}, open air {open_}')
    # the port meets the bore over one sector; round the rest there is only a groove .2 in deep and the film round the cover's spigot: dead space, closed here, its volume given back in the flat cylinder end
    for n, k in (('front', 1), ('back', -1)):
        i = N[n]; dot = M.sphere(.03, 6); an = np.arange(0, 360, 2.); op = np.array([(P[i] ^ dot.translate((X0 + k * 16.3, YC + 14.1 * math.cos(math.radians(q)), ZC + 14.1 * math.sin(math.radians(q))))).volume() > 1e-7 for q in an]) & (np.abs(an - 270) > 20)
        lo, hi = an[op].min() - 2, an[op].max() + 2; dead = Q.cx(13.79, *sorted((k * 14.95, k * 18.2)), n=256) - Q.cx(RC, -40, 40, n=256); w = M.extrude(m3.CrossSection([[(0, 0)] + [(20 * math.cos(math.radians(q)), 20 * math.sin(math.radians(q))) for q in np.linspace(lo, hi, 60)]]), 10.).rotate((90, 0, 90)).translate((X0 + (13 if k > 0 else -23), YC, ZC))
        v = P[i].volume(); P[i] = max((P[i] - (dead - w)).decompose(), key=lambda q: q.volume()); info_dead = v - P[i].volume(); say(f'{n}: port open to the bore from {lo:.0f} to {hi:.0f} deg, dead pocket closed {info_dead:.1f} cu in')
    # every way out of the valve bore and the cylinder must lead into one of the four, or it is a pocket
    info = {}
    for n, i in N.items():
        a = (P[i] ^ (Q.cx(RV + .04, -XE, XE, YV, ZV, 256) - Q.cx(RV, -40, 40, YV, ZV, 256))).volume() / .04; c = (P[i] ^ (Q.cx(RC + .04, -26, 26, n=256) - Q.cx(RC, -40, 40, n=256))); b = c.bounding_box() if c.volume() > 0 else None
        info[n] = dict(volume=P[i].volume(), into_valve_bore=a, into_cylinder=c.volume() / .04, cylinder_slot_x=[b[0] - X0, b[3] - X0] if b else None)
    say(('right ' if right else 'left ') + json.dumps(info, default=lambda v: round(float(v), 3))); return {n: P[i] for n, i in N.items()}, info
def main(out, front=True):
    os.makedirs(out, exist_ok=True); info = {}; S = {}
    for r in (True, False): S[r], info['R' if r else 'L'] = side(r)
    parts = {'steam_R': S[True]['steam'], 'steam_L': flip(S[False]['steam']), 'front_R': S[True]['front'], 'front_L': flip(S[False]['front']), 'back_R': S[True]['back'], 'back_L': flip(S[False]['back'])}; ex = S[True]['exhaust'] + flip(S[False]['exhaust'])
    K = {}
    if front:
        import front_geom as f; os.chdir(D + '/../dense'); fl, G, K = f.build(half=False); ez = K['ez']; ztop = ex.bounding_box()[5]; j = M.cylinder(ez + .3 - ztop + .3, 5.6, 5.6, 128).translate((f.XS, 0, ztop - .3)); info['front'] = {k: v for k, v in G.items() if k != 'tube ends'}; info['joint'] = dict(casting_top=ztop, pipe_from=ez, stack_x=f.XS); ex = un([ex, j, fl])
    import hashlib, subprocess; sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16]; c = lambda f: subprocess.run(['git', '-C', D, 'log', '-1', '--format=%h', '--', f], capture_output=True, text=True).stdout.strip()
    info['source'] = dict(cylinders_commit=c('../dense/cylinders.py'), cylinders_npz=sha(g.kit.RAW + '/cylinders.npz'), solids_from=g.kit.RAW.replace(os.path.expanduser('~'), '~'), solids={k: sha(f'{g.kit.RAW}/{k}.npz') for k in ('cylinders', 'smokebox', 'boiler', 'firebox')}, valve_motion_commit=c('../dense/valve_motion.json'), valve_motion=sha(D + '/../dense/valve_motion.json'), changed_since=bool(subprocess.run(['git', '-C', D, 'status', '--short', '../dense/cylinders.py'], capture_output=True, text=True).stdout.strip())); print(info['source'])
    P = sorted(ex.decompose(), key=lambda p: -p.volume()); info['exhaust pieces'] = [round(p.volume(), 1) for p in P[:4]]; parts['exhaust'] = P[0]
    if front and P[0].volume() < 1e5: raise RuntimeError('exhaust passages and smokebox are not joined')
    rng = np.random.default_rng(1); info['inside'] = {}          # a point well inside each space, for the mesher
    for k, p in parts.items():
        for R in (1.2, .8, .5, .3):
            b = np.array(p.bounding_box()); b = np.array([*(b[:3] if k != 'exhaust' else (183., -4., 60.)), *(b[3:] if k != 'exhaust' else (185., 4., 74.))]); ball = M.sphere(R, 16); v0 = ball.volume(); hit = None
            for q in rng.uniform(b[:3], b[3:], (400, 3)):
                if (p ^ ball.translate(tuple(q))).volume() > .9999 * v0: hit = q; break
            if hit is not None: info['inside'][k] = [*map(float, hit), R]; break
        if k not in info['inside']: raise RuntimeError(f'no point found inside {k}')
    for k, p in parts.items(): save(f'{out}/{k}.npz', p)          # the gas as solids: engine3d.py slices them
    write(out + '/engine.stl', parts, K, info); info['K'] = K; info['volumes'] = {k: p.volume() for k, p in parts.items()}; json.dump(info, open(out + '/engine.json', 'w'), indent=1, default=lambda v: float(v) if np.isscalar(v) else list(v)); return info
def write(path, parts, K, info):
    F = {}
    for name, p in parts.items():
        m = p.to_mesh(); v = np.asarray(m.vert_properties)[:, :3].astype(float); c = v[np.asarray(m.tri_verts)]; mid = c.mean(1); n = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); A = np.linalg.norm(n, axis=1) / 2; c, mid, n, A = (q[A > 1e-9] for q in (c, mid, n, A)); n /= 2 * A[:, None]
        tag = np.full(len(c), 'wall_' + name.split('_')[0], object); x, y, z = mid.T
        for q, s in (('R', 1), ('L', -1)):
            on = lambda yc, zc, r, tol: (np.abs(np.hypot(c[:, :, 1] - s * yc, c[:, :, 2] - zc) - r) < tol).all(1)
            tag[on(YV, ZV, RV, .006) & (np.abs(x - X0) < XE) & (np.abs(n[:, 0]) < .5)] = 'SV_' + q
            i = on(YC, ZC, RC, .012) & (np.abs(n[:, 0]) < .5); tag[i & (x > X0)] = 'SC_f' + q; tag[i & (x < X0)] = 'SC_b' + q
            if name == 'steam_' + q: tag[(n[:, 2] > .999) & (z > 79)] = 'steam_' + q
        if name == 'exhaust' and K:
            import front_geom as f; r = np.hypot(x - f.XS, y); far = z > 82; tag[(n[:, 0] < -.99) & (x < K['X0'] - 2.9) & far] = 'tubes'; tag[(n[:, 2] > .99) & (z > K['top'] - .01)] = 'stacktop'; w = tag == 'wall_exhaust'; tag[w & far] = 'wall_box'; tag[w & far & (r < 14) & (z > K['B'][0][0] - .1)] = 'wall_stack'; tag[w & (z > 79) & (r < 6.8) & (z < K['nz'] + .5)] = 'wall_nozzle'
        for q in set(tag): i = tag == q; F.setdefault(q, []).append((c[i], n[i], A[i].sum()))
    with open(path, 'w') as o:
        for q in sorted(F):
            o.write(f'solid {q}\n'); [o.write('facet normal %.6g %.6g %.6g\nouter loop\n' % tuple(nn) + ''.join('vertex %.8g %.8g %.8g\n' % tuple(p * .0254) for p in cc) + 'endloop\nendfacet\n') for C, N_, _ in F[q] for cc, nn in zip(C, N_)]; o.write(f'endsolid {q}\n')
    info['areas'] = {q: sum(a for _, _, a in v) for q, v in F.items()}; print({q: round(a, 1) for q, a in info['areas'].items()})
if __name__ == '__main__': i = main(os.path.join(HERE0, os.path.expanduser(sys.argv[1])), 'steam' not in sys.argv); print({k: i[k] for k in ('exhaust pieces', 'joint', 'volumes') if k in i})
