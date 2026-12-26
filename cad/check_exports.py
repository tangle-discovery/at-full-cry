#!/usr/bin/env python
"""Read every exported file back and compare where it stands with the model the page loads (page/assets/k4s.glb, unpacked with the page's own decoder).
   python check_exports.py          writes exports_check.json; exit 1 if anything is out of place, missing or left over.   About two minutes.
   A valid solid in the wrong place passes every validity test: that happened here once, and this comparison is what found it.
   assembly   box of every node in the world, and its volume against volumes.json
   parts      box of every part file, put on its pivot, and its number of bodies
   DXF        extent of the outline against the same surface        prints    size at 1/8 scale against the same surface, closed, one body
   Boxes only: a hole in the wrong place inside a right outline would not show."""
import sys, os, re, gzip, json, struct, tempfile, shutil, time, math, subprocess, glob, warnings; warnings.filterwarnings('ignore')
import numpy as np
from build123d import import_step, Location
HERE = os.path.dirname(os.path.abspath(__file__)); t0 = time.time(); TOL = 8.0          # mm: the page's meshes are coarse on purpose
def glb(path):
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); return J, d[28 + n:]
def acc(J, B, i):
    a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; ty = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}[a['componentType']]; k = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}[a['type']]
    st = v.get('byteStride') or np.dtype(ty).itemsize * k; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); A = np.stack([np.frombuffer(B, ty, a['count'] * 1, 0) if False else np.ndarray((a['count'],), ty, B, o + j * np.dtype(ty).itemsize, (st,)) for j in range(k)], 1).astype(float)
    return A / {5120: 127, 5121: 255, 5122: 32767, 5123: 65535}.get(a['componentType'], 1) if a.get('normalized') else A
def trs(t=(0, 0, 0), q=(0, 0, 0, 1), s=(1, 1, 1)):
    x, y, z, w = np.array(q) / np.linalg.norm(q); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4); M[:3, :3] = R * np.array(s); M[:3, 3] = t; return M
def boxes(J, B):
    """{node: box}, {node_surface: box} in the world and in the node's own frame; millimetres, CAD axes (x forward, y left, z up). Instanced bodies count in full in the world box."""
    W, L, S = {}, {}, {}; tops = set(J['scenes'][J.get('scene', 0)]['nodes'])
    def put(D, k, V):
        V = np.c_[V[:, 0], -V[:, 2], V[:, 1]] * 1000; g = D.setdefault(k, [V.min(0), V.max(0)]); g[0] = np.minimum(g[0], V.min(0)); g[1] = np.maximum(g[1], V.max(0))
    def walk(i, M, K, own):
        n = J['nodes'][i]; m = trs(n.get('translation', (0, 0, 0)), n.get('rotation', (0, 0, 0, 1)), n.get('scale', (1, 1, 1))); M = M @ m
        if i in tops: own = n['name']; K = np.eye(4)
        else: K = K @ m
        if 'mesh' in n:
            V = np.concatenate([acc(J, B, p['attributes']['POSITION']) for p in J['meshes'][n['mesh']]['primitives']]); I = n.get('extensions', {}).get('EXT_mesh_gpu_instancing', {}).get('attributes'); P = [np.eye(4)]
            if I:
                T = acc(J, B, I['TRANSLATION']); Q = acc(J, B, I['ROTATION']) if 'ROTATION' in I else [(0, 0, 0, 1)] * len(T); P = [trs(*a) for a in zip(T, Q)]
            sf = n['name'][:-2] if n['name'].endswith('_m') else n['name']; sf = re.sub(r'(?<=[a-z])\d+$', '', sf) if I else sf          # the page numbers the second and later sets of one surface
            for p in P:
                U = V @ p[:3, :3].T + p[:3, 3]; put(W, own, U @ M[:3, :3].T + M[:3, 3]); put(S, sf, U @ M[:3, :3].T + M[:3, 3]); put(L, sf, U @ K[:3, :3].T + K[:3, 3])
        for c in n.get('children', []): walk(c, M, K, own)
    for r in tops: walk(r, np.eye(4), np.eye(4), None)
    return W, S, L
def box(s): b = s.bounding_box(); return np.array([[b.min.X, b.min.Y, b.min.Z], [b.max.X, b.max.Y, b.max.Z]])
bad = []; far = {}
def judge(kind, name, got, want):
    d = float(np.abs(np.array(got) - np.array(want)).max()); far[kind] = max(far.get(kind, 0), d if d <= TOL else 0); count[kind] = count.get(kind, 0) + 1
    if d > TOL: bad.append([kind, name, round(d, 1)]); print(f'  OUT  {kind} {name}: {d:.1f} mm   file {np.round(got).tolist()}   page {np.round(want).tolist()}', flush=True)
count = {}; tmp = tempfile.mkdtemp(); subprocess.run(['node', HERE + '/unpack.mjs', HERE + '/../page/assets/k4s.glb', tmp + '/k.glb'], check=True)
J, B = glb(tmp + '/k.glb'); W, S, L = boxes(J, B); piv = json.load(open(HERE + '/../page/assets/pivots.json'))['nodes']
VOL = json.load(open(HERE + '/volumes.json')); LOOSE = {'coal'}          # the lumps of coal are only a mesh in the page
drawn = {n for n in W if not n.startswith('fine_') and not n.endswith(('_section', '_cut'))}
# ---- assembly
with open(tmp + '/a.step', 'wb') as f, gzip.open(HERE + '/step/k4s_assembly.step.gz') as i: shutil.copyfileobj(i, f)
asm = {c.label: c for c in import_step(tmp + '/a.step').children}
for n, c in asm.items():
    if n in LOOSE: continue
    if n not in W: bad.append(['assembly', n, 'not in the page model']); continue
    judge('assembly', n, box(c), W[n]); w = VOL[n]; v = sum(x for _, x in w['mass']) * (2 if w['both'] else 1); d = c.volume / 25.4 ** 3 / v - 1; count['volume'] = count.get('volume', 0) + 1
    far['volume'] = max(far.get('volume', 0), abs(d) * 100 if abs(d) < .005 else 0); abs(d) < .005 or bad.append(['volume', n, f'{d * 100:.2f} per cent from volumes.json'])
