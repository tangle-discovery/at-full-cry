"""The engine moves: one job draws a run of pictures from one scene. Called by shot.py for a shot with film=..., or for --frames A,B[,STEP].
Where she is and how every wheel, rod and valve stands comes from motion.json (renders/motion.mjs: steam, wheels and linkage computed). The solids stand at crank angle `photo`; each moving piece is turned and moved from there."""
import bpy, json, math, os, time, numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); IN = .0254
ROLL = dict(wheels_trk1=36., wheels_trk2=36., wheels_trl=50., wheels_tnd1=36., wheels_tnd2=36., wheels_tnd3=36., wheels_tnd4=36.)      # treads, inches; the drivers turn with the crank


def at(x, z, a): return Matrix.Translation((x * IN, 0, z * IN)) @ Matrix.Rotation(-a, 4, 'Y')


def quick():
    "glowing coal inside the closed engine lights nothing that is seen; asking every glowing triangle for light took half the time of a picture"
    for m in bpy.data.materials:
        if 'window' not in m.name: m.cycles.emission_sampling = 'NONE'


def thin_out(views, log, wide=1.12, close=1.2, width=1920, least=0.):
    """stones, tufts and leaves that no picture of this run can see are left out: walking through them all took two thirds of the time of a picture. views: (eye, aim, lens). Trees stay, for the light.
    least: what never gets as wide as this many points of a picture `width` wide goes too"""
    had = kept = 0; kinds = {}
    for o in [o for o in bpy.data.objects if o.instance_type == 'FACES' and o.children and o.children[0].data.name.split('.')[0] in ('stone', 'tuft', 'leaf', 'weed')]:
        me = o.data; n = len(me.polygons); V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3, 3); c = V.mean(1).astype(float); r = np.linalg.norm(V - V.mean(1)[:, None], axis=2).max(1) * 2.5; ok = np.zeros(n, bool); assert len(V) == n
        for eye, to, mm in views:
            f = to - eye; f = f / np.linalg.norm(f); a = np.cross(f, (0, 0, 1.)); a /= np.linalg.norm(a); b = np.cross(a, f); d = c - eye; z = d @ f; w = 18. / mm * wide; ok |= (z > -r) & (r * 2 * width * mm / 36 > least * np.maximum(z, .1)) & (abs(d @ a) < z * w + r * 1.5) & (abs(d @ b) < z * w * 9 / 16 + r * 1.5) | (np.linalg.norm(d, axis=1) < close)
        had += n; kept += int(ok.sum()); q = kinds.setdefault(o.children[0].data.name.split('.')[0], [0, 0]); q[0] += int(ok.sum()); q[1] += n
        if ok.all(): continue
        if not ok.any(): bpy.data.objects.remove(o.children[0]); bpy.data.objects.remove(o); continue
        k = int(ok.sum()); q = bpy.data.meshes.new('scatter'); q.vertices.add(3 * k); q.vertices.foreach_set('co', V[ok].ravel()); q.loops.add(3 * k); q.loops.foreach_set('vertex_index', np.arange(3 * k, dtype=np.int32)); q.polygons.add(k); q.polygons.foreach_set('loop_start', np.arange(0, 3 * k, 3, dtype=np.int32)); q.update(calc_edges=True); o.data = q
    log('stones, tufts and leaves kept', kept, 'of', had, kinds)


def smooth(a, b, t): t = max(0., min(1., (t - a) / (b - a))); return t * t * t * (t * (6 * t - 15) + 10)


