"""Steam and smoke for the pictures. PAINTED, not computed: the shapes are plumes of noise; only where they stand (read from the solids) and, in the films, when the exhaust beats (motion.json, steam computed) are found and not chosen.
Every plume is a thin body of droplets in its own box, in coordinates that ride with the engine. The noise is stretched with the plume's own width, so that eddies grow as it spreads."""
import bpy, json, math, os, numpy as np
IN = .0254; HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = 'steam and smoke are painted: their shape, thickness and drift are chosen by eye. Their places are read from the solids'
WHITE = (.965, .97, .975); HAZE = (.47, .44, .40)


def spot(P, sub, name, side=0):
    "bounding box in metres (low, high) of the pieces with this name; side -1 right, 1 left"
    lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    for p in P:
        if p['sub'] != sub or p['name'] != name: continue
        for T in p['T']:
            v = p['V'] @ T[:3, :3].T + T[:3, 3]; a, b = v.min(0), v.max(0)
            if side and (a[1] + b[1]) * side < 0: continue
            lo, hi = np.minimum(lo, a), np.maximum(hi, b)
    assert lo[0] < 1e8, f'no piece {sub}/{name}: the plume has no place'
    return lo * IN, hi * IN


def body(name, at, r0, spread, high, thick, colour=WHITE, turn=(0., 0., 0.), rise=1.2, lean=(-.10, .03), torn=.55, serial=0.):
    """one plume from `at` along its own z for `high` metres: r0 radius at the mouth, spread per metre, thick: droplets per metre of sight at the mouth; lean: sideways way at the far end, share of the height; rise: metres a second (films)"""
    import mats; s = mats.N(name); s.co = s.n('TexCoord').outputs['Object']; x, y, z = s.xyz(s.co)[:3]; A = lambda n: s.n('Attribute', attribute_type='VIEW_LAYER', attribute_name=n).outputs['Fac']
    u = s.math('DIVIDE', s.big(z, 0.), high); bend = s.mul(s.math('POWER', s.big(u, .0001), 1.5), high); wind = s.mul(A('wind'), -1. / rise); r = s.add(r0, s.mul(s.big(z, 0.), spread)); wob = lambda k: s.mul(s.math('SUBTRACT', s.noise(1.3 / max(high, .3), 2, .5, co=vec(s, k, k * 2.3, s.math('SUBTRACT', z, s.mul(A('clock'), rise)))), .5), s.mul(u, high * .75))
    dx = s.math('SUBTRACT', x, s.add(s.add(s.mul(bend, lean[0]), s.mul(bend, wind)), wob(3.1 + serial))); dy = s.math('SUBTRACT', y, s.add(s.mul(bend, lean[1]), wob(9.7 + serial)))
    q = s.math('DIVIDE', s.math('SQRT', s.add(s.mul(dx, dx), s.mul(dy, dy))), r); run = s.math('SUBTRACT', s.mul(s.math('LOGARITHM', s.math('DIVIDE', r, r0), math.e), 1. / max(spread, .02)), s.math('DIVIDE', s.mul(A('clock'), rise), r))
    co = vec(s, s.add(s.math('DIVIDE', dx, r), serial * 7.), s.math('DIVIDE', dy, r), s.mul(run, .8)); n = s.noise(1.15, 6, .60, co=co, dist=.6)
    d = s.ramp(s.math('SUBTRACT', s.add(s.mul(s.inv(q), .62), s.mul(n, torn * 1.6)), torn * .8), .02, .55); thin = s.math('POWER', s.math('DIVIDE', r0, r), 1.55); d = s.mul(s.mul(s.mul(d, thin), s.ramp(z, 0., r0 * .8)), s.mul(s.ramp(u, .98, .35), thick))
    v = s.put(s.n('VolumePrincipled'), Color=colour, Density=d, Anisotropy=.35); s.t.links.new(v.outputs[0], s.out.inputs['Volume']); w = r0 + spread * high; a = abs(lean[0]) * high + w * 1.1 + high * .14; m = s.m; m.cycles.volume_step_rate = .22 if high > 1.5 else .45
    import bmesh; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); back = WIND[0] / rise * high
    for q_ in me.vertices: c = q_.co; q_.co = (c.x * (2 * a + back) - back / 2, c.y * 2 * a, (c.z + .5) * high)
    me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = at; o.rotation_euler = turn; o.visible_glossy = high > 1.5; return o


def vec(s, a, b, c): q = s.n('CombineXYZ'); s.put(q, _0=a, _1=b, _2=c); return q.outputs[0]
WIND = [0.]                                     # greatest speed in the film, metres a second: the boxes are made long enough for the leaning plume


