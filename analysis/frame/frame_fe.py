"""Stress in the main frame (right side, with its rear frame): piston thrust and standing weight, pedestal binders off and on. Elastic, quadratic tetrahedra, NGSolve.
    frame_fe.py MESH.npz OUT.json         MESH.npz from mesh.py (pytetwild) on solid.py's body
LOADS
  thrust   full boiler pressure on one piston, held by the main axle. The couple between cylinder and frame makes the near frame's pull larger: F = P A c/e (Fowler and Mellin, Locomotive Design, part 3, Machinery's Reference Series no. 29,
           1910, p. 10, formula 7). It enters at the 12 cylinder bolts and leaves on the main jaw: on its back face when the frame is pulled, on its front face when it is pushed. The rods could share it among three axles; all on one is the worst.
  weight   from the printed axle loads through the levers of springcheck.py: the rigging pushes the frame up at the hanger seats, the equaliser's fulcrum, the fulcrum casting and the trailing truck's ball seat.
           The boiler rests on it at the saddle, the plates and the two ends of the firebox. The boiler is taken as rigid and level: ASSUMED; how it shares its weight among them is not known.
SIDEWAYS   held where cross-ties, cylinders and end castings join the two frames. Side forces, the tension of the bolts and the shrinkage of the casting are not in it.
binders    'on' means grown to the jaws, the most a binder can do; 'off' means none. A real one lies between."""
import sys, json, numpy as np
from ngsolve import *
import netgen.meshing as nm
SetNumThreads(int(__import__('os').environ.get('FARM_CPUS', 4)))
P_, A_, C_, E_ = 205., np.pi / 4 * 27 ** 2, 44.5 + 21., 42.; F0 = P_ * A_ * C_ / E_
LO = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
ZU = 53.5; d = np.load(sys.argv[1]); Vt, Tt = d['V'].astype(float), d['T']; vol = np.einsum('ij,ij->i', np.cross(Vt[Tt[:, 1]] - Vt[Tt[:, 0]], Vt[Tt[:, 2]] - Vt[Tt[:, 0]]), Vt[Tt[:, 3]] - Vt[Tt[:, 0]]) / 6; Tt[vol < 0] = Tt[vol < 0][:, [0, 2, 1, 3]]
ng = nm.Mesh(dim=3); pid = [ng.Add(nm.MeshPoint(nm.Pnt(*map(float, v)))) for v in Vt]; ng.Add(nm.FaceDescriptor(surfnr=1, domin=1, bc=1))
fc = np.vstack([Tt[:, q] for q in ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))]); k = np.sort(fc, 1); _, i, c = np.unique(k, axis=0, return_index=True, return_counts=True)
for t in Tt: ng.Add(nm.Element3D(1, [pid[a] for a in t]))
for f in fc[i[c == 1]]: ng.Add(nm.Element2D(1, [pid[a] for a in f]))
ng.Update(); m = Mesh(ng); order = np.array([[v.nr for v in e.vertices] for e in m.Elements(VOL)]); X = Vt[order]; cen = X.mean(1); Vo = np.abs(vol) if (order[:, 0] == Tt[:, 0]).all() else np.abs(np.einsum('ij,ij->i', np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), X[:, 3] - X[:, 0]) / 6)
V = VectorH1(m, order=2); u, v = V.TnT(); E, nu = 29e6, .3; mu, lam = E / 2 / (1 + nu), E * nu / (1 + nu) / (1 - 2 * nu); eps = lambda w: Sym(Grad(w)); sig = lambda w: 2 * mu * eps(w) + lam * Trace(eps(w)) * Id(3)
L0 = L2(m, order=0)
def ind(mask, val=1.):
    g = GridFunction(L0); g.vec.FV().NumPy()[:] = mask * val; return g
