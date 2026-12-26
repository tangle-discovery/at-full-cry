"""Bodies for fe.py and the sums by hand for rods, pins, crosshead, guide and yoke, read on our own undrilled solids (dense/raw/rods.npz).
    . ~/shop/env.sh; python analysis/motion/solids.py [--stl FOLDER]
Nothing here has been built in metal. Every body stands in the frame of its own node: main rod and crosshead with x=0 at the wrist pin, side rods with x=0 at the main pin, guide and yoke in the engine's frame, right side.
LOAD: full boiler pressure, 205 lb/sq in, on one piston. The railroad's own table was made the same way (Railway Age Gazette, Mech. Ed., March 1915, p. 111); its figures stand beside ours. Elastic limit 50,000 lb/sq in is printed there for the heat-treated rods and pins;
30,000 for the steel castings and 35,000 for other forgings are ASSUMED. No whip, no shock, no water in the cylinder."""
import sys, os, json, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'dense'); sys.path.insert(0, D); os.chdir(os.path.join(H, '..', '..'))
import pick, tempfile, manifold3d as m3, layout as L
t_ = tempfile.mkdtemp(); [os.symlink(os.path.abspath(f'dense/raw/{s}.npz'), f'{t_}/{s}.npz') for s in ('rods', 'cylinders')]; S = pick.Pieces(None, t_)
def get(name):
    "the right-hand piece in its node's own frame"
    i = next(i for i in S.take(name) if S.mid[i][1] < 5); V, F = S.mesh(i)
    if S.node[i]: q = np.linalg.inv(L.pose(S.node[i])); V = V @ q[:3, :3].T + q[:3, 3]
    m = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32))); d = m.decompose(); assert sum(q.volume() for q in d) < 1.001 * max(q.volume() for q in d), name; return m
BODY = {'main_rod': 'rods/main rod', 'side_rod': 'rods/front side rod', 'crosshead': 'rods/crosshead body', 'guide': 'rods/upper guide bar'}
def bodies():
    o = {k: get(v) for k, v in BODY.items()}
    y = [i for i in S.take('rods/guide yoke')]; q = []
    for i in y: V, F = S.mesh(i); q.append(m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32))))
    j = m3.Manifold.cube((1.0, .4, 13.4), True).translate((125.5, 0, 58.2)); o['yoke'] = m3.Manifold.batch_boolean(q + [j], m3.OpType.Add); return o          # the joint on the middle line is taken as tight, as its twelve bolts and two plates make it
P = 205.; A = math.pi / 4 * 27 ** 2; FF, FB = P * (A - math.pi / 4 * 3.5 ** 2), P * (A - math.pi / 4 * 4.5 ** 2); FP = 114000.
XW = math.sqrt(129 ** 2 - 15 ** 2); N = FF * 15 / XW          # greatest push on the guide: crank upright, its pin 14 below the axle, the cylinder 1 above it
SIDE = 80000.          # on the side rod at the main pin: 70 per cent of 114,000, as the railroad took it (same volume, pp. 113 and 115, tables VII and VIII)
def cut(M, ax, at):
    R = {'x': [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]], 'y': [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], 'z': [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]}[ax]; Q = M.transform(R); Q = Q if Q.volume() > 0 else M.transform([[-a for a in R[0]], R[1], R[2]])
    A = Sy = Iy = Iz = 0.; lo, hi = 1e9, -1e9
    for p in Q.slice(float(at)).to_polygons():
        x, y = np.asarray(p, float).T; x2, y2 = np.roll(x, -1), np.roll(y, -1); k = x * y2 - x2 * y; A += k.sum() / 2; Sy += ((y + y2) * k).sum() / 6; Iy += ((y * y + y * y2 + y2 * y2) * k).sum() / 12; Iz += ((x * x + x * x2 + x2 * x2) * k).sum() / 12; lo, hi = min(lo, y.min()), max(hi, y.max())
    s = np.sign(A); A, Sy, Iy, Iz = s * A, s * Sy, s * Iy, s * Iz; c = Sy / A if A else 0; return A, max(hi - c, c - lo), Iy - A * c * c, Iz