class Breath:
    """What rises from the stack of an engine that waits: smoke of a thin fire and the pump's wet exhaust, in slow breaths of unequal strength. Each one rises by its warmth, slower and slower, is carried off by a light wind from ahead and thins out; between two of them the plume can break.
    A breath is a ball of droplets (cloud()); when they come and how strong they are is chance with a fixed seed: painted, not computed."""
    LIFE = 9.; EVERY = .42; WIND = .85
    def __init__(z, P, S, n=600):
        r = np.random.default_rng(37); b = spot(P, 'smokebox', 'stack casting'); z.top = np.array([(b[0][0] + b[1][0]) / 2, 0., b[1][2]]); z.at = np.arange(n) * z.EVERY + r.uniform(-.15, .15, n) - 40.; slow = np.interp(np.arange(n), np.arange(0, n + 4, 4), r.uniform(0, 1, len(np.arange(0, n + 4, 4)))); z.much = np.clip(slow * 1.7 - .30, .30, 1.1) * r.uniform(.5, 1.3, n); z.push = r.normal(0, 1, (n, 4)); z.grey = np.clip(r.normal(.45, .3, n), 0, 1); k = int(z.LIFE / z.EVERY) + 3; z.pool = [cloud(100 + q * 1.7) for q in range(k)]; z.own = {}
    def set(z, t, way, speed, gone=lambda tb: None):
        "t: second; way: metres she has gone; speed: metres a second. gone(tb): her way at an earlier second, for breaths left behind"
        live = [i for i in np.flatnonzero((z.at <= t) & (z.at > t - z.LIFE)) if z.much[i] > .04]; z.own = {i: o for i, o in z.own.items() if i in live}; free = [o for o in z.pool if o not in z.own.values()]
        for o in free: o.hide_render = True
        for i in live:
            if i not in z.own: z.own[i] = free.pop(); z.own[i]['seed'] = float(i % 53) * 1.37 + 60
            o = z.own[i]; a = t - z.at[i]; u, v, w, e = z.push[i]; x0 = gone(z.at[i]); x0 = way if x0 is None else x0; spread = a / (a + 1.5); r = .15 + .165 * a ** .86 * (1 + .16 * w); up = 1.25 * a ** .74 * (1 + .10 * e); o.hide_render = False
            o.location = (z.top[0] + x0 - z.WIND * (a - .9 * (1 - math.exp(-a / .9))) + u * .34 * spread * r ** .5, v * .30 * spread * r ** .5 + .06 * a, z.top[2] - .12 + up); o.scale = (r * 1.25, r, r * (.92 + .1 * w)); o.rotation_euler = (u * .5, v * .6, w); o['grey'] = float(z.grey[i]); o['dens'] = float(z.much[i] * 1.5 * (.17 / r) ** 1.75 * math.exp(-a / 5.) * min(1., .35 + a / .4) * min(1., (z.LIFE - a) / 2.) * 10.); o.update_tag()


def fastest(): return max(r[2] for r in json.load(open(HERE + '/motion.json'))['run']) * .44704


def standing(P, S, log=print, breath=True):
    "an engine under fire that waits: thin smoke and the pump's exhaust from the stack, in breaths (its pipe leads into the smokebox), one safety valve just lifting, cocks and pump glands not quite tight"
    S.cycles.volume_bounces = 3; S.cycles.volume_max_steps = 256; L = S.view_layers[0]; L['clock'] = 0.; L['wind'] = 0.; out = []; mid = lambda b: (b[0] + b[1]) / 2
    if breath: Breath(P, S).set(0., 0., 0.)
    b = spot(P, 'boiler', 'safety valve cap'); c = mid(b); out.append(body('feather at the safety valve', (b[0][0] + .06, b[0][1] + .07, b[1][2]), .020, .20, 1.5, 46., rise=2.0, serial=5., torn=1.0, lean=(-.55, .12)))
    for k in (-1, 1):
        a = spot(P, 'cylinders', 'cylinder cock nozzle', k)
        for e, x in ((0, a[0][0]), (1, a[1][0])): out.append(body('wisp at a cylinder cock', (x, (a[0][1] + a[1][1]) / 2, a[0][2] + .02), .012, .30, (.62, .42)[e], (55., 32.)[e], rise=.5, turn=(k * -.35, (.5, -.4)[e], 0), serial=7. + 2 * k + e, lean=(-.12, .02), torn=.62))
    log('plumes', [o.name for o in out]); return out


