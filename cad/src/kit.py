"""Small solid-modelling kit on build123d. Inches throughout; X forward, Y left, Z up."""
import math, numpy as np
from build123d import (Face, Wire, Edge, Vector, Plane, Axis, Location, Solid, Compound, Part, Box, Cylinder, Sphere,
                       extrude, revolve, loft, mirror, fillet, chamfer, Pos, Rot, Align, Mode)
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Tool
from OCP.TopAbs import TopAbs_REVERSED

from OCP.BRepAlgoAPI import BRepAlgoAPI_Common, BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from build123d import Shape
def common(a, b): return Part(BRepAlgoAPI_Common(a.wrapped, b.wrapped).Shape())
Shape.__and__ = common

def path(pts):
    """[(u,v[,r])...] -> list of ('L',a,b)/('A',a,m,b) with fillets of radius r at a point."""
    n = len(pts); out = []; ends = []
    for i in range(n):
        p = np.array(pts[i][:2], float); r = pts[i][2] if len(pts[i]) > 2 else 0
        if r <= 0: ends.append((p, None, p)); continue
        a = np.array(pts[i - 1][:2], float) - p; b = np.array(pts[(i + 1) % n][:2], float) - p
        la, lb = np.linalg.norm(a), np.linalg.norm(b); a /= la; b /= lb
        ang = math.acos(max(-1, min(1, a @ b)))
        if ang > math.pi - 1e-3: ends.append((p, None, p)); continue
        t = r / math.tan(ang / 2)
        if t > .499 * min(la, lb): t = .499 * min(la, lb); r = t * math.tan(ang / 2)
        c = p + (a + b) / np.linalg.norm(a + b) * r / math.sin(ang / 2)
        m = c + (p - c) / np.linalg.norm(p - c) * r
        ends.append((p + a * t, m, p + b * t))
    for i in range(n):
        s, m, e = ends[i]
        if m is not None: out.append(('A', s, m, e))
        q = ends[(i + 1) % n][0]
        if np.linalg.norm(q - e) > 1e-6: out.append(('L', e, q))
    return out

def face(pts, plane='XZ', at=0.0):
    f = {'XZ': lambda u, v: (u, at, v), 'XY': lambda u, v: (u, v, at), 'YZ': lambda u, v: (at, u, v)}[plane]
    es = [Edge.make_line(f(*s[1]), f(*s[2])) if s[0] == 'L' else Edge.make_three_point_arc(f(*s[1]), f(*s[2]), f(*s[3])) for s in path(pts)]
    return Face(Wire(es))

DIR = {'XZ': (0, 1, 0), 'XY': (0, 0, 1), 'YZ': (1, 0, 0)}
def prism(pts, a, b, plane='XZ'):
    """Polygon in a plane, extruded from a to b along the plane's normal."""
    a, b = min(a, b), max(a, b)
    return Part(Solid.extrude(face(pts, plane, a), Vector(*DIR[plane]) * (b - a)).wrapped)
def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))
AX = {'x': (0, 90, 0), 'y': (-90, 0, 0), 'z': (0, 0, 0)}
def cyl(ax, r, a, b, c=(0, 0), r2=None):
    """Cylinder/cone along axis ax from a to b, centred at c = the other two coordinates in xyz order."""
    a, b, r, r2 = (a, b, r, r if r2 is None else r2) if a <= b else (b, a, r if r2 is None else r2, r)
    o = {'x': (a, c[0], c[1]), 'y': (c[0], a, c[1]), 'z': (c[0], c[1], a)}[ax]
    d = {'x': (1, 0, 0), 'y': (0, 1, 0), 'z': (0, 0, 1)}[ax]
    pl = Plane(o, z_dir=d)
    s = Solid.make_cylinder(r, b - a, pl) if abs(r - r2) < 1e-9 else Solid.make_cone(r, r2, b - a, pl)
    return Part(s.wrapped)
def pipe(ax, ro, ri, a, b, c=(0, 0)):
    return cyl(ax, ro, a, b, c) - cyl(ax, ri, a, b, c)
