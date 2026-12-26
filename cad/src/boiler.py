"""Belpaire boiler: RAG July 1914 pp 344-345. World coordinates (main axle x = 0, rail z = 0)."""
from kit import *
def prof(P):
    B = P.boiler_K4s; s = P.boiler.dome_course_od / 89; x0 = P.roof_x1; L = P.fts_x - x0; k = L / (B.dome_course_len + B.second_course_len + B.third_course_len - 14)
    a = x0 + B.dome_course_len; f = P.fts_x + 9; b = min(a + B.second_course_len, f - 40)
    ro0 = P.boiler.dome_course_od / 2; ro1 = B.second_front_od / 2; ro2 = P.boiler.front_course_id / 2 + B.plate_barrel; bot = P.bz - ro0
    return [(x0, ro0, B.plate_dome), (a, ro0, B.plate_dome), (b, ro1, B.plate_barrel), (f, ro2, B.plate_barrel)], bot
def circ(x, r, zc, n=0): return Wire(Edge.make_circle(r, Plane((x, 0, zc), x_dir=(0, 1, 0), z_dir=(1, 0, 0))))
def tubeloft(secs): return fuse([Part(Solid.make_loft([circ(*a), circ(*b)], True).wrapped) for a, b in zip(secs, secs[1:])])
def barrel(P, off0, off1):
    """Shell between radial offsets off0 (inner) and off1 (outer) from the plate's outside; bottom line stays level."""
    S, bot = prof(P); f = lambda o, e: [(x + e * (1 if i == len(S) - 1 else -1 if i == 0 else 0), r + (o if o is not None else -t), bot + r) for i, (x, r, t) in enumerate(S)]
    return tubeloft(f(off1, 0)) - tubeloft(f(off0, .5))
def belp(P, x, d):
    """Outside section of the wrapper at x grown by d: 16 ft R roof, 6 in corners, side sheets easing out to the mud ring."""
    B = P.boiler_K4s; t = (x - P.roof_x0) / (P.roof_x1 - P.roof_x0); zt = P.bz + B.roof_back_z + t * (B.roof_front_z - B.roof_back_z) + d; R = B.roof_R + d; w = B.side_half_width_top + d; rc = 6 + d * .7
    wb = P.boiler.firebox_w / 2 + B.side_sheet + B.water_space + B.wrapper + d; zb = 40.0
    zr = zt - R; import math as m
    cx = w - rc; cz = zr + m.sqrt((R - rc) ** 2 - cx ** 2); ta = m.atan2(cz - zr, cx); p1 = (R * m.cos(ta), zr + R * m.sin(ta)); am = (ta) / 2; p2 = (cx + rc * m.cos(am), cz + rc * m.sin(am)); p3 = (w, cz)
    zm = P.bz + 2; V = lambda q, s=1: (x, s * q[0], q[1]); low = (wb, zb); mid = (wb - .7 + .0, zm - 4)
    side = lambda s: Edge.make_spline([V(p3, s), V((w + 1.6, (cz + zm) / 2 + 3), s), V(mid, s), V((wb - .1, 85), s), V(low, s)], [(0, 0, -1), (0, s * 0.02, -1)])
    return Wire([Edge.make_three_point_arc(V(p1), (x, 0, zt), V(p1, -1)), Edge.make_three_point_arc(V(p1, -1), V(p2, -1), V(p3, -1)), side(-1), Edge.make_line(V(low, -1), V(low)), side(1), Edge.make_three_point_arc(V(p3), V(p2), V(p1))])
def back_x(P, q):
    """Outside line of the back head at height q above the boiler axis: 23 in of slope from the mud ring to the roof."""
    B = P.boiler_K4s; return P.ring_x0 + B.backhead_slope * (q - B.ring_back_z) / (B.roof_back_z - B.ring_back_z)
def flange_line(P, t, x, d):
    """Height at x of the sloping joint between side sheet and throat, moved out by d."""
    return P.bz + t[1] + t[2] * (x - P.bts_x - t[0] - d * math.hypot(1, t[2]) / t[2])
