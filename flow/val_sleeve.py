"""Validation (c): a square-edged slot in a cylinder wall uncovered by a sliding sleeve, air passing both ways. The nearest published thing to our piston valve and its bushing.
C. D. Waldron, Flow coefficients of monosleeve valves, NACA Report 717, 1941.  https://ntrs.nasa.gov/citations/19930091795
Figures 1 and 2 (ports, 4 1/2 in bore, cylinder wall 1/4 in, sleeve 3/32 in, manifold hole 1 3/4 in, all edges square), 9 (centre intake port, sleeve standing, openings .1 and .2 in) and 12 (exhaust direction, openings .1 and .3 in).
Their coefficient: measured flow over the ideal flow of equations (2) and (5) on the uncovered area, evaluated here by the same equations. Their check on a thin-plate orifice agreed with the A.S.M.E. within 2 %; their points scatter by about 3 %.
Not printed, so assumed: port outlines scaled off figure 1 (its 1 1/2 in as scale), bases of the two ports in line across the opening, 1.7 in from cylinder to the mouth of the manifold hole, 2 in from the middle of the port to the plug at the bore's closed end.
Pressure ratios are theirs; at the exhaust the pressure ahead is held and the one behind lowered, so the Reynolds number is not theirs at every point.
  python val_sleeve.py in|out OPENING LEVEL     OPENING in inches; LEVEL 0, 1, 2 (cell size 1.41 apart)"""
import sys, os, glob, json, shutil, re, numpy as np
from foam import *
HERE = os.path.dirname(os.path.abspath(__file__)); IN = .0254; RB, RS_, RO = 2.25, 2.25 + 3 / 32, 2.5 + 3 / 32; SH = dict(scale=0., width=0., corner=0., top=1.7, plug=2.) | json.loads(os.environ.get('FLOW_SHAPE', '{}')); TOP = RO + SH['top']          # FLOW_SHAPE moves what is scaled or assumed: scale, width (shares), corner (radius of the base's corners made larger, in), top, plug (in)
TEST = {('in', .1): [(1, .800), (2, .802), (4, .820), (6, .862), (7.5, .920)], ('in', .2): [(1, .801), (2, .804), (4, .821), (6, .865), (7.5, .928)], ('out', .1): [(2, .755), (10, .807), (20, .854), (30, .880), (50, .900)], ('out', .3): [(2, .690), (5, .730), (10, .800), (20, .855), (30, .880), (50, .890)]}          # read off the printed curves, +-.005
def outline0(): q = np.array([(332, 492), (335, 486), (341, 483), (505, 483), (513, 487), (517, 497), (517, 520), (513, 548), (504, 575), (490, 600), (470, 622), (462, 629), (452, 633), (443, 631), (435, 625), (336, 503)], float) / (188 / 1.5); return np.stack([q[:, 0] - (332 + 517) / 2 / (188 / 1.5), (483 / (188 / 1.5)) - q[:, 1]], 1)          # cylinder port: across, along; its base at 0, the rest below
def outline():
    "the scaled outline, moved by its reading error if asked"
    o = outline0() * (1 + SH['scale']) * (1 + SH['width'], 1.)
    if SH['corner']:          # round the two corners at the base more: cut them back along a circle
        from shapely.geometry import Polygon; q = Polygon(o).buffer(0); q = q.buffer(-SH['corner']).buffer(SH['corner'], quad_segs=16); o = np.array(q.exterior.coords)[:-1]
    return o
