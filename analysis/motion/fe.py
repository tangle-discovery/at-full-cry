"""Stress in five solids of the motion: main rod, side rod, crosshead, guide, yoke. Elastic, quadratic tetrahedra, NGSolve; meshes by pytetwild (../frame/mesh.py), two for each body.
    fe.py BODY MESH.npz HAND.json OUT.json
Loads from hand.json (solids.py): full boiler pressure on one piston. A pin or bolt pushes on half its hole, most in the middle (weight = cosine), square to the surface. Loads and answers balance; a soft spring on the whole body, 1,000 lb an inch, only keeps it from floating, and its force is printed.
The guide rests on springs at the yoke's post and the cylinder cover, the yoke on springs at its foot bolts, 20 million lb an inch altogether: ASSUMED.
Elements where a load or a rest is spread are left out of the peaks: the pressure there is our own way of putting it in. 'peak' is the greatest pull or squeeze (principal stress) at a corner of an element; 'beyond' is the pull that only a tenth of a cubic inch goes beyond."""
import sys, os, json, numpy as np
from ngsolve import *
import netgen.meshing as nm
from ngsolve.fem import IntegrationRule
SetNumThreads(int(os.environ.get('THREADS', 4)))
body, mesh, hand, dest = sys.argv[1:5]; body = body.replace('side_rod_whole', 'side_rod').replace('_round', '').replace('_dowel', ''); HD = json.load(open(hand))['load']; FF, FB, NG, RY = HD['front'], HD['back'], HD['guide'], HD['yoke']; pi = np.pi
d = np.load(mesh); Vt, Tt = d['V'].astype(float), d['T'].copy(); det = lambda T: np.einsum('ij,ij->i', np.cross(Vt[T[:, 1]] - Vt[T[:, 0]], Vt[T[:, 2]] - Vt[T[:, 0]]), Vt[T[:, 3]] - Vt[T[:, 0]]) / 6
neg = det(Tt) < 0; Tt[neg] = Tt[neg][:, [0, 2, 1, 3]]
ng = nm.Mesh(dim=3); pid = [ng.Add(nm.MeshPoint(nm.Pnt(*map(float, v)))) for v in Vt]; ng.Add(nm.FaceDescriptor(surfnr=1, domin=1, bc=1)); fc = np.vstack([Tt[:, q] for q in ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))]); _, i, c = np.unique(np.sort(fc, 1), axis=0, return_index=True, return_counts=True)
for t in Tt: ng.Add(nm.Element3D(1, [pid[a] for a in t]))
for f in fc[i[c == 1]]: ng.Add(nm.Element2D(1, [pid[a] for a in f]))
ng.Update(); m = Mesh(ng); order = np.array([[v.nr for v in e.vertices] for e in m.Elements(VOL)]); X = Vt[order]; Vo = np.abs(det(order)); x, y, z = X.mean(1).T
V = VectorH1(m, order=2); u, v = V.TnT(); E, nu = 29.5e6, .29; mu, lam = E / 2 / (1 + nu), E * nu / (1 + nu) / (1 - 2 * nu); eps = lambda w: Sym(Grad(w)); sig = lambda w: 2 * mu * eps(w) + lam * Trace(eps(w)) * Id(3); L0 = L2(m, order=0)
def ind(a): g = GridFunction(L0); g.vec.FV().NumPy()[:] = a; return g
def hole(cx, cz, R, ang, t=.45, more=True, axis='y'):
    "the metal just round a hole, weighted for a pin that pushes in the direction ang (degrees, from +x toward +z)"
    a, b = (x - cx, z - cz) if axis == 'y' else (x - cx, y - cz); r = np.hypot(a, b); w = np.maximum(0, (a * np.cos(np.radians(ang)) + b * np.sin(np.radians(ang))) / r); return w * (r < R + t) * (r > R - .3) * more
def pin(cx, cz, R, ang, F, t=.45, more=True):
    "a pin pressing on half its hole in the direction ang: square to the surface everywhere, as a pin without friction must, most in the middle. (eye.py holds the clean model of one eye that this is tested against)"
    w = hole(cx, cz, R, ang, t, more); a, b = x - cx, z - cz; q = np.hypot(a, b); c, d = np.cos(np.radians(ang)), np.sin(np.radians(ang)); n = (w * (a * c + b * d) / q * Vo).sum(); assert (w > 0).sum() > 12, 'a load on nothing'; return [(w * a / q, 0, F, n), (w * b / q, 2, F, n)]
