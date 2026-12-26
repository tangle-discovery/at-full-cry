"""Stress in BOTH main frames with their ties, for a named position of the cranks. Elastic, quadratic tetrahedra, NGSolve.
    frames_fe.py HALF.npz OUT.json jaw1.npz jaw2.npz jaw3.npz        meshes from gridmesh.py on frames_body.py's bodies
The engine is alike on both sides, so one half serves: loads are split into a like and an unlike part, solved with the middle plane held each in its own way, and put together again.
FORCES, all level forces in balance (printed as 'balance')
  steam    full boiler pressure on both pistons, whatever the crank: more than any cut-off gives. The cylinder gets what the piston does not.
  axles    piston force goes by the main rod to the main pin; the side rods carry a third of a side's force to each of the other axles, which is what equal pull at three axles needs; on a dead centre they carry none (the worst for the main jaw).
           Each axle hands its force to its two boxes by lever arms, pins outside the frames: the near box gets more than the whole, the far one is pulled the other way. Pull at the rail T = sum of piston force x crank height / wheel radius, alike at six wheels.
  T        leaves at the drawbar's pin through the deck casting.
  weight   as in frame_fe.py: printed axle loads through the levers of springcheck.py; the boiler rests on stiff springs at its seats: ASSUMED.
  shoes    a box presses its shoe or wedge over the full height of the box and the full width of the leg.
LEFT OUT   the rods' slope (a tenth of the thrust at the guides), side forces, casting stress, the bolts' own pull, shock.
binders    'on': one with the jaws, right as long as the driven taper stays tight; the force each binder carries is printed.
The jaws' corners are solved a second time on a fine cut-out, moved at its cut faces as the large body moves."""
import sys, json, numpy as np
from ngsolve import *
from ngsolve.fem import IntegrationRule
import netgen.meshing as nm
SetNumThreads(int(__import__('os').environ.get('FARM_CPUS', 4)))
P_, A_, YC, YS, YT, YB, R_, r_ = 205., np.pi / 4 * 27 ** 2, float(sys.argv[6]), float(sys.argv[7]), 30., 21., 40., 14.; PIST = P_ * A_; LO = json.load(open('loads.json')); ZU = 53.5
E, nu = 29e6, .3; mu, lam = E / 2 / (1 + nu), E * nu / (1 + nu) / (1 - 2 * nu); eps = lambda w: Sym(Grad(w)); sig = lambda w: 2 * mu * eps(w) + lam * Trace(eps(w)) * Id(3)
def load(f, bc):
    "mesh, vertices, tetrahedra in the mesh's own order, volumes; bc(points of faces) -> number of the face group"
    d = np.load(f); V, T = d['V'].astype(float), d['T']; vol = np.einsum('ij,ij->i', np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), V[T[:, 3]] - V[T[:, 0]]) / 6; T[vol < 0] = T[vol < 0][:, [0, 2, 1, 3]]
    g = nm.Mesh(dim=3); p = [g.Add(nm.MeshPoint(nm.Pnt(*map(float, v)))) for v in V]
    for k in (1, 2): g.Add(nm.FaceDescriptor(surfnr=k, domin=1, bc=k))
    fc = np.vstack([T[:, q] for q in ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))]); _, i, c = np.unique(np.sort(fc, 1), axis=0, return_index=True, return_counts=True); fc = fc[i[c == 1]]; b = bc(V[fc])
    for t in T: g.Add(nm.Element3D(1, [p[a] for a in t]))
    for f_, k in zip(fc, b): g.Add(nm.Element2D(int(k), [p[a] for a in f_]))
    g.SetBCName(0, 'free'); g.SetBCName(1, 'cut'); g.Update(); m = Mesh(g); order = np.array([[v.nr for v in e.vertices] for e in m.Elements(VOL)]); X = V[order]; return m, V, X, np.abs(np.einsum('ij,ij->i', np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), X[:, 3] - X[:, 0]) / 6), int((b == 2).sum())
