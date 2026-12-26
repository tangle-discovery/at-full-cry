"""The place around the engine: a double-track main line at the foot of a wooded hill, Pennsylvania, an overcast morning in winter.
Everything in this file is invented for the pictures. None of it is part of the machine.
Metres; x forward along the line, y to the engine's left, z up; z = 0 is the top of the rail.
build(...) makes it in a few seconds, with fixed seeds, so that every picture and every film stands in the same place."""
import bpy, math, os, numpy as np
from mats import N
HERE = os.path.dirname(os.path.abspath(__file__)); FOUND = HERE + '/found/'
rng = np.random.default_rng(1914)
TRACKS = (0., 3.96); GAUGE = 1.435; HEAD = .036; RAILS = GAUGE / 2 + HEAD          # track centres; half the gauge; half the head of the rail
TIE = .54                                                                          # ties about 21 in apart, middle to middle
HAZE = [(.62, .64, .67)]                                                           # colour of the air far off; set from the sky picture by sky()
COL = [None]


# ------------------------------------------------------------------------------- small helpers
def link(o): (COL[0] or bpy.context.scene.collection).objects.link(o); return o


def mesh(name, V, F, mat=None, smooth=False, uv=None):
    "a mesh from arrays; F is (n,3) or (n,4)"
    V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); m = bpy.data.meshes.new(name); k = F.shape[1]
    m.vertices.add(len(V)); m.vertices.foreach_set('co', V.ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.ravel()); m.polygons.add(len(F))
    m.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); m.polygons.foreach_set('use_smooth', np.full(len(F), smooth)); m.update(calc_edges=True)
    if mat: m.materials.append(mat)
    return m


_N = [0]            # objects are named in rising order: Blender keeps its lists sorted by name, and looks from the end


def put(m, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), name=None): _N[0] += 1; o = bpy.data.objects.new(name or f'+{_N[0]:06d}', m); o.location = loc; o.rotation_euler = rot; o.scale = scale; return link(o)


_P = np.random.default_rng(3).permutation(4096); _P = np.r_[_P, _P, _P]; _G = np.random.default_rng(5).normal(size=(4096, 3)); _G /= np.linalg.norm(_G, axis=1)[:, None]


def perlin(x, y, z=0.):
    x = np.asarray(x, float); y = np.asarray(y, float); z = np.broadcast_to(np.asarray(z, float), x.shape); X, Y, Z = (np.floor(a).astype(int) for a in (x, y, z)); u, v, w = x - X, y - Y, z - Z; X &= 4095; Y &= 4095; Z &= 4095
    f = lambda t: t * t * t * (t * (t * 6 - 15) + 10); r = 0
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1): g = _G[_P[_P[_P[X + i] + Y + j] + Z + k]]; r = r + (f(u) if i else 1 - f(u)) * (f(v) if j else 1 - f(v)) * (f(w) if k else 1 - f(w)) * (g[..., 0] * (u - i) + g[..., 1] * (v - j) + g[..., 2] * (w - k))
    return r


def fbm(x, y, z=0., o=5, g=.5): return sum(perlin(np.asarray(x) * 2 ** i, np.asarray(y) * 2 ** i, z + i * 7.3) * g ** i for i in range(o))


