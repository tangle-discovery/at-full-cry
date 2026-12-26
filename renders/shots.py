"""The pictures: where the camera stands, what is shown, in what light. Metres; x forward, y to the engine's left, z up, main axle at x = 0."""
import bpy, math, numpy as np
from mathutils import Matrix, Vector
IN = .0254; DAY = dict(sky='autumn_field_puresky', turn=26., ev=.65, curve=.5, fill=.5, steam=True, sun=4., az=-62., el=28.)      # a clear winter morning: one low sun, ahead and to her right. The live page stands in the same light (page/src/world.js, SUN)
SHOTS = dict(
    # the three-quarter view, from beside the line ahead of her, eye height of a man on the cinder path
    quarter=dict(DAY, eye=(17.6, -8.3, 1.55), aim=(6.4, -2.55, 2.25), mm=50, asp=16 / 9, stop=9.),
    # from the place of the 1914 photograph (camera fitted by validation/photo), with more sky and ground than the block maker left
    side1914=dict(DAY, eye=(5.0156, -34.9807, 2.3663), aim=(-3.9332, -1.1455, 2.6762), mm=50, asp=2.2, stop=11., roll=-.74, ev=1.15, curve=.45),
    # the running gear, from the rear driver forward along the rods to the cylinder
    gear=dict(DAY, eye=(-2.15, -3.35, 1.10), aim=(1.35, -1.0, .98), mm=32, asp=16 / 9, stop=9., ev=.80),
    linkage=dict(DAY, eye=(3.55, -3.45, 1.45), aim=(1.35, -1.1, 1.22), mm=42, asp=16 / 9, stop=9., ev=.80),
    # film: along the rods, from rest into motion. keys: second, eye, aim (both ride with the engine), lens
    rods=dict(DAY, eye=(-2.4, -3.3, 1.15), aim=(1.1, -1., 1.), mm=34, asp=16 / 9, stop=9., ev=1.40, film=dict(**{'from': 2.}, back=20., keys=[(0., (-3.1, -3.5, 1.05), (.6, -1., .98), 34.), (4., (-2.6, -3.5, 1.08), (.9, -1., .98), 34.), (12., (2.3, -3.6, 1.35), (1.7, -1.05, 1.15), 32.), (18., (5.6, -4.6, 1.5), (2.2, -1.1, 1.3), 34.)])),
    # film: she comes from rest past a man beside the line; the camera stands (eye does not ride), aim rides
    running=dict(DAY, eye=(16.5, -7.6, 1.65), aim=(4., -.6, 2.6), mm=35, asp=16 / 9, stop=8., film=dict(**{'from': 2.}, back=16., stands=True, beats=True, keys=[(0., (16.5, -7.6, 1.65), (3.6, -.4, 2.9), 42.), (11., (16.5, -7.6, 1.65), (3.4, -.6, 2.7), 33.), (15., (16.5, -7.6, 1.65), (1.5, -.8, 2.4), 24.), (18., (16.5, -7.6, 1.65), (-3., -.8, 2.3), 24.)])),
    # for the blind judge: the angles of free photographs of the class and its sisters
    j_side=dict(DAY, eye=(5.0156, -34.9807, 2.3663), aim=(-3.9332, -1.1455, 2.4), mm=50, asp=1.89, stop=11., ev=1.00, curve=.45),
    j_steam=dict(DAY, eye=(15.5, -6.2, 1.7), aim=(4., -1.5, 2.7), mm=45, asp=1.43, stop=9.),
    j_quarter=dict(DAY, eye=(14.5, -9.5, 1.6), aim=(2.5, -1., 2.5), mm=32, asp=1.34, stop=9.),
    j_wide=dict(DAY, eye=(11., -12.5, 1.8), aim=(1.2, 0., 2.4), mm=31, asp=1.61, stop=9.),
    j_low=dict(DAY, eye=(15., -6.5, 1.4), aim=(3., -.6, 2.6), mm=35, asp=1.67, stop=9., steam=False, sky='kloofendal_overcast', turn=20.),
    j_front=dict(DAY, eye=(10.9, -3.1, 1.75), aim=(5.2, -.45, 2.45), mm=33, asp=1.34, stop=8., steam=False, sky='kloofendal_overcast', turn=20.),
    j_back=dict(DAY, eye=(-9.5, -6., 1.7), aim=(-1.5, -1., 1.95), mm=32, asp=1.45, stop=9., steam=False, sky='kloofendal_overcast', turn=20., ev=1.7),
    j_truck=dict(DAY, eye=(-5.5, -4.3, 1.2), aim=(-5.3, -1.1, .9), mm=32, asp=1.57, stop=8., steam=False, sky='kloofendal_overcast', turn=20., ev=2.1),
    # the place alone, to try land and light (with --engine 0)
    land_right=dict(DAY, eye=(-5.6, -2.2, 3.2), aim=(6., -22., 1.6), mm=28, asp=16 / 9, stop=8.),
    land_line=dict(DAY, eye=(12.6, -7.9, 2.35), aim=(1.2, -.1, 2.75), mm=27, asp=16 / 9, stop=8.),
    land_ahead=dict(DAY, eye=(-2.15, -3.35, 1.1), aim=(9., -1.2, .8), mm=28, asp=16 / 9, stop=9.),
    wide=dict(DAY, eye=(12.6, -7.9, 2.35), aim=(1.2, -.1, 2.75), mm=27, asp=16 / 9, stop=8.),
    front=dict(DAY, eye=(10.9, -3.1, 1.75), aim=(5.9, -.25, 2.7), mm=42, asp=16 / 9, stop=8., ev=0.50),
    # the cab, from the tender's footplate, looking forward
    cab=dict(eye=(-8.42, .42, 3.46), aim=(-6.30, -.12, 3.10), mm=20, asp=16 / 9, stop=5.6, turn=110., ev=2.9, closed=False, only='cab', curve=.30, board=((-9.1, .2, 3.0), (-6.25, -.5, 3.95), 1.6, .6, 24)),
    # cut lengthwise by dense/cutset.py
    cutaway=dict(DAY, eye=(7.6, -17.5, 3.6), aim=(-1.35, 0., 2.15), mm=36, asp=2., stop=11., folder='dense/out_cut', closed=False, cut=True, steam=False, water=True, ev=0.50, curve=.40, board=((2.5, -13., 5.5), (-1., 0, 2.6), 16, 5, 1050)),
    cylinder=dict(DAY, eye=(6.35, -3.75, 1.85), aim=(4.62, -1.15, 1.40), mm=42, asp=16 / 9, stop=11., folder='dense/out_cut', closed=False, cut=True, steam=False, ev=0.60, curve=.36, board=((6.6, -5.2, 3.4), (4.6, -1.1, 1.3), 4, 2.4, 70)),
    # film: the right cylinder and valve cut open, one turn with the gear put up wrong, one after the shop's setting (valves.py)
    valves=dict(DAY, eye=(6.35, -3.75, 1.85), aim=(4.62, -1.15, 1.40), mm=42, asp=16 / 9, stop=11., folder='dense/out_cut', closed=False, cut=True, steam=False, ev=0.60, curve=.36, board=((6.6, -5.2, 3.4), (4.6, -1.1, 1.3), 4, 2.4, 70), film=dict(data='valves.json', keys=[(0., (6.35, -3.75, 1.85), (4.62, -1.15, 1.40), 42.), (26., (6.35, -3.75, 1.85), (4.62, -1.15, 1.40), 42.)])),
    # every piece laid out by itself in the order it is wanted (apart.py): the whole field from a high gantry, and one corner from a man's height
    apart=dict(eye=(0., 6., 84.), aim=(0., 21.5, 0.), mm=34, asp=16 / 9, stop=16., place='plain', layout=80., closed=False, ev=.25, curve=.55),
    apart_near=dict(eye=(-30.5, -3.4, 3.3), aim=(-25.6, 3.6, 0.), mm=30, asp=16 / 9, stop=9., place='plain', layout=80., closed=False, ev=.25, curve=.55),
    # film: put together on the erecting floor in the true order
    build=dict(eye=(13.2, -9.2, 3.2), aim=(.5, -.1, 1.7), mm=27, asp=16 / 9, stop=11., place='floor', cribs=(-.55, .55), blocks=True, closed=False, ev=.8, fill=.4, film=dict(order=True, seconds=80., hold=6., wheels='er_wheel.drivers', keys=[(0., (10.4, -7.4, 2.5), (1.0, -.1, 1.3), 28.), (40., (8.6, -8.3, 3.3), (.0, -.1, 1.9), 24.), (80., (13.6, -7.9, 2.4), (-.2, -.1, 2.0), 26.)])),
    # on the erecting floor, just before the finished boiler is let down on the frames: dense/order.json says what stands there
    erecting=dict(eye=(12.6, -7.9, 2.35), aim=(1.2, -.1, 2.75), mm=27, asp=16 / 9, stop=8., place='floor', before='er_boiler.down', lift=1.25, cranes=(3.2, -2.0), closed=False, ev=.8, fill=.4),
)


