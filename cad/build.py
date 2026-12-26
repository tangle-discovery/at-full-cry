#!/usr/bin/env python
"""Build the whole engine from machine.json.  cad/build.py [--out page/assets] [--only name,name] [--set key=value ...]   (STEP, DXF and printable files: export.py)"""
import sys, os, json, struct, math, time, subprocess, argparse, shutil, warnings
warnings.filterwarnings('ignore'); HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/src')
import numpy as np
from concurrent.futures import ProcessPoolExecutor
def smooth(V, F, ang=38):
    """Weld, crease at ang, return unique (position, normal) vertices."""
    q, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True); inv = inv.ravel(); F = inv[F]; ok = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2]); F = F[ok]
    n = np.cross(q[F[:, 1]] - q[F[:, 0]], q[F[:, 2]] - q[F[:, 0]]); A = np.linalg.norm(n, axis=1); ok = A > 1e-9; F, n, A = F[ok], n[ok], A[ok]; u = n / A[:, None]
    e = [q[F[:, (i + 1) % 3]] - q[F[:, i]] for i in range(3)]; w = np.empty(F.shape)
    for i in range(3):
        a, b = e[i], -e[(i + 2) % 3]; w[:, i] = np.arccos(np.clip((a * b).sum(1) / np.maximum(1e-12, np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1)), -1, 1))
    cv = F.ravel(); cf = np.repeat(np.arange(len(F)), 3); cw = w.ravel(); o = np.argsort(cv, kind='stable'); st = np.searchsorted(cv[o], np.arange(len(q) + 1)); N = np.zeros((len(cv), 3)); c = math.cos(math.radians(ang)); deg = np.diff(st)
    for d in np.unique(deg):                              # vertices of equal valence together
        if d == 0: continue
        vs = np.where(deg == d)[0]
        for ch in np.array_split(vs, max(1, len(vs) * d * d // 400000 + 1)):
            ix = o[st[ch][:, None] + np.arange(d)]; nn = u[cf[ix]]; dt = np.einsum('aik,ajk->aij', nn, nn) > c; N[ix] = np.einsum('aij,ajk->aik', dt * cw[ix][:, None, :], nn)
    N /= np.maximum(1e-12, np.linalg.norm(N, axis=1))[:, None]
    k = np.c_[q[cv], np.round(N, 2)]; _, i0, inv = np.unique(k, axis=0, return_index=True, return_inverse=True); return q[cv][i0], N[i0], inv.reshape(-1, 3)
# mesh budget: (node pattern, surface pattern, chord tolerance in, angle rad). First match wins. Close-ups get round silhouettes, the rest is lean.
LEAN = [('wheels_drv', 'tyre', .06, .8), ('wheels_drv', '', .07, .7), ('wheels_', 'tyre', .09, .9), ('wheels_', '', .2, .8), ('cylinder_R', 'cast', .12, 1.0), ('cylinder_R', '', .08, .75), ('cylinders', 'cast', .2, 1.05), ('cylinders', 'heads', .25, 1.06), ('cylinders', '', .08, .8),
        ('piston|valve', 'xhd|pin|rod|spindle', .04, .7), ('piston|valve', '', .08, .9), ('link_bracket', 'bush', .2, 1.06), ('link_bracket', '', .1, .9), ('brakes|springs', '', .2, 1.05), ('pilot', '', .2, 1.05), ('boiler_shell', 'band', .2, 1.06), ('steam_pipes', '', .15, 1.0), ('details', 'jacket', .2, 1.06), ('mainrod|siderod|ecc|link|radius|comb|union|lift|die', '', .025, .5), ('superheater', 'header', .2, 1.05), ('superheater', 'ends', .3, 1.06), ('superheater', '', 2., 1.06), ('grate', '', .3, 1.06), ('firebox', 'fireside', .3, 1.06), ('boiler_shell|firebox', 'tubesheet|fireside', .15, 1.06), ('boiler_shell', 'lagging|plate', .15, 1.0), ('boiler_shell', '', .08, .75), ('firebox', '', .12, .8),
        ('smokebox$', '', .08, .9), ('smokebox_fit', '', .1, 1.05), ('stack|nozzle|dome', '', .07, .75), ('details|cab_fit|injectors', '', .15, 1.05), ('dry_pipe|throttle|steam_pipes', '', .1, .8), ('guides|link_bracket|reverse|reach', '', .05, .7), ('fine_', '', .15, 1.06), ('', '', .12, .9)]
def lean(n, s):
    import re; return next((t, a) for p, q, t, a in LEAN if re.match(p, n) and re.match(q, s))
def job(a):
    import assembly, params, kit; name, ov = a; P = assembly.setup(params.load(overrides=ov)); f = next(g for g in assembly.GROUPS if g.__name__ == name); t = time.time(); out = []
    for n in f(P):
        ch = {}; mass = []
        if n.twin: out.append(dict(name=n.name, pivot=n.pivot, rot=n.rot, doc=n.doc, mesh={}, inst=[], mass=[], sym=False, twin=n.twin)); continue
        for p in n.parts:
            sh = p['shape']; vol = kit.volume(sh)
            if n.sym and sh.bounding_box().min.Y < -1e-3: sh = kit.half(sh)
            V, F = kit.tess(sh, *lean(n.name, p['mat']))
            if not len(F): continue
            s = p['mat']; g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); g /= np.maximum(1e-12, np.linalg.norm(g, axis=1))[:, None]
            for y0 in ((0,) if n.sym else p.get('planes', ())):
                m = (np.abs(V[F][:, :, 1] - y0).max(1) < 1e-3) & (g[:, 1] < -.9); g = g[~m]; ch.setdefault('face', []).append((V, F[m])); F = F[~m]
            mass.append((s, vol)); ch.setdefault(s, []).append((V, F))
        me = {}
        for s, l in ch.items():
            k = 0; Vs = []; Fs = []
            for V, F in l:
                if not len(F): continue
                v, nn, f2 = smooth(V, F); Vs.append(np.c_[v, nn]); Fs.append(f2 + k); k += len(v)
            if k: a_ = np.vstack(Vs); me[s] = (a_[:, :3], a_[:, 3:], np.vstack(Fs))
        ins = []
        for q in n.inst:
            mm = q['light'] or smooth(*kit.tess(q['shape'], *lean(n.name, q['mat']))); ins.append((q['mat'], *mm, np.array([p[:3] for p in q['pts']], float), None if len(q['pts'][0]) == 3 else np.array([p[3:] for p in q['pts']], float))); mass.append((q['mat'], kit.volume(q['shape']) * len(q['pts']) if q['shape'] else 0))
        out.append(dict(name=n.name, pivot=n.pivot, rot=n.rot, doc=n.doc, mesh=me, inst=ins, mass=mass, sym=n.sym, twin=None))
    print(f'  {name}: {time.time() - t:.0f}s', flush=True); return out
COL = dict(steel=(.62, .63, .65, 1, .35), brass=(.72, .53, .25, 1, .35), bush=(.72, .53, .25, 1, .35), face=(.7, .08, .05, 0, .7), jacket=(.09, .13, .11, .3, .35), brick=(.6, .4, .28, 0, .9), glass=(.7, .8, .8, 0, .1), paint=(.05, .07, .06, 0, .5), centre=(.05, .07, .06, 0, .5), bore=(.7, .7, .7, 1, .2), rod=(.75, .75, .77, 1, .15), tyre=(.5, .5, .52, 1, .3), copper=(.7, .35, .2, 1, .3), cast=(.12, .12, .125, .3, .7), xhd=(.45, .46, .48, .8, .45), pins=(.6, .6, .62, 1, .3), pin=(.6, .6, .62, 1, .25), letters=(.8, .62, .2, .8, .4), fireside=(.3, .16, .12, .5, .8), coal=(.02, .02, .022, 0, .35))
def glb(nodes, path, inch=.0254):
    G = dict(asset=dict(version='2.0', generator='cad/build.py'), scene=0, scenes=[dict(nodes=[])], nodes=[], meshes=[], materials=[], accessors=[], bufferViews=[], buffers=[{}], extensionsUsed=['EXT_mesh_gpu_instancing']); B = bytearray(); mats = {}; shared = {}
    def acc(a, ct, ty, target=None, mm=False):
        while len(B) % 4: B.append(0)
        G['bufferViews'].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes, **({'target': target} if target else {}))); B.extend(a.tobytes())
        d = dict(bufferView=len(G['bufferViews']) - 1, componentType=ct, count=len(a.ravel()) if ty == 'SCALAR' else len(a), type=ty)
        if mm: d['min'] = a.min(0).tolist(); d['max'] = a.max(0).tolist()
        G['accessors'].append(d); return len(G['accessors']) - 1
    ax = lambda v: np.c_[v[:, 0], v[:, 2], -v[:, 1]]
    def mat(s):
        if s not in mats: c = COL.get(s, (.3, .31, .32, .6, .5)); mats[s] = len(G['materials']); G['materials'].append(dict(name=s, pbrMetallicRoughness=dict(baseColorFactor=[*c[:3], 1], metallicFactor=c[3], roughnessFactor=c[4]), doubleSided=s in ('glass',)))
        return mats[s]
    def mesh(s, V, N, F):
        import hashlib; h = hashlib.md5(np.round(V, 3).tobytes() + F.tobytes() + s.encode()).digest()
        if h in shared: return shared[h]
        shared[h] = len(G['meshes'])
        G['meshes'].append(dict(primitives=[dict(attributes=dict(POSITION=acc((ax(V) * inch).astype('<f4'), 5126, 'VEC3', 34962, True), NORMAL=acc(ax(N).astype('<f4'), 5126, 'VEC3', 34962)), indices=acc(F.astype('<u4').ravel(), 5125, 'SCALAR', 34963), material=mat(s))])); return len(G['meshes']) - 1
    by = {n['name']: n for n in nodes}
    for n in nodes:
        src = by[n['twin']] if n['twin'] else n; M = (1, 1, -1)
        def emit(name, sides, faces):
            p = n['pivot']; nd = dict(name=name, translation=[p[0] * inch, p[2] * inch, -p[1] * inch], rotation=[0, 0, math.sin(n['rot'] / 2), math.cos(n['rot'] / 2)], children=[]); G['scenes'][0]['nodes'].append(len(G['nodes'])); G['nodes'].append(nd); seen = {}
            def child(nm, me, sg, ext=None): nd['children'].append(len(G['nodes'])); G['nodes'].append(dict(name=nm, mesh=me, **({'scale': [1, 1, -1]} if sg < 0 else {}), **({'extensions': ext} if ext else {})))
            for s, (V, N, F) in src['mesh'].items():
                if s == 'face' and not faces: continue
                me = mesh(s, V, N, F)
                for i, sg in enumerate(sides): child(f"{name}_{s}" + ('_m' if i else ''), me, sg)
            for s, V, N, F, T, Q in src['inst']:
                seen[s] = seen.get(s, 0) + 1; nm = f"{name}_{s}" + (str(seen[s]) if seen[s] > 1 or s in src['mesh'] else ''); at = dict(TRANSLATION=acc((ax(T) * inch).astype('<f4'), 5126, 'VEC3'))
                if Q is not None: at['ROTATION'] = acc(np.c_[Q[:, 0], Q[:, 2], -Q[:, 1], Q[:, 3]].astype('<f4'), 5126, 'VEC4')
                me = mesh(s, V, N, F)
                for i, sg in enumerate(sides): child(nm + ('_m' if i else ''), me, sg, dict(EXT_mesh_gpu_instancing=dict(attributes=dict(at))))
        if n['sym']: emit(n['name'], (1, -1), False); emit(n['name'] + '_cut', (1,), True)
        else: emit(n['name'], (-1,) if n['twin'] else (1,), True)
    G['buffers'][0]['byteLength'] = len(B)
    while len(B) % 4: B.append(0)
    j = json.dumps(G, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(j) + 8 + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B))
