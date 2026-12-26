#!/usr/bin/env python
"""Does anything strike when the engine turns?   . ~/shop/env.sh; python slot.py geo python turncheck.py [--folder out] [--n 72] [--arm ANGLE]
1. Wheels.  The space a wheel set sweeps in a whole turn is drawn as radius against width (0.1 in cells); every piece that does not turn with it is laid into the same drawing.  This covers every angle, not only some.
2. Rods, crossheads, pistons, valves and valve gear, both sides, at --n even positions of the crank (72: every 5 degrees, so 285, 315 and 345 too) with the reverse in one place (full forward by default): the exact shared volume of every two pieces that move against each other or against what stands.
3. The engine truck, without its swing bolster, against everything else, 1 in and 2 in over, at the place a 12 degree curve needs (curvecheck.py: 2.8 in) and with the flange play added (3.25); turned and dropped as the swing links make it. Whether the real links let her go so far is not printed: the travel is reckoned from the curve.
Poses: turn.mjs and MOTION.md; the list of moving nodes is pose.json's, and a node missing on either side stops the check with its name.  A joint drawn a hair too tight shares the same volume at every position; it is listed apart from a true blow, which comes and goes.
Writes ~/render/fit/turn.txt and dense/turn.json."""
import sys, os, re, json, math, time, argparse, subprocess, collections, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit, layout as L, fitcheck as F, manifold3d as m3
def solid(p):
    if 'm' not in p: p['m'] = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(p['V'], np.float32), tri_verts=np.ascontiguousarray(p['F'], np.uint32)))
    return p['m']
def spread(V, Fc, per, rng, top):
    "points all over a skin, about one to each `per` square inches"
    T = V[Fc]; a = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) / 2; k = int(min(top, max(60, a.sum() / per))); i = rng.choice(len(Fc), k, p=a / a.sum()); r = rng.random((k, 2)); f = r.sum(1) > 1; r[f] = 1 - r[f]; return np.vstack([T[i, 0] + (T[i, 1] - T[i, 0]) * r[:, :1] + (T[i, 2] - T[i, 0]) * r[:, 1:], V])
def wheels(M, say):
    from scipy import ndimage; rng = np.random.default_rng(5); C = .1; out = []; P = [p for q in M.sub.values() for p in q]
    for w in sorted({p['node'] for p in P if (p['node'] or '').startswith('wheels_')}):
        x0, _, z0 = L.NODES[w][:3]; mine = [p for p in P if p['node'] == w]; R = max(np.hypot(W[:, 0] - x0, W[:, 2] - z0).max() for p in mine for W in (p['V'] @ T[:3, :3].T + T[:3, 3] for T in p['T'])); G = np.zeros((int(R / C) + 4, int(140 / C)), bool)
        for p in mine:
            Q = spread(p['V'], p['F'], .006, rng, 3000000)
            for T in p['T']: W = Q @ T[:3, :3].T + T[:3, 3]; G[(np.hypot(W[:, 0] - x0, W[:, 2] - z0) / C).astype(int), ((W[:, 1] + 70) / C).astype(int)] = True
        G = ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(G, 2), iterations=1))[2:-2, 2:-2]
        for y in np.where(G.any(0))[0]:          # the axle is solid down to its middle
            b = int(G[:, y].argmax()); G[:b, y] |= b < 8 / C
        D = ndimage.distance_transform_edt(np.vstack([np.repeat(G[:1], 40, 0), G]))[40:] * C; hits = {}
        for p in P:
            if p['node'] == w or p['loose'] or (p['node'] or '').startswith(('mainrod', 'siderod', 'ecc', 'union', 'comb', 'wheels_')): continue
            S = None
            for T, lo, hi in zip(p['T'], p['lo'], p['hi']):
                if hi[0] < x0 - R or lo[0] > x0 + R or hi[2] < z0 - R or lo[2] > z0 + R: continue
                S = spread(p['V'], p['F'], .04, rng, 60000) if S is None else S; W = S @ T[:3, :3].T + T[:3, 3]; r = (np.hypot(W[:, 0] - x0, W[:, 2] - z0) / C).astype(int); y = ((W[:, 1] + 70) / C).astype(int); k = (r < len(G)) & (y >= 0) & (y < G.shape[1])
                if not k.any(): continue
                d = np.where(k, D[np.minimum(r, len(G) - 1), np.clip(y, 0, G.shape[1] - 1)], 0); b = int(d.argmax())
                if d[b] < .2: continue
                rr = float(np.hypot(W[b, 0] - x0, W[b, 2] - z0)); e = hits.setdefault((p['sub'], p['name']), dict(wheel=w, piece=p['sub'] + '/' + p['name'], n=0, depth=0., at=None)); e['n'] += 1
                if d[b] > e['depth']: e.update(depth=round(float(d[b]), 1), at=np.round(W[b], 1).tolist(), radius=round(rr, 1))
        out += hits.values(); say(f'  {w}: {len(hits)} kinds stand in its path', flush=True)
    return sorted(out, key=lambda e: -e['depth'])
