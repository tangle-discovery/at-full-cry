"""Right half of the two main frames with all that ties them, cut at the engine's middle plane, for frames_fe.py, from dense/raw.
    python frames_body.py OUTFOLDER      writes half_on.stl (binders tight: one with the jaws), half_off.stl, and jaw1..3_on/off.stl, the piece over each driving box
The saddle between the cylinders is a plain block 32 by 35 in: ASSUMED stiff, its own stress is not read. The ties are one with the frames, as if no bolt slipped."""
import sys, os, numpy as np, manifold3d as m3
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'dense'); sys.path.insert(0, D); OUTF = os.path.abspath(sys.argv[1]); os.chdir(D)
import kit; kit.OUT = 'raw'; import trimesh
M = m3.Manifold; U = lambda q: M.batch_boolean(q, m3.OpType.Add); bx = lambda x0, x1, y0, y1, z0, z1: M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0)); ALL = list(kit.load_all(['frame']))
def get(name, side=True):
    q = []
    for p in ALL:
        if p['name'] != name: continue
        for T in p['T'].astype(float):
            V = p['V'] @ T[:3, :3].T + T[:3, 3]; F = p['F'] if np.linalg.det(T[:3, :3]) > 0 else p['F'][:, ::-1]
            if not side or V[:, 1].mean() < 0: q.append(M(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32))))
    assert q, name; return q
main, = get('main frame'); rear, = get('rear frame')
splice = bx(-179.2, -152.8, -21.2, -20.8, 29.4, 44.45) - U([M.cylinder(12, .635, .635, 48).rotate((90, 0, 0)).translate((-166 + 4.5 * (i - 2.5), -15, z)) for i in range(6) for z in (31.25, 34.75, 38.25, 41.75)])
TIES = ['cross-tie between the drivers', 'cross casting under the guide yoke', 'trailing truck hinge casting', 'rear deck casting', 'fulcrum casting of the long equaliser']
ties = [q.scale((1, 1.004, 1)) for n in TIES for q in get(n, False)]          # .07 in into the frames, so that they become one body
half = bx(-400, 400, -60, 0, 0, 100); saddle = bx(168, 200, -44.5, 0, 35.8, 71)
toes = [bx(a + p, a + q, -23.9, -18.1, 26.3, 28.7) for a, w in ((83., 4.5), (0., 4.5), (-83., 4.)) for p, q in ((8.7, 8.875 + w + .2), (-10.94 - w - .2, -10.8))]
off = U([main, rear, splice, saddle] + ties) ^ half; on = U([off] + get('pedestal binder') + toes)
def put(m, n):
    d = m.decompose(); g = max(d, key=lambda q: q.volume()); s = g.to_mesh(); t = trimesh.Trimesh(s.vert_properties[:, :3], s.tri_verts, process=False); t.export(os.path.join(OUTF, n + '.stl')); print(n, 'bodies', len(d), 'volume', round(g.volume()), 'of', round(m.volume()), 'cu in', len(t.faces), 'triangles', t.is_watertight)
put(on, 'half_on'); put(off, 'half_off')
for k, a in ((1, 83.), (2, 0.), (3, -83.)): put(main ^ bx(a - 16, a + 16, -30, -10, 47.5, 70), f'jaw{k}')