# ------------------------------------------------------------------------------- sky
def sky(name='kloofendal_overcast', turn=0., strength=1., low=.35):
    "a photographed sky (Poly Haven, CC0) all round; turn: degrees about the vertical. What stands on its horizon is hidden by our own land"
    w = bpy.data.worlds.new('sky'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; tc = t.nodes.new('ShaderNodeTexCoord'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(turn))
    q = t.nodes.new('ShaderNodeTexEnvironment'); q.image = bpy.data.images.load(FOUND + name + '_4k.exr', check_existing=True); q.interpolation = 'Cubic'; t.links.new(tc.outputs['Generated'], mp.inputs[0]); t.links.new(mp.outputs[0], q.inputs[0])
    hs = t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .72; t.links.new(q.outputs[0], hs.inputs['Color']); t.links.new(hs.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 2048
    A = np.empty(len(q.image.pixels), np.float32); q.image.pixels.foreach_get(A); W, H = q.image.size; A = A.reshape(H, W, 4)[int(H * .535):int(H * .56), :, :3]; c = np.median(A.reshape(-1, 3), axis=0) * strength; g = c.mean(); HAZE[0] = tuple(float(v) for v in (c * .72 + g * .28))
    return w


# ------------------------------------------------------------------------------- shape of the ground
def ridge(x, y):
    "the wooded hills on both sides of the valley, height in metres"
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); out = np.zeros(x.shape); on = (y > 26) | (y < -190) | (x < -900)
    if on.any(): out[on] = _ridge(x[on], y[on])
    return out


def _ridge(x, y):
    left = np.clip((y - 26) / 420, 0, 1.6); a = (105 * left ** .85) * (.72 + .9 * fbm(x * .0021 + 3, y * .0021, 1., 5)) + np.clip((y - 520) / 1500, 0, 1) * 130 * (.8 + fbm(x * .0011, y * .0011, 5., 4))
    r = np.clip((-y - 190) / 1100, 0, 1.4); b = 95 * r ** .9 * (.7 + 1.0 * fbm(x * .0016, y * .0016 + 9, 2., 5))
    e = np.clip((-x - 900) / 1500, 0, 1) * 150 * (.75 + fbm(y * .0017, x * .0009, 8., 4))                                        # the valley bends away behind the train
    return np.maximum(np.maximum(a, b), e)


def height(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); d = np.min([abs(y - t) for t in TRACKS], axis=0); between = (y > 0) & (y < TRACKS[-1])
    bed = np.where(d < 1.30, -.235, -.205) - .60 * np.maximum(d - 1.62, 0); bed = np.where(between, np.maximum(bed, -.33), bed); lump = .045 * fbm(x * .45, y * .6, 2., 4)
    near = np.interp(-y, (0, 4.4, 5.6, 6.5, 7.3, 9.5, 16, 40, 200), (-.62, -.64, -.70, -1.12, -1.12, -.80, -.75, -.9, -1.6)); far = np.interp(y, (0, 7.6, 8.6, 9.5, 12.8, 15.5, 26, 40), (-.60, -.64, -1.10, -1.05, .35, .95, 2.4, 3.4))
    g = np.where(y < 2, near, far) + lump * np.where((y < -6) | (y > 8.2), 3., .7) + np.where(y > 9, .55 * fbm(x * .11, y * .11, 4., 4), 0) + np.where(y < -7.5, .35 * fbm(x * .06, y * .06, 6., 3), 0)
    return np.maximum(bed, g + ridge(x, y) + .055 * snow(x, y))


def snow(x, y):
    "no snow lies in these pictures any more: the few hard white patches drew the eye away from the engine"
    return np.zeros(np.broadcast(np.asarray(x, float), np.asarray(y, float)).shape)


# ------------------------------------------------------------------------------- materials
def photo(s, name, size, kind='diff', co=None, turn=0.):
    "a photographed ground texture laid on from above, size metres to a side"
    m = s.n('Mapping'); s.put(m, Vector=co or s.p, Scale=(1 / size,) * 3, Rotation=(0, 0, turn)); q = s.n('TexImage'); q.image = bpy.data.images.load(f'{FOUND}{name}_{kind}_1k.{"png" if kind == "disp" else "jpg"}', check_existing=True)
    if kind != 'diff': q.image.colorspace_settings.name = 'Non-Color'
    s.t.links.new(m.outputs[0], q.inputs[0]); return q.outputs[0]


def twice(s, name, size, kind='diff'):
    "the same photograph at two sizes and turns, mixed by a slow noise, so that its repeat cannot be seen"
    return s.mix(s.ramp(s.noise(.35, 4, .6, co=s.p), .42, .58), photo(s, name, size, kind), photo(s, name, size * 1.73, kind, turn=1.1))


def hue(s, c, sat=1., val=1.): q = s.n('HueSaturation'); s.put(q, Color=c, Saturation=sat, Value=val); return q.outputs[0]


def far_off(s, q, k=8000.): return s.air(q, HAZE[0], k, 25., 1.)


def ground():
    s = N('ground: cinders, dead grass, leaves'); x, y, z = s.xyz(s.p)[:3]; ragged = s.mul(s.math('SUBTRACT', s.noise(.8, 6, .65), .5), 3.2); d = s.add(y, ragged)
    n1 = s.noise(7, 7, .7); n2 = s.noise(60, 4, .7); wet = s.ramp(s.noise(.75, 8, .72, stretch=(.5, 1.3, 1)), .46, .70)
    cinder = s.mix(s.ramp(n1, .28, .72), (.020, .0185, .0172), (.060, .055, .050)); cinder = s.mix(s.ramp(n2, .54, .66), cinder, (.012, .0115, .011)); cinder = s.mix(s.ramp(n2, .40, .30), cinder, (.105, .098, .088)); cinder = s.mix(s.mul(wet, .60), cinder, (.010, .0095, .009))
    grass = hue(s, twice(s, 'withered_grass', 2.6), .48, .36); grass = s.mix(s.ramp(s.noise(.5, 5, .65), .40, .66), grass, hue(s, twice(s, 'brown_mud_leaves_01', 2.2), .75, .55)); leaves = s.mix(1., hue(s, twice(s, 'winter_leaves', 2.4), .35, .95), (.43, .335, .245), 'MULTIPLY'); leaves = s.mix(s.ramp(s.noise(.30, 6, .68), .38, .62), leaves, (.024, .021, .016)); leaves = s.mix(s.ramp(s.noise(2.2, 6, .72), .56, .70), leaves, (.088, .062, .042)); grass = s.mix(1., grass, (.335, .305, .255), 'MULTIPLY'); hump = s.noise(1.6, 6, .62)
    path = s.big(s.ramp(d, -6.7, -5.4, 0., 1.), 0.); path = s.mul(path, s.ramp(d, 9.2, 8.1, 0., 1.)); wood = s.ramp(d, 13.5, 17.5); c = s.mix(wood, grass, leaves); c = s.mix(path, c, cinder)
    hill = s.mix(s.ramp(s.noise(.035, 8, .75), .35, .65), (.022, .0185, .015), (.056, .044, .034)); c = s.mix(s.ramp(s.dist, 70, 220), c, hill)
    # old snow: grey-white, sunk and grainy, its border eaten by the grass, leaves and bark on it
    sn = s.n('Attribute', attribute_type='GEOMETRY', attribute_name='snow').outputs['Fac']; eaten = s.add(s.mul(s.noise(9, 7, .7), .7), s.mul(s.noise(70, 3, .6), .3)); sn = s.ramp(s.add(sn, s.mul(s.math('SUBTRACT', eaten, .5), 1.5)), .42, .60); dirt = s.ramp(s.noise(46, 5, .75), .57, .66); c = s.mix(sn, c, s.mix(s.mul(dirt, .75), s.mix(s.noise(1.3, 5, .6), (.40, .42, .455), (.62, .645, .68)), (.115, .088, .066)))
    h = s.add(s.mul(n1, .5), s.mul(n2, .3)); bh = s.fmix(path, s.xyz(twice(s, 'withered_grass', 2.6, 'disp'))[0], h); q = s.put(s.n('BsdfPrincipled'), Base_Color=c, Roughness=s.fmix(s.mul(path, wet), .93, .50), Normal=s.bump(bh, .06, s.ramp(s.dist, 30, 140, 1., 0.), s.bump(hump, .35, s.mul(wood, .8))), Specular_IOR_Level=.35); m = far_off(s, q)
    X = np.r_[np.linspace(-2600, -160, 160), np.linspace(-158, -30, 260), np.linspace(-29.8, 26, 560), np.linspace(26.3, 120, 200), np.linspace(125, 2600, 150)]; Y = np.r_[np.linspace(-2200, -60, 90), np.linspace(-58, -12, 90), np.linspace(-11.8, 14, 300), np.linspace(14.2, 60, 120), np.linspace(62, 2600, 170)]
    GX, GY = np.meshgrid(X, Y, indexing='ij'); a, b = GX.shape; i = np.arange(a * b).reshape(a, b); me = mesh('ground', np.c_[GX.ravel(), GY.ravel(), height(GX, GY).ravel()], np.c_[i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel()], m, True); me.attributes.new('snow', 'FLOAT', 'POINT').data.foreach_set('value', snow(GX, GY).ravel().astype(np.float32)); put(me)


# ------------------------------------------------------------------------------- track
def _rail_mat():
    "worn main-line rail: a bright running band, not in the middle but toward the gauge side; the rest brown-black with oil and brake dust"
    s = N('rail'); x, y, z = s.xyz(s.p)[:3]; side = None
    for t in TRACKS:
        for sg in (-1, 1): r = s.math('ABSOLUTE', s.math('SUBTRACT', y, t + sg * (RAILS - .006))); side = r if side is None else s.math('MINIMUM', side, r)
    wob = s.mul(s.math('SUBTRACT', s.noise(1., 4, .6, stretch=(1.2, 40, 40)), .5), .008); top = s.ramp(s.up(), .70, .96); band = s.mul(top, s.ramp(s.add(side, wob), .0235, .0165)); a = s.noise(20, 7, .72); st = s.noise(1., 5, .6, stretch=(1.5, 900, 1))
    c = s.mix(s.ramp(a, .3, .7), (.0165, .0120, .0098), (.046, .0285, .0200)); c = s.mix(s.ramp(s.noise(2.6, 5, .6), .45, .65), c, (.0135, .0118, .0105)); c = s.mix(s.mul(top, .7), c, (.052, .046, .041)); c = s.mix(band, c, s.mix(st, (.42, .415, .405), (.60, .595, .585)))
    return s.bsdf(Base_Color=c, Metallic=s.mul(band, .96), Roughness=s.fmix(band, s.add(.55, s.mul(a, .2)), s.add(.14, s.mul(st, .16))), Normal=s.bump(a, .0010, s.inv(band), None, 30))


PROF = [(-.070, -.160), (.070, -.160), (.070, -.152), (.030, -.141), (.010, -.130), (.0075, -.115), (.0075, -.058), (.011, -.046), (.033, -.038), (.0355, -.012), (.0345, -.0045), (.029, -.0008), (.015, 0), (0, .0002), (-.015, 0), (-.029, -.0008), (-.0345, -.0045), (-.0355, -.012), (-.033, -.038), (-.011, -.046), (-.0075, -.058), (-.0075, -.115), (-.010, -.130), (-.030, -.141), (-.070, -.152)]
BOX_F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


def box(x0, x1, y0, y1, z0, z1): return np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float), np.array(BOX_F)


