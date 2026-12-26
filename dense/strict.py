#!/usr/bin/env python
"""Every two pieces that share space in the finished machine (dense/out), bolts included: exact shared volume of the two solids.
    . ~/shop/env.sh; python strict.py             all; the last line says how many undeclared pairs are left; exit 1 if there is one
    python strict.py frame,drivers               only pairs with a piece of these
    python strict.py plain                       the same without quick.py and without the cache: every near pair is summed (some minutes)
fitup.py has cut every declared joint before, so a pair found here is a fault of a shape, or a joint nobody declared in joints.json. Each subsystem's list: ~/render/fit/strict_<sub>.txt, all of them in strict.json.
Limits: the pose of the photograph; under .001 cu in is rounding; quick.py leaves out a shared skin thinner than .0002 in."""
import os, sys, json, time, pickle, collections, numpy as np, kit, pick, fitup, finish
LEAST = .001; D = os.path.expanduser('~/render/fit'); CF = os.path.join(D, 'strict.pkl')
def run(subs=None, jobs=None, plain=False, say=lambda *a: None):
    "pieces, {(i, j): what they share}"
    try: C = pickle.load(open(CF, 'rb')); assert C['ver'] == fitup.VER and not plain
    except Exception: C = dict(ver=fitup.VER, axis={}, pair={})
    fitup.G['plain'] = plain; S = pick.Pieces(folder=kit.OUT); H, X = fitup.pairs(S, C, jobs or int(os.environ.get('FIT_JOBS', 4)), say)
    if not plain: pickle.dump(C, open(CF + f'.{os.getpid()}', 'wb'), protocol=5); os.replace(CF + f'.{os.getpid()}', CF)
    return S, {k: r for k, r in X.items() if r['v'] > LEAST and (not subs or S.sub[k[0]] in subs or S.sub[k[1]] in subs)}
def main():
    t = time.time(); a = [q for q in sys.argv[1:] if q != 'plain']; subs = set(a[0].split(',')) if a else None; os.makedirs(D, exist_ok=True); S, X = run(subs, plain='plain' in sys.argv, say=print)
    name = [f'{x}/{y}' for x, y in zip(S.sub, S.name)]; skin = [k for k in X if finish.lies(name[k[0]], name[k[1]]) or finish.lies(name[k[1]], name[k[0]])]; real = sum(finish.part(n) for n in name); carried = sum(bool(finish.load(n)) for n in name)
    X = {k: r for k, r in X.items() if k not in set(skin)}          # paint, marks and films (finish.json) may lie in the skin of the piece they are on, and in nothing else
    try: J = json.load(open(os.path.join(kit.OUT, 'joined.json'))); why = {q: [k, f'the hole is cut, but the head stands {h:.2f} in deep in the metal: raise it, or give the piece a spot face'] for a, b, k, h in J['heads'] for q in ((a, b), (b, a))}; why.update({q: w for a, b, w, _ in J['refused'] for q in ((a, b), (b, a))})
    except Exception: why = {}
    K = {}
    for (i, j), r in X.items():
        a, b = sorted((i, j), key=lambda q: S.id[q].split('#')[0]); e = K.setdefault((S.id[a].split('#')[0], S.id[b].split('#')[0]), dict(n=0, most=0., places=[], moves=False)); e['n'] += 1; e['places'].append((r['v'], S.id[a], S.id[b])); e['moves'] |= S.node[a] != S.node[b]
        if r['v'] > e['most']: e['most'] = r['v']; T = S.T[i]; e.update(at=(T[:3, :3] @ ((r['lo'] + r['hi']) / 2) + T[:3, 3]), thick=2 * r['v'] / r['skin'], pct=100 * r['v'] / min(r['va'], r['vb']), why=why.get((S.id[i], S.id[j])))
    L = sorted(K.items(), key=lambda q: -q[1]['most']); by = collections.Counter(); kinds = collections.Counter()
    for (a, b), e in L:
        for s in {a.split('/')[0], b.split('/')[0]}: by[s] += e['n']; kinds[s] += 1
    json.dump([dict(a=a, b=b, finish=bool(finish.of(a) or finish.of(b)), n=e['n'], most=round(e['most'], 4), sum=round(sum(p[0] for p in e['places']), 4), thick=round(e['thick'], 4), at=np.round(e['at'], 1).tolist(), why=e['why'], moves=bool(e['moves'])) for (a, b), e in L], open(os.path.join(D, 'strict.json'), 'w'), indent=0); all_ = sorted(set(S.sub))
    for s in all_ if not subs else sorted(subs & set(all_)):
        o = [f'{s}: {by[s]} pairs of pieces share space and no joint is declared ({kinds[s]} kinds). Worst first; place in inches, engine frame. Counted for both owners when the two are of different files.', 'Mend the shape. If it really is a joint, tell the owner of joints.json what kind.', '']
        for n, ((a, b), e) in enumerate([q for q in L if s in (q[0][0].split('/')[0], q[0][1].split('/')[0])], 1):
            P = e['at']; o += [f"{n:3d}. {a}  <->  {b}" + (f"  ({e['n']} places)" if e['n'] > 1 else '') + ('  MOVES' if e['moves'] else '') + ('  FINISH lying in a piece that is not its host' if finish.of(a) or finish.of(b) else ''), f"     {e['most']:.3f} cu in, {e['pct']:.0f} % of the smaller, {e['thick']:.3f} in thick, at {np.round(P, 1).tolist()}" + (f"; as a {e['why'][0]}: {e['why'][1]}" if e['why'] else ''), '     ' + ', '.join(f"{x} | {y.split('/', 1)[1]}" for _, x, y in sorted(e['places'], reverse=True)[:4])]
        bad = [(a, b, w) for (a, b), w in why.items() if a < b and w and w[1].startswith('it would') and s in (a.split('/')[0], b.split('/')[0])]
        if bad: o += ['', f'Fastenings refused because the cut would spoil the piece ({len(bad)} pairs; they are among the pairs above, unless under .001 cu in):'] + [f'  {a} | {b}: as a {w[0]}, {w[1]}' for a, b, w in sorted(bad)]
        f = os.path.join(D, f'strict_{s}.txt'); open(f + '.part', 'w').write('\n'.join(o) + '\n'); os.replace(f + '.part', f)
    print(f'{real} parts, {carried} pieces of load, {len(name) - real - carried} bits of finish, {len(skin)} of these in the skin of their host; {time.time() - t:.0f} s. Undeclared pairs by subsystem (a pair between two counts in both):'); [print(f'  {s:14s}{by[s]:7d} pairs {kinds[s]:5d} kinds') for s in all_ if by[s]]
    if not subs: import owners; owners.write()
    print(f"{len(X)} undeclared pairs left ({len(K)} kinds), {sum(r['v'] for r in X.values()):.1f} cu in"); return 1 if X else 0
if __name__ == '__main__': sys.exit(main())
