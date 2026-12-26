#!/usr/bin/env python
"""What a changed engine gets wrong.  Each case gets its own machine.json with one or more figures changed and nothing else; then the same checks run on it as on the real one:
     fit_check.py                    what touches nothing, what stands in something else
     check_motion.py --quick         the same with the engine turned
     every solid against the as-built one: made again to another size, only moved, or left alone
   python variants_fit.py [case ...]        writes variants_fit.json.   About ten minutes a case, two at a time."""
import sys, os, json, re, shutil, subprocess, tempfile, time, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CASES = {'as_built': {}, 'bore_29': {'cylinder.bore': 29}, 'stroke_30': {'cylinder.stroke': 30}, 'drivers_72': {'wheels.driver_d': 72}, 'tubes_240': {'boiler.tube_len': 240}, 'all_four': {'cylinder.bore': 25.5, 'cylinder.stroke': 30, 'wheels.driver_d': 76, 'boiler.tube_len': 216}}
TABLE = r'''
import sys, json, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, 'cad/src'); import assembly, params, kit; P = assembly.setup(params.load()); out = {}
for f in assembly.GROUPS:
    for n in f(P):
        if n.twin or n.name.startswith(('coal', 'fine_', 'cylinder_R_section')): continue
        c = {}
        for p in list(n.parts) + [q for q in n.inst if q['shape'] is not None]:
            m = p['mat']; i = c.get(m, 0); c[m] = i + 1; b = p['shape'].bounding_box(); a = p.get('pts') or []
            out[f'{n.name}/{m}#{i}'] = dict(v=kit.volume(p['shape']), size=[b.size.X, b.size.Y, b.size.Z], at=[float(x) + float(y) for x, y in zip((b.min.X, b.min.Y, b.min.Z), n.pivot)], n=len(a), p0=[float(x) for x in a[0][:3]] if len(a) else None)
json.dump(out, open('table.json', 'w'))
'''
def one(case):
    t = time.time(); d = tempfile.mkdtemp(prefix='engine_'); os.makedirs(d + '/cad'); os.symlink(HERE + '/src', d + '/cad/src'); shutil.copy(ROOT + '/fit_check.py', d); shutil.copy(HERE + '/check_motion.py', d + '/cad'); open(d + '/table.py', 'w').write(TABLE); M = json.load(open(ROOT + '/machine.json'))
    for k, v in CASES[case].items():
        q = M; *h, l = k.split('.')
        for s in h: q = q[s]
        if isinstance(q[l], dict): q[l]['v'] = v
        else: assert l in q; q[l] = v
    json.dump(M, open(d + '/machine.json', 'w')); env = dict(os.environ, OMP_NUM_THREADS='1'); r = {}
    # the sources find machine.json two folders above themselves, so they must be copied, not linked
    os.remove(d + '/cad/src'); shutil.copytree(HERE + '/src', d + '/cad/src')
    for tag, c in (('table', ['table.py']), ('fit', ['fit_check.py']), ('motion', ['cad/check_motion.py', '--quick'])):
        p = subprocess.run([sys.executable, *c], cwd=d, env=env, capture_output=True, text=True); r[tag] = p.returncode if p.returncode in (0, 2) else p.stderr[-600:]; print(f'  {case} {tag} {r[tag]} {time.time() - t:.0f} s', flush=True)
    rd = lambda f: json.load(open(f)) if os.path.exists(f) else None; out = case, dict(ran=r, table=rd(d + '/table.json'), fit=rd(d + '/fit_check.json'), motion=rd(d + '/cad/motion_check.json')); shutil.rmtree(d); return out
base = lambda k: re.sub(r"['@].*", '', k); side = lambda k: re.sub(r'_[RL](?=/)', '', base(k))
def pairs(L): 
    o = {}
    for x in L: v, a, b = (x[0], x[1], x[2]) if not isinstance(x[0], str) else (x[2], x[0], x[1]); k = tuple(sorted((side(a), side(b)))); o[k] = max(o.get(k, 0), v)
    return o
def main():
    pick = [a for a in sys.argv[1:] if a in CASES] or list(CASES); pick = ['as_built'] + [c for c in pick if c != 'as_built']
    with ThreadPoolExecutor(2) as ex: res = dict(ex.map(one, pick))
    A = res['as_built']; F0, M0 = pairs(A['fit']['shared_volume']), pairs(A['motion']['pairs']); out = {}
    for c in pick[1:]:
        R = res[c]; T0, T = A['table'], R['table']; S = collections.defaultdict(set)
        if T:
            for k in sorted(set(T0) | set(T)):
                n = k.split('#')[0]
                if k not in T or k not in T0: S['count changed'].add(n); continue
                a, b = T0[k], T[k]; big = max(abs(x - y) for x, y in zip(a['size'], b['size'])) > .01 or abs(a['v'] - b['v']) > 1e-3 * a['v'] or a['n'] != b['n']; mv = max(abs(x - y) for x, y in zip(a['at'] + (a['p0'] or []), b['at'] + (b['p0'] or []))) > .01
                S['made to another size' if big else 'moved' if mv else 'left alone'].add(n)
        new = lambda B, L: [[round(v - B.get(k, 0), 1), *k] for k, v in sorted(pairs(L).items(), key=lambda t: -(t[1] - B.get(t[0], 0))) if v - B.get(k, 0) > 1]
        out[c] = dict(change=CASES[c], ran=R['ran'], **{k: sorted(v) for k, v in S.items()}, loose=[[g['solids'][:6], g['gap_in']] for g in R['fit']['loose']] if R['fit'] else None, held_only_by_moving_parts=[g['solids'][:6] for g in R['fit']['held_only_by_moving_parts']] if R['fit'] else None,
            new_overlap_standing=new(F0, R['fit']['shared_volume']) if R['fit'] else None, new_overlap_turning=new(M0, R['motion']['pairs']) if R['motion'] else None); q = out[c]
        print(f"{c}: {len(q.get('made to another size', []))} surfaces remade, {len(q.get('moved', []))} moved, {len(q.get('left alone', []))} left alone; loose {q['loose']}; only on moving parts {q['held_only_by_moving_parts']}; {len(q['new_overlap_standing'] or [])} new overlaps standing {(q['new_overlap_standing'] or [])[:12]}; {len(q['new_overlap_turning'] or [])} new turning {(q['new_overlap_turning'] or [])[:12]}", flush=True)
    json.dump(dict(_='made by variants_fit.py; cubic inches more than as built, over 1; turning = six crank angles, four gear settings', **out), open(HERE + '/variants_fit.json', 'w'), indent=1)
if __name__ == '__main__': main()
