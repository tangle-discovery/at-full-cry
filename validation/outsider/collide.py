"""Solid interference over the whole engine, not just the gear: every node against every other, moving parts swept through a turn.
python validation/outsider/collide.py [--still | --moving | --float] [--angles 12] [--min 0.5] [--only node,node]    needs the CAD environment. Prints cubic inches of metal in the same place."""
import sys, os, math, itertools, warnings, json; warnings.filterwarnings('ignore')
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); sys.path.insert(0, R + '/cad/src')
import params, assembly, gear; from kit import *
A = int(sys.argv[sys.argv.index('--angles') + 1]) if '--angles' in sys.argv else 12; MIN = float(sys.argv[sys.argv.index('--min') + 1]) if '--min' in sys.argv else .5
P = assembly.setup(params.load()); g = P.g; nodes = {}
SKIP = {'n_rivets', 'n_tender'}
for f in assembly.GROUPS:
    if f.__name__ in SKIP: continue
    for n in f(P): nodes[n.name] = n
by = lambda n: nodes[n.name[:-2] + '_R'] if n.twin else n
S = {}
for k, n in nodes.items():
    if re_skip := (k in ('coal', 'cylinder_R_section') or k.startswith('fine_') or k in ('tubes', 'flues')): continue
    if k.endswith('_L') and n.twin: continue                                    # the left side repeats the right a quarter turn later
    S[k] = [(p['mat'], p['shape']) for p in n.parts]
    for q in n.inst:
        if q['shape'] is None or k in ('superheater', 'grate'): continue
        for t in q['pts']:
            L = Location(tuple(t[:3])) if len(t) == 3 else None
            if L is None:
                from OCP.gp import gp_Trsf, gp_Quaternion, gp_Vec; T = gp_Trsf(); T.SetRotation(gp_Quaternion(*t[3:])); T.SetTranslationPart(gp_Vec(*t[:3])); L = Location(T)
            S[k].append((q['mat'], L * q['shape']))
    if n.sym: S[k] += []                                                        # both halves are already in the solids or are mirror images
MOVE = {k for k in S if re.match(r'(mainrod|siderod|piston|valve|ecc|link_R|die|radius|comb|union|lift_link|wheels_drv)', k)} if (re := __import__('re')) else set()
def place(k, th):
    p = gear.pose(g, th, P.arm); c = P.crank; at = math.atan2; H = P.axle_z
    if k.startswith('wheels_drv'): return Pos(*nodes[k].pivot) * Rot(0, math.degrees(th), 0)
    x, z, y, a = {'mainrod_R': (p.wx, g.cylZ, P.main_y, at(g.cylZ + c * math.sin(th), p.wx - c * math.cos(th))), 'siderod_front_R': (c * math.cos(th), -c * math.sin(th), P.side_y, 0), 'siderod_rear_R': (c * math.cos(th) - P.rods.knuckle_from_main, -c * math.sin(th), P.side_y, 0),
        'piston_R': (p.wx, g.cylZ, P.main_y, 0), 'valve_R': (P.cyl_x + p.v - P.off, g.valveZ, P.valve_y, 0), 'ecc_crank_R': (0, 0, 0, -th), 'ecc_rod_R': (*p.E, P.gear_y, at(p.foot[1] - p.E[1], p.foot[0] - p.E[0])), 'link_R': (g.trX, g.trZ, P.gear_y, p.ph), 'die_R': (*p.D, P.gear_y, p.ph - math.asin(p.u / g.bar)),
        'radius_bar_R': (*p.D, P.gear_y, at(p.T[1] - p.D[1], p.T[0] - p.D[0])), 'comb_lever_R': (*p.C, P.valve_y, -p.be), 'union_link_R': (*p.W, P.union_y, at(p.F[1] - p.W[1], p.F[0] - p.W[0])), 'lift_link_R': (*p.P, P.gear_y, at(p.L[0] - p.P[0], p.P[1] - p.L[1]))}[k]
    return Pos(float(x), -float(y), float(z) + H) * Rot(0, -math.degrees(float(a)), 0)
STAT = {}
for k, l in S.items():
    if k in MOVE: continue
    n = nodes[k]; T = Pos(*n.pivot) * Rot(0, -math.degrees(n.rot), 0); STAT[k] = [(m, T * s) for m, s in l]; STAT[k] = [(m, s, s.bounding_box()) for m, s in STAT[k]]