def keep(s, P):
    if 'before' in s:
        import sequence; done, coming = sequence.until(s['before']); s['_coming'] = coming; all_ = done | coming
        return lambda p, ids, c, h: np.array([i in all_ for i in ids])
    return None


def where(s, P):
    if 'layout' in s:                   # the piece's own place is undone first: engine.load gives place() @ T
        import apart; at = apart.plan(P, s['layout']); s['laid'] = apart.STATE['laid']; s['not_in_order'] = len(apart.STATE['left'])
        def lay(p, k, i): T = p['T'][k].astype(float).copy(); T[:3, 3] *= IN; return Matrix((at[i] @ np.linalg.inv(T)).tolist())
        return lay
    if 'lift' in s: up = Matrix.Translation((0, 0, s['lift'])); one = Matrix.Identity(4); return lambda p, k, i: up if i in s['_coming'] else one
    return None


def extra(s, S, M, L, P=(), log=print):
    "what the picture needs beyond the machine's own pieces: water in the cut boiler, firelight, slings of the crane, cribs"
    def lamp(loc, power, col, r): l = bpy.data.lights.new('fire', 'POINT'); l.energy = power; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new('fire', l); S.collection.objects.link(o); o.location = loc
    def fire(power, flames, y0=-1.0):
        import mats, vapour
        for k, a in (('fire', 1.), ('ember_dull', .62), ('ember_dark', .42)): swap(M[k], mats.ember(power, k + ', for this picture', a))
        a, b = vapour.spot(P, 'firebox', 'glowing coal'); top = a[2] + .12; me = bpy.data.meshes.new('flame'); x0, x1, y1, z1 = a[0], b[0] + .1, b[1], top + 1.05; y0 = max(a[1], y0)
        me.from_pydata([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (top, z1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(mats.flame(flames, x0, x1, top, 1.05)); o = bpy.data.objects.new('flame', me); S.collection.objects.link(o); o.visible_shadow = False
    if s.get('only') == 'cab': lamp((-4.9, 0, 2.3), 7, (1, .36, .08), .35); lamp((-6.05, .05, 2.5), .9, (1, .40, .11), .12); fire(1.5, 1.3)
    if 'board' in s:                    # a white board beside the camera, as a photographer would set it, to look into the cut
        loc, to, a, b, w = s['board']; l = bpy.data.lights.new('board', 'AREA'); l.shape = 'RECTANGLE'; l.size = a; l.size_y = b; l.energy = w; o = bpy.data.objects.new('board', l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = o.visible_glossy = False
    if s.get('water'): water(s, P, log); fire(5., 6., -3.2 * IN); lamp((-4.9, .35, 2.35), 55, (1, .34, .07), .35); lamp((-3.1, .4, 2.6), 18, (1, .34, .07), .3)
    if s.get('cribs'): import floor; bpy.context.view_layer.update(); floor.cribs(L, xs=(-3.4, -1.05, 1.05, 3.3), ys=s['cribs'], only='main frame')
    if s.get('steam') and P: import vapour; vapour.WIND[0] = vapour.fastest() if s.get('film') else 0.; s['_plumes'] = vapour.standing(P, S, log, not (s.get('film') or {}).get('beats')); s['painted'] = vapour.NOTE
    if s.get('blocks'): import floor; bpy.context.view_layer.update(); floor.blocks(L); s['shop_tools'] = 'cribs under the frames, screw jacks on timber under both cylinders and under the rear frames: tools of the shop, drawn for the film, not part of the engine. The order says only that she stands on her drivers until the trucks are rolled under; what held her ends meanwhile is assumed'
    if 'cranes' in s: import floor; bpy.context.view_layer.update(); floor.cribs(L); floor.slings(s)


def swap(a, b):
    for me in bpy.data.meshes:
        for i, m in enumerate(me.materials):
            if m == a: me.materials[i] = b


def water(s, P, log=print, y0=-3.31):
    "the water in the boiler, from the cut backward: a clear body in the outline waterline.py floods between the sheets of the whole engine (dense/out), as high as it stands in the gauge glass. It is no piece of the machine"
    import engine, mats, waterline; from mathutils.geometry import tessellate_polygon
    loops, top, _ = waterline.outline(engine.pieces(), y0, say=log); s['water'] = dict(level_in=round(top, 1), corners=[len(c) for c in loops], taken_from='the sheets of dense/out'); V, F = [], []
    for c in loops:
        out = c.tolist(); n = len(out); k = len(V); V += [(x * IN, y * IN, z * IN) for y in (y0 + .05, y0 + 17.) for x, z in out]; T = [tuple(t) for t in tessellate_polygon([[Vector((x, z, 0)) for x, z in out]])]
        F += [tuple(k + i for i in t) for t in T] + [tuple(k + n + i for i in t[::-1]) for t in T] + [tuple(k + i for i in f) for i in range(n) for f in ((i, n + i, n + (i + 1) % n), (i, n + (i + 1) % n, (i + 1) % n))]
    me = bpy.data.meshes.new('water'); me.from_pydata(V, [], F); import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    # a thin even tint, so that the level can be read over the whole length and the tubes stay in sight
    q = mats.N('water'); tint = q.put(q.n('BsdfDiffuse'), Color=(.085, .165, .185)); clear = q.put(q.n('BsdfTransparent'), Color=(.80, .93, .95)); sh = q.n('MixShader'); q.put(sh, _0=q.mul(q.inv(q.n('LightPath').outputs['Is Shadow Ray']), .17)); q.t.links.new(clear.outputs[0], sh.inputs[1]); q.t.links.new(tint.outputs[0], sh.inputs[2]); m = q.shade(sh)
    me.materials.append(m); o = bpy.data.objects.new('water', me); bpy.context.scene.collection.objects.link(o)
