"""Mesh of the running engine. What stands still: snappyHexMesh on engine.stl (engine_geom.py). What moves: exact hexahedra, written here:
  valve_R, valve_L   the space round each valve inside its bushing, live steam between the heads, exhaust outside them. The valve is a body of revolution read from the solid (profile PV); its rings touch the bushing, so nothing leaks past them.
  cyl_fR, cyl_bR ..  the four cylinder ends round the piston rod, from a flat cover to a flat piston face that keeps the clearance volume of the solids; stretched as the piston moves.
They meet the still part on cylinders of r 6.025 and 13.51 in through cyclicACMI pairs: flow passes only where slot and space overlap, exactly as much as is uncovered.
  python engine_mesh.py CASE GEOMDIR SIZE SETTING GEAR START_DEG     SIZE: background cell in inches (2.2, 1.6, 1.15)"""
import sys, os, json, shutil, numpy as np
from foam import *
D = os.path.dirname(os.path.abspath(__file__)); IN = .0254; X0, YC, ZC, YV, ZV = 184., -44., 41., -49.75, 67.; RV, RC, XE = 6.025, 13.51, 22.3; XA, XB = 12.005, 14.995; XS = 17.4; ROD = dict(f=1.75, b=2.25); STROKE = 28.
PV = [(0, 2.9), (7.5, 2.9), (8.5, 3.0), (9.5, 3.26), (10, 3.51), (10.5, 3.76), (11, 4.2), (11.3, 4.47), (11.6, 4.9), (XA, 5.25)]          # outside of the valve body, inches from its middle: radius; the last .8 in before the ring stands as the ring's face
CLEAR = dict(f=1605., b=896.)          # clearance of each end, cu in, dense/passages.py on commit 6d28a4d
AREA = {e: np.pi * (RC ** 2 - ROD[e] ** 2) for e in 'fb'}
def flat(K):          # length of the flat-ended cylinder at dead centre
    return {e: (CLEAR[e] - K['volumes'][dict(f='front', b='back')[e] + '_R']) / AREA[e] for e in 'fb'}
def motion(setting, gear):
    d = json.load(open(D + '/../dense/valve_motion.json')); s = d['settings'][setting]['gears'][gear]['sides']; a = np.array(d['crank_deg'], float); return a, {q: (np.array(s[n]['piston_in']), np.array(s[n]['valve_in'])) for q, n in (('R', 'right'), ('L', 'left'))}
def at(a, v, deg): return np.interp(np.asarray(deg) % 360, np.r_[a, 360.], np.r_[v, v[0]])
def ring_block(X, R, nth, yc, zc):
    "hexahedra round an axis from a grid X[i,j], R[i,j]; returns points and cells, cell sides: i-, i+, j-, j+"
    ni, nj = X.shape; th = 2 * np.pi * np.arange(nth) / nth; P = np.stack([np.repeat(X[..., None], nth, 2), yc + R[..., None] * np.cos(th), zc + R[..., None] * np.sin(th)], -1).reshape(-1, 3); I = lambda i, j, k: (i * nj + j) * nth + k % nth
    i, j, k = np.meshgrid(np.arange(ni - 1), np.arange(nj - 1), np.arange(nth), indexing='ij'); i, j, k = i.ravel(), j.ravel(), k.ravel(); H = np.stack([I(i, j, k), I(i + 1, j, k), I(i + 1, j + 1, k), I(i, j + 1, k), I(i, j, k + 1), I(i + 1, j, k + 1), I(i + 1, j + 1, k + 1), I(i, j + 1, k + 1)], 1); return P, H, (i, j, ni - 2, nj - 2)
