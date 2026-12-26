"""The right main frame and rear frame as one body for frame_fe.py, from the undrilled solids of dense/raw (they carry their own holes; bolts of neighbours are not cut).
    python solid.py OUTFOLDER     writes off.stl (binders off) and on.stl (binders grown to the jaws: the stiffest a tight binder can be)
Left away: raised numbers. The two frames are joined over the whole splice, as if its 24 bolts held without slip."""
import sys, os, numpy as np, manifold3d as m3
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'dense')); os.chdir(os.path.join(H, '..', '..', 'dense')) if '--here' not in sys.argv else None
import kit; kit.OUT = 'raw'
import trimesh
M = m3.Manifold; U = lambda q: M.batch_boolean(q, m3.OpType.Add); bx = lambda x0, x1, y0, y1, z0, z1: M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def get(name):
    q = []
    for p in kit.load_all(['frame']):
        if p['name'] != name: continue
        for T in p['T'].astype(float):
            V = p['V'] @ T[:3, :3].T + T[:3, 3]; F = p['F'] if np.linalg.det(T[:3, :3]) > 0 else p['F'][:, ::-1]
            if V[:, 1].mean() < 0: q.append(M(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32))))
    return q
main, = get('main frame'); rear, = get('rear frame'); main = main - bx(-60, 40, -30, -24.0, 50, 62); rear = rear - bx(-262, -204, -30, -20.5, 36, 49.5)
off = U([main, rear, bx(-179.2, -152.8, -21.2, -20.8, 29.4, 44.45) - U([M.cylinder(12, .635, .635, 48).rotate((90, 0, 0)).translate((-166 + 4.5 * (i - 2.5), -15, z)) for i in range(6) for z in (31.25, 34.75, 38.25, 41.75)])])
toes = [bx(a + p, a + q, -23.9, -18.1, 26.3, 28.7) for a, w in ((83., 4.5), (0., 4.5), (-83., 4.)) for p, q in ((8.7, 8.875 + w + .2), (-10.94 - w - .2, -10.8))]          # jaw legs: layout.JAW_TOP, JAW_BOT, and frame.py section 1
on = U([off] + get('pedestal binder') + toes)
for n, m in (('off', off), ('on', on)):
    d = m.decompose(); m = max(d, key=lambda q: q.volume()); g = m.to_mesh(); t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=False); t.export(os.path.join(sys.argv[1], n + '.stl')); print(n, 'bodies', len(d), 'volume', round(m.volume()), 'cu in', len(t.faces), 'triangles', t.is_watertight)