def fbpoly(P, d):
    """Side elevation of the outside of the firebox grown by d: the front edge slopes from the roof front down to the mud ring and so clears the rear drivers."""
    B = P.boiler_K4s; z = P.bz; f = lambda x: flange_line(P, B.throat_outer, x, d)
    return [(P.ring_x0 - d, z + B.ring_back_z), (P.roof_x0 - d, z + 80), (P.roof_x1, z + 80), (P.roof_x1, f(P.roof_x1)), (P.ring_x1 + d, max(f(P.ring_x1 + d), z + B.ring_front_z + .5)), (P.ring_x1 + d, z + B.ring_front_z)]
def wrapsolid(P, d):
    """Side sheets and roof, joined to the lower half of the dome course, which is carried back round to the throat."""
    w = Part(Solid.make_loft([belp(P, P.ring_x0 - 8, d), belp(P, P.roof_x1, d)], True).wrapped) & prism(fbpoly(P, d), -60, 60); B = P.boiler_K4s
    r = P.boiler.dome_course_od / 2 + (d if d > -.1 else d - B.plate_dome + B.wrapper); x0 = P.bts_x - 37.5
    return w + (cyl('x', r, x0, P.roof_x1, (0, P.bz)) & box(x0 - 1, P.roof_x1 + 1, -60, 60, 0, P.bz - 2))
def inner(P, d):
    """Firebox (fire side = d 0): crown 14 ft R, side sheets, combustion chamber floor, sloping door sheet. The sides follow the wrapper at the printed water space."""
    B = P.boiler_K4s; W = P.boiler.firebox_w / 2; z = P.bz; xb = P.bts_x + d
    def sec(x):
        t = (x - P.roof_x0) / (P.bts_x - P.roof_x0); zt = z + B.crown_back_z + t * (B.crown_front_z - B.crown_back_z) + d; w = W - 2.6 + d; wb = W + d; R = B.crown_R + d; rc = 5 + d; zr = zt - R; cx = w - rc; cz = zr + math.sqrt((R - rc) ** 2 - cx ** 2); ta = math.atan2(cz - zr, cx)
        p1 = (R * math.cos(ta), zr + R * math.sin(ta)); p2 = (cx + rc * math.cos(ta / 2), cz + rc * math.sin(ta / 2)); p3 = (w, cz); V = lambda q, s=1: (x, s * q[0], q[1]); low = (wb, 40)
        side = lambda s: Edge.make_spline([V(p3, s), V((W - .75 + d, z - 3), s), V((W - .2 + d, z - 20), s), V(low, s)], [(0, s * .22, -1), (0, 0, -1)])
        return Wire([Edge.make_three_point_arc(V(p1), (x, 0, zt), V(p1, -1)), Edge.make_three_point_arc(V(p1, -1), V(p2, -1), V(p3, -1)), side(-1), Edge.make_line(V(low, -1), V(low)), side(1), Edge.make_three_point_arc(V(p3), V(p2), V(p1))])
    s = Part(Solid.make_loft([sec(P.ring_x0), sec(P.bts_x + 2)], True).wrapped)
    fl = z - B.chamber_floor; xi = P.ring_x1 - 5.7 + d; f = lambda x: flange_line(P, B.throat_inner, x, d); x0 = P.bts_x - 41
    s = s & prism([(back_x(P, B.ring_back_z - 1) + 5.7 - d, z + B.ring_back_z - 1), (back_x(P, 60) + 5.7 - d, z + 60), (xb, z + 60), (xb, f(xb)), (xi, max(f(xi), z + B.ring_front_z - .5)), (xi, z + B.ring_front_z - 1)], -70, 70)
    return s + (cyl('x', B.chamber_R + d, x0, xb, (0, z - B.chamber_drop)) & box(x0 - 1, xb + 1, -60, 60, fl - d, f(xb) + 2))          # combustion chamber: round, with a flat floor