def rev(pts, ax='x', c=(0, 0), ang=360):
    """Revolve a profile [(along, radius[,fillet])...] about an axis through c."""
    if ax == 'x': f = Pos(0, c[0], c[1]) * face(pts, 'XZ'); A = Axis((0, c[0], c[1]), (1, 0, 0))
    elif ax == "y": f = Pos(c[0], 0, c[1]) * face([(q[1], q[0], *q[2:]) for q in pts], "XY"); A = Axis((c[0], 0, c[1]), (0, 1, 0))
    else: f = Pos(c[0], c[1], 0) * face([(q[1], q[0], *q[2:]) for q in pts], 'XZ'); A = Axis((c[0], c[1], 0), (0, 0, 1))
    return Part(Solid.revolve(f, ang, A).wrapped)
def sweep(pts, r, ri=0, bend=None, n=10):
    """Round bar or tube along a 3-D polyline with bends of radius bend."""
    P = [np.array(p, float) for p in pts]; es = []; cur = P[0]
    for i in range(1, len(P) - 1):
        a = P[i - 1] - P[i]; b = P[i + 1] - P[i]; la, lb = np.linalg.norm(a), np.linalg.norm(b); a /= la; b /= lb
        ang = math.acos(max(-1, min(1, a @ b))); R = bend or 3 * r; t = min(R / math.tan(ang / 2), .49 * min(la, lb)); R = t * math.tan(ang / 2)
        c = P[i] + (a + b) / np.linalg.norm(a + b) * R / math.sin(ang / 2); m = c + (P[i] - c) / np.linalg.norm(P[i] - c) * R
        es += [Edge.make_line(tuple(cur), tuple(P[i] + a * t)), Edge.make_three_point_arc(tuple(P[i] + a * t), tuple(m), tuple(P[i] + b * t))]; cur = P[i] + b * t
    es.append(Edge.make_line(tuple(cur), tuple(P[-1])))
    w = Wire(es); d = P[1] - P[0]
    f = Face(Wire(Edge.make_circle(r, Plane(tuple(P[0]), z_dir=tuple(d)))))
    s = Part(Solid.sweep(f, w).wrapped)
    if ri:
        f = Face(Wire(Edge.make_circle(ri, Plane(tuple(P[0]), z_dir=tuple(d))))); s = s - Part(Solid.sweep(f, w).wrapped)
    return s
def ruled(w1, w2):
    return Part(Solid.make_loft([w1, w2], True).wrapped)
def fuse(*s):
    s = [x for y in s if y is not None for x in (y if isinstance(y, (list, tuple)) else [y])]
    return s[0].fuse(*s[1:]) if len(s) > 1 else s[0]
def mv(s, x=0, y=0, z=0): return Pos(x, y, z) * s
def ry(s, a):
    """Rotate about Y so +X turns toward +Z by a radians."""
    return Rot(0, -math.degrees(a), 0) * s
def flip(s): return mirror(s, about=Plane.XZ)
def half(s, big=2000):
    """Keep the left half, y > 0."""
    return s & box(-big, big, 0, big, -big, big)
def solids(s): return s.solids()
def volume(s): return sum(x.volume for x in s.solids())

def tess(s, tol=.03, ang=.25):
    """-> (V, F) with per-face vertices. Chord tolerance rules big curves; the angle only keeps small ones round."""
    w = s.wrapped; BRepMesh_IncrementalMesh(w, tol, False, ang, True); V = []; F = []; n = 0
    for f in s.faces():
        loc = TopLoc_Location(); t = BRep_Tool.Triangulation_s(f.wrapped, loc)
        if t is None: continue
        T = loc.Transformation(); k = t.NbNodes()
        for i in range(1, k + 1):
            p = t.Node(i).Transformed(T); V.append((p.X(), p.Y(), p.Z()))
        r = f.wrapped.Orientation() == TopAbs_REVERSED
        for i in range(1, t.NbTriangles() + 1):
            a, b, c = t.Triangle(i).Get(); F.append((n + a - 1, n + (c if r else b) - 1, n + (b if r else c) - 1))
        n += k
    return np.array(V), np.array(F, int)

