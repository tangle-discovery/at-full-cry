"""Turns the part modules into named, posed nodes. Each function returns a list of kit.Node; children are named by surface."""
import math
from kit import *
import params, gear, rods, piston, valve, gearparts as G, wheels, boiler, front, cylinders
THETA0 = 0.0
def setup(P):
    P.g = P.gear_K4s = gear.complete(P.gear_K4s); P.off = gear.centre_v(P.g)
    P.arm = gear.arm_for(P.g, P.g.fullFwd); return P
def both(P, f):
    """Build once for the right-hand side in local coordinates, mirror for the left with its own pose."""
    out = []
    for sd, th in (('R', THETA0), ('L', THETA0 + P.left_ahead)):          # left_ahead: +90 deg, the left crank leads running forward (machine.json, wheels_K4s.left_ahead)
        p = gear.pose(P.g, th, P.arm); out.append((sd, th, p))
    return out
def pair(P, name, make, place, doc=''):
    n0 = Node(name + '_R', doc=doc); make(n0); res = []
    for sd, th, p in both(P, None):
        (x, z, y), a = place(th, p); n = n0 if sd == 'R' else Node(name + '_L', doc=doc)
        n.pivot = (float(x), -y if sd == 'R' else y, float(z) + P.axle_z); n.rot = float(a); n.twin = None if sd == 'R' else name + '_R'; res.append(n)
    return res
def put(n, d, **kw):
    for k, v in d.items():
        for s in (v if isinstance(v, (list, tuple)) else [v]):
            if s is not None: n.add(k, s, **kw)
    return n
at = math.atan2
def quat(L):
    q = L.wrapped.Transformation().GetRotation(); return q.X(), q.Y(), q.Z(), q.W()
def n_rods(P):
    L = P.rods.main_len; c = P.crank; H = 40 if False else 0
    def mr(n): d = rods.main_rod(P); n.add('steel', d['rod'], .02, .2); [n.add('brass', s, .02, .2) for s in d['brass']]; [n.add('fit', s, .02, .25) for s in d['fit']]
    out = pair(P, 'mainrod', mr, lambda th, p: ((p.wx, P.g.cylZ, P.main_y), at(P.g.cylZ + c * math.sin(th), p.wx - c * math.cos(th))), 'wrist pin')
    d = rods.side_rods(P)
    def sf(n): n.add('steel', d['front'], .02, .2); [n.add('brass', s, .02, .2) for s in d['front_brass']]; [n.add('fit', s, .02, .25) for s in d['front_fit']]
    def sr(n): n.add('steel', d['rear'], .02, .2); [n.add('brass', s, .02, .2) for s in d['rear_brass']]; [n.add('fit', s, .02, .25) for s in d['rear_fit']]
    out += pair(P, 'siderod_front', sf, lambda th, p: ((c * math.cos(th), -c * math.sin(th), P.side_y), 0), 'main crank pin; translates only')
    out += pair(P, 'siderod_rear', sr, lambda th, p: ((c * math.cos(th) - P.rods.knuckle_from_main, -c * math.sin(th), P.side_y), 0), 'knuckle pin; translates only')
    return out
def n_piston(P):
    def f(n):
        b, r = piston.piston(P); n.add('head', b, .03, .15); [n.add('rings', q, .03, .15) for q in r]
        n.add('rod', piston.rod(P), .02, .2); n.add('nut', piston.nut(P)); s = piston.tail_shoe(P); n.add('shoe', s[0]); n.add('nut', s[1])
        x = piston.crosshead(P); n.add('xhd', x['body'], .03, .2); n.add('babbitt', x['tin']); n.add('pin', x['pin'], .02, .2); n.add('key', x['key'])
    return pair(P, 'piston', f, lambda th, p: ((p.wx, P.g.cylZ, P.main_y), 0), 'wrist pin; slides in x')
