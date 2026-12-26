#!/usr/bin/env python
"""Does any moving piece come too near to anything? The check makes its own pairs, nobody chooses them.     . ~/shop/env.sh; python slot.py geo python allpairs.py [--write-poses F] [--planted] [--jobs n] [--step 1]
Every piece that hangs on a moving node (rods, pistons, valves, gear, reverse, driving and carrying wheels) against every other piece of the engine that does not move with it, all sections, both sides, solids against solids.
Positions: every --step degree of the crank at five settings of the reverse, and the whole travel of the reverse in steps of 1/100 radian at 12 places of the crank. At a position a pair is measured when the boxes of the two come within NEAR of each other; a pair whose two pieces stand to each other as they stood before is not measured twice.
Every pair of kinds nearer than NEAR must stand in bearing.json: what bears by design (how deep the two solids may share space, as drawn), or what runs with a smaller room than NEAR (how much must be left). Any other is a fault. A rule names two kinds, a reason (why) and where the reason stands (from: drawing, or the joint's rule); a rule for a whole section, or one that meets nothing, is an error. A rule on pieces of other owners says who confirmed it (confirmed); until then, and where nobody could judge (not_judged), the pair is NOT JUDGED and the check does not pass.
Prints how many pairs were tried and which moving pieces came near nothing. Not in it: play and wear (gearcheck.py --worn), the engine truck in a curve (turncheck.py), springs giving way under the engine.
--worn puts every joint at the end of its play by the limits of 1916 (push() in gearcheck.py says which and what is assumed; carrying wheels go sideways as the drivers do), every combination of signs, at the positions of --step 30 and the travel of the reverse at 12 places. Pairs that bear by design are left out, for there wear is the play itself; between all others 1/32 in must be left.
--part K/N works out one share of the positions, --join puts the shares together and judges; every share must rest on the same files.
--planted adds pieces that no rule knows, each struck at a few positions only: a check that does not name them is worthless."""
import os, sys, json, pickle, hashlib, argparse, subprocess, collections, fnmatch, math, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pick, layout as L, gearcheck as G, manifold3d as m3
def one_thread():
    "manifold starts as many threads as it sees processors, in every worker: on a large computer they stood in each other's way. It counts once, at its first work: let it count one"
    k = os.sched_getaffinity(0); os.sched_setaffinity(0, {min(k)}); a = m3.Manifold.sphere(1., 200); (a ^ a.translate((.5, 0, 0))).volume(); os.sched_setaffinity(0, k)
NEAR = .125; CARRY = ('wheels_trk1', 'wheels_trk2', 'wheels_trl', 'wheels_tnd1', 'wheels_tnd2', 'wheels_tnd3', 'wheels_tnd4'); TRAVEL = [round(float(a), 3) for a in np.linspace(G.ARMS[0], G.ARMS[-1], 69)]; KEPT = os.environ.get('ALL_POSES')
def positions(step): return [(arm, d) for arm in G.ARMS for d in range(0, 360, step)] + [(arm, d) for arm in TRAVEL if arm not in G.ARMS for d in range(0, 360, 30)]
def raw_poses(Q):
    R = []
    for i in range(0, len(Q), 60): R += json.loads(subprocess.run(['node', os.path.join(HERE, 'turn.mjs')] + [v for arm, d in Q[i:i + 60] for v in (str(d), f'a{arm}')], capture_output=True, text=True, check=True).stdout)
    return {f'{a}|{d}': o for (a, d), o in zip(Q, R)}
def mats(o):
    ps = {k: L._mat((v[0], L.NODES[k][1], v[1], v[2])) for k, v in o.items() if k in L.NODES and isinstance(v, list)}; ps['counter_spring'] = L.pose('counter_spring') @ np.diag([o['spring_k'], 1., 1., 1.]); t = -math.radians(o['deg'])
    for w in ('wheels_drv1', 'wheels_drv2', 'wheels_drv3'): ps[w] = L._mat((L.NODES[w][0], 0., 40., t))
    for w in CARRY: ps[w] = L._mat((L.NODES[w][0], 0., L.NODES[w][2], t))
    return ps
