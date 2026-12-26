"""strengthcheck.py: standing stresses in the frame's rigging and the two trucks, on sections cut from our own solids.
    . ~/shop/env.sh; python strengthcheck.py [--folder raw]
Loads two ways: from the PRINTED axle loads (Engineering, 4 Aug 1916, p. 99), and from our own weight and centre of gravity; both through the levers of springcheck.py. Nothing is fitted.
Each bar is cut every quarter inch or so over the stated length; the greatest stress of its simple beam or tie is given with its place. Weight standing still: no shocks, no holes' edge peaks, no curves.
ALLOWED  The railroad's own figure was not found. Printed for the trade: Fowler and Mellin, Locomotive Design, Machinery's Reference Series no. 30, 1910, pp. 8-9: equalisers 8,000 lb/sq in in steel casting, 14,000 in wrought iron; hangers 8,000. For pins, bolts, truck castings: none found.
TWO COMPARISONS, not to be mixed. (a) The standing load against the allowed stress. That figure is low BECAUSE the engine jolts, so no shock is added to the load. (b) The standing load half again as great, which the same page gives as a common excess in motion, against the
         elastic limit: 20,000 for steel castings, 40,000 for forgings. The first is printed for the K4s main frame (at least 50,000 tensile, elastic limit at least 0.4 of it: Engineering, 1 Sept 1916, p. 196), the second is the road's least yield point for annealed forgings (same, 29 Sept 1916, p. 295, table II); that these parts were of those steels is ASSUMED. Under 100 per cent is within, over 100 is beyond.
MATERIAL No print or text found names it for the long equaliser, the cross beam or the hangers of the K4s. They are drawn as forgings, ASSUMED, and set against the figure for wrought iron; as steel castings they would stand at 8,000 and be beyond it.
KNOWN    The second table rests on our own weight, whose centre of gravity is known to be off (springcheck.py). The first is the one to judge by. The cross-bearer is beyond the allowed figure as printed for a lighter engine; its size is the print's and is left."""
import sys, numpy as np, manifold3d as m3, springcheck as SC
import kit
P = {}
def solid(sub, name, side=0, near=None):
    "union of the places of a piece, one side of the engine if asked, or the one nearest a point"
    if sub not in P: P[sub] = kit.load_all([sub])
    q = []
    for p in P[sub]:
        if p['name'] != name: continue
        for T in p['T'].astype(float):
            V = p['V'] @ T[:3, :3].T + T[:3, 3]; F = p['F'] if np.linalg.det(T[:3, :3]) > 0 else p['F'][:, ::-1]; c = (V.min(0) + V.max(0)) / 2
            if side and abs(c[1]) > 3 and c[1] * side < 0: continue
            q.append((c, m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))))
    assert q, name
    if near is not None: return min(q, key=lambda t: np.linalg.norm(t[0] - near))[1]
    return m3.Manifold.batch_boolean([t[1] for t in q], m3.OpType.Add)
def cut(M, ax, at):
    "area, and distance to the outer fibre and moment of inertia about the middle for bending in the upright plane, of the section ax=at"
    R = {'x': [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]], 'y': [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], 'z': [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]}[ax]; Q = M.transform(R); Q = Q if Q.volume() > 0 else M.transform(R)
    A = Sy = Iy = 0.; lo, hi = 1e9, -1e9
    for p in Q.slice(float(at)).to_polygons():
        x, y = np.asarray(p, float).T; x2, y2 = np.roll(x, -1), np.roll(y, -1); k = x * y2 - x2 * y; A += k.sum() / 2; Sy += ((y + y2) * k).sum() / 6; Iy += ((y * y + y * y2 + y2 * y2) * k).sum() / 12; lo, hi = min(lo, y.min()), max(hi, y.max())
    s = np.sign(A); A, Sy, Iy = s * A, s * Sy, s * Iy; c = Sy / A if A else 0; return A, max(hi - c, c - lo), Iy - A * c * c
