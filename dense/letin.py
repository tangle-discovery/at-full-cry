"""Shapes that are made to their neighbour: what gives way to what, inside one file, said by name.
    from letin import give;  give(S, [('sash stile','window pane'), ...])     just before S.save()
Each pair (A, B): every A that shares space with a B is cut away there, as the joiner lets a pane into a sash, the smith bends a clip round its pipe, or the plater notches an angle.
It is for shallow, honest fits only.  A cut that takes more than MOST of a piece, or that breaks it in two, is printed with !! : then the shape itself is wrong and must be drawn again.
Names take * and ?.  A pair may carry a third item: the clearance in inches left round B."""
import fnmatch, collections, numpy as np, manifold3d as m3
MOST = .3
def _solid(V, F): return m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
def give(S, pairs, most=MOST, quiet=False):
    memo = {}; done = collections.Counter()
    def base(i):
        if i not in memo: memo[i] = _solid(S.p[i]['V'], S.p[i]['F'])
        return memo[i]
    def boxes(i):
        p = S.p[i]; lo, hi = p['V'].min(0), p['V'].max(0); c = (lo + hi) / 2; h = (hi - lo) / 2; T = p['T'].astype(float); m = T[:, :3, :3] @ c + T[:, :3, 3]; r = np.abs(T[:, :3, :3]) @ h; return m - r, m + r
    for q in pairs:
        A, B = q[0], q[1]; gap = q[2] if len(q) > 2 else 0.
        ia = [i for i, p in enumerate(S.p) if fnmatch.fnmatchcase(p['name'], A)]; ib = [i for i, p in enumerate(S.p) if fnmatch.fnmatchcase(p['name'], B)]
        if not ia or not ib: print(f'  !! {S.name}: give: nothing is named', A if not ia else B); continue
        bb = [(i, *boxes(i)) for i in ib]; new = {}; hits = 0
        for i in ia:
            lo, hi = boxes(i); p = S.p[i]; groups = {}
            for k, T in enumerate(p['T'].astype(float)):
                Ti = np.linalg.inv(T); rel = [(j, Ti @ S.p[j]['T'][n].astype(float)) for j, l2, h2 in bb for n in np.where((l2 < hi[k] + gap).all(1) & (h2 > lo[k] - gap).all(1))[0] if not (j == i and n == k)]
                key = tuple(sorted((j, tuple(np.round(R, 3).ravel()[:12])) for j, R in rel)); groups.setdefault(key, [rel, []])[1].append(k)
            out = []; a = base(i); v0 = a.volume(); n0 = len(a.decompose())
            for rel, ks in groups.values():
                cs = []
                for j, R in rel:
                    b = base(j).transform(R[:3].tolist())
                    if gap: b = m3.Manifold.batch_boolean([b] + [b.translate(tuple(gap * np.array(d, float))) for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))], m3.OpType.Add)
                    if (a ^ b).volume() > 2e-4: cs.append(b)
                if not cs: out.append((p, ks)); continue
                d = (a - m3.Manifold.batch_boolean(cs, m3.OpType.Add)).decompose(); big = max((x.volume() for x in d), default=0); keep = [x for x in d if x.volume() > .04 * big]; lost = 1 - sum(x.volume() for x in keep) / v0
                if not keep or lost > most or len(keep) > n0: print(f"  !! {S.name}: {p['name']} gives way to {B}: loses {100 * lost:.0f} %, {len(keep)} bodies, {len(ks)} places, near {np.round((lo[ks[0]] + hi[ks[0]]) / 2, 1).tolist()}")
                if not keep: out.append((p, ks)); continue
                g = (keep[0] if len(keep) == 1 else m3.Manifold.batch_boolean(keep, m3.OpType.Add)).to_mesh(); out.append((dict(p, V=np.array(g.vert_properties[:, :3], np.float32), F=np.array(g.tri_verts, np.int32)), ks)); hits += len(ks); done[p['name']] += len(ks)
            if len(out) > 1 or out[0][0] is not p: new[i] = [dict(e, T=p['T'][ks]) for e, ks in out]
        if new: S.p = [e for i, p in enumerate(S.p) for e in new.get(i, [p])]; memo.clear()
        elif not quiet: print(f'  .. {S.name}: give: {A} meets no {B}, nothing to cut')
    return done
