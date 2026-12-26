#!/usr/bin/env python
"""Steam and exhaust passages of the two cylinder castings, tested on the solids of dense/raw/cylinders.npz.
    . ~/shop/env.sh; python slot.py geo python passages.py            exact test, both sides, planted leaks, ports, clearance volume (about a minute)
    python slot.py geo python passages.py flood .1 right|left|planted  grid test of one side with the valve in three places, or of a planted hole. Run them apart. The box begins at z 43: valve, ports and passages; the walls lower down are the exact test's work
    python passages.py FOLDER ...                                     the same on FOLDER/cylinders.npz
Nothing here has been built in metal.
Exact test, no grid. A block round the cylinder, less every fixed solid of that side, less plugs, falls apart into separate spaces: each passage must be one of them, and none may be joined to another or to the open air. Plugs stand for the parts that seal by running fit: the valve (a bar 12 in thick in its bushing), the piston, the rod boxes, the seats of the relief valves and cocks. The least metal between any two spaces is then measured from skin to skin. The left side is tested by itself, on its own solids. Then a leak is planted in each kind of wall, a drilled hole 1/32 in across, and the test must find it.
Grid test. All solids, valve too; gaps up to .2 in are closed, so that running clearances do not count. It shows which port opens to steam or exhaust with the valve central, 3 in ahead and 3 in back. A hole .3 in across, on the middle of a grid cell, is planted and must be found; one that lies between cells is sure to show only from .4 in up. Smaller leaks are the exact test's work: it finds 1/32 in."""
import os, sys, json, math, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pick, kit, manifold3d as m3
M = m3.Manifold; ADD = m3.OpType.Add; un = lambda l: M.batch_boolean(list(l), ADD)
import layout as LAY
X0, YC, ZC = 184., -LAY.J['layout_K4s']['cyl_y']['v'], 41.; YV, ZV = YC - LAY.J['layout_K4s']['valve_outboard']['v'], 67.
LO, HI = np.array([153., -65.5, 20.]), np.array([216., 1.5, 82.])
SKIP = ('jacket', 'lagging', 'casing', 'cap ', 'front cover cap', 'escutcheon', 'drain', 'oil pipe', 'check valve', 'cock ', 'cylinder cock', 'guard', 'rigging', 'band', 'tail rod', 'swab', 'deck ferrule', 'gasket', 'cover rim')
def cx(r, s0, s1, y=YC, z=ZC, n=128): return M.cylinder(s1 - s0, r, r, n).rotate((0, 90, 0)).translate((X0 + s0, y, z))
def rod(p, q, d, n=24): "bar from p to q"; p, q = np.array(p, float), np.array(q, float); T = kit.face(*p, (q - p) / np.linalg.norm(q - p)); return M.cylinder(np.linalg.norm(q - p), d / 2, d / 2, n).transform(T[:3])
class Side:
    def __init__(s, folder, right=True):
        import tempfile; t = tempfile.mkdtemp(); os.symlink(os.path.abspath(os.path.join(folder, 'cylinders.npz')), t + '/cylinders.npz'); S = s.S = pick.Pieces(None, t); s.right = right; lo, hi = LO.copy(), HI.copy(); s.name = 'right' if right else 'left'
        if not right: lo[1], hi[1] = -HI[1], -LO[1]
        s.ix = [i for i in range(len(S.id)) if (S.lo[i] < hi).all() and (S.hi[i] > lo).all()]
    def nm(s, i): return s.S.id[i].split('/')[1].split('#')[0]
    def solid(s, i):
        "a piece as it stands, the left side turned over so that both are read in the right side's places"
        V, F = s.S.mesh(i); V = V.astype(np.float32)
        if not s.right: V = V * np.float32((1, -1, 1)); F = F[:, ::-1]
        return M(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
    def fixed(s): return [i for i in s.ix if s.S.node[i] == '' and not any(k in s.nm(i) for k in SKIP) and s.S.mat[i] != 'lagging']
    def node(s, n): return [i for i in s.ix if s.S.node[i] == n + ('_R' if s.right else '_L')]
STEAM = M.cylinder(3, 7.3, 7.3, 64).translate((X0, YV, 79.35)); EXH = M.cylinder(3, 10., 10., 64).translate((X0, 0, 78.35))
nI = np.array((0, -.78, .62)) / math.hypot(.78, .62); nO = np.array((0, .42, .9)) / math.hypot(.42, .9); nD = np.array((0, -.342, -.94)) / math.hypot(.342, .94)
SMALL = [(np.array((X0 + g * 14.6, YV - 8.53, 73.78)) - 1.75 * nI, np.array((X0 + g * 14.6, YV - 8.53, 73.78)) + nI, 1.54) for g in (1, -1)] + [(np.array((X0 + g * 20.2, YV, ZV)) + 7.6 * nD, np.array((X0 + g * 20.2, YV, ZV)) + 9.2 * nD, .86) for g in (1, -1)] + [(np.array((X0 + 7, YC, ZC)) + 14.4 * nO, np.array((X0 + 7, YC, ZC)) + 17 * nO, .76), ((X0 - 5.5, YC + 1.5, 76.8), (X0 - 5.5, YC + 1.5, 77.2), .5), ((X0, YV - 8.85, ZV), (X0, -60.5, ZV), 8.6)]          # indicator plugs, chest drains, oil holes of cylinder and chest, vacuum relief valve
def plugs(piston=None):
    r = math.radians(68); ry, rz = YC - 10.3 * math.cos(r), ZC - 10.3 * math.sin(r)
    o = [STEAM, EXH, cx(6.05, -30, 30, YV, ZV)] + [cx(6.64, *sorted((g * a, g * b)), YV, ZV) - cx(6.61, *sorted((g * a, g * b)), YV, ZV) for g in (1, -1) for a, b in ((7, 9), (11, 12.7), (16, 18.8), (22, 22.7))] + [cx(14.27, a, b) - cx(14.2, a, b) for a, b in ((-14.8, 14.8), (17.9, 20), (-20, -17.9))] + [cx(14.6, a, b) - cx(13.6, a, b) for a, b in ((19.85, 20.02), (-20.02, -19.85))] + [rod(p, q, d) for p, q, d in SMALL] + [ cx(3.6, -26, -14.6), cx(2.85, 22.5, 31), cx(1.02, -24, -18.5, ry, rz, 32), cx(1.02, 18.5, 28, ry, rz, 32)] + [M.cylinder(3, .6, .6, 24).translate((X0 + g * 16.6, YC, 22.6)) for g in (1, -1)]
    return o + ([cx(13.51, piston - 1.0, piston + 1.0)] if piston is not None else [])
SEED = {'live steam': (184, YV, 77.5), 'exhaust': (184, -2, 70), 'front end': (X0 + 16.4, YC - 9.2, ZC - 9.2), 'back end': (X0 - 16.4, YC - 9.2, ZC + 9.2), 'open air': (154, -64, 21), 'hollow of the saddle': (184, -15, 67)}
def spaces(st, piston=0., extra=()):
    "the separate spaces round a fixed solid; name them by a point inside"
    B = M.cube(tuple(HI - LO)).translate(tuple(LO)) - (st + un(plugs(piston))); B = un([B, *extra]) if extra else B
    P = [p for p in B.decompose() if p.volume() > .5]; dot = M.sphere(.05, 8); N = {}
    for k, c in SEED.items(): N[k] = next((i for i, p in enumerate(P) if (p ^ dot.translate(c)).volume() > 1e-6), None)
    return P, N
def report(N): g = {}; [g.setdefault(i, []).append(k) for k, i in N.items()]; return g
WANT = ('live steam', 'exhaust', 'front end', 'back end')
def tight(N): "True when each passage is a space by itself"; v = [N[k] for k in WANT]; return None not in v and len(set(v)) == len(v) and all(N[k] not in v for k in ('open air', 'hollow of the saddle') if N[k] is not None)
def exact(s, say=print):
    st = un([s.solid(i) for i in s.fixed()]); P, N = spaces(st); ok = tight(N); say(f'{s.name} side: ' + '; '.join(' + '.join(v) + (f' {P[i].volume():.0f} cu in' if i is not None else ' NOT FOUND') for i, v in report(N).items())); wall = {}
    K = [k for k in SEED if N[k] is not None]
    for a in range(len(K)):
        for b in range(a + 1, len(K)):
            if K[a] in WANT and N[K[a]] != N[K[b]]:
                d = P[N[K[a]]].min_gap(P[N[K[b]]], 3.)
                if d < 2.99: wall[f'{K[a]} | {K[b]}'] = round(d, 3)
    say('  least metal between them, in: ' + '; '.join(f'{k} {v}' for k, v in sorted(wall.items(), key=lambda q: q[1]))); return ok, st, P, N, wall
PLANT = {'port wall to the open air': ((199.65, -57.5, 57.05), (199.65, -64, 57.05)), 'port to exhaust': ((199.0, -41, 61.5), (201.0, -36, 64.5)), 'live steam to the hollow below the chest': ((184, YV, 60.5), (184, YV, 56.6)), 'exhaust to the open air': ((203, -45, 66), (203, -45, 78)), 'live steam to the open air, beside the chest oil plug': ((184 - 6, YV, 72), (184 - 6, YV, 78)), 'cover, front end to the open air': ((197.5, YC, 50), (212, YC, 50))}
def plant(s, st, say=print):
    ok = True
    for k, (p, q) in PLANT.items(): _, N = spaces(st - rod(p, q, 1 / 32, 8)); f = not tight(N); ok &= f; say(f"  planted: {k}, 1/32 in hole: {'found' if f else 'NOT FOUND'}")
    return ok
def ports(s, say=print):
    "area of each port along its way, on the solids"
    I = [i for i in s.ix if s.nm(i) in ('cylinder bushing', 'valve chest bushing', 'half-saddle cylinder casting') and (s.S.lo[i][1] < 0 if s.right else s.S.hi[i][1] > 0)]; o = {}
    cb = un([s.solid(i) for i in I if s.nm(i) == 'cylinder bushing']); vb = un([s.solid(i) for i in I if s.nm(i) == 'valve chest bushing']); cst = un([s.solid(i) for i in I if 'casting' in s.nm(i)])
    for g, e in ((1, 'front'), (-1, 'back')):
        a, b = sorted((g * 14.9, g * 17.6)); ring = cx(13.95, a, b) - cx(13.85, a, b); o[e + ' slots of the cylinder bushing'] = (ring - cb).volume() / .1
        c, d = sorted((g * 12.2, g * 16.4)); ring = cx(6.35, c, d, YV, ZV) - cx(6.25, c, d, YV, ZV); o[e + ' slots of the valve bushing'] = (ring - vb).volume() / .1
        w = M.cube((abs(b - a) + 4, 26, .1)).translate((X0 + min(g * 11.9, g * 18.6), -60, 57.)); q = [p for p in (w - cst).decompose()]; dot = M.sphere(.04, 8); sel = [p for p in q if any((p ^ dot.translate((X0 + g * 15.6, y, 57.05))).volume() > 0 for y in (-39.5, -45, -47, -54, -56))]; o[e + ' neck, level cut at z 57'] = sum(p.volume() for p in sel) / .1
    o = {k: round(v, 1) for k, v in o.items()}; say('  port areas, sq in: ' + '; '.join(f'{k} {v}' for k, v in o.items())); return o
def clearance(s, st, say=print):
    "space between piston and valve at each dead centre"
    pi = [i for i in s.node('piston')]; hd = next(i for i in pi if s.nm(i) == 'piston head'); r = s.solid(hd); q = r - cx(12.9, -60, 60); b = q.bounding_box(); mid = (b[0] + b[3]) / 2 - X0; A = math.pi * 13.5 ** 2; swept = A * 28; o = {}
    al = un([s.solid(i) for i in pi])
    for g, e in ((1, 'front'), (-1, 'back')):
        P, N = spaces(st + al.translate((g * 14 - mid, 0, 0)), piston=g * 14.); v = P[N[e + ' end']].volume() if N[e + ' end'] is not None else 0.; o[e] = dict(cu_in=round(v, 1), percent=round(100 * v / swept, 2)); say(f'  clearance volume, {e} end: {v:.0f} cu in, {100 * v / swept:.2f} % of {swept:.0f} swept (bore 27, stroke 28, rod not taken off)')
    say('  to compare: 8.3 % inferred for the K4s, 7.7 % measured on the L1s. Not tuned to either.'); return o
# ------------------------------------------------------------------ grid
def flood(s, h=.1, valve=(0., 3., -3.), hole=None, say=print):
    from scipy import ndimage as nd; t = time.time(); lo = np.array([159.4, -63.2, 43.]); hi = np.array([208.6, 1., 81.6]); SD = dict(steam=(184, YV, 77), exhaust=(184, -2, 70), **{'front port': (200.4, -46.5, 57), 'back port': (167.6, -46.5, 57), 'front end': (X0 + 16.4, YC + 10, ZC + 8.3), 'back end': (X0 - 16.4, YC + 2, ZC + 12.8), 'open air': (161, -62.8, 80), 'hollow of the saddle': (184, -15, 67), 'hollow below the chest': (184, -35, 65)})
    I = [i for i in s.ix if s.S.mat[i] != 'lagging' and not s.S.node[i].startswith('valve')]; V = un([s.solid(i) for i in s.node('valve')]); b = V.bounding_box(); st = un([s.solid(i) for i in I] + [STEAM, EXH]); st = st - hole if hole else st
    rg = [s.solid(i).bounding_box() for i in s.node('valve') if s.nm(i) == 'valve packing ring']; mid = (min(q[0] for q in rg) + max(q[3] for q in rg)) / 2; G0 = voxels(st, lo, hi, h); at = lambda p: tuple(((np.array(p) - lo) / h).astype(int)); n = max(1, int(round(.1 / h))); res = {}
    for sv in valve:
        G = G0 | voxels(V.translate((X0 + sv - mid, 0, 0)), lo, hi, h); D = np.pad(G, 1)
        for _ in range(n): D = dil(D)
        D = ~D
        for _ in range(n): D = dil(D)
        G |= (~D)[1:-1, 1:-1, 1:-1]; L, _ = nd.label(~G); sz = np.bincount(L.ravel()); g = {}
        for k, p in SD.items(): g.setdefault(int(L[at(p)]), []).append(k)
        res[sv] = sorted(sorted(v) for v in g.values()); say(f'{s.name} side, grid {h}, valve {sv:+.0f} in: ' + '; '.join(' + '.join(v) + (f' {sz[k] * h ** 3:.0f} cu in' if k else ' IN METAL') for k, v in g.items()) + f'   {time.time() - t:.0f} s')
    return res
def dil(G):
    for a in range(3): G = np.moveaxis(G, a, 0); H = G.copy(); H[1:] |= G[:-1]; H[:-1] |= G[1:]; G = np.moveaxis(H, 0, a)
    return G
def voxels(U, lo, hi, h):
    "True where the middle of a grid cell lies in the solid: even-odd crossings of the outline, row by row"
    n = np.round((hi - lo) / h).astype(int); R = U.transform([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]]); G = np.zeros(n, bool); b = U.bounding_box()
    for i in range(n[0]):
        x = lo[0] + (i + .5) * h
        if not b[0] < x < b[3]: continue
        C = np.zeros((n[1], n[2] + 1), np.int32); E = [np.hstack([np.asarray(p), np.roll(np.asarray(p), -1, 0)]) for p in R.slice(x).to_polygons()]
        if not E: continue
        E = np.vstack(E); f = E[:, 0] > E[:, 2]; E[f] = E[f][:, [2, 3, 0, 1]]; a = np.clip(np.ceil((E[:, 0] - lo[1]) / h - .5), 0, None).astype(int); z = np.clip(np.ceil((E[:, 2] - lo[1]) / h - .5), None, n[1]).astype(int); m = np.maximum(z - a, 0); k = np.repeat(np.arange(len(E)), m); r = np.arange(m.sum()) - np.repeat(np.cumsum(m) - m, m) + a[k]
        v = E[k, 1] + (E[k, 3] - E[k, 1]) * (lo[1] + (r + .5) * h - E[k, 0]) / (E[k, 2] - E[k, 0]); j = np.clip(np.ceil((v - lo[2]) / h - .5), 0, n[2]).astype(int); np.add.at(C, (r, j), 1); G[i] = (np.cumsum(C, 1)[:, :-1] % 2).astype(bool)
    return G
