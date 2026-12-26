"""Cab, running boards, mountings, air reservoirs, pump, injectors, pilot. World coordinates."""
from kit import *
from rods import hexnut
import boiler, copy
SET_OUT = 117          # these mountings were set out on the L1s elevation (p. 344), whose boiler axis is 9 ft 9 in up; the K4s carries the same boiler, cab and boards higher
def lifted(f):
    def g(P):
        Q = copy.copy(P); dz = Q.lift = P.bz - SET_OUT; Q.bz -= dz; Q.sz -= dz; up = lambda v: {k: up(x) for k, x in v.items()} if isinstance(v, dict) else [up(x) for x in v] if isinstance(v, list) else tuple(up(x) for x in v) if isinstance(v, tuple) else v if isinstance(v, (int, float)) else mv(v, 0, 0, dz)
        return up(f(Q))
    return g
def roof_outline(P):
    """Sampler of the roof's outer line above the eaves -> (y, z, normal y, normal z) at a given pitch, in the cab's own height."""
    ze = 135.75; zt = SET_OUT + 57; w = 60; d = 1.6; pts = [(-w - d, ze - 3), (-w - d, ze + 6 + d, 22), (-26, zt - 3.0 + d, 30), (0, zt + d, 100), (26, zt - 3.0 + d, 30), (w + d, ze + 6 + d, 22), (w + d, ze - 3)]
    face = max(prism(pts, 0, 1, 'YZ').faces(), key=lambda f: f.center().X); E = [e for e in face.outer_wire().edges() if e.center().Z > ze - 2.5]
    def f(p):
        o = []
        for e in sorted(E, key=lambda e: e.center().Y):
            n = max(1, round(e.length / p))
            for i in range(n):
                t = (i + .5) / n; c = e.position_at(t); g = e.tangent_at(t); ny, nz = -g.Z, g.Y
                if ny * c.Y + nz * (c.Z - ze) < 0: ny, nz = -ny, -nz
                o.append((c.Y, c.Z, ny, nz))
        return o
    return f
@lifted
def cab(P):
    x1 = P.roof_x0 + 13.5; x0 = x1 - 67.75; rf1 = x1 + 6; rf0 = rf1 - 114.75; zb = 78; ze = 135.75; zt = P.bz + 57; w = 60; t = .19
    def roofpts(d): return [(-w - d, ze - 3), (-w - d, ze + 6 + d, 22), (-26, zt - 3.0 + d, 30), (0, zt + d, 100), (26, zt - 3.0 + d, 30), (w + d, ze + 6 + d, 22), (w + d, ze - 3)]
    ring = lambda o, i, a, b: prism(roofpts(o), a, b, 'YZ') - prism(roofpts(i) , a - 1, b + 1, 'YZ') - box(a - 2, b + 2, -90, 90, ze - 9, ze - 2.99)
    roof = ring(1.6, 1.4, rf0, rf1); rb = [ring(1.4, -.4, x, x + 1.2) for x in (rf0 + 1, x0, x1 - 1.4)]
    side = box(x0, x1, w, w + t, zb, ze); wn = [(x0 + 8, x0 + 24), (x0 + 25.2, x0 + 41.2)]
    for a, b in wn: side = side - box(a, b, w - 1, w + 2, 101, 124)
    fr = [box(a - 1, b + 1, w - .2, w + .7, 100, 125) - box(a, b, w - 1, w + 2, 101, 124) for a, b in wn]; gl = [box(a - .3, b + .3, w, w + .12, 100.7, 124.3) for a, b in wn[1:]]
    d = P.boiler_K4s.lagging + .3; hole = Part(Solid.make_loft([boiler.belp(P, x1 - 4, d), boiler.belp(P, x1 + 4, d)], True).wrapped)
    fw = prism([(-w, zb), (w, zb), (w, ze + 4), (30, zt - 4, 30), (0, zt - .5, 60), (-30, zt - 4, 30), (-w, ze + 4)], x1 - .3, x1, 'YZ') - hole
    for s in (1, -1): fw = fw - box(x1 - 2, x1 + 2, min(s * 50, s * 58), max(s * 50, s * 58), 104, 126)
    B = lambda x, X, s, y, Y, z, Z: box(x, X, min(s * y, s * Y), max(s * y, s * Y), z, Z)
    fgl = [B(x1 - .2, x1 - .1, s, 49.8, 58.2, 103.7, 126.3) for s in (1, -1)]
    seat = [q for s in (1, -1) for q in (B(x0 + 14, x0 + 40, s, 48.1, 58, 91, 94), B(x0 + 11, x0 + 14, s, 48.1, 58, 91, 112), B(x0 + 16, x0 + 38, s, 48.1, 57, 66.6, 91))]
    arm = [B(wn[1][0], wn[1][1], s, 60.2, 64, 99.4, 100.8) for s in (1, -1)]; fl = box(rf0 + 24, x1 - 8, -58, 58, 65, 66.6) - box(P.ring_x0 - 2, x1, -48, 48, 60, 70)
    hand = [sweep([(x0 + .5, s * 60.1, 80), (x0 - 1.5, s * 60.6, 80), (x0 - 1.5, s * 60.6, 118), (x0 + .5, s * 60.1, 118)], .6, bend=.9) for s in (1, -1)]
    return dict(paint=[side, flip(side), roof, fw], trim=[q for f in fr for q in (f, flip(f))] + rb, glass=[q for f in gl for q in (f, flip(f))] + fgl, wood=arm, seats=seat, floor=[fl], handrail=hand), (x0, x1, w + t)
