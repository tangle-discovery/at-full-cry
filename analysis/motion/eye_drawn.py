"""Eyes of the front side rod as dense/rods.py draws them after fig. 12, bush and pin inside.   python eye_drawn.py front|main EDGE OUT.json [case[@load] ..]
Whole width. In it: round eye, flat of 3 1/2 on the crown with its flanks, fillets, shank with flutes run out by 3 1/4 R, grease cup with its bore, stepped hole of 1 3/4 and 1 5/32 through the crown, hole of 13/16 in the bush, grease grooves in the bush, at the main eye the flat at 7 1/8 and the tongue of the knuckle. Left out: edge breaks, the bush's flange, the 3/4 R at the tongue. The hollow plug lies loose and carries nothing; the rear rod pulls nothing.
Load in lb, 80,000 if none is given (printed for this rod); below nothing the rod is pushed. The pin is pushed along its whole length, it does not bend. Contact, layers and solver as in eye.py. The far end of the shank is held fast.
Cases: 'drawn' .04 play as our solids have; 'none' no play; 'worn' 3/16; 'rule' empty bore pressed by fe.py's rule; 'plain' .04 play, no hole and no cup; 'narrow' as drawn, but the hole 1/4 as we had it before the sheet was read again.
Given: the highest tension with its place, the tension that .1 cu in of the steel passes with the middle of that metal, how much metal stands over 50,000 and how far from the bore, the range at the edge of the crown's hole, and at the places where the sheet prints a figure: the mean tension in the crown beside the hole, and the tip on the centre line. Elastic all through. Nothing here has been built in metal."""
import sys, json, os, time, numpy as np
from ngsolve import *; from netgen.occ import *
import ngsolve as ngs
which, h, dest = sys.argv[1], float(sys.argv[2]), sys.argv[3]; todo = sys.argv[4:] or ['drawn', 'rule', 'plain']; SetNumThreads(int(os.environ.get('THREADS', 4)))
E, nu, Eb = 29.5e6, .29, 15e6; T = .12; LIMIT = 50000.
RE, RB, RP, FIL, LO, HI, GR, FL = dict(front=(5.5, 4., 3., 7.5, -2.21875, 2.5, 4, -5.), main=(7.375, 5.5, 4.5, 12., -2.96875, 3., 6, -6.5))[which]; RH = .578125
Yc = lambda r, a, b, x=0., z=0.: Cylinder(Pnt(x, a, z), Y, r=r, h=b - a); Zc = lambda r, a, b, x=0., y=0.: Cylinder(Pnt(x, y, a), Z, r=r, h=b - a); Bx = lambda a, b: Box(Pnt(*a), Pnt(*b))
def geo(holes, inside, rh):
    cz = 3.5 + FIL; cx = -np.sqrt((RE + FIL) ** 2 - cz ** 2); body = lambda y0, y1: Yc(RE, y0, y1) + (Bx((cx, y0, -5.5 if which == 'front' else -7.), (-1, y1, 5.5 if which == 'front' else 7.)) - Yc(FIL, -3, 3, cx, cz) - Yc(FIL, -3, 3, cx, -cz)) + Bx((-28, y0, -3.5), (cx + .01, y1, 3.5)); eye = body(-2, 2)
    if True:
        a = np.arctan2(1.75, RE) + np.arccos(RE / np.hypot(1.75, RE)); L = (RE * np.sin(a), RE * np.cos(a)); d = np.array((-1.75 - cx, RE - cz)); D = np.hypot(*d); e = np.arctan2(d[1], d[0]) - np.arccos(min(1, FIL / D)); K = (cx + FIL * np.cos(e), cz + FIL * np.sin(e)); K = K if which == 'front' else (-L[0], L[1])
        w = WorkPlane(Axes(Pnt(0, -2, 0), -Y, X)); P_ = [L, (1.75, RE), (-1.75, RE), K, (0, RB + .3)]; w.MoveTo(P_[0][0], P_[0][1]); [w.LineTo(*q) for q in P_[1:]]; w.Close(); f = w.Face(); fl = f.Extrude(-4 if f.faces[0].center.y < 0 else 4); bb = fl.bounding_box; fl = fl if bb[1].y > 1.9 else f.Extrude(4); eye = eye + fl
    for s in (1, -1):
        xt = FL - np.sqrt(3.25 ** 2 - 1.4375 ** 2); y0, y1 = sorted((s * .1875, s * 3.5)); eye = eye - Bx((-29, y0, -2.75), (xt, y1, 2.75)) - (Zc(3.25, -2.75, 2.75, xt, s * 3.4375) * Bx((xt - .01, y0, -2.75), (FL + .5, y1, 2.75)))
        xs = FL - np.sqrt(3.25 ** 2 - 9); y0, y1 = sorted((s * 1.75, s * 3.5)); eye = eye - Bx((-29, y0, -9), (xs, y1, 9)) - (Zc(3.25, -9, 9, xs, s * 5.) * Bx((xs - .01, y0, -9), (FL + .3, y1, 9)))
    if which == 'main': eye = eye * Bx((-30, -5, -12), (7.125, 5, 12)); eye = eye + (Yc(6.5, -1, 1, 14.5) + (Bx((1, -1, -7.), (14.5, 1, 7.)) - Yc(5.5, -2, 2, 8.05, 10.) - Yc(5.5, -2, 2, 8.05, -10.)) * Yc(9.6, -1, 1, 7.25)) - Yc(4.25, -2, 2, 14.5)
    if holes: eye = eye + Zc(1.5, RE - .4, RE + 2.375)
    eye = eye - Yc(RB, -3, 3); hole = Zc(rh, RB - .5, RE)
    if holes: eye = eye - Zc(1., RE, RE + 5) - Zc(.89, RE - .5, RE + .1) - hole
    eye.mat('steel'); eye.faces.name = 'free'; eye.faces.Min(X).name = 'end'; S = [eye]
    if holes:
        for e in eye.edges:
            c = e.center
            if abs(c.x) < .8 and abs(c.y) < .8 and RB - .2 < c.z < RE - .3: e.maxh = max(.03, .3 * h * min(1, rh / .578 + .1))
    if inside:
        cut = [Bx((-.2, LO + .5, RP - .5), (.2, HI - .5, RP + .25)).Rotate(Axis(Pnt(0, 0, 0), Y), 360 / GR * i) for i in range(GR)]
        for a, c, n, l0, l1 in ((RB - T, RB, 'outer', -2, 2), (RP + T, RB - T, 'bronze', LO, HI), (RP, RP + T, 'inner', LO, HI)):
            q = Yc(c, l0, l1) - Yc(a, l0 - 1, l1 + 1)
            if n != 'outer':
                for k in cut: q = q - k
            if holes: q = q - (hole if n == 'outer' else Zc(min(rh, .40625), RP - .5, RE))
            q.mat(n); S.append(q)
        p = Yc(RP, LO, HI); p.mat('pin'); S.append(p)
    return Mesh(OCCGeometry(Glue(S)).GenerateMesh(maxh=2.7 * h, curvaturesafety=1 / h, grading=.3))
