"""Exact checks of the moving parts of the method, before it goes on the engine: a box with a feed, a sliding valve cavity, a port and a cylinder whose piston moves; the valve edge opens and shuts by sliding interfaces (cyclicACMI), piston and valve are moved by engineMotion.
closed: the valve stays shut and the piston compresses the trapped steam. Exact: p V^gamma constant, mass constant.
open: the valve opens and shuts while the piston moves. Exact: mass and energy of every space against what crossed the inlet and the work done.
  python slide_test.py closed|open [N]     N cells across the port (8)
  python slide_test.py KIND N OUTER LOOPS COURANT STEPS TAG    the same with other time stepping"""
import sys, os, json, shutil, numpy as np
import foam
from foam import *
foam.SOLVER = 'rhoPimpleFoam'; HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.environ.get('FLOW_LIB', os.path.expanduser('~/flowrun/lib/libengineMotion.so')); G = 1.3; RS = 8314.46 / 18.015; GAS = dict(W=18.015, cp=RS * G / (G - 1), As=2.42e-6, Ts=1110.)
BOX = dict(feed=(-.02, .02, 0, .1), valve=(-.10, .10, -.05, 0), port=(.12, .16, 0, .1), cyl=(.12, .37, .1, .2)); YB = .1
def table(t, x): return 'table table; tableCoeffs{}' if 0 else 'table table (' + ''.join('(%.6g %.6g)' % q for q in zip(t, x)) + ');'
def acmi(pairs, src):          # pairs: (a, b); every patch in src split into a coupled one and the wall it is where nothing stands opposite
    o = ''
    for a, b in pairs:
        for q, r in ((a, b), (b, a)): o += f'{{name {q}_c;patchInfo{{type cyclicACMI;nonOverlapPatch {q}_w;neighbourPatch {r}_c;}}constructFrom patches;patches ({q});}}{{name {q}_w;patchInfo{{type wall;}}constructFrom patches;patches ({q});}}'
    return 'pointSync false;patches (' + o + ');\n'
