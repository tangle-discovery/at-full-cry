"""The steam space at one end of the right cylinder, cut out of the machine's own solids through dense/passages.py: chest, valve, bushing slots, port, cylinder end.
The valve stands off centre by X inches; its rings and the gaps under .02 in are closed (they leak in life; leakage is a separate term of the engine model).
The piston is taken away and the bore ends in a flat plane 9 in from the cover's inner face: the far side of the measurement, not a wall.
  python port_geom.py END WAY OPENING OUT.stl    END front|back, WAY in|out, OPENING inches of slot uncovered"""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../dense'); os.chdir(D + '/../dense')
import passages as Q, kit, manifold3d as m3
M = m3.Manifold; ADD = m3.OpType.Add; un = lambda l: M.batch_boolean(list(l), ADD); X0, YC, ZC, YV, ZV = Q.X0, Q.YC, Q.ZC, Q.YV, Q.ZV
def side(folder=None): return Q.Side(folder or kit.RAW, True)
def casting(s):
    "all fixed solids as one, kept beside the runs while the source file is the same"
    c = os.path.expanduser('~/flowrun/geom/st.npz'); src = kit.RAW + '/cylinders.npz'
    if os.path.exists(c) and os.path.getmtime(c) > os.path.getmtime(src): z = np.load(c); return M(m3.Mesh(vert_properties=z['v'], tri_verts=z['t']))
    st = un([s.solid(i) for i in s.fixed()]); m = st.to_mesh(); np.savez(c, v=m.vert_properties, t=m.tri_verts); return st
def slot_edges(s, fixed):
    "inner and outer edge of the slots of the valve bushing, from the solid"
    b = un([s.solid(i) for i in s.ix if s.nm(i) == 'valve chest bushing']); xs = []
    for g in (1, -1):
        w = [x for x in np.arange(12.5, 16.5, .01) if (Q.cx(6.3, g * x - .002 if g > 0 else -x - .002, g * x + .002 if g > 0 else -x + .002, YV, ZV, 96) - Q.cx(6.25, -30, 30, YV, ZV, 96) - b).volume() > .002]; xs.append((min(w), max(w)))
    return xs
def valve_edges(s):
    v = [i for i in s.node('valve') if s.nm(i) == 'valve packing ring']; x = np.array([(s.S.lo[i][0], s.S.hi[i][0]) for i in v]); c = (x.min() + x.max()) / 2; o = np.sort(np.abs(np.r_[x[:, 0], x[:, 1]] - c)); return float(c - X0), float(o[0]), float(o[-1])
