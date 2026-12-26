"""Forged gear parts: RAG April 1915 p164 fig 16, parts 1 (radius bar), 3 (eccentric rod), 4 (lift link), 7 (combination lever), 8 (union link), link."""
from kit import *
from rods import hexnut
def E(R, y0, y1, x=0, z=0): return cyl('y', R, y0, y1, (x, z))
FO, FI = 2.5, 1.265      # fork outside and inside half widths: 5 in over, 2 17/32 in between
def tr(D, w, y, rate): return D / 2 - (w - y) * rate / 2                  # radius of a taper that is D at the inboard face y = +w; rate is on diameter.  The print draws the large end, and the keyseat, in the inboard cheek of all five parts
def keyseat(D, w, x=0, z=0, a=0):
    """Printed on nos. 1, 3, 4, 7 and 8: 1/4 wide, 3/16 past the edge of the hole, 7/16 deep from the inboard face; a = direction, degrees from +X towards +Z."""
    return Pos(x, 0, z) * Rot(0, -a, 0) * box(D / 2 - .25, D / 2 + .1875, w - .4375, w + 1, -.125, .125)
def thole(D, w, x=0, z=0, rate=1 / 12): return rev([(-w - 1, tr(D, w, -w - 1, rate)), (w + 1, tr(D, w, w + 1, rate)), (w + 1, 0), (-w - 1, 0)], 'y', (x, z))
def tpin(D, w, gap, J, x=0, z=0, rate=1 / 12, over=.1):
    """Gear pin of the print: taper fits in both cheeks, large end inboard, parallel journal of diameter J between them."""
    r = lambda y: tr(D, w, y, rate) - .002; return rev([(-w - over, r(-w - over)), (-gap, r(-gap)), (-gap, J / 2 - .005), (gap, J / 2 - .005), (gap, r(gap)), (w + over, r(w + over)), (w + over, 0), (-w - over, 0)], 'y', (x, z))

def radius_bar(P):
    """Origin at the die pin; along +X. The plain front end sits 1 1/4 in inboard of the fork centre."""
    g = P.gear_K4s; L = g.bar; q = g.liftAt; o = P.layout_K4s.gear_outboard
    side = prism([(0, .75, .2), (1, .75, 1), (q, 1.75, 8), (q + 4, 1.75), (q + 4, -1.75), (q, -1.75, 8), (1, -.75, 1), (0, -.75, .2)], -FO, FO) + E(1.5, -FO, FO) + E(1.75, -FO, FO, q)
    side = side & box(-3, q + 3.2, -FO, FO, -5, 5)          # stop inside the root forging: coincident slanting faces broke the fuse
    gap = box(-3, q + 2.2, -FI, FI, -4, 4) + cyl('z', FI, -4, 4, (q + 2.2, 0))
    sh = prism([(q + 3.5, 1.74), (L - 1.1, .75), (L - 1.1, -.75), (q + 3.5, -1.75)], o - .75, o + 1.0)
    root = prism([(q + 2.4, -FO), (q + 4.2, -FO, 1.5), (q + 8.3, o - .75, 3), (q + 9, o - .75), (q + 9, o + 1.0), (q + 4.6, o + 1.0), (q + 3.9, FO), (q + 2.4, FO)], -1.75, 1.75, 'XY')
    root = root & prism([(q + 2, 1.77), (L, .74), (L, -.74), (q + 2, -1.77)], -4, 4)
    sh = sh - box(L - 5, L + 9, o + .75, o + 3, -4, 4)          # shank thins to the 1 1/2 in eye before it enters the lever fork
    b = fuse(side - gap, sh, root, E(1.5, o - .75, o + .75, L), cyl('z', .7, .8, 2.375, (L, o)))
    b = b - thole(1.875, FO) - thole(1.875, FO, q) - keyseat(1.875, FO, q) - E(1.0, -5, 5, L)
    bush = E(1.0, o - .74, o + .74, L) - E(.8125, -5, 5, L); bolt = E(.3125, -3, 3, 8.5) + E(.45, -FI, FI, 8.5) + hexnut('y', 1, -3, -2.5, (8.5, 0))
    return b, [bush], [bolt, tpin(1.875, FO, FI, 1.625, q), tpin(1.875, FO, FI, 1.625)]

