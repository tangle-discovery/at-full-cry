"""Main rod, side rods: RAG March 1915 figs 11 and 12."""
from kit import *

def blend(R, Rb, h, s):
    """Fillet region between an eye of radius R at the origin and a shank edge at height h; s=+1 shank toward +x."""
    cz = h + Rb; cx = math.sqrt(max(1e-6, (R + Rb) ** 2 - cz ** 2)); t = np.array([cx, cz]) * R / (R + Rb)
    a0 = math.atan2(t[1] - cz, t[0] - cx); a1 = -math.pi / 2; m = (a0 + a1) / 2 if abs(a0 - a1) < math.pi else (a0 + a1) / 2 + math.pi
    if abs(a0 - a1) > math.pi: a0 += 2 * math.pi if a0 < 0 else -2 * math.pi; m = (a0 + a1) / 2
    mid = (cx + Rb * math.cos(m), cz + Rb * math.sin(m))
    P = lambda u, v: (s * u, 0, v)
    def region(sg):
        es = [Edge.make_line(P(0, 0), P(t[0], sg * t[1])), Edge.make_three_point_arc(P(t[0], sg * t[1]), P(mid[0], sg * mid[1]), P(cx, sg * h)),
              Edge.make_line(P(cx, sg * h), P(cx, 0)), Edge.make_line(P(cx, 0), P(0, 0))]
        return Face(Wire(es))
    return cx, [region(1), region(-1)]
def exf(f, y0, y1): return Part(Solid.extrude(mv(f, y=y0), Vector(0, y1 - y0, 0)).wrapped)

