#!/usr/bin/env python
"""Counts the whole machine: every dense/out/*.npz in one table, open or empty solids named, totals and date written to BUILD.md.   . ~/shop/env.sh; python assemble.py"""
import os, sys, json, time, collections, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit, layout
def closed(F):
    "every edge is used once in each direction"
    if not len(F): return False
    e = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]).astype(np.int64); n = int(F.max()) + 1; a = np.sort(e[:, 0] * n + e[:, 1]); b = np.sort(e[:, 1] * n + e[:, 0]); return bool((a == b).all())
def main(P=None, say=True, rep=None, folder='out'):
    t0 = time.time(); S = collections.OrderedDict((s, dict(n=0, kinds=set(), stored=0, drawn=0, bad=[], tags=collections.Counter(), when=None)) for s in layout.SUBS); lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    import finish; nofin = [0, set()]; load = [0, set()]
    for p in P or kit.load_all():
        q = S.setdefault(p['sub'], dict(n=0, kinds=set(), stored=0, drawn=0, bad=[], tags=collections.Counter(), when=None)); n = len(p['T']); fin = bool(finish.of(p['sub'] + '/' + p['name'])); nm = p['sub'] + '/' + p['name']; e = nofin if fin else load if finish.load(nm) else None; part = e is None
        if e: e[0] += n; e[1].add(nm)
        q['n'] += n * part; part and q['kinds'].add(p['name']); q['stored'] += len(p['F']); q['drawn'] += len(p['F']) * n; q['tags'][p['tag']] += n * part
        if not n or not len(p['F']): q['bad'].append(p['name'] + ': empty')
        elif not p.setdefault('closed', closed(p['F'])) if 'closed' not in p else not p['closed']: q['bad'].append(p['name'] + ': open')
        elif not np.isfinite(p['T']).all() or not np.isfinite(p['V']).all(): q['bad'].append(p['name'] + ': broken numbers')
        else:
            a, b = p['V'].min(0), p['V'].max(0); K = np.array([[x, y, z, 1] for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]); W = np.einsum('kij,cj->kci', p['T'], K)[..., :3]; lo, hi = np.minimum(lo, W.min((0, 1))), np.maximum(hi, W.max((0, 1)))
            c = W.mean(1); far = (c[:, 0] > 310) | (c[:, 0] < -690) | (np.abs(c[:, 1]) > 75) | (c[:, 2] < -3) | (c[:, 2] > 200)
            if far.any(): q['bad'].append(f"{p['name']}: {int(far.sum())} outside the engine's space, first at {np.round(c[far][0]).astype(int).tolist()}")
    L = ['| subsystem | pieces | kinds | triangles stored | drawn |', '|---|---:|---:|---:|---:|'] + [f"| {s} | {q['n']:,} | {len(q['kinds'])} | {q['stored']:,} | {q['drawn']:,} |" for s, q in S.items()]
    tot = [sum(q[k] for q in S.values()) for k in ('n', 'stored', 'drawn')]; L.append(f"| **all** | **{tot[0]:,}** | **{sum(len(q['kinds']) for q in S.values()):,}** | **{tot[1]:,}** | **{tot[2]:,}** |"); tags = sum((q['tags'] for q in S.values()), collections.Counter())
    miss = [s for s, q in S.items() if not q['n']]; bad = [f'{s}: {b}' for s, q in S.items() for b in q['bad']]
    txt = f"# The dense machine, counted\n\n{time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}, by `python assemble.py` from the files in `dense/{folder}`{' (the frozen set of the final pictures, checksums in FROZEN.txt)' if folder == 'frozen' else ''}. A piece is one closed solid in its place; a rivet put in 300 places counts 300 times. Not counted: {nofin[0]:,} bits of finish of {len(nofin[1])} kinds, such as paint, lettering, marks and films, and {load[0]:,} pieces of load of {len(load[1])} kinds: coal, ash, clinker, water, sand, oil (finish.json).\n\n" + '\n'.join(L) + '\n\nSizes come from: ' + ', '.join(f'{k} {v:,}' for k, v in tags.most_common()) + ' pieces.\n' + (f"\nNot delivered yet: {', '.join(miss)}.\n" if miss else '') + (f'\nBox around it all: {np.round(lo).astype(int).tolist()} to {np.round(hi).astype(int).tolist()} in.\n' if tot[0] else '') + ('\nTo mend:\n' + '\n'.join('- ' + b for b in bad) + '\n' if bad else '\nEvery solid is closed and inside the engine\'s space.\n' if tot[0] else '')
    def still(rep):          # what fitcheck.py still finds
        X = rep['passes']; F = rep['floats']; E = rep.get('openends', []); R = []
        for q in S:
            x = [e for e in X if e['a'].startswith(q + '/') or e['b'].startswith(q + '/')]; R.append(f"| {q} | {rep['pieces'].get(q, 0):,} | {len(x)} | {sum(e['n'] for e in x)} | {round(max([e['depth'] for e in x], default=0), 2)} | {sum(e['n'] * e['times'] for e in F if e['sub'] == q)} | {sum(1 for e in E if e['sub'] == q)} |")
        return f'''| subsystem | pieces | kinds of overlap | places | deepest, in (1 = one or more) | loose pieces | pipe ends in the air |
|---|---:|---:|---:|---:|---:|---:|
''' + '\n'.join(R) + f"\n| **all** (an overlap between two subsystems counts once here) | **{sum(rep['pieces'].values()):,}** | **{len(X)}** | **{sum(e['n'] for e in X)}** | | **{sum(e['n'] * e['times'] for e in F)}** | **{len(E)}** |\n"
    if rep: txt += f'''
## What is still wrong

Judged by `fitcheck.py` on the same files, whole machine, in the pose of the photograph. An overlap is two solids that share more than 0.05 cu in and 2 % of the smaller one, or more than 3 cu in. Bolts, rivets and pins in their holes, tight fits under 1/4 in deep (bushes, gaskets, unions, lagging) and loose coal are not counted, so undrilled holes under fastenings do not show here. A loose piece comes within 0.1 in of nothing. Other crank positions were not judged.

''' + still(rep)
    f = os.path.join(HERE, 'turn.json'); R = json.load(open(f)) if folder == 'frozen' and os.path.exists(f) else {}
    if 'wheels' in R:
        txt += f'''
## Turned over

By `turncheck.py` on the same files. Every wheel set was swept through a whole turn, at every angle. {'Rods, crossheads, valves and valve gear were placed at ' + str(R['n']) + ' positions of the crank, both sides, reverse full forward; positions between them, and other settings of the reverse, were not judged.' if 'gear' in R else 'Rods, crossheads, valves and valve gear were not turned in this check.'}

- Pieces standing 0.2 in or more in the path of a wheel set: {len(R['wheels'])} kinds, {sum(e['n'] for e in R['wheels'])} places.''' + ''.join(f"\n  - {e['piece']}, {e['n']} places, {e['depth']} in deep, in {e['wheel']} at {e['at']}" for e in R['wheels'][:12])
        if 'gear' in R:
            B = [e for e in R['gear'] if not e['steady']]; txt += f"\n- Blows between moving pieces, or of a moving piece on a standing one (shared volume over 0.02 cu in): {len(B)} kinds in {R['pairs']:,} measured pairs. {len(R['gear']) - len(B)} more kinds overlap by the same amount all the way round: joints drawn too tight." + ''.join(f"\n  - {e['a']} and {e['b']} ({e['side']}), {e['volume']} cu in, {e['thick']} in thick, crank at {e['worst']:g} degrees" for e in B[:15])
            txt += "\n- The checker was tried on planted blocks: it found one between the spokes, one 1 in inside the tread, one in the axle and one under the main rod's big end, and stayed silent on three that stood clear."
            txt += "\n- The valve gear was changed once more after the frozen set. Its builder's own check of that last build (right side, 36 positions, three settings of the reverse; details in MOTION.md) reports one contact: at full forward gear the seat of the counterbalance spring enters its coils."
        if 'swing' in R: txt += f"\n- Engine truck frame moved sideways by 1, 2 and 3 in (assumed; the real travel is not known to us). The swing bolster and centre plate stay with the engine's centre pin and are left out; whether the frame clears them was not judged. First contact at {min((e['shift'] for e in R['swing']), default='none')} in, {len(R['swing'])} kinds." + ''.join(f"\n  - from {e['shift']:g} in: {e['a']} and {e['b']}, {e['volume']} cu in" for e in R['swing'][:14])
        txt += '\n'
    f = os.path.join(HERE, 'fit_after.json')
    if folder == 'frozen' and os.path.exists(f):
        N = json.load(open(f)); ch = [k for k in N['files'] if rep and N['files'][k] != rep['files'].get(k)]
        txt += f'''
## After the picture

The part files as they stood in `dense/out` after the last mending, judged the same way. Changed since the frozen set: {', '.join(f"{k} (saved {N['files'][k]} UTC)" for k in ch) or 'nothing'}. The pictures and the page do not show these changes. {'Every solid is closed.' if not N.get('bad') else 'Open or empty solids: ' + ', '.join(N['bad']) + '.'}

''' + still(N) + ''.join(f'\n- {q}' for q in N.get('notes', [])) + ('\n' if N.get('notes') else '')
    open(os.path.join(HERE, 'BUILD.md'), 'w').write(txt); say and print(txt, f'{time.time() - t0:.1f} s'); return tot[0]
if __name__ == '__main__': main()
