#!/usr/bin/env python
"""The dense machine as STEP, AP242 with tessellated solids. One file for each subsystem and one for the whole engine.
    . ~/shop/env.sh; python cad/dense/step.py            all sixteen and the whole
                     python cad/dense/step.py tender     one (or several) of them;  --each  all sixteen without the whole;  --whole  only the whole
                     python cad/dense/step.py --from=dense/frozen     from another folder of part files
                     python cad/dense/step.py --check tender rods     reads files back with OpenCascade, counts the pieces and compares the volume
Every solid is stored once in its own axes and placed as often as it is used: 300 equal rivets are one body and 300 occurrences. Units are inches. x forward, y to the engine's left, z up from the rail.
STEP places a part by turning and moving only, so a left-hand twin is stored as a second, mirrored body, and a lump of coal, which our files scale, is stored at its true size.
The faces are flat triangles (that is what the builders made), not smooth surfaces: right for looking, measuring, meshing and printing, wrong for milling from. Files are .stpz, STEP text packed with gzip, which some CAD programs open as it is; if yours does not: gunzip < x.stpz > x.stp"""
import os, sys, json, gzip, zlib, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(HERE + '/../..'); DENSE = ROOT + '/dense'; sys.path.insert(0, DENSE); 
COL = dict(paint_green=(.05, .10, .08), paint_black=(.06, .06, .065), smokebox=(.12, .12, .125), cast=(.20, .19, .18), forged=(.25, .24, .23), turned=(.70, .70, .72), ground=(.80, .80, .81), steel=(.48, .48, .50), rail_dirty=(.33, .24, .19), brass=(.78, .60, .28), bronze=(.66, .47, .27), copper=(.75, .43, .30), lagging=(.80, .77, .70), brick=(.55, .32, .24), firebrick=(.72, .62, .48), fire=(1, .5, .15), coal=(.07, .07, .075), rubber=(.08, .08, .08), hose=(.15, .13, .12), wood=(.50, .33, .20), glass=(.75, .82, .82), gauge_face=(.92, .90, .84), leather=(.35, .22, .14), gold=(.85, .67, .30), red=(.55, .10, .08), white=(.88, .88, .86), soot=(.09, .09, .09), lime=(.75, .73, .69), tube=(.40, .35, .32))
def q(s): return s.replace('\\', '\\\\').replace("'", "''")
def f3(a):
    "numbers with at most 4 places, short"
    return [('%.4f' % v).rstrip('0') if v % 1 else '%d.' % v for v in a]
def split(p):
    """one kind of piece -> [(V, F, [rigid 4x4...])]: STEP can turn and move but neither mirror nor scale, so those get bodies of their own"""
    V, F, T = p['V'].astype(float), p['F'], p['T'].astype(float); G = {}
    for t in T:
        A = t[:3, :3]; d = np.linalg.det(A); s = np.cbrt(abs(d)); R = A / s; stretch = np.abs(R @ R.T - np.eye(3)).max() > 2e-5; key = ('own', len(G)) if stretch else (round(s, 5), d < 0); G.setdefault(key, []).append((t, s, d < 0, stretch))
    out = []
    for key, L in G.items():
        t, s, m, stretch = L[0]
        if stretch: v = V @ t[:3, :3].T; out.append((v, F[:, ::-1] if m else F, [np.block([[np.eye(3), t[:3, 3:]], [np.zeros((1, 3)), 1]])])); continue
        v = V * s * ((1, -1, 1) if m else (1, 1, 1)); T_ = []
        for t, s_, m_, _ in L:
            R = t[:3, :3] / s_ @ (np.diag((1., -1., 1.)) if m else np.eye(3)); u, _, w = np.linalg.svd(R); M = np.eye(4); M[:3, :3] = u @ w; M[:3, 3] = t[:3, 3]; T_.append(M)
        out.append((v, F[:, ::-1] if m else F, T_))
    return out
