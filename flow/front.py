"""Her front end: exhaust pipe, lugged nozzle, smokebox, petticoat and stack, from the solids of dense/out (front_geom.py), steady blast.
Steam flow, steam temperature and gas flow are the plant's own (Vincent 1938, groups B3 of the K4s and B4 of the L1s, same front end): the pressure in the exhaust pipe and the draught are asked.
Steam and flue gas are carried as ONE perfect gas of the flue gas's R = 288 and gamma 1.31, each at the temperature that gives its own R T. For two gases of equal gamma that is exact for mass, momentum and energy;
steam has 1.30, flue gas 1.36 at 550 K. A tracer shows where the steam is.
  python front.py TEST LEVEL [round]     TEST a plant test number of analysis/vincent1938_altoona.csv; LEVEL -1 coarsest, 0, 1, 2"""
import sys, json, os, csv, shutil, numpy as np
from foam import *
HERE = os.path.dirname(os.path.abspath(__file__)); GR = 1.31; RF = 288.; GAS = dict(W=R0 / RF, cp=RF * GR / (GR - 1), As=1.5e-6, Ts=120.)
F = {-1: 2.2, 0: 1.41, 1: 1., 2: .72, 3: .5}
ROWS = {r['test']: r for r in csv.DictReader(l for l in open(HERE + '/../analysis/vincent1938_altoona.csv') if l[0] != '#')}
def vcal(p, T): return 461.5 * T / p - .0263 * (373.15 / T) ** (10 / 3) + .001
def tstar(p, T): return p * vcal(p, T) / RF
def geometry(tag='lug'):
    f = f'{RUN}/geom/{tag}.stl'
    if not os.path.exists(f): os.makedirs(f'{RUN}/geom', exist_ok=True); subprocess.check_call([sys.executable, HERE + '/front_geom.py', f] + (['round'] if tag == 'round' else []))
    return f