def ecc_rod(P):
    """Origin at the return-crank pin; fork at +X takes the link foot."""
    g = P.gear_K4s; L = g.eccRod; h = 1.3125; h2 = 1.125
    big = E(2.25, -1.375, 1.375); sh = prism([(0, h), (L - 4.4, h2), (L - 4.4, -h2), (0, -h)], -.625, .625)
    pk = prism([(4.2, h - .56, .15), (L - 6, h2 - .37, .15), (L - 6, -h2 + .37, .15), (4.2, -h + .56, .15)], .125, 2); sh = sh - pk - flip(pk)
    fk = prism([(L - 7.5, -.625, 3), (L - 5.2, -1.6, 3), (L - 3.4, -FO, .5), (L + 1.5, -FO), (L + 1.5, FO), (L - 3.4, FO, .5), (L - 5.2, 1.6, 3), (L - 7.5, .625, 3)], -1.5, 1.5, 'XY')
    fk = fk & (prism([(L - 8, 1.2), (L - 1, 1.12), (L - 1, -1.12), (L - 8, -1.2)], -4, 4) + E(1.5, -4, 4, L)); fk = fk - box(L - 2.75, L + 3, -FI, FI, -4, 4) - cyl('z', FI, -4, 4, (L - 2.75, 0))
    taper = prism([(1, -1.375), (2.6, -1.375, .5), (4.4, -.625, 2), (5, -.625), (5, .625), (4.4, .625, 2), (2.6, 1.375, .5), (1, 1.375)], -1.3, 1.3, 'XY')
    b = fuse(big, sh, fk, taper, cyl('z', 1.5, 2, 4.5)) - E(1.625, -5, 5) - thole(1.875, FO, L) - keyseat(1.875, FO, L, 0, 180)
    return b, [fuse(pipe('y', 1.625, 1.1875, -1.375, 1.375), pipe('y', 1.75, 1.1875, -1.5, -1.375), pipe('y', 1.75, 1.1875, 1.375, 1.5))], [tpin(1.875, FO, FI, 1.625, L), hexnut('z', 1.6, 4.4, 5.3, (0, 0))]

def lift_link(P):
    """Origin at the lifting-arm pin; hangs along -Z. Fork embraces the arm, the 2 1/2 in plain eye enters the radius bar."""
    L = P.gear_K4s.liftLink
    b = cyl('y', 1.75, -1.25, 1.25, (0, -L)) + prism([(-1.15, -4.2), (1.15, -4.2), (1, -L), (-1, -L)], -.5, .5) + prism([(-1.15, -L + 1.1), (-1.05, -L + 2.6), (1.05, -L + 2.6), (1.15, -L + 1.1)], -.9, .9)
    fk = prism([(-.5, -6.2, 3), (-1.5, -4.2, 2), (-FO, -3.2, .6), (-FO, 1.9), (FO, 1.9), (FO, -3.2, .6), (1.5, -4.2, 2), (.5, -6.2, 3)], -2, 2, 'YZ')
    fk = fk & (prism([(-1.15, -6.5), (1.15, -6.5), (1.25, 0), (-1.25, 0)], -4, 4) + cyl('y', 1.875, -4, 4)); fk = fk - box(-4, 4, -FI, FI, -2.25, 4) - cyl('x', FI, -4, 4, (0, -2.25))
    return b.fuse(fk) - cyl('y', 1.0, -5, 5, (0, -L)) - thole(1.875, FO) - keyseat(1.875, FO, 0, 0, -90), [pipe('y', 1.0, .8125, -1.24, 1.24, (0, -L))], [tpin(1.875, FO, FI, 1.625)]