class Set:
    def __init__(s, folder, plants=()):
        s.S = S = pick.Pieces(None, os.path.join(HERE, folder)); s.id = list(S.id); s.kind = [q.split('#')[0] for q in S.id]; s.node = list(S.node); s.M = {}; s.lo, s.hi = np.array(S.lo), np.array(S.hi); s.inv = {n: np.linalg.inv(L.pose(n)) for n in set(s.node) if n}
        for nm, m in plants: b = np.array(m.bounding_box()); s.M[len(s.id)] = m; s.id.append(nm + '#0'); s.kind.append(nm); s.node.append(''); s.lo = np.vstack([s.lo, b[:3]]); s.hi = np.vstack([s.hi, b[3:]])
        s.mv = [i for i, n in enumerate(s.node) if n]; s.corner = {}
        for i in s.mv: b = np.array(s.solid(i).bounding_box()); s.corner[i] = np.array([[x, y, z, 1.] for x in b[[0, 3]] for y in b[[1, 4]] for z in b[[2, 5]]])
        s.side = np.where((s.lo + s.hi)[:, 1] < 0, 'right', 'left')
    def solid(s, i):
        if i not in s.M:
            V, F = s.S.mesh(i); n = s.node[i]
            if n: q = s.inv[n]; V = V @ q[:3, :3].T + q[:3, 3]
            m = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32))); s.M[i] = m if not m.is_empty() else None
        return s.M[i]
SIGNS = list(__import__('itertools').product((-1, 1), repeat=5))
def pushed(ps, c):
    "three sets of poses: as pushed; main rod on its pin with the room of the print; piston rod held in front by piston and shoe"
    base = G.push(ps, c)
    for w in CARRY: M = np.array(base[w]); M[1, 3] += c[0] * G.WHEEL; base[w] = M
    return base, G.push(ps, c, brass=True), G.push(ps, c, tail=True)
def run(job):
    if WORN: return run_worn(job)
    s, Q, O = CTX; I = np.eye(4); R = {}; seen = {}; tried = set(); met = set(); lo, hi = s.lo.copy(), s.hi.copy(); mv = np.array(s.mv); C = np.array([s.corner[i] for i in s.mv]); still = np.ones(len(s.id), bool); still[mv] = False; rank = np.full(len(s.id), -1); rank[mv] = np.arange(len(mv)); empty = set()
    for q in job:
        ps = mats(O[f'{Q[q][0]}|{Q[q][1]}']); W = np.array([ps[s.node[i]] for i in s.mv]); c = np.einsum('nij,nkj->nki', W, C)[:, :, :3]; lo[mv], hi[mv] = c.min(1), c.max(1); a, b = lo[mv].min(0) - NEAR, hi[mv].max(0) + NEAR; pool = np.where(((lo <= b) & (hi >= a)).all(1))[0]; pl, ph = lo[pool], hi[pool]; rel = {}; put = {}
        for i in s.mv:
            for j in pool[((pl <= hi[i] + NEAR) & (ph >= lo[i] - NEAR)).all(1)]:
                ni, nj = s.node[i], s.node[j]
                if ni == nj or (nj and j < i): continue
                if (ni, nj) not in rel: rel[ni, nj] = np.linalg.inv(ps[nj]) @ ps[ni] if nj else ps[ni]
                T = rel[ni, nj]; tried.add((i, j)); k = (i, j, T[:3].round(4).tobytes())
                if k in seen: continue
                seen[k] = 1; A, B = s.solid(i), s.solid(j)
                if A is None or B is None: empty.add(s.id[i] if A is None else s.id[j]); continue
                if (i, nj) not in put: put[i, nj] = A.transform(T[:3]); put[i, nj].num_tri()          # moved once a position, not once a pair
                X = put[i, nj]; g = X.min_gap(B, NEAR + .001)
                if g >= NEAR: continue
                met.add(i); met.add(j); deep = 0.; at = None
                if g < 1e-5:
                    Y = X ^ B; v = Y.volume()
                    if v > 1e-7: deep = 2 * v / Y.surface_area(); at = Y.bounding_box(); at = (np.append((np.array(at[:3]) + at[3:]) / 2, 1) @ (ps[nj].T if nj else I))[:3].round(1).tolist()
                key = (*sorted((s.kind[i], s.kind[j])), str(s.side[i])); e = R.get(key)
                if e is None: e = R[key] = dict(gap=9., deep=0., n=0)
                e['n'] += 1
                if g < e['gap']: e.update(gap=g, gap_at=[*Q[q]], gap_ids=[s.id[i], s.id[j]])
                if deep > e['deep']: e.update(deep=deep, deep_at=[*Q[q]], deep_ids=[s.id[i], s.id[j]], place=at)
    return R, tried, met, empty