FACE = dict(kl=(0, 3, 2, 1), kh=(4, 5, 6, 7), jl=(0, 1, 5, 4), jh=(3, 7, 6, 2), il=(0, 4, 7, 3), ih=(1, 2, 6, 5))
def poly(case, blocks):
    "blocks: (zone, P, H, idx, {side: patch}); writes constant/polyMesh in metres"
    P = []; F = []; own = []; tag = []; zone = {}; np0 = nc = 0; names = sorted({p for b in blocks for p in b[4].values()})
    for z, p, H, (i, j, im, jm), sides in blocks:
        n = len(H); zone.setdefault(z, []).append(np.arange(nc, nc + n)); on = dict(il=i == 0, ih=i == im, jl=j == 0, jh=j == jm, kl=np.zeros(n, bool), kh=np.zeros(n, bool))
        for s, c in FACE.items(): F.append(H[:, c] + np0); own.append(np.arange(n) + nc); t = np.full(n, -1); t[on[s]] = names.index(sides[s]) if s in sides else -1; tag.append(t)
        P.append(p * IN); np0 += len(p); nc += n
    P, F, own, tag = np.vstack(P), np.vstack(F), np.concatenate(own), np.concatenate(tag)
    vol = lambda: None; key = np.sort(F, 1); o = np.lexsort(key.T[::-1]); k = key[o]; same = np.r_[(k[1:] == k[:-1]).all(1), False]; a, b = o[:-1][same[:-1]], o[1:][same[:-1]]; inner = np.zeros(len(F), bool); inner[a] = inner[b] = True
    if (tag[inner] >= 0).any() or (tag[~inner] < 0).any(): raise RuntimeError('a side of a block has no name, or an inner face has one')
    lo = own[a] < own[b]; m, s = np.where(lo, a, b), np.where(lo, b, a); q = np.lexsort((own[s], own[m])); m, s = m[q], s[q]; B = np.where(~inner)[0]; B = B[np.lexsort((own[B], tag[B]))]; Fo = np.vstack([F[m], F[B]]); O = np.concatenate([own[m], own[B]]); N = own[s]
    d = case + '/constant/polyMesh'; os.makedirs(d, exist_ok=True); w = lambda f, cls, body: open(f'{d}/{f}', 'w').write(hdr(cls, f) + body)
    w('points', 'vectorField', f'{len(P)}\n(\n' + '\n'.join('(%.12g %.12g %.12g)' % tuple(x) for x in P) + '\n)\n'); w('faces', 'faceList', f'{len(Fo)}\n(\n' + '\n'.join('4(%d %d %d %d)' % tuple(x) for x in Fo) + '\n)\n'); w('owner', 'labelList', f'{len(O)}\n(\n' + '\n'.join(map(str, O)) + '\n)\n'); w('neighbour', 'labelList', f'{len(N)}\n(\n' + '\n'.join(map(str, N)) + '\n)\n')
    st = len(m); bd = ''
    for t, n in enumerate(names): c = int((tag[B] == t).sum()); bd += f'{n}{{type {"wall" if n.startswith("wall") else "patch"};nFaces {c};startFace {st};}}\n'; st += c
    w('boundary', 'polyBoundaryMesh', f'{len(names)}\n(\n{bd})\n'); w('cellZones', 'regIOobject', f'{len(zone)}\n(\n' + ''.join(f'{z}{{type cellZone;cellLabels List<label> {sum(map(len, v))}({" ".join(map(str, np.concatenate(v)))});}}\n' for z, v in zone.items()) + ')\n'); return nc
def grade(a, b, n, d0, d1):          # n steps from a to b, sizes in proportion d0 at a to d1 at b
    q = np.r_[0, np.cumsum(np.linspace(d0, d1, n))]; return a + (b - a) * q / q[-1]
