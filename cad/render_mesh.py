#!/usr/bin/env python
"""Fine meshes of every node for the picture, straight from the solids (the page's own mesh is thinned).
   python render_mesh.py closed|cut [--out DIR] [--jobs 2] [--only n_front,n_body]
   One binary PLY per node and material, vertices welded, CAD axes (x forward, y left, z up), inches, crank angle 0.  parts.json: file, node, material, side, triangles, box, inside.
   cut: symmetric shells keep their left half (y > 0); the faces made by the cut are separate files, material 'face'.  The right cylinder is cylinder_R_section, cut on the bore and the valve; what hung on the near half of the boiler is gone, the cab, boards and gear stay whole."""
import sys, os, json, math, time, argparse, warnings; warnings.filterwarnings('ignore'); HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/src')
import numpy as np
from concurrent.futures import ProcessPoolExecutor, as_completed
BIG = ('boiler_shell', 'firebox', 'smokebox', 'tender', 'cab', 'dome', 'running_boards', 'frame', 'backhead'); INSIDE = ('tubes', 'flues', 'fine_tube_ends', 'superheater', 'dry_pipe', 'throttle', 'grate', 'brick_arch', 'nozzle', 'fine_staybolts')
HANG = ('details', 'injectors', 'smokebox_fittings', 'steam_pipes')          # mountings on the boiler: in the cut set their near half goes with the near half of the shell
def ply(path, V, F):
    r = np.empty(len(F), dtype=[('n', 'u1'), ('v', '<i4', 3)]); r['n'] = 3; r['v'] = F
    with open(path, 'wb') as f: f.write(f'ply\nformat binary_little_endian 1.0\nelement vertex {len(V)}\nproperty float x\nproperty float y\nproperty float z\nelement face {len(F)}\nproperty list uchar int vertex_indices\nend_header\n'.encode()); f.write(V.astype('<f4').tobytes()); f.write(r.tobytes())
def weld(V, F):
    q, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True); F = inv.ravel()[F]; return q, F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