def comb_lever(P):
    """No. 7. Origin at the valve-spindle pin; fork up at +lapArm takes the radius bar, foot down at -valveArm set 1 1/2 in outboard."""
    g = P.gear_K4s; a, b = g.lapArm, g.valveArm; s = -P.layout_K4s.union_outboard
    blade = prism([(-1.5, a), (1.5, a), (1.5, -1), (.95, -b), (-.95, -b), (-1.5, -1)], -4, 4)
    yz = prism([(-1.75, a + 1.6), (1.75, a + 1.6), (1.75, a - 1.3, .2), (1.5, a - 1.5, .2), (1.5, -1.5, .5), (0, -2.4, .5), (s + .75, -b + 3), (s + .75, -b - 1.3), (s - .75, -b - 1.3), (s - .75, -b + 4.4, .3), (s - .0, -b + 5.0, .3), (-1.5, -8, 3), (-1.5, a - 1.5, .2), (-1.75, a - 1.3, .2)], -2, 2, 'YZ')
    boss = Pos(0, 0, -b) * Rot(0, 30, 0) * box(-.87, .87, s - .75, s + .75, 0, 4.25)
    body = ((blade + E(1.5, -4, 4, 0, a) + E(1.25, -4, 4, 0, -b)) & yz) + boss
    body = body - prism([(-4, a - 2.82), (4, a - 1.8), (4, a + 4), (-4, a + 4)], -.77, .77) - E(.75, -5, 5) - thole(1.875, 1.75, 0, a, 1 / 8) - keyseat(1.875, 1.75, 0, a, 90) - E(.8125, -5, 5, 0, -b)
    return body, [E(.8125, s - .74, s + .74, 0, -b) - E(.625, -5, 5, 0, -b)], [tpin(1.875, 1.75, .765, 1.625, 0, a, 1 / 8), E(.745, -3.47, 3.47), cyl('x', .24, -2.25, 2.25)]

def union_link(P):
    """No. 8, to its print. Origin at the wrist-pin extension; fork at +X takes the lever foot."""
    b, bush, pin, washer, nut = union_link_shop(P); return b, [bush], [fuse(pin, washer, nut)]