def drop(S, A, others, least=1e-5):
    "leave out every A (a nail, a lump) that would stand in one of the others"
    ot = [(i, k) for i, p in enumerate(S.p) if any(fnmatch.fnmatchcase(p['name'], o) for o in others) for k in range(len(p['T']))]; n = 0; memo = {}
    def world(i, k):
        p = S.p[i]
        if i not in memo: memo[i] = _solid(p['V'], p['F'])
        return memo[i].transform(p['T'][k].astype(float)[:3].tolist())
    def bb(i, k): p = S.p[i]; W = p['V'] @ p['T'][k][:3, :3].T.astype(float) + p['T'][k][:3, 3]; return W.min(0), W.max(0)
    ob = [(i, k, *bb(i, k)) for i, k in ot]; olo = np.array([q[2] for q in ob]); ohi = np.array([q[3] for q in ob])
    for a, p in enumerate(S.p):
        if not fnmatch.fnmatchcase(p['name'], A): continue
        keep = []
        for k in range(len(p['T'])):
            lo, hi = bb(a, k); m = [ob[j] for j in np.where((olo < hi).all(1) & (ohi > lo).all(1))[0] if ob[j][0] != a]
            if not any((world(a, k) ^ world(i, n_)).volume() > least for i, n_, _, _ in m): keep.append(k)
        n += len(p['T']) - len(keep); p['T'] = p['T'][keep]
    S.p = [p for p in S.p if len(p['T'])]; return n
def relieve(S, As, foreign, seat, gap=.03, deep=1.5, most=MOST, chip=.04, read=None):
    """The back of a casting is hollowed over what stands on the plate it is bolted to (stay caps, rivet heads) or bedded to a curved jacket: pieces of OTHER files, 'sub/name' with * and ?, read from dense/raw.
    seat: the way from the casting to the plate, None for the piece's own -z; every hollow is carried on that far (deep), so that the casting can still be put straight on.  gap: clearance round the head"""
    import kit
    P = [p for p in (read or (lambda n: kit.load_all(n, kit.RAW)))(sorted({f.split('/')[0] for f in foreign})) if any(fnmatch.fnmatchcase(p['sub'] + '/' + p['name'], f) for f in foreign)]
    d = None if seat is None else np.array(seat, float) / np.linalg.norm(seat); new = []; n = 0; Q = [(p, T.astype(float), *(lambda W: (W.min(0), W.max(0)))(p['V'] @ T[:3, :3].T.astype(float) + T[:3, 3])) for p in P for T in p['T']]
    for p in S.p:
        if not any(fnmatch.fnmatchcase(p['name'].strip(), a) for a in As): new.append(p); continue
        a = _solid(p['V'], p['F'])
        for T in p['T'].astype(float):
            w = a.transform(T[:3].tolist()); b = np.array(w.bounding_box()); cs = []
            if seat is None: d = -T[:3, 2] / np.linalg.norm(T[:3, 2])
            for q, R, lo, hi in Q:
                if (lo > b[3:] + gap).any() or (hi < b[:3] - gap).any(): continue
                s = _solid(q['V'], q['F']).transform(R[:3].tolist())
                if (s ^ w).volume() < 2e-4: continue
                if (hi - lo).max() < 6: s = m3.Manifold.batch_hull([s.translate(tuple(gap * np.array(e, float))) for e in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))] + [s.translate(tuple(d * deep))])
                else: s = m3.Manifold.batch_boolean([s, s.translate(tuple(-d * gap)), s.translate(tuple(d * .1))], m3.OpType.Add)
                cs.append(s)
            if not cs: new.append(dict(p, T=np.array([T], np.float32))); continue
            c = sorted((w - m3.Manifold.batch_boolean(cs, m3.OpType.Add)).decompose(), key=lambda x: -x.volume()); keep = [x for x in c if x.volume() > chip * c[0].volume()]; lost = 1 - sum(x.volume() for x in keep) / w.volume(); n += 1
            print(f"  {'!!' if lost > most or len(keep) > len(a.decompose()) else '--'} {S.name}: {p['name'].strip()} relieved over {len(cs)}: loses {100 * lost:.0f} %, {len(keep)} bodies")
            g = m3.Manifold.batch_boolean(keep, m3.OpType.Add).transform(np.linalg.inv(T)[:3].tolist()).to_mesh(); new.append(dict(p, V=np.array(g.vert_properties[:, :3], np.float32), F=np.array(g.tri_verts, np.int32), T=np.array([T], np.float32)))
    S.p = new; return n
