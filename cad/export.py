#!/usr/bin/env python
"""Exchange files from the same solids as the model.
   python export.py step       step/<node>.step, millimetres, each in the coordinates of its own pivot (left-hand twins are mirror images and are not repeated)
   python export.py assembly   step/k4s_assembly.step.gz, the engine and tender placed at crank angle 0
   python export.py print      print/*.stl and valve_gear_1-8.3mf: one side of the valve gear at 1/8 scale, one closed body a part, laid flat, holes open for drill rod
   python export.py shop       shop/union_link.step: the five pieces of drawing UL-2, right hand, millimetres, origin at the centre of the big eye
   python export.py dxf        dxf/*.dxf: profiles of the flat parts, full size, inches"""
import sys, os, math, gzip, shutil, time, json, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/src')
from concurrent.futures import ProcessPoolExecutor
import params, assembly
from kit import *
from build123d import Compound, export_step, GeomType, Location
MM = 25.4

def mm(s):
    """Inches to millimetres about the origin. (Shape.scale leaves the offset of a moved body unscaled.)"""
    from OCP.gp import gp_Trsf, gp_Pnt; from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform; from build123d import Shape
    t = gp_Trsf(); t.SetScale(gp_Pnt(0, 0, 0), MM); o = BRepBuilderAPI_Transform(s.wrapped, t, True).Shape(); return Compound(o) if o.ShapeType().name == 'TopAbs_COMPOUND' else Shape.cast(o)
def station(p):
    """(x, y, z) or (x, y, z, qx, qy, qz, qw) in inches to a place in millimetres."""
    from OCP.gp import gp_Trsf, gp_Quaternion, gp_Vec
    t = gp_Trsf()
    if len(p) > 3: t.SetRotation(gp_Quaternion(*map(float, p[3:7])))
    t.SetTranslationPart(gp_Vec(*(float(c) * MM for c in p[:3]))); return Location(t)
def solids_of(n):
    L = []
    for p in n.parts: L.append((f"{n.name}_{p['mat']}", p['shape']))
    return L
def group(name):
    P = assembly.setup(params.load()); f = next(g for g in assembly.GROUPS if g.__name__ == name); rows = []; out = HERE + '/step'
    for n in f(P):
        if n.twin or n.name.startswith('fine_') or n.name.endswith('_section'): continue
        kids = []
        for lab, s in solids_of(n): q = mm(s); q.label = lab; kids.append(q)
        for q in n.inst:
            if q['shape'] is None: continue
            b = mm(q['shape'])          # one body, placed at the first station; the count is in the label
            k = b.moved(station(q['pts'][0])); k.label = f"{n.name}_{q['mat']}_1_of_{len(q['pts'])}"; kids.append(k)
        if not kids: continue
        bad = [k.label for k in kids if not k.is_valid]; c = Compound(label=n.name, children=kids); export_step(c, f'{out}/{n.name}.step'); rows.append((n.name, len(kids), os.path.getsize(f'{out}/{n.name}.step'), bad))
    return rows
def step():
    os.makedirs(HERE + '/step', exist_ok=True); [os.remove(HERE + '/step/' + f) for f in os.listdir(HERE + '/step') if f.endswith('.step')]
    with ProcessPoolExecutor(2) as ex: R = [r for g in ex.map(group, [g.__name__ for g in assembly.GROUPS]) for r in g]
    for r in R: print(f'  {r[0]:22s} {r[1]:4d} bodies {r[2] / 1e6:6.2f} MB', '' if not r[3] else 'INVALID ' + ' '.join(r[3]))
    n = sum(len(r[3]) for r in R); print(len(R), 'STEP files,', round(sum(r[2] for r in R) / 1e6, 1), 'MB,', n, 'invalid bodies'); json.dump({'files': len(R), 'invalid': [b for r in R for b in r[3]]}, open(HERE + '/step/check.json', 'w')); return n