def n_valve(P):
    def f(n):
        d = valve.spool(P); [n.add('body', s, .02, .2) for s in d['body']]; [n.add('bull', s, .02, .15) for s in d['ci']]; [n.add('follower', s, .02, .2) for s in d['steel']]; [n.add('rings', s, .02, .15) for s in d['rings']]
        a, b, c = valve.spindle(P, P.off - P.cyl_x); n.add('spindle', a, .02, .2); n.add('xhd', b)
    return pair(P, 'valve', f, lambda th, p: ((P.cyl_x + p.v - P.off, P.g.valveZ, P.valve_y), 0), 'spool centre; slides in x')
def n_gear(P):
    g = P.g; out = []
    def mk(fn):
        def f(n):
            a, b, c = fn(P); n.add('steel', a, .02, .2); [n.add('bush', s, .02, .25) for s in b]; [n.add('pins', s, .02, .25) for s in c]
        return f
    A = lambda a, b: at(b[1] - a[1], b[0] - a[0])
    def ec(n): a, b = G.ecc_crank(P); n.add('steel', a, .02, .2); [n.add('pins', s, .02, .25) for s in b]
    n0 = pair(P, 'ecc_crank', ec, lambda th, p: ((0, 0, 0), -th), 'main axle centre'); out += n0
    out += pair(P, 'ecc_rod', mk(G.ecc_rod), lambda th, p: ((*p.E, P.gear_y), A(p.E, p.foot)), 'eccentric pin')
    out += pair(P, 'link', mk(G.link), lambda th, p: ((g.trX, g.trZ, P.gear_y), p.ph), 'trunnion')
    out += pair(P, 'die', lambda n: n.add('steel', G.die(P), .02, .2).add('bush', G.die_bush(P), .02, .25), lambda th, p: ((*p.D, P.gear_y), p.ph - math.asin(p.u / g.bar)), 'die pin')
    out += pair(P, 'radius_bar', mk(G.radius_bar), lambda th, p: ((*p.D, P.gear_y), A(p.D, p.T)), 'die pin')
    out += pair(P, 'comb_lever', mk(G.comb_lever), lambda th, p: ((*p.C, P.valve_y), -p.be), 'valve-spindle pin; hangs along -Z')
    out += pair(P, 'union_link', mk(G.union_link), lambda th, p: ((*p.W, P.union_y), A(p.W, p.F)), 'wrist-pin extension')
    out += pair(P, 'lift_link', mk(G.lift_link), lambda th, p: ((*p.P, P.gear_y), at(p.L[0] - p.P[0], p.P[1] - p.L[1])), 'lifting-arm pin; hangs along -Z')
    return out
def n_wheels(P):
    out = []; mp = dict(tyre='tyre', wheel_paint='centre', balance='balance', steel_ground='axle', steel_pin='pin')
    main = P.wheels.main_driver_index - 1
    for i, x in enumerate(P.drv_x):
        d, sp = wheels.driver(P, 'main' if i == main else 'side'); n = Node(f'wheels_drv{i + 1}', (x, 0, P.axle_z), 0, 'axle centre')
        for k, v in mp.items(): [n.add(v, s, .05 if k == 'tyre' else .04, .11 if k in ('tyre', 'wheel_paint') else .2) for s in d[k]]
        n.many('spokes', sp, [(0, 0, 0, *quat(Q)) for Q in d['spokes']], .06, .45)
        out.append(n)
    def ds(name, x, dia, jd, k): n = Node(name, (x, 0, dia / 2), 0, 'axle centre'); d = wheels.disc_set(P, dia, jd, k); [n.add(mp[q], s, .05, .17) for q, v in d.items() for s in v]; out.append(n)
    ds('wheels_trk1', P.trk_x[0], P.wheels.truck_d, 6.5, 'truck'); ds('wheels_trk2', P.trk_x[1], P.wheels.truck_d, 6.5, 'truck'); ds('wheels_trl', P.trl_x, P.wheels.trailer_d, 7.5, 'trl')
    for i, x in enumerate(P.tnd_x): ds(f'wheels_tnd{i + 1}', x, P.wheels.tender_d, 5.5, 'tnd')
    return out