hits = {}
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None   # --only guides,wheels_drv1: just those nodes
def test(Q, names):
    for a, b in names:
        if ONLY and not (a in ONLY and b in ONLY): continue
        for ma, sa, ba in Q[a]:
            for mb, sb, bb in Q[b]:
                if ba.min.X > bb.max.X or bb.min.X > ba.max.X or ba.min.Y > bb.max.Y or bb.min.Y > ba.max.Y or ba.min.Z > bb.max.Z or bb.min.Z > ba.max.Z: continue
                try: q = common(sa, sb); v = volume(q)
                except Exception: continue
                if v > MIN:
                    k = (a, ma, b, mb); w = hits.get(k, (0, 0, ''))
                    if v > w[0]: x = q.bounding_box(); hits[k] = (v, w[1] + 1, f'th {deg:3.0f}  x {x.min.X:.1f}..{x.max.X:.1f}  y {x.min.Y:.1f}..{x.max.Y:.1f}  z {x.min.Z:.1f}..{x.max.Z:.1f}')
                    else: hits[k] = (w[0], w[1] + 1, w[2])
deg = -1; print(len(STAT), 'still nodes', len(MOVE), 'moving', flush=True)
if '--float' in sys.argv:                                                      # solids whose box comes within 0.05 in of no other box; --exact measures true distance (slow)
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape as DS
    Q = dict(STAT)
    for k in MOVE: T = place(k, 0); Q[k] = [(m, T * s) for m, s in S[k]]; Q[k] = [(m, s, s.bounding_box()) for m, s in Q[k]]
    L = [(k, m, x, b) for k, l in Q.items() for m, sh, _ in l for x in sh.solids() for b in [x.bounding_box()]]; up = list(range(len(L))); GAP = .05
    def root(i):
        while up[i] != i: up[i] = up[up[i]]; i = up[i]
        return i
    o = sorted(range(len(L)), key=lambda i: L[i][3].min.X); print(len(L), 'solids', flush=True); live = []
    for i in o:
        a = L[i][3]; live = [j for j in live if L[j][3].max.X > a.min.X - GAP]
        for j in live:
            b = L[j][3]
            if root(i) == root(j) or a.min.Y > b.max.Y + GAP or b.min.Y > a.max.Y + GAP or a.min.Z > b.max.Z + GAP or b.min.Z > a.max.Z + GAP: continue
            try: d = DS(L[i][2].wrapped, L[j][2].wrapped).Value() if '--exact' in sys.argv else 0
            except Exception: d = 0
            if d < GAP: up[root(i)] = root(j)
        live.append(i)
    C = {}
    for i in range(len(L)): C.setdefault(root(i), []).append(i)
    C = sorted(C.values(), key=len, reverse=True); print('largest joined group', len(C[0]), 'solids;', len(C) - 1, 'groups touch nothing else within', GAP, 'in')
    for c in C[1:]:
        n = {}; 
        for i in c: n[L[i][0] + '.' + L[i][1]] = n.get(L[i][0] + '.' + L[i][1], 0) + 1
        b = [L[i][3] for i in c]; print(f"  {len(c):4d} solids  x {min(q.min.X for q in b):.1f}..{max(q.max.X for q in b):.1f}  y {min(q.min.Y for q in b):.1f}..{max(q.max.Y for q in b):.1f}  z {min(q.min.Z for q in b):.1f}..{max(q.max.Z for q in b):.1f}  ", ', '.join(f'{k} x{v}' for k, v in n.items()))
    sys.exit()
if '--moving' not in sys.argv: test(STAT, itertools.combinations(STAT, 2))
def show():
    for k, v in sorted(hits.items(), key=lambda t: -t[1][0]): print(f'{v[0]:9.2f} cu in  {".".join(k[:2]):28s} x {".".join(k[2:]):28s} {v[1]:3d}x  {v[2]}')
show(); print('--- moving', flush=True); hits = {}
if '--still' not in sys.argv:
    for i in range(A):
        deg = i * 360 / A; th = math.radians(deg); Q = dict(STAT); 
        for k in MOVE: T = place(k, th); Q[k] = [(m, T * s) for m, s in S[k]]; Q[k] = [(m, s, s.bounding_box()) for m, s in Q[k]]
        test(Q, [(a, b) for a, b in itertools.combinations(Q, 2) if a in MOVE or b in MOVE])
    show()