def load(w, *F): assert (w > 0).sum() > 12, 'a load on nothing'; return [(w, ax, f) for ax, f in enumerate(F) if f]
def box(x0, x1, z0, z1, y0=-99, y1=99): return ((x > x0) & (x < x1) & (z > z0) & (z < z1) & (y > y0) & (y < y1)).astype(float)
rest, case, zone = [], {}, {}
if body == 'main_rod':
    b = -129.; bolt = lambda: hole(b - 9.375, 0, 9, 0) * 0 + ((np.abs(z) > 4.4) & (np.abs(z) < 7.9)) * np.maximum(0, -(x - (b - 9.375))) * (np.hypot(x - (b - 9.375), y) < 1.5) / 1.02
    front, back = box(3.45, 4.1, -2.6, 2.6), box(-10., -9.35, -2.1, 2.1)          # the seats on the rod itself: of the front brass, 3.5 ahead of the pin, and of the wedge key, 9.39 behind it
    slot = box(b - 9.1, b - 7.1, -12, 12) * (np.abs(z) > 4.4) * (np.abs(y) < 1.05) * (x < b - 7.13 - (z + 8.35) * .07) * (x > b - 7.13 - (z + 8.35) * .07 - .5)
    pin_f = box(b + 4.95, b + 5.5, -4.2, 4.2)
    case['pull, the stub bolt holds all'] = load(front, FB) + load(bolt(), -FB); case['pull, the wedge holds all'] = load(front, FB) + load(slot, -FB); case['push'] = load(back, -FF) + load(pin_f, FF)
    zone = {'front stub, round the brasses': x > -10, 'front stub to the shank': (x > -20) & (x <= -10), 'shank': (x > -114) & (x <= -20), 'back stub, solid part': (x > b + 4) & (x <= -114), 'jaws of the back stub': x <= b + 4}
elif body == 'plate':          # a known answer: a bar 10 by 1 with a hole of 5, pulled; Howland 1930: 2.16 times the mean stress of what is left beside the hole
    case['pull'] = load(box(17, 21, -9, 9), 50000.) + load(box(-21, -17, -9, 9), -50000.); zone = {'round the hole': np.hypot(x, z) < 4, 'full section': np.abs(x) > 8}
elif body == 'side_rod':
    F = 80000.; r0, r1 = [(np.hypot(x - c, z)[(np.hypot(x - c, z) < 6)]).min() for c in (0, 83.)]
    case['pull'] = pin(0, 0, r0, 180, F) + pin(83, 0, r1, 0, F); case['push'] = pin(0, 0, r0, 0, F) + pin(83, 0, r1, 180, F)
    zone = {'eye on the main pin': np.abs(x) < 9, 'shank': (x > 9) & (x < 74), 'eye on the front pin': (x >= 74) & ~((x > 86.4) & (np.abs(z) < 1.5)), 'tip of the front eye (31,700 printed)': (x > 86.4) & (np.abs(z) < 1.5), 'tongue at the knuckle': x <= -9}
elif body == 'crosshead':
    n = 16.37; r = np.hypot(y, z); cone = ((x > n - 8.8) & (x < n - .2) & (r < 2.3125 + (x - (n - 9)) * .0313 + .4)).astype(float); a = np.radians(30); s_ = -y * np.sin(a) + z * np.cos(a); key = ((np.abs(s_) < .72) | (np.abs(y * np.cos(a) + z * np.sin(a)) < 0)).astype(float) * (x > n - 4.515 + 1.95) * (x < n - 4.515 + 2.55)
    if (key > 0).sum() < 13: s_ = y * np.sin(a) + z * np.cos(a); key = (np.abs(s_) < .72) * (x > n - 2.565) * (x < n - 1.965) * 1.
    cheek = (np.abs(y) > 2.7) & (np.abs(y) < 5.3); top = (z > 10.0) * 1.; tilt = np.degrees(np.arctan2(NG, FF))
    case['push, guide pressing down'] = load(cone, -FF) + pin(0, 0, 3.06, 0, FF, .5, cheek) + pin(0, 0, 3.06, 90, NG, .5, cheek) + load(top, 0, 0, -NG); case['pull, guide pressing down'] = load(key, FB) + pin(0, 0, 3.06, 180, FB, .5, cheek) + pin(0, 0, 3.06, 90, NG, .5, cheek) + load(top, 0, 0, -NG)
    zone = {'cheeks and bosses': (x < 5) & (z < 5.2) & (z > -6), 'web and shoe': z >= 5.2, 'where cheeks meet the neck': (x >= 5) & (x < 9) & (z < 5.2), 'neck': (x >= 9) & (z < 5.2)}
elif body == 'guide':
    xs = float(np.sqrt(129 ** 2 - 15 ** 2)); under = z < 52.0; shoe = under * (np.abs(x - xs) < 12.5) * 1.; post = box(121.7, 129.3, 55.7, 99, -46.8, -42.2); cover = box(156.5, 161.2, 0, 99) * (np.hypot(x - 159.5, np.abs(y + 44.5) - 4.75) < 1.7)
    rest = [('yoke', post, 2, 2e7), ('cylinder cover', cover, 2, 2e7)]; case['shoe pressing up, crank upright'] = load(shoe, 0, 0, NG); case['shoe pressing up, crosshead at its back end'] = load(under * (np.abs(x - 115.5) < 12.) * 1., 0, 0, NG)
    zone = {'bar over the shoe': x < 121, 'at the yoke': (x >= 121) & (x < 130), 'to the cylinder cover': x >= 130}
