"""gridmesh.py BODY.stl OUT.npz H: tetrahedra from a grid of cubes H inches wide, for bodies that gmsh and netgen refuse and where pytetwild is not to be had.
A cube counts when its middle is in the body; each becomes six tetrahedra; every outer point is then drawn onto the true skin, as far as no tetrahedron falls under a quarter of its size. What is thinner than H is lost or thickened: the volume against the drawn body is printed,
and the run stops beyond 3 per cent. Peaks at sharp corners grow with a finer mesh and are not strength; whole sections are what the numbers are good for."""
import sys, numpy as np, trimesh, manifold3d as m3
from matplotlib.path import Path
from scipy.ndimage import label
from scipy.spatial import cKDTree
t = trimesh.load(sys.argv[1]); h = float(sys.argv[3]); M = m3.Manifold(m3.Mesh(vert_properties=np.array(t.vertices, np.float32), tri_verts=np.array(t.faces, np.uint32))); assert M.volume() > 0
b = np.array(M.bounding_box()); n = np.maximum(1, np.round((b[3:] - b[:3]) / h).astype(int)); s = (b[3:] - b[:3]) / n; K = np.zeros(n, bool)
c = [b[k] + s[k] * (np.arange(n[k]) + .5) for k in range(3)]; G = np.stack(np.meshgrid(c[0], c[1], indexing='ij'), -1).reshape(-1, 2)
for k, z in enumerate(c[2]):
    w = np.zeros(len(G), int)
    for p in M.slice(float(z)).to_polygons(): w += Path(np.vstack([p, p[:1]])).contains_points(G)
    K[:, :, k] = (w % 2 == 1).reshape(n[0], n[1])
l, q = label(K); K = l == np.argmax(np.bincount(l.ravel())[1:]) + 1; I = np.argwhere(K); O = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1]]); m = n + 1
A = I[:, None] + O; A = A[..., 0] * m[1] * m[2] + A[..., 1] * m[2] + A[..., 2]; T = np.vstack([A[:, q] for q in ((0, 1, 3, 7), (0, 3, 2, 7), (0, 2, 6, 7), (0, 6, 4, 7), (0, 4, 5, 7), (0, 5, 1, 7))]); u, T = np.unique(T, return_inverse=True); T = T.reshape(-1, 4)
V = np.c_[u // (m[1] * m[2]), u // m[2] % m[1], u % m[2]] * s + b[:3]; vol = lambda V: np.einsum('ij,ij->i', np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), V[T[:, 3]] - V[T[:, 0]]) / 6
sg = np.sign(vol(V)); v0 = np.abs(vol(V)); f = np.sort(np.vstack([T[:, q] for q in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))]), 1); uf, cn = np.unique(f, axis=0, return_counts=True); B = np.unique(uf[cn == 1])
S, fi = trimesh.sample.sample_surface(t, int(t.area / (h / 14) ** 2), seed=1); d, i = cKDTree(S).query(V[B]); go = np.zeros_like(V); go[B] = np.where(d[:, None] < .9 * h, S[i] - V[B], 0); a = np.ones(len(V))
for _ in range(60):
    bad = vol(V + a[:, None] * go) * sg < .25 * v0
    if not bad.any(): break
    a[np.unique(T[bad])] *= .75
else: a[np.unique(T[bad])] = 0; assert (vol(V + a[:, None] * go) * sg > .1 * v0).all()
V = V + a[:, None] * go; w = np.abs(vol(V)).sum(); off = cKDTree(S).query(V[B])[0]; print(f'{sys.argv[1]} grid {h}: points {len(V)}, tets {len(T)}, volume {w:.0f} against {M.volume():.0f} of the drawn body, {100 * (w / M.volume() - 1):+.1f} %; outer points off the true skin: half under {np.median(off):.3f} in, nine in ten under {np.quantile(off, .9):.2f}')
if abs(w / M.volume() - 1) > .03: sys.exit('mesh does not fill the body to 3 per cent')
np.savez(sys.argv[2], V=V, T=T)
