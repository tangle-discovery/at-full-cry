"""Where water, lime, oil and hands have been. Two maps of the engine seen square from each side (x along, z up, 4 mm a point), painted from causes found among the solids:
a washout plug or a joint that weeps leaves a run below it; a crank pin flings oil in its own plane. Material mats.py asks the map at its own place. How much each weeps is chosen by chance (fixed seed), from the look of photographs."""
import bpy, re, numpy as np
IN = .0254; X0, X1, Z0, Z1, H = -7., 6.6, .1, 4.7, .004; W, D = int((X1 - X0) / H), int((Z1 - Z0) / H)
# what weeps: solids by name -> (lime, rust or dirty water, oil), usual length in metres, how many of them have done so
WEEPS = [(r'^washout plug$', (1., .45, 0.), .75, .75), (r'^safety valve base|^safety valve body$', (.55, .5, 0.), .8, .9), (r'whistle (stand|base|elbow|valve)', (.6, .4, 0.), .7, .8), (r'^sand trap$|^sand box base flange$', (.22, .4, 0.), .5, .8), (r'pipe union nut$|^hand rail stanchion$|^handrail post socket$|pipe clip foot$', (.05, .55, 0.), .34, .45), (r'blower pipe union nut$', (.8, .4, 0.), .4, .7), (r'^(jacket|chest casing|cover casing) screw$', (.10, .55, .35), .16, .22), (r'cylinder cock (body|nozzle|flange)|^valve chest cover casing$|^front cover cap$', (.45, .5, .5), .30, 1.), (r'lubricator|oil pipe union', (0., .1, .9), .4, .7), (r'^air pump (head|cylinder|steam)', (.2, .3, .9), .4, .8)]


PINS = []                                       # crank pins, metres, where the solids stand


def pin_of(T, V):
    "the crank pin of the wheel piece V that stands at T (metres), in the piece's own coordinates"
    c = T[:3, :3] @ ((V.min(0) + V.max(0)) / 2) + T[:3, 3]; q = [p for p in PINS if p[1] * c[1] > 0 and np.hypot(p[0] - c[0], p[2] - 1.016) < .6]
    return (T[:3, :3].T @ (min(q, key=lambda p: np.hypot(p[0] - c[0], p[2] - c[2])) - T[:3, 3])).tolist() if q else [0., 0., 0.]