m, Vt, X, Vo, ncut = load(sys.argv[1], lambda q: np.where((np.abs(q[..., 1]) < 1e-3).all(1), 2, 1)); assert ncut > 50, 'no faces on the middle plane'
x, y, z = X.mean(1).T; near = lambda a, r: abs(x - a) < r; L0 = L2(m, order=0)
def ind(q, v=1.): g = GridFunction(L0); g.vec.FV().NumPy()[:] = q * v; return g
bolts = lambda pts, r=1.7: np.any([np.hypot(x - a, z - b) < r for a, b in pts], 0); BAR = (y < -17.5) & (y > -24.6)
CYL = near(184, 16) & (y < -40) & (z > 36) & (z < 46); SAD = near(184, 16) & (y > -44.6)
REST = dict(saddle=near(184, 14) & (z > 60), yoke_plate=BAR & near(123.3, 1.5) & (z > 49.5), tie_plate_1=BAR & near(54.7, 1.) & (z > 53), tie_plate_2=BAR & near(28., 1.) & (z > 53), tie_plate_3=BAR & near(-28., 1.) & (z > 53), tie_plate_4=BAR & near(-55., 1.) & (z > 53), firebox_front=BAR & near(-129.9, 4.8) & (z > 47.2), firebox_back=BAR & near(-269, 4.) & (z > 41.5))
BK = lambda h: -10.9375 + (h - 28.625) * (10.9375 - 8.75) / (ZU - 28.625); FACE = {}
for j, a in ((1, 83.), (2, 0.), (3, -83.)): FACE[j, -1] = BAR & (x < a + BK(z)) & (x > a + BK(z) - 1.1) & (z > 30.6) & (z < 49.4); FACE[j, 1] = BAR & (x > a + 8.8) & (x < a + 9.95) & (z > 30.6) & (z < 49.4)
PIN = near(-286.3, 5.) & (y > -5) & (z < 38)
for n, q in {**REST, **{str(k): v for k, v in FACE.items()}, 'cylinder': CYL, 'pin': PIN}.items(): assert q.sum() > 3, n
T1, T2, FUL, SEAT = LO['T1'], LO['T2'], LO['fulcrum'], LO['seat']
WEIGHT = [(BAR & near(59, 4) & (z > 53) & (z < 54.8), 2, T1), (BAR & near(24, 4) & (z > 53) & (z < 54.8), 2, T2), (BAR & near(-41.5, 7) & (z > 52.2) & (z < 54.6), 2, 2 * T2), (BAR & near(153.5, 8), 2, FUL), (BAR & bolts([(-166 + e * w, h) for e in (1, -1) for w in (2.25, 6.75, 11.25) for h in (34.75, 38.25, 41.75)]), 2, SEAT)]
def space(side):
    V = VectorH1(m, order=2, dirichlety='cut') if side == 'like' else VectorH1(m, order=2, dirichletx='cut', dirichletz='cut'); u, v = V.TnT(); a = BilinearForm(V, symmetric=True); a += InnerProduct(sig(u), eps(v)) * dx
    for q in REST.values(): a += ind(q, 2e7 / Vo[q].sum()) * u[2] * v[2] * dx
    k = ind(CYL, 1e4 / Vo[CYL].sum()); a += k * u[0] * v[0] * dx
    if side != 'like': a += k * u[1] * v[1] * dx; k2 = ind(PIN, 1e4 / Vo[PIN].sum()); a += k2 * u[1] * v[1] * dx
    a.Assemble(); return V, a, a.mat.Inverse(V.FreeDofs(), inverse='sparsecholesky')
SP = {s: space(s) for s in ('like', 'unlike')}
def solve(side, loads):
    V, a, inv = SP[side]; v = V.TestFunction(); f = LinearForm(V)
    for q, ax, F in loads: f += ind(q, F / Vo[q].sum()) * v[ax] * dx
    f.Assemble(); g = GridFunction(V); g.vec.data = inv * f.vec; r = f.vec.CreateVector(); r.data = f.vec - a.mat * g.vec; r.data = Projector(V.FreeDofs(), True) * r; g.vec.data += inv * r; return g
def forces(phi, sgn):
    """right crank phi degrees from the forward dead centre, turning as the engine runs ahead; the left one a quarter apart. sgn: which way the steam pushes a piston on a dead centre. -> loads on the right half and the left half, balance"""
    h = {-1: r_ * np.sin(np.radians(phi)), 1: r_ * np.sin(np.radians(phi + 90))}; p, s = {}, {}
    for e in (-1, 1): dead = abs(h[e]) < .01; p[e] = PIST * (sgn if dead else np.sign(h[e])); s[e] = 0. if dead else p[e] / 3
    T = sum(p[e] * h[e] for e in (-1, 1)) / R_; box = {}
    for j in (1, 2, 3):
        acts = [(e * YC, p[e]) for e in (-1, 1)] + [(e * YS, -2 * s[e]) for e in (-1, 1)] if j == 2 else [(e * YS, s[e]) for e in (-1, 1)]
        acts += [(e * YT, T / 6) for e in (-1, 1)]
        for e in (-1, 1): box[j, e] = sum(f * (1 + e * yy / YB) / 2 for yy, f in acts)
    side = {}
    for e in (-1, 1): side[e] = [(CYL, 0, -p[e]), (PIN, 0, -T / 2)] + [(FACE[j, 1 if box[j, e] > 0 else -1], 0, box[j, e]) for j in (1, 2, 3)]          # a box pushed ahead bears on the front leg
    bal = dict(pull=round(T), pistons=[round(p[-1]), round(p[1])], boxes_right=[round(box[j, -1]) for j in (1, 2, 3)], boxes_left=[round(box[j, 1]) for j in (1, 2, 3)], left_over=round(sum(F for e in (-1, 1) for _, _, F in side[e]), 3),
               turning_left_over=round(sum(F * (-e if 0 else e) * (YC if q is CYL else YB if q is not PIN else 0) for e in (-1, 1) for q, _, F in side[e]) , 1)); return side, bal
