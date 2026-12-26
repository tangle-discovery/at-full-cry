"""The front end as a figure of revolution: nozzle of the same clear area but round, petticoat and stack bore of the solids, smokebox of the same volume ahead of the diaphragm with the gas coming in all round.
It answers two questions the full shape is too dear for: what a much finer mesh changes, and what the beat of the blast does to the draught (steady flow against the pulsating flow of the same mean). It has no lugs, so its draught itself stands beside the round nozzle, not the lugged one.
  python front2d.py steady TEST LEVEL | pulse TEST LEVEL [BEATS]     LEVEL 0, 1, 2; pulse starts from the steady fields"""
import sys, json, os, shutil, re, numpy as np
import foam
from foam import *
import front
HERE = front.HERE; F2 = {0: 1.41, 1: 1., 2: .71, 3: .5}; ZT = 156.7
def ring():
    K = json.load(open(front.geometry()[:-4] + '.json')); area = K['clear area at the lugs, sq in']; V = K['smokebox ahead of the diaphragm, cu ft'] * 1728; B = K['K']['B']; nz = K['K']['nz']; re_ = math.sqrt(area / math.pi); st = B[-1][0]
    so = [(z, r + 1.) for z, r in B if 118 < z < ZT - 1]; so = [(ZT, so[-1][1] + .3)] + so[::-1][::4]; vs = math.pi * 10.6 ** 2 * (ZT - 114); R = math.sqrt((V + vs) / math.pi / (ZT - 97)); lip = [(B[0][0] + .55, B[0][1] + .5), (B[0][0], B[0][1] + .35)]
    return [(80, 0), (80, 6.14), (81.4, 5.85), (84.2, 5.6), (95, 4.6), (97.2, 4.23), (nz, re_), (nz, 4.85), (98.2, 6.6), (97, 6.6), (97, R), (ZT, R)] + so + lip + [tuple(b) for b in B] + [(st, 0)], dict(R=R, B=B, nz=nz, re=re_, st=st)
def build(h):
    rg, k = ring(); zb, rb = np.array(k['B']).T
    def b(g, occ):
        I = INCH; rr = [(x, max(y, .01)) for x, y in rg]; pt = [occ.addPoint(x * I, y * I, 0) for x, y in rr]; L = [occ.addLine(pt[i], pt[(i + 1) % len(pt)]) for i in range(len(pt))]; s = occ.addPlaneSurface([occ.addCurveLoop(L)])
        def size(x, r):
            x /= I; r /= I; d = x - k['nz']
            if d < 0 and r < 6.6: return min(.10 + .05 * math.hypot(d, r - k['re']), .28) * h * I
            q = .10 + .012 * max(d, 0) + .16 * max(0, r - k['re'] - .13 * max(d, 0) - .3); w = abs(np.interp(x, zb, rb) - r) if x > zb[0] else math.hypot(x - zb[0], r - rb[0]); q = min(q, .10 + .14 * w)
            return min(q, 1.8, .5 if x > zb[0] and r < np.interp(x, zb, rb) else 9) * h * I
        P = {'symaxis': lambda x, y, bb: y < .011 * I, 'steam': lambda x, y, bb: x < 80.01 * I, 'stacktop': lambda x, y, bb: x > (k['st'] - .01) * I, 'tubes': lambda x, y, bb: y > (k['R'] - .1) * I, 'wall_nozzle': lambda x, y, bb: x < (k['nz'] + .01) * I and y < 6.7 * I, 'wall_box': lambda x, y, bb: x < 97.01 * I or x > (ZT - .01) * I, 'wall_stack': lambda x, y, bb: True}
        return [s], P, size
    return b, k
PR2 = dict(box=(130, 30), low=(103, 30))
def common(case, d, ms):
    W = dict(kind='wedge'); f = 2.5 / 360; T1 = front.tstar(d['p1'], d['Ts']); wl = dict(kind='wall'); thermo(case, front.GAS)
    return dict(front=W, back=W, symaxis=dict(kind='sym'), wall_nozzle=wl, wall_box=wl, wall_stack=wl, steam=dict(kind='mdot', m=ms, T=T1, L=.26, I=.05, Uref=150.), tubes=dict(kind='mdot', m=f'table ((0 {.15 * d["ma"] * f})(300 {d["ma"] * f})(1e9 {d["ma"] * f}))', T=d['Tg'], L=.1, I=.05, Uref=10.), stacktop=dict(kind='pout', p=ATM, T=d['Tg'], L=.5, Uref=80.))
