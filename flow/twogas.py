"""Does one gas stand for steam and flue gas in the front end? The same steady blast on the same mesh with the same solver (reactingFoam, nothing burning; run in time from the converged steady field, for .25 s), once with two gases of their own molar mass and heat, once with the one gas of the engine runs (R 288, gamma 1.31, steam at the temperature that gives it its true p v).
Figure of revolution of the front end (front2d.py), test 4059.   python twogas.py two|one LEVEL [TEST]"""
import sys, json, os, shutil, re, numpy as np
import foam
from foam import *
import front, front2d as f2
def go(kind, level, test='4059', end=.25):
    foam.SOLVER = 'reactingFoam'; d, r = front.cond(test); case = f'{RUN}/tg_{kind}_L{level}'; b, k = f2.build(f2.F2[level]); n = mesh2d(case, b, axi=True); f = 2.5 / 360; T1 = front.tstar(d['p1'], d['Ts'])
    if kind == 'two': G = dict(STEAM=(18.0153, 2050., 2.42e-6, 1110.), FLUE=(28.87, 1080., 1.5e-6, 120.)); T1 *= 288. / 461.52
    else: g = front.GAS; G = {q: (g['W'], g['cp'], g['As'], g['Ts']) for q in ('STEAM', 'FLUE')}
    B = f2.common(case, d, f'table ((0 {d["ms"] * f})(1e9 {d["ms"] * f}))'); B['steam']['T'] = T1; B['tubes']['m'] = f'table ((0 {d["ma"] * f})(1e9 {d["ma"] * f}))'; B['steam']['Y'] = dict(STEAM=1., FLUE=0.); B['tubes']['Y'] = dict(STEAM=0., FLUE=1.); B['stacktop']['Y'] = dict(STEAM=.4, FLUE=.6)
    put(case, 'constant/thermophysicalProperties', 'dictionary', 'thermoType{type hePsiThermo;mixture reactingMixture;transport const;thermo hConst;energy sensibleEnthalpy;equationOfState perfectGas;specie specie;}\ninertSpecie FLUE;chemistryReader foamChemistryReader;foamChemistryFile "<constant>/reactions";foamChemistryThermoFile "<constant>/species";\n')
    put(case, 'constant/reactions', 'dictionary', 'elements (O);species (STEAM FLUE);reactions{}\n'); put(case, 'constant/species', 'dictionary', ''.join(f'{q}{{specie{{molWeight {w};}}thermodynamics{{Cp {c};Hf 0;}}transport{{mu {a * t0 ** 1.5 / (t0 + t):.4g};Pr .75;}}elements{{O 1;}}}}' for q, (w, c, a, t) in G.items() for t0 in [450. if q == 'STEAM' else 550.]) + '\n')
    put(case, 'constant/combustionProperties', 'dictionary', 'combustionModel none;\n'); put(case, 'constant/chemistryProperties', 'dictionary', 'chemistryType{solver noChemistrySolver;method standard;}\nchemistry off;initialChemicalTimeStep 1e-7;\n')
    fields(case, dict(p=ATM - 1500, T=d['Tg'], k=5., omega=500., FLUE=1.), B, species=('STEAM', 'FLUE')); system(case, end, end, lts=False, funcs=f2.funcs(), Co=3., dt=1e-7, maxDt=1e-4, outer=3, ncorr=2)
    p = case + '/system/fvSchemes'; s = open(p).read(); s = s.replace('div(phi,K)', 'div(phi,Yi_h) Gauss limitedLinear 1;div(phi,K)', 1); open(p, 'w').write(s); p = case + '/system/fvSolution'; s = open(p).read(); s = s.replace('(U|h|k|omega|epsilon|e)', '(U|h|k|omega|epsilon|e|Yi|STEAM|FLUE)'); open(p, 'w').write(s)
    of(f'mapFields {RUN}/f2_{test}_L{level} -consistent -sourceTime latestTime', case); q = open(case + '/0/T', 'rb').read(); i = q.index(b'steam', q.index(b'boundaryField')); j = q.index(b'}', i); q = q[:i] + re.sub(rb'uniform [\d.e+]+', b'uniform %.8g' % T1, q[i:j]) + q[j:]; open(case + '/0/T', 'wb').write(q); of('reactingFoam', case); q = f2.probes(case); w = q[:, 0] > end * .85; p1 = tail(case, 'p_steam'); pw = p1[:, 0] > end * .85; m = tail(case, 'm_stacktop'); m = m[m[:, 0] > end * .85, 1].mean() / f
    o = dict(gas=kind, test=test, level=level, cells=n, p1_psia=float(p1[pw, 1].mean() / PSI), draught_in=float((ATM - q[w, 1].mean()) / INH2O), wobble_in=float(np.ptp(q[w, 1]) / INH2O), stack_kg_s=float(m), given_kg_s=d['ms'] + d['ma']); front.record(f'twogas_{kind}_L{level}', o); return o
if __name__ == '__main__': print(json.dumps(go(sys.argv[1], int(sys.argv[2]), *sys.argv[3:4])))