def moving(case, K, h, pose):
    "h: cell size at the slots, in; pose: {side: (piston_in, valve_in)}"
    L = flat(K); bl = []; info = {}
    for q, s in (('R', 1), ('L', -1)):
        pi, va = pose[q]; nt = int(round(2 * np.pi * RV / (1.5 * h) / 4) * 4); yv, yc = s * YV, s * YC; share = lambda x: np.interp(x, [-XE, -XB, XB, XE], [0, 1, 1, 0])
        nr = max(6, round(1.6 / h)); xs = np.unique(np.round(np.r_[grade(0, 8, round(8 / (2.5 * h)), 1.5, 1.), grade(8, XA, round((XA - 8) / h), 1.3, .7)], 6)); xs = np.r_[-xs[:0:-1], xs]; ri = np.interp(np.abs(xs), *np.array(PV).T); t = np.linspace(0, 1, nr + 1); X = np.repeat(xs[:, None], nr + 1, 1) + va * 1.; R = ri[:, None] + (RV - ri[:, None]) * t
        P, H, ix = ring_block(X0 + X, R, nt, yv, ZV); bl.append(('valve_' + q, P, H, ix, dict(il='wall_valve_' + q, ih='wall_valve_' + q, jl='wall_valve_' + q, jh='VS_' + q)))
        for g in (1, -1):
            xe = grade(XB, XE, round((XE - XB) / (1.3 * h)), .7, 1.3); xe = xe + va * g * np.interp(xe, [XB, XE], [1, 0]); xe = np.sort(g * xe); nq = max(8, round(4.7 / (2 * h))); X = np.repeat(xe[:, None], nq + 1, 1); R = np.repeat(grade(1.25, RV, nq, 1.3, .8)[None], len(xe), 0); P, H, ix = ring_block(X0 + X, R, nt, yv, ZV)
            v, c = ('il', 'ih') if g > 0 else ('ih', 'il'); bl.append(('valve_' + q, P, H, ix, {v: 'wall_valve_' + q, c: 'wall_chest', 'jl': 'wall_valve_' + q, 'jh': 'VS_' + q}))
        ntc = int(round(2 * np.pi * RC / (2.2 * h) / 4) * 4); nq = round((RC - 2) / (3 * h)); na = round(3.6 / h)
        for e, g in (('f', 1), ('b', -1)):
            l = L[e] + (STROKE_ - pi if g > 0 else pi); x = np.sort(np.linspace(g * XS, g * (XS - l), na + 1)); X = np.repeat(x[:, None], nq + 1, 1); R = np.repeat(grade(ROD[e], RC, nq, 1.4, .6)[None], na + 1, 0); P, H, ix = ring_block(X0 + X, R, ntc, yc, ZC); c, v = ('ih', 'il') if g > 0 else ('il', 'ih')
            bl.append((f'cyl_{e}{q}', P, H, ix, {c: 'wall_cover', v: f'wall_piston_{e}{q}', 'jl': 'wall_rod', 'jh': f'CS_{e}{q}'})); info[f'cyl_{e}{q}'] = dict(x_cover=g * XS, x_piston=g * (XS - l))
    return poly(case, bl), dict(flat=L, zones=info, valve={q: pose[q][1] for q in pose})
