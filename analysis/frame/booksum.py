"""The plain sum of a frame of 1910, place by place: Fowler and Mellin, Locomotive Design, part 3, Machinery's Reference Series no. 29, 1910, pp. 9-13.
    python booksum.py [WIDTHS]      sections are cut from dense/raw's main frame, bolt holes taken out, the frame's own and its neighbours' (frame.py drill)
Formula 7: F = P x piston area x c / e, c from the cylinder's centre to the centre of the frame on the other side, e between the frames. Formula 8: S = F / A, all of F on each place by itself.
The book's fibre stresses for a cast steel frame: 3,000 above the pedestal, 4,000 in the upper bar between pedestals, 5,500 in the lower rail. They belong to this sum only, not to a solver's stress.
Its rule for a single bar at the cylinders: as large as top and bottom rail together (p. 12). The book draws its rule from its own engines; it is a rule for a designer, not the railroad's.
In the book's own words, p. 14 (14th page of the scan): "In the consolidation locomotives the areas are less than those called for by the formula because of the distribution of the stresses through four pairs of driving wheels instead of two." The K4s has three pairs.
The two bolts of 7/8 through the upper bar at x 62.1 and 63.9, both at mid height, are OURS (brake cylinder deck casting, brakes.py, place assumed): plate XXII prints no hole there. The line without our neighbours' holes is the bar as printed."""
import os, sys, math, numpy as np, manifold3d as m3
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..', 'dense'); sys.path.insert(0, D); os.chdir(D); import kit; kit.OUT = 'raw'
P, DIA, CY, FY = 205., 27., 44.5, 21.; c, e = CY + FY, 2 * FY; T = P * math.pi / 4 * DIA ** 2; F = T * c / e
b = None
for p in kit.load_all(['frame']):
    if p['name'] != 'main frame': continue
    for t in p['T'].astype(float):
        V = p['V'] @ t[:3, :3].T + t[:3, 3]; f = p['F'] if np.linalg.det(t[:3, :3]) > 0 else p['F'][:, ::-1]
        if V[:, 1].mean() < 0: b = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(f, np.uint32)))
import json; ours = [m3.Manifold.cylinder(6.6, h[6] + .06, h[6] + .06, 24).rotate((90, 0, 0)).translate((h[0], -17.7, h[2])) for h in json.load(open('frame_holes.json')) if h[1] < 0 and abs(h[4]) > .9 and h[2] < 59]
bar = m3.Manifold.cube((700, 6, 60)).translate((-350, -24, 10)); full = b + (m3.Manifold.batch_boolean(ours, m3.OpType.Add) ^ bar)          # level bolts of the neighbours filled up again: what is left are the holes of the frame's own print
def area(x, z0, z1, b=b): return b.trim_by_plane((1, 0, 0), x).trim_by_plane((-1, 0, 0), -x - .02).trim_by_plane((0, 0, 1), z0).trim_by_plane((0, 0, -1), -z1).volume() / .02
PL = [('above pedestal 1', 75, 91, 45, 70, 3000), ('above pedestal 2', -8, 8, 45, 70, 3000), ('above pedestal 3', -91, -75, 45, 70, 3000), ('upper bar, drivers 1 to 2', 18, 65, 47, 70, 4000), ('upper bar, drivers 2 to 3', -65, -18, 47, 70, 4000), ('lower rail, drivers 1 to 2', 26, 56, 20, 40, 5500), ('lower rail, drivers 2 to 3', -56, -27, 20, 40, 5500)]
print(f'piston {T:,.0f} lb; F = {T:,.0f} x {c} / {e} = {F:,.0f} lb'); R = {}
for n, x0, x1, z0, z1, S in PL:
    A = [(area(x, z0, z1), x) for x in np.arange(x0, x1 + .1, .5)]; m = min(A); f = min((area(x, z0, z1, full), x) for x in np.arange(x0, x1 + .1, .5)); R[n] = m[0]
    print(f"{n:28s} least section {m[0]:5.1f} sq in at x {m[1]:6.1f} with every hole; {F / m[0]:6,.0f} lb/sq in, book {S:,}: {'inside' if F / m[0] <= S else 'BEYOND by %.0f per cent' % (100 * (F / m[0] / S - 1))}; piston thrust alone {T / m[0]:,.0f}; wants {F / S:.1f} sq in\n{'':28s}   without our neighbours' holes {f[0]:5.1f} sq in at x {f[1]:6.1f}: {F / f[0]:6,.0f}, {100 * (F / f[0] / S - 1):+.0f} per cent")
A = min((area(x, 20, 70), x) for x in np.arange(165, 205, .5)); need = R['upper bar, drivers 1 to 2'] + R['lower rail, drivers 1 to 2']; print(f"single bar at the cylinders  least section {A[0]:5.1f} sq in at x {A[1]:.1f}; the book wants top and bottom rail together, {need:.1f}: {'inside' if A[0] >= need else 'SMALLER'}")
