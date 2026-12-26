#!/usr/bin/env python
"""Does every CAD solid touch the engine, and does any solid stand inside another?   About six minutes on one core.
    . ~/shop/env.sh; OMP_NUM_THREADS=1 python fit_check.py [--boiler-up INCHES]
Places every solid in the world, meshes it, measures the gap to each neighbour, joins solids closer than 0.03 in into groups,
and measures shared volume.  A group that is not the engine is held by nothing.  Then again without the parts that move:
what falls off now was held only by a rod or a wheel running in it.  Writes fit_check.json.
--boiler-up measures only boiler against running gear, with the boiler raised.  It writes nothing.
Limits: one crank position (theta 0); meshes within 0.03 in of the true surface; shared volume under 0.2 in3 is left out;
rivets, tubes and stays that come in sets of more than 90 are sampled, 24 of each."""
import sys, os, json, math, time, collections, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/cad/src')
import numpy as np, manifold3d as m3, assembly, params, kit
TOUCH, REACH, LEAST = .03, 1.0, .2
SKIP = {'cylinder_R_section', 'fine_tube_ends', 'coal'}                       # second drawings of parts already there, and the fuel
ONE_SIDE = {'cylinders'}                                                    # stored once; the other hand is the mirror image, marked '
MOVES = ('wheels_', 'piston_', 'valve_', 'mainrod_', 'siderod_', 'ecc_', 'link_L', 'link_R', 'die_', 'radius_bar', 'comb_lever', 'union_link', 'lift_link')
BOILER = {'boiler_shell', 'firebox', 'backhead'}
UNDER = {'wheels_drv1', 'wheels_drv2', 'wheels_drv3', 'reverse_shaft', 'frame', 'springs', 'brakes', 'guides', 'link_bracket', 'link_L', 'link_R'}

def world(V, n, mirror):
    V = V.copy()
    if mirror: V[:, 1] *= -1
    c, s = math.cos(n.rot), math.sin(n.rot); return np.c_[V[:, 0] * c - V[:, 2] * s, V[:, 1], V[:, 0] * s + V[:, 2] * c] + np.array(n.pivot)
def turn(V, q):
    if not len(q): return V
    v, w = np.array(q[:3]), q[3]; t = 2 * np.cross(v, V); return V + w * t + np.cross(v, t)
def solid(V, F):
    q, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True); F = inv.ravel()[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    M = m3.Manifold(m3.Mesh(vert_properties=q.astype('f4'), tri_verts=F.astype('u4'))); return (M if 'o error' in str(M.status()).lower() and M.num_tri() else None), q.min(0), q.max(0)
def place(want=None, up=0):
    P = assembly.setup(params.load()); out = []; bad = []
    def add(key, node, V, F):
        if node in BOILER: V = V + np.array([0, 0, up])
        M, lo, hi = solid(V, F); (out if M is not None else bad).append(key if M is None else (key, M, lo, hi))
    for g in assembly.GROUPS:
        nodes = g(P); by = {n.name: n for n in nodes}
        for n in nodes:
            if n.name in SKIP or want and n.name not in want: continue
            src = by[n.twin] if n.twin else n; mir = bool(n.twin); count = collections.Counter(); flip = lambda F: F[:, ::-1] if mir else F
            if not hasattr(src, '_mesh'): src._mesh = [kit.tess(p['shape'], .03, .35) for p in src.parts], [p['shape'] is not None and kit.tess(p['shape'], .05, .6) for p in src.inst]
            for p, (V, F) in zip(src.parts, src._mesh[0]):
                j = count[p['mat']]; count[p['mat']] += 1
                if len(F):
                    add(f"{n.name}/{p['mat']}#{j}", n.name, world(V, n, mir), flip(F))
                    if n.name in ONE_SIDE: add(f"{n.name}/{p['mat']}#{j}'", n.name, world(V, n, True), F[:, ::-1])
                else: bad.append(f"{n.name}/{p['mat']}#{j}")
            for p, m in zip(src.inst, src._mesh[1]):
                if not m: continue
                j = count[p['mat']]; count[p['mat']] += 1; N = len(p['pts'])
                for i in range(N) if N <= 90 else sorted(set(np.linspace(0, N - 1, 24).astype(int))):
                    a = p['pts'][i]; add(f"{n.name}/{p['mat']}#{j}@{i}", n.name, world(turn(m[0], a[3:]) + np.array(a[:3]), n, mir), flip(m[1]))
    return out, bad
def shared(a, b):
    I = a[1] ^ b[1]; v = I.volume()
    if v <= LEAST: return None
    b_ = I.bounding_box(); return [round(v, 1), a[0], b[0], [round(x, 1) for x in b_]]
def near(L, r):
    lo, hi = np.array([o[2] for o in L]), np.array([o[3] for o in L])
    for i in range(len(L)):
        c = np.where(np.all(lo[i] - r <= hi, axis=1) & np.all(hi[i] + r >= lo, axis=1))[0]
        for j in c[c > i]: yield L[i], L[j]

if '--boiler-up' in sys.argv:
    up = float(sys.argv[sys.argv.index('--boiler-up') + 1]); L, bad = place(BOILER | UNDER, up); node = lambda o: o[0].split('/')[0]
    H = [h for a, b in near(L, 0) if (node(a) in BOILER) != (node(b) in BOILER) for h in [shared(a, b)] if h]
    for h in sorted(H, reverse=True): print(*h)
    print(f'boiler up {up} in: {sum(h[0] for h in H):.1f} in3 shared with the running gear and frame'); sys.exit()
t = time.time(); L, bad = place(); print(len(L), 'solids placed,', len(bad), 'not usable', bad[:9], round(time.time() - t), 's', flush=True)
up = {o[0]: o[0] for o in L}; T = []; gaps = collections.defaultdict(list); H = []
def root(x):
    while up[x] != x: up[x] = up[up[x]]; x = up[x]
    return x
for a, b in near(L, REACH):
    g = a[1].min_gap(b[1], REACH)
    if g < REACH: gaps[a[0]].append((round(g, 3), b[0])); gaps[b[0]].append((round(g, 3), a[0]))
    if g <= TOUCH: up[root(a[0])] = root(b[0]); T.append((a[0], b[0]))
    if g <= 0:
        h = shared(a, b)
        if h: H.append(h)
def groups(names):
    G = collections.defaultdict(list)
    for k in names: G[root(k)].append(k)
    G = sorted(G.values(), key=len, reverse=True); out = []
    for k in G[1:]:
        s = set(k); m = min((n for x in k for n in gaps[x] if n[1] not in s and n[1] in up), default=None); out.append(dict(solids=k, nearest=m[1] if m else None, gap_in=m[0] if m else None))
    return G[0], out
main, loose = groups([o[0] for o in L]); gone = {k for g in loose for k in g['solids']}
still = [o[0] for o in L if not o[0].startswith(MOVES)]; up = {k: k for k in still}
for a, b in T:
    if a in up and b in up: up[root(a)] = root(b)
onmove = [g for g in groups(still)[1] if not gone & set(g['solids'])]
json.dump(dict(_='made by fit_check.py; inches and cubic inches; gap_in null means nothing within 1 in', solids=len(L), unusable=bad, on_the_engine=len(main), loose=loose, held_only_by_moving_parts=onmove, shared_volume=sorted(H, reverse=True)), open(HERE + '/fit_check.json', 'w'), indent=0)
print(len(loose), 'loose groups;', len(onmove), 'more held only by something that moves;', len(H), 'pairs share volume;', round(time.time() - t), 's')