def job(a):
    name, mode, out = a; import assembly, params, kit; t0 = time.time(); P = assembly.setup(params.load()); L0 = kit.light_tube; assembly.light_tube = lambda r, L, n=8, *k: L0(r, L, 28, *k); N = next(g for g in assembly.GROUPS if g.__name__ == name)(P); by = {n.name: n for n in N}; rows = []; keep = {}
    def mesh(s, big, small=False): return kit.tess(s, .03 if big else .012, .3 if small else .17)
    for n in N:
        src = by[n.twin] if n.twin else n; sec = n.name.endswith('_section')
        if sec and mode == 'closed': continue
        big = n.name.startswith(BIG); ch = {}
        def add(m, V, F):
            if len(F): ch.setdefault(m, []).append((V, F))
        if id(src) in keep: ch = keep[id(src)]
        else:
            for p in src.parts:
                s = p['shape']; low = s.bounding_box().min.Y; cut = mode == 'cut' and n.sym
                if mode == 'cut' and n.name in HANG + INSIDE and low < -.01:
                    b = s.bounding_box(); cut = b.max.Z > 90 or n.name in INSIDE
                    if cut and b.max.Y < .5: continue
                if cut and low < -1e-3: s = kit.half(s)
                V, F = mesh(s, big)
                if not len(F): continue
                planes = (0,) if cut else p.get('planes', ()) if sec else ()
                if planes:
                    g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); g /= np.maximum(1e-12, np.linalg.norm(g, axis=1))[:, None]
                    for y0 in planes: m = (np.abs(V[F][:, :, 1] - y0).max(1) < 1e-3) & (g[:, 1] < -.9); g = g[~m]; add('face', V, F[m]); F = F[~m]
                add(p['mat'], V, F)
                if n.sym and not cut and low > -1e-3: add(p['mat'], V * (1, -1, 1), F[:, ::-1])
            for q in src.inst:
                if mode == 'cut' and n.name in ('fine_rivets_smokebox', 'fine_cylinder_nuts') + INSIDE: q = dict(q, pts=[p for p in q['pts'] if p[1] > (-.01 if 'nuts' not in n.name else -P.valve_y + .5 if p[2] > P.cyl_z + 17 else -P.main_y + .5)])
                k = len(q['pts'])
                if not k: continue
                if q['shape'] is None: V, _, F = q['light']; V, F = np.asarray(V, float), np.asarray(F)
                else: V, F = mesh(q['shape'], False, k > 60)
                V, F = weld(V, F); T = np.array([p[:3] for p in q['pts']], float); W = np.repeat(V[None], k, 0)
                if len(q['pts'][0]) > 3:
                    x, y, z, w = np.array([p[3:7] for p in q['pts']], float).T; R = np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], 1).reshape(-1, 3, 3); W = np.einsum('kij,kvj->kvi', R, W)
                W = (W + T[:, None]).reshape(-1, 3); G = (F[None] + np.arange(k)[:, None, None] * len(V)).reshape(-1, 3); add(q['mat'], W, G)
                if n.sym and not (mode == 'cut'): add(q['mat'], W * (1, -1, 1), G[:, ::-1])
            keep[id(src)] = ch
        c, s_ = math.cos(n.rot), math.sin(n.rot); fold = lambda V: np.c_[V[:, 0] * c - V[:, 2] * s_ + n.pivot[0], V[:, 1] + n.pivot[1], V[:, 0] * s_ + V[:, 2] * c + n.pivot[2]]
        for m, L in ch.items():
            o = 0; Vs = []; Fs = []
            for V, F in L:
                V, F = weld(V, F) if len(V) < 3e6 else (V, F); Vs.append(V); Fs.append(F + o); o += len(V)
            V, F = np.concatenate(Vs), np.concatenate(Fs)
            if n.twin: V, F = V * (1, -1, 1), F[:, ::-1]
            V = fold(V); f = f'{n.name}__{m}.ply'; ply(f'{out}/{f}', V, F); y0, y1 = V[:, 1].min(), V[:, 1].max()
            rows.append(dict(file=f, node=n.name, material=m, side='left' if y0 > -.5 else 'right' if y1 < .5 else 'both', triangles=len(F), box=[np.round(V.min(0), 2).tolist(), np.round(V.max(0), 2).tolist()], inside=n.name in INSIDE, symmetric=bool(n.sym)))
    return name, rows, time.time() - t0
if __name__ == '__main__':
    A = argparse.ArgumentParser(); A.add_argument('mode', choices=['closed', 'cut']); A.add_argument('--out', default=os.path.expanduser('~/render/parts')); A.add_argument('--jobs', type=int, default=2); A.add_argument('--only', default=''); A.add_argument('--dir', default=''); a = A.parse_args(); import assembly
    out = f'{a.out}/{a.dir or a.mode}'; os.makedirs(out, exist_ok=True); G = [g.__name__ for g in assembly.GROUPS if not a.only or g.__name__ in a.only.split(',')]; js = out + '/parts.json'; old = json.load(open(js)) if os.path.exists(js) else []; t = time.time()
    G.sort(key=lambda g: ['n_body', 'n_frame', 'n_wheels', 'n_front', 'n_cyl', 'n_boiler', 'n_rods', 'n_gear', 'n_rig'].index(g) if g in ('n_body', 'n_frame', 'n_wheels', 'n_front', 'n_cyl', 'n_boiler', 'n_rods', 'n_gear', 'n_rig') else 99)
    with ProcessPoolExecutor(a.jobs) as ex:
        for f in as_completed([ex.submit(job, (g, a.mode, out)) for g in G]):
            n, rows, s = f.result(); new = {r['node'] for r in rows}; old = [r for r in old if r['node'] not in new] + rows; json.dump(sorted(old, key=lambda r: r['file']), open(js, 'w'), indent=1); print(f'  {n} {len(rows)} files {sum(r["triangles"] for r in rows)} triangles {s:.0f} s', flush=True)
    for p in os.listdir(out):
        if p.endswith('.ply') and p not in {r['file'] for r in old}: os.remove(f'{out}/{p}')
    print(len(old), 'files', sum(r['triangles'] for r in old), 'triangles', f'{time.time() - t:.0f} s')
