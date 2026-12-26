#!/usr/bin/env python
"""Turn the engine over and look for metal in metal: both sides, 24 crank angles, full forward, 25 per cent, mid and full back gear.   About five minutes.
   python check_motion.py [--quick]     writes motion_check.json.   Meshes stand for the solids (within 0.02 in), so pairs under 1 cu in are left out; check_gear.py does the valve gear exactly."""
import sys, os, json, math, time, re, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/src')
import numpy as np, manifold3d as m3, assembly, params, kit, gear
P = assembly.setup(params.load()); g = P.g; quick = '--quick' in sys.argv; LEAST = 1.0
MOVE = ('mainrod_', 'siderod_', 'piston_', 'valve_', 'ecc_', 'link_R', 'link_L', 'die_', 'radius_bar', 'comb_lever', 'union_link', 'lift_link', 'wheels_drv', 'reverse_shaft'); SKIP = ('cylinder_R_section', 'fine_', 'coal', 'tender', 'wheels_tnd', 'tubes', 'flues', 'superheater', 'grate', 'cab', 'backhead', 'brick', 'throttle', 'dry_pipe', 'reach_rod', 'stack', 'nozzle', 'injectors', 'dome')
def solid(V, F):
    q, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True); F = inv.ravel()[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    M = m3.Manifold(m3.Mesh(vert_properties=q.astype('f4'), tri_verts=F.astype('u4'))); return M if 'o error' in str(M.status()).lower() and M.num_tri() else None
def pose(m, x, y, z, a, flip=False):
    c, s = math.cos(a), math.sin(a); f = -1 if flip else 1
    return m.transform(np.array([[c, 0, -s, x], [0, f, 0, y], [s, 0, c, z]]))
t0 = time.time(); fixed = []; mov = {}; bad = []
for f in assembly.GROUPS:
    for n in f(P):
        if n.name.startswith(SKIP) or n.twin: continue
        parts = [(p['mat'], p['shape'], None) for p in n.parts] + [(q['mat'], q['shape'], q['pts']) for q in n.inst if q['shape'] is not None]; cnt = {}
        for mat, sh, pts in parts:
            V, F = kit.tess(sh, .02, .3); i = cnt.get(mat, 0); cnt[mat] = i + 1; k = f'{n.name}/{mat}#{i}'
            if not len(F): bad.append(k); continue
            M = solid(V, F)
            if M is None: bad.append(k); continue
            if pts is not None: M = m3.Manifold.batch_boolean([M.transform(np.c_[np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]), np.array(p[:3])]) for p in pts for x, y, z, w in [p[3:7] if len(p) > 3 else (0, 0, 0, 1)]], m3.OpType.Add)
            if n.name.startswith(MOVE): mov.setdefault(n.name, []).append((k, M))
            else:
                M = pose(M, *n.pivot, n.rot); fixed.append((k, M))
                if n.name == 'cylinders': fixed.append((k + "'", M.mirror([0, 1, 0])))
if bad: print(len(bad), 'bodies could not be read, so nothing below may be called clear:', bad[:12])
print(len(fixed), 'fixed bodies,', sum(map(len, mov.values())), 'moving', round(time.time() - t0), 's', flush=True)
base = {re.sub('_R$', '', k): v for k, v in mov.items()}; hits = {}; NOMINAL = P.wheels.driver_d / 2
def at(k, side, th, arm):
    """Place a right-hand node (or its left twin, a quarter turn away)."""
    if side == 'L': th = th + P.left_ahead
    (x, y, z), a = (lambda r: (r[:3], r[3]))(assembly.place_right(P, k + '_R', th, arm)); return x, (-y if side == 'L' else y), z, a
box = lambda M: np.array(M.bounding_box()).reshape(2, 3)
FB = [(k, M, box(M)) for k, M in fixed]
for u, tag in ((g.fullFwd, 'full forward'), (-3.0, 'short'), (0, 'mid'), (gear.stops(g)[1], 'back')):
    arm = gear.arm_for(g, u)
    for i in range(0, 24, 4 if quick else 1):
        th = i * math.pi / 12; Q = []
        for k, L in base.items():
            if k == 'reverse_shaft': Q += [(n, pose(M, g.shaftX, 0, P.axle_z + g.shaftZ, arm)) for n, M in L]
            elif k.startswith('wheels_drv'): x = P.drv_x[int(k[-1]) - 1]; Q += [(n, pose(M, x, 0, NOMINAL, -th)) for n, M in L]
            else:
                for s in 'RL': Q += [(n.replace('_R/', f'_{s}/'), pose(M, *at(k, s, th, arm), flip=s == 'L')) for n, M in L]
        Q = [(k, M, box(M)) for k, M in Q]
        for j, (ka, A, ba) in enumerate(Q):
            for kb, B, bb in Q[j + 1:] + FB:
                if ka.split('/')[0] == kb.split('/')[0] or (ba[0] > bb[1]).any() or (bb[0] > ba[1]).any(): continue
                I = A ^ B; v = I.volume()
                if v > LEAST and v > hits.get((ka, kb), (0,))[0]: hits[ka, kb] = (round(v, 1), f'{tag}, {i * 15} deg', [round(float(q), 1) for q in box(I).ravel()])
    print(tag, len(hits), round(time.time() - t0), 's', flush=True)
for (a, b), v in sorted(hits.items(), key=lambda t: -t[1][0]): print(f'{v[0]:8.1f}  {a:28s} {b:28s} {v[1]:20s} {v[2]}')
json.dump(dict(_='made by check_motion.py; cubic inches; a pin in its bush or a wheel on its axle may stand here if both were drawn solid', pairs=[[a, b, *v] for (a, b), v in sorted(hits.items(), key=lambda t: -t[1][0])]), open(HERE + '/motion_check.json', 'w'), indent=0); print(len(hits), 'pairs over', LEAST, 'cu in;', len(bad), 'bodies not checked'); sys.exit(2 if bad else 1 if hits else 0)