KNET = 1.3 * (1 - .442) + (1 / .442 - 1) ** 2          # netting 2 1/2 mesh, wire .134 in (printed): open share .442; loss of a round-wire screen, handbook
def mesh(tag, level, np_=3):
    case = f'{RUN}/fm_{tag}_L{level}'; f = geometry(tag)
    if os.path.exists(case + '/ok'): return case, int(open(case + '/ok').read())
    shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/constant/triSurface'); shutil.copy(f, case + '/constant/triSurface/g.stl'); system(case, 1, 1, np_=np_); I = INCH; h = 2.4 * F[level]
    lo, hi = np.array([143.3, -41.7, 76.7]), np.array([230., 0., 182.3]); n = np.maximum(1, np.round((hi - lo) / h)).astype(int); c = [(x, y, z) for z in (lo[2], hi[2]) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]
    put(case, 'system/blockMeshDict', 'dictionary', f'scale {I};vertices (' + ''.join('(%g %g %g)' % p for p in c) + f');blocks (hex (0 1 2 3 4 5 6 7) ({n[0]} {n[1]} {n[2]}) simpleGrading (1 1 1));edges ();boundary (sym{{type symmetryPlane;faces ((3 7 6 2));}} far{{type patch;faces ((0 1 5 4)(0 4 7 3)(1 2 6 5)(0 3 2 1)(4 5 6 7));}});\n')
    cyl = lambda q, z0, z1, r: f'{q}{{type searchableCylinder;point1 ({184 * I} 0 {z0 * I});point2 ({184 * I} 0 {z1 * I});radius {r * I};}}'
    reg = [('jet0', 99.3, 101.8, 4.6, 4), ('jet1', 96, 114, 5.2, 3), ('jet2', 114, 134, 6.4, 3), ('jet3', 134, 156, 8.2, 3 if level > 0 else 2), ('stk', 111, 181, 13.2, 2), ('bell', 111, 121, 14.5, 2)]
    put(case, 'system/snappyHexMeshDict', 'dictionary', 'castellatedMesh true;snap true;addLayers false;geometry{g.stl{type triSurfaceMesh;name g;regions{' + ''.join(f'{q}{{name {q};}}' for q in ('wall_box', 'tubes', 'stacktop', 'steam', 'wall_stack', 'wall_nozzle')) + '}}' + ''.join(cyl(*r[:4]) for r in reg) + '}\n'
        'castellatedMeshControls{maxLocalCells 4000000;maxGlobalCells 6000000;minRefinementCells 4;nCellsBetweenLevels 3;features ();refinementSurfaces{g{level (1 1);regions{wall_box{level (1 2);patchInfo{type wall;}}tubes{level (1 1);}stacktop{level (2 2);}steam{level (3 3);}wall_stack{level (2 2);patchInfo{type wall;}}wall_nozzle{level (3 4);patchInfo{type wall;}}}}}resolveFeatureAngle 30;'
        'refinementRegions{' + ''.join(f'{r[0]}{{mode inside;levels ((1e15 {r[4]}));}}' for r in reg) + f'}}locationInMesh ({184.013 * I} {-1.0173 * I} {108.0131 * I});allowFreeStandingZoneFaces false;}}\n'
        'snapControls{nSmoothPatch 3;tolerance 2;nSolveIter 60;nRelaxIter 6;nFeatureSnapIter 10;implicitFeatureSnap true;explicitFeatureSnap false;multiRegionFeatureSnap false;}addLayersControls{relativeSizes true;layers{}expansionRatio 1;finalLayerThickness .3;minThickness .1;nGrow 0;featureAngle 60;nRelaxIter 3;nSmoothSurfaceNormals 1;nSmoothNormals 3;nSmoothThickness 10;maxFaceThicknessRatio .5;maxThicknessToMedialRatio .3;minMedialAxisAngle 90;nBufferCellsNoExtrude 0;nLayerIter 50;}\n'
        'meshQualityControls{maxNonOrtho 65;maxBoundarySkewness 20;maxInternalSkewness 4;maxConcave 80;minVol 1e-14;minTetQuality -1e30;minArea -1;minTwist .02;minDeterminant .001;minFaceWeight .05;minVolRatio .01;minTriangleTwist -1;nSmoothScale 4;errorReduction .75;relaxed{maxNonOrtho 75;}}mergeTolerance 1e-6;\n')
    of('blockMesh', case); of('snappyHexMesh -overwrite', case); retype(case, dict(tubes='patch', steam='patch', stacktop='patch'))          # snappy makes every surface a wall
    PA, PB = np.array((203.1, 101.5)), np.array((217.9, 157.3)); v = (PB - PA) / np.linalg.norm(PB - PA); nn = np.array((v[1], -v[0])); t = 2.4 * max(1, F[level]); o = PA - nn * t / 2 - v * 2          # the netting's slope as in smokebox.py
    put(case, 'system/topoSetDict', 'dictionary', f'actions ({{name net;type cellSet;action new;source rotatedBoxToCell;origin ({o[0] * I} {-45 * I} {o[1] * I});i ({nn[0] * t * I} 0 {nn[1] * t * I});j (0 {90 * I} 0);k ({v[0] * 62 * I} 0 {v[1] * 62 * I});}}{{name net;type cellZoneSet;action new;source setToCellZone;set net;}});\n'); of('topoSet', case)
    of('checkMesh', case, check=False); s = open(case + '/log.checkMesh').read(); nc = int(re.search(r'cells:\s+(\d+)', s)[1]); json.dump(dict(cells=nc, nonortho=re.findall(r'non-orthogonality Max: (\S+)', s), skew=re.findall(r'Max skewness = ([\d.]+)', s), net=re.findall(r'net\s+(\d+)', s)[:1], t_net=t), open(case + '/mesh.json', 'w')); open(case + '/ok', 'w').write(str(nc)); return case, nc
PR = dict(front1=(212, -20, 130), front2=(180, -33, 128), under=(188, -20, 88), back_box=(160, -14, 118), back_side=(160, -33, 112))
def setup(case, d, ramp=400):
    "d: ms, ma whole engine kg/s; Ts exhaust steam K at p1; Tg gas K"
    T1 = tstar(d['p1'], d['Ts']); tb = lambda m: f'table ((0 {.15 * m / 2})({ramp} {m / 2})(1e9 {m / 2}))'
    thermo(case, GAS); W = dict(kind='wall'); bc = dict(sym=dict(kind='sym'), wall_box=W, wall_stack=W, wall_nozzle=W, steam=dict(kind='mdot', m=tb(d['ms']), T=T1, L=.26, I=.05, Uref=150.), tubes=dict(kind='mdot', m=tb(d['ma']), T=d['Tg'], L=.1, I=.1, Uref=20.), stacktop=dict(kind='pout', p=ATM, T=d['Tg'], L=.5, Uref=80.))
    fields(case, dict(p=ATM - 1500, T=d['Tg'], k=5., omega=500.), bc)