def build(P):
    B = P.boiler_K4s; b = P.boiler; z = P.bz; S, bot = prof(P); Lg = B.lagging; out = {}
    plate = barrel(P, None, 0)
    lag = barrel(P, .02, Lg); jk = barrel(P, Lg, Lg + .1)
    dome_h = P.bz + b.dome_course_od / 2; dx = P.dome_x; dr = B.dome_d / 2
    hole = cyl('z', dr - 1.0, dome_h - 6, dome_h + 6, (dx, 0)); plate = plate - hole; big = cyl('z', dr + 4.1, dome_h - 4, dome_h + 6, (dx, 0)) + cyl('x', 60, P.fts_x + 2.9, P.fts_x + 30, (0, P.sz)); lag = lag - big; jk = jk - big          # lagging stops at the smokebox liner
    straps = [rev([(x - 1.2, r), (x + 1.2, r), (x + 1.2, r + .12), (x - 1.2, r + .12)], 'x', (0, bot + rr)) for x, r, rr in [(S[1][0], S[1][1] + Lg + .08, S[1][1]), (S[2][0], S[2][1] + Lg + .08, S[2][1]), (S[3][0] - 6.4, S[3][1] + .046 + Lg + .08, S[3][1])]]
    straps += [(Part(Solid.make_loft([belp(P, x - 1.2, Lg + .22), belp(P, x + 1.2, Lg + .22)], True).wrapped) - Part(Solid.make_loft([belp(P, x - 1.3, Lg + .1), belp(P, x + 1.3, Lg + .1)], True).wrapped)) & box(x - 2, x + 2, -70, 70, 91, 200) for x in P.trim_K4s.firebox_band_x]          # over the Belpaire jacket, down to the running board
    zf = P.sz; holes = lambda x: [cyl('x', b.tube_od / 2 - .02, x - 2, x + 2, (y, zf + q)) for y, q in P.tubes] + [cyl('x', b.flue_od / 2 - .02, x - 2, x + 2, (y, zf + q)) for y, q in P.flues]          # every tube and flue hole
    fts = cyl('x', b.front_course_id / 2 - .02, P.fts_x - .25, P.fts_x + .25, (0, bot + S[3][1])).cut(*holes(P.fts_x), cyl('x', B.dry_pipe_id / 2 + .3, P.fts_x - 1, P.fts_x + 1, (0, zf + B.dry_pipe_z)))
    out['boiler_shell'] = dict(boiler_plate=[plate], lagging=[lag], jacket=[jk], jacket_band=straps)
    out['fts'] = fts
    # outer firebox
    W0 = wrapsolid(P, 0); Wi = wrapsolid(P, -B.wrapper) ; wrap = W0 - Wi - box(P.ring_x0 - 40, P.ring_x1 + 40, -60, 60, 0, 0) if False else W0 - Wi
    slope = lambda q0, q1, k=.3: prism([(back_x(P, q0) - k, z + q0), (back_x(P, q1) - k, z + q1), (back_x(P, q1) + .1, z + q1), (back_x(P, q0) + .1, z + q0)], -60, 60)
    bh = slope(B.ring_back_z, 60) & W0
    wrap = wrap - slope(B.ring_back_z - 9, 90, 40)
    cutb = common(prism([(P.ring_x0 - 30, 30), (P.ring_x0 - 30, z + B.ring_back_z), (P.ring_x1 + 20, z + B.ring_front_z - 2.4), (P.ring_x1 + 20, 30)], -70, 70), box(-900, 900, -70, 70, 0, 200))
    I0, I1 = inner(P, 0), inner(P, B.side_sheet); fb = I1 - I0; wrap = wrap - cutb
    fb = fb - box(P.bts_x, P.bts_x + 5, -70, 70, 30, 200) - cutb
    s = lambda x: z + B.ring_back_z + (x - P.ring_x0) / B.ring_len * (B.ring_front_z - B.ring_back_z)
    slab = prism([(P.ring_x0 - 10, s(P.ring_x0 - 10)), (P.ring_x1 + 10, s(P.ring_x1 + 10)), (P.ring_x1 + 10, s(P.ring_x1 + 10) + 3.5), (P.ring_x0 - 10, s(P.ring_x0 - 10) + 3.5)], -60, 60)
    ring = (wrapsolid(P, -B.wrapper - .01) & slab) - inner(P, B.side_sheet + .01) - slope(B.ring_back_z - 9, 90, 40)
    bts = (I1 & box(P.bts_x - .25, P.bts_x + .25, -60, 60, 30, 200)).cut(*holes(P.bts_x))
    door = lambda r, a, c: Pos(P.ring_x0 + 8.8, 0, z - 19) * Rot(0, -math.degrees(math.atan2(B.backhead_slope, B.roof_back_z - B.ring_back_z)) + 0, 0) * cyl('x', r, a, c)
    dh = door(8.5, -14, 12); bh = bh - dh; fb = fb - dh; dring = door(9.2, -4.6, 1.2) - dh
    jw = wrapsolid(P, Lg + .1) - wrapsolid(P, Lg); jw = jw - box(P.ring_x0 - 9, P.roof_x0 + 6, -70, 70, 40, 200) - box(-400, 0, -70, 70, 30, z - 33)
    lw = wrapsolid(P, Lg - .01) - wrapsolid(P, .01); lw = lw - box(P.ring_x0 - 9, P.roof_x0 + 6, -70, 70, 40, 200) - box(-400, 0, -70, 70, 30, z - 33)
    # sloping connection from Belpaire shoulders to the round dome course, jacket only
    sh = shoulder(P, Lg)
    out['firebox'] = dict(boiler_plate=[wrap], fire_sheet=[fb, bts], mud_ring=[ring], lagging=[lw], jacket=[jw, sh])
    out['bts'] = bts
    fd = [door(9.6, -5.6, -4.7) & box(-900, 0, 0.15, 30, 0, 200), door(9.6, -5.6, -4.7) & box(-900, 0, -30, -.15, 0, 200)]
    out['backhead'] = dict(boiler_plate=[bh, dring], cast_iron=fd)
    return out