STROKE_ = 27.9688          # as read by motion on the solids, play of the main rod included
def still(case, K, geo, size, front=True, top=84.):
    "snappyHexMesh in case; size: background cell, in"
    shutil.rmtree(case, ignore_errors=True); os.makedirs(case + '/constant/triSurface'); os.symlink(os.path.abspath(geo + '/engine.stl'), case + '/constant/triSurface/engine.stl'); A = K['areas']; lo, hi = ((140, -66, 20), (228, 66, 183)) if front else ((153, -66, 20), (215, 66, top)); lo, hi = np.array(lo, float) - .137, np.array(hi, float); n = np.ceil((hi - lo) / size).astype(int); hi = lo + n * size
    v = ' '.join('(%.6g %.6g %.6g)' % (x, y, z) for z in (lo[2], hi[2]) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1])))
    system(case, 1, 1); put(case, 'system/blockMeshDict', 'dictionary', f'scale {IN};vertices ({v});blocks (hex (0 1 2 3 4 5 6 7) ({n[0]} {n[1]} {n[2]}) simpleGrading (1 1 1));edges ();boundary (bg{{type patch;faces ((0 3 2 1) (4 5 6 7) (0 1 5 4) (1 2 6 5) (2 3 7 6) (3 0 4 7));}});mergePatchPairs ();\n')
    put(case, 'system/surfaceFeatureExtractDict', 'dictionary', 'engine.stl{extractionMethod extractFromSurface;includedAngle 140;extractFromSurfaceCoeffs{includedAngle 140;}writeObj no;}\n')
    lev = lambda q: 3 if q[:2] in ('SV', 'SC') or q == 'wall_nozzle' else 1 if q in ('wall_box', 'tubes') else 2; reg = ''.join(f'{q}{{level ({lev(q)} {lev(q)});patchInfo{{type {"wall" if q.startswith("wall") else "patch"};}}}}' for q in A); m = lambda *p: '(%.6g %.6g %.6g)' % tuple(x * IN for x in p); R = 'engine{type triSurfaceMesh;file "engine.stl";scale 1;regions{' + ''.join(f'{q}{{name {q};}}' for q in A) + '}}'; ref = ''
    for q, y in (('R', YC), ('L', -YC)):          # the mouth of the port between bushing end and cover spigot
        for e, g in (('f', 1), ('b', -1)): R += f'slit_{e}{q}{{type searchableCylinder;point1 {m(X0 + g * 14.9, y, ZC)};point2 {m(X0 + g * 17.6, y, ZC)};radius {14.35 * IN};}}'; ref += f'slit_{e}{q}{{mode inside;levels ((1E15 3));}}'
    if front: R += f'jet{{type searchableCylinder;point1 {m(184, 0, 96)};point2 {m(184, 0, 122)};radius {7.5 * IN};}}pipe{{type searchableCylinder;point1 {m(184, 0, 78)};point2 {m(184, 0, 182)};radius {12.5 * IN};}}'; ref += 'jet{mode inside;levels ((1E15 3));}pipe{mode inside;levels ((1E15 2));}'
    loc = ' '.join(f'({m(*K["inside"][k][:3])} still_{k})' for k in K['volumes'])
    put(case, 'system/snappyHexMeshDict', 'dictionary', f'castellatedMesh true;snap true;addLayers false;geometry{{{R}}}castellatedMeshControls{{maxLocalCells 4000000;maxGlobalCells 9000000;minRefinementCells 0;nCellsBetweenLevels 2;features ({{file "engine.eMesh";level 0;}});refinementSurfaces{{engine{{level (1 2);regions{{{reg}}}}}}}resolveFeatureAngle 40;refinementRegions{{{ref}}}locationsInMesh ({loc});allowFreeStandingZoneFaces false;}}snapControls{{nSmoothPatch 3;tolerance 2;nSolveIter 60;nRelaxIter 6;nFeatureSnapIter 12;implicitFeatureSnap false;explicitFeatureSnap true;multiRegionFeatureSnap true;}}addLayersControls{{relativeSizes true;layers{{}}expansionRatio 1.2;finalLayerThickness .3;minThickness .1;}}meshQualityControls{{maxNonOrtho 65;maxBoundarySkewness 6;maxInternalSkewness 4;maxConcave 80;minVol 1e-14;minTetQuality -1e30;minArea -1;minTwist .02;minDeterminant .001;minFaceWeight .05;minVolRatio .01;minTriangleTwist -1;nSmoothScale 4;errorReduction .75;}}writeFlags ();mergeTolerance 1e-7;\n')
    for c in ('blockMesh', 'surfaceFeatureExtract', 'snappyHexMesh -overwrite'): of(c, case)
    return ncells(case)
def ncells(case):
    import re; return int(re.search(r'nCells: ?(\d+)', open(case + '/constant/polyMesh/owner', errors='replace').read(3000)).group(1)) if 'nCells' in open(case + '/constant/polyMesh/owner', errors='replace').read(3000) else None