def record(name, o): os.makedirs(HERE + '/results', exist_ok=True); json.dump(o, open(f'{HERE}/results/{name}.json', 'w'), indent=0)
def cond(test):
    r = ROWS[test]; c = json.load(open(HERE + '/conditions.json')) if os.path.exists(HERE + '/conditions.json') else {}
    return dict(ms=float(r['exhaust_steam_lb_h']) * LB / 3600, ma=float(r['gas_lb_ft2_h']) * 70 * LB / 3600, Ts=(float(r['exh_T_F']) - 32) / 1.8 + 273.15, p1=float(r['p1_psia']) * PSI, Tg=c.get(test, {}).get('Tsb', 570.)), r
def go(test, level, tag='lug', np_=3, end=2500, name=None, d=None, restart=None):
    if d is None: d, r = cond(test)
    else: r = None
    m0, nc = mesh(tag, level); case = f'{RUN}/{name or f"fr{test}_{tag}_L{level}"}'; shutil.rmtree(case, ignore_errors=True); os.makedirs(case); shutil.copytree(m0 + '/constant', case + '/constant'); t = json.load(open(m0 + '/mesh.json'))['t_net'] * INCH
    funcs = flow_fn(['steam', 'tubes', 'stacktop']) + 'probe{type probes;libs (sampling);fields (p U);writeControl timeStep;writeInterval 10;probeLocations (' + ''.join('(%g %g %g)' % tuple(np.array(p) * INCH) for p in PR.values()) + ');}'
    funcs += f'tracer{{type scalarTransport;libs (solverFunctionObjects);field s;schemesField k;nCorr 0;resetOnStartUp false;D 1e-4;bounded01 true;writeControl timeStep;writeInterval {end};}}' if False else ''
    setup(case, d); system(case, end, end // 2, funcs=funcs, np_=np_); put(case, 'constant/fvOptions', 'dictionary', open(case + '/constant/fvOptions').read().split('\n', 1)[1] + f'net{{type explicitPorositySource;active yes;explicitPorositySourceCoeffs{{selectionMode cellZone;cellZone net;type DarcyForchheimer;d (0 0 0);f ({KNET / t} {KNET / t} {KNET / t});coordinateSystem{{origin (0 0 0);e1 (1 0 0);e2 (0 1 0);}}}}}}\n')
    if restart: of(f'mapFields {restart} -consistent -sourceTime latestTime' if restart.count('_L' + str(level)) else f'mapFields {restart} -sourceTime latestTime -mapMethod cellPointInterpolate -consistent', case, check=False)
    solve(case, np_, end); return report(case, test, level, tag, nc, d, r)
def report(case, test, level, tag, nc, d, r):
    p1 = tail(case, 'p_steam'); k = max(3, len(p1) // 5); import glob
    q = np.array([[float(v) for v in l.split()] for l in open(sorted(glob.glob(case + '/postProcessing/probe/*/p'), key=lambda f: float(f.split('/')[-2]))[-1]) if l[0] != '#']); dr = {n: float((ATM - q[-k:, i + 1]).mean() / INH2O) for i, n in enumerate(PR)}; wob = float(np.ptp(q[-k:, 1]) / INH2O)
    m = {n: tail(case, 'm_' + n)[-k:, 1].mean() for n in ('steam', 'tubes', 'stacktop')}
    o = dict(test=test, nozzle=tag, level=level, cells=nc, given=d, p1_psia=float(p1[-k:, 1].mean() / PSI), draught_front=(dr['front1'] + dr['front2']) / 2, draught_back=(dr['back_box'] + dr['back_side']) / 2, probes=dr, wobble_in=wob, imbalance=float((m['steam'] + m['tubes']) / -m['stacktop'] - 1))
    if r: o['plant'] = dict(p1_psia=float(r['p1_psia']), front=float(r['draft_front_in']), back=float(r['draft_back_diaphragm_in'] or 'nan')); o['miss'] = dict(p1=o['p1_psia'] / o['plant']['p1_psia'] - 1, front=o['draught_front'] / o['plant']['front'] - 1, back=o['draught_back'] / o['plant']['back'] - 1)
    record(os.path.basename(case), o); return o
if __name__ == "__main__":
    o = go(sys.argv[1], int(sys.argv[2]), 'round' if 'round' in sys.argv else 'lug', np_=int(os.environ.get('FLOW_NP', 1)), end=int(os.environ.get('FLOW_END', 1400)), restart=os.environ.get('FLOW_FROM')); print(json.dumps(o))