FAST = ('*nut', '*bolt', '*screw', '*bolt head', '*nut, *')
def spot(S, hosts=('*',), skip=(), gap=.04, up=1.0, most=.2, least=1e-4, fast=FAST):
    """Spot faces.  Every casting or forging gives way to the head of the bolt, or to the nut, that sits on it, as the facing bar does: a round seat as wide as the corners, open outward for `up` inches.
    A fastening of kit.py has its seat at z = 0 of its own frame and its head or nut above it; only that part cuts.  The shank's hole is bored by fitup.py."""
    m = lambda n, P: any(fnmatch.fnmatchcase(n.strip(), a) for a in P); C = []; new = []; tot = collections.Counter(); bad = collections.defaultdict(list)
    for p in S.p:
        if not m(p['name'], fast) or m(p['name'], ('*union nut',)): continue
        V = p['V']; r = np.hypot(V[:, 0], V[:, 1]); a = V[:, 2] > .02
        if not a.any() or V[:, 2].max() > 3 or r[a].max() > 2.5 or np.abs(V[a, :2].min(0) + V[a, :2].max(0)).max() > .1: continue      # drawn off its own axis: a pair of clip bolts in one frame
        R = float(r[a].max()); h = float(V[a, 2].max()); c = m3.Manifold.cylinder(h + up, R + gap, R + gap, 28); tip = _solid(V, p['F']).trim_by_plane((0, 0, 1), .004)
        for T in p['T'].astype(float):
            q = c.transform(T[:3].tolist()); b = np.array(q.bounding_box()); C.append((b, q, tip, T, p['name']))
    if not C: return tot
    B = np.array([c[0] for c in C])
    for p in S.p:
        if m(p['name'], fast) or not m(p['name'], hosts) or m(p['name'], tuple(skip) + ('*stud', '*rivet', '*washer', '*chain*')): new.append(p); continue
        a = _solid(p['V'], p['F']); n0 = len(a.decompose()); keep = []
        for k, T in enumerate(p['T'].astype(float)):
            w = a.transform(T[:3].tolist()); b = np.array(w.bounding_box()); cs = [C[i] for i in np.where((B[:, :3] < b[3:]).all(1) & (B[:, 3:] > b[:3]).all(1))[0]]
            cs = [c for c in cs if (c[2].transform(c[3][:3].tolist()) ^ w).volume() > least]
            if not cs: keep.append(k); continue
            d = sorted((w - m3.Manifold.batch_boolean([c[1] for c in cs], m3.OpType.Add)).decompose(), key=lambda x: -x.volume()); g = [x for x in d if x.volume() > .02 * d[0].volume()] if d else []; lost = 1 - sum(x.volume() for x in g) / w.volume()
            if not g or lost > most or len(g) > n0: bad[(p['name'].strip(), ', '.join(sorted({c[4].strip() for c in cs})), f'{100 * lost:.0f} %, {len(g)} bodies')].append(np.round((b[:3] + b[3:]) / 2, 1).tolist()); keep.append(k); continue
            tot[p['name'].strip()] += 1; M = m3.Manifold.batch_boolean(g, m3.OpType.Add).transform(np.linalg.inv(T)[:3].tolist()).to_mesh(); new.append(dict(p, V=np.array(M.vert_properties[:, :3], np.float32), F=np.array(M.tri_verts, np.int32), T=np.array([T], np.float32)))
        if keep: new.append(dict(p, T=p['T'][keep]))
    for (a, b, c), l in bad.items(): print(f'  !! {S.name}: {a} not spot-faced for {b}: would lose {c}; {len(l)} places, first near {l[0]}')
    S.p = new; print(f'  -- {S.name}: {sum(tot.values())} pieces of {len(tot)} kinds spot-faced'); return tot