def main():
    A = argparse.ArgumentParser(); A.add_argument('--out', default=HERE + '/../page/assets'); A.add_argument('--only', default=''); A.add_argument('--set', nargs='*', default=[]); A.add_argument('--raw', action='store_true'); A.add_argument('--table', action='store_true'); A.add_argument('--jobs', type=int, default=2); a = A.parse_args()
    ov = {k: json.loads(v) for k, v in (s.split('=') for s in a.set)}; import assembly, params, gear; os.makedirs(a.out, exist_ok=True); t = time.time()
    names = [g.__name__ for g in assembly.GROUPS if not a.only or g.__name__ in a.only.split(',')]
    with ProcessPoolExecutor(a.jobs) as ex: nodes = [n for r in ex.map(job, [(n, ov) for n in names]) for n in r]
    nodes = [n for n in nodes if n['mesh'] or n['inst'] or n['twin']]; by = {n['name']: n for n in nodes}
    raw = os.path.join(a.out, 'k4s_raw.glb') if a.raw else '/tmp/k4s_raw_%d.glb' % os.getpid(); glb(nodes, raw)
    tri = {n['name']: int((2 if n['sym'] else 1) * (sum(len(m[2]) for m in n['mesh'].values()) + sum(len(q[3]) * len(q[4]) for q in n['inst']))) for n in nodes}; tri.update({n['name']: tri[n['twin']] for n in nodes if n['twin']}); sto = int(sum(sum(len(m[2]) for m in n['mesh'].values()) + sum(len(q[3]) for q in n['inst']) for n in nodes))
    P = assembly.setup(params.load(overrides=ov)); g = P.g
    piv = dict(_="inches, contract axes: origin at rail level under the main axle, +x forward, +y left, +z up. rot0 = pose in the file at theta 0, full forward gear, radians turning +x toward +z (page: rotation.z).", axle_z=P.axle_z, cyl=[P.cyl_x, P.cyl_y, P.cyl_z], valve=[P.cyl_x, P.valve_y, P.axle_z + g.valveZ], nodes={n['name']: dict(pivot=[round(float(x), 4) for x in n['pivot']], rot0=round(n['rot'], 5), at=n['doc'], surfaces=list(by[n['twin'] or n['name']]['mesh']) + [q[0] for q in by[n['twin'] or n['name']]['inst']], has_cut=n['sym'], triangles=tri[n['name']]) for n in nodes})
    json.dump(piv, open(os.path.join(a.out, 'pivots.json'), 'w'), indent=1); json.dump({n['name']: dict(mass=by[n['twin'] or n['name']]['mass'], both=n['name'] == 'cylinders') for n in nodes}, open(HERE + '/volumes.json' if not (a.set or a.only) else os.path.join(a.out, 'volumes.json'), 'w'))
    if a.table: print('\n'.join(f'{t:7d} {k}' for t, k in sorted(((len(m[2]) * (2 if n['sym'] else 1), n['name'] + '_' + s) for n in nodes for s, m in n['mesh'].items()), reverse=True)[:45]))
    out = os.path.join(a.out, 'k4s.glb'); r = subprocess.run(['node', HERE + '/pack.mjs', raw, out], capture_output=True, text=True); print(r.stdout, r.stderr[-2000:])
    print(f'{len(nodes)} nodes, {sum(tri.values())} triangles drawn, {sto} stored, raw {os.path.getsize(raw) / 1e6:.2f} MB, packed {os.path.getsize(out) / 1e6:.2f} MB, {time.time() - t:.0f}s')
if __name__ == '__main__': main()