def put_together(s, S, L, A, aim, OUT, log, SET, SPP):
    """She is put together in the order of dense/order.json. A piece with a proven way comes along the last of that way; a piece without one is simply there when its turn comes, so that no way is shown which nobody has proven."""
    import sequence; f = s['film']; fps = f.get('fps', 60); first, last, step = (list(map(int, A['frames'].split(','))) + [1])[:3]; far = f.get('far', .9); R = S.render
    size = {i: float(np.prod(np.ptp(p['V'], axis=0) * IN + .01)) for _, p, i in L}; when, steps = sequence.timetable(f['seconds'] - f.get('hold', 5.), size, size); stay = [o for o in bpy.data.objects if o.data and o.data.name.startswith('timber') and abs(o.location.y) < 2.]; done = next((t for t, i, _ in steps if i == f['wheels']), 1e9)
    jacks = [(o, done, next((t for t, i, _ in steps if i == ('er_wheel.engine_truck' if o.name.startswith('jack front') else 'er_wheel.trailer')), 1e9)) for o in bpy.data.objects if o.name.startswith('jack ')]
    items = [(o, o.matrix_world.copy(), *when.get(i, (1e9, 1e9, None))) for o, p, i in L]; shown = {}; never = sum(a > 1e8 for _, _, a, _, _ in items); proven = sum(w is not None for _, _, a, _, w in items if a < 1e8); log('pieces', len(items), 'by a proven way', proven, 'not in the order', never)
    S.cycles.use_light_tree = False; quick(); R.use_persistent_data = True; R.use_motion_blur = False; R.fps = fps; keys = f['keys']; aim(dict(s, eye=keys[0][1], aim=keys[0][2], mm=keys[0][3])); R.resolution_percentage = 100
    for fr in range(first, last + 1, step):
        t = fr / fps
        for o, m, a, b, w in items:
            st = 2 if t >= b else 1 if t >= a else 0; old = shown.get(o)
            if old is None or (old > 0) != (st > 0): o.hide_render = st == 0
            if st == 1 and w is not None: o.matrix_world = Matrix.Translation(Vector(w) * -far * (1 - smooth(a, b, t))) @ m
            elif st == 2 and old != 2: o.matrix_world = m
            shown[o] = st
        for o in stay: o.hide_render = t > done
        for o, a, b in jacks: o.hide_render = not a - 1. < t < b + .4
        a = keys[0]; eye, to, mm = a[1:]
        for b in keys[1:]:
            if t >= a[0]: u = smooth(a[0], b[0], t); eye, to, mm = tuple(np.array(a[1]) * (1 - u) + np.array(b[1]) * u), tuple(np.array(a[2]) * (1 - u) + np.array(b[2]) * u), a[3] * (1 - u) + b[3] * u
            a = b
        aim(dict(s, eye=eye, aim=to, mm=mm)); R.filepath = f'{OUT}/{fr:05d}.png'; t = time.time(); bpy.ops.render.render(write_still=True); log('picture', fr, round(time.time() - t, 1), 's')
    json.dump(dict(commit=__import__('engine').commit(), film='put together', machine=SET, shop_tools=s.get('shop_tools'), order=dict(proof=sequence.PROOF.get('why'), steps=len(steps), pieces=len(items), by_a_proven_way=proven, not_in_the_order=never), times=steps, frames=[first, last, step], fps=fps, samples=SPP, curve=s.get('curve', .62), fill=s.get('fill', 0.)), open(f'{OUT}/film-{first:05d}.json', 'w'), indent=1)


SMALL = .30


def seen_file(s): return f"{HERE}/seen-{s.get('name', 'film')}.json"