@lifted
def backhead_fittings(P):
    """Throttle lever, screw reverse, gauges, water glass, try cocks, brake valve, injector steam valves."""
    B = P.boiler_K4s; bx = lambda z: P.ring_x0 + (z - P.bz - B.ring_back_z) / (B.roof_back_z - B.ring_back_z) * B.backhead_slope - .3; b = []; s = []; g = []
    z = 131.5; b += [cyl('x', 3, bx(z) - 5, bx(z) + 1, (0, z)), cyl('x', 1.5, bx(z) - 9, bx(z), (0, z))]; s.append(sweep([(bx(z) - 7.5, 9, z + 3), (bx(z) - 7.5, -24, z - 5), (bx(z) - 9, -36, z - 5.6)], .8, bend=6))
    z = 143
    for y, r in ((10, 5.2), (-3, 3.6)): b.append(cyl('x', r, bx(z) - 7, bx(z) - 4, (y, z))); g.append(cyl('x', r - .5, bx(z) - 7.1, bx(z) - 7.0, (y, z))); b.append(cyl('x', .5, bx(z) - 4, bx(z) + 2, (y, z)))
    zz = P.bz + B.crown_back_z + 6
    for a, c in ((zz - 5, zz - 3.4), (zz + 4.4, zz + 6)): b += [cyl('z', .9, a, c, (bx(zz) - 4, 16)), cyl('x', .6, bx(zz) - 4, bx(zz) + 2, (16, (a + c) / 2))]
    g.append(cyl('z', .38, zz - 3.4, zz + 4.4, (bx(zz) - 4, 16)))
    for i in range(3): q = zz - 4 + 4 * i; b += [cyl('x', .5, bx(q) - 4, bx(q) + 2, (22 + 1.5 * i, q)), cyl('z', .8, q - 1.5, q + .6, (bx(q) - 4, 22 + 1.5 * i))]
    rx = bx(110) - 14; ry = -50; rz = 112
    s.append(rev([(rx, 9), (rx + 1, 9.6, .4), (rx + 1, 8.4, .3), (rx, 8.4)], 'x', (ry, rz))); s += [Pos(0, ry, rz) * Rot(60 * i, 0, 0) * box(rx + .1, rx + .8, -.45, .45, 0, 8.6) for i in range(6)]; s.append(cyl('x', 1.0, rx - .5, rx + 29.6, (ry, rz)) + pipe('x', 1.8, 1.0, rx + 26.6, rx + 29.6, (ry, rz)) + pipe('x', 1.8, 1.06, rx + 29.6, rx + 30.9, (ry, rz))); b.append(cyl('x', 2, rx - .8, rx + 1.4, (ry, rz)))
    bore = cyl('x', 1.08, rx, rx + 40, (ry, rz)); fr = [box(rx + 5, rx + 34, ry - 3.5, ry + 3.5, rz - 7, rz - 3) - box(rx + 26.5, rx + 35, ry - .2, ry + 4, rz - 8, rz - 2), box(rx + 5, rx + 8, ry - 3, ry + 3, rz - 3, rz + 3) - bore, box(rx + 31, rx + 34, ry - 3, ry + 3, rz - 3, rz + 3) - bore]          # bed notched for the injector steam pipe
    b += [cyl('z', 2.4, 104, 111, (bx(104) - 8, -38)), cyl('z', 1.2, 111, 113, (bx(104) - 8, -38))]; s.append(sweep([(bx(104) - 8, -38, 113.4), (bx(104) - 16, -40, 114)], .5))
    for y in (30, -30): b.append(cyl('x', 1.5, bx(138) - 6, bx(138) + 2, (y, 138))); s.append(pipe('x', 2.4, 1.8, bx(138) - 8.2, bx(138) - 7.6, (y, 138)) + box(bx(138) - 8.1, bx(138) - 7.7, y - 2, y + 2, 137.7, 138.3)); s.append(cyl('x', .4, bx(138) - 8, bx(138) - 6, (y, 138)))
    hz = 98.5; w = P.bz + B.crown_back_z + 6
    fr += [box(bx(hz) - 5.4, bx(hz) - 2.9, -13.5, 13.5, hz - 11, hz - 9.6), box(bx(88) - 12, bx(88), -14, 14, 86.4, 87.4), box(bx(hz + 10.6) - .8, bx(hz + 10.6) + .2, -20, 20, hz + 10.6, hz + 12), prism([(-34, 127.5), (-34, 126), (-22, 129), (-22, 130.5)], bx(129) - 9.6, bx(129) - 9.0, 'YZ') + box(bx(129) - 9.1, bx(129) + .3, -29, -27.6, 127.4, 128.6)]
    s += [sweep([(bx(hz) - 5.6, sg * 7, hz + 4), (bx(hz) - 8, sg * 8, hz + 6), (bx(hz) - 8, sg * 14, hz + 9)], .45, bend=1.4) for sg in (1, -1)]
    b += [box(bx(116) - 6.3, bx(116) - .4, 27, 37, 116, 125)] + [cyl('z', .7, 125, 128, (bx(120) - 4, 28.5 + 2.4 * i)) for i in range(4)]          # hydrostatic lubricator
    c = [sweep([(bx(120) - 4, 28.5 + 2.4 * i, 128), (bx(120) - 4, 28.5 + 2.4 * i, 141 + i), (bx(141) + 6, 36 + 1.2 * i, 146 + i)], .28, bend=2) for i in range(4)]
    c += [sweep([(bx(143) - 5.5, 10, 137.8), (bx(143) - 5.5, 10, 134), (bx(130) - 1, 14, 129)], .3, bend=1.5), sweep([(bx(143) - 5.5, -3, 140), (bx(143) - 5.5, -3, 137), (bx(130) - 2, -30, 128), (bx(104) - 8, -38, 113)], .35, bend=3), sweep([(bx(104) - 8, -38, 104), (bx(104) - 8, -38, 80), (bx(104) - 4, -46, 67)], .75, bend=4), sweep([(bx(104) - 6, -36, 104), (bx(104) - 4, -35, 76), (bx(104) - 4, -40, 67)], .6, bend=4)]
    return dict(brass=b, handles=s, glass=g, cast=fr, copper=c)