def join(parts):
    V, F, k = [], [], 0
    for v, f in parts: V.append(v); F.append(np.asarray(f) + k); k += len(v)
    return np.concatenate(V), np.concatenate(F)


def rail_parts(x0, x1, y): k = len(PROF); V = np.array([(x, y + p, z) for x in (x0, x1) for p, z in PROF]); return V, np.array([(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)])


def grainwise(s): q = s.xyz(s.co); o = s.n('CombineXYZ'); s.put(o, _0=q[1], _1=q[0], _2=q[2]); return o.outputs[0]


def ties(r, count):
    "hewn and sawn oak ties: edges broken, a little twisted, checks along the grain; each mesh a different stick"
    s = N('tie, creosoted oak, wet'); s.own(); i = s.rnd; w = photo(s, 'weathered_planks', 1.1, co=grainwise(s)); g = s.noise(1., 6, .7, stretch=(30, 2.2, 30)); crack = s.ramp(s.noise(1., 4, .62, stretch=(46, 1.6, 46), dist=.5), .41, .35)
    c = s.mix(1., hue(s, w, .45, .34), s.tone(.50, 1.35), 'MULTIPLY'); c = s.mix(s.ramp(g, .3, .7, 0., .5), c, (.085, .076, .066)); c = s.mix(s.mul(crack, .9), c, (.008, .007, .006)); c = s.mix(s.mul(s.ramp(s.noise(5, 5, .65), .52, .70), .5), c, (.020, .016, .0125))
    m = s.bsdf(Base_Color=c, Roughness=s.add(.52, s.mul(g, .3)), Normal=s.bump(crack, -.006, .9, s.bump(g, .004, .8, s.bevel(1.))), Specular_IOR_Level=.4); L = []
    for _ in range(count):
        ny, V, F = 14, [], []; w2, h = r.uniform(.105, .125), .178; prof = [(-w2, -h), (w2, -h), (w2, -.018), (w2 - .018, 0), (-w2 + .018, 0), (-w2, -.018)]; k = len(prof); yy = np.linspace(-1.295, 1.295, ny); wob = r.normal(0, .0035, (ny, k, 2)); bow = .010 * np.sin(yy * r.uniform(.8, 1.6) + r.uniform(0, 6))
        for j, y in enumerate(yy): V += [(p + bow[j] + wob[j, q, 0], y + (r.normal(0, .006) if j in (0, ny - 1) else 0), z + wob[j, q, 1] * (z > -.1) - .160) for q, (p, z) in enumerate(prof)]
        F = [(j * k + a, j * k + (a + 1) % k, (j + 1) * k + (a + 1) % k, (j + 1) * k + a) for j in range(ny - 1) for a in range(k)]; o = (ny - 1) * k; F += [(0, 5, 4, 1), (1, 4, 3, 2), (o + 1, o + 4, o + 5, o), (o + 2, o + 3, o + 4, o + 1)]; L.append(mesh('tie', V, F, m)); L[-1]['bev'] = .004
    return L


def track(x0=-900., x1=900., near=(-60, 40)):
    rm = _rail_mat(); s = N('spikes, plates and joint bars'); s.own(); a = s.noise(60, 6, .7); sp = s.bsdf(Base_Color=s.mix(s.ramp(a, .35, .65), (.017, .0125, .010), (.058, .033, .022)), Roughness=.62, Normal=s.bump(a, .0012, .7, s.bevel(1.))); T = ties(np.random.default_rng(4), 9)
    for t in TRACKS:
        for sg in (-1, 1): V, F = rail_parts(x0, x1, t + sg * RAILS); m = mesh('rail', V, F, rm, True); m.set_sharp_from_angle(angle=.6); put(m)
    # the plate under the rail, 7 x 9 in, and four spikes with their heads turned over the foot of the rail
    head = lambda y, f: join([box(-.0085, .0085, y - .0085, y + .0085, -.20, -.139), box(-.0125, .0125, min(y - .010, y - f * .026), max(y + .010, y - f * .026), -.1475, -.134)]); plate = join([box(-.09, .09, -.115, .115, -.171, -.160)] + [tuple((v + (sx * .055, 0, 0), f)) for sx, sy in ((1, 1), (-1, -1)) for v, f in [head(sy * .079, sy)]])
    pm = mesh('plate and spikes', *plate, sp); pm['bev'] = .0015
    bar = [box(-.36, .36, .0085, .024, -.128, -.052), box(-.36, .36, .0085, .046, -.146, -.128)]; bolts = []
    for bx in (-.27, -.13, .13, .27): c = np.linspace(0, 2 * np.pi, 7)[:-1]; bolts.append((np.array([(bx + .018 * math.cos(q), y, -.090 + .018 * math.sin(q)) for y in (.024, .044) for q in c]), [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)] + [(6, 7, 8, 9), (6, 9, 10, 11)]))
    jm = mesh('joint bar', *join(bar + bolts), sp); jm['bev'] = .0015
    for t in TRACKS:
        for x in np.arange(-330, 330, TIE):
            put(T[rng.integers(9)], (x + rng.normal(0, .014), t + rng.normal(0, .028), rng.normal(-.003, .004)), (0, rng.normal(0, .006), rng.normal(0, .010) + (math.pi if rng.random() < .5 else 0)))
            if near[0] < x < near[1]:
                for sg in (-1, 1): put(pm, (x, t + sg * RAILS, rng.uniform(-.001, .002)), (0, 0, rng.normal(0, .02) + (math.pi if rng.random() < .5 else 0)))
        for x in np.arange(-150, 60, 10.06):
            for sg in (-1, 1):
                for f in (0, math.pi): put(jm, (x + (4.3 if sg > 0 else 0) + TIE / 2, t + sg * RAILS, 0), (0, 0, f))