def run_worn(job):
    s, Q, O = CTX; R = {}; seen = set(); tried = set(); met = set(); mv = np.array(s.mv); C = np.array([s.corner[i] for i in s.mv]); lo, hi = s.lo.copy(), s.hi.copy()
    for q in job:
        p0 = mats(O[f'{Q[q][0]}|{Q[q][1]}'])
        for c in SIGNS:
            P = pushed(p0, c); W = np.array([P[0][s.node[i]] for i in s.mv]); k = np.einsum('nij,nkj->nki', W, C)[:, :, :3]; lo[mv], hi[mv] = k.min(1) - .1, k.max(1) + .1; a, b = lo[mv].min(0), hi[mv].max(0); pool = np.where(((lo <= b) & (hi >= a)).all(1))[0]; pl, ph = lo[pool], hi[pool]; rel = {}; put = {}
            for i in s.mv:
                for j in pool[((pl <= hi[i]) & (ph >= lo[i])).all(1)]:
                    ni, nj = s.node[i], s.node[j]
                    if ni == nj or (nj and j < i) or tuple(sorted((s.kind[i], s.kind[j]))) in BEARS: continue
                    w = 1 if {ni[:-2], nj[:-2]} == {'mainrod', 'ecc_crank'} or {ni[:7], nj} == {'mainrod', 'wheels_drv2'} else 2 if (ni.startswith('piston') and not nj and s.lo[j][0] > 184) else 0
                    if (ni, nj, w) not in rel: rel[ni, nj, w] = np.linalg.inv(P[w][nj]) @ P[w][ni] if nj else P[w][ni]
                    T = rel[ni, nj, w]; tried.add((i, j)); key = (i, j, T[:3].round(4).tobytes())
                    if key in seen: continue
                    seen.add(key); A, B = s.solid(i), s.solid(j)
                    if A is None or B is None: continue
                    if (i, nj, w) not in put: put[i, nj, w] = A.transform(T[:3]); put[i, nj, w].num_tri()
                    g = put[i, nj, w].min_gap(B, G.LEFT + .001)
                    if g >= G.LEFT: continue
                    met.add(i); met.add(j); e = R.setdefault((*sorted((s.kind[i], s.kind[j])), str(s.side[i])), dict(gap=9., deep=0., n=0)); e['n'] += 1
                    if g < e['gap']: e.update(gap=g, gap_at=[*Q[q], *c], gap_ids=[s.id[i], s.id[j]])
    return R, tried, met, set()
WORN = False; BEARS = set()
def merge(parts):
    R, tried, met, empty = {}, set(), set(), set()
    for r, t, m, z in parts:
        tried |= t; met |= m; empty |= z
        for k, e in r.items():
            o = R.setdefault(k, dict(gap=9., deep=0., n=0)); o['n'] += e['n']
            if e['gap'] < o['gap']: o.update({q: e[q] for q in ('gap', 'gap_at', 'gap_ids')})
            if e['deep'] > o['deep']: o.update({q: e[q] for q in ('deep', 'deep_at', 'deep_ids', 'place')})
    return R, tried, met, empty