def solve(holes, inside, room, P, rh=RH):
    t0 = time.time(); m = geo(holes, inside, rh); m.Curve(2); V = VectorH1(m, order=2, dirichlet='end'); print('mesh', m.ne, 'dof', V.ndof, flush=True); u = V.TrialFunction(); r = sqrt(x * x + z * z); n = CF((x / r, 0, z / r)); eps = lambda w: Sym(Grad(w)); sn = 1 if P > 0 else -1
    def sg(w, Em): mu, la = Em / 2 / (1 + nu), Em * nu / (1 + nu) / (1 - 2 * nu); return 2 * mu * eps(w) + la * Trace(eps(w)) * Id(3)
    half = lambda w, Em: .5 * InnerProduct(sg(w, Em), eps(w)); g = GridFunction(V); a = BilinearForm(V, symmetric=True); a += Variation(half(u, E) * dx('steel|pin')); err = lambda w: InnerProduct(n, eps(w) * n); gap = room / 2 * (1 - sn * x / r) / T; hist = []; loose = 50.
    if inside:
        vol = Integrate(CF(1) * dx('pin'), m); a += Variation(half(u, Eb) * dx('bronze')); a += Variation(loose * u * u * dx('pin|bronze')); a += Variation(-P / vol * u[0] * dx('pin'))
        for q, k in (('outer', CF(0)), ('inner', gap)): e = err(u) + k; a += Variation((500 * InnerProduct(eps(u), eps(u)) + .5 * Eb * IfPos(e, 0, e * e)) * dx(q))
    else: c = IfPos(sn * x, sn * x / r, 0) * IfPos(RB + .02 - r, 1, 0); w = Integrate(c * sn * x / r * ds('free'), m); a += Variation(-abs(P) / w * c * (n * u) * ds('free'))
    d_, f_, new = [g.vec.CreateVector() for _ in range(3)]; E0 = a.Energy(g.vec)
    for k in range(120):
        a.AssembleLinearization(g.vec); a.Apply(g.vec, f_); d_.data = a.mat.Inverse(V.FreeDofs(), os.environ.get('SOLVER', 'sparsecholesky')) * f_; slope = abs(InnerProduct(d_, f_)); t = 1.
        while True:
            new.data = g.vec - t * d_; E1 = a.Energy(new)
            if E1 <= E0 - .05 * t * slope or t < 1e-6: break
            t *= .5
        if t < 1e-6: hist.append('stuck'); break
        g.vec.data = new; E0 = E1; hist.append(float('%.2g' % (slope / abs(E0)))); print(k, hist[-1], round(time.time() - t0), 's', flush=True)
        if slope < 1e-9 * abs(E0): hist.append('settled'); break
    s = sg(g, E); R = m.Materials('steel'); IV = IntegrationRule([(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)], [1 / 24] * 4); pts = m.MapToAllElements(IV, R); N = 4; val = lambda c, k: np.array(CF(c)(pts)).reshape(-1, N, k); X = val((ngs.x, ngs.y, ngs.z), 3); q = val((s[0, 0], s[1, 1], s[2, 2], s[0, 1], s[0, 2], s[1, 2]), 6); M = np.empty(q.shape[:2] + (3, 3))
    for k, (i, j) in enumerate(((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))): M[..., i, j] = M[..., j, i] = q[..., k]
    pr = np.linalg.eigvalsh(M); t = pr[..., 2].ravel(); lo = pr[..., 0].ravel(); hoop = q[..., 0].ravel(); up = q[..., 2].ravel(); el = np.array(Integrate(CF(1), m, element_wise=True)); st = np.array([i for i, e in enumerate(m.Elements(VOL)) if e.mat == 'steel']); w = np.repeat(el[st], N) / N; X = X.reshape(-1, 3); assert len(w) == len(t)
    o = dict(load=P, tets=m.ne, dof=V.ndof, seconds=round(time.time() - t0), rounds=hist, steel_cu_in=round(float(w.sum()), 1), carried_by_springs_lb=round(float(Integrate(2 * loose * g[0] * dx('pin|bronze'), m))) if inside else 0); rr = np.hypot(X[:, 0], X[:, 2]); eyez = (X[:, 0] > -RE) & (rr < RE + 2.4)
    def zone(nm, z_):
        i = np.where(z_)[0]
        if not len(i): o[nm] = None; return
        od = i[np.argsort(-t[i])]; k = min(len(od), np.searchsorted(np.cumsum(w[od]), .1) + 1); top = od[:k]; o[nm] = dict(highest=round(float(t[od[0]])), at=X[od[0]].round(2).tolist(), tenth=round(float(t[top[-1]])), tenth_at=np.average(X[top], 0, w[top]).round(2).tolist(), tenth_spread=X[top].std(0).round(2).tolist())
    zone('eye', eyez); zone('crown', eyez & (X[:, 2] > 0) & (np.abs(X[:, 0]) < 2.5)); zone('underside', eyez & (X[:, 2] < 0) & (np.abs(X[:, 0]) < 2.5))
    zone('tip, outer 1/4 in', (rr > RE - .25) & (rr < RE + .01) & (X[:, 0] > 0) & (np.abs(X[:, 2]) < 1.5) & ((which == 'front') | (np.abs(X[:, 1]) > 1.1)))
    dv = dx('steel', bonus_intorder=4); box_ = lambda d: IfPos(.0625 - d * d, 1, 0); I = lambda f: Integrate(f * dv, m)
    for nm, k in (('crown beside the hole, mean along the rod', IfPos(z - RB, 1, 0) * IfPos(RE - z, 1, 0)), ('underside, mean along the rod', IfPos(-RB - z, 1, 0))): k = k * box_(x); o[nm] = round(float(I(k * s[0, 0]) / I(k)))
    k = box_(z) * IfPos(x - RB, 1, 0) * IfPos(RE - x, 1, 0); xi = x - (RB + RE) / 2; mean = I(k * s[2, 2]) / I(k); sl = I(k * xi * s[2, 2]) / I(k * xi * xi); o['tip on the centre line, straight line through the section'] = dict(mean=round(float(mean)), outside=round(float(mean + sl * (RE - RB) / 2)), bore=round(float(mean - sl * (RE - RB) / 2)))
    b = eyez & (t > LIMIT); o['over 50,000'] = dict(cu_in=round(float(w[b].sum()), 5), up_to_in_from_bore=round(float((rr[b] - RB).max()), 3), highest_place=X[b].mean(0).round(2).tolist()) if b.any() else 0
    if holes: k = np.where((np.hypot(X[:, 0], X[:, 1]) < rh + .08) & (X[:, 2] > RB - .2) & (X[:, 2] < RB + .3))[0]; o['edge of the hole at the bore'] = dict(along_the_rod_most=round(float(hoop[k].max())), along_the_rod_least=round(float(hoop[k].min())), tension_most=round(float(t[k].max())), squeeze_most=round(float(lo[k].min())))
    return o
CASES = dict(drawn=(True, True, .04), none=(True, True, 0.), worn=(True, True, .1875), rule=(True, False, 0.), plain=(False, True, .04), narrow=(True, True, .04)); out = {}
for c in todo:
    n_, _, p = c.partition('@'); out[c] = o = solve(*CASES[n_], float(p or 80000), .125 if n_ == 'narrow' else RH); print(which, h, c); [print('    ', a, b) for a, b in o.items()]; sys.stdout.flush(); json.dump(out, open(dest, 'w'), indent=1)
