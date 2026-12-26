#!/usr/bin/env python
"""Running clearances over a whole turn, both sides, solids against solids.     . ~/shop/env.sh; python slot.py geo python gearcheck.py [--n 72] [--folder raw|out] [--planted] [--jobs n]
turncheck.py says what strikes. This says how near things come without striking: the least distance between solids at every --n even crank positions and at five settings of the reverse (full forward -.377, -.19, mid gear 0, .15, full back .307).
  piston to both cylinder covers; valve to the front chest cover and the back stuffing box head; valve crosshead to its guide; crosshead to cylinder cover, gland, yoke and stirrup; eccentric rod, return crank, main rod, union link, combination lever, link, radius bar, lifting link to each other and to what stands beside them; reach arm and rod to board, casing and jacket; spring and its arm to jacket, deck and brake gear.
Pairs joined by a pin touch by design and are not in the list. Extra positions, 1 degree apart, are measured round the nearest one. Writes gearcheck.json. Exit 1 if a distance is under the limit (1/8 in, piston and valve to covers 1/4 in, 1/16 where a rod runs in its hole or stands behind a face: ASSUMED limits).
--worn puts every joint at the end of its play, all ways together, by the federal limits of 1916 (Locomotive Dictionary 1916 pp. 71-72, rules 25, 28 and 40):
  driving wheels 3/4 in sideways in all; rods on their crank pins 1/4 sideways in all; crosshead in its guides 5/16 sideways and 1/4 up and down in all; lost motion of the main rod 5/32 in at both ends together.
  ASSUMED besides: valve gear pins 1/16 sideways. The piston's end of the rod moves only by the 3/32 its head has in the bore. Not in it: a rod keyed up out of its right length. 1/8 in of that on top of the lost motion takes 9/32, more than the 1/4 between piston and cover: the shop must keep the rod's length with liners behind the brasses.  The wheels go half of their play to each side; rods and crosshead go the WHOLE of theirs to either side, because wear can lie all on one face.
  Added together, every combination of signs: wheels sideways, rods on their pins, crosshead sideways, crosshead up or down, lost motion along the rod.
  Not added together: the combination lever does not shift whole with the crosshead, its foot goes 5/16 with it, its upper pin only 1/16, because the guides of the valve crosshead hold it; the piston does not shift with the crosshead, it is held by the bore; the side rods go against the main rod, never with it.
  The tail rod in the front cover is held by the piston and by the shoe: the piston at the end of its play in a cylinder worn 1/8 across (ASSUMED), the shoe worn 1/8 in its tube (ASSUMED). The wear of the shoe at which the rod touches is printed beside it. The other pairs of the rod lean from the crosshead as if there were no shoe.
  Pieces that bear on each other by design (main rod brass on the face of the return crank) keep the 1/32 in of the print: there the brass wears, it does not pass the face.
--planted moves single pieces to places where they must be found: a check that does not see them is worthless."""
import os, sys, json, math, argparse, subprocess, tempfile, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pick, layout as L, manifold3d as m3
ARMS = (-.377, -.19, 0., .15, .307); FAR = 3.; LEFT = .03125          # what must still be there with everything worn to the federal limit and pushed the worst way: ASSUMED, so that nothing touches
WHEEL, ROD, XH_Y, XH_Z, LOST, GEAR, PRINT, BORE = .375, .25, .3125, .25, .15625, .0625, .03125, .09375
SHOE, SHOE_AT, REBORE = .125, 108.6, .0625          # REBORE: the cylinder worn 1/8 larger across, so 1/16 more play for the piston; ASSUMED, no limit was found in the rules of 1916 or in the books at hand
TAIL_SAYS = 'held by piston and shoe, shoe worn 1/8 assumed, cylinder worn 1/8 assumed'          # the shoe of the tail rod rides in its tube: .02 beside it as built (solids), 1/8 worn, ASSUMED, no rule names it; it stands 108.6 ahead of the wrist pin
def push(ps, c, brass=False, tail=False):
    "poses with every joint at the end of its play. c: signs of (wheels sideways, rods on their pins, crosshead sideways, crosshead up, piston along). Long pieces lean from one end to the other"
    w, r, y, z, x = c; o = {}
    for n, M in ps.items():
        M = np.array(M); base = n[:-2] if n[-2:] in ('_R', '_L') else n
        def lean(y0, a1, y1, z0=0., z1=0.):          # sideways y0 (up z0) at the piece's origin, y1 (up z1) at the place a1 along it
            D = np.eye(4); D[1, 0] = (y1 - y0) / a1; D[1, 3] = y0; D[2, 0] = (z1 - z0) / a1; D[2, 3] = z0; return M @ D
        rod = w * WHEEL + r * (PRINT if brass else ROD)
        if base == 'mainrod': o[n] = lean(y * XH_Y, -129., rod, z * XH_Z, z * BORE)
        elif base.startswith('siderod'): q = M.copy(); q[1, 3] += w * WHEEL - r * ROD; o[n] = q          # against the main rod: the worst way
        elif base == 'ecc_crank' or base.startswith('wheels_drv'): q = M.copy(); q[1, 3] += w * WHEEL; o[n] = q
        elif base == 'ecc_rod': o[n] = lean(w * WHEEL + r * GEAR, 67., r * GEAR)
        elif base == 'piston' and tail:          # the front of the rod is held by the piston in its bore and by the shoe, not by the crosshead: a rod of 4 1/2 in would have to bend first. Every other pair keeps the lean from the crosshead
            D = np.eye(4); D[1, 0] = y * (SHOE - BORE - REBORE) / (SHOE_AT - 41.); D[1, 3] = y * (BORE + REBORE) - 41. * D[1, 0]; D[2, 0] = z * (SHOE - BORE - REBORE) / (SHOE_AT - 41.); D[2, 3] = z * (BORE + REBORE) - 41. * D[2, 0]; q = M @ D; q[:3, 3] += (x * LOST, 0, 0); o[n] = q
        elif base == 'piston': q = lean(y * XH_Y, 41., 0., z * XH_Z, z * BORE); q[:3, 3] += (x * LOST, 0, 0); o[n] = q          # the crosshead end takes the play of the guides, the piston can only move by its clearance in the bore
        elif base in ('union_link',): q = M.copy(); q[1, 3] += y * XH_Y; o[n] = q
        elif base in ('comb_lever',): D = np.eye(4); D[1, 3] = y * GEAR; D[1, 2] = -y * (XH_Y - GEAR) / 27; o[n] = M @ D          # its foot goes with the crosshead, its pin stays between the valve's guides
        else: o[n] = M
    return o