O_ = ['hollow below the chest', 'open air']
GOOD = lambda r, W: all(any(set(a) == set(b) for b in r) for a in W)
# ------------------------------------------------------------------ rod packing
def worn_rod(tail=False):
    "how far the piston rod stands out of line at the back gland (tail: at the front one, held by piston and shoe), crosshead worn to the federal limit of 1916 and pushed the worst way: least favourable of a whole turn"
    import gearcheck as G, itertools; r = 0.
    for _, ps in G.poses(12, -.377):
        for y, z, x in itertools.product((-1, 0, 1), repeat=3):
            A, B = (np.asarray(v['piston_R']) for v in (ps, G.push(ps, (0, 0, y, z, x), tail=tail))); D = B @ np.linalg.inv(A); q = D @ np.array([X0 + (30. if tail else -22.3), YC, ZC, 1.]); r = max(r, math.hypot(q[1] - YC, q[2] - ZC))
    return r
def lap(p, q, x):
    "width of the closed ring on which faces of p and q lie upon each other at the plane x, the piece p just behind it and q just ahead. 0: no closed ring, steam finds a way across"
    cut = lambda m, u: m.transform([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]]).slice(u); A = cut(p, x[0]) ^ cut(q, x[1]); axis = m3.CrossSection.circle(.05, 12).translate((YC, ZC))
    def closed(w):
        S = A.offset(-w / 2, m3.JoinType.Round) if w else A; full = m3.CrossSection.square((40, 40), True).translate((YC, ZC)) - S
        return not S.is_empty() and next(c for c in full.decompose() if not (c ^ axis).is_empty()).area() < 100
    if not closed(0.): return 0.
    lo, hi = 0., 3.
    for _ in range(14): mid = (lo + hi) / 2; lo, hi = (mid, hi) if closed(mid) else (lo, mid)
    return lo