def go(kind, n=8, outer=2, ncorr=2, Co=.5, steps=1000, tag=''):
    case = f'{RUN}/slide_{kind}_{n}{tag}'; shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/system'); d = .04 / n; v = ''; blk = ''; B = list(BOX); fc = dict(top='(%d %d %d %d)', bot='(%d %d %d %d)')
    for i, (q, (a, b, c, e)) in enumerate(BOX.items()): v += ''.join(f'({x} {y} {z})' for z in (c, e) for x, y in ((a, 0), (b, 0), (b, YB), (a, YB))); blk += f'hex ({" ".join(str(8 * i + k) for k in range(8))}) {q} ({round((b - a) / d)} {round(YB / d)} {round((e - c) / d)}) simpleGrading (1 1 1) '
    F = lambda i, w: '(' + ' '.join(str(8 * i + k) for k in dict(bot=(0, 3, 2, 1), top=(4, 5, 6, 7), xl=(0, 4, 7, 3), xh=(1, 2, 6, 5), yl=(0, 1, 5, 4), yh=(3, 7, 6, 2))[w]) + ')'
    P = dict(inlet=('patch', [(0, 'top')]), SV=('patch', [(0, 'bot'), (2, 'bot')]), VS=('patch', [(1, 'top')]), PC=('patch', [(2, 'top')]), CP=('patch', [(3, 'bot')]), wall_valve=('wall', [(1, w) for w in ('bot', 'xl', 'xh')]), wall_piston=('wall', [(3, 'xh')]), wall_fixed=('wall', [(i, w) for i in (0, 1, 2, 3) for w in ('yl', 'yh')] + [(0, 'xl'), (0, 'xh'), (2, 'xl'), (2, 'xh'), (3, 'xl'), (3, 'top')]))
    put(case, 'system/blockMeshDict', 'dictionary', f'scale 1;vertices ({v});blocks ({blk});edges ();boundary (' + ''.join(f'{q}{{type {t};faces ({"".join(F(*f) for f in l)});}}' for q, (t, l) in P.items()) + ');mergePatchPairs ();\n')
    system(case, 1, 1); of('blockMesh', case); put(case, 'system/createPatchDict', 'dictionary', acmi([('SV', 'VS'), ('PC', 'CP')], None)); of('createPatch -overwrite', case)
    T = .04; t = np.linspace(0, T, 201); xp = -.18 * .5 * (1 - np.cos(np.pi * t / T)) if kind == 'closed' else -.12 + .12 * np.cos(2 * np.pi * t / T); xv = 0 * t if kind == 'closed' else .05 * np.sin(np.pi * np.clip(t / (.6 * T), 0, 1)); L0 = BOX['cyl'][1] - BOX['cyl'][0]
    put(case, 'constant/dynamicMeshDict', 'dictionary', f'dynamicFvMesh dynamicMotionSolverFvMesh;motionSolverLibs ("{LIB}");motionSolver engineMotion;engineMotionCoeffs{{axis (1 0 0);zones{{valve{{share ((-9 1)(9 1));{table(t, xv)}}}cyl{{share (({BOX["cyl"][0]} 0)({BOX["cyl"][1]} 1));{table(t, xp)}}}}}}}\n')
    p0 = dict(closed=2e5, open=2e5)[kind]; p1, T1 = 1e6, 560.; thermo(case, GAS); W = dict(kind='wall'); M = dict(kind='wall', U='movingWallVelocity;value uniform (0 0 0)'); ac = 'type cyclicACMI;'
    fields(case, dict(p=p0, T=450., k=5., omega=3000.), dict(inlet=dict(kind='ptot', p0=p1, T0=T1, gamma=G, L=.04, Uref=50.), wall_valve=M, wall_piston=M, wall_fixed=W, **{q + '_w': W for q in ('SV', 'VS', 'PC', 'CP')}, **{q + '_c': dict(kind='acmi') for q in ('SV', 'VS', 'PC', 'CP')}))
    vols = ''.join(f'v_{z}{{type volFieldValue;libs (fieldFunctionObjects);regionType cellZone;name {z};operation {op};fields (rho p T);writeFields no;log no;writeControl timeStep;writeInterval 5;}}'.replace('v_', f'{pre}_') for z in BOX for pre, op in (('m', 'volIntegrate'), ('a', 'volAverage')))
    system(case, T, T / 4, lts=False, Co=Co, dt=1e-7, maxDt=T / steps, outer=outer, ncorr=ncorr, funcs=flow_fn(['inlet']) + vols); np_ = int(os.environ.get('FLOW_NP', 1)); put(case, 'system/decomposeParDict', 'dictionary', f'numberOfSubdomains {np_};method scotch;\n')
    if np_ > 1: of('decomposePar', case)
    of('rhoPimpleFoam', case, np_=np_)
    import glob; rd = lambda q: np.array([[float(x) for x in l.split()] for l in open(glob.glob(f'{case}/postProcessing/{q}/0/volFieldValue.dat')[0]) if l[0] != '#']); m = {z: rd('m_' + z) for z in BOX}; a = {z: rd('a_' + z) for z in BOX}; tt = m['cyl'][:, 0]; x = np.interp(tt, t, xp); Vc = YB * .1 * (L0 + x); Vt = Vc + YB * .04 * .1; out = dict(kind=kind, cells_across_port=n, outer=outer, pressure_loops=ncorr, Courant=Co)
    if kind == 'closed': mt = m['cyl'][:, 1] + m['port'][:, 1]; pm = (m['cyl'][:, 2] + m['port'][:, 2]) / Vt; ex = p0 * ((YB * .1 * L0 + YB * .04 * .1) / Vt) ** G; out.update(mass_drift=float(np.abs(mt / mt[0] - 1).max()), p_end=float(pm[-1]), p_exact=float(ex[-1]), p_worst_miss=float(np.abs(pm / ex - 1).max()), compression=float(Vt[0] / Vt[-1]))
    else:
        q = tail(case, 'm_inlet'); f = -q[:, 1]; I = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(q[:, 0]))]); al = sum(m[z][:, 1] for z in BOX); gain = al - al[0]; inn = np.interp(tt, q[:, 0], I); e = sum(m[z][:, 2] for z in BOX) / (G - 1); H = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(q[:, 0]))]) * GAS['cp'] * T1
        out.update(mass_in=float(inn[-1]), mass_gained=float(gain[-1]), mass_miss=float((gain[-1] - inn[-1]) / inn.max()), worst_mass_miss=float(np.abs(gain - inn).max() / inn.max()), p_cyl_max=float((m['cyl'][:, 2] / Vc).max()), T_max=float(a['cyl'][:, 3].max()))
    json.dump(out, open(f'{HERE}/results/slide_{kind}_{n}{tag}.json', 'w')); print(json.dumps(out))
if __name__ == '__main__': go(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8, *(int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), sys.argv[7]) if len(sys.argv) > 7 else ())