def fluid(end, way, opening, folder=None, say=print):
    s = side(folder); g = 1 if end == 'front' else -1; st = casting(s); e = slot_edges(s, st)[0 if g > 0 else 1]; pose, a, b = valve_edges(s); lap = e[0] - a; ex = e[1] - b; dx = (lap + opening if way == 'in' else ex - opening)          # valve moves outward by dx at this end
    val = un([s.solid(i) for i in s.node('valve')]); val = val + un([Q.cx(6.03, k * a if k > 0 else -b, k * b if k > 0 else -a, YV, ZV, 96) - Q.cx(5.4, -30, 30, YV, ZV, 96) for k in (1, -1)]).translate((pose, 0, 0)) + (Q.cx(5.75, 11.9, 14.9, YV, ZV, 96) - Q.cx(4.95, -30, 30, YV, ZV, 96)).translate((pose, 0, 0)) + (Q.cx(5.75, -14.9, -11.9, YV, ZV, 96) - Q.cx(4.95, -30, 30, YV, ZV, 96)).translate((pose, 0, 0)); val = val + un([Q.cx(2.95, *sorted((k * 6.9, k * 9)), YV, ZV, 96) - Q.cx(2.72, -30, 30, YV, ZV, 96) for k in (1, -1)]).translate((pose, 0, 0))          # the weld root between body tube and flange, a hairline in the solids
    val = val.translate((g * dx - pose, 0, 0))
    pl = Q.plugs(None); pl = [p for p in pl if p.volume() < 5000]                                   # without the bar that stands for the valve
    big = [p for p in Q.plugs(None) if p.volume() >= 5000]; pl += [Q.cx(6.64, k * 30 if k < 0 else 22.3, -22.3 if k < 0 else 30, YV, ZV) for k in (1, -1)]          # that bar also closed the chest ends, where stem and heads seal
    pl += [Q.rod((X0 + k * 10, YV, ZV + 6.1), (X0 + k * 10, YV, ZV + 8), .95) for k in (1, -1)]          # two .76 in holes of the chest lubricator: its pipes fill them
    pl += [Q.cx(6.66, *sorted((k * a, k * b)), YV, ZV) - Q.cx(6.1, -40, 40, YV, ZV) for k in (1, -1) for a, b in ((7.5, 12.5), (15.9, 17.5))]          # the press fit of the bushing, drawn .005 in open
    B = M.cube(tuple(Q.HI - Q.LO + np.array((0, 0, 0)))).translate(tuple(Q.LO)) - (st + un(pl) + val)
    # the bore: from the cover to a plane 9 in inside
    keep = Q.cx(14.0, 2.0, 40, n=128) if g > 0 else Q.cx(14.0, -40, -2.0, n=128); P = B.decompose(); dot = M.sphere(.05, 8)
    seed = {'front': Q.SEED['front end'], 'back': Q.SEED['back end']}[end]; o = next(p for p in P if (p ^ dot.translate(seed)).volume() > 1e-6)
    air = next((p for p in P if (p ^ dot.translate(Q.SEED['open air'])).volume() > 1e-6), None)
    if air is not None and abs(air.volume() - o.volume()) < 1: raise RuntimeError('the space leaks to the open air')
    say('space with the valve open', round(o.volume()), 'cu in'); xp = X0 + g * 6.0; cut = M.cube((60, 40, 40)).translate((xp - 60 if g > 0 else xp, YC - 20, 20)) ^ Q.cx(15.5, -40, 40, n=128); o = o - cut
    o = next(p for p in o.decompose() if (p ^ dot.translate(seed)).volume() > 1e-6)
    sh = lambda x0, x1: Q.cx(6.12, *sorted((g * x0, g * x1)), YV, ZV, 256) - Q.cx(6.08, -40, 40, YV, ZV, 256); face = Q.cx(6.02, *sorted((g * (a + dx), g * (b + dx))), YV, ZV, 256)          # what the ring covers
    slot = (o ^ sh(e[0] - .1, e[1] + .1)).volume() / .04; lo_, hi_ = (e[0], a + dx) if way == 'in' else (b + dx, e[1]); un_ = (o ^ sh(lo_, hi_)).volume() / .04; ring_ = (val ^ (Q.cx(6.025, *sorted((g * lo_, g * hi_)), YV, ZV, 256) - Q.cx(5.9, -40, 40, YV, ZV, 256))).volume(); want = opening * slot / (e[1] - e[0])
    if abs(un_ / want - 1) > .1 or ring_ > .15 * opening: raise RuntimeError(f'uncovered slot {un_:.2f} sq in, {want:.2f} expected; ring standing in the opening {ring_:.3f} cu in')
    return o, dict(uncovered_sq_in=un_, slot_sq_in=slot, end=end, way=way, opening=opening, valve_dx=dx, lap=lap, exhaust_clearance=ex, slot=e, valve_edges=(a, b), g=g, xp=xp, volume=o.volume())
def write(path, f, K, way):
    m = f.to_mesh(); v = np.asarray(m.vert_properties)[:, :3].astype(float); t = np.asarray(m.tri_verts); c = v[t]; mid = c.mean(1); n = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; tag = np.full(len(t), 'wall', object)
    tag[(np.abs(n[:, 0]) > .999) & (abs(mid[:, 0] - K['xp']) < .01)] = 'cyl'; steam = (n[:, 2] > .999) & (mid[:, 2] > 79) & (np.hypot(mid[:, 0] - X0, mid[:, 1] - YV) < 7.4); exh = (n[:, 2] > .999) & (mid[:, 2] > 78) & (np.hypot(mid[:, 0] - X0, mid[:, 1]) < 10.1); tag[steam] = 'steam'; tag[exh] = 'exhaust'; rv = np.hypot(mid[:, 1] - YV, mid[:, 2] - ZV); tag[(rv < 6.4) & (np.abs(mid[:, 0] - X0) > 11) & (tag == 'wall')] = 'wall_edge'
    A = {}
    with open(path, 'w') as o:
        for q in ('wall', 'wall_edge', 'cyl', 'steam', 'exhaust'):
            I = np.where(tag == q)[0]; A[q] = float((np.linalg.norm(np.cross(c[I, 1] - c[I, 0], c[I, 2] - c[I, 0]), axis=1) / 2).sum())
            if not len(I): continue
            o.write(f'solid {q}\n')
            for i in I: o.write('facet normal %.6g %.6g %.6g\nouter loop\n' % tuple(n[i]) + ''.join('vertex %.7g %.7g %.7g\n' % tuple(p * .0254) for p in c[i]) + 'endloop\nendfacet\n')
            o.write(f'endsolid {q}\n')
    return {k: round(x, 1) for k, x in A.items()}
if __name__ == '__main__':
    e, w, h, p = sys.argv[1], sys.argv[2], float(sys.argv[3]), os.path.expanduser(sys.argv[4]); f, K = fluid(e, w, h); K['areas'] = write(p, f, K, w); assert (K['areas']['steam'] > 1) != (K['areas']['exhaust'] > 1), 'steam and exhaust are joined'; assert K['areas']['steam' if w == 'in' else 'exhaust'] > 1, 'the port opens to the wrong side'; K['bbox'] = [float(x) for x in f.bounding_box()]; json.dump(K, open(p.replace('.stl', '.json'), 'w')); print(json.dumps(K))