def main():
    B = bodies(); T = []; say = lambda n, s, lim, pub='', note='': T.append(dict(part=n, stress=round(s), limit=lim, margin=round(lim / s, 2), printed=pub, note=note))
    c = 32 / math.pi; a = [(cut(B['main_rod'], 'x', x)[0], x) for x in np.arange(-116, -14, 2.)]; m = min(a); say('main rod, thinnest section, pull', FP / m[0], 50e3, 10500, f'{m[0]:.2f} sq in at {-m[1]:.0f} in behind the wrist pin')
    q = cut(B['main_rod'], 'x', -64.5); say('main rod, bowing sideways, ends free to turn (load that bows it)', math.pi ** 2 * 29.5e6 * q[3] / 129 ** 2 / q[0], 50e3, '', f'bows at {math.pi ** 2 * 29.5e6 * q[3] / 129 ** 2:,.0f} lb, {math.pi ** 2 * 29.5e6 * q[3] / 129 ** 2 / FP:.2f} times the piston; the column "margin" does not apply')
    a = min((cut(B['side_rod'], 'x', x)[0], x) for x in np.arange(12, 72, 2.)); say('front side rod, thinnest section, 70 per cent of the piston', SIDE / a[0], 50e3, '', f'{a[0]:.2f} sq in')
    say('stub bolt 2 in, two shears, if it holds the filler block alone', FP / (2 * math.pi), 50e3 * .58, '', 'the wedge in its two slots carries part of it; not counted')
    j = [cut(B['main_rod'], 'x', x) for x in np.arange(-137.4, -134.6, .4)] ; j = [k for k in j if k[0] > 0]; m = min(k[0] for k in j); say('jaws of the main rod at bolt and wedge, plain pull', FP / m, 50e3, '', f'{m:.1f} sq in; the bending of the jaws is in fe.py')
    say('piston rod, bored 2 1/2', FP / (math.pi / 4 * (4.5 ** 2 - 2.5 ** 2)), 50e3, 10400); kA = 4 * 1.375 - (4 - math.pi) * .6875 ** 2; R_ = get('cylinders/piston rod'); kw = min((cut(R_, 'x', x)[0], x) for x in np.arange(9., 14, .1)); say('piston rod through its keyway', FP / kw[0], 50e3, 10500, f'{kw[0]:.2f} sq in; the drawing of the rod writes 10,100 there'); en = min((cut(R_, 'x', x)[0], x) for x in np.arange(14.5, 60, .5)); say('piston rod, thinnest section between key and piston', FP / en[0], 50e3, 10400, f'{en[0]:.2f} sq in'); say('key of the piston rod, two shears', FP / (2 * kA), 50e3 * .58, 10900, '4 by 1 3/8 with round edges')
    d, b = 5.5, 3.5; w = 5.45; I = math.pi / 64 * (d ** 4 - b ** 4); arm = (5.25 + 2.75) / 4 - w / 8; say('wrist pin, bending', FF / 2 * arm * d / 2 / I, 50e3, '', 'load even over the 5.45 in of brass, held at the middles of the cheeks'); say('wrist pin on its brass, pressure', FP / 5.5 / 5.5, 50e3, 3700)
    say('guide bolts, two of 1 3/4, running backward', N * .9 / 2 / 1.746, 35e3, '', 'the guide hangs on them then; root of the thread 1.746 sq in; tightening not counted')
    r = N * (159.5 - XW) / (159.5 - 125.5); say('front guide bolts, two of 1 1/2', (N - r) / 2 / 1.294, 35e3, '', 'root of the thread 1.294 sq in')
    say('yoke foot bolts, six of 1 1/4 in one shear', math.hypot(r / 6, 0) / 1.227, 35e3 * .58, '', 'even share; the turning is in fe.py')
    G = B['guide']; f = lambda x: N * np.interp(x, [XW - 12.5, XW + 12.5], [0, 1]) * (x - XW + 12.5 if x < XW + 12.5 else 2 * (x - XW)) / 2 - r * max(0, x - 125.5) if x > XW - 12.5 else 0.
    b_ = max((abs(f(x)) * c1 / I1, x) for x in np.arange(104, 158, .5) for A1, c1, I1, _ in [cut(G, 'x', x)] if A1 > 0); say('upper guide bar, bending as a beam', b_[0], 35e3, '', f'at x {b_[1]:.1f}; shoe pressing evenly over 25 in')
    say('shoe of the crosshead on the guide, pressure', N / (24.9 * 11.7), 50e3, '', 'grooves and holes not taken off')
    print(f'piston {FF:,.0f} lb on the front face, {FB:,.0f} on the back; push on the guide {N:,.0f}; at the yoke {r:,.0f}, at the cylinder cover {N - r:,.0f}')
    for t in T: print(f"  {t['part']:66s} {t['stress']:7,d} lb/sq in  {'printed ' + format(t['printed'], ',') if t['printed'] else '':15s} limit/stress {t['margin']:6.2f}   {t['note']}")
    json.dump(dict(load=dict(front=FF, back=FB, guide=N, yoke=r), hand=T), open(os.path.join(H, 'hand.json'), 'w'), indent=1)
    if '--stl' in sys.argv:
        import trimesh; B['plate'] = m3.Manifold.cube((40, 1, 10), True) - m3.Manifold.cylinder(3, 2.5, 2.5, 180, True).rotate((90, 0, 0)); f = sys.argv[sys.argv.index('--stl') + 1]; os.makedirs(f, exist_ok=True)
        for k, m in B.items():
            d = m.decompose(); m = max(d, key=lambda q: q.volume()); g = m.to_mesh(); t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=False); t.export(f'{f}/{k}.stl'); print(k, 'bodies', len(d), f'{m.volume():.1f} cu in, {m.volume() * .2836:.0f} lb', len(t.faces), 'triangles', np.round(m.bounding_box(), 2))
if __name__ == '__main__': main()