def light_tube(r, L, n=8, ri=0, ends=0):
    """(V, N, F) of an open n-sided tube along +X; with ends > 0 only the annulus and a short bore at both ends."""
    a = np.arange(n) * 2 * math.pi / n; c = np.c_[0 * a, np.cos(a), np.sin(a)]; V = []; N = []; F = []
    def ring(x, q, nn): V.append(c * q + [x, 0, 0]); N.append(np.broadcast_to(nn, c.shape) if np.ndim(nn) == 1 else nn); return (len(V) - 1) * n
    def quad(a_, b_, flip=False):
        for i in range(n): j = (i + 1) % n; f = [(a_ + i, a_ + j, b_ + j), (a_ + i, b_ + j, b_ + i)]; F.extend([t[::-1] for t in f] if flip else f)
    if not ends: quad(ring(0, r, c), ring(L, r, c), True)
    else:
        for x, d in ((0, 1), (L, -1)): q = np.array([-d, 0, 0.]); quad(ring(x, r, q), ring(x, ri, q), d < 0); quad(ring(x, ri, -c), ring(x + d * ends, ri, -c), d < 0)
    return np.vstack(V), np.vstack(N), np.array(F)
def light_rivet(r=.62, h=.42, n=5):
    a = np.arange(n) * 2 * math.pi / n; b = np.c_[r * np.cos(a), r * np.sin(a), 0 * a]; t = np.c_[.55 * r * np.cos(a), .55 * r * np.sin(a), 0 * a + h]; V = np.vstack([b, t])
    N = np.vstack([b / r * .85 + [0, 0, .5], t / r * .8 + [0, 0, .85]]); N /= np.linalg.norm(N, axis=1)[:, None]; F = [q for i in range(n) for q in ((i, (i + 1) % n, n + (i + 1) % n), (i, n + (i + 1) % n, n + i))] + [(n, n + i, n + i + 1) for i in range(1, n - 1)]
    return V, N, np.array(F)
def light_lump(r=3.4, seed=7):
    """Twenty-face broken coal."""
    p = (1 + 5 ** .5) / 2; V = np.array([(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]) / 1.9
    F = np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    V = V * np.random.default_rng(seed).uniform(.7, 1.25, (12, 1)) * [r * 1.25, r, r * .8]; T = V[F]; n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None]; return T.reshape(-1, 3), np.repeat(n, 3, 0), np.arange(60).reshape(-1, 3)

class Node:
    """A named, separately movable piece: solids by material plus instanced patterns, in coordinates relative to pivot."""
    def __init__(s, name, pivot=(0, 0, 0), rot=0.0, doc=''):
        s.name, s.pivot, s.rot, s.doc, s.parts, s.inst = name, tuple(map(float, pivot)), rot, doc, [], []; s.sym = False; s.twin = None
    def add(s, mat, shape, tol=.03, ang=.25, part=None, qty=1, dens=None):
        s.parts.append(dict(mat=mat, shape=shape, tol=tol, ang=ang, part=part, qty=qty, dens=dens)); return s
    def many(s, mat, shape, pts, tol=.05, ang=.5, part=None, dens=None, light=None):
        """pts: (n,3) translations, or list of (x,y,z,quaternion xyzw)."""
        s.inst.append(dict(mat=mat, shape=shape, pts=pts, tol=tol, ang=ang, part=part, dens=dens, light=light)); return s
    def mirrored(s, name, pivot=None, rot=None):
        q = Node(name, pivot or (s.pivot[0], -s.pivot[1], s.pivot[2]), s.rot if rot is None else rot, s.doc)
        q.parts = [dict(p, shape=flip(p['shape'])) for p in s.parts]
        q.inst = [dict(p, shape=flip(p['shape']), pts=[(a[0], -a[1], a[2], *a[3:]) for a in p['pts']]) for p in s.inst]
        return q