def funcs(every=10): return flow_fn(['steam', 'tubes', 'stacktop']) + 'probe{type probes;libs (sampling);fields (p);writeControl timeStep;writeInterval 10;probeLocations (' + ''.join(f'({x * INCH} {r * INCH} 0)' for x, r in PR2.values()) + ');}'
def probes(case): import glob; return np.vstack([np.atleast_2d(np.loadtxt(f)) for f in sorted(glob.glob(case + '/postProcessing/probe/*/p'), key=lambda f: float(f.split('/')[-2]))])
def steady(test, level, end=2600):
    d, r = front.cond(test); case = f'{RUN}/f2_{test}_L{level}'; b, k = build(F2[level]); n = mesh2d(case, b, axi=True); f = 2.5 / 360
    fields(case, dict(p=ATM - 1500, T=d['Tg'], k=5., omega=500.), common(case, d, f'table ((0 {.15 * d["ms"] * f})(300 {d["ms"] * f})(1e9 {d["ms"] * f}))')); system(case, end, end, funcs=funcs()); solve(case, 1, end)
    q = probes(case); j = len(q) // 6; p1 = tail(case, 'p_steam')[-j:, 1].mean() / PSI; o = dict(test=test, level=level, cells=n, nozzle='round, same clear area', given=d, p1_psia=float(p1), draught=float((ATM - q[-j:, 1].mean()) / INH2O), wobble_in=float(np.ptp(q[-j:, 1]) / INH2O), box_radius_in=k['R']); front.record(f'front2d_{test}_L{level}', o); return o
def pulse(test, level, beats=6, Co=2.):
    foam.SOLVER = 'rhoPimpleFoam'; d, r = front.cond(test); s = f'{RUN}/f2_{test}_L{level}'; case = f'{RUN}/f2p_{test}_L{level}'; shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/system'); shutil.copytree(s + '/constant', case + '/constant'); import glob
    src = sorted([q for q in glob.glob(s + '/[0-9]*') if os.path.basename(q) != '0'], key=lambda q: float(os.path.basename(q)))[-1]; B = json.load(open(HERE + '/results/blast_4059.json')); turn = 60. / B['rpm']; sh = np.array(B['share']); sh = sh / sh.mean(); f = 2.5 / 360; T = turn / 4 * beats; n = len(sh); t = np.arange(int(n * beats / 4) + 2) * turn / n; m = sh[np.arange(len(t)) % n] * d['ms'] * f; m[0] = d['ms'] * f
    fields(case, {}, common(case, d, 'table (' + ''.join('(%.6g %.6g)' % q for q in zip(t, m)) + ')'))          # boundary conditions afresh, inside from the steady solution
    for q in ('p', 'U', 'T', 'k', 'omega', 'nut', 'alphat'):
        a = open(f'{src}/{q}', 'rb').read(); i = a.index(b'boundaryField'); c = open(f'{case}/0/{q}', 'rb').read(); j = c.index(b'boundaryField'); hd = a[:i]; hd = re.sub(rb'location\s+"[^"]*";', b'location "0";', hd, count=1); open(f'{case}/0/{q}', 'wb').write(hd + c[j:].replace(f'(0 {.15 * d["ma"] * f})'.encode(), f'(0 {d["ma"] * f})'.encode()))
    system(case, T, turn / 32, lts=False, Co=Co, dt=2e-6, maxDt=1e-4, outer=2, ncorr=2, funcs=funcs(), purge=0); of('rhoPimpleFoam', case); q = probes(case); w = q[:, 0] > T - turn / 4 * 2 * (1 if beats > 2 else .5); p = q[w]; mean = float(np.trapezoid(p[:, 1], p[:, 0]) / np.ptp(p[:, 0])); p0 = q[(q[:, 0] > T - turn) & (q[:, 0] <= T - turn / 2)]
    st = json.load(open(f'{HERE}/results/front2d_{test}_L{level}.json')); o = dict(test=test, level=level, rpm=B['rpm'], beats=beats, draught_mean=(ATM - mean) / INH2O, draught_lo=float((ATM - p[:, 1].max()) / INH2O), draught_hi=float((ATM - p[:, 1].min()) / INH2O), draught_mean_two_beats_before=float((ATM - np.trapezoid(p0[:, 1], p0[:, 0]) / np.ptp(p0[:, 0])) / INH2O) if len(p0) > 9 else None, steady=st['draught'], share_steam=[float(sh.min()), float(sh.max())], trace=[[float(a), float((ATM - b) / INH2O)] for a, b in q[::max(1, len(q) // 400), :2]]); o['pulsating_over_steady'] = o['draught_mean'] / o['steady']; front.record(f'front2d_pulse_{test}_L{level}', o); return {k: v for k, v in o.items() if k != 'trace'}
if __name__ == '__main__': print(json.dumps(dict(steady=steady, pulse=pulse)[sys.argv[1]](sys.argv[2], int(sys.argv[3]), *map(int, sys.argv[4:]))))