def packing(s, off, say=print, spoil=None, front=False):
    "back rod box, or the front one of the tail rod: the rod, its three rings, their cup and the ball joint ring stand `off` out of line, up, down and to both sides; gland, follower and cover stay. Do the faces still close, and does nothing strike?"
    one = lambda n, k=0: s.solid(sorted((i for i in s.ix if s.nm(i) == n and (s.S.lo[i][0] > X0 if front else s.S.hi[i][0] < X0)), key=lambda i: s.S.lo[i][0])[k]); R_ = 1.75 if front else 2.25; cup, ring, gland, cover = one('vibrating cup'), one('ball joint ring'), one('tail rod gland' if front else 'piston rod gland'), one('front cylinder cover' if front else 'back cylinder cover'); rings = [one('packing ring', k) for k in range(3)]
    if spoil == 'gland bored out': gland = gland - (cx(2.6, 29, 31) if front else cx(3.4, -23, -22))
    if spoil == 'scratch across the ring': ring = ring - (M.cube((.05, 1.6, 1 / 32)).translate((X0 + 29.6, YC + 1.5, ZC - 1 / 64)) if front else M.cube((.05, 1., 1 / 32)).translate((X0 - 22.19, YC + 2.4, ZC - 1 / 64)))
    box = lambda m: np.array(m.bounding_box()); xr, xg = box(ring), box(gland)[0 if front else 3]; seat = [(xg + .003, xr[3] - .003), (box(cup)[3] - .003, xr[0] + .003)] if front else [(xg - .003, xr[0] + .003), (box(cup)[0] + .003, xr[3] - .003)]; ok = True; o = {}
    for w, d in (('up', (0, 0, 1)), ('down', (0, 0, -1)), ('in', (0, 1, 0)), ('out', (0, -1, 0))):
        v = tuple(off * k for k in d); R, C = ring.translate(v), cup.translate(v); a, b = (lap(R, gland, (seat[0][1], seat[0][0])), lap(C, R, seat[1])) if front else (lap(gland, R, seat[0]), lap(R, C, (seat[1][1], seat[1][0]))); room = min(C.min_gap(cover, 1.), R.min_gap(cover, 1.), *[q.translate(v).min_gap(gland, 1.) for q in rings]); rod_ = (cx(R_, 22, 31.5) if front else cx(R_, -24, -15)).translate(v); free = rod_.min_gap(gland, 1.); hole = rod_.min_gap(cover, 1.)
        o[w] = dict(ring_on_gland=round(a, 3), cup_on_ring=round(b, 3), room_in_box=round(room, 3), rod_to_gland=round(free, 3), rod_to_cover=round(hole, 3)); ok &= a >= .1 and b >= .1 and min(room, free, hole) > 0
    q = {k: min(v[k] for v in o.values()) for k in o['up']}; say(f'  {"front" if front else "back"} packing, {off:.3f} in out of line: ' + ', '.join(f'{k.replace("_", " ")} {v}' for k, v in q.items()) + (': closed and free' if ok else ': NOT CLOSED OR NOT FREE')); return ok, q
