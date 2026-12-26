"""One picture of the K4s, from the solids to a 16 bit file.   blender -b --factory-startup -P renders/shot.py -- SHOT [--w 3840] [--spp 512] [--out renders/out] [--crop x0,x1,y0,y1] [--key value ...]
The shots are in shots.py. Beside every picture stands NAME.json: which machine it shows (number of pieces, fingerprint), camera, samples, time.
Normally run by renders/make.py, which sends it to the cards and finishes the picture."""
import bpy, json, math, os, sys, time, numpy as np
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); T0 = time.time()
argv = sys.argv[sys.argv.index('--') + 1:]; NAMES = argv[0].split(','); A = {k.lstrip('-'): v for k, v in zip(argv[1::2], argv[2::2])}
def arg(k, d): return type(d)(A[k]) if k in A else d
def log(*a): print('##', round(time.time() - T0, 1), *a, flush=True)
import engine, land, mats, shots
SCENE = [{k: shots.SHOTS[n].get(k) for k in ('place', 'folder', 'closed', 'cut', 'before', 'layout', 'only')} for n in NAMES]; assert all(q == SCENE[0] for q in SCENE), 'shots of different scenes need a job each'
LAYER = arg('layer', ''); assert LAYER in ('', 'engine', 'steam'); OUT = arg('out', HERE + '/out'); os.makedirs(OUT, exist_ok=True); W = arg('w', 1920); SPP = arg('spp', 256)
S0 = dict(shots.SHOTS[NAMES[0]], name=NAMES[0]); [S0.update({k: v if k == 'sky' else eval(v)}) for k, v in A.items() if k in ('eye', 'aim', 'mm', 'asp', 'stop', 'ev', 'focus', 'sky', 'turn', 'sun', 'az', 'el')]
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; R = S.render; C = S.cycles; R.engine = 'CYCLES'
place = S0.get('place', 'line'); mats.N.LIFT = 4. if place == 'plain' else 0.; mats.N.RIDE = ('film' in S0 or 'frames' in A) and not S0.get('film', {}).get('order'); M = mats.make(new=place == 'floor'); mats.N.TELL = mats.N.RIDE; mats.N.RIDE = False
if place == 'line': land.sky(S0.get('sky', 'kloofendal_overcast'), S0.get('turn', 0.), S0.get('light', 1.)); log('sky, haze', [round(v, 2) for v in land.HAZE[0]]); arg('land', 1) and LAYER != 'steam' and land.build(near=arg('near', 1.)); log('land')
elif place == 'floor': import floor; floor.build(S0); log('erecting floor')
elif place == 'plain': import floor; floor.plain()
# --engine 0: only the place, to judge land and light
P = engine.pieces(HERE + '/../' + S0['folder'] if 'folder' in S0 else None) if arg('engine', 1) else []; SET = engine.digest(P); log('set', SET); WHOLE = engine.digest(engine.pieces()) if 'folder' in S0 else None
import wear; P and place == 'line' and wear.paint(P, log); L = engine.load(P, mats, M, closed=S0.get('closed', True), keep=shots.keep(S0, P), place=shots.where(S0, P), cut=S0.get('cut', False), log=log); S0['steam'] = arg('steam', 1) and S0.get('steam') and LAYER != 'engine'; S0['layer'] = LAYER; shots.extra(S0, S, M, L, P, log); log('machine')
if S0.get('sun'):
    az, el = math.radians(S0.get('az', -60.)), math.radians(S0.get('el', 20.)); l = bpy.data.lights.new('sun', 'SUN'); l.energy = S0['sun']; l.angle = math.radians(S0.get('soft', 6.)); l.color = (1., .87, .70); o = bpy.data.objects.new('sun', l); S.collection.objects.link(o); o.rotation_euler = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el))).to_track_quat('Z', 'Y').to_euler()
