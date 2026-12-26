"""Is the port quasi-steady? Same mesh, same solver family (rhoPimpleFoam), the pressure behind the port falling and rising as fast as the running model says it does at 240 rpm (or faster), against the steady coefficient at the same instant.
  python transient.py END WAY OPENING LEVEL [RATE]     RATE: share of the inlet pressure per second; without it, the greatest found in the running model while this port is open
The motion of the valve itself is left out: its edge moves at most 2.2 m/s at 240 rpm, against steam at 150 m/s and more in the slot."""
import sys, os, json, glob, shutil, re, subprocess, numpy as np
import foam
from foam import *
import port
def go(end, way, op, level, rate=None):
    s = f'{RUN}/po_{end}_{way}_{op}_L{level}'; S = json.load(open(f'{port.HERE}/results/port_{end}_{way}_{op}_L{level}.json')); foam.SOLVER = 'rhoPimpleFoam'; case = s.replace('/po_', '/pt_'); shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/system'); shutil.copytree(s + '/constant', case + '/constant')
    psia, TF, pr = port.STATE[way]; p0 = psia * PSI; v = port.vcal(p0, (TF - 32) / 1.8 + 273.15); Ts = p0 * v / port.RS; up, dn = ('steam', 'cyl') if way == 'in' else ('cyl', 'exhaust'); W = dict(kind='wall'); rate = rate or json.load(open(port.HERE + '/results/rates.json'))[way]; lo, hi = pr[-1], pr[0]; tr = (hi - lo) / rate; th = .004; T = 2 * th + 2 * tr
    tab = [(0, lo * p0), (th, lo * p0), (th + tr, hi * p0), (2 * th + tr, hi * p0), (2 * th + 2 * tr, lo * p0), (1e9, lo * p0)]          # the steady run ended at the lowest ratio
    fields(case, {}, {'wall': W, 'wall_edge': W, up: dict(kind='ptot', p0=p0, T0=Ts, gamma=port.G, L=.1, I=.05, Uref=50.), dn: dict(kind='pout', p=lo * p0, tab=tab, T=Ts, L=.1, Uref=50.)}); src = sorted([q for q in glob.glob(s + '/[0-9]*') if os.path.basename(q) != '0'], key=lambda q: float(os.path.basename(q)))[-1]
    for q in ('p', 'U', 'T', 'k', 'omega', 'nut', 'alphat'): a = open(f'{src}/{q}', 'rb').read(); c = open(f'{case}/0/{q}', 'rb').read(); open(f'{case}/0/{q}', 'wb').write(re.sub(rb'location\s+"[^"]*";', b'location "0";', a[:a.index(b'boundaryField')], count=1) + c[c.index(b'boundaryField'):])
    system(case, T, T, lts=False, Co=4., dt=1e-6, maxDt=4e-5, outer=1, ncorr=2, funcs=flow_fn([up, dn])); of('rhoPimpleFoam', case); m, p = tail(case, 'm_' + dn), tail(case, 'p_' + dn); mu = tail(case, 'm_' + up); A = op * port.PERI * INCH ** 2
    r = np.array(sorted([(q['ratio'], q['Cd']) for q in S['points']])); g = lambda t, x: np.interp(t, m[:, 0], x); out = []
    for t in np.linspace(th * .8, T, 60): pb = g(t, p[:, 1]); q = np.interp(pb / p0, r[:, 0], r[:, 1]) * A * port.flux(p0, v, pb); out.append([float(t), float(pb / p0), float(g(t, m[:, 1])), float(-np.interp(t, mu[:, 0], mu[:, 1])), float(q)])
    o = np.array(out); up_, do = (o[:, 0] > th) & (o[:, 0] < th + tr), o[:, 0] > 2 * th + tr; full = o[:, 4].max(); res = dict(end=end, way=way, opening=op, level=level, rate_per_s=rate, seconds=T, rows=out, miss_outflow_share_of_full=[float((o[w, 2] - o[w, 4]).mean() / full) for w in (up_, do)], worst_inflow_share_of_full=float(np.abs(o[:, 3] - o[:, 4]).max() / full), whole_mass_miss=float(np.trapezoid(o[:, 2], o[:, 0]) / np.trapezoid(o[:, 4], o[:, 0]) - 1)); json.dump(res, open(f'{port.HERE}/results/transient_{end}_{way}_{op}_L{level}.json', 'w'), indent=0); return {k: v for k, v in res.items() if k != 'rows'}
if __name__ == '__main__': print(json.dumps(go(sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]) if len(sys.argv) > 5 else None)))