IV = IntegrationRule([(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)], [1 / 24] * 4); QP = [(.1381966,) * 3, (.5854102, .1381966, .1381966), (.1381966, .5854102, .1381966), (.1381966, .1381966, .5854102)]; IR = IntegrationRule(QP, [1 / 24] * 4)
import ngsolve as ng
def stress(mm, g, ir):
    s = sig(g); c = CoefficientFunction((s[0, 0], s[1, 1], s[2, 2], s[0, 1], s[0, 2], s[1, 2], ng.x, ng.y, ng.z)); q = np.array(c(mm.MapToAllElements(ir, VOL))).reshape(-1, 4, 9); return q[..., :6], q[..., 6:]
def prin(s): a = np.empty(s.shape[:-1] + (3, 3)); a[..., 0, 0], a[..., 1, 1], a[..., 2, 2] = s[..., 0], s[..., 1], s[..., 2]; a[..., 0, 1] = a[..., 1, 0] = s[..., 3]; a[..., 0, 2] = a[..., 2, 0] = s[..., 4]; a[..., 1, 2] = a[..., 2, 1] = s[..., 5]; return np.linalg.eigvalsh(a)
def peak(pr, p, vol, q):
    t = pr[q][..., 2]; c = -pr[q][..., 0]; w = np.repeat(vol[q], 4) / 4; o = {}
    for n, v in (('tension', t), ('compression', c)): i = np.unravel_index(v.argmax(), v.shape); od = np.argsort(-v.ravel()); cu = np.cumsum(w[od]); o[n] = round(float(v.max())); o['at_' + n[0]] = np.round(p[q][i], 1).tolist(); o[n + '_but_a_tenth_cubic_inch'] = round(float(v.ravel()[od][min(np.searchsorted(cu, .1), len(od) - 1)]))
    return o
ZONE = {f'box {i}, top rail and corners': BAR & near(a, 13) & (z > 47.5) for i, a in ((1, 83.), (2, 0.), (3, -83.))}; ZONE.update({f'jaw feet {i}': BAR & near(a, 16) & (z < 30.6) for i, a in ((1, 83.), (2, 0.), (3, -83.))})
ZONE.update({'top rail 1 to 2': BAR & near(41.5, 26) & (z > 47), 'top rail 2 to 3': BAR & near(-41.5, 26) & (z > 47), 'lower rail 1 to 2': BAR & near(41.5, 26) & (z < 36), 'lower rail 2 to 3': BAR & near(-41.5, 26) & (z < 36), 'ahead of driver 1': BAR & (x > 99) & (x < 160), 'behind driver 3': BAR & (x < -99) & (x > -150), 'rear frame': BAR & (x < -182) & (x > -262)})
CUT = {'over box 1': (83, 47, 99), 'over box 2': (0, 47, 99), 'over box 3': (-83, 47, 99), 'binder 1': (83, 0, 30), 'binder 2': (0, 0, 30), 'binder 3': (-83, 0, 30), 'top rail 1 to 2': (47, 47, 99), 'lower rail 1 to 2': (47, 0, 40), 'top rail 2 to 3': (-24, 47, 99), 'lower rail 2 to 3': (-41.5, 0, 40)}
def section(s4, p4, X0, z0, z1):
    H = .75; q = near(X0, H + 1.5) & BAR & (z > z0) & (z < z1)
    if not q.any(): return None
    w = np.repeat(Vo[q][:, None], 4, 1) / 4 * (abs(p4[q][..., 0] - X0) < H) / (2 * H); A = w.sum(); zq = p4[q][..., 2]; zc = (w * zq).sum() / A; I = (w * (zq - zc) ** 2).sum(); sx = s4[q][..., 0]; N = (w * sx).sum(); Mo = (w * sx * (zq - zc)).sum(); zz = zq[w > 0]
    return dict(area=round(float(A), 1), force=round(float(N)), direct=round(float(N / A)), top=round(float(N / A + Mo * (zz.max() - zc) / I)), bottom=round(float(N / A + Mo * (zz.min() - zc) / I)))
