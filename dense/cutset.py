#!/usr/bin/env python
"""The engine cut open for the cutaway picture: reads dense/out, writes dense/out_cut in the same format.   . ~/shop/env.sh; python cutset.py [--only boiler,cylinders]
  boiler, smokebox, firebox, backhead, cab, tender, mountings    cut at y = -3.31 (through a column of flues, so that the superheater shows), the near half taken away
  brakes, frontend, valve gear, cylinders    on the near side, what the missing half of the boiler carried goes with it: running board, brackets and steps, reservoir, distributing valve, their pipes, the reach rod and its box
  cylinders (and pistons and valves of any file) right side opened lengthwise: the cylinder at y = -44, the valve chest above z = 58 at y = -49.75; rods, stems and nuts of piston and valve stay whole, as in a draughtsman's section
  all others, and every piece with cut=False     are not sliced
Fresh faces are pieces of their own, material 'face'; brick, lagging, coal, wood, glass keep their colour.  They are sheets, not closed solids.
Last of all, near-side pieces that nothing holds any more are taken out too (fitcheck.py finds them)."""
import os, re, sys, json, time, argparse, collections, numpy as np, manifold3d as m3
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit, layout as L
HALF = {'boiler', 'smokebox', 'firebox', 'backhead', 'cab', 'tender', 'mountings'}
BOARD = re.compile(r'running board|\briser|step from deck|board step|rear step|upright box|slanting|quadrant|board clip|\brack\b', re.I); REACH = re.compile(r'reach rod|rocking lever|reversing l|reversing rock|casing|rear cover|roller|turnbuckle|knuckle|lever bearing|lever housing|lever pedestal|^oil box', re.I)
def carried(s, n, c):
    "did the near half of the boiler carry this piece?  c its middle"
    if c[1] > -4: return False
    if s == 'brakes': return c[1] < -30 and c[2] > 55 or c[1] < -44 and c[2] > 45 or bool(BOARD.search(n))
    if s == 'frontend': return c[2] > 70 or bool(BOARD.search(n))
    if s == 'valvegear': return bool(REACH.search(n))
    return s == 'cylinders' and c[2] > 78
OWN = {'brick', 'firebrick', 'lagging', 'coal', 'soot', 'lime', 'wood', 'glass', 'fire', 'hose', 'rubber', 'leather'}
YC, YV, ZS, XC = L.CYL[1], L.CHEST[1], 58., (150., 268.); WHOLE = ('rod', 'stem', 'spindle', 'nut', 'crosshead', 'guide', 'gland', 'yoke', 'cock')
EPS, Y0 = 1e-3, -3.31
def man(V, F): return m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
def out(m): g = m.to_mesh(); return np.array(g.vert_properties[:, :3], np.float32), np.array(g.tri_verts, np.int32)
def part(V, F, on):
    "triangles of the fresh face, and the rest, each with its own corners"
    f = on(V[F]); r = []
    for q in (F[~f], F[f]): u, i = np.unique(q, return_inverse=True); r.append((V[u], i.reshape(-1, 3).astype(np.int32)))
    return r
def prune(folder):
    "take out near-side pieces that nothing holds any more, with their cut faces"
    import fitcheck; M = fitcheck.Machine(folder); M.load(); M.judge({'brakes', 'frontend', 'valvegear', 'cylinders'}, contacts=True, say=lambda *a, **k: None); gone = collections.defaultdict(lambda: collections.defaultdict(set)); names = collections.Counter()
    for q in M.groups:
        if max(M.sub[s][k]['hi'][i][1] for s, k, i in q) < Y0 and all(M.sub[s][k]['lo'][i][1] < -4 for s, k, i in q):
            for s, k, i in q: gone[s][k].add(i); names[s + '/' + M.sub[s][k]['name']] += 1
    for s, G in gone.items():
        f = os.path.join(folder, s + '.npz'); z = np.load(f); m = json.loads(str(z['meta'])); T = [z[f'T{k}'] for k in range(len(m))]; out_ = [np.ones(len(t), bool) for t in T]
        for k, I in G.items():
            out_[k][list(I)] = False
            for k2 in range(k + 1, min(k + 40, len(m))):
                if m[k2]['name'] == m[k]['name'] + ' (cut face)' and T[k2].shape == T[k].shape and np.allclose(T[k2], T[k]): out_[k2][list(I)] = False; break
        keep = [k for k in range(len(m)) if out_[k].any()]; d = {'meta': np.array(json.dumps([dict(m[k], n=int(out_[k].sum())) for k in keep]))}
        for n, k in enumerate(keep): d[f'V{n}'], d[f'F{n}'], d[f'T{n}'] = z[f'V{k}'], z[f'F{k}'], T[k][out_[k]]
        np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f)
    print(f'held by nothing, taken out: {sum(names.values())}  ', '; '.join(f'{n} x{c}' for n, c in names.most_common(60)))