def paint(P, log=print):
    from mathutils import noise
    rng = np.random.default_rng(1737); M = np.zeros((2, D, W, 3), np.float32); Z = Z0 + (np.arange(D) + .5) * H; X = X0 + (np.arange(W) + .5) * H; count = {}

    def run(side, x, z, w, long, col):
        "a few threads of water that wander a little and thin out"
        n = 1 + rng.poisson(1.6)
        for k in range(n):
            L = long * rng.lognormal(-.25, .45) * (1. if k == 0 else .65); x0 = x + (0 if k == 0 else rng.uniform(-w, w)); wide = (.0045 + .006 * rng.random()) * (1.5 if k == 0 else 1.); a, b = np.searchsorted(Z, (z - L, z)); a = max(a, 0)
            if b - a < 3: continue
            t = (z - Z[a:b]) / L; path = x0 + np.cumsum(rng.normal(0, .0011, b - a))[::-1]; broad = wide * (1.6 - .8 * t); force = np.clip(1 - t, 0, 1) ** .8 * np.clip(.62 + .38 * np.sin(np.cumsum(rng.normal(0, .12, b - a))), 0, 1) * rng.uniform(.55, 1.)
            i0 = max(int((path.min() - .06 - X0) / H), 0); i1 = min(int((path.max() + .06 - X0) / H), W)
            if i1 - i0 < 2: continue
            g = np.exp(-((X[None, i0:i1] - path[:, None]) / broad[:, None]) ** 2) * force[:, None]
            for c in range(3): M[side, a:b, i0:i1, c] = np.maximum(M[side, a:b, i0:i1, c], g * col[c])
    for p in P:
        if p['sub'] not in ('boiler', 'firebox', 'mountings', 'smokebox', 'brakes', 'cylinders'): continue
        for e, col, long, share in WEEPS:
            if not re.search(e, p['name']): continue
            lo, hi = p['V'].min(0), p['V'].max(0)
            for T in p['T']:
                c = (T[:3, :3] @ ((lo + hi) / 2) + T[:3, 3]) * IN; h = np.abs(T[:3, :3]) @ ((hi - lo) / 2) * IN
                for side in ([0] if c[1] < -.1 else [1] if c[1] > .1 else [0, 1]):
                    if rng.random() < share: run(side, c[0], c[2] - h[2] * .6, min(h[0], .12), long, col); count[e[:18]] = count.get(e[:18], 0) + 1
            break
    # oil from the big ends and the side rod pins: drops flung outward in the plane of the rods, long in the way they flew
    pins = [(p['name'], (T[:3, :3] @ ((p['V'].min(0) + p['V'].max(0)) / 2) + T[:3, 3]) * IN) for p in P if p['sub'] == 'drivers' and p['name'] in ('main crank pin', 'side rod crank pin') for T in p['T']]; oil = np.zeros((D, W), np.float32)
    PINS[:] = [c for _, c in pins]
    for name, c in pins:
        cx = round(c[0] / 2.1) * 2.1; n = 2600 if 'main' in name else 900
        for _ in range(n):
            a = rng.uniform(0, 2 * np.pi); r = rng.uniform(.33, .45) + rng.exponential(.33); x, z = cx + r * np.cos(a), 1.016 + r * np.sin(a); s = rng.uniform(.0018, .0052); L = s * rng.uniform(1., 5.); da = a + np.pi / 2; i, k = int((x - X0) / H), int((z - Z0) / H); q = 6
            if not (q < i < W - q and q < k < D - q): continue
            dx, dz = X[i - q:i + q] - x, Z[k - q:k + q] - z; u = dx[None] * np.cos(da) + dz[:, None] * np.sin(da); v = -dx[None] * np.sin(da) + dz[:, None] * np.cos(da); oil[k - q:k + q, i - q:i + q] = np.maximum(oil[k - q:k + q, i - q:i + q], np.exp(-(u / L) ** 2 - (v / s) ** 2) * rng.uniform(.5, 1.))
    for side in (0, 1): M[side, ..., 2] = np.maximum(M[side, ..., 2], oil)
    for side, n in enumerate(('right', 'left')):
        im = bpy.data.images.get('wear ' + n) or bpy.data.images.new('wear ' + n, W, D, alpha=False, float_buffer=True, is_data=True); a = np.ones((D, W, 4), np.float32); a[..., :3] = M[side]; im.pixels.foreach_set(a.ravel()); im.update(); im.pack()
    log('wear: runs from', count, 'oil from', len(pins), 'pins')


def ask(s, up):
    "sockets lime, water, oil for a material, at its own place on the engine; nothing on faces that look up or down"
    x, y, z = s.xyz(s.p)[:3]; q = s.n('CombineXYZ'); s.put(q, _0=s.mul(s.math('SUBTRACT', x, X0), 1 / (X1 - X0)), _1=s.mul(s.math('SUBTRACT', z, Z0), 1 / (Z1 - Z0))); c = []
    for n in ('right', 'left'):
        im = bpy.data.images.get('wear ' + n) or bpy.data.images.new('wear ' + n, W, D, alpha=False, float_buffer=True, is_data=True); t = s.n('TexImage', extension='CLIP'); t.image = im; s.put(t, Vector=q.outputs[0]); c.append(t.outputs[0])
    m = s.mix(s.math('GREATER_THAN', y, 0.), c[0], c[1]); sp = s.put(s.n('SeparateColor'), _0=m); side = s.ramp(s.math('ABSOLUTE', up), .985, .90); return s.mul(sp.outputs[0], side), s.mul(sp.outputs[1], side), sp.outputs[2]