def geometry(op, out):
    import manifold3d as m3; M, CS = m3.Manifold, m3.CrossSection; o = outline(); fix = lambda p: max((CS([q]) for q in (p, p[::-1])), key=lambda c: c.area()); cyl = fix(o); s = o * (1, -1); s[:, 1] -= op; slv = fix(s); A = (cyl ^ slv).area()          # sleeve port: the same shape turned over, its base .1 to .3 in below the other's
    pr = lambda c: M.extrude(c, 6.).rotate((0, 0, 90)); tube = lambda r, x0, x1, n=360: M.cylinder(x1 - x0, r, r, n).rotate((0, 90, 0)).translate((x0, 0, 0)); L = (-SH['plug'], 4.5)
    f = tube(RB, *L) + (pr(slv) ^ (tube(RS_, -3, 3) - tube(RB - .02, -4, 4))) + (pr(cyl) ^ (tube(RO, -3, 3) - tube(RS_, -4, 4))) + (M.cylinder(TOP - 2., .875, .875, 128).translate((0, 0, 2.)) - tube(RO, -4, 4)) + (M.sphere(3.5, 96) ^ M.cube((8, 8, 4)).translate((-4, -4, 0))).translate((0, 0, TOP - .001))
    f = max(f.decompose(), key=lambda p: p.volume()); m = f.to_mesh(); v = np.asarray(m.vert_properties)[:, :3].astype(float); c = v[np.asarray(m.tri_verts)]; mid = c.mean(1); n = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); a = np.linalg.norm(n, axis=1); k = a > 1e-10; c, mid, n = c[k], mid[k], n[k] / a[k][:, None]
    tag = np.full(len(c), 'wall', object); tag[(n[:, 0] > .999) & (mid[:, 0] > L[1] - .01)] = 'tank'; R = np.linalg.norm(mid - (0, 0, TOP), axis=1); tag[(mid[:, 2] > TOP + .02) & (R > 3.4)] = 'room'
    with open(out, 'w') as w:
        for q in ('wall', 'tank', 'room'): i = tag == q; assert i.any(), q; w.write(f'solid {q}\n'); [w.write('facet normal %.6g %.6g %.6g\nouter loop\n' % tuple(nn) + ''.join('vertex %.8g %.8g %.8g\n' % tuple(p * IN) for p in cc) + 'endloop\nendfacet\n') for cc, nn in zip(c[i], n[i])]; w.write(f'endsolid {q}\n')
    return float(A)
def mesh(case, op, level):
    shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/constant/triSurface'); A = geometry(op, case + '/constant/triSurface/s.stl'); h = [.70, .50, .354][level]; lo = np.array((-3.8, -4., -2.7)) - .0137; n = np.ceil((np.array((4.8, 4., 8.2)) - lo) / h).astype(int); hi = lo + n * h; m = lambda *p: '(%.6g %.6g %.6g)' % tuple(np.array(p) * IN); fine = 6 if op < .15 else 5
    v = ' '.join('(%.6g %.6g %.6g)' % (x, y, z) for z in (lo[2], hi[2]) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))); system(case, 1, 1)
    put(case, 'system/blockMeshDict', 'dictionary', f'scale {IN};vertices ({v});blocks (hex (0 1 2 3 4 5 6 7) ({n[0]} {n[1]} {n[2]}) simpleGrading (1 1 1));edges ();boundary (bg{{type patch;faces ((0 3 2 1) (4 5 6 7) (0 1 5 4) (1 2 6 5) (2 3 7 6) (3 0 4 7));}});mergePatchPairs ();\n')
    put(case, 'system/surfaceFeatureExtractDict', 'dictionary', 's.stl{extractionMethod extractFromSurface;includedAngle 150;extractFromSurfaceCoeffs{includedAngle 150;}writeObj no;}\n')
    box = lambda nm, a, b, l: (f'{nm}{{type searchableBox;min {m(*a)};max {m(*b)};}}', f'{nm}{{mode inside;levels ((1E15 {l}));}}'); B = [box('slot', (-op - .07, -.85, 2.2), (.07, .85, 2.42), fine), box('port', (-op - .3, -.95, 2.0), (.3, .95, 2.75), fine - 1), box('near', (-1.2, -1., .9), (1.2, 1., TOP + .3), 3)]
    put(case, 'system/snappyHexMeshDict', 'dictionary', f'castellatedMesh true;snap true;addLayers false;geometry{{s{{type triSurfaceMesh;file "s.stl";scale 1;regions{{wall{{name wall;}}tank{{name tank;}}room{{name room;}}}}}}{"".join(b[0] for b in B)}}}castellatedMeshControls{{maxLocalCells 6000000;maxGlobalCells 9000000;minRefinementCells 0;nCellsBetweenLevels 3;features ({{file "s.eMesh";level 0;}});refinementSurfaces{{s{{level (2 2);regions{{wall{{level (2 3);patchInfo{{type wall;}}}}tank{{level (1 1);patchInfo{{type patch;}}}}room{{level (0 0);patchInfo{{type patch;}}}}}}}}}}resolveFeatureAngle 30;refinementRegions{{{"".join(b[1] for b in B)}}}locationInMesh {m(1.013, .117, .219)};allowFreeStandingZoneFaces false;}}snapControls{{nSmoothPatch 3;tolerance 2;nSolveIter 60;nRelaxIter 6;nFeatureSnapIter 12;implicitFeatureSnap false;explicitFeatureSnap true;multiRegionFeatureSnap false;}}addLayersControls{{relativeSizes true;layers{{}}expansionRatio 1.2;finalLayerThickness .3;minThickness .1;}}meshQualityControls{{maxNonOrtho 65;maxBoundarySkewness 6;maxInternalSkewness 4;maxConcave 80;minVol 1e-16;minTetQuality -1e30;minArea -1;minTwist .02;minDeterminant .001;minFaceWeight .05;minVolRatio .01;minTriangleTwist -1;nSmoothScale 4;errorReduction .75;}}writeFlags ();mergeTolerance 1e-7;\n')
    for c in ('blockMesh', 'surfaceFeatureExtract', 'snappyHexMesh -overwrite', 'checkMesh -constant'): of(c, case)
    if re.search(r'^\s*bg\s+[1-9]', open(case + '/log.checkMesh').read(), re.M): raise RuntimeError('the background box cuts into the space')
    return A, int(re.search(r'cells:\s+(\d+)', open(case + '/log.checkMesh').read()).group(1))