def with_cut(n):
    """Mark a node symmetric about y = 0: the builder stores the left half once, mirrors it for the whole, and adds *_cut with its sectioned *_face."""
    n.sym = True; return [n]
def n_boiler(P):
    d = boiler.build(P); out = []; m = dict(boiler_plate='plate', jacket_band='band', fire_sheet='fireside', mud_ring='ring', cast_iron='door')
    for k in ('boiler_shell', 'firebox', 'backhead'):
        n = Node(k); [n.add(m.get(q, q), s, .06, .12) for q, v in d[k].items() for s in v]
        if k == 'boiler_shell': n.add('tubesheet', d['fts'], .06, .12)
        out += with_cut(n) if k != 'backhead' else [n]
    return out
def n_internals(P):
    I = boiler.internals(P); out = []
    b_ = P.boiler; n = Node('tubes'); n.many('steel', I['tubes'][0], I['tubes'][1], light=light_tube(b_.tube_od / 2, b_.tube_len + .4)); out.append(n)
    n = Node('flues'); n.many('steel', I['flues'][0], I['flues'][1], light=light_tube(b_.flue_od / 2, b_.tube_len + .4)); out.append(n)
    n = Node('fine_tube_ends', doc='bores and beads of the tube ends at both sheets'); n.many('tubes', None, I['tubes'][1], light=light_tube(b_.tube_od / 2 + .12, b_.tube_len + .6, 6, b_.tube_od / 2 - b_.tube_wall, 5)); n.many('flues', None, I['flues'][1], light=light_tube(b_.flue_od / 2 + .12, b_.tube_len + .6, 8, b_.flue_od / 2 - b_.flue_wall, 5)); out.append(n)
    n = Node('superheater'); [n.many('elements', s, I['elements'][1], .08, .9) for s in I['elements'][0]]
    h, els, br, cs = front.header(P); n.add('header', h, .06, .3); [n.add('ends', e, .08, .8) for e in els]; out.append(n)
    out.append(put(Node('steam_pipes'), dict(pipe=br, casing=cs), tol=.06, ang=.25))
    n = Node('dry_pipe'); [n.add('steel', s, .06, .3) for s in I['dry_pipe']]; out.append(n)
    n = Node('throttle'); [n.add('cast', s, .05, .25) for s in I['throttle']]; out.append(n)
    n = Node('dome'); [n.add('plate', s, .05, .15) for s in I['dome']]; [n.add('jacket', s, .05, .12) for s in I['dome_jacket']]; out += with_cut(n)
    b, pts, sd = boiler.grate(P); n = Node('grate'); n.many('bars', b, pts, .1, .6); [n.add('frame', s) for s in sd]; out.append(n)
    tb, br, a, bl = boiler.arch(P); n = Node('brick_arch', (0, 0, 0)); [n.add('tubes', s, .06, .5) for s in tb]
    for y, w, o in br: n.add('brick', Pos(o[0], y, o[1]) * Rot(0, -math.degrees(a), 0) * Box(bl, w, 4.5), .2)
    out.append(n); return out
def n_front(P):
    s = front.smokebox(P); n = Node('smokebox'); m = dict(shell='shell', frame='ring', front='front', fittings='fittings', plates='plates'); [n.add(m[k], q, .06, .12) for k, v in s.items() if k != 'fittings' for q in v]; out = with_cut(n); f = Node('smokebox_fittings'); [f.add('dogs', q) for q in s['fittings']]; out.append(f)
    e, o = front.stack(P); n = Node('stack'); n.add('extension', e, .05, .14); n.add('cast', o, .05, .14); out += with_cut(n)
    t, pr, pp, info = front.nozzle(P); n = Node('nozzle', (P.stack_x, 0, info['top']), 0, 'tip centre'); f = lambda s: mv(s, -P.stack_x, 0, -info['top']); n.add('tip', f(t), .03, .15); [n.add('projections', f(q)) for q in pr]; n.add('stand', f(pp), .04, .2); out.append(n); return out
