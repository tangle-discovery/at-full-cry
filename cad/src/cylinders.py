"""Half-saddle cylinder castings with inside-admission valve chest: RAG July 1914 p346."""
from kit import *
from rods import hexnut
def side(P):
    """Left-hand casting (y > 0) in world coordinates; right is its mirror."""
    C = P.cylinder_K4s; b = P.cylinder.bore / 2; x = P.cyl_x; y = P.cyl_y; z = P.cyl_z; vy = P.valve_y; vz = P.axle_z + P.gear_K4s.valveZ; h = P.cylinder.stroke / 2 + 6; ro = b + C.bushing + C.wall
    vb = C.valve_bush_od / 2; vo = vb + 1.375; vh = C.chest_half_len; zs = P.sz; rs = P.front_end.smokebox_id / 2 + P.boiler_K4s.plate_smokebox + .05; H = C.saddle_half
    barrel = cyl('x', ro, x - h, x + h, (y, z)) + cyl('x', ro + 1.3, x - h, x - h + 1.6, (y, z)) + cyl('x', ro + 1.3, x + h - 1.6, x + h, (y, z))
    chest = cyl('x', vo, x - vh, x + vh, (vy, vz)) + cyl('x', vo + 1, x - vh, x - vh + 1.5, (vy, vz)) + cyl('x', vo + 1, x + vh - 1.5, x + vh, (vy, vz))
    neck = prism([(y - ro + 2, z), (vy - vo + .4, vz), (vy + vo - .3, vz), (y + ro - .4, z)], x - 18, x + 18, 'YZ')
    sad = prism([(0, zs - 30), (30.5, zs - 30), (30.5, vz + 6.5, 4), (vy, vz + vo - .5), (vy, vz), (y - 6, z + 5), (24, z + 8, 2), (7.5, z + 8), (0, z + 8)], x - H, x + H, 'YZ')
    solid = fuse(barrel, chest, neck, sad) - cyl('x', rs, x - 40, x + 40, (0, zs))
    pad = box(x - 18, x + 18, 24, 26, z - 6, z + 6) + box(x - 18, x + 18, 24, y - ro + 3, z - 1, z + 6)
    solid = solid + pad
    # hollows
    cav = prism([(2.2, zs - 28), (28.5, zs - 28), (28.5, vz + 2, 3), (vy - vo - 1.6, vz + 2, 1), (vy - vo - 1.6, vz - 7, 2), (22, z + 11.5, 2), (2.2, z + 11.5)], x - H + 2.25, x + H - 2.25, 'YZ') - cyl('x', rs + 2.0, x - 40, x + 40, (0, zs))
    exh = [sweep([(x + s * C.exhaust_from_centre, vy - vb, vz), (x + s * 13, 24, vz - 4), (x + s * 3, 7, z + 17), (x, 5, zs - rs - 3)], 4.4, bend=9) for s in (1, -1)]
    wall = [sweep([(x + s * C.exhaust_from_centre, vy - vb - 1.2, vz), (x + s * 13, 24, vz - 4), (x + s * 3, 7, z + 17), (x, 5, zs - rs - 1.2)], 5.4, bend=9) for s in (1, -1)]
    solid = fuse(solid - cav, *[w & box(x - H, x + H, 1, vy, z, 120) for w in wall]) - fuse(*exh) - cyl('x', rs, x - 40, x + 40, (0, zs))
    solid = solid - cyl('x', b + C.bushing, x - 60, x + 60, (y, z)) - cyl('x', vb, x - 60, x + 60, (vy, vz))
    # steam chest between the bushes and the inlet on top, annular ports, port passages, exhaust ends
    solid = solid - cyl('x', 8.1, x - C.steam_chest_half, x + C.steam_chest_half, (vy, vz)) - cyl('z', 3.6, vz, vz + 20, (x, vy - 1.0))
    p0, pw = C.port_from_centre, C.port_w
    for s in (1, -1):
        a = x + s * (p0 + pw / 2); solid = solid - cyl('x', vb + 1.0, a - pw / 2, a + pw / 2, (vy, vz)) - cyl('x', vb + .75, x + s * 16.6, x + s * 22.5, (vy, vz))
        t = x + s * (h - 3.4); lo = z + b - 1.0
        pas = Part(Solid.make_loft([Wire.make_polygon([(a - pw / 2, vy - 5, vz - 5), (a + pw / 2, vy - 5, vz - 5), (a + pw / 2, vy + 4, vz - 5), (a - pw / 2, vy + 4, vz - 5)]), Wire.make_polygon([(t - 1, y - 6, lo), (t + 1, y - 6, lo), (t + 1, y + 6, lo), (t - 1, y + 6, lo)])], True).wrapped); solid = solid - pas
    bush = pipe('x', b + C.bushing, b, x - h, x + h, (y, z))
    for s in (1, -1): bush = bush - box(x + s * (h - 3.4) - 1, x + s * (h - 3.4) + 1, y - 6, y + 6, z + 5, z + b + 2) - pipe('x', b + .25, b - 1, x + s * (h - 4.6), x + s * h, (y, z))
    vbs = []
    for s in (1, -1):
        v = pipe('x', vb, P.valve.dia / 2 + .02, x + s * 7, x + s * 23.2, (vy, vz)); e = P.valve_K4s.len_between_rings / 2 + P.valve.lap
        v = v - fuse(*[Pos(0, vy, vz) * Rot(45 * i, 0, 0) * box(x + s * e, x + s * (e + P.valve.port_width), -2.1, 2.1, 5, 8) for i in range(8)]); vbs.append(v)
    # inlet elbow of the outside steam pipe, seated on the chest
    pp = pipe('z', 5.0, 3.6, vz + vo - 1.5, vz + vo + 4, (x, vy - 1.0)) + pipe('z', 7.0, 3.6, vz + vo + 3, vz + vo + 4.4, (x, vy - 1.0))
    return dict(cast=[solid + (pp - cyl('x', vo - .3, x - 20, x + 20, (vy, vz)))], bush=[bush] + vbs)