def read_mesh(case):
    "points, faces (list), patches of a mesh written in ascii or binary by OpenFOAM"
    import re; d = case + '/constant/polyMesh/'; rd = lambda f: open(d + f, 'rb').read()
    def body(b): i = b.index(b'}') + 1; m = re.compile(rb'\s*(?://[^\n]*\n\s*)*(\d+)\s*\(').search(b, i); return b, int(m.group(1)), m.end()
    b, n, i = body(rd('points')); P = np.frombuffer(b, '<f8', 3 * n, i).reshape(-1, 3); b, n, i = body(rd('faces')); o = np.frombuffer(b, '<i4', n, i); m = re.compile(rb'\)\s*(\d+)\s*\(').search(b, i + 4 * n); v = np.frombuffer(b, '<i4', int(m.group(1)), m.end())
    t = rd('boundary').decode(); t = t[t.index('('):]; return P, o, v, {a: (int(c), int(e)) for a, c, e in re.findall(r'(\w+)\s*\{[^}]*?nFaces\s+(\d+);\s*startFace\s+(\d+);', t)}
def areas(case):
    P, o, v, B = read_mesh(case); A = {}
    for n, (c, s) in B.items():
        a = 0.
        for f in range(s, s + c): p = P[v[o[f]:o[f + 1]]]; a += np.linalg.norm(np.cross(p - p[0], np.roll(p, -1, 0) - p[0]).sum(0)) / 2
        A[n] = a / IN ** 2
    return A
def check(case, K, front):
    "openings of the mesh against the solids; a space clipped or an opening lost stops here"
    A = areas(case); bad = []; A['bg'] = A.get('bg', 0); print('mesh area / solid area:', {n: round(A.get(n, 0) / a, 3) for n, a in K['areas'].items()})
    if A['bg'] > 0: bad.append('the background box cuts into a space')
    bad += [f'{n}: {A.get(n, 0):.1f} of {a:.1f} sq in' for n, a in K['areas'].items() if not n.startswith('wall') and abs(A.get(n, 0) / a - 1) > .06]
    if bad: raise RuntimeError('; '.join(bad))
PAIRS = [(f'SV_{q}', f'VS_{q}') for q in 'RL'] + [(f'SC_{e}{q}', f'CS_{e}{q}') for q in 'RL' for e in 'fb']
def build(case, geo, size, setting, gear, start, front=True):
    K = json.load(open(geo + '/engine.json')); mock = 'mock' in str(K['source']); front = front and not mock; a, mo = motion(setting, gear); pose = {q: (float(at(a, p, start)), float(at(a, v, start))) for q, (p, v) in mo.items()}; n1 = still(case, K, geo, size, front, 134. if mock else 84.); mv = case + '_mv'; shutil.rmtree(mv, ignore_errors=True); os.makedirs(mv); system(mv, 1, 1); n2, info = moving(mv, K, size / 8 * 1.15, pose)
    of('checkMesh -constant', mv, check=False); of(f'mergeMeshes -overwrite . {os.path.abspath(mv)}', case); o = ''
    for a_, b_ in PAIRS:
        for q, r in ((a_, b_), (b_, a_)): o += f'{{name {q}_c;patchInfo{{type cyclicACMI;nonOverlapPatch {q}_w;neighbourPatch {r}_c;}}constructFrom patches;patches ({q});}}{{name {q}_w;patchInfo{{type wall;}}constructFrom patches;patches ({q});}}'
    check(case, K, front); put(case, 'system/createPatchDict', 'dictionary', f'pointSync false;patches ({o});\n'); of('createPatch -overwrite', case); of('checkMesh -constant -allTopology', case, check=False); info.update(source=K['source'], clearance_cu_in=CLEAR, size=size, cells=[n1, n2], start=start, setting=setting, gear=gear, pose=pose); json.dump(info, open(case + '/mesh.json', 'w'), indent=1); return info
if __name__ == '__main__': c, g_, z, s_, gr, st_ = sys.argv[1:7]; print(json.dumps(build(os.path.abspath(c), os.path.expanduser(g_), float(z), s_, gr, float(st_), 'steam' not in sys.argv))[:900])