@lifted
def boards(P):
    c1 = P.roof_x0 + 13.5; xs = 112; y1 = 60; e = P.sbx_x + 6
    o = [box(c1, xs, 47.5, y1, 85.6, 86), box(c1, xs, y1 - .3, y1, 83, 86), box(xs - .4, xs, 46, y1, 77, 86), box(xs, e, 42, y1, 77.6, 78) - cyl('z', 7.4, 70, 80, (P.stack_x, P.valve_y - 1)), box(xs, e, y1 - .3, y1, 75, 78)]
    o += [prism([(44.5, 90), (44.5, 84), (y1 - 2, 84.8), (y1 - 2, 85.6), (46.5, 85.6)], x - .3, x + .3, 'YZ') for x in (-190, -120, -60, 0, 60, 100)] + [prism([(39, 86), (36, 74), (y1 - 2, 76.8), (y1 - 2, 77.6), (41, 77.6)], x - .3, x + .3, 'YZ') for x in (125, 210)]
    return o + [flip(q) for q in o]
@lifted
def details(P):
    o = dict(jacket=[], paint=[], brass=[], cast=[], rail=[], glass=[], piping=[]); z = P.bz; Lg = P.boiler_K4s.lagging; S, bot = boiler.prof(P)
    def rad(x):
        for (a, ra, _), (b, rb, _) in zip(S, S[1:]):
            if a <= x <= b: return ra + (rb - ra) * (x - a) / (b - a)
        return S[-1][1]
    top = lambda x: bot + 2 * rad(x) + (Lg if x < P.fts_x + 9 else 0)
    x = 46; t = top(x); rr = 17.5; q = rad(x); skin = boiler.tubeloft([(a, r + Lg + .1, bot + r) for a, r, _ in S])
    o['jacket'].append(rev([(t - 9, rr + 7), (t - 1.5, rr + 1.5, 5), (t + 6, rr, 4), (t + 13.5, rr - 3.5, 8), (t + 16, 5, 6), (t + 16, .01), (t - 9, .01)], 'z', (x, 0)) - rev([(t - 10, rr + 6.7), (t - 1.5, rr + 1.1, 5), (t + 6, rr - .4, 4), (t + 13.2, rr - 3.9, 8), (t + 15.6, 4.8, 6), (t + 15.6, .01), (t - 10, .01)], 'z', (x, 0)) - skin); o['cast'].append(cyl('z', 5, t + 15.5, t + 17, (x, 0)))
    for s in (1, -1): o['piping'].append(sweep([(x + 10, s * 15, t + 1), (x + 28, s * 39.5, z + 24), (x + 46, s * 45.4, z - 8), (P.drv_x[0] + 27, s * 40.4, z - 34)] + [(P.drv_x[0] + (P.axle_z + 2.6) * math.cos(a), s * w, P.axle_z + (P.axle_z + 2.6) * math.sin(a) - P.lift) for a, w in ((.45, 31), (0, 30), (-.42, 30), (-.84, 30))], .75, bend=6))
    x = 122; t = top(x); o['brass'].append(rev([(t + 5.2, 6.6), (t + 6.2, 6.4, .5), (t + 10, 4.2, 4), (t + 13.6, 3.6, 1.5), (t + 14.4, 1.6), (t + 14.4, .01), (t + 13.4, .01), (t + 6, 5.6), (t + 5.2, 6.0)], 'z', (x, 0)))
    o['cast'] += [prism([(-8.6, t + .4), (-8.6, t + 1.4, .4), (-7.9, t + 13.5), (-7.2, t + 15, .5), (7.2, t + 15, .5), (7.9, t + 13.5), (8.6, t + 1.4, .4), (8.6, t + .4), (7, t + .4), (7, t + 13.4, .6), (-7, t + 13.4, .6), (-7, t + .4)], x - 1, x + 1, 'YZ'), box(x - 5, x + 5, -8.6, 8.6, t - 1.8, t + .4) - skin, cyl('y', .9, -9.5, 9.5, (x, t + 14.2))]
    t = z + P.boiler_K4s.roof_front_z + 1.2
    for x in (-101, -93): o['brass'].append(rev([(t, 2.2), (t + 2, 2.2), (t + 2.6, 1.7), (t + 6, 1.9, .5), (t + 8.4, 1.6, .5), (t + 8.4, .01), (t, .01)], 'z', (x, 0)))
    t = z + 44.5 + 3.6; o['brass'] += [cyl('x', 1.4, P.dome_x - 26, P.dome_x - 11, (5, t)), rev([(t - .5, .01), (t - .5, 1.6), (t + 1, 2.0), (t + 2, 2.6), (t + 2.3, 2.6), (t + 2.3, 1.0), (t + 3, 1.0), (t + 3, 2.7), (t + 10, 2.7), (t + 11, 1.2, .6), (t + 11, .01)], 'z', (P.dome_x - 25, 5))]
    x = P.sbx_x + 4; t = P.sz + 24.6; c = (0, t + 19.5)                                    # headlight
    br = [(P.sbx_x + 1.5, t + 2), (x + 8, t + 10.6), (x - 4, t + 10.6), (P.sbx_x + 1.0, t + 8)]
    o['paint'] += [prism([(-8, t + 12), (8, t + 12), (8, t + 27), (5, t + 31, 1), (-5, t + 31, 1), (-8, t + 27)], x - 3, x + 13, 'YZ') - cyl('x', 6.4, x + 1, x + 14, c), box(x - 6, x + 11, -8.5, 8.5, t + 10.6, t + 12), prism(br, -5, -4), prism(br, 4, 5), pipe('x', 7.6, 6.4, x + 13, x + 14.4, c), pipe('z', 2.4, 1.8, t + 30, t + 36, (x + 5, 0)), cyl('z', 3.2, t + 36, t + 37.2, (x + 5, 0))]
    sm = cyl('x', P.front_end.smokebox_id / 2 + P.boiler_K4s.plate_smokebox + .95, P.sbx_x - 9, P.sbx_x + 2.3, (0, P.sz)); o['paint'][-7:] = [q - sm for q in o['paint'][-7:]]          # case, shelf and brackets cut to sit on the smokebox front
    o['letters_'] = [letters(str(P.number), 5.6, .08, (x + 5, -8, t + 20), 'R'), letters(str(P.number), 5.6, .08, (x + 5, 8, t + 20), 'L')]
    o['glass'].append(cyl('x', 6.5, x + 13.3, x + 13.6, c)); o['reflector'] = [rev([(x + 1.2, .01), (x + 1.2, 2), (x + 6, 5.4, 3), (x + 11, 6.3), (x + 11, 6.38), (x + 5.8, 5.6, 3), (x + 1.0, 2), (x + 1.0, .01)], 'x', c), cyl('x', .8, x + 1, x + 5.5, c)]
    k = [(-9.0, 5.6), (-7.0, 7.6), (7.0, 7.6), (9.0, 5.6), (6.2, -7.6), (-6.2, -7.6)]; xk = P.sbx_x + 9.3; q = P.sz; kp = lambda f: [(a * f, q + b * f) for a, b in k]
    o['keystone'] = [prism(kp(1), xk, xk + .5, 'YZ') + cyl('x', 1.2, xk - .9, xk, (0, q))]; o['letters'] = [prism(kp(1), xk + .5, xk + .8, 'YZ') - prism(kp(.91), xk, xk + 2, 'YZ'), letters(str(P.number), 5.2, .3, (xk + .5, 0, q), 'F')] + o.pop('letters_')
    zz = z + 21
    for q in (z + 27, z + 5, z - 15): a = math.asin((q - z) / 47.5); o['cast'].append(Pos(14, -math.cos(a) * 49, q) * box(-3.6, 3.6, -2.2, 3.5, -.5, .4))          # steps up to the sand box
    o['letters'].append(Pos(P.stack_x - 1, 0, P.sz) * Rot(-28, 0, 0) * (Pos(0, -39.95, 0) * Rot(90, 0, 0) * extrude(Face(Wire(Edge.make_ellipse(5.2, 3.2))), .35)))      # builder's plate
    for s in (1, -1):
        yy = lambda x: s * (math.sqrt(max(1, (rad(x) + Lg) ** 2 - (zz - bot - rad(x)) ** 2)) + 3.2)
        xs = [P.roof_x0 + 20, P.roof_x1 - 4, 0, 60, P.fts_x, P.sbx_x - 6]; pts = [(xs[0], s * 49.5, zz), (xs[1], s * 49.5, zz)] + [(x, yy(x), zz) for x in xs[2:]] + [(P.sbx_x + 2.2, s * 27, P.sz + 32), (P.sbx_x + 2.2, s * 12, P.sz + 37)]
        o['rail'].append(sweep(pts, .62, bend=9)); o['cast'] += [cyl('y', .7, min(s * 38, yy(x)), max(s * 38, yy(x)), (x, zz)) for x in (0, 60, P.fts_x - 6)] + [cyl('y', .7, min(s * 43, s * 50), max(s * 43, s * 50), (x, zz)) for x in (-200, -145, -90)]
    for x0, x1, s in ((-106, -24, -1), (-106, -24, 1)):          # one a side; the photograph shows the right one
        c = (s * 49.5, 73); o['paint'].append(rev([(x0, .01), (x0, 4), (x0 + 1.6, 8.6, 2), (x0 + 1.6, 9.4), (x1 - 1.6, 9.4), (x1 - 1.6, 8.6), (x1, 4, 2), (x1, .01)], 'x', c)); o['cast'] += [fuse(pipe('x', 9.8, 9.4, a, a + 2.4, c), box(a, a + 2.4, c[0] - 9.8, c[0] - 9.4, 73, 85.6), box(a, a + 2.4, c[0] + 9.4, c[0] + 9.8, 73, 85.6), *[box(a, a + 2.4, *sorted((c[0] + g * 9.4, c[0] + g * 7.4)), 85.2, 85.6) for g in (1, -1)], *[cyl('z', .55, 84.6, 85.3, (a + 1.2, c[0] + g * 8.2)) for g in (1, -1)]) for a in (-104.2, -73.9, -32.2)]          # three hanger straps, at the places the photograph shows, up to the running board
    T = P.trim_K4s;
    for s in (1, -1): o['rail'].append(sweep([(a, s * 15.5, h - P.lift) for a, h in ((228.6, 94), (238.6, 94), (238.6, 127), (229.6, 127))], .62, bend=1.6))          # grab irons of the smokebox front
    ck = lambda x, s: mv(cyl('z', .95, 21.2, 25, (x, s * P.cyl_y)) + hexnut('z', 2.6, 22.4, 23.6, (x, s * P.cyl_y)) + cyl('x', .8, x - 1.7, x + 1.9, (s * P.cyl_y, 21.6)) + cyl('z', .62, 18.6, 21.6, (x + 1.5, s * P.cyl_y)), 0, 0, -P.lift); o['brass_'] = [ck(x, s) for s in (1, -1) for x in (P.cyl_x - 13.2, P.cyl_x + 13.2)]          # cylinder cocks: place and form assumed
    px, py = 6, 56.5
    o['pump'] = [cyl('z', 6.6, 101, 113, (px - 7, py)), cyl('z', 4.8, 101, 113, (px + 6.5, py)), cyl('z', 7.4, 88.5, 99, (px + 6.5, py)), cyl('z', 5.4, 88.5, 99, (px - 7, py)), box(px - 12, px + 12, py - 3, py + 3, 99, 101.4), box(px - 13, px + 13, py - 5, py + 5, 112.6, 114), (box(px - 13, px + 13, 36, py - 5, 92, 95) + box(px - 13, px + 13, 36, py - 4, 108, 110.5)) - skin] + [pipe('z', 8.2 if s > 0 else 6.2, 5, 88.7 + i * 1.6, 89.1 + i * 1.6, (px + s * 6.75, py)) for i in range(6) for s in (1, -1)]
    o['piping'] += [sweep([(px, py, 114), (px, py, 121), (px - 20, 49.0, 126), (P.roof_x0 + 16, 49.0, 126)], 1.0, bend=5)]
    o['brass'] += o.pop('brass_'); c = T.blower_x; q = P.sz + P.front_end.smokebox_id / 2 + 3.4; o['piping'].append(sweep([(c, 0, q - 5.6), (c, 0, q), (P.stack_x - 17, 0, q), (P.stack_x - 17, 0, 181.6 - P.lift), (P.stack_x - 11.5, 0, 181.6 - P.lift)], .8, bend=2.2))          # pipe along the top and up behind the stack, in the photograph; its use is not printed
    return o