def scout(s, S, L, first, last, step, out, log):
    """which pieces the lens ever meets on this film: every piece gives its own number instead of light. Glass is taken away, so what stands behind it counts.
    Run once for each film (--scout 1, a picture every so often); renders/seen-SHOT.json then lets the film leave out small pieces that are in no picture, thousands of rivets, stays and nuts inside. They cost as much time as those one sees"""
    R = S.render; m = bpy.data.materials.new('number'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); q = t.nodes.new('ShaderNodeObjectInfo'); e = t.nodes.new('ShaderNodeEmission'); u = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(q.outputs['Object Index'], e.inputs['Strength']); t.links.new(e.outputs[0], u.inputs[0]); S.view_layers[0].material_override = m; count = np.zeros(len(L) + 2, np.int64)
    for k, (o, p, i) in enumerate(L): o.pass_index = k + 1; o.hide_render = o.hide_render or p['mat'] == 'glass'
    for a in ('use_denoising', 'use_adaptive_sampling'): setattr(S.cycles, a, False)
    S.cycles.samples = 1; S.cycles.max_bounces = 0; S.cycles.pixel_filter_type = 'BOX'; S.cycles.filter_width = .01; S.cycles.sample_clamp_direct = 0; S.camera.data.dof.use_dof = False; R.use_motion_blur = False; q = R.image_settings; q.file_format = 'OPEN_EXR'; q.color_mode = 'RGB'; q.color_depth = '32'
    for fr in range(first, last + 1, step):
        S.frame_set(fr); R.filepath = f'{out}/number.exr'; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(R.filepath); a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); a = np.rint(a[::4]); a = a[(a > 0) & (a <= len(L))].astype(int); count += np.bincount(a, minlength=len(count)); log('scouted', fr, 'pieces met so far', int((count > 0).sum()))
    json.dump(dict(pictures=len(range(first, last + 1, step)), met=sorted(L[k - 1][2] for k in np.flatnonzero(count)), of=len(L), known=sorted(i for _, _, i in L)), open(f"{out}/seen-{s.get('name', 'film')}.json", 'w')); os.remove(R.filepath)


def leave_out(s, L, log):
    "small pieces that the scout never met go; a piece it did not know stays"
    if not os.path.exists(seen_file(s)): return L
    d = json.load(open(seen_file(s))); met, known = set(d['met']), set(d['known']); keep, go = [], []
    for q in L: (go if q[2] in known and q[2] not in met and max(q[0].dimensions) < SMALL else keep).append(q)
    bpy.data.batch_remove([q[0] for q in go]); log('left out: small pieces in no picture', len(go), 'of', len(L)); s['left_out'] = len(go); return keep


def lay(S, below, above, out):
    "steam over engine, in light and not in developed colour; then the scene's own development (exposure, AgX) and a 16 bit file"
    def read(f): im = bpy.data.images.load(f); w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h, w, 4)
    a, b = read(below), read(above); H, W = a.shape[:2]; h, w = b.shape[:2]
    y = np.clip((np.arange(H) + .5) * h / H - .5, 0, h - 1); x = np.clip((np.arange(W) + .5) * w / W - .5, 0, w - 1); j, i = y.astype(int), x.astype(int); j1, i1 = np.minimum(j + 1, h - 1), np.minimum(i + 1, w - 1); v, u = (y - j)[:, None, None].astype(np.float32), (x - i)[None, :, None].astype(np.float32)
    r = b[j] * (1 - v) + b[j1] * v; r = r[:, i] * (1 - u) + r[:, i1] * u; a[..., :3] = a[..., :3] * (1 - np.clip(r[..., 3:], 0, 1)) + r[..., :3]; a[..., 3] = 1
    im = bpy.data.images.get('laid') or bpy.data.images.new('laid', W, H, float_buffer=True); im.pixels.foreach_set(a.ravel()); im.update(); q = S.render.image_settings; old = q.file_format, q.color_mode, q.color_depth; q.file_format = 'PNG'; q.color_mode = 'RGB'; q.color_depth = '16'; im.save_render(out, scene=S); q.file_format, q.color_mode, q.color_depth = old


