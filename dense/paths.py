#!/usr/bin/env python
"""Are the ways of gas, steam and water through the boiler open, joined, and kept apart?   . ~/shop/env.sh; python paths.py [--step 1] [planted firebox smokebox header dome tubes elements inside washout netting joints_of_elements]
Reads the solids of dense/out, changes nothing. Three tests:
  flood   a region is cut into cubes; a cube is full when its middle lies in any piece. Air or steam let in at one place spreads through the empty cubes, face to face. Plates thicker than the cube hold it. A gap
          narrower than the cube may be missed, so a good answer says 'open wider than a cube' and 'no leak wider than a cube', no more. What is taken away for a test (fire, netting, an open valve) is printed.
  tight   leaktight.py: is a space shut? It sees slits narrower than its cubes, and takes a slit as shut only in a declared tight joint and only up to .02 in; every one is printed. Before any answer is given,
          and only where the fluid stood on the whole of its own side first: beside each such line stands the share of that side which it filled, and the largest hollows it did not reach;
          known faults are planted (a hole in a sheet, slits, a washout plug left out, a plug on whole sheet, a throttle without its valve); if one is not found, that is a false line too.
--step makes the cubes of the tight test larger or smaller by that factor.
Exit code 1 when any line says NO."""
import sys, os, numpy as np, numba as nb, math, time, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import manifold3d as m3, pick, kit; import leaktight; from leaktight import Tight, raw, planted as tank, spread as flow
SUBS = 'boiler firebox smokebox cylinders backhead mountings'.split(); BAD = []; SHUT = {}; STEP = 1.
@nb.njit(cache=True)
def toggle(T, o, h, n, lo, B):
    for t in range(len(T)):
        ax, ay, az, bx, by, bz, cx, cy, cz = T[t].ravel(); d = (bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if d == 0: continue
        i0 = max(lo[0], int(np.ceil((min(ax, bx, cx)-o[0])/h))); i1 = min(lo[0]+B.shape[0]-1, int(np.floor((max(ax, bx, cx)-o[0])/h))); j0 = max(lo[1], int(np.ceil((min(ay, by, cy)-o[1])/h))); j1 = min(lo[1]+B.shape[1]-1, int(np.floor((max(ay, by, cy)-o[1])/h)))
        for i in range(i0, i1+1):
            x = o[0]+i*h
            for j in range(j0, j1+1):
                y = o[1]+j*h; u = ((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/d; v = ((bx-ax)*(y-ay)-(x-ax)*(by-ay))/d
                if u < 0 or v < 0 or u+v > 1: continue
                k = int(np.ceil((az+u*(bz-az)+v*(cz-az)-o[2])/h))-lo[2]
                if k < B.shape[2]: B[i-lo[0], j-lo[1], max(k, 0)] ^= 1
@nb.njit(cache=True)
def fill(B, G, lo):
    for i in range(B.shape[0]):
        for j in range(B.shape[1]):
            c = 0
            for k in range(B.shape[2]):
                c ^= B[i, j, k]
                if c: G[i+lo[0], j+lo[1], k+lo[2]] = 1
@nb.njit(cache=True)
def spread(G, s, mark):
    "fill from the cube s; returns cubes filled and the box they span"
    nx, ny, nz = G.shape; st = np.empty(1 << 20, np.int64); st[0] = (s[0]*ny+s[1])*nz+s[2]; G[s[0], s[1], s[2]] = mark; n = 1; tot = 0
    while n:
        n -= 1; q = st[n]; k = q % nz; q //= nz; j = q % ny; i = q//ny; tot += 1
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            x, y, z = i+a, j+b, k+c
            if 0 <= x < nx and 0 <= y < ny and 0 <= z < nz and G[x, y, z] == 0:
                G[x, y, z] = mark
                if n == len(st): st2 = np.empty(2*len(st), np.int64); st2[:n] = st; st = st2
                st[n] = (x*ny+y)*nz+z; n += 1
    return tot
@nb.njit(cache=True)
def walk(G, s, e):
    "shortest way from cube s to cube e through empty cubes: list of cubes, last first"
    nx, ny, nz = G.shape; pr = np.full(nx*ny*nz, -1, np.int8); D = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)); q = np.empty(nx*ny*nz, np.int32); q[0] = (s[0]*ny+s[1])*nz+s[2]; pr[q[0]] = 9; a = 0; n = 1; g = (e[0]*ny+e[1])*nz+e[2]
    while a < n and pr[g] < 0:
        w = q[a]; a += 1; k = w % nz; r = w//nz; j = r % ny; i = r//ny
        for d in range(6):
            x, y, z = i+D[d][0], j+D[d][1], k+D[d][2]
            if 0 <= x < nx and 0 <= y < ny and 0 <= z < nz:
                m = (x*ny+y)*nz+z
                if G[x, y, z] == 0 and pr[m] < 0: pr[m] = d; q[n] = m; n += 1
    o = [g]
    if pr[g] < 0: return o[:0]
    while pr[o[-1]] != 9: d = pr[o[-1]]; o.append(o[-1]-((D[d][0]*ny+D[d][1])*nz+D[d][2]))
    return o
@nb.njit(cache=True)
def rest(G, none):
    "after the fillings: empty cubes joined to the border become 8 (outside), what is left becomes 9, hollow by hollow; returns the cubes of each hollow and one cube in it"
    nx, ny, nz = G.shape; g = G.ravel(); size = [0]; one = [0]
    for i in range(nx):
        for j in range(ny):
            for k in range(0, nz, 1 if i == 0 or i == nx-1 or j == 0 or j == ny-1 else max(1, nz-1)):
                c = (i*ny+j)*nz+k
                if g[c] == 0: flow(G, c, 8, none)
    for c in range(len(g)):
        if g[c] == 0: size.append(flow(G, c, 9, none)); one.append(c)
    return np.array(size), np.array(one)
LEAST = .97          # of its own side a fluid must fill before a line may say that it is kept in
def stand(q, sides, others=(), quiet=False):
    """does each fluid stand on the whole of its side? sides: {name: mark}, after all fillings. others: {name: point} of hollows that belong to neither, filled and named here, so that nothing is left out in silence.
    The share is the fluid's cubes over these and every hollow that nothing reached, neither fluid nor outside air. With two fluids each is charged with all the hollows. An unreached part that is open to the outside does not show in
    the share: for that the test asks at named points as well"""
    none = np.empty(0, np.uint8); g = q.G.ravel(); n = {}
    for t, p in dict(others).items():
        c = q.at(p); v = flow(q.G, c, 7, none) if g[c] == 0 else 0; print(f'      not of this side: {t}, {v*q.h**3:.0f} cu in' if v else f'      not of this side: {t}: nothing empty at that point, or already reached')
    for t, m in sides.items(): n[t] = int((q.G == m).sum())
    size, one = rest(q.G, none); left = int(size.sum()); out = {}
    for t, a in n.items(): out[t] = a/max(a+left, 1); print(f'      {t} fills {100*out[t]:.1f} % of its side: {a*q.h**3:.0f} cu in, not reached {left*q.h**3:.1f} in {len(size)-1} hollows')
    for i in np.argsort(-size)[:0 if quiet else 4]:
        if size[i]*q.h**3 > .5: c = one[i]; print('        hollow of', round(float(size[i]*q.h**3), 1), 'cu in at', (q.lo+(np.array([c//(q.n[1]*q.n[2]), c//q.n[2] % q.n[1], c % q.n[2]])+.5)*q.h).round(1).tolist())
    return {t: a >= LEAST for t, a in out.items()}
class Region:
    def __init__(s, lo, hi, h, skip=(), plugs=(), keep=None, seal=0):
        global BY; BY = ''          # this test takes no slit as shut
        s.h = h; s.o = np.array(lo, float)+[.0137, .0171, .0113]; s.n = tuple(int(v) for v in np.ceil((np.array(hi, float)-lo)/h)); s.G = np.zeros(s.n, np.uint8); lo, hi = np.array(lo, float), np.array(hi, float); t = time.time(); c = 0
        for i in np.where((S.lo < hi).all(1) & (S.hi > lo).all(1))[0]:
            if any(q in S.id[i] for q in skip): continue
            V, F = S.mesh(i); c += 1; [s.put(V+np.array(d)*seal, F) for d in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))[:7 if seal else 1]]
        for q in plugs: g = q.to_mesh(); s.put(np.array(g.vert_properties[:, :3], float), np.array(g.tri_verts))
        print(f'   {c} pieces in {s.n[0]} x {s.n[1]} x {s.n[2]} cubes of {h} in, {time.time()-t:.0f} s' + (f'; left out: {", ".join(skip)}' if skip else ''))
    def put(s, V, F):
        a = np.maximum(0, np.floor((V.min(0)-s.o)/s.h).astype(int)); b = np.minimum(s.n, np.ceil((V.max(0)-s.o)/s.h).astype(int)+2)
        if (b <= a).any(): return
        B = np.zeros(tuple(b-a), np.uint8); toggle(V[F].astype(float), s.o, s.h, np.array(s.n), a, B); fill(B, s.G, a)
    def at(s, p): return tuple(int(v) for v in np.round((np.array(p, float)-s.o)/s.h))
    def let(s, p, mark):
        q = s.at(p)
        if s.G[q] != 0: return 0 if s.G[q] == 1 else -int(s.G[q])
        return spread(s.G, q, mark)
    def way(s, a, b, step=8):
        "where a leak runs: points of the shortest way from a to b, in inches"
        G = np.where(s.G == 1, 1, 0).astype(np.uint8); w = np.array(walk(G, s.at(a), s.at(b)), np.int64)[::-1]; ny, nz = s.n[1:]; return [tuple(round(float(v), 1) for v in s.o+s.h*np.array(((q//nz)//ny, (q//nz) % ny, q % nz))) for q in w[::step]]
    def is_(s, p, mark, r=0): i, j, k = s.at(p); return bool((s.G[max(0,i-r):i+r+1, max(0,j-r):j+r+1, max(0,k-r):k+r+1] == mark).any())
    def edge(s, mark, faces='xXyYzZ'): return [f for f, q in zip('xXyYzZ', (s.G[0], s.G[-1], s.G[:, 0], s.G[:, -1], s.G[:, :, 0], s.G[:, :, -1])) if f in faces and (q == mark).any()]
BY = ''
def say(t, ok, more=''):
    print(('  yes  ' if ok else '  NO   ')+t+(' : '+str(more) if more != '' else '')+(f'   [{BY}]' if BY else '')); sys.stdout.flush()
    if not ok: BAD.append(t)
def solid(i): V, F = S.mesh(i); return m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
def hits(q, skip=()):
    b = np.array(q.bounding_box()); o = []
    for i in np.where((S.lo < b[3:]).all(1) & (S.hi > b[:3]).all(1))[0]:
        if any(k in S.id[i] for k in skip): continue
        v = (solid(i) ^ q).volume()
        if v > .002: o.append((S.id[i], round(v, 3)))
    return o
from kit import cyl, pipe
import layout as L
val = lambda v: v['v'] if isinstance(v, dict) else v
B_ = L.J['boiler_K4s']; T2 = val(B_['tubes_half']); FC, FR = val(B_['flue_cols']), val(B_['flue_rows']); SZ = L.SBZ; TUB = [(y, SZ+q) for y, q in T2]+[(-y, SZ+q) for y, q in T2 if y > 0]; FLU = [(g*c, SZ+r) for r in FR for c in FC for g in (1, -1)]
FIRE = ('firebox/glowing coal', 'firebox/coal,', 'firebox/clinker', 'firebox/ash#', 'firebox/ash in', 'backhead/fire door')
def firebox():
    print('GAS, from the grate to the tubes'); FI = FIRE[:-1]; R = Region((-263, -47, 27), (-74, 47, 171), .3, FI); n = R.let((-160, 0, 50), 2); say('air under the grate', n > 0, f'{n*.027/1728:.0f} cu ft reached'); say('through the grate to the fire side of the arch', R.is_((-200, 0, 85), 2)); say('over the arch into the combustion chamber', R.is_((-90, 0, 115), 2))
    m = [q for q in TUB+FLU if not R.is_((-80.7, *q), 2)]; say(f'at the mouth of all {len(TUB)} tubes and {len(FLU)} flues', not m, m or '')
    print('AIR, with the dampers as they stand'); say('the ash pan is open to the air', bool(R.edge(2)), R.edge(2))
    A = np.eye(4); q = [solid(i) for i in S.take('firebox/arch brick*')]; b = m3.Manifold.batch_boolean(q, m3.OpType.Add).bounding_box(); print(f'   the arch covers x {b[0]:.0f} to {b[3]:.0f}, z {b[2]:.0f} to {b[5]:.0f}')
def tubes():
    print('GAS, through the tubes'); bad = [q for q in TUB for x in hits(cyl(1.8, 229.5, 'x', c=0, n=12).translate((33.9, *q)))[:1]]; say(f'a bar of 1.8 in goes through all {len(TUB)} tubes, x -80.8 to 148.6', not bad, bad or '')
    bad = {str(hits(cyl(.4, 229.5, 'x', c=0, n=8).translate((33.9, y+a, z)))[:2]) for y, z in FLU for a in (2.33, -2.33) if hits(cyl(.4, 229.5, 'x', c=0, n=8).translate((33.9, y+a, z)))}; say(f'gas runs beside the elements in all {len(FLU)} flues', not bad, list(bad)[:2] or '')
    U = [solid(i) for i in S.take('firebox/superheater flue#0')+S.take('firebox/element pipe#0-3')+S.take('firebox/element support#0-3')]
    y, z = FLU[0]
    for x in (0., 8.3):
        a = math.pi*2.602**2-sum(((solid(i) ^ cyl(5.204, .02, 'x', c=0, n=64).translate((x, y, z))).volume()/.02) for i in S.take('firebox/element pipe')+S.take('firebox/element support') if S.lo[i, 0] < x < S.hi[i, 0] and abs(S.mid[i, 1]-y) < 2 and abs(S.mid[i, 2]-z) < 2); print(f'   free for gas in one flue at x {x}: {a:.2f} sq in')
def smokebox():
    P0 = (184, 0, 180.6); print('GAS, from the tubes to the chimney'); NET = 'smokebox netting'; R = Region((146, -42, 77), (225.5, 42, 182), .25, (NET, 'cinders')); F = np.linspace
    n = R.let((149.2, 0, 90), 2); say('behind the diaphragm', n > 0); m = [q for q in TUB if not R.is_((149, *q), 2, 1)]; say(f'at the front end of all {len(TUB)} tubes', not m, m or ''); say('under the table plate, ahead of the front edge of it', R.is_((210, 0, 95), 2)); say('at the netting', R.is_((206, 0, 104), 2, 3)); say('at the bell of the stack', R.is_((184, 0, 110), 2)); say('at the top of the stack', R.is_((184, 0, 179), 2))
    say('exhaust steam from the saddle joins it at the nozzle', R.is_((184, 0, 79.5), 2)); 
    a, b = .4-.134, .4; print(f'   the meshes: {a:.3f} in square, {100*a*a/b/b:.0f} % open')
def dome():
    print('STEAM, dome to dry pipe'); lift = ('throttle valve', 'throttle stem')
    R = Region((-60, -14, 140), (-12, 14, 178), .2); n = R.let((-36, 0, 175.2), 2); say('steam space', n > 0); R = Region((-60, -14, 140), (-12, 14, 178), .2, lift); n = R.let((-36, 0, 175.2), 2); say('with the throttle valve out (open) it reaches the standpipe and the dry pipe', R.is_((-30.4, 0, 157), 2) and R.is_((-13, 0, SZ+29), 2))
    h = hits(cyl(7.8, 164.5, 'x', c=0).translate((67.5, 0, SZ+29))); say('a bar of 7.8 in goes through the dry pipe (8.5 in bore, rivet heads stand .3 in into it), x -14.7 to 149.7', not h, h or '')
def elements():
    print('STEAM, in the superheater elements'); o = 1.05; xb, xf = -54.6, 149.4; xk = lambda k: 152.9+3.02*k; bad = []
    for r_, r in enumerate(sorted(FR, reverse=True)):
        zc = SZ+r
        for c in FC:
            for g in (1, -1):
                Y = g*c; up = lambda s: [(xk(r_), Y+s*1.62, 139.98), (xk(r_), Y+s*1.62, min(zc+o+4.6, 138)), (xk(r_), Y+s*o, zc+o), (xf-.4, Y+s*o, zc+o)]; Q = [pipe(up(s), .9, 2.2, 8) for s in (1, -1)]+[cyl(1.1, xf-xb, 'x', c=0, n=10).translate(((xf+xb)/2, Y+a, zc+b)) for a in (-o, o) for b in (-o, o)]+[pipe([(xb+.1, Y+a, zc+o), (xb-2., Y+a, zc+o), (xb-2., Y+a, zc-o), (xb+.1, Y+a, zc-o)], .9, .95, 8) for a in (-o, o)]+[pipe([(xf-.1, Y+o, zc-o), (xf+1.9, Y+o, zc-o), (xf+1.9, Y-o, zc-o), (xf-.1, Y-o, zc-o)], .9, .95, 8)]
                for q in Q:
                    h = hits(q)
                    if h: bad.append((round(Y, 1), round(zc, 1), h[:2]))
    say('a bead of .9 in runs from the header, down and back twice, and up again, in all 40 elements', not bad, bad[:4] or '')
def space(lo, hi, h, skip=(), plugs=(), way=False, tell=True, cuts={}, rule=None):
    "a Tight region of dense/out; plugs: solids that close what the test wants closed"
    lo, hi = np.array(lo, float), np.array(hi, float); I = [i for i in np.where((S.lo < hi).all(1) & (S.hi > lo).all(1))[0] if not any(q in S.id[i] for q in skip)]
    cut = lambda i: next((c for k, c in cuts.items() if k in S.id[i]), None); q = Tight([(S.id[i], *(raw(solid(i)-cut(i)) if cut(i) is not None else S.mesh(i))) for i in I]+[(f'plug/plug#{k}', *raw(m)) for k, m in enumerate(plugs)], lo, hi, h*STEP, way, **({'rule': rule} if rule else {}))
    global BY; BY = f'{sum(len(v[2]) for v in q.shut.values())} joints of {len(q.shut)} kinds taken as shut by declaration, not proven'
    if tell:
        for k, (w, d, n) in q.shut.items(): e = SHUT.setdefault(k, [0., d, set()]); e[0] = max(e[0], w); e[2] |= {(a, b) for a, b in n}
    if SLITS: q.open_slits()
    return q
def trace(q, p):
    "the way of a leak, and the pieces beside it"
    if not len(q.back): return
    o = q.way(p); last = None; print(f'      way of {len(o)} cubes:')
    for a in o[::3]:
        a = np.array(a); r = .3; m = sorted({S.id[i] for i in np.where((S.lo < a+r).all(1) & (S.hi > a-r).all(1))[0] if (solid(i) ^ kit.box(2*r, 2*r, 2*r, 0).translate(tuple(a))).volume() > 1e-6})
        if m != last: print('      ', a.round(2).tolist(), m[:7]); last = m
def faults():
    print('PLANTED, before any answer: a tank in two halves'); say('every fault planted in the tank is found, and the sound tank holds', tank(.1*STEP)); B = kit.box; w = B(6, 5, 6, 0)-B(5.4, 4.4, 5.4, 0)
    for t, m, ok in (('a whole tank counts as filled', w, True), ('a tank with a wall across, water let in on one side only, does not', w+B(.3, 5, 6, 0), False)):
        q = Tight([('t/tank#0', *raw(m))], (-4, -3.5, -4), (4, 3.5, 4), .1*STEP); q.let((1.5, 0, 0), 3); say('planted: '+t, stand(q, {'water': 3}, quiet=True)['water'] == ok)
def declared():
    "two faults planted at a declared joint of the real boiler, the ring under the dome cap: the slit wider than .02 in, and the joint left out of the list. Water stands in the dome and must not come out under the cap"
    ring, cap = (next(i for i in range(len(S.id)) if n in S.id[i]) for n in ('/dome joint ring#', '/dome cap#')); lo, hi = S.lo[ring], S.hi[ring]; c = (lo+hi)/2; R = (lo[0]-7, lo[1]-7, c[2]-8), (hi[0]+7, hi[1]+7, c[2]+3), .1, ('lagging', 'casing', 'jacket')
    out = lambda **k: (lambda q: (q.let((c[0], c[1], c[2]-1.5), 3) > 0, bool(q.edge(3, 'xXyYZ'))))(space(*R, tell=False, **k)); without = lambda a, b: None if {a.split('/')[-1], b.split('/')[-1]} == {'dome cap', 'dome joint ring'} else leaktight.joint(a, b)
    print('PLANTED at a declared joint, the ring under the dome cap'); a = out(); say(f'as drawn, slit {S.lo[cap][2]-hi[2]:.3f} in, it holds', a == (True, False)); b = out(cuts={'/dome cap#': kit.box(60, 60, 1., 0, at=(c[0], c[1], hi[2]+.03-.5))}); say('planted: the same slit made .03 in wide is found', b == (True, True))
    e = out(rule=without); say('planted: the same joint left out of the list is found', e == (True, True))
def hip():
    "a small box round the left and the right hip, fine cubes: water inside must stay in, and must come out when the gap this shell once had is cut again"
    print('THE HIP, where the wrapper sheets meet the round course'); f = ('coal', 'clinker', 'firebox/ash', 'lagging', 'jacket', 'cinders', 'casing')
    for side, g in (('left', 1), ('right', -1)):
        R = (-90, min(g*33., g*50.), 116.), (-73, max(g*33., g*50.), 146.), .1, f; a = [np.array((-76., g*y, 130.)) for y in (39., 47.5)]
        for cut in (True, False):
            q = space(*R, (), WAY, not cut, {'dome course, upper sheet': kit.box(.1, 200, 90, 0, at=(-81.7, 0, 158.))} if cut else {}); n = q.let(tuple(a[0]), 3); air = q.is_(tuple(a[1]), 3)
            if not n: say(f'{side}: water stands inside', False); continue
            say(f'planted, {side}: the gap of .1 in at the end of the wrapper is found', air) if cut else say(f'{side}: as drawn, the hip holds water', not air)
            if air and not cut and WAY: trace(q, tuple(a[1]))
SMOKE = lambda: [cyl(1.95, 231, 'x', c=0, n=24).translate((34.5, *q)) for q in TUB]+[cyl(5.3, 231, 'x', c=0, n=40).translate((34.5, *q)) for q in FLU]          # bars in the tubes and flues: their walls are thinner than two cubes
def inside():
    print('WATER AND STEAM, the whole boiler'); f = ('coal', 'clinker', 'firebox/ash', 'lagging', 'jacket', 'cinders'); R = (-262, -47.6, 56.5), (151, 47.6, 181), .15, f
    # planted: the fault this shell once had. Its wrapper ended .1 in behind the round course, with no lap, above z 113 (24 December 2026); the older test called it tight, because its water had not filled the boiler
    q = space(*R, SMOKE(), False, False, {'dome course, upper sheet': kit.box(.1, 200, 90, 0, at=(-81.7, 0, 158.))}); q.let((-150, 0, 146), 3); say('planted: a gap of .1 in at the end of the wrapper sheets, above z 113, is found', bool(q.edge(3)))
    q = space(*R, SMOKE(), WAY); full = q.let((-150, 0, 146), 3) > 0; say('water space', full)
    for n, p in (('between the side sheets, left', (-190, 43., 90)), ('between the side sheets, right', (-190, -43., 90)), ('in the back leg', (-252, 20, 90)), ('in the throat', (-121, 0, 72)), ('round the tubes at the back tube sheet', (-76, 0, 100)), ('at the front tube sheet', (147, 0, 85)), ('steam in the dome', (-36, 0, 175.2))): v = q.is_(p, 3); full &= bool(v); say(n, v)
    got = []; dry = (('fire', (-200, 0, 85)), ('combustion chamber', (-90, 0, 115)), ('smokebox', (149.6, 0, 112)), ('standpipe, throttle shut', (-30.4, 0, 157)))
    for n, p in dry:
        v = q.is_(p, 3); got.append((n, v)); trace(q, p) if v and WAY else None
    e = q.edge(3)
    if e and WAY:
        for k, a in zip('xXyYzZ', (q.G[0], q.G[-1], q.G[:, 0], q.G[:, -1], q.G[:, :, 0], q.G[:, :, -1])):
            if k in e: u, v = np.argwhere(a == 3)[0]; c = dict(x=(0, u, v), X=(q.n[0]-1, u, v), y=(u, 0, v), Y=(u, q.n[1]-1, v), z=(u, v, 0), Z=(u, v, q.n[2]-1))[k]; trace(q, q.lo+(np.array(c)+.5)*q.h)
    full &= stand(q, {'water and steam': 3}, {n: p for n, p in dry})['water and steam']
    if not full: print('      water does not stand everywhere it should, so nothing below is shown to be tight')
    for n, v in got: say(f'water and steam stay out of the {n}', full and not v)
    say('water and steam do not reach the open air', full and not e, e or '')
def washout():
    print('WASHOUT PLUGS, one by one'); I = [i for i in range(len(S.id)) if S.name[i].strip().startswith('washout plug')]; shut = []; leak = []; blind = 0; gone = 0
    for m, i in enumerate(I):
        A = S.T[i]; w = lambda z: (A @ np.array((0, 0, z, 1.)))[:3]; lo, hi = np.minimum(w(-7), w(3))-3, np.maximum(w(-7), w(3))+3; sk = ('lagging', 'jacket', 'casing'); run = lambda skip=(), pl=(): space(lo, hi, .1, sk+tuple(skip), pl, tell=not pl and not skip)
        d = next((z for z in np.arange(-6., 0, .25) if run_free(w(z))), None); q = run(); ok = d is not None and q.let(w(d), 3) > 0 and q.is_(w(.05), 3)
        if not ok: shut.append((S.id[i], np.round(w(0), 1).tolist()))
        if q.is_(w(2.6), 3): leak.append(S.id[i])
        if m < 1 or m == len(I)-1:          # planted: a plug on whole sheet, and a plug left out
            q = run(pl=(m3.Manifold.cylinder(2.5, 2.2, 2.2, 32).translate((0, 0, -2.6)).transform(A[:3]),)); q.let(w(d), 3); blind += not q.is_(w(.05), 3); q = run((S.id[i],)); q.let(w(d), 3); gone += q.is_(w(2.6), 3)
    say('planted: a plug standing on whole sheet is found (two tried)', blind == 2); say('planted: a plug left out is found (two tried)', gone == 2); say(f'behind each of the {len(I)} washout plugs the sheet is open', not shut, shut or ''); say('and none lets water past', not leak, leak or '')
def run_free(p): return not hits(kit.cyl(.5, .5, c=0, n=10).translate(tuple(p)))
def netting():
    print('GAS, is there a way round the netting?'); P0 = [cyl(78.4, .7, 'x', c=0).translate((147.9, 0, SZ)), kit.cyl(40, 1.2, c=0).translate((184, 0, 181)), kit.cyl(12, 1., c=0).translate((184, 0, 78.))]; N = [solid(i).hull() for i in S.take('smokebox/smokebox netting*')]
    q = space((147.6, -42, 76), (226, 42, 182), .1, ('cinders', 'smokebox netting', 'lagging'), P0+N, WAY); say('gas behind the netting', q.let((149.2, 0, 90), 2) > 0); v = q.is_((184, 0, 110), 2); trace(q, (184, 0, 110)) if v and WAY else None
    e = q.edge(2)
    if e and WAY: edges(q, 2)
    w = q.let((184, 0, 110), 3); e3 = q.edge(3)
    if e3 and WAY: edges(q, 3)
    f = stand(q, {'gas behind the netting': 2, 'gas ahead of it': 3}, {'steam pipe, right': (184, -49.75, 80.), 'steam pipe, left': (184, 49.75, 80.), 'header, saturated side': (149.5, 0, SZ+29), 'exhaust under the nozzle': (184, 0, 79.5)}); a, b = f.values()
    say(f'the only way to the stack is through the netting (its {len(N)} panels made solid for this)', a and not v); say('no way to the open air behind the netting', a and not e, e or ''); say('nor ahead of it, but the stack', b and w > 0 and not e3, e3 or '')
def edges(q, mark):
    for k, a in zip('xXyYzZ', (q.G[0], q.G[-1], q.G[:, 0], q.G[:, -1], q.G[:, :, 0], q.G[:, :, -1])):
        if (a == mark).any(): u, v = np.argwhere(a == mark)[0]; c = dict(x=(0, u, v), X=(q.n[0]-1, u, v), y=(u, 0, v), Y=(u, q.n[1]-1, v), z=(u, v, 0), Z=(u, v, q.n[2]-1))[k]; print('      at', k); trace(q, q.lo+(np.array(c)+.5)*q.h)
def header():
    print('STEAM, header and steam pipes'); xk = lambda k: 152.9+3.02*k; M_ = [(xk(k), g*c+s*1.62) for k in range(5) for c in FC for g in (1, -1) for s in (-1, 1)]; pl = [cyl(1.5, 1.1, c=0, n=16).translate((*q, 139.7)) for q in M_]+[cyl(14.4, .5, c=0).translate((184, s*49.75, 79.2)) for s in (1, -1)]+[cyl(9.4, .5, 'x', c=0).translate((148., 0, SZ+29))]; M_ = [(*q, 140.6) for q in M_]
    q = space((147.5, -59, 78.5), (193, 59, 159), .1, ('steam pipe lagging',), pl, WAY); n = q.let((149.5, 0, SZ+29), 2); a = [q.is_(p, 2) for p in M_]; say('from the dry pipe to 40 element ends', sum(a) == 40, sum(a)); say('every element is fed at one end only', all(a[i] != a[i+1] for i in range(0, 80, 2)))
    line = []
    for k, t in ((2, 'saturated'), (3, 'superheated')):
        if k == 3: r = [M_[i] for i in range(80) if not a[i]]; n = q.let(r[0], 3) if r else 0; say('the other 40 ends open into one other chamber', n > 0 and all(q.is_(p, 3) for p in r), sum(q.is_(p, 3) for p in r))
        e = q.edge(k); o = [p for p in ((150, 35, 100), (190, 0, 110)) if q.is_(p, k)]; line.append((t, not e and not o, e or ''))
        if (e or o) and WAY: edges(q, k); [trace(q, p) for p in o]
    for s_, t in ((-1, 'right'), (1, 'left')): say(f'hot chamber to the {t} valve chest', q.is_((184, s_*49.75, 80.), 3))
    f = stand(q, {'saturated': 2, 'superheated': 3}); [say(f'{t} steam stays in', f[t] and ok, e) for t, ok, e in line]
    q = space((147.5, -40, 137), (170, 40, 158), .1, ('header finger plug#0',), pl[:80]+[pl[-1]], tell=False); q.let((149.5, 0, SZ+29), 2); r = next((p for p in M_ if not q.is_(p, 2)), None); q.let(r, 3) if r else None; say('planted: with one header plug left out steam gets out', bool(q.edge(2) or q.edge(3)))
def joints_of_elements():
    print('STEAM, the joints of one element at the header, seen fine'); y = FC[0]; x = 152.9+3.02*2; q = space((x-1.45, y-3, 136.6), (x+1.45, y+3, 142.5), .035, (), [cyl(1.32, .3, c=0, n=24).translate((x, y+s_*1.62, 137.6)) for s_ in (1, -1)], WAY)
    for s_, k in ((-1, 2), (1, 3)): q.let((x, y+s_*1.62, 139.6), k); v = q.is_((x, y, 138.6), k); say(f'the joint of the {"feed" if s_ < 0 else "return"} end holds', q.is_((x, y+s_*1.62, 140.6), k) and not v); trace(q, (x, y, 138.6)) if v and WAY else None
def shut_throttle():
    print('STEAM, the throttle'); d = lambda skip=(): space((-60, -14, 146), (-12, 14, 178), .1, ('lagging',)+tuple(skip), [cyl(9., .6, 'x', c=0).translate((-12.4, 0, SZ+29))], WAY, not skip); q = d(('throttle valve',)); q.let((-36, 0, 175.2), 2); say('planted: with the valve out steam reaches the standpipe', q.is_((-30.4, 0, 157), 2)); q = d(); q.let((-36, 0, 175.2), 2); v = q.is_((-30.4, 0, 157), 2); trace(q, (-30.4, 0, 157)) if v and WAY else None; f = stand(q, {'steam': 2}, {'standpipe': (-30.4, 0, 157)}); say('with the throttle shut nothing gets into the standpipe', f['steam'] and not v)
PI = math.pi; INNER = 'crown sheet|left inner side sheet|right inner side sheet|door sheet|inner throat sheet|combustion chamber sheet|back tube sheet'.split('|'); OUTER = 'roof sheet|left side sheet|right side sheet|throat sheet|back head sheet|back head liner sheet|safety valve liner sheet|turret liner sheet'.split('|')
STAYS = {'firebox/staybolt': 'both', 'firebox/staybolt, painted head': 'both', 'firebox/crown stay': 'both', 'firebox/expansion crown stay': 'inner', 'firebox/flexible stay body': 'inner'}; PROUD = .1          # an end lower than this is no head: ours, a hammered end is about 1/4 in high
def proud(i, short=0.):
    """how far each end of a stay stands beyond the sheet at its own place, inches: eight lines beside the shank, parallel to its axis, against the faces of the sheets; the least of the eight.
    None: no sheet within 1 1/2 in of that end. short: so much is taken off both ends (planted)"""
    V, _ = S.mesh(i); T = S.T[i]; a = T[:3, 2]/np.linalg.norm(T[:3, 2]); c = T[:3, 3]; q = (V-c)@a; lo, hi = q.min()+short, q.max()-short; rad = np.linalg.norm((V-c)-np.outer(q, a), axis=1); mid = (q > lo+.3*(hi-lo)) & (q < lo+.7*(hi-lo)); shank = rad[mid].max() if mid.any() else np.median(rad)
    u = np.cross(a, (0, 0, 1.) if abs(a[2]) < .9 else (1., 0, 0)); u /= np.linalg.norm(u); w = np.cross(a, u); o = {}
    for side, (tri, t0_, t1_) in SHEETS.items():
        m = (t0_ < np.maximum(c+a*lo, c+a*hi)+1).all(1) & (t1_ > np.minimum(c+a*lo, c+a*hi)-1).all(1); X = tri[m]; ends = []
        for k in range(8):
            e = (u*math.cos(k*PI/4+.2)+w*math.sin(k*PI/4+.2))*(shank+.1); P = c+e; e1, e2 = X[:, 1]-X[:, 0], X[:, 2]-X[:, 0]; h = np.cross(a, e2); d = (e1*h).sum(1); ok = abs(d) > 1e-9; d = np.where(ok, d, 1); s = P-X[:, 0]; g = (s*h).sum(1)/d; z = np.cross(s, e1); v = (z@a)/d; t = (e2*z).sum(1)/d
            ends.append(t[ok & (g >= -1e-6) & (v >= -1e-6) & (g+v <= 1+1e-6)])
        z = np.concatenate(ends) if ends else np.empty(0)
        if not len(z): o[side] = None; continue
        up = abs(np.median(z)-hi) < abs(np.median(z)-lo); f = [((hi-x[abs(x-hi) < 1.5].max()) if up else (x[abs(x-lo) < 1.5].min()-lo)) if len(x) and (abs(x-(hi if up else lo)) < 1.5).any() else None for x in ends]; f = [x for x in f if x is not None]; o[side] = min(f) if f else None
    return o
def stays(tell=True):
    global SHEETS
    print('STAYS: does each end that holds stand proud of its sheet?'); SHEETS = {k: np.concatenate([(lambda V, F: V[F])(*S.mesh(i)).astype(float) for n in l for i in S.by['firebox/'+n]+(S.by['boiler/'+n] if 'boiler/'+n in S.by else [])]) for k, l in (('inner', INNER), ('outer', OUTER+['dome course, upper sheet']))}; SHEETS = {k: (v, v.min(1), v.max(1)) for k, v in SHEETS.items()}; bad = []
    for n, e in STAYS.items():
        R = {}
        for i in S.by[n]:
            for side, v in proud(i).items():
                if side == 'inner' or e == 'both': R.setdefault(side, []).append((v, i))
        for side, l in R.items():
            v = [x for x, _ in l if x is not None]; low = [(x, i) for x, i in l if x is None or x < PROUD]; bad += [(n, side, x, i) for x, i in low]
            say(f'{n}, {side} end of {len(l)}: proud of the sheet by {min(v):.2f} to {max(v):.2f} in, middle {np.median(v):.2f}', not low, f'{len(low)} below {PROUD} in or without a sheet' if low else ''); sys.stdout.flush()
            for x, i in sorted(low, key=lambda q: -9 if q[0] is None else q[0])[:0 if not tell else 6]: print('        ', S.id[i], S.T[i][:3, 3].round(1).tolist(), None if x is None else round(x, 2))
    i = S.by['firebox/staybolt, painted head'][len(S.by['firebox/staybolt, painted head'])//2]; v = proud(i, .6); say('planted: a staybolt cut .6 in shorter at both ends is found', all(x is not None and x < PROUD for x in v.values()), v); return bad
HOLLOW = ('fire tube', 'superheater flue', 'ferrule', 'dry pipe', 'arch tube', 'water gauge plug', 'fire door ring', 'feed pipe', 'steam pipe', 'steam dome', 'whistle elbow stub', 'check', 'gauge cock', 'water glass', 'turret', 'safety valve saddle', 'safety valve seat', 'throttle box', 'throttle pipe', 'injector')          # pieces that may leave the middle of a hole open: they go on as a pipe, or have an opening of their own that is looked at in turn. A washout sleeve or a stay's sleeve is not one: its plug or cap must be met
NOFILL = ('band clamp', 'jacket band', 'draw bolt', 'lagging', 'jacket', 'casing', 'paint on', 'coal', 'clinker', 'cinders', 'brick', 'cab', 'wire', 'ash ', 'grate bar', 'grate frame', 'drop grate', 'grate carrier,', 'grate side')
SHEETS = ('boiler/dome course, upper sheet', 'boiler/second course sheet', 'boiler/third course sheet', 'boiler/front ring', 'boiler/steam dome', 'firebox/throat sheet', 'firebox/roof sheet', 'firebox/left side sheet', 'firebox/right side sheet', 'firebox/back head sheet', 'firebox/front tube sheet', 'firebox/back tube sheet', 'firebox/combustion chamber sheet', 'firebox/crown sheet', 'firebox/left inner side sheet', 'firebox/right inner side sheet', 'firebox/door sheet', 'firebox/inner throat sheet', 'firebox/mud ring')
def walls(V, F):
    "the walls of the holes in a sheet: faces joined over edges flatter than 50 degrees, that look at one another all round. Gives (middle, axis, half length, corners) of each"
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    _, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True); F = inv.ravel()[F]; W = np.zeros((F.max()+1, 3)); W[inv.ravel()] = V; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
    n = np.cross(W[F[:, 1]]-W[F[:, 0]], W[F[:, 2]]-W[F[:, 0]]); A = np.linalg.norm(n, axis=1); n = n/np.maximum(A, 1e-12)[:, None]; e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1); f = np.tile(np.arange(len(F)), 3); o = np.lexsort((e[:, 1], e[:, 0])); e, f = e[o], f[o]
    s = np.where((e[1:] == e[:-1]).all(1))[0]; a, b = f[s], f[s+1]; k = ((n[a]*n[b]).sum(1) > math.cos(math.radians(50))) | (A[a] < 1e-7) | (A[b] < 1e-7); _, L = connected_components(coo_matrix((np.ones(k.sum()), (a[k], b[k])), shape=(len(F),)*2), directed=False)
    o = np.argsort(L, kind='stable'); out = []
    for g in np.split(o, np.cumsum(np.bincount(L))[:-1]):
        if len(g) < 12: continue
        w = A[g]; m = (n[g]*w[:, None]).sum(0)/w.sum()
        if np.linalg.norm(m) > .25: continue          # a face, or a wall that does not go all round
        ev, ax = np.linalg.eigh((n[g]*w[:, None]).T @ n[g]/w.sum())
        if ev[0] > .06 or ev[1] < .15: continue
        ax = ax[:, 0]; P = W[np.unique(F[g])]; c = (P.min(0)+P.max(0))/2; t = (P-c) @ ax; c = c+ax*(t.min()+t.max())/2; r = P-c-np.outer((P-c) @ ax, ax); q = W[F[g]].mean(1)-c; q -= np.outer(q @ ax, ax)
        if ((q*n[g]).sum(1)*w).sum() > 0: continue          # looks outward: the rim of the sheet itself
        if np.linalg.norm(r, axis=1).mean() < 15: out.append((c, ax, np.ptp(t)/2, r))          # wider is the course itself
    return out
def fillers(c, ax, h, r):
    """what stands in one hole. 24 places near the rim, .95 of the way out (a tube is thin) or .85 (a rivet stands a little clear of its hole): a piece must be met there within 1 in of the sheet, or the place lies in its metal; or a seat must bear on the sheet just outside the rim, at 1.12, within .1 in.
    The middle: a piece within 1 in, or, going out from the boiler, a plug or cap of the boiler's own up to 8 in away"""
    far = 1. if np.linalg.norm(r, axis=1).max() < 6 else 12.          # the opening under the dome is closed by the dome's top
    a = np.arctan2(r @ np.cross(ax, [1., .3, .2]), r @ np.cross(ax, np.cross(ax, [1., .3, .2]))); rim = r[np.argsort(a)][np.linspace(0, len(r)-1, 24).astype(int)]; rim = .9995*rim+.031*np.cross(ax, rim); p = c+np.concatenate([.85*rim, .95*rim, 1.12*rim, .02*rim[:1]])          # turned a little, so that no line runs along the edge between two faces and counts both
    out = np.array((0, c[1], c[2]-112.)) if -245 < c[0] < 146 else np.array((c[0]+50., 0, 0)); ax = ax if ax @ out >= 0 else -ax; reach = max(9., h+3.+far); lo, hi = np.minimum(p-ax*reach, p+ax*reach).min(0), np.maximum(p-ax*reach, p+ax*reach).max(0)
    E = np.linalg.svd(ax[None])[2][1:].T; rr = np.abs((p-c) @ E).max(0)+.01
    got = np.zeros(len(p), bool); who = collections.Counter()
    for i in np.where((S.lo < hi).all(1) & (S.hi > lo).all(1))[0]:
        nm = S.id[i].split('#')[0]
        if nm in SHEETS and nm != 'boiler/steam dome' or any(k in nm for k in NOFILL) and not nm.endswith((' stud', ' bolt', ' rivet')): continue
        V, F = S.mesh(i); Q = (V-c) @ E; q0, q1 = Q[F].min(1), Q[F].max(1); T = V[F[((q0 < rr) & (q1 > -rr)).all(1)]]          # every face the lines can meet, however far along them, or the count of crossings would lie
        if not len(T): continue
        e1, e2 = T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]; hh = np.cross(ax, e2); D = (e1*hh).sum(1); ok = abs(D) > 1e-12; D = np.where(ok, D, 1.); s = p[:, None]-T[None, :, 0]; u = (s*hh).sum(2)/D; q = np.cross(s, e1); v = (q @ ax)/D; t = (e2*q).sum(2)/D; on = ok & (u >= -1e-9) & (v >= -1e-9) & (u+v <= 1+1e-9)
        lim = np.full(len(p), h+far); lim[48:72] = h+.1; m = (on & (abs(t) < lim[:, None])).any(1); m |= (on & (t > 0)).any(1) & (on & (t < 0)).any(1) & ((on & (t > 0)).sum(1) % 2 == 1)          # met near the sheet, or standing in the metal of a long shank
        if nm.split('/')[0] in ('boiler', 'firebox', 'backhead'): m[72] |= (on[72] & (t[72] > 0) & (t[72] < h+8.)).any()
        if m.any(): got |= m; who[nm.split('/')[1]] += int(m.sum())
    return who, int((~(got[:24] | got[24:48] | got[48:72])).sum()), bool(got[72])
def holes():
    "every hole through a pressure sheet has a piece in it that covers its rim all round; the middle may stay open only where the piece is a pipe or a tube. A list, and a planted hole"
    global S; print('HOLES IN THE PRESSURE SHEETS and what stands in them'); S0 = S; S = pick.Pieces(None, kit.RAW if '--raw' in sys.argv else None)          # plugs and valves of every section
    sk = collections.Counter(S.id[i].split('#')[0] for i in range(len(S.id)) for nm in [S.id[i].split('#')[0]] if any(k in nm for k in NOFILL) and not nm.endswith((' stud', ' bolt', ' rivet')))
    print(f'   never taken as the filling of a hole, by name: {sum(sk.values())} pieces of {len(sk)} kinds: '+', '.join(f'{k} {n}' for k, n in sk.most_common()))
    def look(nm, i, V, F, tell=True):
        bad = []; tab = {}
        for c, ax, h, r in walls(V, F):
            d = 2*np.linalg.norm(r, axis=1).mean(); who, bare, mid = fillers(c, ax, h, r); hollow = [w for w in who if any(k in w for k in HOLLOW)]
            if bare or not (mid or hollow): bad.append((d, c, bare, mid, list(who)))
            k = (round(d*8)/8, ', '.join(sorted(w for w, n in who.most_common(3)))); tab[k] = tab.get(k, 0)+1
        if tell:
            for (d, w), n in sorted(tab.items(), key=lambda q: (-q[0][0], q[0][1])): print(f'   {nm}: {n} of about {d:g} in: {w or "NOTHING"}')
        return bad, sum(tab.values())
    i = S.by['boiler/second course sheet'][0]; g = solid(i)-cyl(3.7, 6, c=0, n=24).rotate((-23.4, 0, 0)).translate((21, 43*math.sin(math.radians(23.4)), float(119.8+43*math.cos(math.radians(23.4))))); b, n = look('planted', i, *raw(g), False); b0, _ = look('drawn', i, *S.mesh(i), False)
    say('planted: a hole of 3.7 in through the second course is reported', len(b) == len(b0)+1 and any(abs(q[0]-3.7) < .1 and abs(q[1][0]-21) < .1 and q[2] >= 20 and not q[3] for q in b)); tot = 0; W = []
    for nm in SHEETS:
        for i in S.by.get(nm, ()): b, n = look(nm.split('/')[1], i, *S.mesh(i)); W += [(nm, *q) for q in b]; tot += n
    for nm, d, c, bare, mid, who in W[:60]: print(f'      {nm}: hole of {d:.2f} in at {c.round(1).tolist()}: {bare} of 24 places at the rim bare, middle {"covered" if mid else "open"}: {", ".join(who) or "NOTHING IN IT"}')
    say(f'each of {tot} holes has a piece in it that covers its rim', not W and tot > 0); S = S0
FAST = ('rivet', 'stud', 'bolt', 'screw', 'staybolt', ' pin', 'plug', 'dowel', ' stay'); NOTFAST = (' nut', 'washer', 'hole', 'painted head', 'lock', 'sleeve', 'cap', 'clamp', 'ring', 'boss', 'valve body', 'sleeve body', 'cock body', 'crowfoot', 'bracket', 'casing', 'stay to running board', 'smokebox stay', 'wall clip', 'turnbuckle', 'foot', 'rod', 'head cover', 'cotter', 'key', 'plate', 'strap', 'ear', 'anchor', 'bushing', 'bush', 'brass', 'collar', 'keeper', 'wire', 'crossed pins', 'escutcheon', 'tube', 'slotted', 'of the hinge pin', 'distance tube on the hanger pin', 'bent up to the screw')          # by the last words of the name
MEANT = {('drivers/pin through bolt', 'drivers/side rod crank pin'): 'the bolt goes through the bored pin', ('rods/knuckle pin', 'rods/knuckle taper pin'): 'the taper pin holds the pin', ('brakes/hanger pin split pin', 'brakes/rear hanger pin'): 'two of the split pins go through the outer ends of the rear pins; meant, says their builder'}          # one is made to stand in the other; besides these every pair whose one name begins with the other: pin and pin split pin, pin oil plug, pin cap screw
def shank(V, F):
    "a fastener as it was before anything was cut from it: its axis, and the greatest reach from the axis at stations at most .8 in apart. A piece that lost its side to another still has its other side"
    c = V.mean(0); best = None
    for u in (*np.eye(3), np.linalg.svd(V-c, full_matrices=False)[2][0]):
        E = np.linalg.svd(u[None])[2][1:]; q = V @ E.T; w = np.ptp(q, 0); s = abs(w[0]-w[1])/w.max()+.3*w.max()/np.ptp(V @ u)
        if best is None or s < best[0]-1e-6: best = (s, u, E, (q.min(0)+q.max(0))/2)
    _, u, E, m = best; t = V @ u; N = max(24, int(np.ptp(t)/.8)+1); T = np.linspace(t.min()+.01, t.max()-.01, N); W = V[F]; h = W @ u; q = (W @ E.T)-m; r = np.zeros(N)
    for x, y in ((0, 1), (1, 2), (2, 0)):
        a, b = h[:, x, None], h[:, y, None]; ok = (a <= T) != (b <= T); f = np.where(ok, (T-a)/np.where(ok, b-a, 1), 0)[..., None]; P = q[:, x, None]+f*(q[:, y, None]-q[:, x, None]); r = np.maximum(r, np.where(ok, np.linalg.norm(P, axis=2), 0).max(0))
    return m @ E, u, T, r
def shanks():
    "no rivet, stud, bolt, screw or stay stands in the metal of another. Measured on the uncut shapes, because a cut that lets one give way to the other hides the fault from the test of overlaps"
    from scipy.spatial import cKDTree
    global S; print('FASTENERS THAT RUN INTO ONE ANOTHER, on their shapes before any cut'); S0 = S; S = pick.Pieces(None, kit.RAW if '--raw' in sys.argv else None); nm = [q.split('#')[0].split('/')[1].replace(', painted', '') for q in S.id]
    I = [i for i, n in enumerate(nm) if any(k in n for k in FAST) and not any(n.endswith(k.strip()) for k in NOTFAST)]; sk = collections.Counter(S.id[i].split('#')[0] for i, n in enumerate(nm) if any(k in n for k in FAST) and any(n.endswith(k.strip()) for k in NOTFAST))
    Q = {}; bad = 0; memo = {}
    for i in I:
        k = S.src[i][0]; A = S.T[i]
        if k not in memo:
            try: memo[k] = shank(S.P[k]['V'].astype(float), S.P[k]['F'])
            except Exception: memo[k] = None
        if memo[k] is None: bad += 1; continue
        b, u, T, r = memo[k]; Q[i] = (A[:3, :3] @ b+A[:3, 3], A[:3, :3] @ u, T, r)
    print(f'   looked at {len(Q)} fasteners; {bad} could not be read; skipped by name {sum(sk.values())} pieces of {len(sk)} kinds: '+', '.join(f'{k} {n}' for k, n in sk.most_common()))
    def hits(Q):
        ids = list(Q); P, w, rr = [], [], []
        for n, i in enumerate(ids): b, u, T, r = Q[i]; P.append(b+T[:, None]*u); w += [n]*len(T); rr += list(r)
        P = np.concatenate(P); w = np.array(w); rr = np.array(rr); stp = np.array([Q[i][2][1]-Q[i][2][0] for i in ids])[w]; o = {}
        U = np.array([Q[i][1] for i in ids]); H = cKDTree(P).query_pairs(2.2, output_type='ndarray'); H = H[w[H[:, 0]] != w[H[:, 1]]]
        for h in np.array_split(H, max(1, len(H)//2000000)):
            a, b = h.T; ua, ub = U[w[a]], U[w[b]]; d = P[b]-P[a]; k = np.linalg.norm(d, axis=1)-np.hypot(stp[a], stp[b])/2 < rr[a]+rr[b]; a, b, ua, ub, d = a[k], b[k], ua[k], ub[k], d[k]          # a sum of both radii is the farthest that can matter
            x = np.cross(ua, ub); s = np.linalg.norm(x, axis=1); par = s < .02; da, db = (d*ua).sum(1), (d*ub).sum(1); c = (ua*ub).sum(1); n = np.maximum(1-c*c, 1e-9)
            p_, q_ = (da-c*db)/n, (c*da-db)/n; D = np.where(par, np.linalg.norm(d-da[:, None]*ua, axis=1), abs((d*x).sum(1))/np.maximum(s, 1e-9)); ok = np.where(par, abs(da) <= np.maximum(stp[a], stp[b])/2, (abs(p_) <= stp[a]/2+1e-9) & (abs(q_) <= stp[b]/2+1e-9)); into = rr[a]+rr[b]-D; ok &= into > .004
            for m, l, v in zip(w[a[ok]], w[b[ok]], into[ok]): k = (min(ids[m], ids[l]), max(ids[m], ids[l])); o[k] = max(o.get(k, 0), v)
        return o
    R = S.by['firebox/mud ring rivet'][20]; b, u, T, r = Q[R]; e = np.linalg.svd(u[None])[2][1]; got = hits({R: Q[R], -1: (b+.5*e, u, T, np.full(24, .375))}); far = hits({R: Q[R], -1: (b+1.2*e, u, T, np.full(24, .375))})
    say('planted: a 3/4 in stud .5 in beside the axis of a mud ring rivet is found, one 1.2 in away is not', len(got) == 1 and not far)
    o = hits(Q); K = collections.defaultdict(list)
    for (a, c), v in o.items(): K[tuple(sorted((S.id[a].split('#')[0], S.id[c].split('#')[0])))].append((v, a, c))
    ok = {k: l for k, l in K.items() if k in MEANT or k[0] != k[1] and (k[1].startswith(k[0]+' ') or k[0].startswith(k[1]+' '))}; K = {k: l for k, l in K.items() if k not in ok}; print(f'   one made to stand in the other, let pass: {sum(map(len, ok.values()))} pairs of {len(ok)} kinds: '+'; '.join(f'{a} | {b} {len(l)}' for (a, b), l in ok.items()))
    for (a, c), l in sorted(K.items(), key=lambda q: -max(q[1])[0]): v, i, j = max(l); print(f'      {a} | {c}: {len(l)} pairs, up to {v:.3f} in into one another, {S.id[i]} and {S.id[j]} near {S.mid[i].round(1).tolist()}')
    say(f'no fastener of {len(Q)} runs into another', not K); S = S0
ALL = dict(planted=faults, holes=holes, shanks=shanks, declared=declared, stays=stays, firebox=firebox, tubes=tubes, smokebox=smokebox, dome=dome, elements=elements, throttle=shut_throttle, washout=washout, joints_of_elements=joints_of_elements, header=header, netting=netting, hip=hip, inside=inside)
if __name__ == '__main__':
    A0 = A = sys.argv[1:]; WAY = '--way' in A; SLITS = '--slits' in A; STEP = float(A[A.index('--step')+1]) if '--step' in A else 1.; A = [a for a in A if a in ALL]; S = pick.Pieces([s for s in SUBS], kit.RAW if '--raw' in A0 else None); t0 = time.time()
    for a in A or ALL: BY = ''; ALL[a](); sys.stdout.flush()
    if SHUT: print('SLITS TAKEN AS SHUT, declared tight joints, none over .02 in')
    for (a, b), (w, k, n) in sorted(SHUT.items(), key=lambda q: -q[1][0]): print(f'   {a} | {b} : {w:.3f} in, {k}, {len(n)} places')
    print(('ALL OPEN AND KEPT APART' if not BAD else f'{len(BAD)} FALSE')+f'; {sum(len(q[2]) for q in SHUT.values())} joints of {len(SHUT)} kinds taken as shut by declaration, not proven; cubes of the tight test at {STEP:g} times their size; {time.time()-t0:.0f} s'); sys.exit(bool(BAD))
