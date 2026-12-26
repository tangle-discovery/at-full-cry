"""The running engine, solved: both valves and all four piston faces moving in the passages cut from her own solids, through nozzle, smokebox and stack, with the fire answering the draught.
Solver: rhoPimpleFoam (compressible, k-omega SST), the family used on the published tests. One perfect gas, R 288, gamma 1.31, whose temperature is set so that p v is that of the steam; two gases of equal gamma mix exactly so (see README).
Motion: dense/valve_motion.json, both settings, read off the solids by dense/valve_setting.py; smoothed by a Fourier fit whose worst miss is printed.
Given: total pressure in front of the chests over the turn (flow/beats.mjs), the resistances and volume of tubes, bed and ashpan (physics/boiler.mjs, analysis/breath.mjs), 1 atm at the stack top. Walls pass no heat.
Not solved, therefore: leakage past rings, condensation and wall heat, throttle to chest.
  python engine_run.py CASE SETTING GEAR RPM [START_DEG]      dictionaries and starting fields in a mesh made by engine_mesh.py
  python engine_run.py solve CASE NP TURNS [COURANT] [FRAMES a turn]      goes on from the last time written"""
import sys, os, json, glob, shutil, subprocess, numpy as np
import foam
from foam import *
import engine_mesh as em
foam.SOLVER = 'rhoPimpleFoam'; IN = em.IN; X0 = em.X0; RS, G = 288., 1.31; GAS = dict(W=8314.46 / RS, cp=RS * G / (G - 1), As=2.0e-6, Ts=700.); LIB = os.environ.get('FLOW_LIB', em.D + '/lib/libengineMotion.so')
def fourier(v, n=16): c = np.fft.rfft(v) / len(v); c[n:] = 0; f = lambda d: np.real(c[0] + 2 * sum(c[k] * np.exp(1j * k * np.radians(np.asarray(d, float))) for k in range(1, n))); return f, float(np.abs(f(np.arange(len(v)) * 360 / len(v)) - v).max())
def setup(case, setting, gear, rpm, start):
    I = json.load(open(case + '/mesh.json')); assert (I['setting'], I['gear'], I['start']) == (setting, gear, start), 'the mesh was made for another pose'; st = json.load(open(case + '/state.json')); assert (st['setting'], st['gear'], st['rpm'], st['start']) == (setting, gear, rpm, start), 'state.json is of another case'
    a, mo = em.motion(setting, gear); w = 6. * rpm; turns = 12; dg = np.arange(0, 360 * turns + 1, 1.); t = dg / w; miss = {}; Z = ''; tab = lambda d: 'table table (' + ''.join('(%.7g %.7g)' % q for q in zip(t, d * IN)) + ');'
    for q, (p, v) in mo.items():
        fp, m1 = fourier(p); fv, m2 = fourier(v); miss[q] = (m1, m2); dv = fv(start + dg) - fv(start); dp = fp(start + dg) - fp(start); va = I['pose'][q][1]; sh = [(-em.XE, 0), (-em.XB + va, 1), (em.XB + va, 1), (em.XE, 0)]; Z += f'valve_{q}{{share ({"".join("(%.8g %g)" % ((X0 + x) * IN, s) for x, s in sh)});{tab(dv)}}}'
        for e in 'fb': z = I['zones'][f'cyl_{e}{q}']; sh = sorted([(z['x_cover'], 0), (z['x_piston'], 1)]); Z += f'cyl_{e}{q}{{share ({"".join("(%.8g %g)" % ((X0 + x) * IN, s) for x, s in sh)});{tab(dp)}}}'          # piston_in grows forward, as x does
    print('Fourier fit, worst miss in (piston, valve):', miss); put(case, 'constant/dynamicMeshDict', 'dictionary', f'dynamicFvMesh dynamicMotionSolverFvMesh;motionSolverLibs ("{LIB}");motionSolver engineMotion;engineMotionCoeffs{{axis (1 0 0);zones{{{Z}}}}}\n')
    thermo(case, GAS); g = st['gas']; W = dict(kind='wall'); M = dict(kind='wall', U='movingWallVelocity;value uniform (0 0 0)'); Tst = st['T_steam']; ch = st['chest_p']; pt = [json.dumps(None)] * 2
    names = patches(case); B = {}
    for n in names:
        if n.endswith('_c'): B[n] = dict(kind='acmi')
        elif n in ('steam_R', 'steam_L'): B[n] = dict(kind='ptot', p0=st['chest'][n == 'steam_L']['p'], T0=Tst, gamma=G, L=.15, Uref=30.)
        elif n == 'stacktop': B[n] = dict(kind='pout', p=ATM, T=300., L=.3, Uref=20.)
        elif n == 'tubes': B[n] = dict(kind='mdot', m=1, T=g['Tsb'], L=.05, Uref=20., Uraw=f'type tubeBank;inertance {g["In"]};kTubes {g["kT"]};kAsh {g["kA"]};kBed {g["kB"]};coal {g["coal"]};Cf {g["Cf"]};pOutside {ATM};whole 1;m {st["mt"]};pf {st["pf"]};value uniform (0 0 0);')
        else: B[n] = M if n.startswith(('wall_valve', 'wall_piston')) else W
    fields(case, dict(p=ATM + st['ps'], T=g['Tsb'], k=5., omega=2000.), B)
    s = open(case + '/0/p').read()          # total pressure ahead of each chest follows the network over the turn
    for d, q in enumerate('RL'):
        p = np.interp((start + dg) % 360, st['deg'], ch[d]); i = s.index(f'steam_{q}{{'); j = s.index('}', i); s = s[:i] + f'steam_{q}{{type uniformTotalPressure;rho none;psi thermo:psi;gamma {G};p0 table ({"".join("(%.7g %.7g)" % x for x in zip(t, p))});value uniform {p[0]:.7g};' + s[j:]
    open(case + '/0/p', 'w').write(s); fv = lambda p, T: f'volScalarFieldValue p {p:.7g} volScalarFieldValue T {T:.6g} '; R = f'boxToCell{{box (-100 -100 -100) (100 100 {82 * IN});fieldValues ({fv(st["pe"], st["T_exh"])});}}'
    zone = lambda z, p, T: f'zoneToCell{{zone {z};fieldValues ({fv(p, T)});}}'
    for d, q in enumerate('RL'):
        s_ = 1 if q == 'R' else -1; yv = s_ * em.YV * IN; va = I['pose'][q][1]; R += zone('valve_' + q, st['exh'][d], st['T_exh']) + zone('still_steam_' + q, st['chest'][d]['p'], Tst); R += f'cylinderToCell{{p1 ({(X0 + va - 12) * IN} {yv} {em.ZV * IN});p2 ({(X0 + va + 12) * IN} {yv} {em.ZV * IN});radius {6.024 * IN};fieldValues ({fv(st["chest"][d]["p"], Tst)});}}'
        for e, nm in (('f', 'front'), ('b', 'back')): c = st['cyl'][2 * d + (e == 'b')]; R += zone(f'cyl_{e}{q}', c['p'], c['T']) + zone(f'still_{nm}_{q}', c['p'], c['T'])
    put(case, 'system/setFieldsDict', 'dictionary', f'defaultFieldValues ();regions ({R});\n')
    m = lambda *p: '(%.6g %.6g %.6g)' % tuple(x * IN for x in p); put(case, 'system/topoSetDict', 'dictionary', 'actions (' + ''.join(f'{{name {n};type faceZoneSet;action new;source planeToFaceZone;sourceInfo{{point {m(184.01, .02, z)};normal (0 0 1);option closest;}}}}' for n, z in (('nozzle', 92.), ('choke', 121.))) + ');\n')
    case_json = dict(setting=setting, gear=gear, rpm=rpm, start=start, fourier_miss_in=miss); json.dump(case_json, open(case + '/case.json', 'w')); system(case, 1e-6, 1e-6, lts=False, Co=1., dt=1e-8, maxDt=1e-6, outer=2, ncorr=2); of('topoSet', case); of('setFields', case)
