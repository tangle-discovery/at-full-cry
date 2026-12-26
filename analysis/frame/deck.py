"""Rear deck casting under the pull of the train.
    python deck.py body OUT.stl            the casting from dense/raw, its 24 bolt holes bored
    python deck.py run MESH.npz OUT.json   MESH.npz from gridmesh.py. Elastic, quadratic tetrahedra, NGSolve
PULL     44,000 lb backward on the drawbar pin, about the tractive effort of the class; steady, no shock added. The bar pulls midway between the two bushings (z 33 between 37.6 and 29.1), so each takes its share by the lever.
HELD     by the 24 bolts, their whole length in the casting's sides stiff against the frame. The frames themselves do not give: ASSUMED.
STAND    the six 3/4 in bolts of the shaker stand (backhead.py) go through the top web, z 50.2 to 51.5, 12 to 16 in ahead of the pin: their holes are bored in the body. The grid is too wide to show the edge of so small a hole, so the stress of the
         web round them is given as it is, and three times over: the most a round hole in a wide plate makes of a pull.
PRINTED  allowed stress 8,000 lb/sq in for steel castings at a steady load, low because of shock (Fowler and Mellin, Machinery's Reference Series no. 30, 1910, pp. 8-9)."""
import sys, os, json, numpy as np
P = 44000.; X0, HR = -286.3, 1.99; Z = {'upper bushing': (36.4, 38.7, 37.6), 'lower bushing': (28.0, 30.2, 29.1)}; BOLT = [(x, z) for x in (-291.9, -285.7, -279.4) for z in (31., 36.8, 44.3, 48.2)]; STAND = [(x, s * y) for x, y in ((-273.9, 11.2), (-270.4, 11.2), (-270., 1.8)) for s in (1, -1)]
if sys.argv[1] == 'body':
    H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'dense')); import kit, manifold3d as m3, trimesh; o = os.path.abspath(sys.argv[2]); os.chdir(os.path.join(H, '..', '..', 'dense')); kit.OUT = 'raw'
    p = next(p for p in kit.load_all(['frame']) if p['name'] == 'rear deck casting'); T = p['T'][0].astype(float); V = p['V'] @ T[:3, :3].T + T[:3, 3]; m = m3.Manifold(m3.Mesh(V.astype(np.float32), p['F'].astype(np.uint32)))
    m = (m - m3.Manifold.batch_boolean([m3.Manifold.cylinder(6, .625, .625, 24).rotate((90, 0, 0)).translate((x, s * 18.7 + 3, z)) for x, z in BOLT for s in (1, -1)] + [m3.Manifold.cylinder(2.5, .406, .406, 24).translate((x, y, 49.6)) for x, y in STAND], m3.OpType.Add)).simplify(.02); g = m.to_mesh(); trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts).export(o); print('bodies', len(m.decompose()), 'cu in', round(m.volume())); sys.exit()
from ngsolve import *; from ngsolve.fem import IntegrationRule
import netgen.meshing as nm
SetNumThreads(int(os.environ.get('FE_THREADS', 8))); d = np.load(sys.argv[2]); V0, T0 = d['V'].astype(float), d['T']; det = lambda V, T: np.einsum('ij,ij->i', np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), V[T[:, 3]] - V[T[:, 0]]) / 6
f = det(V0, T0) < 0; T0[f] = T0[f][:, [0, 2, 1, 3]]; ng = nm.Mesh(dim=3); pid = [ng.Add(nm.MeshPoint(nm.Pnt(*map(float, v)))) for v in V0]; ng.Add(nm.FaceDescriptor(surfnr=1, domin=1, bc=1)); F = np.vstack([T0[:, q] for q in ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))]); _, i, c = np.unique(np.sort(F, 1), axis=0, return_index=True, return_counts=True)
for t in T0: ng.Add(nm.Element3D(1, [pid[a] for a in t]))
for t in F[i[c == 1]]: ng.Add(nm.Element2D(1, [pid[a] for a in t]))
ng.Update(); m = Mesh(ng); E_ = np.array([[v.nr for v in e.vertices] for e in m.Elements(VOL)]); XX = V0[E_]; x, y, z = XX.mean(1).T; vol = np.abs(det(V0, E_)); V = VectorH1(m, order=2); u, v = V.TnT(); mu, lam = 29e6 / 2.6, 29e6 * .3 / 1.3 / .4; eps = lambda w: Sym(Grad(w)); sig = lambda w: 2 * mu * eps(w) + lam * Trace(eps(w)) * Id(3); L0 = L2(m, order=0)
def ind(q, a):
    g = GridFunction(L0); g.vec.FV().NumPy()[:] = q * a; return g