def shoulder(P, Lg):
    """Ruled skin from the wrapper section to the dome-course circle."""
    x0, x1 = P.roof_x1 - .3, P.roof_x1 + 13; w = belp(P, P.roof_x1, Lg + .1); r = P.boiler.dome_course_od / 2 + Lg + .1; n = 72; A = []; C = []
    es = w.edges(); import numpy as np
    pts = np.array([[*(w.position_at(i / 2000))] for i in range(2000)])[:, 1:]; an = np.arctan2(pts[:, 1] - P.bz, pts[:, 0])
    for i in range(n):
        t = -.15 * math.pi + 1.3 * math.pi * i / (n - 1); j = np.argmin(np.abs(np.angle(np.exp(1j * (an - t))))); A.append((x0, *pts[j])); C.append((x1, r * math.cos(t), P.bz + r * math.sin(t)))
    k = .12; Ai = [(x, y * (1 - .003), P.bz + (q - P.bz) * (1 - .003)) for x, y, q in A]; Ci = [(x, y * (1 - .003), P.bz + (q - P.bz) * (1 - .003)) for x, y, q in C]
    w1 = Wire([Edge.make_spline(A), Edge.make_line(A[-1], Ai[-1]), Edge.make_spline(Ai[::-1]), Edge.make_line(Ai[0], A[0])]); w2 = Wire([Edge.make_spline(C), Edge.make_line(C[-1], Ci[-1]), Edge.make_spline(Ci[::-1]), Edge.make_line(Ci[0], C[0])])
    return Part(Solid.make_loft([w1, w2], True).wrapped)