def poses(n, arm):
    a = [v for i in range(n) for v in (str(360 * i / n), f'a{arm}')]; R = []
    for o in json.loads(subprocess.run(['node', os.path.join(HERE, 'turn.mjs')] + a, capture_output=True, text=True, check=True).stdout):
        ps = {k: L._mat((v[0], L.NODES[k][1], v[1], v[2])) for k, v in o.items() if k in L.NODES and isinstance(v, list)}
        ps['counter_spring'] = L.pose('counter_spring') @ np.diag([o['spring_k'], 1., 1., 1.])          # it changes length, not place (MOTION.md)
        for w in ('wheels_drv1', 'wheels_drv2', 'wheels_drv3'): ps[w] = L._mat((L.NODES[w][0], 0., 40., -math.radians(o['deg'])))
        want = {k for k in json.load(open(os.path.join(HERE, 'pose.json'))) if not k.startswith(('wheels_trk', 'wheels_trl', 'wheels_tnd'))}          # carrying wheels turn on their own; part 1 sweeps them
        if want ^ set(ps): sys.exit(f'turncheck: nodes of pose.json without a pose from turn.mjs: {sorted(want - set(ps))}; poses for nodes not in pose.json: {sorted(set(ps) - want)}. Nothing was tested.')
        R.append((o['deg'], ps))
    return R