def run(s, S, L, A, aim, OUT, log, SET, SPP, P=()):
    if s['film'].get('order'): return put_together(s, S, L, A, aim, OUT, log, SET, SPP)
    D = json.load(open(HERE + '/' + s['film'].get('data', 'motion.json'))); POSE = json.load(open(HERE + '/../dense/pose.json')); turn = D['turn']; n = len(turn); photo = D['photo']; f = s['film']; first, last, step = (list(map(int, A['frames'].split(','))) + [1])[:3]
    if not A.get('scout'): L = leave_out(s, L, log)
    move = bpy.data.objects.new('engine moves', None); S.collection.objects.link(move); rods = {}
    for k in turn[0]:
        if isinstance(turn[0][k], list) and k in POSE and k not in ('reverse_shaft', 'reach_rod'):
            v = np.array([t[k] for t in turn], float); v = np.r_[v, v[:1]]; v[:, 2] = np.unwrap(v[:, 2]); rods[k] = v
    halves = []         # the valve film: the same turn with two settings of the gear (valves.py)
    for h in D.get('halves', ()): halves.append({k: (lambda v: np.c_[v[:, :2], np.unwrap(v[:, 2])])(np.array([t[k] for t in h['turn']] + [h['turn'][0][k]], float)) for k in rods})
    def pose(k, th, h=0):
        if k in ROLL or k.startswith('wheels_drv'): r = POSE[k]['photo']; return r[0], r[2], r[3] - (th - photo) * (80. / ROLL[k] if k in ROLL else 1.)
        u = (th / 2 / math.pi % 1.) * n; i = int(u) % n; R_ = halves[h][k] if halves else rods[k]; q = R_[i] * (1 - u + int(u)) + R_[i + 1] * (u - int(u)); return tuple(q)
    for o in bpy.data.objects: o.cycles.use_deform_motion = False      # nothing bends: without this every shape is built anew for every picture
    S.cycles.use_light_tree = False; quick(); nodes = {}; still = set(); count = 0
    for o, p, _ in L:
        k = p.get('node'); m = o.matrix_world.copy(); k = k if k in rods or k in ROLL or str(k).startswith('wheels_drv') else None
        if p.get('node') and k is None: still.add(p['node'])
        if k is None: o.parent = move; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = m; continue
        if k not in nodes: e = bpy.data.objects.new('node ' + k, None); S.collection.objects.link(e); e.parent = move; r_ = POSE[k]['photo']; nodes[k] = (e, at(*((r_[0], r_[2], r_[3]) if halves else pose(k, photo))).inverted())
        e, inv = nodes[k]; o.parent = e; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = inv @ m; count += 1
    log('moving pieces', count, 'on', len(nodes), 'nodes; standing nodes:', sorted(still)); R = S.render; R.use_persistent_data = True; R.use_motion_blur = bool(A.get('blur', 1) not in ('0', 0)); R.motion_blur_shutter = .45; S.cycles.motion_blur_position = 'START'; R.fps = D['fps']; lens = S.camera; back = f.get('back', 0.); t0 = f.get('from', 0.)
    def state(i): r = D['run'][max(0, min(len(D['run']) - 1, i + int(t0 * D['fps'])))]; return r[0], r[1]
    def half(i): r = D['run'][max(0, min(len(D['run']) - 1, i))]; return r[4] if halves else 0
    for o in s.get('_plumes', ()): o.parent = move
    beat = None
    if f.get('beats') and s.get('steam'): import vapour; beat = vapour.Running(P, S, D, t0, -back, log)
    def soft(a, b, t): t = max(0., min(1., (t - a) / (b - a))); return t * t * t * (t * (6 * t - 15) + 10)
    keys = f['keys']; T = lambda i: i / D['fps']
    def look(t):
        a = keys[0]
        for b in keys[1:]:
            if t <= b[0]: u = soft(a[0], b[0], t); return [tuple(np.array(a[j]) * (1 - u) + np.array(b[j]) * u) for j in (1, 2)] + [a[3] * (1 - u) + b[3] * u]
            a = b
        return list(a[1:])
    def key(fr):
        th, way = state(fr); move.location = (way - back, 0, 0); move.keyframe_insert('location', frame=fr)
        for k, (e, _) in nodes.items(): e.rotation_mode = 'XYZ'; x, z, a = pose(k, th, half(fr)); e.location = (x * IN, 0, z * IN); e.rotation_euler = (0, -a, 0); e.keyframe_insert('location', frame=fr); e.keyframe_insert('rotation_euler', frame=fr)
        eye, to, mm = look(T(fr)); ride = way - back; eye, to = Vector(eye) + Vector((0 if f.get('stands') else ride, 0, 0)), Vector(to) + Vector((ride, 0, 0)); lens.location = eye; q = (to - eye).to_track_quat('-Z', 'Y'); lens.rotation_mode = 'QUATERNION'; lens.rotation_quaternion = q; lens.data.lens = mm; lens.data.dof.focus_distance = (to - eye).length
        for c, i in (('location', 0), ('rotation_quaternion', 0)): lens.keyframe_insert(c, frame=fr)
        lens.data.keyframe_insert('lens', frame=fr); lens.data.dof.keyframe_insert('focus_distance', frame=fr)
    aim(dict(s, eye=keys[0][1], aim=keys[0][2], mm=keys[0][3])); R.resolution_percentage = 100
    views = []
    for fr in sorted({*range(first, last + 1, 6), last}): e_, t_, mm = look(T(fr)); w_ = np.array((state(fr)[1] - back, 0, 0)); views.append((np.array(e_) + w_ * (not f.get('stands')), np.array(t_) + w_, mm))
    thin_out(views, log, width=R.resolution_x, least=float(A.get('least', 3.)))
    for fr in range(first - 1, last + 2): key(fr)
    # turns are read between neighbouring pictures: straight lines, and no jump where an angle passes half a turn
    for a in bpy.data.actions:
        for c in a.fcurves:
            v = [k.co[1] for k in c.keyframe_points]
            if 'rotation_euler' in c.data_path: v = np.unwrap(v)
            if 'rotation_quaternion' in c.data_path: pass
            for k, y in zip(c.keyframe_points, v): k.co[1] = y; k.interpolation = 'LINEAR'
            c.update()
    if A.get('scout'): return scout(s, S, L, first, last, step, OUT, log)
    # two layers: the steam alone at half the size, the engine a hole in it, written as light; then the engine without steam, and the steam laid over it before the picture is developed
    layer = s.get('layer', ''); q = R.image_settings; steam = os.path.join(OUT, 'steam'); size = R.resolution_x, R.resolution_y
    if layer == 'steam': R.film_transparent = True; q.file_format = 'OPEN_EXR'; q.color_mode = 'RGBA'; q.color_depth = '16'; q.exr_codec = 'ZIP'; os.makedirs(steam, exist_ok=True)
    if layer == 'steam':
        for o, _, _ in L: o.is_holdout = True
    if layer == 'engine': q.file_format = 'OPEN_EXR'; q.color_mode = 'RGB'; q.color_depth = '16'; q.exr_codec = 'ZIP'; S.cycles.volume_bounces = 0
    for fr in range(first, last + 1, step):
        if layer:
            S.frame_set(fr); beat and beat.set(fr); S.view_layers[0].update(); R.filepath = f'{steam}/{fr:05d}.exr' if layer == 'steam' else f'{OUT}/~{fr:05d}.exr'; t = time.time(); bpy.ops.render.render(write_still=True); t1 = time.time() - t
            if layer == 'engine': lay(S, R.filepath, f'{steam}/{fr:05d}.exr', f'{OUT}/{fr:05d}.png'); os.remove(R.filepath)
            log('layer', layer, 'picture', fr, round(t1, 1), 's, all', round(time.time() - t, 1), 's'); continue
        S.frame_set(fr); beat and beat.set(fr); S.view_layers[0].update(); R.filepath = f'{OUT}/{fr:05d}.png'; t = time.time(); bpy.ops.render.render(write_still=True); log('picture', fr, round(time.time() - t, 1), 's')
    if layer == 'steam': return
    if layer: s['painted'] = __import__('vapour').NOTE; beat = True
    json.dump(dict(commit=__import__('engine').commit(), film=f, machine=SET, valves=[{k: h[k] for k in ('name', 'lead_in', 'faults')} for h in D.get('halves', ())] or None, seconds=len(D['run']) / D['fps'], left_out=(f"{s['left_out']} small pieces that are in no picture of this film" if s.get('left_out') else None), layers='steam drawn by itself at half size and laid over' if layer else None, painted=(s.get('painted') + ('. The exhaust beats at the times of motion.json, where the steam is computed' if beat else '')) if s.get('painted') else None, frames=[first, last, step], fps=D['fps'], cutoff=D['cutoff'], tons_behind=D['tons'], samples=SPP, curve=s.get('curve', .62), fill=s.get('fill', 0.)), open(f'{OUT}/film-{first:05d}.json', 'w'), indent=1)