def union_link_shop(P):
    """Union link finished for the shop: body, bush, pin with its key, washer, nut, cotter. Body and bush are printed except the blends marked; the pin's key, washer, nut and cotter are ours."""
    L = P.gear_K4s.union; c = 49 / 64; m = c + .375; xf = L - 2.875; r = 2.0
    # plan: eye 2 wide out to 2 in from its centre, R 2 down to the 1/2 in web, the same radius up to the fork, cheeks 3/8 behind the bosses
    x0 = 2 + math.sqrt(r * r - (r + .25 - 1) ** 2); x1 = xf - math.sqrt(r * r - (r + .25 - m) ** 2)
    def slab(segs, plane, h):                                             # half outline above the axis, straight and curved, with its mirror image
        f = (lambda u, w: (u, w, -h)) if plane == 'XY' else (lambda u, w: (u, -h, w)); es = []
        for sg in (1, -1):
            for q in segs: p = [f(u, sg * w) for u, w in q]; es.append(Edge.make_line(*p) if len(p) == 2 else Edge.make_three_point_arc(*p))
        for u, w in (segs[0][0], segs[-1][-1]): es.append(Edge.make_line(f(u, w), f(u, -w)))
        return Part(Solid.extrude(Face(Wire(es)), Vector(*DIR[plane]) * 2 * h).wrapped)
    on = lambda xc, t: (xc + r * math.sin(t), .25 + r - r * math.cos(t)); t0, t1 = -math.asin((x0 - 2) / r), math.asin((xf - x1) / r)
    plan = slab([[(-2.5, 1), (2, 1)], [on(x0, t0), on(x0, t0 / 2), on(x0, 0)], [on(x0, 0), on(x1, 0)], [on(x1, 0), on(x1, t1 / 2), on(x1, t1)], [(xf, m), (L + .4, m)]], 'XY', 3)
    # elevation: web 2 in deep 2 in from the eye centre, 1 1/4 in at the fork eye; R 1/2 into the eye is what makes both true
    f = .5; q = (2.0, 1 + f); t = math.atan2(q[1], q[0]); e = (2 * math.cos(t), 2 * math.sin(t)); u = (t + math.pi + 1.5 * math.pi) / 2
    elev = slab([[(.5, e[1]), e], [e, (q[0] + f * math.cos(u), q[1] + f * math.sin(u)), (2, 1)], [(2, 1), (L - 1.0825, .625)], [(L - 1.0825, .625), (L, .62)]], 'XZ', 3) + E(2, -3, 3)
    b = (plan & elev) + E(1.25, -1.5, 1.5, L); b = b - box(L - 2, L + 3, -c, c, -3, 3) - cyl('z', c, -3, 3, (L - 2, 0))
    b = b - E(1.5625, -3, 3) - thole(1.375, 1.5, L) - keyseat(1.375, 1.5, L, 0, 180); oil = cyl('z', 3 / 32, 1, 3)
    bush = pipe('y', 1.5625, 1.375, -1, 1) - oil; b = b - oil
    rr = lambda y: tr(1.375, 1.5, y, 1 / 12); g = c + .01          # taper, journal 1 1/4, taper, relief and 1-8 thread
    pin = rev([(1.5, rr(1.5)), (g, rr(g)), (g, .625), (-g, .625), (-g, rr(-g)), (-1.4375, rr(-1.4375)), (-1.4375, .5), (-2.875, .5), (-2.875, 0), (1.5, 0)], 'y', (L, 0)) + box(L - .87, L - .55, 1.09375, 1.5, -.124, .124)
    pin = pin - cyl('z', 13 / 128, -2, 2, (L, -2.59375)); washer = pipe('y', 1.0, .53125, -1.625, -1.5, (L, 0)); nut = hexnut('y', 1.5, -2.625, -1.625, (L, 0)) - E(.5, -4, 4, L)
    return b, bush, pin, washer, nut

def link(P):
    """Origin at the trunnion, arc centre toward +X. Slot 2 1/2 in wide, 7 ft 4 7/8 in mean radius, foot 18 1/4 R set back 6 1/2."""
    g = P.gear_K4s; R = g.bar; up, dn = g.slotUp, g.slotDn; fx, fz = g.f0; h = 1.25
    arc = lambda z, d=0: R - math.sqrt((R + d) ** 2 - z * z)            # slot wall offset by d, front wall d=-1.25
    front = [(3.6 + .0, up + .2), (3.6, -dn + .6)]
    out = [(-2.0, up + 1.75, 1.5), (3.3, up + 1.3, 1.5), (3.62, 1.0, 30), (3.75, -dn - .6, 1.5), (fx + 1.1, fz - 1.3, .8), (fx - 1.45, fz - .8, 1.2), (fx - 1.3, fz + 2.4, .1), (fx + 2.6, fz + 2.9, 1.8), (-3.9, -7.2, 3), (-5.6, -3, 3), (-6.4, 0, 3), (-5.4, 3.2, 3), (-3.5, 6, 3)]
    b = prism(out, -h, h) + cyl('y', 1.5, -h, h, (fx, fz))
    zs = np.linspace(-dn, up, 13); slot = [(arc(z, 1.25), z) for z in zs][::-1]; sl2 = [(arc(z, -1.25), z) for z in zs]
    slot = prism(slot + sl2, -3, 3)
    ends = box(arc(up, 1.35), arc(up, -1.35), -3, 3, up - 1.2, up) + box(arc(dn, 1.35), arc(dn, -1.35), -3, 3, -dn, -dn + 1.2)
    b = b - slot - ends - cyl('y', 1.0, -3, 3, (fx, fz))
    b = b - cyl('y', .5, -3, 3, (-3.05, 3.25)) - cyl('y', .5, -3, 3, (-3.05, -3.25)) - cyl('y', .5, -3, 3, (-4.5, 0))
    # trunnion saddles bolted each side behind the slot, bearing on the slot plane
    pl = prism([(-3.0, 4.4, 1), (-2.0, 4.4, 1), (-2.0, 2, .4), (1.9, 2, .8), (1.9, -2, .8), (-2.0, -2, .4), (-2.0, -4.4, 1), (-3.0, -4.4, 1), (-5.4, -1.3, 1.2), (-5.4, 1.3, 1.2)], 2.75, 3.5)
    pl = pl + prism([(-5.5, 1.2), (-2, 4.2), (-2, -4.2), (-5.5, -1.2)], h, 2.8) + cyl('y', 1.25, 3.4, 6.7)
    pl = pl - fuse(*[cyl('y', .505, -8, 8, c) for c in ((-3.05, 3.25), (-3.05, -3.25), (-4.5, 0))]); tr = [pl, flip(pl)]
    bolts = [cyl('y', .5, -4.1, 4.1, c) + hexnut('y', 1.6, -4.3, -3.5, c) + hexnut('y', 1.6, 3.5, 4.2, c) for c in ((-3.05, 3.25), (-3.05, -3.25), (-4.5, 0))]
    return b, [pipe('y', 1.0, .8125, -1.24, 1.24, (fx, fz))], tr + bolts