def chest_ends(s, st, say=print):
    "the two ends of the valve chest, which the bar in plugs() hides: the bar only between the rings, the spindle and its packing as they stand. Exhaust must not reach the open air along the spindle or past the heads. Soft packing is taken as squeezed tight, 1/50 in larger than drawn all round"
    pk = [s.solid(i).bounding_box() for i in s.ix if s.nm(i).endswith('valve stem packing')]; base = [q for q in plugs() if not (abs(q.bounding_box()[0] - X0 + 30) < .1 and abs(q.bounding_box()[3] - X0 - 30) < .1)] + [cx(6.05, -15., 15., YV, ZV), cx(1.025, -34, 34, YV, ZV)]; seals = [cx(1.72, b[0] - X0, b[3] - X0, YV, ZV) for b in pk]
    def go(fill, hole=None):
        w = st + un(base + fill); w = w - hole if hole is not None else w; B = M.cube(tuple(HI - LO)).translate(tuple(LO)) - w; P = [p for p in B.decompose() if p.volume() > .5]; dot = M.sphere(.05, 8); at = lambda c: next((i for i, p in enumerate(P) if (p ^ dot.translate(c)).volume() > 1e-6), None)
        n = {k: at(c) for k, c in dict(exhaust=SEED['exhaust'], back=(X0 - 20.5, YV, ZV + 4), front=(X0 + 20.5, YV, ZV + 4), air=SEED['open air'], steam=SEED['live steam']).items()}; return n, n['exhaust'] is not None and n['exhaust'] == n['back'] == n['front'] and n['exhaust'] not in (n['air'], n['steam'])
    n, ok = go(seals); f = [not go(seals, rod((X0 + g * 21, YV, ZV + 1.5), (X0 + g * 29, YV, ZV + 1.5), 1 / 32, 8))[1] for g in (1, -1)]; g = not go([])[1]
    say(f'  ends of the valve chest, {len(pk)} packing rings: exhaust kept from the open air: {"yes" if ok else "NO " + str(n)}; planted: 1/32 in hole along the spindle, front {"found" if f[0] else "NOT FOUND"}, back {"found" if f[1] else "NOT FOUND"}; packing left out: {"found" if g else "NOT FOUND"}'); return ok and all(f) and g and len(pk) == 4