@lifted
def injectors(P):
    o = []; pp = []
    for s in (1, -1):
        x = P.roof_x0 + 22; y = s * 50; z = 72
        o += [rev([(x - 11, .01), (x - 11, 2.2), (x - 9.6, 2.2), (x - 9.4, 1.6), (x - 5, 2.6, 1), (x, 2.9, 1), (x + 5, 1.9, 1), (x + 9, 1.7), (x + 9.2, 2.5), (x + 11, 2.5), (x + 11, .01)], 'x', (y, z)), cyl('z', 1.6, z - 5, z, (x - 2, y)), cyl('z', 1.1, z, z + 5, (x + 1, y)), cyl('x', 2.2, P.roof_x0 - 17, P.roof_x0 - 12.9, (s * 27, 106))]
        pp += [sweep([(x + 11, y, z), (x + 24, y, z), (x + 30, s * 52, 80), (x + 26, s * 51, 92), (P.roof_x0 - 4, s * 51, 100), (P.roof_x0 - 19, s * 50, 102), (P.roof_x0 - 21, s * 27, 106), (P.roof_x0 - 16.8, s * 27, 106)], 1.15, bend=2.6), sweep([(x - 11, y, z), (x - 26, y, z), (x - 34, s * 40, 50), (P.ring_x0 - 22, s * 38, 44)], 1.35, bend=6), sweep([(x + 1, y, z + 5), (x + 1, s * 51, 88), (P.roof_x0 - 6, s * 47, 118), (P.roof_x0 - 16, s * 30, 138)], .9, bend=5), sweep([(x - 2, y, z - 5), (x - 2, y, 46)], 1.0)]
    return dict(brass=o, copper=pp)
