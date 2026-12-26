"""Her own port: chest, edge of the piston valve, slots of the bushing, port passage and cylinder end, cut from the solids (port_geom.py), steady flow, both ways.
  python port.py END WAY OPENING LEVEL      END front|back, WAY in (steam to cylinder) | out (cylinder to exhaust), OPENING inches of slot uncovered, LEVEL 0, 1, 2
Steam as a perfect gas of gamma 1.30 started at its true p and v. One run steps the pressure behind the port through three ratios to the total pressure ahead of it.
Cd is on the engine model's own area, opening x 29.94 in (CAL.perim x pi x 12), and its own ideal flow, total pressure ahead to static pressure behind (cylinder: plane of the piston 9 in off the cover side; exhaust: top of the saddle)."""
import sys, json, os, shutil, numpy as np
from foam import *
HERE = os.path.dirname(os.path.abspath(__file__)); PERI = .794 * np.pi * 12; F = {0: 1.41, 1: 1., 2: .72}; G = 1.30; RS = 8314.46 / 18.015; GAS = dict(W=18.015, cp=RS * G / (G - 1), As=2.42e-6, Ts=1110.)
STATE = dict([('in', (190., 590., (.95, .80, .60))), ('out', (55., 380., (.90, .60, .40)))])          # psia, F ahead of the port; ratios
def vcal(p, T): return 461.5 * T / p - .0263 * (373.15 / T) ** (10 / 3) + .001
def flux(p0, v0, p): r = max(p / p0, (2 / (G + 1)) ** (G / (G - 1))); return np.sqrt(2 * G / (G - 1) * p0 / v0 * (r ** (2 / G) - r ** ((G + 1) / G)))
def mesh(end, way, op, level, np_=3):
    t = f'{end}_{way}_{op}'; f = f'{RUN}/geom/p_{t}.stl'; case = f'{RUN}/pm_{t}_L{level}'; K = json.load(open(f.replace('.stl', '.json')))
    if os.path.exists(case + '/ok') and os.path.getmtime(case + '/ok') > os.path.getmtime(f): return case, K, int(open(case + '/ok').read())
    shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/constant/triSurface'); shutil.copy(f, case + '/constant/triSurface/g.stl'); system(case, 1, 1, np_=np_); I = INCH; h = .8 * F[level]
    lo, hi = np.array(K['bbox'][:3]) - .37, np.array(K['bbox'][3:]) + .41; n = np.round((hi - lo) / h).astype(int); c = [(x, y, z) for z in (lo[2], hi[2]) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]
    put(case, 'system/blockMeshDict', 'dictionary', f'scale {I};vertices (' + ''.join('(%g %g %g)' % p for p in c) + f');blocks (hex (0 1 2 3 4 5 6 7) ({n[0]} {n[1]} {n[2]}) simpleGrading (1 1 1));edges ();boundary (far{{type patch;faces ((0 1 5 4)(0 4 7 3)(1 2 6 5)(0 3 2 1)(4 5 6 7)(3 7 6 2));}});\n')
    g = K['g']; e = K['slot'][0] if way == 'in' else K['slot'][1] - op; xa, xb = sorted((184 + g * (e - .35), 184 + g * (e + op + .35))); xc, xd = sorted((184 + g * 12.4, 184 + g * 16.2)); far = 'steam' if way == 'in' else 'exhaust'
    ann = lambda q, a, b, r, ri: f'{q}{{type searchableCylinder;point1 ({a * I} {-49.75 * I} {67 * I});point2 ({b * I} {-49.75 * I} {67 * I});radius {r * I};}}'
    reg = [('edge', xa, xb, 6.45, 3 if op < .6 else 2), ('slots', xc, xd, 7.2, 2), ('belt', xc, xd, 8.6, 1)]; pt = (184 + g * 15.2, -50.013, 34.017)
    put(case, 'system/snappyHexMeshDict', 'dictionary', 'castellatedMesh true;snap true;addLayers false;geometry{g.stl{type triSurfaceMesh;name g;regions{' + ''.join(f'{q}{{name {q};}}' for q in ('wall', 'wall_edge', 'cyl', far)) + '}}' + ''.join(ann(q, a, b, r, 0) for q, a, b, r, _ in reg) + '}\n'
        f'castellatedMeshControls{{maxLocalCells 4000000;maxGlobalCells 6000000;minRefinementCells 4;nCellsBetweenLevels 2;features ();refinementSurfaces{{g{{level (0 1);regions{{wall{{level (0 1);patchInfo{{type wall;}}}}wall_edge{{level (1 2);patchInfo{{type wall;}}}}cyl{{level (0 0);}}{far}{{level (1 1);}}}}}}}}resolveFeatureAngle 40;refinementRegions{{' + ''.join(f'{r[0]}{{mode inside;levels ((1e15 {r[4]}));}}' for r in reg) + f'}}locationInMesh ({pt[0] * I} {pt[1] * I} {pt[2] * I});allowFreeStandingZoneFaces false;}}\n'
        'snapControls{nSmoothPatch 3;tolerance 2;nSolveIter 40;nRelaxIter 5;nFeatureSnapIter 8;implicitFeatureSnap true;explicitFeatureSnap false;multiRegionFeatureSnap false;}addLayersControls{relativeSizes true;layers{}expansionRatio 1;finalLayerThickness .3;minThickness .1;nGrow 0;featureAngle 60;nRelaxIter 3;nSmoothSurfaceNormals 1;nSmoothNormals 3;nSmoothThickness 10;maxFaceThicknessRatio .5;maxThicknessToMedialRatio .3;minMedialAxisAngle 90;nBufferCellsNoExtrude 0;nLayerIter 50;}\n'
        'meshQualityControls{maxNonOrtho 65;maxBoundarySkewness 20;maxInternalSkewness 4;maxConcave 80;minVol 1e-14;minTetQuality -1e30;minArea -1;minTwist .02;minDeterminant .001;minFaceWeight .05;minVolRatio .01;minTriangleTwist -1;nSmoothScale 4;errorReduction .75;relaxed{maxNonOrtho 75;}}mergeTolerance 1e-6;\n')
    of('blockMesh', case); of('snappyHexMesh -overwrite', case); retype(case, {'cyl': 'patch', far: 'patch'}); of('checkMesh', case, check=False); s = open(case + '/log.checkMesh').read(); nc = int(re.search(r'cells:\s+(\d+)', s)[1]); b = open(case + '/constant/polyMesh/boundary').read()
    vol = float(re.search(r'Total volume = ([\d.e+-]+?)\.?\s', s)[1]) / INCH ** 3; K['mesh_volume_error'] = vol / K['volume'] - 1; assert abs(K['mesh_volume_error']) < .05, f'the mesh holds {vol:.0f} cu in, the solid {K["volume"]:.0f}'
    for q in ('cyl', far): assert re.search(q + r'\s*\{[^}]*nFaces\s+([1-9]\d+)', b), f'patch {q} is empty'
    json.dump(K, open(case + '/k.json', 'w')); open(case + '/ok', 'w').write(str(nc)); return case, K, nc
