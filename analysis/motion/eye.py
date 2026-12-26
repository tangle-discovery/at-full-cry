"""Front eye of the side rod with its bush and pin inside, to test how fe.py loads an eye.   python eye.py EDGE OUT.json
Netgen/OCC mesh, second order, half the width (y >= 0). Printed sizes (Railway Age Gazette, Mech. Ed., March 1915, p. 115, fig. 12): bore 8, outside radius 5 1/2, width 4, fillet 7 1/2 to a shank 7 deep, flanges 3 1/2 by 3/4, web 3/8, pin 6, load 80,000 lb. Set screw hole of 3/4 below and oil hole of 1/4 above are ours.
Bush and pin touch their neighbours through two layers .12 thick that carry only pressure square to the face. The state of rest is found as the least stored work, by Newton steps with a line search; 'settled' or 'stuck' is printed at the end of the list of steps, and a stuck case has no result. No friction, no press fit. The pin has no room in the bush, or .04 across as our solids have, or .19, the most the rule of 1916 allows (3/16).
Cases: 'pushed by rule' is fe.py's way, a cosine load on the bare bore; 'pin and bush' is the contact. Each with and without the two holes.
Printed for this eye, table VIII: tension 9,400, bending 31,700 lb/sq in. Nothing here has been built in metal."""
import sys, json, numpy as np
from ngsolve import *; from netgen.occ import *
h = float(sys.argv[1]); SetNumThreads(int(__import__('os').environ.get('THREADS', 4))); P = 80000.; E, nu, Eb = 29.5e6, .29, 15e6; T = .12
cy = lambda r, w=6.: Cylinder(Pnt(0, -1, 0), Y, r=r, h=w + 1)
def geo(holes, inside):
    cz = 11.; cx_ = -np.sqrt(13 ** 2 - 11 ** 2); half = Box(Pnt(-40, 0, -20), Pnt(20, 2, 20))
    pl = Cylinder(Pnt(0, -1, 0), Y, r=5.5, h=6) + (Box(Pnt(cx_, -1, -5.0), Pnt(-1., 5, 5.0)) - Cylinder(Pnt(cx_, -2, cz), Y, r=7.5, h=9) - Cylinder(Pnt(cx_, -2, -cz), Y, r=7.5, h=9))
    eye = pl * half; sh = Box(Pnt(-26, 0, -3.5), Pnt(cx_ + .01, 1.75, 3.5)) - Box(Pnt(-27, .1875, -2.75), Pnt(-7.2, 3, 2.75)); eye = eye + sh - cy(4.)
    if holes: eye = eye - Cylinder(Pnt(0, 0, 3), Z, r=.125, h=5) - Cylinder(Pnt(0, 0, -7), Z, r=.375, h=4)
    eye.mat('steel'); eye.faces.name = 'free'; eye.faces.Min(X).name = 'end'; eye.faces.Min(Y).name = 'sym'; S = [eye]
    if inside:
        b = Box(Pnt(-9, 0, -9), Pnt(9, 2, 9))
        for a, c, n in ((4 - T, 4., 'outer'), (3 + T, 4 - T, 'bronze'), (3., 3 + T, 'inner'), (0, 3., 'pin')): q = (cy(c) - cy(a) if a else cy(c)) * b; q.mat(n); q.faces.Min(Y).name = 'sym'; S.append(q)
    return Mesh(OCCGeometry(Glue(S)).GenerateMesh(maxh=2.7 * h, curvaturesafety=1 / h, grading=.3))