def n_cyl(P):
    d = cylinders.side(P); h = cylinders.heads(P); n = Node('cylinders')
    for s in d['cast']: n.add('cast', s, .05, .16)
    for s in d['bush']: n.add('bore', s, .03, .12)
    for k, m in (('cast', 'heads'), ('ground', 'gland'), ('jack', 'jacket')):
        for s in h[k]: n.add(m, s, .04, .14)
    n.parts[-2]['shape'] = n.parts[-2]['shape'] - d['cast'][0]          # planished casing, trimmed where the casting comes through
    nut = rods.hexnut('x', 1.8, -1.2, 0, (0, 0)); f = Node('fine_cylinder_nuts'); f.many('nuts', nut, [(x, y * s, z) for x, y, z in h['nuts'] for s in (1, -1)], .1, .6)
    # stepped section of the right cylinder: outside of the bore plane removed below, outside of the valve plane removed above
    c = Node('cylinder_R_section', doc='right cylinder cut on the bore and valve planes; piston_R and valve_R work inside it'); zm = P.cyl_z + (P.g.valveZ - P.g.cylZ) * .55
    keep = lambda s: common(flip(s), box(-900, 900, -P.main_y, 0, -10, zm)).fuse(common(flip(s), box(-900, 900, -P.valve_y, 0, zm, 200)))
    for k, v in (('cast', d['cast']), ('bore', d['bush']), ('heads', h['cast']), ('gland', h['ground'])):
        for s in v:
            q = keep(s)
            if len(q.solids()): c.add(k, q, .05); c.parts[-1]['planes'] = (-P.main_y, -P.valve_y)
    return with_cut(n) + [c, f]
GROUPS = [n_rods, n_piston, n_valve, n_gear, n_wheels, n_boiler, n_internals, n_front, n_cyl]
try:
    from assembly2 import GROUPS2; GROUPS += GROUPS2
except ImportError: pass

def place_right(P, name, th, arm):
    """(x, y, z, angle) of a right-hand moving part at crank angle th and lifting-arm angle arm; angle turns +X toward +Z."""
    g = P.g; p = gear.pose(g, th, arm); c = P.crank; a2 = math.atan2; H = P.axle_z
    x, z, y, a = {'mainrod_R': lambda: (p.wx, g.cylZ, P.main_y, a2(g.cylZ + c * math.sin(th), p.wx - c * math.cos(th))), 'siderod_front_R': lambda: (c * math.cos(th), -c * math.sin(th), P.side_y, 0), 'siderod_rear_R': lambda: (c * math.cos(th) - P.rods.knuckle_from_main, -c * math.sin(th), P.side_y, 0),
        'piston_R': lambda: (p.wx, g.cylZ, P.main_y, 0), 'valve_R': lambda: (P.cyl_x + p.v - P.off, g.valveZ, P.valve_y, 0), 'ecc_crank_R': lambda: (0, 0, 0, -th), 'ecc_rod_R': lambda: (*p.E, P.gear_y, a2(p.foot[1] - p.E[1], p.foot[0] - p.E[0])), 'link_R': lambda: (g.trX, g.trZ, P.gear_y, p.ph), 'die_R': lambda: (*p.D, P.gear_y, p.ph - math.asin(p.u / g.bar)),
        'radius_bar_R': lambda: (*p.D, P.gear_y, a2(p.T[1] - p.D[1], p.T[0] - p.D[0])), 'comb_lever_R': lambda: (*p.C, P.valve_y, -p.be), 'union_link_R': lambda: (*p.W, P.union_y, a2(p.F[1] - p.W[1], p.F[0] - p.W[0])), 'lift_link_R': lambda: (*p.P, P.gear_y, a2(p.L[0] - p.P[0], p.P[1] - p.L[1]))}[name]()
    return float(x), -float(y), float(z) + H, float(a)
def at_pose(s, xyza): x, y, z, a = xyza; return Pos(x, y, z) * Rot(0, -math.degrees(a), 0) * s