def die(P):
    d = P.gear_K4s.dieHalf; R = P.gear_K4s.bar; arc = lambda z, o: R - math.sqrt((R + o) ** 2 - z * z)
    zs = np.linspace(-d, d, 5); return prism([(arc(z, 1.215), z) for z in zs][::-1] + [(arc(z, -1.215), z) for z in zs], -1.25, 1.25) - cyl('y', 1.0, -3, 3)
def die_bush(P): return pipe('y', 1.0, .8125, -1.24, 1.24)

def ecc_crank(P):
    """Return crank: origin at the main axle, crank pin at +X, eccentric pin at (0, +ecc)."""
    c = P.crank; e = P.gear_K4s.ecc; ym, yg = -P.main_y, -P.gear_y; l = P.rods_K4s.main_pin_l / 2; y0 = ym - l - .1; y1 = yg + 1.55
    d = np.array([-c, e]) / math.hypot(c, e); n = np.array([-d[1], d[0]]); p, q = np.array([c, 0]), np.array([0, e])
    arm = prism([tuple(p + n * 3.6 - d * 1), tuple(p + n * 3.4 + d * 2), tuple(q + n * 1.9), tuple(q - n * 1.9), tuple(p - n * 3.4 + d * 2), tuple(p - n * 3.6 - d * 1)], y1, y0)
    arm = fuse(arm, cyl('y', 3.9, y1, y0, (c, 0)), cyl('y', 2.1, y1, y0, (0, e)))
    arm = arm - prism([tuple(p - d * 5 + n * .12), tuple(p + n * .12), tuple(p - n * .12), tuple(p - d * 5 - n * .12)], y1 - 1, y0 + 1) - cyl('y', 2.6, y1 - 1, y0 + 1, (c, 0))
    ep = cyl('y', 1.18, yg - 1.5, y1 + .2, (0, e)) + cyl('y', 1.7, yg - 1.75, yg - 1.5, (0, e)) + hexnut('y', 2, yg - 2.6, yg - 1.75, (0, e))
    a = math.degrees(math.atan2(n[1], n[0])); s = p - d * 3.1
    bolt = Pos(s[0], (y0 + y1) / 2, s[1]) * Rot(0, -a, 0) * (cyl('x', .55, -4.3, 4.0) + hexnut('x', 1.6, 2.9, 4.0, (0, 0)) + hexnut('x', 1.6, -4.2, -2.9, (0, 0)))
    return arm, [ep, bolt]