VALVE = ['cylinders/valve follower', 'cylinders/valve through rod nut', 'cylinders/valve spindle lock nut', 'cylinders/valve spindle nut', 'cylinders/valve through rod', 'cylinders/valve body flange']
PAIRS = [  # name, moving pieces, what they must clear, limit in
 ('piston to the front cover', ['cylinders/piston head', 'cylinders/piston nut', 'cylinders/piston nut lock pin'], ['cylinders/front cylinder cover'], .24),          # nearest is the hub, 7 1/2, in the neck of the cover, 8 across, both printed: 1/4 in all round, less the flats of our polygons
 ('piston to the back cover', ['cylinders/piston head'], ['cylinders/back cylinder cover'], .25),
 ('piston rod to its hole in the back cover', ['cylinders/piston rod'], ['cylinders/back cylinder cover'], .0625),
 ('piston rod to its gland', ['cylinders/piston rod'], ['cylinders/piston rod gland'], .0625),
 ('tail rod to its hole in the front cover', ['cylinders/piston rod'], ['cylinders/front cylinder cover', 'cylinders/tail rod gland'], .0625),
 ('valve to the front chest cover', VALVE, ['cylinders/front valve chest cover'], .25),
 ('valve to the back stuffing box head', VALVE, ['cylinders/stuffing box head of the valve', 'cylinders/back valve chest cover'], .25),
 ('valve crosshead to its guide and gland', ['valvegear/valve crosshead', 'valvegear/valve crosshead pin', 'valvegear/valve spindle cotter key', 'valvegear/radius bar front pin castle nut', 'valvegear/combination lever'], ['cylinders/stuffing box head of the valve', 'cylinders/back valve chest cover', 'cylinders/back valve chest cover bolt', 'cylinders/valve stem gland', 'cylinders/valve stem gland nut', 'cylinders/valve stem gland stud', 'cylinders/guide liner bolt', 'cylinders/guide liner bolt nut'], .125),
 ('combination lever between the liners of the guide', ['valvegear/combination lever', 'valvegear/radius bar front pin castle nut'], ['cylinders/liner of the valve crosshead guide'], .125),
 ('crosshead to the cylinder', ['rods/crosshead body', 'rods/piston rod key', 'rods/wrist pin castle nut'], ['cylinders/back cylinder cover', 'cylinders/piston rod gland', 'cylinders/gland nut', 'cylinders/gland stud', 'cylinders/cylinder cover nut', 'cylinders/cover casing', 'rods/front guide bolt'], .125),
 ('crosshead to yoke and bolts', ['rods/crosshead body', 'rods/wrist pin castle nut', 'rods/wrist pin key nut'], ['rods/guide yoke', 'rods/side bar bolt*', 'rods/yoke foot bolt'], .125),
 ('crosshead to the stirrup', ['rods/crosshead body', 'rods/wrist pin castle nut', 'rods/wrist pin key nut'], ['rods/main rod safety stirrup'], .125),
 ('main rod to guides, stirrup, yoke and bracket', ['rods/main rod', 'rods/stub bolt nut', 'rods/wrist pin key nut'], ['rods/upper guide bar', 'rods/lower guide bar', 'rods/guide yoke', 'rods/main rod safety stirrup', 'rods/guide bolt', 'rods/side bar bolt*', 'valvegear/link bracket casting'], .125),
 ('main rod to the side rods', ['rods/main rod', 'rods/main rod wedge', 'rods/wedge set screw'], ['rods/front side rod', 'rods/rear side rod', 'rods/knuckle pin nut'], .0625),
 ('return crank to main rod', ['valvegear/return crank', 'valvegear/return crank clamp bolt', 'valvegear/return crank clamp bolt nut'], ['rods/main rod', 'rods/main rod wedge', 'rods/main rod stub bolt', 'rods/main rod filler block'], .125),
 ('crank clamp bolt to the main rod brass', ['valvegear/return crank clamp bolt', 'valvegear/return crank clamp bolt nut', 'valvegear/return crank clamp bolt washer'], ['rods/main rod front brass', 'rods/main rod back brass'], .0625),
 ('eccentric rod to main rod, brackets and stirrup', ['valvegear/eccentric rod', 'valvegear/link foot pin castle nut'], ['rods/main rod', 'rods/guide yoke', 'rods/main rod safety stirrup', 'rods/upper guide bar', 'valvegear/link bracket casting', 'valvegear/rod guard strap', 'valvegear/rod guard foot', 'valvegear/link bearing arm*'], .125),
 ('link to its bracket and the main rod', ['valvegear/link body', 'valvegear/link through bolt', 'valvegear/link outer side plate with trunnion', 'valvegear/link inner side plate with trunnion'], ['valvegear/link bracket casting', 'rods/main rod', 'valvegear/rod guard strap', 'valvegear/guard strap*', 'valvegear/link bearing foot bolt*'], .125),
 ('radius bar and lifting gear', ['valvegear/radius bar', 'valvegear/lifting link', 'valvegear/lifting arm', 'valvegear/hub of the lifting arm', 'valvegear/lifting arm bolt*', 'valvegear/reverse shaft arm, lifting and reach arm in one'], ['valvegear/link bracket casting', 'valvegear/link bearing arm*', 'valvegear/link bearing cap*', 'valvegear/reverse shaft bearing, *', 'valvegear/reverse shaft bearing cap*', 'valvegear/reverse shaft bearing bolt*', 'rods/guide yoke', 'rods/guide bolt*', 'rods/upper guide bar', 'cylinders/back valve chest cover', 'valvegear/oil box*', 'valvegear/* oil feed pipe', 'cylinders/valve chest cover nut'], .125),
 ('reach arm and reach rod', ['valvegear/reverse shaft arm, lifting and reach arm in one', 'valvegear/reach arm pin castle nut', 'valvegear/reach rod front jaw, forged with its offset', 'valvegear/reach rod turnbuckle', 'valvegear/reach rod pipe*', 'valvegear/reach rod rear end, bent up to the screw'], ['valvegear/reach rod casing*', 'valvegear/casing *', 'valvegear/rear cover*', 'valvegear/low casing*', 'frontend/running board plate*', 'frontend/notch*', 'frontend/box over the front end of the reverse gear', 'boiler/jacket*', 'brakes/*', 'mountings/*'], .125),
 ('crosshead between the lower strips of the guide', ['rods/crosshead body'], ['rods/lower guide bar'], .0625),
 ('sockets of the reach rod to its rests', ['valvegear/reach rod pipe socket', 'valvegear/reach rod turnbuckle'], ['valvegear/reach rod rest*'], .125),
 ('combination lever and union link', ['valvegear/combination lever', 'valvegear/union link', 'valvegear/union link pin castle nut'], ['rods/upper guide bar', 'rods/lower guide bar', 'rods/guide yoke', 'rods/side bar bolt*', 'rods/main rod safety stirrup', 'rods/stirrup bolt*', 'rods/front guide bolt*', 'rods/crosshead body', 'cylinders/back cylinder cover', 'cylinders/cylinder jacket', 'cylinders/cover casing', 'cylinders/valve stem gland nut', 'rods/strap of crosshead tread', 'rods/crosshead tread'], .125),
 ('arm of the counterbalance spring to the boiler', ['valvegear/reverse shaft', 'valvegear/spring arm pin', 'valvegear/spring rod jaw'], ['boiler/jacket*'], .125),
 ('counterbalance spring and its rod to deck and brake gear', ['valvegear/counterbalance spring', 'valvegear/spring follower', 'valvegear/spring rod', 'valvegear/spring rod jaw', 'valvegear/spring rod adjusting*'], ['frame/*', 'brakes/*'], .125)]