SUB = {}
for k, f in ((1, sys.argv[3]), (2, sys.argv[4]), (3, sys.argv[5])):
    a = {1: 83., 2: 0., 3: -83.}[k]; cut = lambda q, a=a: np.where((np.abs(q[..., 0] - a + 16) < 1e-3).all(1) | (np.abs(q[..., 0] - a - 16) < 1e-3).all(1) | (np.abs(q[..., 2] - 47.5) < 1e-3).all(1), 2, 1); ms, Vs, Xs, vs, nc = load(f, cut); assert nc > 50
    W = VectorH1(ms, order=2, dirichlet='cut'); u, v = W.TnT(); A = BilinearForm(W, symmetric=True); A += InnerProduct(sig(u), eps(v)) * dx; A.Assemble(); cx = Xs.mean(1); inner = (np.abs(cx[:, 0] - a) < 13) & (cx[:, 2] > 50)          # away from the cut faces
    SUB[k] = (ms, Vs, vs, W, A, A.mat.Inverse(W.FreeDofs(), inverse='sparsecholesky'), inner, np.unique(np.where((np.abs(np.abs(Vs[:, 0] - a) - 16) < 1e-3) | (np.abs(Vs[:, 2] - 47.5) < 1e-3))[0]))
def fine(k, g):
    ms, Vs, vs, W, A, inv, inner, B = SUB[k]; W1 = VectorH1(ms, order=1); g1 = GridFunction(W1); a1 = g1.vec.FV().NumPy(); n = ms.nv; lost = 0
    for b in B:
        q = Vs[b].copy()
        for t in (0, .02, .08, .2, .4):          # a skin point of the fine cut-out may stand a hair outside the coarse body: step inward
            try: val = g(m(q[0], q[1] + t * np.sign(-21 - q[1]), q[2] - 0. + 0.)); break
            except Exception: val = None
        if val is None: j = np.argmin(((Vt - q) ** 2).sum(1)); val = g(m(*Vt[j])) if 0 else [g.components[c].vec[int(j)] for c in range(3)]; lost += 1
        a1[[b, b + n, b + 2 * n]] = val
    u = GridFunction(W); u.Set(g1, definedon=ms.Boundaries('cut')); r = u.vec.CreateVector(); r.data = -A.mat * u.vec; u.vec.data += inv * r; s, p = stress(ms, u, IV); o = peak(prin(s), p, vs, inner); o['points set from the nearest node'] = f'{lost} of {len(B)}'; return o
out = dict(mesh=dict(points=len(Vt), tets=len(Vo), fine={k: SUB[k][0].nv for k in SUB}), piston=round(PIST), planes=dict(cylinder=YC, side_rod=YS, tread=YT, box=YB), cases={}); G = {}
def report(name, side, e, extra=None):
    "stress in the right (e = -1) or left frame, shown in the right one's place"
    L, U_ = side; c = SP['unlike'][0]; g = GridFunction(VectorH1(m, order=2)); 
    g.vec.data = L.vec - 0 * L.vec if 0 else L.vec; g.vec.data += (1. if e < 0 else -1.) * U_.vec; s, p = stress(m, g, IV); pr = prin(s); s4, p4 = stress(m, g, IR); hot = np.any([v for v in FACE.values()], 0) | np.any([w[0] for w in WEIGHT], 0) | np.any(list(REST.values()), 0)
    o = dict(zones={n: peak(pr, p, Vo, q & ~hot) for n, q in ZONE.items() if (q & ~hot).any()}, cuts={n: section(s4, p4, *c) for n, c in CUT.items()}, fine={f'over box {k}': fine(k, g) for k in SUB}, seats={n: round(-Integrate(ind(q, 2e7 / Vo[q].sum()) * g[2], m)) for n, q in REST.items()}, held_lengthways=round(-Integrate(ind(CYL, 1e4 / Vo[CYL].sum()) * g[0], m)))
    out['cases'][name] = {**(extra or {}), **o}; b = max((v['tension'], v['at_t'], k) for k, v in o['fine'].items()); print(name, '| worst corner', b, flush=True); json.dump(out, open(sys.argv[2], 'w'), indent=1)
w0 = solve('like', WEIGHT); z0 = GridFunction(SP['unlike'][0]); report('weight alone', (w0, z0), -1)
for phi, sgn, word in ((0, 1, 'right crank on the forward dead centre, steam pushing ahead'), (180, -1, 'right crank on the back dead centre, steam pushing back'), (90, 1, 'right crank up'), (270, 1, 'right crank down'), (45, 1, 'right crank up and ahead'), (135, 1, 'right crank up and behind')):
    side, bal = forces(phi, sgn); print(word, bal, flush=True); assert abs(bal['left_over']) < 1, bal; gl = solve('like', [(q, a, F / 2) for e in (-1, 1) for q, a, F in side[e]]); gu = solve('unlike', [(q, a, F / 2 * (1 if e < 0 else -1)) for e in (-1, 1) for q, a, F in side[e]])
    gl.vec.data += w0.vec
    for e, n in ((-1, 'right frame'), (1, 'left frame')): report(f'{word}, with weight: {n}', (gl, gu), e, dict(balance=bal))