x, y, z = cen.T; near = lambda X0, r: abs(x - X0) < r
def bolts(pts, r=1.7): return np.any([np.hypot(x - a, z - b) < r for a, b in pts], 0)
CYL = bolts([(184 + s, q) for s in (-15.75, -9.5, -3.25, 3.25, 9.5, 15.75) for q in (37., 44.75)])
SIDE = near(41.5, 13) | near(-41.5, 13) | near(153.5, 8) | near(-106, 7) | near(-286, 8) | CYL | near(125.5, 6)
REST = dict(saddle=CYL, yoke_plate=near(123.3, 1.5) & (z > 49.5), tie_plate_1=near(54.7, 1.) & (z > 53), tie_plate_2=near(28., 1.) & (z > 53), tie_plate_3=near(-28., 1.) & (z > 53), tie_plate_4=near(-55., 1.) & (z > 53), firebox_front=near(-129.9, 4.8) & (z > 47.2), firebox_back=near(-269, 4.) & (z > 41.5))
a = BilinearForm(V, symmetric=True, condense=False); a += InnerProduct(sig(u), eps(v)) * dx + ind(SIDE, 3e4) * u[1] * v[1] * dx
rest = {}
for n_, q in REST.items(): assert q.sum() > 3, n_; K = 2e7 / Vo[q].sum(); rest[n_] = (q, K); a += ind(q, K) * u[2] * v[2] * dx          # 20 million lb an inch each: stiff against the bar
a += ind(CYL, 1e4 / Vo[CYL].sum()) * u[0] * v[0] * dx          # holds the body lengthways; its force is printed and must be about nothing
a.Assemble(); inv = a.mat.Inverse(V.FreeDofs(), inverse='sparsecholesky')
def solve(loads):
    f = LinearForm(V)
    for q, ax, F in loads: assert q.sum() > 3; f += ind(q, F / Vo[q].sum()) * v[ax] * dx
    f.Assemble(); g = GridFunction(V); g.vec.data = inv * f.vec; r = f.vec.CreateVector(); r.data = f.vec - a.mat * g.vec; g.vec.data += inv * r; return g
BK = lambda h: -10.9375 + (h - 28.625) * (10.9375 - 8.75) / (ZU - 28.625)          # the back leg slopes, the front one is upright: layout.JAW_BOT, JAW_TOP
FACE = {-1: (x < BK(z)) & (x > BK(z) - 1.1) & (z > 31) & (z < 46), 1: (x > 8.8) & (x < 9.95) & (z > 31) & (z < 46)}          # shoe or wedge: middle height of the box
q_ = LO; T1, T2, FUL, SEAT = q_['T1'], q_['T2'], q_['fulcrum'], q_['seat']
weight = [(near(59, 4) & (z > 53) & (z < 54.8), 2, T1), (near(24, 4) & (z > 53) & (z < 54.8), 2, T2), (near(-41.5, 7) & (z > 52.2) & (z < 54.6), 2, 2 * T2), (near(153.5, 8), 2, FUL), (bolts([(-166 + e * w, h) for e in (1, -1) for w in (2.25, 6.75, 11.25) for h in (34.75, 38.25, 41.75)]), 2, SEAT)]
case = dict(pull=[(CYL, 0, F0), (FACE[-1], 0, -F0)], push=[(CYL, 0, -F0), (FACE[1], 0, F0)], weight=weight)
out = dict(mesh=dict(points=len(Vt), tets=len(Tt), dof=V.ndof), F=F0, loads=LO, cases={})
LOADED = {'pull': CYL | FACE[-1], 'push': CYL | FACE[1], 'weight': CYL | np.any([w[0] for w in weight], 0) | np.any([w for w in REST.values()], 0)}
QP = [(.1381966, .1381966, .1381966), (.5854102, .1381966, .1381966), (.1381966, .5854102, .1381966), (.1381966, .1381966, .5854102)]; from ngsolve.fem import IntegrationRule; IR = IntegrationRule([*QP], [1 / 24] * 4); IV = IntegrationRule([(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)], [1 / 24] * 4)
def stress(g, ir):
    s = sig(g); C = CoefficientFunction((s[0, 0], s[1, 1], s[2, 2], s[0, 1], s[0, 2], s[1, 2])); p = m.MapToAllElements(ir, VOL); return np.array(C(p)).reshape(len(cen), 4, 6), np.array(CoefficientFunction((specialcf.xref if False else CoefficientFunction((__import__('ngsolve').x, __import__('ngsolve').y, __import__('ngsolve').z))))(p)).reshape(len(cen), 4, 3)