def beats(run, steam, fps):
    "the exhaust beats: (second, kilograms, sharpness 0-1) of every blow of steam through the nozzle"
    q = np.array([r[0] for r in steam]); out = []; i = 1
    while i < len(q) - 1:
        if q[i] >= q[i - 1] and q[i] > q[i + 1] and q[i] > .75:
            a = i
            while a > 0 and q[a - 1] < q[a]: a -= 1
            b = i
            while b < len(q) - 1 and q[b + 1] < q[b]: b += 1
            if q[a:b + 1].sum() > .1 * fps: out.append((a / fps, float(q[a:b + 1].sum() / fps), float(min(1, q[i] / 4)))); i = b
        i += 1
    return out


BALL = []


def cloud(serial):
    "one beat: a ball of droplets of radius 1 in its own coordinates; dens is set picture by picture. All share one material and one shape, so that a new beat costs the film nothing"
    if not BALL:
        import mats, bmesh; s = mats.N('exhaust beat'); s.co = s.n('TexCoord').outputs['Object']; A = lambda n: s.n('Attribute', attribute_type='OBJECT', attribute_name=n).outputs['Fac']; k = A('seed'); q = s._v('LENGTH', s.co, None, 'Value'); n = s.noise(1.7, 6, .58, co=s._v('ADD', s.co, vec(s, s.mul(k, 3.7), s.mul(k, 1.9), s.mul(k, 5.3))), dist=.5)
        d = s.mul(s.ramp(s.add(s.mul(s.inv(q), 1.), s.mul(s.math('SUBTRACT', n, .5), 2.0)), .10, .42), A('dens')); v = s.put(s.n('VolumePrincipled'), Color=s.mix(A('grey'), WHITE, HAZE), Density=d, Anisotropy=.35); s.t.links.new(v.outputs[0], s.out.inputs['Volume']); s.m.cycles.volume_step_rate = .5
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2.7); me = bpy.data.meshes.new('exhaust beat'); bm.to_mesh(me); bm.free(); me.materials.append(s.m); BALL.append(me)
    o = bpy.data.objects.new('exhaust beat', BALL[0]); bpy.context.scene.collection.objects.link(o); o['dens'] = 0.; o['grey'] = 0.; o['seed'] = float(serial); o.hide_render = True; return o


class Running:
    "the exhaust in beats, each cloud left behind where it was blown, and the standing plumes leaning in the wind of the engine's way. set(fr) before each picture"
    LIFE = 7.
    def __init__(z, P, S, D, t0, ride, log=print):
        z.S, z.D, z.t0, z.ride, z.fps = S, D, t0, ride, D['fps']; b = spot(P, 'smokebox', 'stack casting'); z.top = np.array([(b[0][0] + b[1][0]) / 2, 0., b[1][2]]); z.b = beats(D['run'], D['steam'], z.fps); z.breath = Breath(P, S); z.o = {(i, k): cloud(i + .37 * k) for i in range(len(z.b)) for k in (0, 1)}; log('exhaust beats', len(z.b), [round(t, 2) for t, _, _ in z.b][:12])
    def way(z, t): r = z.D['run']; return r[int(np.clip(round(t * z.fps), 0, len(r) - 1))]
    def set(z, fr):
        t = z.t0 + fr / z.fps; L = z.S.view_layers[0]; L['clock'] = t; L['wind'] = z.way(t)[2] * .44704; z.breath.set(t, z.way(t)[1] + z.ride, 0., lambda tb: z.way(max(0., tb))[1] + z.ride)
        for i, (tb, kg, hard) in enumerate(z.b):
            for part, lag in enumerate((0., .10)):          # the blow has a head and a tail
                a = t - tb - lag; o = z.o[i, part]
                if a <= 0 or a > z.LIFE: o.hide_render = True; continue
                o.hide_render = False; w = z.way(tb + lag); v = w[2] * .44704; up = (1.5 + 2.2 * hard) * (1 - math.exp(-a / .55)) * (1., .72)[part] + .42 * a; x = w[1] + z.ride + v * .5 * (1 - math.exp(-a / .5)) - .12 * a; r = .20 + .62 * a ** .62 * (.75 + .35 * hard)
                o.location = (z.top[0] + x, .05 * a, z.top[2] + up); o.scale = (r, r, r * (1. + .45 * math.exp(-a / .4))); o['dens'] = float(kg * 5.5 / r ** 2.6 * math.exp(-a / 2.6) * min(1., (z.LIFE - a) / 1.5)); o.update_tag()
