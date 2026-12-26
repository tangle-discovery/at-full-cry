"""mesh.py BODY.stl OUT.npz EDGE: tetrahedra by pytetwild, edge about EDGE inches, surface kept within .012 in"""
import sys, numpy as np, pytetwild, trimesh
t = trimesh.load(sys.argv[1], process=True); L = float(np.linalg.norm(np.ptp(t.vertices, 0))); r = pytetwild.tetrahedralize(np.asarray(t.vertices, float), np.asarray(t.faces, np.int32), edge_length_fac=float(sys.argv[3]) / L, epsilon=.012 / L)
np.savez(sys.argv[2], V=r[0], T=np.asarray(r[1], np.int64)); print(sys.argv[1], 'edge', sys.argv[3], 'points', len(r[0]), 'tets', len(r[1]))