def main():
    a = sys.argv[1:]; d = a.pop(0) if a and os.path.isdir(a[0]) else kit.RAW; bad = 0; out = {}
    if a and a[0] == 'flood':
        h = float(a[1]) if len(a) > 1 else .1; W = {0.: [['steam'], ['exhaust', 'front port', 'back port', 'front end', 'back end']], 3.: [['steam', 'front port', 'front end'], ['exhaust', 'back port', 'back end']], -3.: [['steam', 'back port', 'back end'], ['exhaust', 'front port', 'front end']]}
        part = a[2] if len(a) > 2 else 'all'
        for R in [q for q, n in ((True, 'right'), (False, 'left')) if part in (n, 'all')]:
            s = Side(d, R); r = flood(s, h)
            for k, w in W.items(): ok = GOOD(r[k], w); bad += not ok; print('  ', 'right' if ok else 'WRONG', f'at {k:+.0f}')
        if part in ('all', 'planted'): r = flood(Side(d), h, (3.,), rod(*PLANT['port wall to the open air'], .3)); f = not GOOD(r[3.], W[3.]); bad += not f; print('  planted hole .3 in across in the port wall:', 'found' if f else 'NOT FOUND')
    else:
        for R in (True, False):
            s = Side(d, R); ok, st, P, N, wall = exact(s); bad += not ok; print('  each passage a space by itself:', 'yes' if ok else 'NO'); pl = plant(s, st) if ok else False; bad += not pl; out[s.name] = dict(tight=ok, leaks_found=pl, least_wall=wall, ports=ports(s), clearance=clearance(s, st))
            ce = chest_ends(s, st); bad += not ce; out[s.name]['chest_ends_tight'] = bool(ce)
            for fr in (False, True):
             w = worn_rod(fr); P2 = [packing(s, 0., front=fr), packing(s, w, front=fr)]; F2 = [not packing(s, w, lambda *_: 0, q, fr)[0] for q in ('gland bored out', 'scratch across the ring')]; print(f'  planted: gland bored out: {"found" if F2[0] else "NOT FOUND"}; scratch 1/32 wide across the ball ring: {"found" if F2[1] else "NOT FOUND"}')
             good2 = all(q[0] for q in P2) and all(F2); bad += not good2; out[s.name]['front_packing' if fr else 'back_packing'] = dict(worn_out_of_line=round(w, 3), middle=P2[0][1], worn=P2[1][1], leaks_found=all(F2), ok=good2)
        json.dump(out, open(os.path.join(HERE, 'passages.json'), 'w'), indent=1) if d == kit.RAW else None
    print('passages: clean' if not bad else f'passages: {bad} FAULTS'); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main())