def hexnut(ax, af, a, b, c):
    r = af / math.sqrt(3); pts = [(r * math.cos(math.radians(60 * i + 30)), r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    pl = {'y': 'XZ', 'x': 'YZ', 'z': 'XY'}[ax]; return prism([(c[0] + u, c[1] + v) for u, v in pts], a, b, pl)

def main_rod(P):
    """Origin at the wrist pin, big end at x = -length."""
    R = P.rods_K4s; L = P.rods.main_len; b = -L; w = R.main_flange_w / 2; hb, hf = R.main_depth_back / 2, R.main_depth_front / 2
    sh = prism([(-9, hf), (-9, -hf), (b + 14, -hb), (b + 14, hb)], -w, w)
    pk = prism([(-13.2, hf - 1.125, .5), (-13.2, -hf + 1.125, .5), (b + 13.6, -hb + 1.375, .5), (b + 13.6, hb - 1.375, .5)], R.main_web / 2, 3)
    sh = sh - pk - flip(pk)
    # front (crosshead) stub, 5 15/32 wide with the wedge adjusted brass
    fe = prism([(5.875, 4.375, 3), (5.875, -4.375, 3), (-10.5, -4.375, 2.4), (-14, -hf), (-14, hf), (-10.5, 4.375, 2.4)], -2.36, 2.36)
    fe = fe - prism([(3.5, 3, .5), (3.5, -3, .5), (-3.5, -3, .5), (-3.5, 3, .5)], -4, 4) - prism([(-3.4, 2.2, .4), (-3.4, -2.2, .4), (-6.9, -2.2, .4), (-6.9, 2.2, .4)], -4, 4)
    fe = fe - box(-14.5, -9.4, 1.81, 4, -5, 5) - box(-14.5, -9.4, -4, -1.81, -5, 5)
    br1 = box(-3.5, 3.5, -2.734, 2.734, -3, 3) - cyl('y', R.wrist_pin_d / 2, -4, 4)
    wedge = box(-6.7, -3.6, -2, 2, -2.1, 2.1); wbolt = cyl('z', .55, -5.6, 1, (-6.2, 0)) + hexnut('z', 1.5, -6.3, -5.4, (-6.2, 0))
    # back stub: solid jaws closed by a block and a through bolt
    be = prism([(b + 17, hb, 6), (b + 8.2, 6.375, 4), (b - 3.4, 6.375, 1.2), (b - 4.625, 7.75, .3), (b - 12, 7.75, .3), (b - 12, 4.5, .1), (b - 5.125, 4.5, .1), (b - 5.125, 4.375, .1),
                (b + 5, 4.375, .9), (b + 5, -4.375, .9), (b - 5.125, -4.375, .1), (b - 5.125, -4.5, .1), (b - 12, -4.5, .1), (b - 12, -7.75, .3), (b - 4.625, -7.75, .3), (b - 3.4, -6.375, 1.2), (b + 8.2, -6.375, 4), (b + 17, -hb, 6)], -2.5, 2.5)
    be = be & (box(b - 9.5, b + 40, -3, 3, -9, 9) + cyl('z', 2.5, -9, 9, (b - 9.5, 0)))
    be = be - box(b + 12.5, b + 18, 1.8125, 3, -9, 9) - box(b + 12.5, b + 18, -3, -1.8125, -9, 9) - pk - flip(pk)
    blk = box(b - 10.4, b - 5.2, -2.45, 2.45, -4.45, 4.45)
    key = prism([(b - 8.6, 10.6, .3), (b - 6.1, 10.6, .3), (b - 6.1, -8.4), (b - 7.4, -8.4)], -.85, .85)
    bolt = cyl('z', 1.1, -11.6, 7.8, (b - 9.375, 0)) + hexnut('z', 3.2, -9.4, -8.15, (b - 9.375, 0)) + hexnut('z', 3.2, -10.7, -9.45, (b - 9.375, 0)) + cyl('z', 1.55, 7.75, 8.6, (b - 9.375, 0))
    l = R.main_pin_l / 2
    br2 = cyl('y', 5.625, -3, 3, (b, 0)) & box(b - 5, b + 5, -4, 4, -4.375, 4.375); br2 = br2 + box(b - 5, b + 5, -2.5, 2.5, -4.375, 4.375) + cyl('y', 5.375, -l, -2.5, (b, 0)) + cyl('y', 5.375, 2.5, l, (b, 0))
    br2 = br2 - cyl('y', R.main_pin_d / 2, -5, 5, (b, 0))
    cup = pipe('z', 2, 1.5, 6.3, 8.75, (b, 0)) + hexnut('z', 2.4, 8.7, 9.6, (b, 0)) + cyl('z', 1.9, 8.3, 8.75, (b, 0))
    blk = blk - key - cyl('z', 1.11, -12, 9, (b - 9.375, 0)); steel = fuse(sh, fe, be) - key - cyl('z', 1.11, -12, 9, (b - 9.375, 0))
    return dict(rod=steel, brass=[br1, br2], fit=[wedge, wbolt, blk, key, bolt, cup])

def eye(R, y, x=0): return cyl('y', R, -y, y, (x, 0))
def knuckle(P):
    """Knuckle pin, washer and two nuts, one solid, and the bush of the tongue: RAG March 1915 fig. 12, which draws this joint whole. Origin at the pin, large end at +Y (inboard on the right side).
    One cone, 7 11/32 at the large end, 1 in 6 on diameter, broken by the 7 in journal. Bush outside diameter, nut size and key length are scaled."""
    h = P.rods_K4s.knuckle_gap / 2; t = h + 31 / 32 + 1 / 16; r = lambda y: P.rods_K4s.knuckle_pin_big / 2 - (t - y) / 12          # stands 1/16 proud at the large end
    a, b, c = t - 1, t - 3, t - 4; pin = rev([(t, r(t)), (a, r(a)), (a, 3.496), (b, 3.496), (b, r(b)), (c, r(c)), (c, 1.75), (c - 2.5625, 1.75), (c - 2.5625, 1.625), (c - 3.3125, 1.625), (c - 3.3125, 1), (b - .6, 1), (b, 2.5), (t, 2.5)], 'y')
    w = -h - 31 / 32; nuts = [pipe('y', 4.5, 1.77, w - .5, w)] + [hexnut('y', 5.5, w - q - 1, w - q, (0, 0)) - cyl('y', 1.75, -9, 9) for q in (.5, 1.5)]
    key = box(-r(t) - .11, -r(t) + .4, a + .06, t - 1 / 16, -.245, .245); return pin + key + nuts[1] + nuts[2] + nuts[0], pipe('y', P.rods_K4s.knuckle_bush_od / 2, 3.5, -1, 1) - cyl('z', .125, 3, 6), r, t, pin + key, nuts
def side_rods(P):
    """front: origin at the main crank pin, forward eye at +spacing, knuckle at -knuckle. rear: origin at the knuckle pin, eye behind."""
    R = P.rods_K4s; S = P.wheels.driver_spacing; k = P.rods.knuckle_from_main; h = R.side_depth / 2; w = R.side_flange_w / 2
    def shank(a, b): return box(a, b, -w, w, -h, h)
    def pocket(a, b):
        q = prism([(a, h - .75, .375), (b, h - .75, .375), (b, -h + .75, .375), (a, -h + .75, .375)], R.side_web / 2, 5); return q, flip(q)
    def cup(x, z): return pipe('z', 1.75, 1.5, z - .6, z + 2.375, (x, 0)) + cyl('z', 1.65, z + 1.9, z + 2.4, (x, 0)) + hexnut('z', 2, z + 2.3, z + 3.1, (x, 0))
    ce, fe = blend(5.5, 7.5, h, -1); cm, fm = blend(7.375, 12, h, 1)
    y4 = R.side_eye_w / 2
    f = fuse(eye(7.375, y4), eye(5.5, y4, S), shank(3, S - 3), *[exf(q, -w, w) for q in fm], *[mv(exf(q, -w, w), x=S) for q in fe])
    # neck and tongue to the knuckle: 9 in deep, 2 in thick tongue in a fork
    f = f + prism([(-1, 5.6), (-5, 5.4, 6), (-k + 5, 4.5, 6), (-k, 4.5), (-k, -4.5), (-k + 5, -4.5, 6), (-5, -5.4, 6), (-1, -5.6)], -1, 1) + eye(R.eye_knuckle_d / 2, 1, -k) + prism([(-1, 5.6), (-5.5, 5.2, 2), (-7.2, 4.4), (-7.2, -4.4), (-5.5, -5.2, 2), (-1, -5.6)], -y4, y4)
    q1, q2 = pocket(9.5, S - 6.2); f = f - q1 - q2 - cyl('y', 5.6, -5, 5) - cyl('y', 4.1, -5, 5, (S, 0)) - cyl('y', R.knuckle_bush_od / 2, -5, 5, (-k, 0)) - cyl('z', .125, 3, 7, (-k, 0))
    m = R.side_main_l / 2; e = R.side_pin_l / 2
    bf = [pipe('y', 5.6, R.side_main_d / 2, -m, m) + pipe('y', 6.125, R.side_main_d / 2, -m, -2) + pipe('y', 5.5, R.side_main_d / 2, 2, m), mv(pipe('y', 4.1, 3, -e, e), x=S) + pipe('y', 4.125, 3, -e, -2, (S, 0))]
    kp, kb, kr, kt = knuckle(P)[:4]; hg = R.knuckle_gap / 2; cf = [cup(0, 7.375), cup(S, 5.5), mv(kb, x=-k)]
    D = S - k; ck, fk = blend(6.25, 12, h, -1); ce, fe = blend(5.5, 7.5, h, 1)
    r = fuse(eye(6.25, y4), eye(5.5, y4, -D), shank(-D + 3, -3), *[exf(q, -y4, y4) for q in fk], *[mv(exf(q, -w, w), x=-D) for q in fe])
    q1, q2 = pocket(-D + 6.2, -9.5); r = r - box(-7.6 + hg, 9, -hg, hg, -9, 9) - cyl('z', hg, -9, 9, (-7.6 + hg, 0)) - q1 - q2 - cyl('y', 4.1, -5, 5, (-D, 0)) - rev([(4, kr(4)), (-4, kr(-4)), (-4, 0), (4, 0)], 'y') - box(-kr(kt) - .125, 0, hg, 4, -.25, .25)          # taper holes for the knuckle pin, keyway in the inboard cheek
    br = [mv(pipe('y', 4.1, 3, -e, e), x=-D) + pipe('y', 4.125, 3, -e, -2, (-D, 0))]
    return dict(front=f, front_brass=bf, front_fit=cf, rear=r, rear_brass=br, rear_fit=[cup(-D, 5.5), box(-1, 1, -1, 1, 6.0, 6.75) - cyl('y', 6.25, -2, 2) - cyl('z', .125, 5, 7), kp])