def gear(M, n, arm, say, minutes=60):
    P = [p for q in M.sub.values() for p in q if not p['loose']]; R = poses(n, arm); known = R[0][1]; lost = sorted({p['node'] for p in P if p['node'] and p['node'] not in known and not p['node'].startswith(('wheels_trk', 'wheels_trl', 'wheels_tnd'))})
    if lost: sys.exit(f'turncheck: pieces hang on nodes that pose.json does not know: {lost}. Nothing was tested.')
    I = [(p, T, p['node'] if p['node'] in known else '') for p in P for T in p['T']]; mv = np.array([bool(k) for _, _, k in I]); rest = {k: np.linalg.inv(L.pose(k)) for k in known}; U = {}; hits = {}; done = {}; cnt = 0
    lo = np.array([p['lo'][k] for p in P for k in range(len(p['T']))]); hi = np.array([p['hi'][k] for p in P for k in range(len(p['T']))]); m0 = np.where(mv)[0]; wheel = np.array([k.startswith('wheels_') for _, _, k in I])
    t1 = time.time(); order = sorted(range(n), key=lambda i: (0 if i * 4 % n == 0 else 1 if i % 2 == 0 else 2, i)); R = [R[i] for i in order]; did = 0          # quarters first, then between them: if time runs out the turn is still covered evenly
    for deg, ps in R:
        if time.time() - t1 > minutes * 60: say(f'  time is up: only {did} of {n} positions were tried'); break
        did += 1; t0 = time.time(); W = [T if not k else ps[k] @ rest[k] @ T for _, T, k in I]; lo, hi = lo.copy(), hi.copy()
        for i in m0: p = I[i][0]; u = U.get(id(p)); u = U.setdefault(id(p), F.hull(p['V']) if len(p['V']) > 60 else p['V']) if u is None else u; w = u @ W[i][:3, :3].T + W[i][:3, 3]; lo[i], hi[i] = w.min(0), w.max(0)
        for i in m0[~wheel[m0]]:
            h = np.where((lo < hi[i] - .01).all(1) & (hi > lo[i] + .01).all(1))[0]
            for j in h:
                a, b = I[i], I[j]
                if a[2] == b[2] or (mv[j] and not wheel[j] and j < i): continue
                r = np.linalg.inv(W[j]) @ W[i]; key = (i, j, r[:3].round(3).tobytes())
                if key not in done:
                    cnt += 1; X = solid(a[0]).transform(r[:3]) ^ solid(b[0]); v = X.volume(); done[key] = (v, None) if v < .02 else (v, [float(c) for c in X.bounding_box()])
                v, bb = done[key]
                if v < .02: continue
                k = (a[0]['sub'] + '/' + a[0]['name'], b[0]['sub'] + '/' + b[0]['name'], 'left' if W[i][1, 3] > 0 else 'right'); e = hits.setdefault(k, dict(a=k[0], b=k[1], side=k[2], at_deg=[], volume=0., vols=[])); e['at_deg'].append(deg); e['vols'].append(v)
                if v > e['volume']: c = W[j][:3, :3] @ ((np.array(bb[:3]) + bb[3:]) / 2) + W[j][:3, 3]; e.update(volume=round(v, 3), thick=round(min(bb[3 + q] - bb[q] for q in range(3)), 2), at=np.round(c, 1).tolist(), worst=deg)
        say(f'  crank at {deg:g}: {cnt} pairs measured so far, {len(hits)} kinds meet; {time.time() - t0:.0f} s', flush=True)
    for e in hits.values(): d = sorted(set(e['at_deg'])); e['positions'] = len(d); per = len(e['vols']) / len(d); e['steady'] = len(d) == did and min(e['vols']) > .5 * max(e['vols']); e['at_deg'] = d; del e['vols']
    return sorted(hits.values(), key=lambda e: (e['steady'], -min(e['thick'], 1) * e['volume'] ** .5)), cnt, did