MINE = ('rods', 'cylinders', 'valvegear')
def wrong(rules):
    o = []
    for q in rules:
        nm = f"{q.get('a')} | {q.get('b')}"
        if not q.get('why') or not (q.get('from') or q.get('not_judged')): o.append(nm + ': no reason, or not where it stands')
        if ('deep' in q) + ('room' in q) + bool(q.get('not_judged')) != 1: o.append(nm + ': one of deep, room, not_judged')
        for k in (q.get('a', ''), q.get('b', '')):
            sec, _, name = k.partition('/')
            if '*' in sec or len(name.replace('*', '').strip()) < 4: o.append(nm + ': a rule names two kinds, not a section')
    return o
def judge(R, rules):
    hit = collections.Counter(); bad = []; ok = []
    for (a, b, sd), e in sorted(R.items()):
        r = next((n for n, q in enumerate(rules) for x, y in ((a, b), (b, a)) if fnmatch.fnmatchcase(x, q['a']) and fnmatch.fnmatchcase(y, q['b'])), None); q = rules[r] if r is not None else None
        if r is not None: hit[r] += 1
        why = 'NOT DECLARED' if q is None else 'NOT JUDGED: ' + q['why'] if q.get('not_judged') else 'NOT JUDGED: waits for the owner\'s word' if any(k.split('/')[0] not in MINE for k in (a, b)) and not q.get('confirmed') else f"TOO DEEP, {q['deep']} is declared" if 'deep' in q and e['deep'] > q['deep'] else f"TOO NEAR, {q['room']} must be left" if 'room' in q and e['gap'] < q['room'] else ''
        (bad if why else ok).append((a, b, sd, e, why, q))
    return bad, ok, [q for n, q in enumerate(rules) if not hit[n]]
def plants():
    B = lambda x, y, z, dx, dy, dz: m3.Manifold.cube((dx, dy, dz), True).translate((x, y, z))
    return [('planted/square end on the strip of the guide, left', B(105.45, 47.7, 47.9, 4.4, .3, 2.6)), ('planted/bar over the reach arm, met between two settings only', PL['arm']), ('planted/peg beside the front side rod', PL['rod'])]
PL = {}
def plant_places(s, O):
    "two thin bars where a moving piece really passes: the skin of the reach arm at a setting that is none of the five, and the lowest place of the right front side rod"
    i = s.id.index('valvegear/reverse shaft arm, lifting and reach arm in one#0'); arm = TRAVEL[8]; X = s.solid(i).transform(mats(O[f'{arm}|0'])['reverse_shaft'][:3]); b = X.bounding_box(); PL['arm'] = m3.Manifold.cube((.1, .6, .1), True).translate(((b[0] + b[3]) / 2 + 0, 0, 0)); Y = X ^ m3.Manifold.cube((99, 99, .1)).translate((0, -99, 90.)); c = Y.bounding_box(); PL['arm'] = m3.Manifold.cube((.1, .6, .1), True).translate((c[3] - .04, (c[1] + c[4]) / 2, 90.05))
    i = s.id.index('rods/front side rod#0'); q = min(range(0, 360, 5), key=lambda d: s.solid(i).transform(mats(O[f'{G.ARMS[0]}|{d}'])[s.node[i]][:3]).bounding_box()[2]); X = s.solid(i).transform(mats(O[f'{G.ARMS[0]}|{q}'])[s.node[i]][:3]); b = X.bounding_box(); Y = X ^ m3.Manifold.cube((99, 99, .05)).translate((b[0], -99, b[2])); c = Y.bounding_box(); PL['rod'] = m3.Manifold.cube((.5, .5, .5), True).translate(((c[0] + c[3]) / 2, (c[1] + c[4]) / 2, b[2] - .23))
def print_of(folder):
    "one mark over everything a share rests on: solids, rules, this check and what it reads"
    h = hashlib.sha256()
    for f in sorted(os.path.join(HERE, folder, q) for q in os.listdir(os.path.join(HERE, folder)) if q.endswith('.npz')) + [os.path.join(HERE, q) for q in ('bearing.json', 'allpairs.py', 'gearcheck.py', 'layout.py', 'pick.py', 'turn.mjs')]: h.update(open(f, 'rb').read())
    return h.hexdigest()[:16]