def scatter(meshes, P, size, tilt=.5, up=None):
    "copies of the meshes at the points P, each with its own size, turn and tilt, as instances of one mesh of small triangles"
    n = len(P); nn = np.c_[rng.normal(0, tilt, (n, 2)), np.ones(n)] if tilt > 0 else np.c_[np.zeros((n, 2)), np.ones(n)]; nn /= np.linalg.norm(nn, axis=1)[:, None]; a = rng.uniform(0, 2 * math.pi, n); t = np.c_[np.cos(a), np.sin(a), np.zeros(n)]; t -= nn * (t * nn).sum(1)[:, None]; t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(nn, t)
    T = np.stack([P + (t * math.cos(k) + b * math.sin(k)) * size[:, None] * .8774 for k in (0, 2.0944, 4.18879)], 1); w = rng.integers(0, len(meshes), n)
    for i, me in enumerate(meshes):
        V = T[w == i].reshape(-1, 3)
        if not len(V): continue
        par = put(mesh('scatter', V, np.arange(len(V)).reshape(-1, 3))); par.instance_type = 'FACES'; par.use_instance_faces_scale = True; par.instance_faces_scale = 1.; par.show_instancer_for_render = False; o = link(bpy.data.objects.new('one', me)); o.parent = par


def hull(p):
    import bmesh; bm = bmesh.new(); [bm.verts.new(v) for v in p]; r = bmesh.ops.convex_hull(bm, input=list(bm.verts)); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bmesh.ops.triangulate(bm, faces=list(bm.faces)); bm.verts.index_update(); V = np.array([v.co[:] for v in bm.verts]); F = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); return V, F


def worn(V, F, q):
    "a broken stone that has lain some years under trains: its corners knocked off, its faces uneven"
    import bmesh; bm = bmesh.new(); v = [bm.verts.new(a) for a in V]; [bm.faces.new([v[i] for i in f]) for f in F]; bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    for _ in range(1): bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=.42, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.verts.index_update(); W = np.array([a.co[:] for a in bm.verts]); G = np.array([[a.index for a in f.verts] for f in bm.faces]); bm.free(); k = 1 + .13 * perlin(W[:, 0] * 2.1 + q * 5.3, W[:, 1] * 2.1, W[:, 2] * 2.1) + .045 * perlin(W[:, 0] * 5.5 + q, W[:, 1] * 5.5, W[:, 2] * 5.5); return W * 1.06 * k[:, None], G


def stone_mat(name='crushed stone', instanced=True):
    "broken limestone and trap: pale faces, brown where the shoes' dust and the rail's rust fall, black with oil between the rails, darker and shinier where wet"
    s = N(name); oi = s.n('ObjectInfo'); i = oi.outputs['Random'] if instanced else s.n('NewGeometry').outputs['Random Per Island']; pos = oi.outputs['Location'] if instanced else s.p; y = s.xyz(pos)[1]; a = s.noise(40, 6, .72); f = s.noise(260, 3, .6)
    c = s.mix(i, (.052, .050, .048), (.165, .158, .148)); c = s.mix(s.ramp(i, .82, .86), c, (.110, .076, .055)); c = s.mix(s.ramp(i, .10, .06), c, (.24, .232, .218)); c = s.mix(s.mul(s.ramp(a, .40, .70), .55), c, (.036, .031, .027)); t = None
    for k in TRACKS: q = s.math('ABSOLUTE', s.math('SUBTRACT', y, k)); t = q if t is None else s.math('MINIMUM', t, q)
    slow = s.noise(1.1, 5, .6, co=pos); oil = s.mul(s.ramp(t, .62, .18), s.ramp(slow, .25, .55, .55, 1.)); bed = s.mul(s.ramp(t, 1.35, .72), s.ramp(slow, .3, .65, .35, .85)); rust = s.mul(s.ramp(s.math('ABSOLUTE', s.math('SUBTRACT', t, RAILS)), .42, .10), .60)
    c = s.mix(s.mul(rust, .7), c, (.070, .043, .029)); c = s.mix(s.mul(s.big(oil, s.mul(bed, .8)), .88), c, (.0170, .0140, .0115)); wet = s.ramp(s.noise(.6, 4, .6, co=pos), .40, .62); up = s.up(); foul = s.ramp(s.noise(.55, 5, .6, co=pos), .46, .62); c = s.mix(s.mul(foul, s.ramp(s.noise(55, 5, .7), .30, .60, .35, .90)), c, (.030, .0265, .0225)); c = s.mix(s.mul(s.ramp(up, .3, -.4), .7), c, (.020, .0175, .015))
    return s.bsdf(Base_Color=s.mix(s.mul(wet, .30), c, (.020, .019, .018)), Roughness=s.fmix(s.big(oil, s.mul(wet, .45)), .84, .40), Normal=s.bump(f, .0011, .6, s.bump(a, .004, .7, None, 40), 260), Specular_IOR_Level=.42)