STAY = re.compile(r'swing bolster|domed seat|steel disc under|lower swing link pin', re.I); LINKS = re.compile(r'^swing link$')          # the links tilt: curvecheck.py moves them rightly, here they are left out
def swing(M, say):
    P = [p for q in M.sub.values() for p in q if not p['loose'] and not (p['sub'] == 'trucks' and LINKS.search(p['name']))]; own = lambda p: p['sub'] == 'trucks' and p['hi'][:, 0].min() > 120 and not STAY.search(p['name']) and not re.search(r'staple in the frame|chain link', p['name']);          # the staple is bolted to the engine's frame, the chain hangs between: chain_reach looks at its length
             # the truck centre hangs in links and stays in its housing under the saddle
    A = [(p, k) for p in P if own(p) for k in range(len(p['T']))]; B = [(p, k) for p in P if not own(p) for k in range(len(p['T'])) if p['hi'][k][0] > 130]; bl = np.array([p['lo'][k] for p, k in B]); bh = np.array([p['hi'][k] for p, k in B]); base = set(); out = {}
    import curvecheck as C; t12 = C.poses(12., 1)[1]['truck_travel']; room = C.poses(12., 1)[1]['flange_room']
    for d, deg, ext in ((0., 0., 0.), (1., 12 / t12, 0.), (2., 24 / t12, 0.), (t12, 12., 0.), (round(t12 + room, 2), 12., room)):          # the truck as the curve turns it, moves it over and, by its swing links, lifts the engine off it; last with a flange hard on the rail as well
        for s in ((-1,) if not d else (-1, 1)):
            po = (C.T(0, s * ext, 0) @ C.poses(deg, s)[0]['truck']) if d else np.eye(4)
            for p, k in A:
                c = np.array([[x, y, z, 1] for x in (p['lo'][k][0], p['hi'][k][0]) for y in (p['lo'][k][1], p['hi'][k][1]) for z in (p['lo'][k][2], p['hi'][k][2])]) @ po.T; l, h = c[:, :3].min(0), c[:, :3].max(0)
                for j in np.where((bl < h - .01).all(1) & (bh > l + .01).all(1))[0]:
                    q, m = B[j]; T = po @ p['T'][k]; X = solid(p).transform(T[:3]) ^ solid(q).transform(q['T'][m][:3]); v = X.volume(); key = (p['name'], q['sub'] + '/' + q['name'], s)
                    if not d and v > .02: base.add(key[:2])
                    elif v > .05 and key not in out and key[:2] not in base: b = X.bounding_box(); out[key] = dict(a='trucks/' + key[0], b=key[1], side='right' if s < 0 else 'left', shift=d, volume=round(v, 2), at=[round((b[c] + b[c + 3]) / 2, 1) for c in range(3)])
        say(f'  truck {d:g} in to the side: {len(out)} kinds meet', flush=True)
    # the chain: its two end links stand where eye and staple hold them; straight, a link gives its length inside
    ln = sorted([(p['lo'][k][0], p, k) for p in P if p['sub'] == 'trucks' and p['name'] == 'safety chain link' for k in range(len(p['T'])) if p['lo'][k][1] > 0], key=lambda q: q[0]); c = [p['T'][k][:3, 3] for _, p, k in ln]; V = ln[0][1]['V']; e = np.ptp(V, 0); L1, wire = e.max(), e.min(); pitch = L1 - 2 * wire
    ends = c[0] + (c[0] - c[1]) / 2, c[-1] + (c[-1] - c[-2]) / 2; far = 0
    for s in (-1, 1):
        po = C.T(0, s * room, 0) @ C.poses(12., s)[0]['truck']; far = max(far, float(np.linalg.norm((po @ np.r_[ends[0], 1])[:3] - ends[1])))
    say(f"  safety chain: {len(c)} links of {pitch:.2f} in inside, {len(c) * pitch:.1f} in pulled straight; its ends come {far:.1f} in apart at the most: {'long enough' if far < len(c) * pitch else 'TOO SHORT'}", flush=True)
    if far >= len(c) * pitch: out['chain'] = dict(a='trucks/safety chain', b='pulled tight', side='', shift=round(t12 + room, 2), volume=0, at=[])
    return sorted(out.values(), key=lambda e: (e['shift'], -e['volume']))