def assemble():
    P = assembly.setup(params.load()); kids = []
    for f in assembly.GROUPS:
        N = f(P); by = {n.name: n for n in N}
        for n in N:
            if n.name.startswith('fine_') or n.name.endswith('_section'): continue
            src = by[n.twin] if n.twin else n; sub = []; at = Location(tuple(c * MM for c in n.pivot), (0, -math.degrees(n.rot), 0))
            for lab, s in solids_of(src): s = mm(s); s = flip(s) if n.twin else s; s.label = lab.replace(src.name, n.name); sub.append(s)
            for q in src.inst:
                if q['shape'] is None: continue
                b = mm(q['shape']); ks = [b.moved(station(p)) for p in q['pts']]      # one body, many placings
                for i, k in enumerate(ks): k.label = f"{n.name}_{q['mat']}_{i + 1}"; sub.append(k)
            if n.name == 'cylinders': sub += [flip(k) for k in sub]; [setattr(k, 'label', sub[i % (len(sub) // 2)].label) for i, k in enumerate(sub)]      # the right half
            if sub: c = Compound(label=n.name, children=sub); c.location = at; kids.append(c)
        print(' ', f.__name__, flush=True)
    p = HERE + '/step/k4s_assembly.step'; export_step(Compound(label='PRR_K4s_1737', children=kids), p); a = os.path.getsize(p)
    with open(p, 'rb') as i, gzip.open(p + '.gz', 'wb', 9) as o: shutil.copyfileobj(i, o)
    os.remove(p); print(len(kids), 'nodes', round(a / 1e6, 1), 'MB, gzip', round(os.path.getsize(p + '.gz') / 1e6, 1), 'MB'); return 0
def printable():
    import gearparts as G, trimesh, frame; P = assembly.setup(params.load()); out = HERE + '/print'; os.makedirs(out, exist_ok=True); k = MM / 8; dr = lambda d, y0, y1, x=0, z=0: cyl('y', d * 4, y0, y1, (x, z))       # d: finished hole at 1/8 scale, inches
    L, q = P.gear_K4s.bar, P.gear_K4s.liftAt; g = P.gear_K4s; hole = .1935                     # drill rod 3/16 plus .006, a print-and-ream size
    from gearparts import FO, FI, E
    def plug(s, *hs):                                                     # taper and bush holes become plain holes for 3/16 or 5/32 rod
        for D, d, y0, y1, x, z in hs: s = s.fuse(E(D / 2, y0, y1, x, z)) - dr(d, -9, 9, x, z)
        return s
    ch = lambda y, x=0, z=0, D=2.3, d=hole: [(D, d, -FO, -FI, x, z), (D, d, FI, FO, x, z)]
    T = {'radius_bar': plug(G.radius_bar(P)[0], *ch(0), *ch(0, q), (2.05, hole, .5, 2.0, L, 0)), 'eccentric_rod': plug(G.ecc_rod(P)[0], *ch(0, g.eccRod), (3.3, .3185, -1.375, 1.375, 0, 0)),
         'lift_link': plug(G.lift_link(P)[0], *ch(0), (2.05, hole, -1.25, 1.25, 0, -g.liftLink)), 'combination_lever': plug(G.comb_lever(P)[0], (2.3, hole, -1.75, -.77, 0, g.lapArm), (2.3, hole, .77, 1.75, 0, g.lapArm), (1.55, hole, -1.5, 1.5, 0, 0), (1.7, .1625, -2.25, -.75, 0, -g.valveArm)),
         'union_link': plug(G.union_link(P)[0], (1.8, .1625, -1.5, -.766, g.union, 0), (1.8, .1625, .766, 1.5, g.union, 0), (3.2, .3185, -1, 1, 0, 0)), 'link': plug(G.link(P)[0], (2.05, hole, -1.25, 1.25, *P.g.f0)), 'link_saddle_x2': G.link(P)[2][0],
         'die': plug(G.die(P) & box(-1.17, 1.17, -3, 3, -4, 4), (2.05, hole, -1.25, 1.25, 0, 0)), 'eccentric_crank': G.ecc_crank(P)[0] - dr(.3185, -90, 0, 0, g.ecc), 'lifting_arm': plug(common(frame.reverse_shaft(P)[1], box(-90, 90, P.gear_y - 6, P.gear_y + 6, -90, 90)), (2.05, hole, P.gear_y - 1.24, P.gear_y + 1.24, g.liftArm, 0)) - cyl('y', 1.86, 0, 90)}
    bad = 0; import lib3mf, ctypes; W3 = lib3mf.get_wrapper(); M3 = W3.CreateModel(); M3.SetUnit(lib3mf.ModelUnit.MilliMeter); y0 = 0
    for n, s in T.items():
        s = Rot(90, 0, 0) * s; V, F = tess(s, .012, .12); m = trimesh.Trimesh(V * k, F, process=True); m.merge_vertices(digits_vertex=5); m.apply_translation(-m.bounds[0]); ok = m.is_watertight and m.volume > 0 and len(m.split(only_watertight=False)) == 1; bad += not ok
        e = m.extents; m.export(f'{out}/{n}.stl'); m2 = m.copy(); m2.apply_translation((0, y0, 0)); y0 += e[1] + 6; o3 = M3.AddMeshObject(); o3.SetName(n); o3.SetGeometry([lib3mf.Position((ctypes.c_float * 3)(*map(float, p))) for p in m2.vertices], [lib3mf.Triangle((ctypes.c_uint32 * 3)(*map(int, t))) for t in m2.faces]); M3.AddBuildItem(o3, W3.GetIdentityTransform()); bad += not o3.IsManifoldAndOriented(); v = volume(s) * k ** 3
        print(f'  {n:18s} {e[0]:6.1f} x {e[1]:5.1f} x {e[2]:4.1f} mm  volume {m.volume / 1000:6.2f} cm3, solid {v / 1000:6.2f}  {"closed, one body" if ok else "NOT CLOSED OR NOT ONE BODY"}')
    M3.QueryWriter('3mf').WriteToFile(f'{out}/valve_gear_1-8.3mf'); R3 = W3.CreateModel(); R3.QueryReader('3mf').ReadFromFile(f'{out}/valve_gear_1-8.3mf'); it = R3.GetMeshObjects(); c = 0
    while it.MoveNext(): c += 1
    print('  3mf reads back with', c, 'bodies'); return bad + (c != len(T))
def shop():
    import gearparts as G; P = assembly.setup(params.load()); os.makedirs(HERE + '/shop', exist_ok=True); kids = []
    for n, s in zip(('link', 'bush', 'pin', 'washer', 'nut'), G.union_link_shop(P)): q = mm(s); q.label = 'union_link_' + n; kids.append(q)
    export_step(Compound(label='PRR_K4s_union_link_right', children=kids), HERE + '/shop/union_link.step'); return sum(not k.is_valid for k in kids)
def dxf():
    import ezdxf, gearparts as G, rods, frame, front; from ezdxf import units; P = assembly.setup(params.load()); out = HERE + '/dxf'; os.makedirs(out, exist_ok=True); bad = 0
    B = P.boiler_K4s
    def cut(s, ax, at):
        """Profile faces of a solid on a plane: 'y' gives (x, z), 'x' gives (y, z), 'z' gives (x, y)."""
        e = .002; R = {'y': (-900, 900, at, at + 5000, -900, 900), 'x': (at, 5000, -900, 900, -900, 900), 'z': (-900, 900, -900, 900, at, 5000)}[ax]; c = common(s, box(*R)); i = 'xyz'.index(ax); r = []
        for f in c.faces():
            q = f.center(); n = f.normal_at()
            if f.geom_type == GeomType.PLANE and abs((q.X, q.Y, q.Z)[i] - at) < 1e-3 and (n.X, n.Y, n.Z)[i] < -.999: r.append(f)
        return r
    uv = {'y': lambda p: (p.X, p.Z), 'x': lambda p: (p.Y, p.Z), 'z': lambda p: (p.X, p.Y)}
    import boiler
    items = {'link': (G.link(P)[0], 'y', 0, '2 1/2 plate'), 'link_die': (G.die(P), 'y', 0, '2 1/2'), 'eccentric_crank': (G.ecc_crank(P)[0], 'y', G.ecc_crank(P)[0].center().Y, 'profile before boring'), 'main_rod_profile': (rods.main_rod(P)['rod'], 'y', 0, 'at mid thickness'), 'side_rod_front_profile': (rods.side_rods(P)['front'], 'y', 0, 'at mid thickness'), 'side_rod_rear_profile': (rods.side_rods(P)['rear'], 'y', 1.5, 'fork cheek')}
    for n in assembly.n_boiler(P):
        for p in n.parts:
            if n.name == 'boiler_shell' and p['mat'] == 'tubesheet':
                b = p['shape'].bounding_box(); front_ = b.min.X > 0; items['tube_sheet_front' if front_ else 'tube_sheet_back'] = (p['shape'], 'x', (b.min.X + b.max.X) / 2, '1/2 plate')
            if n.name == 'firebox' and p['mat'] == 'fireside' and len(p['shape'].faces()) > 100: b = p['shape'].bounding_box(); items['tube_sheet_back'] = (p['shape'], 'x', P.bts_x, '1/2 plate')
    fr_ = [p['shape'] for n in assembly.n_frame(P) for p in n.parts if n.name == 'frame'] if hasattr(assembly, 'n_frame') else []
    if not fr_:
        for g in assembly.GROUPS:
            if g.__name__ == 'n_frame': fr_ = [p['shape'] for n in g(P) for p in n.parts if n.name == 'frame']
    big = [s for s in fr_ if s.bounding_box().size.X > 150 and s.bounding_box().min.Y > 0]
    if big: s = big[0]; b = s.bounding_box(); items['main_frame_plate'] = (s, 'y', (b.min.Y + b.max.Y) / 2, 'left side')
    for name, (s, ax, at, note) in items.items():
        d = ezdxf.new('R2010', setup=True); d.units = units.IN; ms = d.modelspace(); d.layers.add('CUT', color=7); d.layers.add('HOLES', color=1); d.layers.add('NOTE', color=8); F = cut(s, ax, at); area = 0; nw = 0; U = uv[ax]
        for f in F:
            area += f.area
            for k, w in enumerate([f.outer_wire()] + list(f.inner_wires())):
                nw += 1; ly = 'CUT' if k == 0 else 'HOLES'
                for e in w.edges():
                    if e.geom_type == GeomType.LINE: ms.add_line(U(e @ 0), U(e @ 1), {'layer': ly})
                    elif e.geom_type == GeomType.CIRCLE:
                        c = U(e.arc_center); r = e.radius
                        if e.is_closed or math.dist(U(e @ 0), U(e @ 1)) < 1e-6: ms.add_circle(c, r, {'layer': ly}); continue
                        A, M, Z = (U(e @ t) for t in (0, .5, 1)); an = [math.degrees(math.atan2(p[1] - c[1], p[0] - c[0])) for p in (A, M, Z)]; ccw = (an[1] - an[0]) % 360 < (an[2] - an[0]) % 360; ms.add_arc(c, r, *((an[0], an[2]) if ccw else (an[2], an[0])), dxfattribs={'layer': ly})
                    else: ms.add_lwpolyline([U(e @ t) for t in np.linspace(0, 1, 33)], dxfattribs={'layer': ly})
        if not F: print('  ', name, 'NO SECTION'); bad += 1; continue
        b = [U(p) for f in F for e in f.edges() for p in (e @ 0, e @ 1)]; x0, y0 = min(p[0] for p in b), min(p[1] for p in b); ms.add_text(f'PRR K4s 1737  {name.replace("_", " ")}  full size, inches  {note}', dxfattribs={'layer': 'NOTE', 'height': .5}).set_placement((x0, y0 - 1.5))
        d.saveas(f'{out}/{name}.dxf'); a = ezdxf.readfile(f'{out}/{name}.dxf').audit(); bad += len(a.errors); print(f'   {name:24s} {nw:4d} closed profiles, {area:8.1f} sq in, {len(a.errors)} audit errors')
    return bad
if __name__ == '__main__':
    r = 0
    for a in sys.argv[1:] or ['step', 'print', 'dxf', 'shop', 'assembly']: t = time.time(); print(a); r += {'step': step, 'assembly': assemble, 'print': printable, 'dxf': dxf, 'shop': shop}[a](); print(f'  {time.time() - t:.0f} s')
    sys.exit(1 if r else 0)
