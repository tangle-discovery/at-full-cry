"""The solved engine against the Altoona plant, worst miss first; nothing here was fitted to these runs, but the resistance of tubes, bed and ash pan comes from physics/boiler.mjs, fitted on L1s runs.
Test 4059 (K4s, 240 rpm, 38 %, nozzle with four projections): analysis/vincent1938_altoona.csv.  The class has no printed card known to us: test 3847 is an E6s (120 rpm, 38.1 %; 23.5 x 26 in, 12 in valve, clearance 10.4 % where ours is 7.9): the shape of a card, not her own.
  python plant.py 240 SERIES.npz [RUN_FOLDER] | 120 SERIES.npz      RUN_FOLDER: its pictures, for the pressure in the exhaust passage"""
import sys, os, glob, csv, json, numpy as np, turns as tn, engine3d as e
HERE = os.path.dirname(os.path.abspath(__file__)); PSI, ATM = 6894.757, 101325.; AT = lambda f: next(q for q in (HERE + '/plant_data/' + os.path.basename(f), HERE + '/../' + f) if os.path.exists(q))          # plant_data: copies sent with a job
def table(f): L = [q for q in open(AT(f)) if q[0] != '#']; return list(csv.DictReader(L))
def show(rows): [print(f'{n:52s} plant {m:10.2f}   solved {c:10.2f}   {100 * (c / m - 1):+6.1f} %') for n, m, c in sorted(rows, key=lambda q: -abs(q[2] / q[1] - 1))]
def p240(f, run=None):
    D, st, info = tn.read(f); R = tn.turns(f)[0]; ok, d = tn.second(R, st['rpm']); r = R[-1]; k = r['turn'] - 1; T = 60 / st['rpm']; i = (D['t'] >= k * T) & (D['t'] <= (k + 1) * T * 1.00001); t = D['t'][i]; mean = lambda v: float(np.trapezoid(v, t) / (t[-1] - t[0])); q = next(z for z in table('analysis/vincent1938_altoona.csv') if z['test'] == '4059'); w = lambda k: float(q[k])
    print(info['note'], '\nturn', r['turn'], 'repeats the one a second before' if ok else 'NOT SETTLED', d, f"power {r['hp']:.0f} hp, no figure for it printed with this test"); steam = r['steam_in_lb'] * st['rpm'] * 60; box, ps = r['draught_box_in'], -mean(D['p_tubes'][i]) / 249.09
    rows = [('steam to the engine, lb/h', w('exhaust_steam_lb_h'), steam), ('draught ahead of the diaphragm, in', w('draft_front_in'), box), ('draught behind the diaphragm, in', w('draft_back_diaphragm_in'), ps), ('draught on the fire, in', w('draft_firebox_in'), r['draught_fire_in']), ('flue gas, lb per sq ft of grate and hour', w('gas_lb_ft2_h'), mean(D['m_tubes'][i]) / .45359237 * 3600 / 70), ('draught ahead per steam squared, in per (1000 lb/h)^2 x 1000', w('draft_front_in') / w('exhaust_steam_lb_h') ** 2 * 1e9, box / steam ** 2 * 1e9)]
    if run:
        P = []; d0 = np.linspace(145, 232, 320), np.linspace(66, 182, 320); a, b = np.argmin(np.abs(d0[0] - e.X0)), np.argmin(np.abs(d0[1] - 74))
        for g in sorted(glob.glob(run + '/f*.npz')):
            z = np.load(g)
            if k * T <= z['t'] <= (k + 1) * T: P.append(np.nanmean(z['middle'][b - 4:b + 5, a - 4:a + 5, 4]))
        rows.append((f'pressure in the exhaust passage, psi absolute ({len(P)} pictures)', w('p1_psia'), float(np.mean(P)) / PSI))
    show(rows)
def p120(f):
    D, st, info = tn.read(f); R = tn.turns(f)[0]; ok, d = tn.second(R, st['rpm']); r = R[-1]; mo = e.motion(st['setting'], st['gear'])['R'][0]; print(info['note'], '\nturn', r['turn'], 'repeats the one a second before' if ok else 'NOT SETTLED', d); x = np.arange(0, 720) / 2 + st['start']; X = np.array([mo(a) for a in x]); C = [c for c in csv.DictReader(q for q in open(AT('validation/data/E6s_cards.csv')) if q[0] != '#') if c['test'] == '3847']; rows = []
    for end, nm in (('head', 'cyl_fR'), ('crank', 'cyl_bR')):
        s = (X.max() - X if end == 'head' else X - X.min()) / np.ptp(X) * 100; p = r['cards'][nm] / PSI - 14.4; dx = np.gradient(s); c = sorted((float(q['stroke_pct']), float(q['forward_psig']), float(q['back_psig'])) for q in C if q['end'] == end); m = np.array(c); u = np.linspace(2, 98, 193); L = {}
        for j, (n, k) in enumerate((('forward', dx > 0), ('back', dx < 0))): o = np.argsort(s[k]); L[n] = (np.interp(u, m[:, 0], m[:, 1 + j]), np.interp(u, s[k][o], p[k][o]))
        a = [np.mean(L['forward'][j] - L['back'][j]) for j in (0, 1)]; rows.append((f'mean pressure of the {end} end, psi (E6s 3847)', *a)); d_ = {n: L[n][1] - L[n][0] for n in L}; w = max(((abs(v[i]), n, u[i], v[i]) for n, v in d_.items() for i in range(len(u)))); print(f"{end}: rms {np.sqrt(np.mean([v ** 2 for v in d_.values()])):.1f} psi, worst {w[3]:+.1f} psi on the {w[1]} stroke at {w[2]:.0f} %; mean by quarter of the stroke, forward {[round(float(q.mean()), 1) for q in np.array_split(d_['forward'], 4)]}, back {[round(float(q.mean()), 1) for q in np.array_split(d_['back'], 4)]}")
    b = next(q for q in table('validation/data/E6s_bulletin27_runs.csv') if q['test'] == '3847'); rows.append(('steam per horsepower and hour, lb (E6s 3847)', float(b['steam_lb_ihp_h']), r['steam_in_lb'] * st['rpm'] * 60 / r['hp'])); show(rows)
if __name__ == '__main__': (p240 if sys.argv[1] == '240' else p120)(*sys.argv[2:])