HOLD = [(100, 380), (450, 640), (700, 860)]          # steps at which each ratio is reached and left
def go(end, way, op, level, np_=3):
    m, K, nc = mesh(end, way, op, level); case = f'{RUN}/po_{end}_{way}_{op}_L{level}'; shutil.rmtree(case, ignore_errors=True); os.makedirs(case); shutil.copytree(m + '/constant', case + '/constant')
    psia, TF, pr = STATE[way]; p0 = psia * PSI; T = (TF - 32) / 1.8 + 273.15; v = vcal(p0, T); Ts = p0 * v / RS; up, dn = ('steam', 'cyl') if way == 'in' else ('cyl', 'exhaust'); W = dict(kind='wall'); thermo(case, GAS); tab = [(0, p0)] + [(s, r * p0) for (a, b), r in zip(HOLD, pr) for s in (a, b)] + [(1e9, pr[-1] * p0)]
    fields(case, dict(p=p0, T=Ts, k=10., omega=2000.), {'wall': W, 'wall_edge': W, up: dict(kind='ptot', p0=p0, T0=Ts, gamma=G, L=.1, I=.05, Uref=50.), dn: dict(kind='pout', p=p0, tab=tab, T=Ts, L=.1, Uref=50.)})
    end_ = HOLD[-1][1]; system(case, end_, end_, funcs=flow_fn([up, dn]), np_=np_); solve(case, np_, end_); mu, md = tail(case, 'm_' + up), tail(case, 'm_' + dn); pt = tail(case, 'p_' + dn); A = op * PERI * INCH ** 2; out = []
    for (a, b), r in zip(HOLD, pr):
        w = (mu[:, 0] > b - 60) & (mu[:, 0] <= b); q = md[w, 1]; pb = pt[w, 1].mean(); out.append(dict(ratio=float(pb / p0), flow_kg_s=float(q.mean()), Cd=float(q.mean() / (A * flux(p0, v, pb))), swing=float(np.ptp(q) / abs(q.mean())), imbalance=float(q.mean() / -mu[w, 1].mean() - 1)))
    o = dict(end=end, way=way, opening=op, level=level, cells=nc, p0_psia=psia, T0_F=TF, points=out, geom={k: K[k] for k in ('lap', 'exhaust_clearance', 'slot', 'volume', 'mesh_volume_error', 'areas')}); os.makedirs(HERE + '/results', exist_ok=True); json.dump(o, open(f'{HERE}/results/port_{end}_{way}_{op}_L{level}.json', 'w'), indent=0); return o
if __name__ == '__main__': o = go(sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(os.environ.get('FLOW_NP', 1))); print(json.dumps(o))