def heads(P):
    C = P.cylinder_K4s; b = P.cylinder.bore / 2; x = P.cyl_x; y = P.cyl_y; z = P.cyl_z; h = P.cylinder.stroke / 2 + 6; R = b + C.bushing + C.wall + 1.3; vy = P.valve_y; vz = P.axle_z + P.gear_K4s.valveZ; vh = C.chest_half_len; r = P.cylinder.rod_d / 2; out = dict(cast=[], ground=[], nuts=[], studs=[], jack=[])
    # heads follow the piston: the back head bulges in under the umbrella, the front one is dished out to clear hub and nut
    import piston as pis
    K = P.piston_K4s; ra = P.rods.main_len + pis.tip_x(P) + P.rod_B - K.hub_from_face; c0 = P.rods.main_len + P.crank - math.hypot(0, 0); C0 = .375        # striking clearance at each dead centre
    F0 = ra + P.crank + K.rim_w + C0 - x; B0 = x - (ra - P.crank - C0); nutx = ra + P.crank + K.hub_from_face + 6.8 + .5 - x
    hr1, hr2 = r + .03, K.tail_d / 2 + .03; q = lambda s, a, rr, *f: (x + s * a, rr, *f)
    back = rev([q(-1, h, R), q(-1, h + 1.125, R, .2), q(-1, h + 1.3, 13.6, .5), q(-1, h + 1.9, 9.0, 1), q(-1, h + 2.2, 6.8, .1), q(-1, h + 2.2, hr1), q(-1, B0 - 1.9, hr1), q(-1, B0 - 1.9, 4.4, .5), q(-1, B0, 11.3, 1), q(-1, B0, b - .05, .2), q(-1, h, b - .02)], 'x', (y, z)) - rev([q(-1, h + .9, 5.6), q(-1, h + .9, 8.2), q(-1, B0 + 2.2, 11.6), q(-1, B0 - .6, 5.6)], 'x', (y, z))
    front_ = rev([q(1, h, R), q(1, h + 1.125, R, .2), q(1, h + 1.3, 12.6, .5), q(1, nutx + 1.0, 7.0, 1), q(1, nutx + 5.6, 5.8, .5), q(1, nutx + 5.6, hr2), q(1, nutx, hr2), q(1, nutx, 4.4, .3), q(1, F0 + 3.6, 4.7, .5), q(1, F0 + 2.6, 5.9, .8), q(1, F0, 11.6, .8), q(1, F0, b - .05, .2), q(1, h, b - .02)], 'x', (y, z))
    out['cast'] += [back, front_]; fx = nutx + 5.6
    out['ground'] += [pipe('x', 5.2, hr1, x - (h + 3.4), x - (h + 2.2), (y, z)), pipe('x', 5.2, hr2, x + fx, x + fx + 1.5, (y, z))]          # short gland: the crosshead collar stops 1 in from it
    out['clear'] = (F0, B0)
    n = C.head_bolts; rb = C.head_bolt_circle / 2 + P.db / 2
    for s in (-1, 1): out['nuts'] += [(x + s * (h + (2.42 if s > 0 else 1.22)), y + rb * math.cos(2 * math.pi * (i + .5) / n), z + rb * math.sin(2 * math.pi * (i + .5) / n)) for i in range(n)]
    vo = C.valve_bush_od / 2 + 2.375
    for s in (-1, 1):
        cap = [(vh + 1.1, 5.6, .6), (vh + 4.5, 3.2, .6), (vh + 6.5, 3.2), (vh + 6.5, 1.33), (vh, 1.33)] if s > 0 else [(vh + 1.1, 5.6), (vh - 1.3, 4.8), (vh - 1.3, 1.33), (vh - 4, 1.33), (vh - 4, 2.7), (vh - 2.3, 3.2), (vh - 2.3, 5.4), (vh, 6.2)]          # the back head is dished in to clear the valve crosshead at the end of its stroke
        out['cast'].append(rev([(x + s * vh, vo), (x + s * (vh + 1), vo, .2)] + [(x + s * u, *v) for u, *v in cap], 'x', (vy, vz)))
        out['nuts'] += [(x + s * (vh + (2.24 if s > 0 else 1.04)), vy + 8.2 * math.cos(2 * math.pi * (i + .5) / 12), vz + 8.2 * math.sin(2 * math.pi * (i + .5) / 12)) for i in range(12)]
    # planished casing wrapped round the barrel and up to the chest, as in the photograph
    ro = b + C.bushing + C.wall + 1.5; th = math.radians(200)
    hull = lambda d: fuse(cyl('x', ro + d, x - 18, x + 18, (y, z)), cyl('x', vo - .6 + d, x - 18, x + 18, (vy, vz)), prism([(y + 3, z + ro + d - .0), (y + ro + d - .02, z + 1), (vy + vo - .6 + d - .02, vz - .5), (vy, vz)], x - 18, x + 18, 'YZ'))
    out['jack'] = [(hull(.12) - hull(0)) - box(x - 30, x + 30, 0, y - 4, 0, 200) - cyl('z', 7.2, vz, vz + 20, (x, vy - 1.0)) , cyl('y', 3.2, vy + 5.0, vy + vo + .5, (x, vz)) ]
    # tail-rod guard tube
    t0 = x + fx + 1.5; t1 = P.rods.main_len + P.crank + 6.625 + P.rod_A + 3
    out['cast'].append(pipe('x', 3.4, 2.7, t0, t1, (y, z)) + cyl('x', 3.9, t1, t1 + .8, (y, z)) + pipe('x', 5.2, 2.7, t0, t0 + 1, (y, z)))
    return out
