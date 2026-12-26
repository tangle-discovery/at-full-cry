"""Loose stuff that lies as it would lie: every lump rests on the grate, the sheets or its neighbours, and shares space with none of them.
    from heap import settle;  settle(S, ['glowing coal', ...], keep_out=['rocking grate*', ...])     just before S.save()
The lumps are taken from the lowest up. One that stands in something is lifted until it is free; one that hangs is let down until it touches. If it must rise more than `lift` it is made smaller, and in the end left out."""
import fnmatch, numpy as np, manifold3d as m3
def settle(S, names, keep_out, lift=.9, drop=2.5, tol=.012, least=2e-4, quiet=False):
    solid = lambda p: m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(p['V'], np.float32), tri_verts=np.ascontiguousarray(p['F'], np.uint32)))
    is_ = lambda p, q: any(fnmatch.fnmatchcase(p['name'], a) for a in q); L = [p for p in S.p if is_(p, names)]; cell = 4.; G = {}; B = []; n0 = sum(len(p['T']) for p in L); small = out = 0
    def put(m):
        b = m.bounding_box(); B.append((m, b)); k = len(B) - 1
        for i in range(int(b[0] // cell), int(b[3] // cell) + 1):
            for j in range(int(b[1] // cell), int(b[4] // cell) + 1): G.setdefault((i, j), []).append(k)
    lo = np.min([(p['T'][:, :3, 3]).min(0) for p in L if len(p['T'])], 0) - 6; hi = np.max([(p['T'][:, :3, 3]).max(0) for p in L if len(p['T'])], 0) + 6
    window = m3.Manifold.cube(tuple(hi - lo)).translate(tuple(lo))
    for p in S.p:
        if is_(p, names) or not is_(p, keep_out): continue
        s = solid(p)
        for T in p['T'].astype(float):
            m = s.transform(T[:3].tolist()); b = m.bounding_box()
            if all(b[i] < hi[i] and b[3 + i] > lo[i] for i in range(3)):
                m = m ^ window if max(b[3] - b[0], b[4] - b[1]) > 30 else m
                [put(q) for q in ([m] if max(b[3] - b[0], b[4] - b[1]) <= 30 else m.decompose())]
    base = [solid(p) for p in L]; new = [[] for _ in L]; order = sorted(((float(T[2, 3]), i, k) for i, p in enumerate(L) for k, T in enumerate(p['T'])))
    for _, i, k in order:
        T = L[i]['T'][k].astype(float); done = False
        for shrink in range(5):
            m = base[i].transform(T[:3].tolist()); b = m.bounding_box(); near = {q for a in range(int(b[0] // cell), int(b[3] // cell) + 1) for c in range(int(b[1] // cell), int(b[4] // cell) + 1) for q in G.get((a, c), ())}
            near = [B[q] for q in near if B[q][1][0] < b[3] and B[q][1][3] > b[0] and B[q][1][1] < b[4] and B[q][1][4] > b[1] and B[q][1][2] < b[5] + lift and B[q][1][5] > b[2] - drop]
            def hit(dz):
                q = m.translate((0, 0, dz)); return any(nb[2] < b[5] + dz and nb[5] > b[2] + dz and (q ^ n).volume() > least for n, nb in near)
            if hit(0.):
                up = next((d for d in np.arange(.15, lift + .01, .15) if not hit(d)), None)
                if up is None: T[:3, :3] *= .82; small += 1; continue
                a, c = up - .15, up
            else:
                dn = next((d for d in np.arange(.2, drop + .01, .2) if hit(-d)), None)
                if dn is None: break                                     # nothing below it: it would have fallen through
                a, c = -dn, -dn + .2
            while c - a > tol: h = (a + c) / 2; a, c = (h, c) if hit(h) else (a, h)
            T[2, 3] += c; put(m.translate((0, 0, c))); new[i].append(T); done = True; break
        out += not done
    for p, n in zip(L, new): p['T'] = np.array(n, p['T'].dtype).reshape(-1, 4, 4) if n else p['T'][:0]
    S.p = [p for p in S.p if len(p['T'])]
    if not quiet: print(f'  heap: {n0} lumps, {n0 - out} lie, {out} left out, {small} times made smaller')