def main():
    global CTX, WORN, BEARS; ap = argparse.ArgumentParser(); ap.add_argument('--write-poses'); ap.add_argument('--planted', action='store_true'); ap.add_argument('--worn', action='store_true'); ap.add_argument('--quick', action='store_true', help='30 positions only, to see what comes near; proves nothing'); ap.add_argument('--jobs', type=int, default=1); ap.add_argument('--step', type=int, default=1); ap.add_argument('--folder', default='raw'); ap.add_argument('--part', help='K/N: only the Kth of N equal shares of the positions, kept in a file; judges nothing'); ap.add_argument('--join', nargs='+', help='the files of all N shares: puts them together and judges'); a = ap.parse_args()
    if a.write_poses: return json.dump(raw_poses(positions(1)), open(a.write_poses, 'w'))
    one_thread(); WORN = a.worn; Q = positions(30 if WORN else a.step); Q = [(m, d) for m in G.ARMS for d in range(0, 360, 60)] if a.quick else Q; N = len(Q); sk, sn = map(int, a.part.split('/')) if a.part else (1, 1); assert 1 <= sk <= sn; Q = Q[sk - 1::sn]; O = {} if a.join else json.load(open(KEPT)) if KEPT else raw_poses(positions(1) if a.planted else Q); s = Set(a.folder)
    if a.planted:
        plant_places(s, O); P = plants(); s = Set(a.folder, P); keep = {s.node[i] for i in s.mv if s.kind[i] in ('valvegear/reverse shaft arm, lifting and reach arm in one', 'rods/crosshead body', 'rods/front side rod')}; s.mv = [i for i in s.mv if s.node[i] in keep]
    for i in range(len(s.id)): s.solid(i) if s.node[i] else None
    rules = json.load(open(os.path.join(HERE, 'bearing.json')))['rules'] if os.path.exists(os.path.join(HERE, 'bearing.json')) else []; CTX = (s, Q, O); jobs = [range(len(Q))]
    if WORN: K = sorted(set(s.kind)); BEARS = {tuple(sorted((x, y))) for q in rules if 'deep' in q for x in fnmatch.filter(K, q['a']) for y in fnmatch.filter(K, q['b'])}
    kind = ['worn' if WORN else 'new', a.step, a.quick, N, print_of(a.folder)]
    if a.join:
        P_ = [pickle.load(open(f, 'rb')) for f in a.join]; ks = sorted(p['k'] for p in P_); assert len({p['n'] for p in P_}) == 1 and ks == list(range(1, P_[0]['n'] + 1)), f'shares {ks} are not all of them, once each'
        assert all(p['kind'] == kind for p in P_), 'a share was worked out on other files, or another way'; got = [p['got'] for p in P_]; print(f'put together from {len(P_)} shares, all on the same files')
    elif a.jobs > 1:
        import multiprocessing as mp
        H = 4 if WORN else 24; jobs = [range(k, min(k + H, len(Q))) for k in range(0, len(Q), H)]
        with mp.get_context('fork').Pool(a.jobs) as p:
            got = []; t0 = time.time()
            for n, g in enumerate(p.imap_unordered(run, jobs, 1)):
                got.append(g)
                if n % max(1, len(jobs) // 20) == 0: print(f'  {n + 1} of {len(jobs)} parts, {time.time() - t0:.0f} s', flush=True)
    else: got = [run(j) for j in jobs]
    R, tried, met, empty = merge(got)
    if a.part: pickle.dump(dict(k=sk, n=sn, kind=kind, got=(R, tried, met, empty)), open(f"allpairs_{kind[0]}_{sk}of{sn}.pkl", 'wb')); print(f'allpairs, share {sk} of {sn}: {len(Q)} of {N} positions kept, {len(tried)} pairs tried; judges nothing'); return 0
    if WORN:
        known = set(tuple(sorted(v[:2])) for v in G.KNOWN.values()); L_ = sorted(R.items(), key=lambda t: t[1]['gap']); nk = [t for t in L_ if t[0][:2] in known]; print(f'worn: {len(Q)} positions by {len(SIGNS)} ways to push, {len(tried)} pairs tried, {len(BEARS)} pairs of kinds left out because they bear; {len(L_)} come nearer than {G.LEFT} in, {len(nk)} of them known')
        for (x, y, sd), e in L_: print(f"  {x} | {y}, {sd}: {e['gap']:.4f} in, {e['n']} places, {e['gap_at']} {e['gap_ids']}" + ('  known, printed against printed' if (x, y) in known else ''))
        json.dump(dict(rows=[dict(a=k[0], b=k[1], side=k[2], known=k[:2] in known, **e) for k, e in L_]), open(os.path.join(HERE, 'allpairs_worn.json'), 'w'), indent=1); print('allpairs, worn: ' + ('clear' if not L_ else f'NOT PASSED: {len(nk)} known, {len(L_) - len(nk)} others')); return 0 if not L_ else 1
    bad, ok, idle = judge(R, rules)
    if a.planted:
        good = True
        for nm, _ in P:
            h = [e for e in bad if nm in e[:2] and e[4] == 'NOT DECLARED']; f = bool(h) and all(x[3]['n'] < len(Q) / 4 for x in h); good &= f; print(f"planted: {nm[8:]}: " + (f"found, {h[0][0] if h[0][1] == nm else h[0][1]}, first of {h[0][3]['n']} positions {h[0][3]['gap_at']}" if f else 'NOT FOUND'))
        print('allpairs, planted: ' + ('all found' if good else 'NOT PASSED')); return 0 if good else 1
    T = collections.Counter(); alone = collections.Counter(); of = {i for p in tried for i in p}
    for i in s.mv: T[s.kind[i]] += 1; alone[s.kind[i]] += i not in of
    print(f'{len(s.id)} pieces, {len(s.mv)} of them move, {len(Q)} positions; {len(tried)} pairs of pieces tried, {len(R)} pairs of kinds and sides nearer than {NEAR} in; {len(ok)} declared in bearing.json')
    print(f'moving pieces that came near nothing, so no pair was tried: {sum(alone.values())}: ' + (', '.join(f'{k} {v}' for k, v in sorted(alone.items()) if v) or 'none'))
    if empty: print('NO SOLID, not measured:', ', '.join(sorted(empty)))
    print('\nbears or runs by design:'); w = {}
    for x, y, sd, e, _, q in ok: print(f"  {x} | {y}, {sd}: " + (f"shares {e['deep']:.4f} deep, {q.get('deep', 0)} allowed" if 'deep' in q else f"{e['gap']:.3f} left, {q['room']} asked") + f"; {q['why']}")
    nj = sum(t[4].startswith('NOT JUDGED') for t in bad); print(f'\n{len(bad) - nj} FAULTS, {nj} NOT JUDGED:'); [print(f"  {x} | {y}, {sd}: {e['gap']:.4f} in, {e['deep']:.4f} deep, {e['n']} places measured, {e.get('deep_at') or e['gap_at']} {e.get('place') or ''} {e.get('deep_ids') or e['gap_ids']}  {why}") for x, y, sd, e, why, q in sorted(bad, key=lambda t: (-t[3]['deep'], t[3]['gap']))]
    err = wrong(rules) + [f"{q['a']} | {q['b']}: met nothing" for q in idle]; print(f'\n{len(err)} ERRORS in bearing.json' + ''.join('\n  ' + e for e in err)); good = not bad and not empty and not err
    json.dump(dict(about='Made by dense/allpairs.py. Not built in metal.', pieces=len(s.id), moving=len(s.mv), positions=len(Q), pairs=len(tried), near=NEAR, ok=good, alone={k: v for k, v in alone.items() if v}, rows=[dict(a=x, b=y, side=sd, fault=why, rule=q and q['why'], **e) for x, y, sd, e, why, q in bad + ok]), open(os.path.join(HERE, 'allpairs.json'), 'w'), indent=1); print('allpairs' + (', QUICK, proves nothing' if a.quick else '') + ': ' + ('clear' if good else 'NOT PASSED')); return 0 if good else 1
if __name__ == '__main__': sys.exit(main())