cd = bpy.data.cameras.new('lens'); cam = bpy.data.objects.new('lens', cd); S.collection.objects.link(cam); S.camera = cam; cd.sensor_width = 36; cd.sensor_fit = 'HORIZONTAL'; cd.clip_start = .03; cd.clip_end = 9000; cd.dof.use_dof = True; cd.dof.aperture_blades = 9
C.samples = SPP; C.use_adaptive_sampling = True; C.adaptive_threshold = arg('noise', .012); C.adaptive_min_samples = 32; C.use_denoising = bool(arg('denoise', 1)); C.denoiser = 'OPENIMAGEDENOISE'; C.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; C.denoising_prefilter = 'ACCURATE'; C.max_bounces = 7; C.diffuse_bounces = 3; C.glossy_bounces = 4; C.transmission_bounces = 6; C.transparent_max_bounces = 12; C.volume_bounces = 1; C.caustics_reflective = C.caustics_refractive = False; C.sample_clamp_indirect = 6; C.blur_glossy = .4; R.use_persistent_data = True; C.pixel_filter_type = 'BLACKMAN_HARRIS'; C.filter_width = 1.35
S.view_settings.view_transform = 'AgX'; S.view_settings.look = arg('look', 'AgX - Medium High Contrast'); q = R.image_settings; q.file_format = 'PNG'; q.color_mode = 'RGB'; q.color_depth = '16'; R.film_transparent = False; R.use_stamp = False; [setattr(R, a, False) for a in dir(R) if a.startswith('use_stamp_')]      # nothing of this computer in the files
if 'crop' in A: R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = map(float, A['crop'].split(','))
def aim(s):
    eye, to = Vector(s['eye']), Vector(s['aim']); cam.location = eye; cam.rotation_euler = ((to - eye).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(math.radians(s.get('roll', 0.)), 3, 'Z')).to_euler(); cd.lens = s['mm']; cd.dof.focus_distance = s.get('focus') or (to - eye).length; cd.dof.aperture_fstop = s.get('stop', 8.); cd.shift_y = s.get('shift', 0.); S.view_layers[0]['fade'] = W / 900 * s['mm'] / 40; R.resolution_x = W; R.resolution_y = round(W / s.get('asp', 16 / 9)) // 2 * 2; S.view_settings.exposure = arg('ev', float(s.get('ev', 0.)))
import farm_gpu; farm_gpu.on() if arg('gpu', 1) else None
if arg('pano', 0):          # all round from one place, for the page: the far scene behind the live engine. Use with --engine 0; middle of the picture looks along +x
    aim(S0); cam.rotation_euler = (math.radians(90), 0, math.radians(-90)); cd.type = 'PANO'; cd.panorama_type = 'EQUIRECTANGULAR'; cd.dof.use_dof = False; R.resolution_y = W // 2
    R.filepath = f'{OUT}/pano.png'; t = time.time(); bpy.ops.render.render(write_still=True); t = time.time() - t
    json.dump(dict(shot='pano', commit=engine.commit(), machine=SET, camera=dict(eye=S0['eye']), width=W, height=W // 2, samples=SPP, seconds=round(t, 1), sun=[S0.get(k) for k in ('sun', 'az', 'el')]), open(f'{OUT}/pano.json', 'w'), indent=1); log('rendered pano', round(t, 1), 's'); sys.exit()
if 'frames' in A or 'film' in S0: import film; film.run(S0, S, L, A, aim, OUT, log, SET, SPP, P); sys.exit()
for n in NAMES:
    s = dict(shots.SHOTS[n]); s.update({k: S0[k] for k in A if k in S0 and n == NAMES[0]}); aim(s); name = arg('name', n); R.filepath = f'{OUT}/{name}.png'; t = time.time(); bpy.ops.render.render(write_still=True); t = time.time() - t
    json.dump(dict(shot=n, commit=engine.commit(), machine=SET, cut_from=WHOLE, painted=S0.get('painted'), water=S0.get('water') if isinstance(S0.get('water'), dict) else None, pieces_in_scene=len(L), camera={k: v for k, v in s.items() if isinstance(v, (int, float, str, tuple, list))}, curve=s.get('curve', .62), fill=s.get('fill', 0.), width=R.resolution_x, height=R.resolution_y, samples=SPP, seconds=round(t, 1)), open(f'{OUT}/{name}.json', 'w'), indent=1); log('rendered', name, round(t, 1), 's')