# Worn only: pairs whose printed shapes touch before the lawful limit is reached. They stay TOO NEAR and the worn check does not pass; they only have a line of their own, so that a new one is not lost beside them. Exactly these two pieces, nothing else in the row
KNOWN = {'crosshead to the stirrup': ('rods/crosshead body', 'rods/main rod safety stirrup', 'printed against printed: shoe 12 wide (March 1915, p. 114, fig. 10) in a stirrup 12 1/2 inside (Engineering, 1 Sept 1916, plate XXII), 1/4 to a side; the law of 1916 allows 5/16 in all, and here all of it lies on one face')}
KEPT = os.environ.get('GEAR_POSES')
def write_poses(f): json.dump({str(arm): {f"{o['deg']:g}": o for k in range(0, 360, 60) for o in json.loads(subprocess.run(['node', os.path.join(HERE, 'turn.mjs')] + [v for d in range(k, k + 60) for v in (str(d), f'a{arm}')], capture_output=True, text=True, check=True).stdout)} for arm in ARMS}, open(f, 'w'))
def poses(n, arm, degs=None):
    D = [d % 360 for d in (degs if degs is not None else [360 * i / n for i in range(n)])]; R = []
    if KEPT: K = json.load(open(KEPT))[str(arm)]; O = [K[f'{d:g}'] for d in D]          # poses written before by --write-poses, where there is no node
    else: O = json.loads(subprocess.run(['node', os.path.join(HERE, 'turn.mjs')] + [v for d in D for v in (str(d), f'a{arm}')], capture_output=True, text=True, check=True).stdout)
    for o in O:
        ps = {k: L._mat((v[0], L.NODES[k][1], v[1], v[2])) for k, v in o.items() if k in L.NODES and isinstance(v, list)}; ps['counter_spring'] = L.pose('counter_spring') @ np.diag([o['spring_k'], 1., 1., 1.]); R.append((o['deg'], ps))
    return R