def main(argv=None):
    global Y0; ap = argparse.ArgumentParser(); ap.add_argument('--y', type=float, default=Y0); ap.add_argument('--only', default=''); ap.add_argument('--folder', default=kit.OUT); ap.add_argument('--out', default=os.path.join(HERE, 'out_cut')); a = ap.parse_args(argv); Y0 = a.y; t0 = time.time(); os.makedirs(a.out, exist_ok=True); subs = collections.OrderedDict(); bad = []
    for p in kit.load_all(a.only.split(',') if a.only else None, a.folder): subs.setdefault(p['sub'], []).append(p)
    box = m3.Manifold.cube((XC[1] - XC[0], 60, ZS + 40)).translate((XC[0], YC - 60, -40)) + m3.Manifold.cube((XC[1] - XC[0], 60, 80)).translate((XC[0], YV - 60, ZS))
    tot = collections.Counter()
    for s, Q in subs.items():
        res = []; c = collections.Counter()
        def put(p, V, F, T, mat=None, name=None):
            if len(F) and len(T): res.append(dict(name=name or p['name'], mat=mat or p['mat'], node=p['node'], cut=p['cut'], tag=p['tag'], V=np.asarray(V, np.float32), F=np.asarray(F, np.int32), T=np.array(T, np.float32)))
        for p in Q:
            cyl = (s == 'cylinders' or p['node'] in ('piston_R', 'valve_R')) and p['cut'] and not (p['node'] and any(w in p['name'].lower() for w in WHOLE)); half = s in HALF; above = s in ('brakes', 'frontend', 'valvegear', 'cylinders')
            if not (half or above or cyl): put(p, p['V'], p['F'], p['T']); c['whole'] += len(p['T']); continue
            lo, hi = p['V'].min(0), p['V'].max(0); K = np.array([[x, y, z, 1] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]); keep = []; groups = {}; M = None
            for T in p['T'].astype(float):
                W = (K @ T.T)[:, :3]; l, h = W.min(0), W.max(0)
                if min(Y0 - l[1], h[1] - Y0) > 0 or cyl: w = p['V'] @ T[:3, :3].T + T[:3, 3]; l, h = w.min(0), w.max(0)          # true box of a turned piece
                if above and not cyl and not carried(s, p['name'], (l + h) / 2): keep.append(T); continue
                if above and cyl and carried(s, p['name'], (l + h) / 2): c['gone'] += 1; continue
                if cyl:
                    low, high = l[2] < ZS - EPS, h[2] > ZS + EPS
                    if l[1] > -2 or h[0] < XC[0] or l[0] > XC[1] or not (low and l[1] < YC - EPS or high and l[1] < YV - EPS): keep.append(T); continue
                    if h[1] <= YV + EPS or h[1] <= YC + EPS and not high: c['gone'] += 1; continue
                    M = M or man(p['V'], p['F']); m = M.transform(T[:3]); q = m - box
                    if q.is_empty(): c['gone'] += 1; continue
                    if q.status() != m3.Error.NoError: bad.append(f'{s}/{p["name"]}: {q.status()}'); keep.append(T); continue
                    V, F = out(q); on = lambda t: ((np.abs(t[..., 1] - YC) < 2e-3).all(1) & (t[..., 2] < ZS + 2e-3).all(1)) | ((np.abs(t[..., 1] - YV) < 2e-3).all(1) & (t[..., 2] > ZS - 2e-3).all(1)) | ((np.abs(t[..., 2] - ZS) < 2e-3).all(1) & (t[..., 1] < YC + 2e-3).all(1) & (t[..., 1] > YV - 2e-3).all(1)); r, f = part(V, F, on); put(p, *r, [np.eye(4)]); put(p, *f, [np.eye(4)], p['mat'] if p['mat'] in OWN else 'face', p['name'] + ' (cut face)'); c['cut'] += 1; continue
                if l[1] >= Y0 - EPS: keep.append(T); continue
                if h[1] <= Y0 + EPS: c['gone'] += 1; continue
                if not p['cut']: keep.append(T); continue
                k = tuple(np.round(T[:3, :3], 5).ravel()) + (round(T[1, 3], 3),); groups.setdefault(k, []).append(T)
            put(p, p['V'], p['F'], keep); c['whole'] += len(keep)
            for G in groups.values():          # turned alike and at the same distance from the plane: one cut serves them all
                T = G[0].copy(); T[0, 3] = T[2, 3] = 0; M = M or man(p['V'], p['F']); q = M.transform(T[:3]).trim_by_plane((0, 1, 0), Y0)
                if q.is_empty() or q.status() != m3.Error.NoError: bad.append(f'{s}/{p["name"]}: {"empty after the cut" if q.is_empty() else q.status()}'); c['gone'] += len(G); continue
                V, F = out(q); r, f = part(V, F, lambda t: (np.abs(t[..., 1] - Y0) < 2e-3).all(1)); at = [kit.P(g[0, 3], 0, g[2, 3]) for g in G]; put(p, *r, at); put(p, *f, at, p['mat'] if p['mat'] in OWN else 'face', p['name'] + ' (cut face)'); c['cut'] += len(G)
        d = {'meta': np.array(json.dumps([dict(name=q['name'], mat=q['mat'], node=q['node'], cut=q['cut'], tag=q['tag'], n=len(q['T']), tri=len(q['F'])) for q in res]))}
        for i, q in enumerate(res): d[f'V{i}'], d[f'F{i}'], d[f'T{i}'] = q['V'], q['F'], q['T']
        f = os.path.join(a.out, s + '.npz'); np.savez(f + '.tmp.npz', **d); os.replace(f + '.tmp.npz', f); tot.update(c); print(f"{s}: {c['whole']} whole, {c['cut']} cut, {c['gone']} gone", flush=True)
    prune(a.out)
    if not a.only: [os.remove(os.path.join(a.out, f)) for f in os.listdir(a.out) if f.endswith('.npz') and f[:-4] not in subs]
    print(f"all: {tot['whole']} whole, {tot['cut']} cut, {tot['gone']} gone, {time.time() - t0:.0f} s"); print('\n'.join('  !! ' + b for b in bad))
if __name__ == '__main__': main()