bolt = np.any([np.hypot(x - a, z - b) < 1.35 for a, b in BOLT], 0) & (abs(y) > 17.6) & (abs(y) < 19.8); assert bolt.sum() > 50
a = BilinearForm(V, symmetric=True); a += InnerProduct(sig(u), eps(v)) * dx + ind(bolt, 5e8 / vol[bolt].sum()) * u * v * dx; a.Assemble(); L = LinearForm(V); up = (33 - 29.1) / 8.5; load = np.zeros(len(x), bool)
for k, part in (('upper bushing', up), ('lower bushing', 1 - up)):
    r = np.hypot(x - X0, y); q = (r < HR + 1.1) & (x < X0 - .8) & (z > Z[k][0]) & (z < Z[k][1]); assert q.sum() > 5, k; load |= q; L += ind(q, -P * part / vol[q].sum()) * v[0] * dx
L.Assemble(); g = GridFunction(V); inv = a.mat.Inverse(V.FreeDofs(), inverse='sparsecholesky'); g.vec.data = inv * L.vec; back = Integrate(ind(bolt, 5e8 / vol[bolt].sum()) * g[0], m)

C = CoefficientFunction(tuple(sig(g)[i, j] for i in range(3) for j in range(3))); pts = m.MapToAllElements(IntegrationRule([(.25, .25, .25)], [1 / 6]), VOL); s = np.array(C(pts)).reshape(-1, 3, 3); w = np.linalg.eigvalsh(s); vm = np.sqrt(((w[:, 0] - w[:, 1]) ** 2 + (w[:, 1] - w[:, 2]) ** 2 + (w[:, 2] - w[:, 0]) ** 2) / 2)
out = dict(points=len(V0), tets=len(T0), pull=P, taken_by_the_bolts=round(-back), moves=round(float(-g.vec.FV().NumPy()[:].min()), 4)); hot = load | bolt
def peak(n, q):
    q = q & ~hot; i = np.where(q)[0]; k = i[np.argsort(-w[i, 2])]; cu = np.cumsum(vol[k]); j = k[np.searchsorted(cu, .5)]; out[n] = dict(tension=round(float(w[k[0], 2])), at=[round(float(q[k[0]]), 1) for q in (x, y, z)], all_but_half_a_cubic_inch=round(float(w[j, 2])), mises_max=round(float(vm[i].max())))
peak('behind the pin, between hole and rear end', (x < X0) & (abs(y) < 7.6) & (z < 39)); peak('floors ahead of and beside the pin', (x >= X0) & (abs(y) < 14) & (z < 39)); peak('sides and ribs', (abs(y) >= 7.6) & (z < 51)); peak('whole casting', x < 0)
q = np.any([np.hypot(x - a, y - b) < 2.2 for a, b in STAND], 0) & (z > 49.8) & (z < 51.7); peak('top web round the bolts of the shaker stand', q); out['the same three times over, at the edge of a hole'] = 3 * out['top web round the bolts of the shaker stand']['tension']
for k, (z0, z1, _) in Z.items():          # the two planes along which the pin would tear out, and the middle plane behind the hole that bends
    zz = (z0 - .7, z1 + .1) if 'upper' in k else (z0 - .1, z1 + .1); A = lambda y0: (abs(y - y0) < .5) & (x < X0) & (z > zz[0]) & (z < zz[1]); o = {}
    for y0 in (-2.3, 2.3): q = A(y0); ar = vol[q].sum(); o[f'shear at y {y0}'] = dict(area=round(ar, 1), mean=round(float((s[q, 0, 1] * vol[q]).sum() / vol[q].sum())))
    q = A(0.) & ~hot; ar = vol[q].sum(); xc = (x[q] * vol[q]).sum() / ar; I = ((x[q] - xc) ** 2 * vol[q]).sum(); N = (s[q, 1, 1] * vol[q]).sum() / ar; M = (s[q, 1, 1] * (x[q] - xc) * vol[q]).sum(); o['middle, behind the hole'] = dict(area=round(ar, 1), direct=round(float(N)), rear_edge=round(float(N + M * (x[q].min() - xc) / I)), hole_edge=round(float(N + M * (x[q].max() - xc) / I))); out[k] = o
json.dump(out, open(sys.argv[3], 'w'), indent=1); print(json.dumps(out, indent=1))