def coupler(x, s, z):
    c = box(0, 14, -2.5, 2.5, -3, 3) + prism([(12, -5, 1), (12, 5, 1), (18, 6.5, 2), (24, 6, 1.5), (24, 3, 1), (19, 2, 1), (18, -1, 1), (20, -4.5, 1), (17, -6.5, 2)], -5.5, 5.5, 'XY')
    c = c + prism([(19, 3), (24.5, 5.5, 1), (25.5, 1.5, 1.5), (21.5, -1.5, 1.2), (20, 0.5, 1)], -4.6, 4.6, 'XY'); c = c if s > 0 else mirror(c, about=Plane.YZ); return mv(c, x, 0, z)
def pilot(P):
    """Front end below and on the deck, placed from the side photograph (RAG July 1914 p. 343). Widths are assumed: no front view is printed."""
    T = P.trim_K4s; o = []; n = 14; d = T.deck_z; w = 52; x0, x1 = T.pilot_x0, T.pilot_x1; X = T.beam_x1; zt = 35.6; zb, zc = T.pilot_z0, T.pilot_z0 + 2.9
    r = lambda X_, y, Z: Wire.make_polygon([(X_ - 1.4, y - .75, Z), (X_ + 1.4, y - .75, Z), (X_ + 1.4, y + .75, Z), (X_ - 1.4, y + .75, Z)])
    for i in range(-n, n + 1): k = 1 - abs(i) / n; o.append(Part(Solid.make_loft([r(x0 + 2.4 + k * (x1 - x0 - 8.6), i * 3.6, zc - .3), r(X + 2.2 + k * 1.2, i * 3.6, zt)], True).wrapped))
    v = lambda f, a, b: prism([(x0, -w + f), (x0, w - f), (x0 + 4 - f * .4, w - f), (x1 - f * 1.7, 2.5 - f * .3), (x1 - f * 1.7, -2.5 + f * .3), (x0 + 4 - f * .4, -w + f)], a, b, 'XY')
    base = v(0, zb, zc) - v(4.2, zb - 1, zc + 1) + box(x0, x0 + 2.4, -w + 1, w - 1, zb, zc); top = box(X, X + 5.4, -w, w, zt - .4, zt + 2.2) - box(X - 1, X + 7, -3, 3, zt - 1, zt + 5)
    st = [q for s in (1, -1) for q in (box(X - 9.5, X + 8, min(s * 50.4, s * 59), max(s * 50.4, s * 59), T.step_z - .9, T.step_z), box(X - 9.5, X - 6.5, min(s * 50.4, s * 51.1), max(s * 50.4, s * 51.1), T.step_z, d - 1))]
    lev = sweep([(X + 3, 4, 43.6), (X + 3, 51, 43.6), (X + 6.4, 53, 55.2), (X - 2.4, 53, 52.6)], .5, bend=1.6) + box(X - .1, X + 3.6, 40, 40.8, 42.6, 44.6) + box(X - .1, X + 3.6, 9, 9.8, 42.6, 44.6)
    fs = box(230.4, 244.6, 12, 27, T.front_step_z - .7, T.front_step_z) + fuse([prism([(a, T.front_step_z - .5), (a + 1.6, T.front_step_z - .5), (a + 13.4, d - .05), (a + 11.8, d - .05)], y, y + .6) for a in (233.4, 240) for y in (13, 25.4)] + [q for a in (233.4, 240) for y in (13, 25.4) for q in (box(a + 11, a + 15.6, y - .9, y + 1.5, d, d + .5), cyl('z', .6, d + .4, d + 1.1, (a + 14.7, y + .3)))])          # step up to the smokebox front
    return dict(slats=o + [base, top] + st, coupler=[coupler(X - 5.2, 1, 35)], rod=[lev, flip(lev), fs, flip(fs)])
def lining(x0, x1, z0, z1, y, side, r=3.0):
    """Double gold line round a panel, as in the photograph: a broad line outside, a fine one inside."""
    f = lambda e, a, b: prism([(x0 + e, z0 + e, max(.5, r - e)), (x1 - e, z0 + e, max(.5, r - e)), (x1 - e, z1 - e, max(.5, r - e)), (x0 + e, z1 - e, max(.5, r - e))], a, b)
    a, b = sorted((side * y, side * (y + .05))); return [f(0, a, b) - f(.6, a - 1, b + 1), f(1.35, a, b) - f(1.62, a - 1, b + 1)]
def letters(txt, size, depth, at, side):
    """Raised lettering. side: which way the face looks: 'L', 'R' or 'F'."""
    from build123d import Text
    import matplotlib; fp = matplotlib.get_data_path() + '/fonts/ttf/DejaVuSerif-Bold.ttf'
    q = Rot(90, 0, 0) * extrude(Text(txt, font_size=size, font_path=fp), depth)          # faces -y, reads left to right
    return Pos(*at) * (Rot(0, 0, {'R': 0, 'L': 180, 'F': 90}[side]) * q)