def patches(case):
    import re; b = open(case + '/constant/polyMesh/boundary').read(); b = b[b.index('('):]; return re.findall(r'(\w+)\s*\{', b)
def funcs(case, frame):
    I = json.load(open(case + '/mesh.json')); N = patches(case); zones = ['cyl_' + e + q for q in 'RL' for e in 'fb'] + ['valve_R', 'valve_L'] + ['still_' + k for k in ('steam_R', 'steam_L', 'front_R', 'front_L', 'back_R', 'back_L', 'exhaust')]; c = 'writeFields no;log no;writeControl timeStep;writeInterval 5;'; L = 'libs (fieldFunctionObjects);'
    f = ''.join(f'V_{z}{{type volFieldValue;{L}regionType cellZone;name {z};operation volIntegrate;fields (p rho);{c}}}' for z in zones) + ''.join(f'A_{p}{{type surfaceFieldValue;{L}regionType patch;name {p};operation {op};fields ({fl});{c}}}' for p, op, fl in [('tubes', 'areaAverage', 'p'), ('steam_R', 'areaAverage', 'p'), ('steam_L', 'areaAverage', 'p')] if p in N)
    f += ''.join(f'M_{p}{{type surfaceFieldValue;{L}regionType patch;name {p};operation sum;fields (phi);{c}}}' for p in N if p in ('tubes', 'stacktop', 'steam_R', 'steam_L') or (p.startswith(('VS_', 'CS_')) and p.endswith('_c'))) + ''.join(f'Z_{z}{{type surfaceFieldValue;{L}regionType faceZone;name {z};operation {op};fields ({fl});{c}}}'.replace('Z_' + z, k + z, 1) for z in ('nozzle', 'choke') for k, op, fl in (('M_', 'sum', 'phi'), ('P_', 'areaAverage', 'p')))
    f += 'pist{type surfaceFieldValue;' + L + f'regionType patch;name wall_cover;operation areaAverage;fields (p);{c}}}'; pl = ''
    for q, s in (('R', 1), ('L', -1)): d = np.array([0, s * (em.YV - em.YC), em.ZV - em.ZC]); n = np.cross([1, 0, 0], d); n /= np.linalg.norm(n); pl += f'side_{q}{{type cuttingPlane;planeType pointAndNormal;pointAndNormalDict{{point ({X0 * IN} {s * em.YC * IN} {em.ZC * IN});normal ({n[0]:.6g} {n[1]:.6g} {n[2]:.6g});}}interpolate true;}}'
    pl += f'middle{{type cuttingPlane;planeType pointAndNormal;pointAndNormalDict{{point ({X0 * IN} .0005 2);normal (0 1 0);}}interpolate true;}}across{{type cuttingPlane;planeType pointAndNormal;pointAndNormalDict{{point ({(X0 + .02) * IN} 0 2);normal (1 0 0);}}interpolate true;}}'
    return f + f'film{{type surfaces;libs (sampling);writeControl adjustableRunTime;writeInterval {frame:.9g};surfaceFormat vtk;formatOptions{{vtk{{format binary;legacy false;precision 7;}}}}fields (p U T);interpolationScheme cellPoint;surfaces{{{pl}}}}}'
def solve(case, np_, turns, Co=1., frames=180):
    c = json.load(open(case + '/case.json')); T = 60. / c['rpm']; fr = T / frames; system(case, turns * T, T / 12, lts=False, Co=Co, dt=2e-7, maxDt=T / 4000, outer=2, ncorr=2, funcs=funcs(case, fr), np_=np_)
    if not os.path.isdir(case + '/processor0'): of('decomposePar -force', case)
    of('rhoPimpleFoam', case, np_=np_)
if __name__ == '__main__':
    if sys.argv[1] == 'solve': solve(os.path.abspath(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), *(float(x) for x in sys.argv[5:6]), *(int(x) for x in sys.argv[6:7]))
    else: setup(os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]) if len(sys.argv) > 5 else 45.)
