"""An erecting shop for the picture of the half-built machine: brick walls, tall windows, riveted steel columns, a crane runway, a worn floor with a pit track, timber cribs under the frame.
All of it is invented, after the kind of building shown in Machinery's Reference Nos. 79 to 84 (Juniata shops, 1911-12). None of it is part of the machine."""
import bpy, math, numpy as np
from mathutils import Vector
import land
from land import mesh, put, box, join, photo, hue, tubes
from mats import N
X0, X1, Y0, Y1, TOP, FLOOR = -26., 24., -9.5, 10.5, 13.5, -.16


def flat(s, name, size, kind='diff', plane='xz'): q = s.xyz(s.p); o = s.n('CombineXYZ'); a, b = {'xz': (0, 2), 'yz': (1, 2), 'xy': (0, 1)}[plane]; s.put(o, _0=q[a], _1=q[b]); return photo(s, name, size, kind, co=o.outputs[0])


def area(loc, to, sx, sy, power, col, camera=False): l = bpy.data.lights.new('window', 'AREA'); l.energy = power; l.color = col; l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; o = bpy.data.objects.new('window', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = camera; return o


def build(shot):
    w = bpy.data.worlds.new('hall'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .04; land.HAZE[0] = (.20, .21, .225)
    def brick(plane): s = N('brick wall, sooty ' + plane); c = s.mix(1., hue(s, flat(s, 'brown_brick_02', 1.05, plane=plane), .50, .40), (.90, .66, .55), 'MULTIPLY'); a = s.noise(.5, 6, .65, co=s.p); c = s.mix(s.ramp(a, .35, .7, .15, .8), c, (.020, .018, .016)); c = s.mix(s.ramp(s.z(), 2.1, 2.0), c, s.mix(a, (.035, .042, .038), (.060, .068, .060))); return s.bsdf(Base_Color=c, Roughness=.8, Normal=s.bump(flat(s, 'brown_brick_02', 1.05, 'disp', plane), .012, .8))
    s = N('shop floor'); a = s.noise(.7, 6, .65); b = s.noise(9, 6, .7); f = s.noise(70, 4, .65); oil = s.mul(s.ramp(a, .47, .60), s.ramp(b, .3, .6)); c = s.mix(1., hue(s, land.twice(s, 'concrete_floor_damaged_01', 3.1), .5, .42), (.75, .70, .64), 'MULTIPLY'); c = s.mix(s.ramp(b, .40, .75, .0, .75), c, (.036, .031, .027)); c = s.mix(s.mul(oil, .85), c, (.010, .009, .008)); c = s.mix(s.ramp(f, .64, .72), c, (.16, .15, .14)); fl = s.bsdf(Base_Color=c, Roughness=s.fmix(oil, s.add(.55, s.mul(b, .25)), .20), Normal=s.bump(f, .003, .5, s.bump(b, .008, .6)))
    put(mesh('floor', [(X0, Y0, FLOOR), (X1, Y0, FLOOR), (X1, Y1, FLOOR), (X0, Y1, FLOOR)], [(0, 1, 2, 3)], fl))
    s = N('steelwork, painted, dirty'); a = s.noise(3, 6, .65); st = s.bsdf(Base_Color=s.mix(s.ramp(a, .35, .7), (.060, .066, .064), (.022, .021, .020)), Roughness=.62, Normal=s.bevel(1.))
    parts, glass, bars = [], [], []; bays = np.arange(X0, X1 + .1, 5.)
    for y, sg in ((Y0, 1), (Y1, -1)):        # long walls: piers between tall windows, a sill, a lintel
        for x in bays: parts.append(box(x - .75, x + .75, y - .5, y, FLOOR, TOP))
        parts += [box(X0, X1, y - .4, y - .1, FLOOR, 1.7), box(X0, X1, y - .4, y - .1, 9.6, TOP)]
        for x in bays[:-1]:
            glass.append(box(x + .7, x + 4.3, y - .28, y - .26, 1.7, 9.6)); bars += [box(q - .02, q + .02, y - .30, y - .20, 1.7, 9.6) for q in np.linspace(x + .75, x + 4.25, 8)] + [box(x + .7, x + 4.3, y - .30, y - .20, q - .02, q + .02) for q in np.linspace(1.75, 9.55, 17)] + [box(x + .7, x + 4.3, y - .32, y - .16, 5.6, 5.75)]
    put(mesh('walls', *join(parts), brick('xz'))); ends = [box(X1, X1 + .4, Y0, Y1, FLOOR, TOP + 4)]; x = X0      # the far end: a tall door in two leaves, a window on each side, a band of glass above
    for y0, y1, z0, z1 in ((Y0, -7.6, FLOOR, TOP + 4), (-4.4, -2.7, FLOOR, 9.6), (2.7, 5.4, FLOOR, 9.6), (8.6, Y1, FLOOR, TOP + 4), (-7.6, 8.6, 9.6, TOP + 4), (-7.6, -4.4, FLOOR, 1.7), (5.4, 8.6, FLOOR, 1.7), (-2.7, 2.7, 5.9, 6.5)): ends.append(box(x - .4, x, y0, y1, z0, z1))
    for y0, y1, z0, z1 in ((-7.6, -4.4, 1.7, 9.6), (5.4, 8.6, 1.7, 9.6), (-2.7, 2.7, 6.5, 9.6)): glass.append(box(x - .28, x - .26, y0, y1, z0, z1)); bars += [box(x - .30, x - .20, q - .02, q + .02, z0, z1) for q in np.linspace(y0 + .05, y1 - .05, 8)] + [box(x - .30, x - .20, y0, y1, q - .02, q + .02) for q in np.arange(z0 + .05, z1, .49)]
    door = [box(x - .30, x - .22, q, q + .19, FLOOR + .05, 5.9) for q in np.arange(-2.7, 2.65, .2)] + [box(x - .22, x - .14, -2.7, 2.7, z, z + .22) for z in (.3, 2.7, 5.3)]; put(mesh('door', *join(door), timber())); put(mesh('end walls', *join(ends), brick('yz'))); put(mesh('glazing bars', *join(bars), st))
    s = N('window, whitened by the sky and dust'); q = s.xyz(s.p); a = s.noise(1.1, 5, .6, co=s.p); pane = s.n('TexWhiteNoise'); m = s.n('VectorMath', operation='SNAP'); s.put(m, _0=s.p, _1=(.5, 50., .4875)); s.put(pane, Vector=m.outputs[0]); e = s.put(s.n('Emission'), Color=s.mix(s.ramp(s.z(), 1.5, 9.), (.60, .60, .58), (.90, .95, 1.)), Strength=s.mul(s.mul(s.ramp(a, .2, .8, 2.2, 3.6), s.ramp(pane.outputs['Value'], 0., 1., .72, 1.05)), shot.get('window', 1.))); put(mesh('glass', *join(glass), s.shade(e)))
    s = N('roof boards, whitewashed long ago'); a = s.noise(1., 5, .6, stretch=(1, 9, 1)); roof = s.bsdf(Base_Color=s.mix(a, (.050, .047, .043), (.13, .125, .115)), Roughness=.95); put(mesh('roof', [(X0 - .4, Y0, TOP - .5), (X1, Y0, TOP - .5), (X1, .5, TOP + 3.2), (X0 - .4, .5, TOP + 3.2), (X0, Y1, TOP - .5), (X1, Y1, TOP - .5)], [(0, 1, 2, 3), (3, 2, 5, 4)], roof))
    S = []; L = lambda a, b, r=.045: S.append((a, b, r, r)); H = lambda y: TOP - .6 + 3.5 * (1 - abs(y - .5) / 10.); beams = []
    for x in bays:                            # columns with a lattice, trusses across the bay
        for y, sg in ((Y0 + .45, 1), (Y1 - .45, -1)):
            for dx in (-.20, .20): beams.append(box(x + dx - .05, x + dx + .05, y - .14, y + .14, FLOOR, 9.9))
            for k, z in enumerate(np.arange(.2, 9.6, .45)): L((x - .2, y + .13, z), (x + .2, y + .13, z + .45), .018) if k % 2 else L((x + .2, y + .13, z), (x - .2, y + .13, z + .45), .018)
            beams.append(box(x - .4, x + .4, y - .3, y + .3, FLOOR, FLOOR + .12))
        ys = np.linspace(Y0 + .3, Y1 - .3, 13); beams.append(box(x - .06, x + .06, Y0, Y1, TOP - .75, TOP - .60))
        for a, b in zip(ys[:-1], ys[1:]): L((x, a, H(a)), (x, b, H(b)), .06); m = (a + b) / 2; L((x, a, TOP - .68), (x, m, H(m)), .035); L((x, m, H(m)), (x, b, TOP - .68), .035)
    for y in (Y0 + .55, Y1 - .55): beams += [box(X0, X1, y - .16, y + .16, 9.95, 10.0), box(X0, X1, y - .16, y + .16, 10.62, 10.68), box(X0, X1, y - .012, y + .012, 9.95, 10.68), box(X0, X1, y - .03, y + .03, 10.68, 10.80)]
    for cx in shot.get('cranes', (-12.5,)): beams += [box(cx - 1.1, cx - .5, Y0 + .4, Y1 - .4, 10.9, 11.9), box(cx + .5, cx + 1.1, Y0 + .4, Y1 - .4, 10.9, 11.9), box(cx - .9, cx + .9, 2., 4.2, 11.9, 12.6)]
    put(mesh('steel', *join(beams), st)); put(mesh('lattice and trusses', *tubes(*[np.array(v, float) for v in zip(*S)], 6), st))
    rm = land._rail_mat(); V, F = zip(*[land.rail_parts(X0, X1, t * land.RAILS) for t in (-1, 1)]); r = mesh('rail', *join(list(zip(V, F))), rm, True); r.set_sharp_from_angle(angle=.6); put(r)
    p = shot.get('light', 1.)
    for x in np.arange(X0 + 2.5, X1, 10.): area((x + 2.5, Y0 + .3, 5.8), (x + 2.5, 0, 1.5), 8.5, 7.5, 620 * p, (.93, .97, 1.)); area((x + 2.5, Y1 - .3, 5.8), (x + 2.5, 0, 1.5), 8.5, 7.5, 330 * p, (.93, .97, 1.))
    area((-1, .5, TOP - 1.2), (-1, .5, 0), 44, 2.4, 900 * p, (1., .98, .95)); furnish(st)


def plain():
    "a wide clean concrete floor under a broad skylight and one side of tall windows; nothing else"
    w = bpy.data.worlds.new('hall'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.80, .87, 1., 1); w.node_tree.nodes['Background'].inputs[1].default_value = .32; land.HAZE[0] = (.20, .21, .225)
    s = N('clean floor'); a = s.noise(.25, 7, .65); b = s.noise(6, 6, .7); c = s.mix(s.ramp(a, .3, .7), (.052, .048, .043), (.088, .082, .074)); c = s.mix(s.mul(s.ramp(b, .50, .74), .5), c, (.034, .031, .028)); m = s.bsdf(Base_Color=c, Roughness=s.fmix(b, .55, .80), Normal=s.bump(b, .003, .4)); q = 400.
    put(mesh('floor', [(-q, -q, 0), (q, -q, 0), (q, q, 0), (-q, q, 0)], [(0, 1, 2, 3)], m)); area((-70, 20, 45), (0, 20, 0), 60, 40, 330000, (1., .97, .92)); area((10, 30, 70), (0, 22, 0), 90, 50, 60000, (.93, .97, 1.))


def timber():
    s = N('blocking timber, oily'); s.own(); w = photo(s, 'weathered_planks', 1.3, co=land.grainwise(s)); g = s.noise(1., 6, .7, stretch=(26, 2.4, 26)); end = s.ramp(s.math('ABSOLUTE', s.xyz(s.n('TexCoord').outputs['Normal'])[1]), .7, .9); c = s.mix(1., hue(s, w, .7, .62), s.tone(.55, 1.15), 'MULTIPLY'); c = s.mix(end, c, (.10, .066, .040)); c = s.mix(s.mul(s.ramp(s.noise(4, 5, .6), .45, .70), .8), c, (.018, .014, .011)); return s.bsdf(Base_Color=c, Roughness=.68, Normal=s.bump(g, .003, .7, s.bevel(1.)))


def crib(x, y, top, mat, r):
    "crossed timbers from the floor up to the underside of what they carry"
    z = FLOOR; k = 0; h = .30
    while z < top - .02:
        t = min(h, top - z); me = land.box(-.15, .15, -.55, .55, -t / 2, t / 2)
        for q in (-.38, .38): m = mesh('timber', *me, mat); m['bev'] = .008; a = k % 2; put(m, (x + (q if not a else r.normal(0, .02)), y + (r.normal(0, .02) if not a else q), z + t / 2), (0, 0, (math.pi / 2 if a else 0) + r.normal(0, .02)))
        z += t; k += 1


def cribs(L, xs=(-6.4, -3.35, 4.7), ys=(-.60, .60), only=None):
    "stands cribs under the machine where they meet something solid; the height is found on the solids themselves"
    dg = bpy.context.evaluated_depsgraph_get(); m = timber(); r = np.random.default_rng(3); own = {o.name for o, p, _ in L if [o.__setitem__('sub', p['sub']), o.__setitem__('name_', p['name'])]}; S = bpy.context.scene
    for x in xs:
        for y in ys:
            zs = []
            for dx in (-.1, 0, .1):
                z = FLOOR + .02
                for _ in range(8 if only is None else 400):
                    ok, at, n, i, o, _m = S.ray_cast(dg, Vector((x + dx, y, z)), Vector((0, 0, 1)))
                    if not ok: break
                    if o.name in own and (o['sub'] != 'rods' if only is None else o['name_'] == only): zs.append(at.z); break
                    z = at.z + .003
            if zs and min(zs) > .25: crib(x, y, min(zs), m, r)


def blocks(L):
    "screw jacks on crossed timbers, under both cylinders and under the rear frames: they hold her ends while no truck is under her. Named 'jack ...'; the film takes them out when the trucks come. Heights are found on the solids"
    dg = bpy.context.evaluated_depsgraph_get(); m = timber(); S = bpy.context.scene; own = {o.name: p for o, p, _ in L}; s = N('jack, cast iron, shop grey'); s.own(); a = s.noise(20, 5, .66); iron = s.bsdf(Base_Color=s.mix(a, (.018, .020, .022), (.050, .050, .050)), Roughness=.55, Normal=s.bevel(1.)); s = N('jack screw, oiled'); bright = s.bsdf(Base_Color=(.30, .29, .28), Metallic=1., Roughness=.32); out = []
    def under(x, y, subs):
        z = FLOOR + .02
        for _ in range(400):
            ok, at, n, i, o, _m = S.ray_cast(dg, Vector((x, y, z)), Vector((0, 0, 1)))
            if not ok: return None
            if o.name in own and own[o.name]['sub'] in subs[0] and subs[1] in own[o.name]['name']: return at.z
            z = at.z + .002
    for end, spots, subs in (('front', [(4.62, -1.13), (4.62, 1.13)], (('cylinders',), 'cylinder')), ('rear', [(-4.6, -.62), (-4.6, .62)], (('frame',), 'frame'))):
        for x, y in spots:
            z = under(x, y, subs)
            if z is None or z < FLOOR + .35: print('## no place for a', end, 'jack at', x, y, z); continue
            base = min(.44, z - FLOOR - .42) if z - FLOOR > .60 else 0.; h = z - .03 - FLOOR - base; k = 0; zz = FLOOR
            while zz < FLOOR + base - .02:
                t = min(.15, FLOOR + base - zz)
                for q in (-.22, 0, .22): b = mesh('jack timber', *box(-.10, .10, -.36, .36, -t / 2, t / 2), m); b['bev'] = .006; o = put(b, (x + (q if k % 2 == 0 else 0), y + (0 if k % 2 == 0 else q), zz + t / 2), (0, 0, 0 if k % 2 == 0 else math.pi / 2)); o.name = f'jack {end} timber'; out.append(o)
                zz += t; k += 1
            tube = lambda r, a_: mesh('jack', *tubes(np.array([(0, 0, q) for q in a_[:-1]], float), np.array([(0, 0, q) for q in a_[1:]], float), np.array(r[:-1], float), np.array(r[1:], float), 20), iron, True)
            for me, mt in ((tube((.0, .15, .15, .085, .075, .0), (0, .001, .04, .07, h * .70, h * .701)), iron), (tube((0, .036, .036, 0), (h * .70, h * .701, h - .03, h - .029)), bright), (tube((0, .062, .062, 0), (h - .03, h - .029, h, h + .001)), iron)): me.materials[0] = mt; o = put(me, (x, y, zz)); o.name = f'jack {end}'; out.append(o)
            b = mesh('jack timber', *box(-.13, .13, -.11, .11, 0, .03), m); b['bev'] = .003; o = put(b, (x, y, z - .03)); o.name = f'jack {end} timber'; out.append(o)
    print('## jacks', len(out)); return out


def furnish(st):
    "a bench with a vice along the wall, a rack of bars, boxes of bolts: kept in the dark behind her"
    m = timber(); parts = []
    for x in (-15., -9., -3., 9.): parts += [box(x - 2.2, x + 2.2, Y1 - 1.9, Y1 - 1.1, .72, .80)] + [box(x + q - .05, x + q + .05, Y1 - 1.8, Y1 - 1.2, FLOOR, .72) for q in (-2., 0, 2.)]
    k = mesh('benches', *join(parts), m); k['bev'] = .004; put(k); r = np.random.default_rng(8); B = []
    for x in (6.2, 8.4, -17.): B += [box(x - .45, x + .45, Y1 - 3.2, Y1 - 2.7, FLOOR, FLOOR + .42), box(x - .40, x + .40, Y1 - 3.15, Y1 - 2.75, FLOOR + .42, FLOOR + .43)]
    k = mesh('boxes', *join(B), m); k['bev'] = .004; put(k); A = [((-19 + q, Y1 - 1.6, .4 + .06 * j), (-13. + q + r.uniform(0, .6), Y1 - 1.6 + .05 * j, .4 + .06 * j), .02, .02) for j in range(5) for q in (0, .1)]; put(mesh('bars', *tubes(*[np.array(v, float) for v in zip(*A)], 8), st, True))


def slings(s, r=1.235, mid=121 * .0254):
    "two cranes, a wire rope sling from each hook round the barrel of the boiler"
    m = N('wire rope, greased'); m.own(); a = m.noise(1., 3, .6, stretch=(300, 300, 60)); rope = m.bsdf(Base_Color=m.mix(a, (.012, .011, .010), (.060, .055, .050)), Metallic=.4, Roughness=.5); k = N('hook, forged'); k.own(); b = k.noise(14, 5, .6); hook = k.bsdf(Base_Color=k.mix(b, (.020, .019, .018), (.055, .050, .046)), Roughness=.55, Normal=k.bevel(1.)); zc = mid + s['lift']; top = 8.6
    for x in s['cranes']:
        t = math.asin(min(1, r / (top - .35 - zc))); hang = [(r * math.cos(q), zc + r * math.sin(q)) for q in np.linspace(t, -math.pi - t, 60)]; line = [(0., top - .35)] + hang + [(0., top - .35)]
        for dx in (-.16, .16): p = np.array([(x + dx * (1 if 0 < i < len(line) - 1 else .25), y, z) for i, (y, z) in enumerate(line)]); put(mesh('sling', *tubes(p[:-1], p[1:], np.full(len(p) - 1, .019), np.full(len(p) - 1, .019), 8), rope, True))
        q = np.linspace(-.6, 1.25 * math.pi, 22); h = np.array([(x, .13 * math.sin(v), top - .23 - .13 * math.cos(v)) for v in q[::-1]]); rad = np.interp(np.linspace(0, 1, 22), (0, .5, 1), (.045, .055, .02)); h = np.vstack([[(x, 0, top + .35)], h]); rad = np.r_[.05, rad]; put(mesh('hook', *tubes(h[:-1], h[1:], rad[:-1], rad[1:], 12), hook, True))
        b = mesh('hook block', *box(-.16, .16, -.28, .28, top + .3, top + .95), hook); b['bev'] = .02; put(b, (x, 0, 0)); f = [(np.array((x + dx, y, top + .9)), np.array((x + dx, y, 11.)), .014, .014) for dx in (-.09, .09) for y in (-.2, .2)]; put(mesh('falls', *tubes(*[np.array(v) for v in zip(*f)], 6), rope, True))
