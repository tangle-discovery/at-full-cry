"""The machine, read from dense/out: every piece as it stands there, nothing added, nothing drawn for the picture.
load() puts the wanted pieces into the Blender scene; digest() says which set it was, so that a picture can name the machine it shows."""
import bpy, hashlib, json, math, os, re, sys, numpy as np
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); DENSE = os.path.dirname(HERE) + '/dense'; IN = .0254
if DENSE not in sys.path: sys.path.insert(0, DENSE)


def pieces(folder=None): import kit; return kit.load_all(folder=folder or DENSE + '/out')


def digest(P):
    "number of pieces and a fingerprint of all their shapes, names and places; the same set gives the same fingerprint wherever and whenever it is read"
    h = hashlib.sha256(); n = tri = 0
    for p in P:
        h.update(f"{p['sub']}/{p['name']}|{p['mat']}|{p['node']}".encode())
        for k, t in (('V', np.float32), ('F', np.int32), ('T', np.float32)): h.update(np.ascontiguousarray(p[k], t).tobytes())
        n += len(p['T']); tri += len(p['F']) * len(p['T'])
    return dict(pieces=n, shapes=len(P), triangles=tri, sha256=h.hexdigest())


def commit():
    "the commit the job was sent from (stage.sh writes it)"
    f = HERE + '/commit.txt'; return open(f).read().strip() if os.path.exists(f) else None


def made():
    "how each kind of piece was made, by the notes: cast, forged, plate, drawn or turned"
    out = {}; first = [('cast', r'\bcast|casting|foundry|poured in|moulded'), ('forged', r'forg|hammer|upset|smith|drop'), ('plate', r'plate|sheet|sheared|pressed|flanged|rolled'), ('drawn', r'drawn|tube|pipe|wire'), ('turned', r'turned|lathe|bar stock|from bar')]
    for f in sorted(os.listdir(DENSE + '/notes')):
        if not f.endswith('.json'): continue
        N = json.load(open(f'{DENSE}/notes/{f}'))
        if not isinstance(N, list): continue                    # inspection.json: how parts are tried, no list of kinds
        for note in N:
            t = str(note.get('made', '')).lower(); at = [(m.start(), k) for k, e in first for m in [re.search(e, t)] if m]
            for n in note.get('names', []): out[f[:-5], n] = min(at)[1] if at else ''
    return out


def shut_in(p, c, h):
    "inside the closed boiler: cannot be seen from outside. c middle, h half size of every copy, inches"
    if p['sub'] not in ('firebox', 'boiler'): return np.zeros(len(c), bool)
    x, y, z = c.T; barrel = (x > -80) & (x < 148) & (np.hypot(y, z - 121) + np.maximum(h[:, 1], h[:, 2]) < 41); box = (x > -234) & (x <= -80) & (abs(y) + h[:, 1] < 43) & (z - h[:, 2] > 74) & (z + h[:, 2] < 158); return barrel | box


def load(P, mats, M, closed=True, keep=None, place=None, cut=False, log=print):
    """Put the pieces P into the scene. keep(p, ids, c, h) -> which copies; place(p, k, id) -> a 4x4 matrix in metres that moves the copy from where it stands.
    Returns the list of (object, piece, id 'sub/name#k')."""
    import collections, wear; HOW = made(); G = bpy.data.collections.new('engine'); link = G.objects.link; out = []; count = collections.Counter(); serial = 0
    for q, p in enumerate(P):
        base = f"{p['sub']}/{p['name']}"; n = len(p['T']); K = p.get('K'); ids = [f'{base}#{K[i] if K is not None else count[base] + i}' for i in range(n)]; count[base] += n
        T = p['T'].astype(float).copy(); lo, hi = p['V'].min(0).astype(float), p['V'].max(0).astype(float); c = T[:, :3, :3] @ ((lo + hi) / 2) + T[:, :3, 3]; h = np.abs(T[:, :3, :3]) @ ((hi - lo) / 2); ok = np.ones(n, bool)
        if closed: ok &= ~shut_in(p, c, h)
        if keep: ok &= keep(p, ids, c, h)
        if not ok.any(): continue
        V = p['V'] * IN; F = p['F']; me = bpy.data.meshes.new(f'~{q:06d}'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 3, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True)
        p['how'] = HOW.get((p['sub'], p['name']), ''); b = mats.dress(me, p, V, F, M, cut); T[:, :3, 3] *= IN
        for i in np.flatnonzero(ok):
            serial += 1; o = bpy.data.objects.new(f'~{serial:06d}', me); link(o); m = Matrix(T[i].tolist()); m = m if place is None else place(p, i, ids[i]) @ m; o.matrix_world = m; o['bev'] = b
            if p['sub'] == 'drivers' and me.materials[0].name.startswith(mats.WHEELS): o['pin'] = wear.pin_of(T[i], V)
            if mats.N.TELL:
                for a, k in enumerate(('ex', 'ey', 'ez')): o[k] = list(m[a][:3])
                o['eo'] = list(m.translation)
            out.append((o, p, ids[i]))
    bpy.context.scene.collection.children.link(G); log('engine:', len(out), 'pieces put in the scene of', sum(len(p['T']) for p in P)); return out