bad += [['assembly', n, 'missing from the file'] for n in drawn - set(asm)]; print(f'assembly {len(asm)} nodes  {time.time() - t0:.0f} s', flush=True)
# ---- parts
seen = set()
for p in sorted(glob.glob(HERE + '/step/*.step')):
    n = os.path.basename(p)[:-5]; seen.add(n)
    if n in LOOSE: continue
    if n not in piv: bad.append(['part', n, 'no such node']); continue
    q = piv[n]; kids = import_step(p).children; count['bodies'] = count.get('bodies', 0) + len(kids); len(kids) == len(VOL[n]['mass']) or bad.append(['bodies', n, f"{len(kids)} in the file, {len(VOL[n]['mass'])} in volumes.json"])
    at = Location(tuple(25.4 * c for c in q['pivot']), (0, -math.degrees(q['rot0']), 0)); by = {}
    for k in kids: s, _, inst = k.label[len(n) + 1:].partition('_1_of_'); by.setdefault((s, bool(inst)), []).append(box(k.moved(at) if any(q['pivot']) or q['rot0'] else k))
    for (s, inst), b in by.items():
        b = np.array(b); b = np.array([b[:, 0].min(0), b[:, 1].max(0)]); w = S.get(f'{n}_{s}')
        if w is None: bad.append(['part', f'{n}/{s}', 'no such surface']); continue
        if n == 'cylinders': b[0][1] = -b[1][1]                               # the file holds the left casting; the page mirrors it
        if inst: ok = (b[0] >= w[0] - TOL).all() and (b[1] <= w[1] + TOL).all(); count['part'] = count.get('part', 0) + 1; ok or bad.append(['part', f'{n}/{s}', 'first of the set lies outside the set'])
        elif any(k[0] == s and k[1] != inst for k in by): continue
        else: judge('part', f'{n}/{s}', b, w)
bad += [['part', n, 'no file'] for n in drawn if n not in seen and not n.endswith('_L')]; print(f'parts {len(seen)} files  {time.time() - t0:.0f} s', flush=True)
# ---- DXF: outline against the surface it was cut from
import ezdxf; from ezdxf import bbox
AX = {'link': ('link_R_steel', (0, 2)), 'eccentric_crank': ('ecc_crank_R_steel', (0, 2)), 'main_rod_profile': ('mainrod_R_steel', (0, 2)), 'side_rod_front_profile': ('siderod_front_R_steel', (0, 2)), 'tube_sheet_front': ('boiler_shell_tubesheet', (1, 2)), 'main_frame_plate': ('frame_cast', (0, 2))}
PART = {'link_die': 'cut between the bush faces', 'side_rod_rear_profile': 'one cheek of the fork', 'tube_sheet_back': 'the page has it in one surface with the firebox'}
for p in sorted(glob.glob(HERE + '/dxf/*.dxf')):
    n = os.path.basename(p)[:-4]; d = ezdxf.readfile(p); e = bbox.extents(d.modelspace().query('*[layer=="CUT"]')); got = np.array([[e.extmin.x, e.extmin.y], [e.extmax.x, e.extmax.y]]) * 25.4
    if n in AX: s, a = AX[n]; judge('DXF', n, got, np.array((L if s.split('_')[0] in ('link', 'ecc', 'mainrod', 'siderod') else S)[s])[:, a])
    else: print(f'  DXF {n}: size only {np.round((got[1] - got[0]) / 25.4, 2).tolist()} in ({PART.get(n, "not compared")})')
# ---- printable parts
import trimesh
SRC = {'radius_bar': 'radius_bar_R_steel', 'eccentric_rod': 'ecc_rod_R_steel', 'lift_link': 'lift_link_R_steel', 'combination_lever': 'comb_lever_R_steel', 'union_link': 'union_link_R_steel', 'link': 'link_R_steel', 'eccentric_crank': 'ecc_crank_R_steel'}
for p in sorted(glob.glob(HERE + '/print/*.stl')):
    n = os.path.basename(p)[:-4]; m = trimesh.load(p); m.merge_vertices(); count['print'] = count.get('print', 0) + 1
    if not (m.is_watertight and len(m.split(only_watertight=False)) == 1): bad.append(['print', n, 'not one closed body'])
    if n in SRC: g = np.array(L[SRC[n]]); e = (g[1] - g[0]) / 8; judge('print size', n, m.extents * 8, np.array([e[0], e[2], e[1]]) * 8)
    else: print(f'  print {n}: closed, {np.round(m.extents, 1).tolist()} mm (one body of several in its surface, size not compared)')
shutil.rmtree(tmp); json.dump(dict(compared=count, largest_difference_mm={k: round(v, 1) for k, v in far.items() if k != 'volume'}, largest_volume_difference_per_cent=round(far.get('volume', 0), 3), tolerance_mm=TOL, out_of_place=bad), open(HERE + '/exports_check.json', 'w'), indent=1)
print('compared', count, '  largest difference inside the limit, mm', {k: round(v, 2) for k, v in far.items()}, '(volume in per cent)'); print(len(bad), 'faults', bad[:20], f'{time.time() - t0:.0f} s'); sys.exit(1 if bad else 0)