def _some(q): return SOME(q)
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--n', type=int, default=72); ap.add_argument('--folder', default='raw'); ap.add_argument('--planted', action='store_true'); ap.add_argument('--jobs', type=int, default=1); ap.add_argument('--write-poses'); ap.add_argument('--worn', action='store_true'); a = ap.parse_args()
    if a.write_poses: return write_poses(a.write_poses)
    t = tempfile.mkdtemp()
    for s in sorted(q[:-4] for q in os.listdir(os.path.join(HERE, a.folder)) if q.endswith('.npz')): os.symlink(os.path.join(HERE, a.folder, s + '.npz'), f'{t}/{s}.npz')
    S = pick.Pieces(None, t); C = {}; inv = {}
    def solid(i):
        if i not in C:
            V, F = S.mesh(i); nd = S.node[i]
            if nd: q = np.linalg.inv(L.pose(nd)); V = V @ q[:3, :3].T + q[:3, 3]
            m = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32))); assert not m.is_empty(), S.id[i]; C[i] = m
        return C[i]
    side = lambda i: 'right' if S.mid[i][1] < -5 else 'left' if S.mid[i][1] > 5 else 'both'
    def least(A, B, ps, best, only=None, plant=None):
        for i in A:
            Mi = ps.get(S.node[i], np.eye(4))
            if plant: Mi = np.array(Mi); Mi[:3, 3] += plant
            x = solid(i).transform(Mi[:3]); lo = np.array(x.bounding_box())
            for j in B:
                if S.node[i] == S.node[j] or 'both' not in (side(i), side(j)) and side(i) != side(j): continue
                k = (S.node[j], None if S.node[j] else j); y = C.get(('w', j)) if not S.node[j] else None
                if y is None:
                    y = solid(j).transform(ps.get(S.node[j], np.eye(4))[:3])
                    if not S.node[j]: C['w', j] = y
                hb = np.array(y.bounding_box())
                if (lo[:3] > hb[3:] + best[0]).any() or (hb[:3] > lo[3:] + best[0]).any(): continue
                d = x.min_gap(y, best[0])
                if d < best[0] - 1e-6: best = (d, S.id[i], S.id[j])
        return best
    if a.planted:
        good = True; ps = poses(1, -.377, [0])[0][1]
        for nm, A, B, move in (('piston 1 in too far forward', PAIRS[0][1], PAIRS[0][2], (1., 0, 0)), ('valve 7 in too far back', PAIRS[6][1], PAIRS[6][2], (-7., 0, 0)), ('eccentric rod bent 4 in inward', ['valvegear/eccentric rod'], ['rods/main rod', 'rods/guide yoke'], (0, 4., 0))):
            I = [i for q in A for i in S.take(q) if side(i) == 'right']; J = [j for q in B for j in S.take(q)]; d0 = least(I, J, ps, (FAR, '', ''))[0]; d1 = least(I, J, ps, (FAR, '', ''), plant=move)[0]; f = d1 < .05 < d0; good &= f; print(f'planted: {nm}: {d0:.3f} in before, {d1:.3f} after: {"found" if f else "NOT FOUND"}')
        I = [i for i in S.take('rods/main rod') if side(i) == 'right']; J = [j for j in S.take('valvegear/return crank') if side(j) == 'right']; g = [least(I, J, push(ps, (0, r, 0, 0, 0)), (FAR, '', ''))[0] for r in (-1, 0, 1)]; f = abs(g[0] - g[1]) > .2 and abs(g[2] - g[1]) > .2 and (g[0] - g[1]) * (g[2] - g[1]) < 0; good &= f; print(f'planted: main rod pushed {ROD} in out and in on its pin: {g[0]:.3f} {g[1]:.3f} {g[2]:.3f} to the return crank: {"found" if f else "NOT FOUND"}')
        I = [i for i in S.take('valvegear/combination lever') if side(i) == 'right']; J = [j for j in S.take('cylinders/liner of the valve crosshead guide') if side(j) == 'right']; q = []; mid = np.mean([S.mid[j][1] for j in J])
        for c in (0, 1):          # one liner of the guide .1 in too far in: new it must pass, only the worn lever may show it
            C.pop(('w', J[0]), None); y = solid(J[0]); C[J[0]] = y.translate((0, c * .1 * np.sign(mid - S.mid[J[0]][1]), 0)); q += [min(least(I, J, p_, (FAR, '', ''))[0] for p_ in P_) for P_ in ([ps], [push(ps, (0, 0, u, 0, 0)) for u in (-1, 1)])]; C[J[0]] = y; C.pop(('w', J[0]), None)
        f = q[1] > LEFT and q[2] > 0 and q[3] < LEFT; good &= f; print(f'planted: guide of the valve crosshead .1 in too narrow: as built new {q[0]:.3f}, worn {q[1]:.3f}; too narrow new {q[2]:.3f}, worn {q[3]:.3f}: {"found, and only by the worn lever" if f else "NOT FOUND"}')
        I = [i for i in S.take('cylinders/piston rod') if side(i) == 'right']; J = [j for j in S.take('cylinders/tail rod gland') if side(j) == 'right']; q = []; b = S.lo[J[0]]; t = S.hi[J[0]]; c = (b + t) / 2; tube = lambda r: m3.Manifold.cylinder(t[0] - b[0], r, r, 128).rotate((0, 90, 0)).translate((float(b[0]), float(c[1]), float(c[2])))
        for k in (0, 1):          # the gland's hole back at 3.8 in across: new it must pass, only the worn rod may show it
            C.pop(('w', J[0]), None); y = solid(J[0]); C[J[0]] = y + (tube(2.05) - tube(1.9)) if k else y; Q = [p_ for _, p_ in poses(0, -.377, [0, 180])]; q += [min(least(I, J, p_, (FAR, '', ''))[0] for p_ in P_) for P_ in (Q, [push(p_, (0, 0, u, v, 0), tail=True) for p_ in Q for u in (-1, 1) for v in (-1, 1)])]; C[J[0]] = y; C.pop(('w', J[0]), None)
        f = q[1] > LEFT and q[2] > .0625 and q[3] < LEFT; good &= f; print(f'planted: hole of the tail rod gland 3.8 in, not 4.0: as built new {q[0]:.3f}, worn {q[1]:.3f}; planted new {q[2]:.3f}, worn {q[3]:.3f}: {"found, and only by the worn rod" if f else "NOT FOUND"}')
        return 0 if good else 1
    gone = [q for nm, A, B, l in PAIRS for q in A + B if not S.take(q)]; assert not gone, f'no such pieces, so nothing would be measured: {gone}'
    W = [(nm, [i for q in A for i in S.take(q)], [j for q in B for j in S.take(q)], lim) for nm, A, B, lim in PAIRS]; res = {}
    lo, hi = np.array(S.lo), np.array(S.hi); up, dn = np.maximum(abs(lo[:, 1]), abs(hi[:, 1])), np.where(lo[:, 1] * hi[:, 1] < 0, 0, np.minimum(abs(lo[:, 1]), abs(hi[:, 1])))
    beside = [i for i in range(len(S.id)) if not S.node[i] and up[i] > 33 and dn[i] < 53 and lo[i, 0] < 130 and hi[i, 0] > -102 and lo[i, 2] < 52 and hi[i, 2] > 14]          # every piece that stands still where rods and cranks swing, whoever drew it
    W.append(('rods and cranks to all that stands beside the wheels', [i for q in ('rods/front side rod', 'rods/rear side rod', 'rods/main bush of side rod', 'rods/end bush of side rod', 'rods/knuckle pin nut', 'rods/knuckle pin lock nut', 'rods/main rod', 'rods/main rod stub bolt', 'valvegear/return crank', 'valvegear/eccentric rod', 'valvegear/eccentric pin castle nut') for i in S.take(q)], beside, .125)); print(len(beside), 'pieces stand beside the wheels:', ', '.join(sorted({S.id[i].split('#')[0] for i in beside}))[:1500], flush=True)
    def some(job):
        k, degs = job; arm = ARMS[k]; R = {}
        for deg, ps in poses(0, arm, degs):
            for nm, A, B, lim in W:
                if k and nm.startswith(('piston', 'crosshead', 'main rod')): continue          # the reverse does not move these
                for sd in ('right', 'left'):
                    I = [i for i in A if side(i) in (sd, 'both')]
                    for c, pw in cases(nm, I + B, ps):
                        cur = R.get((nm, sd), (FAR, '', '', None, None)); g = least(I, B, pw, cur[:3])
                        if g[0] < cur[0]: R[nm, sd] = (*g, deg, arm, c)
        return R
    def cases(nm, ids, ps):
        "the poses to measure in: as set up, or every different way the joints of these pieces can be pushed"
        if not a.worn: return [(None, ps)]
        N = sorted({S.node[i] for i in ids if S.node[i]}); seen = set(); o = []
        for c in __import__('itertools').product((-1, 1), repeat=5):
            q = push({n: ps[n] for n in N if n in ps}, c, brass='brass' in nm, tail=nm.startswith('tail rod')); h = b''.join(np.round(q[n], 6).tobytes() for n in N if n in q)
            if h not in seen: seen.add(h); o.append((c, q))
        return o
    global SOME; SOME = some; D = [360 * i / a.n for i in range(a.n)]; todo = [(k, D[i:i + 6]) for k in range(len(ARMS)) for i in range(0, a.n, 6)]
    for nm, A, B, lim in W: [solid(i) for i in A + B]
    if a.jobs > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(a.jobs) as P: parts = P.map(_some, todo, 1)
    else: parts = [some(q) for q in todo]
    for R in parts:
        for q, v in R.items():
            if v[0] < res.get(q, (FAR,))[0]: res[q] = v
    print(f'{len(ARMS)} settings of the reverse, {a.n} crank positions each', flush=True)
    for (nm, sd), v in list(res.items()):          # finer round the nearest place
        if v[3] is None: continue
        q = next(w for w in W if w[0] == nm); I = [i for i in q[1] if side(i) in (sd, 'both')]
        for deg, ps in poses(0, v[4], [v[3] + d for d in range(-4, 5)]):
            if a.worn: ps = push(ps, v[5], 'brass' in nm, nm.startswith('tail rod'))
            g = least(I, q[2], ps, res[nm, sd][:3])
            if g[0] < res[nm, sd][0]: res[nm, sd] = (*g, deg, v[4], v[5])
    out = []; ok = True
    for nm, A, B, lim in W:
        for sd in ('right', 'left'):
            v = res.get((nm, sd)); lm = LEFT if a.worn else lim; bad = v is not None and v[0] < lm; ok &= not bad
            out.append(dict(what=nm, side=sd, least_in=None if v is None else round(v[0], 3), limit=lm, pushed=None if v is None or v[5] is None else dict(zip(('wheels', 'rods', 'crosshead_side', 'crosshead_up', 'piston'), v[5])), between=[] if v is None else [v[1], v[2]], crank_deg=None if v is None else v[3], reverse=None if v is None else v[4], ok=not bad)); print(f'{nm}, {sd}: ' + (f'over {FAR} in everywhere' if v is None else f'{v[0]:.3f} in  ({v[1]} | {v[2]})  crank {v[3]:g}, reverse {v[4]}' + ('   TOO NEAR' if bad else '')))
    if a.worn:          # how much hangs on the assumed wear of the shoe
        global SHOE
        for o in out:
            if not o['what'].startswith('tail rod'): continue
            I = [i for i in S.take('cylinders/piston rod') if side(i) == o['side']]; J = [j for n in ('cylinders/front cylinder cover', 'cylinders/tail rod gland') for j in S.take(n) if side(j) == o['side']]; Q = [p_ for _, p_ in poses(0, -.377, range(0, 360, 45))]; keep = SHOE; lo_, hi_ = 0., 1.
            for _ in range(8): SHOE = (lo_ + hi_) / 2; g = min(least(I, J, push(p_, (0, 0, u, v, 0), tail=True), (FAR, '', ''))[0] for p_ in Q for u in (-1, 1) for v in (-1, 1)); lo_, hi_ = (SHOE, hi_) if g > .001 else (lo_, SHOE)
            SHOE = keep; o['held'] = TAIL_SAYS; o['shoe_wear_at_touch_in'] = round(lo_, 2); print(f"{o['what']}, {o['side']}: {TAIL_SAYS}; {o['least_in']:.3f} in left; it touches when the shoe is worn {lo_:.2f} in")
    red = [o for o in out if not o['ok']]; kn = [o for o in red if a.worn and o['what'] in KNOWN and tuple(q.split('#')[0] for q in o['between']) == KNOWN[o['what']][:2]]
    for o in kn: o['known'] = KNOWN[o['what']][2]; print(f"known finding, {o['side']}: {o['what']}: {o['known']}")
    more = [o for o in red if o not in kn]; nk, nm_ = len({o['what'] for o in kn}), len({o['what'] for o in more}); [print(f"NOT KNOWN, {o['side']}: {o['what']}: {' | '.join(o['between'])}") for o in more if a.worn]
    json.dump(dict(about='Least running clearances, solids against solids. Made by dense/gearcheck.py. Not built in metal.', known=len(kn), others=len(more), positions=a.n, reverse=ARMS, far=FAR, rows=out, ok=ok), open(os.path.join(HERE, 'gearcheck_worn.json' if a.worn else 'gearcheck.json'), 'w'), indent=1); print('gearcheck' + (', worn' if a.worn else '') + ': ' + ('clear' if ok else f'NOT PASSED: {nk} known finding, {nm_} others' if a.worn else 'TOO NEAR somewhere')); return 0 if ok else 1
if __name__ == '__main__': sys.exit(main())