def bend(M, ax, xs, mom, sign=1): r = [(mom(x) * c / I, x) for x in xs for A, c, I in [cut(M, ax, x)] if I > 0]; return max(r)
def tie(M, zs, F): r = [(F / A, z) for z in zs for A, c, I in [cut(M, 'z', z)] if A > 0]; return max(r)
def table(name, load):
    XE, D1, D2, D3, XT = SC.XE, SC.D1, SC.D2, SC.D3, SC.XT; T1, T2 = (load[1] - ud) / 4, (load[3] - ud) / 4; N = (2 * T1 * up + wb * (xf - xb)) / dn; Q = (load[0] - UNS) / 2; r = []
    say = lambda what, sx, lim, note: r.append((what, sx[0], sx[1], lim, note))
    LE = solid('frame', 'long equaliser to the engine truck'); say('long equaliser', bend(LE, 'x', np.arange(xs + 3, xd - 2.5, .5), lambda x: 2 * T1 * (x - xs) if x < xf else N * (xd - x)), 40e3, 'bending')
    CB = solid('frame', 'cross beam of the front equaliser'); say('cross beam of the front equaliser', bend(CB, 'y', np.arange(-18.4, .1, .4), lambda y: T1 * (21 + y)), 40e3, 'bending')
    EQ = solid('frame', EQN, 1); xm = -41.5; say('equaliser between drivers 2 and 3', bend(EQ, 'x', np.arange(xm - 15, xm + 15.1, .5), lambda x: T2 * (17.5 - abs(x - xm))), 40e3, 'bending')
    for nm, F, z0, z1, c in (('spring hanger loop', T1, 66, 82, (D1 - 24, 21, 75)), ('hanger link with crossed pins', T1, 60, 72, (D1 - 24, 21, 65)), ('hanger link to the cross beam', T1, 40, 70, (107, 21, 55)), ('stirrup under the long equaliser', 2 * T1, 26, 50, (107, 0, 38)), ('spring hanger link to the truck', T2 / 2, 20, 60, (-107, 21, 40)), ('spring hanger link to the frame', T2 / 2, 20, 60, (-24, 21, 50)), ('spring hanger link to the equaliser', T2 / 2, 20, 60, (-59, 21, 50))): M = solid('frame', nm, 1, c); b = M.bounding_box(); say(nm, tie(M, np.arange(b[2] + 1.2, b[5] - 1.2, .2), F), 40e3, 'pull')
    M = solid('trucks', TRF); half = M ^ kit.box(400, 60, 80, 0, (XT, 30.01, 30)); say('trailing truck casting, arm to the nose', bend(half, 'x', np.arange(xr + 7, xn - 3, 1.), lambda x: T2 * (xn - x)), 20e3, 'bending')
    e = solid('trucks', 'equaliser, inner', 1); say('equaliser of the leading truck', bend(e, 'x', np.arange(XE - 38, XE + 38.1, .5), lambda x: Q / 4 * (41 - max(18., abs(x - XE)))), 40e3, 'bending')
    b_ = solid('trucks', 'truck cross-bearer') ^ kit.box(4, 100, 60, 0, (XE + 9, 0, 20)); say('cross-bearer of the leading truck, one bar', bend(b_, 'y', np.arange(-16.5, .1, .4), lambda y: N / 4 * (19.875 - max(8.875, abs(y)))), 20e3, 'bending')
    k = solid('trucks', 'swing link', 1, (XE + 9, 8.9, 18)); say('swing link', tie(k, np.arange(15., 25., .25), N / 4), 20e3, 'pull')
    d = 3.75; say('lower swing link pin', (N / 4 * (9 - 3.1) * 32 / np.pi / d ** 3, 0), 40e3, 'bending, load in the middle of the bushes')
    say('bolts of the fulcrum casting, 12 of 1 1/8', ((N + 2 * T1 + wb) / 12 / (np.pi / 4 * 1.125 ** 2), xf), 40e3, 'shear')
    S = (2 * T2 * no - wc * g) / rk / 2; say('bolts of the trailer bearing, 18 of 1 1/4 a side', (S / 18 / (np.pi / 4 * 1.25 ** 2), xr), 40e3, 'shear')
    print(f'{name}: hangers {T1:,.0f} lb each in front, {T2:,.0f} behind; long equaliser on the leading truck {N:,.0f}; ball seats {S:,.0f} each')
    print(f"   {'':46s} {'lb/sq in':>9s} {'at':>8s} {'(a) allowed, share':>22s} {'(b) half again, share of the elastic limit':>44s}")
    for w, s, x, f, n in r:
        al = 8000 if w.startswith(('cross-bearer', 'trailing truck casting')) or 'hanger' in w or 'stirrup' in w else 14000 if 'equaliser' in w else None          # truck castings: the figure for a cast equaliser, borrowed
        print(f"   {w:46s} {s:9,.0f} {x:8.1f} " + (f"{al:13,d} {100 * s / al:5.0f} %{'  BEYOND' if s > al else ''}" if al else f"{'none found':>21s}") + f" {100 * 1.5 * s / f:30.0f} %   {n}")
if __name__ == '__main__':
    W = SC.weigh(); E, xe = W['engine'][0], W['engine'][1][0]; ud = W['driver'][0] / 3; ut, wc, g, ue = W['trailer'][0], W['casting'][0], W['casting'][1][0] - SC.XT, W['etruck'][0]; wb, xb = W['beam'][0], W['beam'][1][0]
    pl = SC.place; xs, xf, xd = pl('frame', 'stirrup under the long equaliser')[0], pl('frame', 'fulcrum gib of the long equaliser')[0], pl('trucks', 'domed seat of the long equaliser')[0]; xn, xr = pl('frame', 'hanger gib under the truck')[0], pl('trucks', 'ball cap of the trailer bearing')[0]
    up, dn, no, rk = xf - xs, xd - xf, xn - SC.XT, xr - SC.XT; UNS = .75 * ue
    P['frame'] = kit.load_all(['frame']); P['trucks'] = kit.load_all(['trucks']); EQN = next(p['name'] for p in P['frame'] if p['name'].startswith(('driving equaliser', 'equaliser between'))); TRF = 'trailing truck frame, one steel casting'
    table('printed axle loads', SC.PRINT)
    truck = lambda t: ue + (2 * t * up + wb * (xf - xb)) / dn; trail = lambda t: (2 * t * no - wc * g) / rk - 2 * t + wc + ut; f = lambda t: np.array([truck(t[0]), ud + 4 * t[0], ud + 4 * t[1], ud + 4 * t[1], trail(t[1])]); X_ = np.array((SC.XE, SC.D1, SC.D2, SC.D3, SC.XT)); q = lambda t: np.array((f(t).sum() - E, f(t) @ X_ - E * xe)); r0 = q((0., 0.)); K = np.column_stack([q((1., 0.)) - r0, q((0., 1.)) - r0])
    table(f'our own weight, {E:,.0f} lb (the engine is still {sum(SC.PRINT) - E:,.0f} lb lighter than printed)', f(np.linalg.solve(K, -r0)))