def ideal(p1, p2, T, A): dp = p1 - p2; return 158.17 * A / 144 * (dp * (p2 - .0755 * dp) / T) ** .5 if p2 > .529 * p1 else 76.43 * A / 144 * p1 / T ** .5          # lb/s, their equations (2) and (5): psia, F absolute, sq in
def go(way, op, level, np_=1):
    tg = os.environ.get('FLOW_TAG', ''); case = f'{RUN}/sl_{way}_{op}_L{level}{tg}'; part = glob.glob(case + '/processor0/[1-9]*'); info = case + '/mesh.json'          # a run stopped part-way is taken up at its last saved state
    if part and os.path.exists(info): A, n = json.load(open(info)); print(f'taken up at {max(float(q.split(chr(47))[-1]) for q in part):.0f}')
    else: A, n = mesh(case, op, level); json.dump((A, n), open(info, 'w'))
    T0 = 294.; P0 = 14.7 if way == 'in' else 34.7; pts = TEST[way, op]; p2 = [P0 - d if way == 'in' else P0 * 14.7 / (14.7 + d) for d, _ in pts]; N0, N1, R = 2100, 1800, 300          # steps for the first and for every other pressure; averaged over the last 1400, and over the last 700 beside it (before 24 December 2026, 20 h: 900, 600, 150 and 200)
    tab = [(0, P0 * .999), (300, p2[0]), (N0, p2[0])]; t = N0
    for a in p2[1:]: tab += [(t + R, a), (t + N1, a)]; t += N1
    thermo(case, AIR); up, dn = ('room', 'tank') if way == 'in' else ('tank', 'room'); fields(case, dict(p=P0 * PSI * .999, T=T0, k=1., omega=5000.), dict(wall=dict(kind='wall'), **{up: dict(kind='ptot', p0=P0 * PSI, T0=T0, gamma=1.4, L=.02, Uref=5.), dn: dict(kind='pout', p=p2[0] * PSI, tab=[(a, b * PSI) for a, b in tab], T=T0, L=.02, Uref=5.)}))
    system(case, t, 300, lts=True, funcs=flow_fn([up, dn]), np_=np_)
    if np_ > 1 and not part: of('decomposePar', case)
    of('rhoSimpleFoam', case, np_=np_); mi, mo, pd = (tail(case, q) for q in ('m_' + up, 'm_' + dn, 'p_' + dn)); out = []; e = N0
    for (d, c), a in zip(pts, p2):
        w = (mo[:, 0] > e - 1400) & (mo[:, 0] <= e); g2 = mo[(mo[:, 0] > e - 700) & (mo[:, 0] <= e), 1].mean(); g = mo[w, 1]; pb = pd[w, 1].mean() / PSI; C = g.mean() / .45359237 / ideal(P0, a, T0 * 1.8, A); out.append(dict(drop_psi=d, C=float(C), C_test=c, miss_pct=float((C / c - 1) * 100), moved_by_half_the_span_pct=float((g2 / g.mean() - 1) * 100), spread_pct=float(g.std() / g.mean() * 100), wobble_pct=float(np.ptp(g) / g.mean() * 100), imbalance_pct=float((mi[w, 1].mean() + g.mean()) / g.mean() * 100), p_behind_static=float(pb))); e += N1
    o = dict(shape=SH, way=way, opening=op, level=level, cells=n, area_sq_in=A, points=out, source='NACA Report 717, fig. ' + ('9' if way == 'in' else '12')); json.dump(o, open(f'{HERE}/results/sleeve_{way}_{op}_L{level}{tg}.json', 'w')); return o
if __name__ == '__main__': r = go(sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(os.environ.get('FLOW_NP', 1))); print({k: v for k, v in r.items() if k != 'points'}); [print({k: round(v, 3) for k, v in q.items()}) for q in r['points']]