def prin(s): M_ = np.empty(s.shape[:-1] + (3, 3)); M_[..., 0, 0], M_[..., 1, 1], M_[..., 2, 2] = s[..., 0], s[..., 1], s[..., 2]; M_[..., 0, 1] = M_[..., 1, 0] = s[..., 3]; M_[..., 0, 2] = M_[..., 2, 0] = s[..., 4]; M_[..., 1, 2] = M_[..., 2, 1] = s[..., 5]; return np.linalg.eigvalsh(M_)
ZONE = {}
for i, a0 in ((1, 83.), (2, 0.), (3, -83.)): ZONE[f'over box {i}, corners of the jaw and top rail'] = near(a0, 11) & (z > 45); ZONE[f'jaw legs of driver {i}, foot'] = near(a0, 13) & (z < 34)
ZONE.update({'top rail, drivers 1 to 2': (x > 14) & (x < 70) & (z > 45), 'top rail, drivers 2 to 3': (x > -70) & (x < -14) & (z > 45), 'lower rail, drivers 1 to 2': (x > 13) & (x < 70) & (z < 40), 'lower rail, drivers 2 to 3': (x > -70) & (x < -13) & (z < 40), 'bar ahead of driver 1': (x > 97) & (x < 162), 'at the cylinders and ahead': x > 162, 'behind driver 3': (x < -98) & (x > -150), 'splice': (x < -150) & (x > -182), 'rear frame': x < -182})
CUTS = {'over box 1': (83, 47), 'over box 2': (0, 47), 'over box 3': (-83, 47), 'top rail 1 to 2': (50, 47), 'lower rail 1 to 2': (41.5, -40), 'top rail 2 to 3': (-24, 47), 'lower rail 2 to 3': (-41.5, -40), 'ahead of driver 1': (136, 0), 'behind driver 3': (-120, 0), 'behind the splice': (-190, 0)}
def report(g, name, hot):
    s, p = stress(g, IV); pr = prin(s); s4, p4 = stress(g, IR); o = dict(zones={}, cuts={}, rest={})
    up = GridFunction(L0); 
    for n_, (q, K) in rest.items(): o['rest'][n_] = round(-Integrate(ind(q, K) * g[2], m))
    o['held lengthways'] = round(-Integrate(ind(CYL, 1e4 / Vo[CYL].sum()) * g[0], m))
    for n_, q in ZONE.items():
        q = q & ~hot; t = pr[q][:, :, 2]; c = pr[q][:, :, 0]; it = np.unravel_index(t.argmax(), t.shape); ic = np.unravel_index(c.argmin(), c.shape); w = np.repeat(Vo[q], 4) / 4; od = np.argsort(-t.ravel()); cu = np.cumsum(w[od]); o['zones'][n_] = dict(tension=round(float(t.max())), at=np.round(p[q][it], 1).tolist(), tension_beyond_a_tenth_cubic_inch=round(float(t.ravel()[od][min(np.searchsorted(cu, .1), len(od) - 1)])), compression=round(float(c.min())), at_c=np.round(p[q][ic], 1).tolist())
    for n_, (X0, side) in CUTS.items():
        H = .75; q = near(X0, H + 1.5) & ((z > side) if side > 0 else (z < -side) if side < 0 else True); xq, zq = p4[q][..., 0], p4[q][..., 2]; w = np.repeat(Vo[q][:, None], 4, 1) / 4 * (abs(xq - X0) < H) / (2 * H); A = w.sum(); zc = (w * zq).sum() / A; I = (w * (zq - zc) ** 2).sum(); sx = s4[q][..., 0]; N = (w * sx).sum(); M_ = (w * sx * (zq - zc)).sum(); zz = zq[w > 0]
        o['cuts'][n_] = dict(area=round(float(A), 1), z=[round(float(zz.min()), 1), round(float(zz.max()), 1)], N=round(float(N)), M=round(float(M_)), direct=round(float(N / A)), top=round(float(N / A + M_ * (zz.max() - zc) / I)), bottom=round(float(N / A + M_ * (zz.min() - zc) / I)))
    o['down_max'] = round(float(np.abs(np.array(g.vec.FV().NumPy())).max()), 4); out['cases'][name] = o
S = {n_: solve(l) for n_, l in case.items()}
for n_, g in S.items(): report(g, n_, LOADED[n_])
for n_ in ('pull', 'push'):
    g = GridFunction(V); g.vec.data = S[n_].vec + S['weight'].vec; report(g, n_ + ' and weight', LOADED[n_] | LOADED['weight'])
json.dump(out, open(sys.argv[2], 'w'), indent=1)
