"""Gathers the reduced results into coef.json, which running.mjs reads: port coefficients by opening and pressure ratio both ways, nozzle and jet; and prints every mesh step.  python reduce.py
Where a finer mesh was solved for one opening, the coarse values of the other openings are corrected by the same ratio, and it says so."""
import json, glob, os, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = lambda f: json.load(open(f)); P = [R(f) for f in glob.glob(H + '/results/port_*.json')]; out = dict(cd={}, notes=[])
def gci(f1, f2, r, p=2.): return 3. * abs(f2 / f1 - 1) / (r ** p - 1)          # two meshes, order taken as 2 (wide safety factor 3, Roache)
for way in ('in', 'out'):
    Q = [p for p in P if p['way'] == way and p['end'] == 'front']; op = sorted({p['opening'] for p in Q}); lv0 = min((p['level'] for p in Q), default=None); T = {p['opening']: p for p in Q if p['level'] == lv0}; fix = []
    for p in Q:
        if p['level'] > lv0 and p['opening'] in T: a = T[p['opening']]; r = (p['cells'] / a['cells']) ** (1 / 3); k = [x['Cd'] / y['Cd'] for x, y in zip(p['points'], a['points'])]; print('port', way, p['opening'], 'cells', a['cells'], '->', p['cells'], 'Cd ratio', np.round(k, 3), 'GCI %', [round(100 * gci(x['Cd'], y['Cd'], r), 1) for x, y in zip(p['points'], a['points'])]); fix.append((p['level'], np.mean(k)))
    f = max(fix)[1] if fix else 1.
    if not T: continue
    op = sorted(T); pr = np.array([[q['ratio'] for q in T[h]['points']] for h in op]); cd = np.array([[q['Cd'] for q in T[h]['points']] for h in op]) * f; o = np.argsort(pr[0]); out['cd'][way] = dict(op=op, pr=[round(float(x), 4) for x in pr[:, o].mean(0)], cd=[[round(float(x), 4) for x in r[o]] for r in cd], mesh_correction=float(f)); print(way, 'openings', op, 'ratios', out['cd'][way]['pr']); [print('  ', h, r) for h, r in zip(op, out['cd'][way]['cd'])]
    for p in P:
        if p['way'] == way and p['end'] == 'back' and p['opening'] in T: print('  back end', p['opening'], [round(q['Cd'], 3) for q in p['points']], 'front', [round(q['Cd'], 3) for q in T[p['opening']]['points']])
J = json.loads(subprocess.check_output(['node', H + '/jet.mjs'])); lug = [j for j in J if j['nozzle'] == 'lug']; best = {}
for j in lug:
    if j['test'] not in best or j['level'] > best[j['test']]['level']: best[j['test']] = j
for j in sorted(J, key=lambda j: (j['nozzle'], j['test'], j['level'])): print(j)
if best: v = list(best.values()); out.update(jetEff=float(np.mean([j['jetEff'] for j in v])), cdNoz=float(np.mean([j['cdNoz'] for j in v])), jet_cases=v)
if {'in', 'out'} <= set(out['cd']) and best: json.dump(out, open(H + '/coef.json', 'w'), indent=0); print('coef.json written: jetEff %.3f cdNoz %.3f' % (out['jetEff'], out['cdNoz']))
else: print('NOT written: a table is still missing')