class Step:
    def __init__(s, name): s.name = name; s.n = 0; s.z = zlib.compressobj(6, zlib.DEFLATED, 31); s.b = []; s.size = 0; s.kids = []; s.pieces = 0; s.vol = 0.; s.bodies = 0; s.tri = 0; s.col = {}; s.styled = []; s.head()
    def w(s, t): s.n += 1; l = f'#{s.n}={t};\n'; s.size += len(l); s.b.append(l); return s.n
    def raw(s, l): s.size += len(l); s.b.append(l)
    def head(s):
        s.raw("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('Pennsylvania Railroad K4s No. 1737 of 1914, %s: FACETED closed solids (flat triangles, not exact surfaces), each stored once and placed many times. Inches.'),'2;1');\nFILE_NAME('%s.stp','%s',(''),(''),'machine/cad/dense/step.py','','');\nFILE_SCHEMA(('AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF { 1 0 10303 442 3 1 4 }'));\nENDSEC;\nDATA;\n" % (s.name, s.name, time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()))); w = s.w
        a = w("APPLICATION_CONTEXT('managed model based 3d engineering')"); w(f"APPLICATION_PROTOCOL_DEFINITION('international standard','ap242_managed_model_based_3d_engineering',2020,#{a})"); s.pc = w(f"PRODUCT_CONTEXT('',#{a},'mechanical')"); s.dc = w(f"PRODUCT_DEFINITION_CONTEXT('part definition',#{a},'design')")
        mm = w("(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.))"); dim = w("DIMENSIONAL_EXPONENTS(1.,0.,0.,0.,0.,0.,0.)"); me = w(f"LENGTH_MEASURE_WITH_UNIT(LENGTH_MEASURE(25.4),#{mm})"); L = w(f"(CONVERSION_BASED_UNIT('INCH',#{me})LENGTH_UNIT()NAMED_UNIT(#{dim}))"); A = w("(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.))"); O = w("(NAMED_UNIT(*)SI_UNIT($,.STERADIAN.)SOLID_ANGLE_UNIT())"); U = w(f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-4),#{L},'distance_accuracy_value','')")
        s.cx = w(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#{U}))GLOBAL_UNIT_ASSIGNED_CONTEXT((#{L},#{A},#{O}))REPRESENTATION_CONTEXT('',''))"); s.Z = w("DIRECTION('',(0.,0.,1.))"); s.X = w("DIRECTION('',(1.,0.,0.))"); s.O = w("CARTESIAN_POINT('',(0.,0.,0.))"); s.ax = w(f"AXIS2_PLACEMENT_3D('',#{s.O},#{s.Z},#{s.X})")
    def product(s, name, note=''):
        p = s.w(f"PRODUCT('{q(name)}','{q(name)}','{q(note)}',(#{s.pc}))"); s.w(f"PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,(#{p}))"); f = s.w(f"PRODUCT_DEFINITION_FORMATION('','',#{p})"); d = s.w(f"PRODUCT_DEFINITION('design','',#{f},#{s.dc})"); return d, s.w(f"PRODUCT_DEFINITION_SHAPE('','',#{d})")
    def colour(s, m):
        if m not in s.col: r = COL.get(m, (.5, .5, .5)); c = s.w("COLOUR_RGB('%s',%s)" % (m, ','.join(f3(r)))); a = s.w(f"FILL_AREA_STYLE_COLOUR('',#{c})"); b = s.w(f"FILL_AREA_STYLE('',(#{a}))"); d = s.w(f"SURFACE_STYLE_FILL_AREA(#{b})"); e = s.w(f"SURFACE_SIDE_STYLE('',(#{d}))"); g = s.w(f"SURFACE_STYLE_USAGE(.BOTH.,#{e})"); s.col[m] = s.w(f"PRESENTATION_STYLE_ASSIGNMENT((#{g}))")
        return s.col[m]
    def body(s, name, mat, tag, V, F):
        "a part of its own -> (product definition, its shape representation)"
        d, ds = s.product(name, f'{mat}; sizes {tag}'); P = ','.join('(' + ','.join(f3(v)) + ')' for v in V); c = s.w(f"COORDINATES_LIST('',{len(V)},({P}))"); T = ','.join('(%d,%d,%d)' % tuple(t) for t in (F + 1).tolist()); t = s.w(f"TRIANGULATED_FACE('',#{c},{len(V)},(),$,(),({T}))"); b = s.w(f"TESSELLATED_SOLID('{q(name)}',(#{t}),$)")
        r = s.w(f"TESSELLATED_SHAPE_REPRESENTATION('{q(name)}',(#{s.ax},#{b}),#{s.cx})"); s.w(f"SHAPE_DEFINITION_REPRESENTATION(#{ds},#{r})"); s.styled.append(s.w(f"STYLED_ITEM('',(#{s.colour(mat)}),#{b})")); s.bodies += 1; s.tri += len(F); return d, r
    def group(s, name, note, kids):
        "an assembly of [(name, product definition, representation, 4x4)]"
        d, ds = s.product(name, note); A = []
        for _, _, _, M in kids:
            if np.abs(M - np.eye(4)).max() < 1e-9: A.append(s.w(f"AXIS2_PLACEMENT_3D('',#{s.O},#{s.Z},#{s.X})")); continue
            p = s.w("CARTESIAN_POINT('',(%s))" % ','.join(f3(M[:3, 3]))); z, x = (s.w("DIRECTION('',(%s))" % ','.join(('%.7f' % (v + 0.)).rstrip('0') for v in M[:3, i])) for i in (2, 0)); A.append(s.w(f"AXIS2_PLACEMENT_3D('',#{p},#{z},#{x})"))
        r = s.w(f"SHAPE_REPRESENTATION('{q(name)}',({','.join('#%d' % a for a in [s.ax] + A)}),#{s.cx})"); s.w(f"SHAPE_DEFINITION_REPRESENTATION(#{ds},#{r})")
        for i, ((n, kd, kr, _), a) in enumerate(zip(kids, A)): u = s.w(f"NEXT_ASSEMBLY_USAGE_OCCURRENCE('{i + 1}','{q(n)}','',#{d},#{kd},$)"); us = s.w(f"PRODUCT_DEFINITION_SHAPE('','',#{u})"); t = s.w(f"ITEM_DEFINED_TRANSFORMATION('','',#{s.ax},#{a})"); rr = s.w(f"(REPRESENTATION_RELATIONSHIP('','',#{kr},#{r})REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION(#{t})SHAPE_REPRESENTATION_RELATIONSHIP())"); s.w(f"CONTEXT_DEPENDENT_SHAPE_REPRESENTATION(#{rr},#{us})")
        return d, r
    def subsystem(s, sub, parts):
        kids = []
        for p in parts:
            for V, F, T in split(p):
                a = V[F]; v = float(np.einsum('ij,ij->i', a[:, 0], np.cross(a[:, 1], a[:, 2])).sum() / 6); d, r = s.body(p['name'], p['mat'], p['tag'], V, F); kids += [(p['name'], d, r, M) for M in T]; s.pieces += len(T); s.vol += v * len(T)
        return s.group(sub, 'subsystem', kids)
    def save(s, folder=HERE):
        s.w(f"MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',({','.join('#%d' % a for a in s.styled)}),#{s.cx})"); s.raw('ENDSEC;\nEND-ISO-10303-21;\n'); b = ''.join(s.b).encode(); s.b = []; out = f'{folder}/{s.name}.stpz'
        if os.path.exists(f'{folder}/{s.name}.stp'): os.remove(f'{folder}/{s.name}.stp')
        with open(out + '.part', 'wb') as g: g.write(gzip.compress(b, 9, mtime=0))
        os.replace(out + '.part', out); return dict(file=os.path.basename(out), bytes=os.path.getsize(out), plain=len(b), pieces=s.pieces, bodies=s.bodies, triangles=s.tri, volume_in3=round(s.vol, 2))
def bounds(P): W = [p['V'].astype(float) @ t[:3, :3].T + t[:3, 3] for p in P for t in p['T'].astype(float)]; return [round(float(v), 4) for v in np.r_[np.min([w.min(0) for w in W], 0), np.max([w.max(0) for w in W], 0)]]
def write(subs=None, whole=True, folder=HERE, source=None, each=True):
    "each: a file for every subsystem, smallest first; whole: one file that places the sixteen subsystems as assemblies"
    import kit, layout; J = f'{folder}/files.json'; R = json.load(open(J)) if os.path.exists(J) else {}; where = source or kit.OUT; size = lambda q: os.path.getsize(f'{where}/{q}.npz'); subs = [q for q in subs or layout.SUBS if os.path.exists(f'{where}/{q}.npz')]
    for sub in sorted(subs, key=size) if each else ():
        t = time.time(); s = Step(sub); P = kit.load_all([sub], source); s.subsystem(sub, P); R[sub] = dict(s.save(folder), box_in=bounds(P)); json.dump(R, open(J, 'w'), indent=1); print(f"   {R[sub]['file']}: {s.pieces:,} pieces from {s.bodies:,} bodies, {R[sub]['plain'] / 1e6:.1f} MB of text, {R[sub]['bytes'] / 1e6:.2f} MB packed, {time.time() - t:.0f} s", flush=True); del s
    if whole:
        t = time.time(); W = Step('k4s_1737'); kids = []
        for sub in subs: d, r = W.subsystem(sub, kit.load_all([sub], source)); kids.append((sub, d, r, np.eye(4)))
        W.group('Pennsylvania Railroad K4s No. 1737', 'engine and tender', kids); R[W.name] = W.save(folder); json.dump(R, open(J, 'w'), indent=1); print(f"   {R[W.name]['file']}: {W.pieces:,} pieces from {W.bodies:,} bodies, {R[W.name]['plain'] / 1e6:.1f} MB of text, {R[W.name]['bytes'] / 1e6:.2f} MB packed, {time.time() - t:.0f} s", flush=True)
    return R
def check(names, folder=HERE, source=None):
    "read files back with OpenCascade as an assembly; count the placed solids; volume from the triangles as they stand in place. source: the folder of solids they were written from; then every piece is also looked for at its own place"
    import tempfile; from OCP.STEPCAFControl import STEPCAFControl_Reader; from OCP.TDocStd import TDocStd_Document; from OCP.TCollection import TCollection_ExtendedString; from OCP.XCAFDoc import XCAFDoc_DocumentTool; from OCP.TopExp import TopExp_Explorer; from OCP.TopAbs import TopAbs_FACE, TopAbs_SOLID, TopAbs_REVERSED; from OCP.TopoDS import TopoDS; from OCP.BRep import BRep_Tool; from OCP.TopLoc import TopLoc_Location; from OCP.Interface import Interface_Static; from OCP.IFSelect import IFSelect_RetDone; import OCP
    as_face = getattr(TopoDS, 'Face_s', None) or TopoDS.Face; R = json.load(open(f'{folder}/files.json')); ok = True; Interface_Static.SetIVal_s('read.step.tessellated', 1)
    try: from OCP.collections import Sequence_TDF_Label as seq          # OpenCascade 8
    except ImportError: from OCP.TDF import TDF_LabelSequence as seq      # OpenCascade 7
    for n in names:
        r = R[n]; f = f"{folder}/{r['file']}"; t = time.time(); tmp = None
        if f.endswith('z'): tmp = tempfile.NamedTemporaryFile(suffix='.stp', delete=False); tmp.write(gzip.open(f).read()); tmp.close(); f = tmp.name
        rd = STEPCAFControl_Reader(); st = rd.ReadFile(f); doc = TDocStd_Document(TCollection_ExtendedString('XmlXCAF')); good = st == IFSelect_RetDone and rd.Transfer(doc)
        if tmp: os.remove(f)
        if not good: print(n, 'does not read:', st); ok = False; continue
        tool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); L = seq(); tool.GetFreeShapes(L); lo = np.full(3, 1e9); hi = -lo; B = []; pieces = 0; vol = 0.; tri = 0
        for i in range(1, L.Length() + 1):
            sh = tool.GetShape_s(L.Value(i)); e = TopExp_Explorer(sh, TopAbs_FACE)
            while e.More():
                fc = as_face(e.Current()); loc = TopLoc_Location(); g = BRep_Tool.Triangulation_s(fc, loc); pieces += 1
                if g is not None:
                    T = loc.Transformation(); M = np.array([[T.Value(a, b) for b in range(1, 5)] for a in range(1, 4)]); P = np.array([(lambda p: (p.X(), p.Y(), p.Z()))(g.Node(k)) for k in range(1, g.NbNodes() + 1)]) @ M[:, :3].T + M[:, 3]; B.append(np.r_[P.min(0), P.max(0)] / 25.4); lo = np.minimum(lo, P.min(0)); hi = np.maximum(hi, P.max(0)); F = np.array([g.Triangle(k).Get() for k in range(1, g.NbTriangles() + 1)]) - 1; a = P[F]; v = np.einsum('ij,ij->i', a[:, 0], np.cross(a[:, 1], a[:, 2])).sum() / 6; vol += -v if fc.Orientation() == TopAbs_REVERSED else v; tri += len(F)
                e.Next()
        vol /= 25.4 ** 3; box = np.r_[lo, hi] / 25.4; off = np.abs(box - np.array(r['box_in'])).max() if 'box_in' in r else None; good = (off is None or off < .005) and pieces == r['pieces'] and abs(vol - r['volume_in3']) < 2e-3 * abs(r['volume_in3']); place = 'places not compared (give --from=)'
        if source:
            import kit; from scipy.spatial import cKDTree; X = np.array([np.r_[w.min(0), w.max(0)] for p in kit.load_all([n], source) for t4 in p['T'].astype(float) for w in [p['V'].astype(float) @ t4[:3, :3].T + t4[:3, 3]]]); B = np.array(B); near = max(cKDTree(B).query(X)[0].max(), cKDTree(X).query(B)[0].max()); good = good and near < .01; place = f'every piece within {near:.4f} in of its place' if near < .01 else f'A PIECE IS {near:.2f} in FROM ITS PLACE'
        ok &= good; print(f"   {n}: OpenCascade finds {pieces:,} pieces (written {r['pieces']:,}) and {vol:,.1f} cu in (written {r['volume_in3']:,.1f}); {'outer bounds not listed' if off is None else f'bounds within {off:.4f} in'}; {place}; {'agrees' if good else 'DOES NOT AGREE'}; {time.time() - t:.0f} s", flush=True)
    return ok
if __name__ == '__main__':
    a = [v for v in sys.argv[1:] if not v.startswith('--')]
    src = next((os.path.abspath(v[7:]) for v in sys.argv if v.startswith('--from=')), None)
    if '--check' in sys.argv: sys.exit(0 if check(a or ['tender', 'rods'], source=src) else 1)
    write(a or None, whole=(not a and '--each' not in sys.argv) or '--whole' in sys.argv, each='--whole' not in sys.argv, source=src)