def internals(P):
    """Tubes and flues as instanced tubes, dry pipe, throttle, dome, grate, arch, superheater."""
    B = P.boiler_K4s; b = P.boiler; L = b.tube_len; z = P.bz; S, bot = prof(P); out = {}
    zf = P.sz                                                            # tube bundle is square to both sheets, set out from the smokebox axis
    t = pipe('x', b.tube_od / 2, b.tube_od / 2 - b.tube_wall, 0, L + .4); f = pipe('x', b.flue_od / 2, b.flue_od / 2 - b.flue_wall, 0, L + .4)
    out['tubes'] = (t, [(P.bts_x - .2, y, zf + q) for y, q in P.tubes]); out['flues'] = (f, [(P.bts_x - .2, y, zf + q) for y, q in P.flues])
    # Schmidt element: four 1 1/2 in passes, return bends 2 ft from the firebox end and in the smokebox
    r = .75; o = 1.05; Le = L - 24
    el = [cyl('x', r, 24, L + 6, (sy * o, sz * o)) for sy in (1, -1) for sz in (1, -1)] + [sweep([(24, sy * o, o), (22.2, sy * o, o), (22.2, sy * o, -o), (24, sy * o, -o)], r, bend=1.0) for sy in (1, -1)]
    out['elements'] = (el, [(P.bts_x, y, zf + q) for y, q in P.flues])
    zd = zf + B.dry_pipe_z; dz = P.bz + b.dome_course_od / 2; dx = P.dome_x
    ri = B.dry_pipe_id / 2
    out['dry_pipe'] = [sweep([(dx, 0, dz + 1), (dx, 0, zd + (z - z)), (P.fts_x + 2, 0, zd)], ri + .3, ri, bend=9), pipe('x', 7, ri + .2, P.fts_x - 1.4, P.fts_x - .3, (0, zd))]
    out['throttle'] = [cyl('z', 6.6, dz + .5, dz + 1.7, (dx, 0)) - cyl('z', ri, dz - 2, dz + 3, (dx, 0)), cyl('z', 5.6, dz + 1.75, dz + 2.6, (dx, 0)) + cyl('z', 4.9, dz + 4, dz + 4.8, (dx, 0)) + cyl('z', .8, dz - 8, dz + 5.4, (dx, 0)), pipe('z', 6.2, 5.0, dz + 1.7, dz + 4, (dx, 0)) - box(dx - 8, dx + 8, -2, 2, dz + 1.9, dz + 3.8) - box(dx - 2, dx + 2, -8, 8, dz + 1.9, dz + 3.8),
                       sweep([(dx - 1, 0, dz - 7.6), (dx - 20, 0, dz - 8.5), (P.roof_x0 - 12, 0, P.bz + B.crown_back_z + 14)], .75, bend=8)]
    dr = B.dome_d / 2; H = B.dome_h; base = dz - 1.2
    out['dome'] = [rev([(base, dr - .9), (base, dr + 4, .1), (base + .9, dr + 3.4), (base + 1.8, dr, 1.5), (dz + H - 4.5, dr, 6), (dz + H, dr - 8, 4), (dz + H, .01), (dz + H - 1, .01), (dz + H - 1, dr - 8.5, 3), (dz + H - 5, dr - 1, 5)], 'z', (dx, 0)) - cyl('x', b.dome_course_od / 2, dx - 40, dx + 40, (0, z))]
    jr = dr + 1.4; out['dome_jacket'] = [rev([(dz - 3.5, jr + 5.2), (dz - .2, jr + 1.0, 3), (dz + H - 4, jr, 7), (dz + H + 1.6, jr - 9, 6), (dz + H + 1.6, .01), (dz + H + 1.45, .01), (dz + H + 1.45, jr - 9, 6), (dz + H - 4.1, jr - .15, 7), (dz - .4, jr + .8, 3), (dz - 3.6, jr + 5.0)], 'z', (dx, 0)) - cyl('x', P.boiler.dome_course_od / 2 + B.lagging, dx - 40, dx + 40, (0, P.bz))]
    return out