def swing_selftest(M):
    "two bars beside the truck: one that it reaches at the 12 degree place and not 2 in over, one just past its furthest place. The first must be named, first at that place; the second not. Where the truck reaches is cut out of its solids, apart from the check itself"
    import curvecheck as C; t12 = C.poses(12., 1)[1]['truck_travel']; room = C.poses(12., 1)[1]['flange_room']; x0, z0 = L.NODES['wheels_trk1'][0], L.NODES['wheels_trk1'][2]; P = [p for p in M.sub['trucks'] if not p['loose'] and p['hi'][:, 0].min() > 120 and not STAY.search(p['name']) and not LINKS.search(p['name']) and not re.search(r'staple in the frame|chain link', p['name'])]
    slab = kit.box(3, 60, 5, 0, (x0, 32, z0 + 15.5)); bb = slab.bounding_box(); ok = True
    def at(po): return max([Q.bounding_box()[4] for p in P for T in p['T'] for Q in [solid(p).transform((po @ T)[:3]) ^ slab] if Q.volume() > 1e-6])
    a, b = at(C.poses(24 / t12, 1)[0]['truck']), at(C.poses(12., 1)[0]['truck']); c = at(C.T(0, room, 0) @ C.poses(12., 1)[0]['truck'])
    for what, y0, must in ((f'a bar whose face stands at |y| {(a + b) / 2:.2f}, between the truck 2 in over ({a:.2f}) and {t12:g} in over ({b:.2f})', (a + b) / 2, True), (f'a bar at |y| {c + .1:.2f}, .1 in past the furthest place', c + .1, False)):
        k = kit.box(3, 1, 5, 0, (x0, y0 + .5, z0 + 15.5)).to_mesh(); p = dict(sub='planted', name='bar', node='', loose=False, V=np.array(k.vert_properties)[:, :3], F=np.array(k.tri_verts), T=np.eye(4)[None]); p['lo'], p['hi'] = p['V'].min(0)[None], p['V'].max(0)[None]
        M.sub['planted'] = [p]; got = [e for e in swing(M, lambda *a, **k: 0) if e['b'] == 'planted/bar']; del M.sub['planted']; g = (len(got) > 0) == must and (not must or min(e['shift'] for e in got) == t12); ok &= g; print(('caught  ' if got else 'silent  ') + ('as it should' if g else 'WRONG') + f': {what}' + (f": {got[0]['a']}, first at {got[0]['shift']:g} in" if got else ''), flush=True)
    print('TRUCK SELF-TEST ' + ('passed' if ok else 'FAILED')); return ok
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--folder', default=os.path.join(HERE, 'out')); ap.add_argument('--n', type=int, default=72); ap.add_argument('--arm', type=float, default=json.load(open(os.path.join(HERE, 'pose.json')))['reverse_shaft']['rest'][3], help='angle of the reverse shaft; pose.json rest: full forward'); ap.add_argument('--minutes', type=float, default=600, help='stop the rods and gear after this long'); ap.add_argument('--part', default='wheels,gear,swing'); ap.add_argument('--out', default=os.path.expanduser('~/render/fit/turn.txt')); a = ap.parse_args(); t0 = time.time(); M = F.Machine(a.folder); M.load(); R = {}; f = os.path.join(HERE, 'turn.json')
    if os.path.exists(f) and a.part != 'wheels,gear,swing': R = json.load(open(f))
    R['files'] = {k: time.strftime('%H:%M:%S', time.gmtime(t)) for k, t in M.when.items()}
    if 'wheels' in a.part: R['wheels'] = wheels(M, print); json.dump(R, open(f, 'w'), indent=1)
    if 'swing' in a.part: good = swing_selftest(M); R['swing'] = swing(M, print); R['swing_selftest'] = good; json.dump(R, open(f, 'w'), indent=1)
    if 'gear' in a.part: R['gear'], R['pairs'], R['n'] = gear(M, a.n, a.arm, print, a.minutes); R['arm'] = a.arm; json.dump(R, open(f, 'w'), indent=1)
    X = ['The engine turned over, solids against solids.  ' + time.strftime('%H:%M UTC', time.gmtime()) + f', on the files of {os.path.basename(a.folder)}/.  Places in inches, engine frame.']
    if 'wheels' in R: X += ['', f"IN THE PATH OF THE WHEELS, every angle ({len(R['wheels'])} kinds; less than 0.2 in is not listed)"] + [f"  {e['depth']:4.1f} in deep  {e['piece']}  ({e['n']} places)  in {e['wheel']}, at {e['at']}, {e['radius']} in from the axle" for e in R['wheels']]
    if 'gear' in R:
        for t, s in ((f"RODS, CROSSHEADS AND VALVE GEAR: BLOWS, {R['n']} positions, reverse shaft at {R['arm']}, both sides, {R['pairs']} pairs measured", False), ('JOINTS DRAWN TOO TIGHT: the same overlap all the way round', True)): Y = [e for e in R['gear'] if e['steady'] == s]; X += ['', f'{t} ({len(Y)} kinds)'] + [f"  {e['volume']:7.2f} cu in, {e['thick']} in thick  {e['a']}  <->  {e['b']}  ({e['side']}), worst with the crank at {e['worst']:g}, at {e['at']}, in {e['positions']} positions" for e in Y[:80]]
    if 'swing' in R: X += ['', f"ENGINE TRUCK MOVED SIDEWAYS{'' if R.get('swing_selftest') else ', SELF-TEST NOT PASSED: THIS PROVES NOTHING'} (1, 2, 2.8 in for 12 degrees, 3.25 with the flange play; reckoned, not printed) ({len(R['swing'])} kinds)"] + [f"  from {e['shift']:g} in to the {e['side']}: {e['a']}  <->  {e['b']}, {e['volume']} cu in, at {e['at']}" for e in R['swing'][:60]]
    open(a.out, 'w').write('\n'.join(X) + '\n'); print('\n'.join(X[:60])); print(f'{time.time() - t0:.0f} s')
if __name__ == '__main__': main()