elif body == 'yoke':
    FBo = [(125.5 + a, h) for a, h in ((-9.1, 47.), (-4.5, 47.), (4.5, 47.), (8.9, 47.), (-4.5, 43.75), (4.5, 43.75))]; foot = np.any([np.hypot(x - a, z - h) < 1.15 for a, h in FBo], 0) * (np.abs(y) > 23.9) * 1.; tie = np.any([np.hypot(x - 125.5 - a * 3.25, np.abs(y) - h) < 1.0 for a in (1, -1) for h in (2.6, 6.6, 10.7, 14.9)], 0) * (z < 52.2) * 1.
    rest = [('foot bolts', foot, k, 2e7) for k in (0, 1, 2)]; pr = lambda s: box(121.7, 129.3, 56, 57.05) * (y * s > 42.2)
    if len(sys.argv) > 5: rest += [('bolts of the cross casting', tie, k, 2e7) for k in (0, 1, 2)]
    case['right guide pressing up'] = load(pr(-1), 0, 0, RY); case['both guides, .7 of it each'] = load(pr(-1), 0, 0, .7 * RY) + load(pr(1), 0, 0, .7 * RY)
    zone = {'arm, outer part': np.abs(y) > 36, 'arm at the foot': (np.abs(y) > 25.3) & (np.abs(y) <= 36), 'foot': (np.abs(y) > 23.9) & (np.abs(y) <= 25.3), 'between the frames': np.abs(y) <= 23.9}
soft = 1e3 / Vo.sum(); a = BilinearForm(V, symmetric=True); a += InnerProduct(sig(u), eps(v)) * dx + soft * InnerProduct(u, v) * dx; ks = []
for n_, q, k, K in rest: assert (q > 0).sum() > 12, n_; w = K * q / (q * Vo).sum(); ks.append((n_, k, w)); a += ind(w) * u[k] * v[k] * dx
a.Assemble(); inv = a.mat.Inverse(V.FreeDofs(), inverse='sparsecholesky'); IV = IntegrationRule([(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)], [1 / 24] * 4); pts = m.MapToAllElements(IV, VOL)
import ngsolve as ngs; P_ = np.array(CoefficientFunction((ngs.x, ngs.y, ngs.z))(pts)).reshape(-1, 4, 3); out = dict(body=body, points=len(Vt), tets=len(Tt), dof=V.ndof, volume=round(float(Vo.sum()), 1), cases={})
for name, L in case.items():
    f = LinearForm(V); hot = np.zeros(len(x), bool)
    for w, ax, F, *n in L: f += ind(F * w / (n[0] if n else (w * Vo).sum())) * v[ax] * dx; hot |= w != 0
    for n_, k, w in ks: hot |= w > 0
    f.Assemble(); g = GridFunction(V); g.vec.data = inv * f.vec; r = f.vec.CreateVector(); r.data = f.vec - a.mat * g.vec; g.vec.data += inv * r
    s = sig(g); s = np.array(CoefficientFunction((s[0, 0], s[1, 1], s[2, 2], s[0, 1], s[0, 2], s[1, 2]))(pts)).reshape(-1, 4, 6); M_ = np.empty(s.shape[:2] + (3, 3))
    for k, (i, j) in enumerate(((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))): M_[..., i, j] = M_[..., j, i] = s[..., k]
    pr = np.linalg.eigvalsh(M_); mis = np.sqrt(((pr[..., 0] - pr[..., 1]) ** 2 + (pr[..., 1] - pr[..., 2]) ** 2 + (pr[..., 2] - pr[..., 0]) ** 2) / 2); o = dict(zones={}, moves_in=round(float(np.linalg.norm(np.array(g.vec.FV().NumPy()).reshape(3, -1), axis=0).max()), 4), soft_spring_lb=[round(float(Integrate(soft * g[k], m))) for k in range(3)], rests={})
    for n_, k, w in ks: o['rests'][f'{n_} {"xyz"[k]}'] = round(float(-Integrate(ind(w) * g[k], m)))
    for n_, q in zone.items():
        q = np.asarray(q, bool) & ~hot; assert q.any(), n_; t, c, w = pr[q][..., 2], pr[q][..., 0], np.repeat(Vo[q], 4) / 4; it, ic = np.unravel_index(t.argmax(), t.shape), np.unravel_index(c.argmin(), c.shape); od = np.argsort(-t.ravel()); k = np.searchsorted(np.cumsum(w[od]), .1)
        o['zones'][n_] = dict(pull=round(float(t.max())), at=np.round(P_[q][it], 1).tolist(), pull_beyond=round(float(t.ravel()[od][min(k, len(od) - 1)])), squeeze=round(float(c.min())), squeeze_at=np.round(P_[q][ic], 1).tolist(), mises=round(float(mis[q].max())))
    out['cases'][name] = o
json.dump(out, open(dest, 'w'), indent=1); print(body, os.path.basename(mesh), out['tets'], 'tets')
for n_, o in out['cases'].items(): print('  ' + n_, 'moves', o['moves_in'], 'soft', o['soft_spring_lb'], o['rests']); [print(f"     {k:32s} pull {q['pull']:7,d} at {q['at']}  beyond .1 cu in {q['pull_beyond']:7,d}  squeeze {q['squeeze']:8,d} at {q['squeeze_at']}  Mises {q['mises']:7,d}") for k, q in o['zones'].items()]