def stones(D=1.):
    m = stone_mat(); r = np.random.default_rng(12); L = []
    for q in range(22):
        k = r.integers(9, 15); p = r.normal(size=(k, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; p *= r.uniform(.72, 1.04, (k, 1)) * np.array((1., r.uniform(.60, .95), r.uniform(.45, .85))); me = mesh('stone', *worn(*hull(p), q), m, True); me['bev'] = .0; L.append(me)
    # where the bed is choked with cinders and dirt the stones stand only half out of it, and the small ones are lost in it
    def lay(x0, x1, y0, y1, per, size, sig=.34, sink=.15):
        n = int((x1 - x0) * (y1 - y0) * per * D); x = rng.uniform(x0, x1, n); y = rng.uniform(y0, y1, n); r_ = size * np.clip(rng.lognormal(0, sig, n), .35, 2.2); on = (abs((x + 330 + TIE / 2) % TIE - TIE / 2) < .125) & (np.min([abs(y - t) for t in TRACKS], axis=0) < 1.31); rl = np.min([abs(abs(y - t) - RAILS) for t in TRACKS], axis=0) < .080
        fade = np.clip((height(x, y) + .70) / .16, .03, 1) if size > .02 else np.ones(n); keep = (~on | (rng.random(n) < .035)) & ~(rl & (rng.random(n) < .93)) & (rng.random(n) < fade); foul = np.clip((fbm(x * .55, y * .9, 63., 4) - .02) / .22, 0, 1) if size > .012 else 0.; z = np.where(on, -.160 + r_ * .3, height(x, y) + r_ * (sink - .75 * foul) + rng.uniform(-.014, .018, n)); return np.c_[x, y, z][keep], r_[keep]
    for a in ((-22, 24, -2.7, 6.6, 760, .0235, .42), (-22, 24, -2.7, 6.6, 300, .0335, .36), (-22, 24, -2.6, 6.5, 26, .052, .22), (-14, 24, -2.7, 6.6, 1500, .0095, .45), (-70, -22, -2.7, 6.6, 520, .034), (-190, -70, -2.6, 6.6, 130, .058), (24, 60, -2.7, 6.6, 400, .034), (60, 240, -2.6, 6.6, 90, .058), (-14, 24, -6.6, -2.2, 900, .0070), (-14, 24, -6.6, -2.2, 150, .013), (-14, 24, -5.0, -2.4, 26, .026), (24, 44, -6.6, -2.2, 420, .0088), (44, 90, -6.6, -2.2, 130, .015), (90, 240, -6.6, -2.2, 26, .030), (-34, -14, -6.6, -2.2, 420, .0088), (-80, -34, -6.6, -2.2, 130, .015), (-240, -80, -6.6, -2.2, 26, .030)): scatter(L, *lay(*a))


# ------------------------------------------------------------------------------- things that grow
def grow(seed, high, levels=(11, 7, 5, 4), form=.42, thick=.0125, side=5, twig=.0032, wander=.16):
    """One bare hardwood. Each level's branches leave the last ones along their outer part, bend toward the light, and get thinner. form: how high the first limb stands (woodland trees are bare below)."""
    r = np.random.default_rng(seed); norm = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9); seg = []
    P0 = np.zeros((1, 3)); D = norm(np.array([[r.normal(0, .03), r.normal(0, .03), 1.]])); Lg = np.array([high * .80]); R = np.array([high * thick])
    for l in range(len(levels) + 1):
        k = (14, 7, 5, 4, 3)[l]; n = len(P0); pts = [P0]; rad = [R]; d = D; end = .07 if l == 0 else .16
        for j in range(k): d = norm(d + r.normal(0, wander * (.28 if l == 0 else 1.), (n, 3)) + np.array((0, 0, (.02, .10, .10, .06, .03)[l]))); pts.append(pts[-1] + d * (Lg / k)[:, None]); rad.append(np.maximum(R * (1 - (1 - end) * (j + 1) / k), twig))
        pts = np.stack(pts, 1); rad = np.stack(rad, 1)
        for j in range(k): seg.append((pts[:, j], pts[:, j + 1], rad[:, j], rad[:, j + 1]))
        if l == len(levels): break
        c = levels[l]; m = n * c; lo = form if l == 0 else .22; u = np.clip((np.tile((np.arange(c) + r.uniform(.1, .9, (n, c))) / c, 1) * (1 - lo) + lo), 0, .999).reshape(-1); own = np.repeat(np.arange(n), c); f = u * k; j = f.astype(int); f = (f - j)[:, None]
        base = pts[own, j] * (1 - f) + pts[own, j + 1] * f; along = norm(pts[own, j + 1] - pts[own, j]); x = r.normal(size=(m, 3)); x = norm(x - along * (x * along).sum(1)[:, None]); ang = r.uniform(.55, 1.15, m) if l == 0 else r.uniform(.45, 1.05, m)
        D = norm(along * np.cos(ang)[:, None] + x * np.sin(ang)[:, None]); Lg = Lg[own] * (r.uniform(.30, .50, m) * (1.12 - .55 * u) if l == 0 else r.uniform(.38, .66, m) * (1.15 - .6 * u)); R = np.minimum(rad[own, j] * r.uniform(.38, .62, m), rad[own, j] * .8); P0 = base
    A, B, ra, rb = (np.concatenate(v) for v in zip(*seg)); return tubes(A, B, ra, rb, side)


def tubes(A, B, ra, rb, k=4):
    d = B - A; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; a = np.where(abs(d[:, 2:]) < .9, np.array((0, 0, 1.)), np.array((1., 0, 0))); u = np.cross(a, d); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(d, u); t = np.linspace(0, 2 * math.pi, k, endpoint=False)
    c = [u * math.cos(q) + v * math.sin(q) for q in t]; V = np.stack([A + x * ra[:, None] for x in c] + [B + x * rb[:, None] for x in c], 1); i = np.arange(len(A))[:, None] * 2 * k; F = np.concatenate([np.hstack([i + j, i + (j + 1) % k, i + k + (j + 1) % k, i + k + j]) for j in range(k)]); return V.reshape(-1, 3), F


def woods(near=1.):
    s = N('bark'); s.co = s.n('TexCoord').outputs['Object']; i = s.n('ObjectInfo').outputs['Random']; a = s.noise(1., 6, .7, stretch=(120, 120, 22)); b = s.noise(1., 5, .7, stretch=(600, 600, 90)); c = s.mix(a, (.020, .0175, .015), (.075, .067, .057)); c = s.mix(s.ramp(i, .45, 1.), c, s.mix(a, (.040, .038, .033), (.150, .142, .125))); c = s.mix(s.mul(s.ramp(s.noise(1., 5, .65, stretch=(60, 60, 26)), .56, .70), .55), c, (.085, .098, .070)); c = s.mix(s.mul(s.ramp(b, .5, .36), .8), c, (.015, .0125, .0105)); bark = far_off(s, s.put(s.n('BsdfPrincipled'), Base_Color=c, Roughness=.92, Normal=s.bump(b, .02, s.ramp(s.dist, 25, 90, .9, 0.))))
    s = N('bark, far'); i = s.n('ObjectInfo').outputs['Random']; barkf = far_off(s, s.put(s.n('BsdfPrincipled'), Base_Color=s.mix(i, (.052, .041, .036), (.118, .100, .088)), Roughness=1.))
    A = [mesh('hardwood', *grow(100 + k, 1., (13, 8, 6, 5), form=(.34, .46, .40, .52, .30, .44, .38, .20, .60, .27, .50, .36)[k], thick=(.0125, .0125, .0125, .0125, .0125, .0125, .0125, .0175, .0100, .0150, .0112, .0190)[k], wander=(.16, .16, .16, .16, .16, .16, .16, .25, .13, .22, .19, .30)[k], twig=.00022, side=5), bark, True) for k in range(12)]; Bf = [mesh('hardwood, far', *grow(200 + k, 1., (11, 7, 5), form=(.36, .30, .44, .26)[k], twig=.0011, side=3), barkf) for k in range(4)]; S = [mesh('sapling', *grow(300 + k, 1., (9, 5, 4), form=.12, thick=.008, twig=.0006, side=4), bark) for k in range(4)]
    def sow(M, n, x0, x1, y0, y1, lo, hi, clump=-.12, freq=.05, tilt=.055):
        x = rng.uniform(x0, x1, int(n)); y = rng.uniform(y0, y1, int(n)); k = fbm(x * freq, y * freq, 17., 3) > clump; x, y = x[k], y[k]; scatter(M, np.c_[x, y, height(x, y) - .15], rng.uniform(lo, hi, len(x)), tilt)
    sow(A, 95 * near, -110, 60, 16.5, 30, 14, 22); sow(A, 230 * near, -170, 90, 30, 75, 16, 24, -.3); sow(S, 420 * near, -120, 60, 14.5, 32, 2., 6.5, -.05, .12, .12); sow(S, 160, -160, 60, -19, -11.5, 1.2, 3., .10, .10, .15)
    sow(A, 60, -240, -60, -70, -26, 14, 21, .0); sow(A, 60, -60, 90, -120, -62, 13, 21, -.2); sow(A, 45, -60, 130, -66, -40, 13, 20, -.1); sow(S, 260, -60, 130, -60, -20, 1.2, 4.5, .0, .10, .12); sow(S, 200, -60, 90, -90, -48, 2., 6., -.1, .12, .12); sow(A, 260, -330, -100, 24, 110, 13, 22, -.45); sow(Bf, 1500, -800, -200, 30, 260, 13, 22, -.45, .02); sow(Bf, 900, -700, 700, -700, -120, 13, 21, -.2, .02); sow(S, 1500 * near, -90, 60, 18, 60, 1.5, 6.5, -.3, .12, .14); sow(A, 170 * near, 60, 330, 15, 75, 13, 21, -.25); sow(S, 500, 60, 260, 13.5, 40, 2., 6., -.2, .12, .12); sow(Bf, 5200, 200, 2400, 40, 900, 14, 23, -.45, .02); sow(Bf, 1500, 250, 2400, -600, -25, 13, 21, -.15, .02); sow(Bf, 3600, -700, 420, 60, 330, 14, 23, -.35, .02); sow(Bf, 9000, -1500, 500, 330, 1100, 15, 25, -.5, .02); sow(Bf, 2600, -1400, -240, -420, -32, 13, 21, -.12, .02); sow(Bf, 1500, -240, 300, -240, -60, 12, 20, -.05, .02); sow(Bf, 3200, -1500, 500, -1100, -260, 14, 23, -.3, .02); sow(Bf, 5200, -2300, -900, -900, 700, 15, 24, -.5, .02)


def hemlock(seed, side=3):
    "an eastern hemlock, the state's tree: straight stem, tier over tier of thin drooping boughs, each a flat spray of dark needles"
    r = np.random.default_rng(seed); A, B, ra, rb, V, F = [], [], [], [], [], []; n = 0
    for j in range(10): A.append((0, 0, j / 10)); B.append((0, 0, (j + 1) / 10)); ra.append(.013 * (1 - j / 10.3)); rb.append(.013 * (1 - (j + 1) / 10.3))
    u = .06
    while u < .985:
        full = .235 * (1 - u) ** .82 * min(1., .45 + u * 2.6) + .008
        for q in range(r.integers(3, 6)):
            a = r.uniform(0, 6.283); L = full * r.uniform(.55, 1.12) * (.35 if r.random() < .10 else 1.); d = np.array((math.cos(a), math.sin(a), 0)); up = r.uniform(.05, .30); t = np.linspace(0, 1, 6); P = np.outer(t * L, d) + np.c_[t * 0, t * 0, u + r.uniform(-.008, .008) + L * (up * t - (.45 + up) * t ** 2)]; s_ = np.array((-d[1], d[0], 0)); A += list(P[:-1]); B += list(P[1:]); w = .0024 * (L / .2 + .2); ra += list(w * (1 - t[:-1] * .8)); rb += list(w * (1 - t[1:] * .8))
            for k in range(int(9 + 90 * L)):
                f = r.uniform(.16, 1.); c = np.array([np.interp(f, t, P[:, i]) for i in range(3)]); sg = r.choice((-1, 1)); l = L * r.uniform(.16, .42) * (1.15 - .75 * f) + .006; e = sg * s_ * r.uniform(.5, 1.) + d * r.uniform(.3, 1.); e /= np.linalg.norm(e); g = np.cross((0, 0, 1.), e)
                for b in range(5): o = c + e * l * b / 5; m = e * .55 + g * (1 if b % 2 else -1) * .8; tip = o + m * l * .42 * (1.1 - b / 6) + np.array((0, 0, -l * r.uniform(.05, .28))); wd = e * l * .085 + np.array((0, 0, l * r.normal(0, .02))); V += [o - wd, o + wd, tip + wd * .5, tip - wd * .5]; F.append((n, n + 1, n + 2, n + 3)); n += 4
        u += r.uniform(.010, .021)
    v, f = tubes(*(np.array(q) for q in (A, B, ra, rb)), side); return np.r_[v, np.array(V)], np.r_[f, np.array(F) + len(v)], len(f)


def evergreens():
    s = N('hemlock'); s.co = s.n('TexCoord').outputs['Object']; i = s.n('ObjectInfo').outputs['Random']; isl = s.n('NewGeometry').outputs['Random Per Island']; c = s.mix(isl, (.0085, .0135, .0080), (.030, .042, .021)); c = s.mix(s.ramp(i, .5, 1., 0., .4), c, (.034, .037, .017)); need = far_off(s, s.put(s.n('BsdfPrincipled'), Base_Color=c, Roughness=.62, Specular_IOR_Level=.3)); s = N('hemlock bark'); bk = far_off(s, s.put(s.n('BsdfPrincipled'), Base_Color=(.034, .026, .021), Roughness=.95)); M = []
    for k in range(5): V, F, n = hemlock(700 + k); me = mesh('hemlock', V, F, need); me.materials.append(bk); me.polygons.foreach_set('material_index', np.r_[np.ones(n, np.int32), np.zeros(len(F) - n, np.int32)]); M.append(me)
    r = np.random.default_rng(88)
    def sow(n, x0, x1, y0, y1, lo, hi, cl, freq): x = r.uniform(x0, x1, n); y = r.uniform(y0, y1, n); k = fbm(x * freq, y * freq, 51., 3) > cl; x, y = x[k], y[k]; scatter(M, np.c_[x, y, height(x, y) - .2], r.uniform(lo, hi, len(x)), .02)
    sow(70, -140, 90, 24, 48, 5, 17, .10, .030); sow(26, -120, 70, 17, 26, 1.5, 6, .04, .06); sow(170, -260, 160, 45, 130, 9, 20, .10, .020); sow(500, -700, 420, 100, 420, 12, 22, .10, .010); sow(900, -1500, 900, 300, 1000, 13, 23, .12, .006); sow(330, -900, 1200, -520, -60, 8, 19, .13, .012); sow(26, -70, 90, -60, -26, 3, 11, .10, .04); sow(700, 250, 2300, 45, 700, 12, 22, .12, .008); sow(300, 300, 2300, -500, -45, 9, 19, .15, .010)


def grass(D=1.):
    s = N('dead grass'); i = s.n('ObjectInfo').outputs['Random']; h = s.xyz(s.n('TexCoord').outputs['Object'])[2]; isl = s.n('NewGeometry').outputs['Random Per Island']; c = s.mix(isl, (.068, .055, .039), (.200, .164, .117)); c = s.mix(s.ramp(i, .72, .95, 0., .6), c, (.098, .066, .043)); c = s.mix(s.ramp(i, .10, .02), c, (.045, .050, .024)); c = s.mix(s.ramp(h, .22, .0), c, (.022, .017, .012))
    q = s.put(s.n('BsdfPrincipled'), Base_Color=c, Roughness=.72, Specular_IOR_Level=.3); t = s.put(s.n('BsdfTranslucent'), Color=c); m = s.n('MixShader'); s.put(m, _0=.28); s.t.links.new(q.outputs[0], m.inputs[1]); s.t.links.new(t.outputs[0], m.inputs[2]); gm = s.shade(m); r = np.random.default_rng(6)
    def tuft(blades, spread, lean, wide, lie=0.):
        V, F = [], []
        for b in range(blades):
            a = r.uniform(0, 6.283); q = spread * r.uniform(0, 1) ** .6; L_ = r.uniform(.40, 1.05); ln = r.uniform(*lean); d = np.array((math.cos(a + r.normal(0, .5)), math.sin(a + r.normal(0, .5)), 0)); sd = np.array((-d[1], d[0], 0)) * r.uniform(.6, 1.2) * wide; p = np.array((q * math.cos(a), q * math.sin(a), 0)); n0 = len(V)
            for t in np.linspace(0, 1, 6): e = p + d * ln * L_ * t ** 1.8 + np.array((0, 0, L_ * (1 - lie) * max(.0, t - .42 * ln * t ** 2.6))); w = (1 - t) ** .6 + .05; V += [e - sd * w, e + sd * w]
            F += [(n0 + 2 * j, n0 + 2 * j + 1, n0 + 2 * j + 3, n0 + 2 * j + 2) for j in range(5)]
        return mesh('tuft', V, F, gm, True)
    stand = [tuft(130, .30, (.1, .9), .0065) for _ in range(6)]; mat = [tuft(120, .75, (.8, 1.7), .008, .45) for _ in range(6)]; thin = [tuft(26, .16, (.2, 1.1), .008) for _ in range(5)]
    def weed():
        V, F = tubes(*[np.array(v) for v in zip(*[((0, 0, 0), (.02, .01, .55), .006, .0045), ((.02, .01, .55), (.05, .0, 1.), .0045, .003)] + [((.03, .005, z), (.03 + .20 * math.cos(q), .20 * math.sin(q), z + .17), .003, .0016) for z, q in zip(r.uniform(.5, .95, 12), r.uniform(0, 6.28, 12))] + [((.03 + .20 * math.cos(q), .20 * math.sin(q), z + .17), (.03 + .215 * math.cos(q), .215 * math.sin(q), z + .20), .012, .008) for z, q in zip(r.uniform(.5, .95, 14), r.uniform(0, 6.28, 14))])], k=4); return mesh('weed', V, F, gm)
    W = [weed() for _ in range(4)]
    def sow(M, x0, x1, y0, y1, per, size, cl=-.15, fr=.6, tilt=.14, seed=11.):
        n = int((x1 - x0) * (y1 - y0) * per * D); x = rng.uniform(x0, x1, n); y = rng.uniform(y0, y1, n); k = (fbm(x * fr, y * fr, seed, 4) > cl) & (snow(x, y) < rng.uniform(.25, 1.6, n)); x, y = x[k], y[k]; scatter(M, np.c_[x, y, height(x, y) - .012], size * np.clip(rng.lognormal(0, .33, len(x)), .4, 2.1), tilt)
    for a in ((mat, -40, 60, -34, -15, 9, .36, -.35, .3), (stand, -40, 60, -34, -15, 6, .40, -.05, .3), (mat, -60, 120, -75, -33, 1.6, .60, -.25, .15), (stand, -60, 120, -75, -33, 1.4, .60, -.05, .15), (mat, -40, 24, -16, -6.6, 34, .22, -.4), (stand, -40, 24, -16, -6.9, 14, .28, -.05), (mat, -90, 30, 8.3, 18, 30, .27, -.45), (stand, -90, 30, 8.6, 18.5, 14, .34, -.06), (thin, -30, 24, -7.0, -5.2, 6, .15, .06), (thin, -34, 24, -5.4, -2.6, .55, .10, .12), (thin, -40, 24, 5.8, 8.8, 2.6, .15, .04), (W, -60, 24, 8.8, 16.5, .55, .85, .02), (W, -50, 22, -14, -7.0, .35, .75, .05), (mat, -200, -40, -34, -7, 2.2, .50, -.1, .2), (stand, -200, -40, -34, -7, 1.8, .52, .0, .2), (mat, -240, -90, 8.6, 22, 3., .50, -.2, .2), (mat, 24, 260, 8.6, 24, 6, .46, -.4), (stand, 24, 160, 8.6, 20, 5, .42, -.1), (mat, 24, 260, -30, -7, 4, .46, -.3)): sow(*a)
    # fallen leaves: oak and beech, curled, caught in the grass, along the ditch and between the stones
    s = N('fallen leaves'); i = s.n('ObjectInfo').outputs['Random']; c = s.mix(i, (.050, .026, .015), (.170, .095, .052)); lm = s.bsdf(Base_Color=c, Roughness=.62); L = []
    for _ in range(6): u = np.linspace(-1, 1, 7); half = .42 * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (1 + .22 * np.sin(u * 9 + r.uniform(0, 6))); cz = r.uniform(.1, .4) * u ** 2 + r.normal(0, .03, 7); V = np.r_[np.c_[u, -half, cz + half * r.uniform(.2, .8)], np.c_[u, u * 0, cz], np.c_[u, half, cz + half * r.uniform(.2, .8)]]; L.append(mesh('leaf', V, [(j + 7 * q, j + 1 + 7 * q, j + 8 + 7 * q, j + 7 + 7 * q) for q in (0, 1) for j in range(6)], lm, True))
    for x0, x1, y0, y1, per, cl in ((-20, 24, -14, -6.0, 60, -.1), (-24, 24, 7.2, 14, 60, -.1), (-20, 24, -6.2, -2.6, 5, .0), (-20, 24, -2.6, 6.5, 1.6, .05), (-75, 40, 13, 34, 150, -.6), (-110, 40, 34, 62, 60, -.6)): sow(L, x0, x1, y0, y1, per, .036, cl, .9, .45, 23.)


def litter():
    "what lies on the floor of the woods: fallen limbs, a few grey sandstone boulders, mountain laurel that keeps its leaves"
    r = np.random.default_rng(31); s = N('sandstone'); a = s.noise(3, 7, .7, co=s.p); st = s.bsdf(Base_Color=s.mix(s.ramp(a, .3, .7), (.045, .043, .038), (.150, .140, .122)), Roughness=.9, Normal=s.bump(a, .05, .8)); R = [mesh('boulder', *hull((lambda p: p / np.linalg.norm(p, axis=1)[:, None] * r.uniform(.75, 1.05, (26, 1)) * (1, .75, .5))(r.normal(size=(26, 3)))), st) for _ in range(6)]
    s = N('fallen limb'); a = s.noise(6, 6, .7, co=s.p); bk = s.bsdf(Base_Color=s.mix(a, (.024, .020, .017), (.115, .100, .085)), Roughness=.9); B = [mesh('limb', *grow(400 + k, 1., (5, 3), form=.2, thick=.022, twig=.002, side=5), bk, True) for k in range(4)]
    s = N('laurel leaves'); i = s.n('NewGeometry').outputs['Random Per Island']; lf = s.bsdf(Base_Color=s.mix(i, (.013, .019, .009), (.045, .055, .024)), Roughness=.42); M_ = []
    for k in range(4):
        n = 1500; d = r.normal(size=(n, 3)); d[:, 2] = abs(d[:, 2]); d /= np.linalg.norm(d, axis=1)[:, None]; c = d * r.uniform(.55, 1., (n, 1)) * (1., 1., .85) * (1 + .22 * perlin(d[:, 0] * 3 + k, d[:, 1] * 3, 2.))[:, None]; t = np.cross(d, r.normal(size=(n, 3))); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(d, t); V = np.stack([c - t * .075, c + b * .026 + d * .01, c + t * .075 - d * .015, c - b * .026 + d * .01], 1).reshape(-1, 3); M_.append(mesh('laurel', V, np.arange(4 * n).reshape(-1, 4), lf))
    def lay(M, n, x0, x1, y0, y1, lo, hi, tilt, cl, sink): x = rng.uniform(x0, x1, n); y = rng.uniform(y0, y1, n); k = fbm(x * .09, y * .09, 41., 3) > cl; x, y = x[k], y[k]; q = rng.uniform(lo, hi, len(x)); scatter(M, np.c_[x, y, height(x, y) - sink * q], q, tilt)
    lay(R, 170, -110, 45, 13, 60, .15, .75, .4, -.1, .25); lay(M_, 260, -130, 45, 17, 60, .5, 1.3, .12, .16, .10); x = rng.uniform(-90, 40, 160); y = rng.uniform(14, 50, 160)
    for a, b in zip(x, y): q = rng.uniform(1.5, 5.5); put(B[rng.integers(4)], (a, b, float(height(a, b)) + .10), (rng.normal(1.52, .06), 0, rng.uniform(0, 6.28)), (q,) * 3)


def poles():
    "the telegraph line beside the tracks: chestnut poles, three cross-arms, glass insulators, iron wire"
    s = N('pole, weathered chestnut'); g = s.noise(1., 6, .68, stretch=(26, 26, .7)); k = s.ramp(s.noise(1., 4, .6, stretch=(60, 60, 1.1), dist=.4), .40, .33); c = s.mix(g, (.030, .026, .022), (.105, .095, .084)); c = s.mix(s.mul(k, .85), c, (.014, .012, .011)); pw = far_off(s, s.put(s.n('BsdfPrincipled'), Base_Color=c, Roughness=.9)); yp = 10.8; S, I, W, prev = [], [], [], None
    for x in np.arange(590, -900, -42.):
        g0 = float(height(x, yp)); top = g0 + 8.8; lean = (rng.normal(0, .10), rng.normal(0, .08)); S.append(((x, yp, g0 - .5), (x + lean[0], yp + lean[1], top), .150, .098)); ins = []
        for zz in (.28, .80, 1.32):
            S.append(((x - .12 + lean[0], yp + lean[1] - 1.40, top - zz), (x - .12 + lean[0], yp + lean[1] + 1.40, top - zz), .050, .050)); S.append(((x - .15 + lean[0], yp + lean[1] - .55, top - zz), (x - .11 + lean[0], yp + lean[1], top - zz - .48), .012, .012)); S.append(((x - .15 + lean[0], yp + lean[1] + .55, top - zz), (x - .11 + lean[0], yp + lean[1], top - zz - .48), .012, .012))
            for q in (-1.30, -.95, -.60, .60, .95, 1.30): b = (x - .12 + lean[0], yp + lean[1] + q, top - zz); S.append((b, (b[0], b[1], b[2] + .13), .014, .012)); I += [((b[0], b[1], b[2] + .10), (b[0], b[1], b[2] + .17), .036, .032), ((b[0], b[1], b[2] + .17), (b[0], b[1], b[2] + .215), .026, .018)]; ins.append((b[0], b[1] + .03, b[2] + .165))
        if prev:
            for a, b in zip(prev, ins): a, b = np.array(a), np.array(b); t = np.linspace(0, 1, 17); q = a + (b - a) * t[:, None]; q[:, 2] -= 4 * .50 * t * (1 - t); W += [(q[j], q[j + 1], .0036, .0036) for j in range(16)]
        prev = ins
    arr = lambda L: [np.array(v, float) for v in zip(*L)]; put(mesh('telegraph poles', *tubes(*arr(S), 10), pw, True)); s = N('insulator glass, aqua'); put(mesh('insulators', *tubes(*arr(I), 10), s.bsdf(Base_Color=(.030, .052, .050), Roughness=.22, Coat_Weight=.5), True)); s = N('wire'); put(mesh('telegraph wires', *tubes(*arr(W), 3), far_off(s, s.put(s.n('BsdfPrincipled'), Base_Color=(.020, .020, .019), Roughness=.7))))


def build(near=1.):
    "make the place, or take it from renders/tmp if this file and the sky have not changed since it was made"
    import hashlib, time; f = f"{HERE}/tmp/land_{hashlib.md5(open(__file__, 'rb').read() + repr((near, HAZE)).encode()).hexdigest()[:10]}.blend"
    if os.path.exists(f):
        with bpy.data.libraries.load(f) as (a, b): b.collections = ['place']
        bpy.context.scene.collection.children.link(b.collections[0]); return
    COL[0] = bpy.data.collections.new('place'); os.makedirs(HERE + '/tmp', exist_ok=True)
    for g in (ground, track, lambda: stones(near), lambda: grass(near), lambda: woods(near), evergreens, litter, poles): t = time.time(); g(); print('## land', round(time.time() - t, 1), flush=True)
    bpy.data.libraries.write(f + f'.{os.getpid()}', {COL[0]}); os.replace(f + f'.{os.getpid()}', f); bpy.context.scene.collection.children.link(COL[0])