def solve(holes, inside, room=0.):
    m = geo(holes, inside); m.Curve(2); print('mesh', m.ne, flush=True); V = VectorH1(m, order=2, dirichletx='end', dirichlety='sym'); u, v = V.TnT(); r = sqrt(x * x + z * z); n = CF((x / r, 0, z / r)); eps = lambda w: Sym(Grad(w))
    def sg(w, Em): mu, la = Em / 2 / (1 + nu), Em * nu / (1 + nu) / (1 - 2 * nu); return 2 * mu * eps(w) + la * Trace(eps(w)) * Id(3)
    soft = 1.; g = GridFunction(V); err = lambda w: InnerProduct(n, eps(w) * n); gap = room / 2 * (1 - x / r) / T; hist = []          # half the room is taken up where the pin bears, all of it lies on the far side
    half = lambda w, Em: .5 * InnerProduct(sg(w, Em), eps(w)); a = BilinearForm(V, symmetric=True); a += Variation(half(u, E) * dx('steel|pin')); a += Variation(.5 * soft * u[2] * u[2] * dx)
    if inside:          # the whole as one stored work, least at rest: the layers store work only where they are pressed. This has one lowest point; Newton steps that never go uphill find it
        vol = Integrate(CF(1) * dx('pin'), m); a += Variation(half(u, Eb) * dx('bronze')); a += Variation(soft * 50 * u * u * dx('pin|bronze')); a += Variation(-P / 2 / vol * u[0] * dx('pin'))
        for q, k in (('outer', CF(0)), ('inner', gap)): e = err(u) + k; a += Variation((500 * InnerProduct(eps(u), eps(u)) + .5 * Eb * IfPos(e, 0, e * e)) * dx(q))
    else: c = IfPos(x, x / r, 0) * IfPos(4.02 - r, 1, 0); w = Integrate(c * x / r * ds('free'), m); a += Variation(-P / 2 / w * c * (n * u) * ds('free'))
    d_ = g.vec.CreateVector(); f_ = g.vec.CreateVector(); new = g.vec.CreateVector(); E0 = a.Energy(g.vec)
    for k in range(120):
        a.AssembleLinearization(g.vec); a.Apply(g.vec, f_); d_.data = a.mat.Inverse(V.FreeDofs(), 'sparsecholesky') * f_; slope = abs(InnerProduct(d_, f_)); t = 1.
        while True:
            new.data = g.vec - t * d_; E1 = a.Energy(new)
            if E1 <= E0 - .1 * t * slope * .5 or t < 1e-6: break
            t *= .5
        if t < 1e-6: hist.append('stuck'); break
        g.vec.data = new; E0 = E1; hist.append(float('%.2g' % (slope / abs(E0))))
        if slope < 1e-9 * abs(E0): hist.append('settled'); break
    s = sg(g, E); o = dict(tets=m.ne, dof=V.ndof, rounds=hist)
    def at(p): t = s(m(*p)); M = np.array(t).reshape(3, 3); return M
    big = lambda p: round(float(np.linalg.eigvalsh(at(p))[-1]))
    o['tip, outside (5.5,0)'] = big((5.495, .6, 0)); o['tip, at the bore (4,0)'] = round(float(at((4.005, .6, 0))[2, 2])); o['crown at the bore, away from the hole'] = round(float(at((0, 1.4, 4.005))[0, 0])); o['crown outside'] = round(float(at((0, 1.4, 5.49))[0, 0]))
    o['45 deg outside'] = big((5.49 * .7071, .6, 5.49 * .7071)); o['mean across the crown'] = round(float(np.mean([at((0, 1.0, q))[0, 0] for q in np.linspace(4.05, 5.45, 9)])))
    if holes:
        for nm, rr, sgn in (('oil hole, bore end', .125, 1), ('screw hole, bore end', .375, -1)): o[nm] = max(big((0, rr + .006, sgn * q)) for q in (4.02, 4.1, 4.2))
    shaft = Integrate(IfPos(x + 20, 0, IfPos(x + 22, 1, 0)) * s[0, 0] * dx('steel'), m) / 2; o['pull in the shank, lb, both halves'] = round(2 * shaft); return o
out = {}; only = sys.argv[3:]
for nm, i, room in (('pushed by rule', False, 0.), ('pin and bush, no room', True, 0.), ('pin and bush, .04 room', True, .04), ('pin and bush, 3/16 room', True, .1875)):
    for q in (False, True):
        if only and f'{room:g}{"h" if q else ""}' not in only: continue
        k = f'{nm}, {"holes" if q else "no holes"}'; out[k] = o = solve(q, i, room); print(k); [print('    ', a, b) for a, b in o.items()]; sys.stdout.flush()
json.dump(out, open(sys.argv[2], 'w'), indent=1)