def grate(P):
    """Rocking finger bars on the 1-in-10 slope of the mud ring, 70 sq ft."""
    B = P.boiler_K4s; n = 21; W = P.boiler.firebox_w; Lg = min(P.boiler.grate_ft2 * 144 / W, P.boiler_K4s.ring_len - 11.6); x0 = P.ring_x0 + 5.9; s = (B.ring_front_z - B.ring_back_z) / B.ring_len
    hw = W / 4 - .3; f = 3; pt = 2 * hw / f; e = []
    for i in range(f): y = -hw + i * pt; e += [(2.7, y + .2), (2.7, y + pt - .9), (.8, y + pt - .9), (.8, y + pt + .2)]
    bar = prism(e[:-1] + [(.8, hw)] + [(-u, v) for u, v in ([(.8, hw)] + e[:-1][::-1])], -1.3, 0, 'XY')
    pts = [(x0 + (i + .5) * Lg / n, sy * W / 4, P.bz + B.ring_back_z + 5 + s * (7 + (i + .5) * Lg / n)) for i in range(n) for sy in (1, -1)]
    side = [prism([(x0 - 1, P.bz + B.ring_back_z + 1.0 + s * 6), (x0 + Lg + 1, P.bz + B.ring_back_z + 1.0 + s * (8 + Lg)), (x0 + Lg + 1, P.bz + B.ring_back_z + 3.6 + s * (8 + Lg)), (x0 - 1, P.bz + B.ring_back_z + 3.6 + s * 6)], y - .5, y + .5) for y in (-W / 2 + 1.2, 0, W / 2 - 1.2)]
    # ashpan: a shallow pan over the frames and trailer wheels with a hopper before and behind the trailer axle (form assumed; air opening not drawn)
    a, c = P.ring_x0 + 1, P.ring_x1 - 2; zt = lambda x: P.bz + B.ring_back_z + s * (x - P.ring_x0); hub = P.trl_x; t = .25
    def pan(d):
        o = prism([(a + d, zt(a) + d * 4), (a + d, zt(a) - 7 + d), (c - 22, 53 + d), (c - d, 53 + d), (c - d, zt(c) + d * 4)], -W / 2 - 3 + d, W / 2 + 3 - d)
        for x0_, x1_ in ((a + 8, hub - 12), (hub + 14, c - 10)): m = (x0_ + x1_) / 2; o = o + Part(Solid.make_loft([Wire.make_polygon([(x0_ + d, -17 + d, 56), (x1_ - d, -17 + d, 56), (x1_ - d, 17 - d, 56), (x0_ + d, 17 - d, 56)]), Wire.make_polygon([(m - 7 + d, -12 + d, 33 + d), (m + 7 - d, -12 + d, 33 + d), (m + 7 - d, 12 - d, 33 + d), (m - 7 + d, 12 - d, 33 + d)])], True).wrapped)
        return o
    side.append(pan(0) - pan(t))
    return bar, pts, side
def arch(P):
    """Security brick arch on four 3 in arch tubes from the throat to the door sheet."""
    a = np.array([P.ring_x1 - 10.2, P.bz - 43.6]); c = np.array([P.roof_x0 + 14, P.bz + 1.0]); d = c - a; L = np.hypot(*d); d /= L; n = np.array([-d[1], d[0]]); n = n if n[1] > 0 else -n
    ys = [-25, -8.5, 8.5, 25]; B = P.boiler_K4s; fz = P.bz - 49; fx = P.bts_x + B.throat_inner[0] + (fz - P.bz - B.throat_inner[1]) / B.throat_inner[2]; tubes = [sweep([(fx + .2, y, fz - .1), (a[0], y, a[1]), (c[0], y, c[1]), (back_x(P, 5) + 5.5, y, P.bz + 5)], 1.5, 1.32, bend=6) for y in ys]
    al = math.atan2(-d[1], -d[0]) ; brick = []; pts = []; cols = [(-32.0, 13.8), (-16.75, 16.3), (0, 16.8), (16.75, 16.3), (32.0, 13.8)]          # joints over the tubes, which carry them
    m = 8; blen = 9.0; bricks = []
    for y, w in cols:
        for i in range(m):
            o = a + d * (9 + (i + .5) * (blen + .02)) + n * 3.74
            bricks.append((y, w, o))
    return tubes, bricks, math.atan2(d[1], d[0]), blen
