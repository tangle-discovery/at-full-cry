"""Piston, hollow extended rod, single-bar crosshead: RAG March 1915 figs 8, 9, 9A, 10. Origin at the wrist pin."""
from kit import *
from rods import hexnut

def tip_x(P): return P.crosshead_K4s.neck_len - 9 - .75
def piston_x(P): return tip_x(P) + P.rod_B - P.piston_K4s.hub_from_face + P.piston_K4s.rim_w / 2

def piston(P):
    K = P.piston_K4s; x0 = tip_x(P) + P.rod_B - K.hub_from_face; R = K.d / 2 + P.db / 2; ri = R - K.rim_t; g = K.ring_depth + .0625; q = K.ring_w
    a = [(x0, 2.6 + .0), ]
    prof = [(x0, R), (x0 + .5, R), (x0 + .5, R - g), (x0 + .5 + q, R - g), (x0 + .5 + q, R), (x0 + .5 + q + .625, R), (x0 + .5 + q + .625, R - g), (x0 + .5 + 2 * q + .625, R - g), (x0 + .5 + 2 * q + .625, R),
            (x0 + 3.25, R), (x0 + 3.25, ri, .5), (x0 + K.web_t_rim * 1.19, ri, .4), (x0 + 3.05 + K.web_t_hub * 1.19, 5.4, 1.6), (x0 + 6.0, K.hub_d / 2, .8), (x0 + 7.5, K.hub_d / 2), (x0 + 7.5, K.fit_d / 2), (x0 + 3, K.fit_d / 2), (x0 + 3, 3.5, .2), (x0 + 3.7, 4.6, 1.2), (x0, ri + .1, .9)]
    rings = [rev([(x0 + .51 + i * (q + .625), R + .094), (x0 + .49 + q + i * (q + .625), R + .094), (x0 + .49 + q + i * (q + .625), R - .6), (x0 + .51 + i * (q + .625), R - .6)]) for i in (0, 1)]
    return rev(prof), rings

def rod(P):
    K = P.piston_K4s; t = tip_x(P); B, A = P.rod_B, P.rod_A; b = K.rod_bore / 2; r = P.cylinder.rod_d / 2; e = A - 6.75; td = K.tail_d / 2
    o = [(0, .78), (.75, .78), (.75, 2.3125), (9.75, 2.594), (10.6, r, 1.5), (B - .875, r, .5), (B - .375, K.collar_d / 2), (B, K.collar_d / 2), (B, K.fit_d / 2), (B + 4.375, K.fit_d / 2), (B + 4.375, 2), (B + 6.875, 2),
         (B + 6.875, td), (e, td), (e, 1.25), (A - 1.875, 1.25), (A - 1.875, .625), (A, .625)]
    i = [(A, .1), (A - 2, .1), (A - 2, .5), (e + 1, .875), (e - 1.5, b), (B + 9, b), (B + 6, .75), (B - .5, .75), (B - 4, b), (13, b), (9.75, 1.6), (9, .7), (0, .7)]
    return rev([(t + q[0], *q[1:]) for q in o + i])
def nut(P):
    t = tip_x(P) + P.rod_B; return hexnut('x', 6.6, t + 4.6, t + 6.8, (0, 0)) - cyl('x', 2, t, t + 9)
def tail_shoe(P):
    t = tip_x(P) + P.rod_A - 6.75; return pipe('x', 2.22, 1.25, t + .05, t + 5.0) - pipe('x', 1.8, 1.25, t + 1.4, t + 3.9) , hexnut('x', 2, t + 5.3, t + 6.4, (0, 0)) + cyl('x', 1.75, t + 5, t + 5.35)

def crosshead(P):
    X = P.crosshead_K4s; T = X.shoe_top; s = X.shoe_len / 2; n = X.neck_len
    shoe = box(-s, s, -6, 6, T - X.shoe_t, T); tin = box(-s, s, -6, 6, T, T + .125) + box(-s, s, 3.05, 6, T - X.shoe_t - .125, T - X.shoe_t) + box(-s, s, -6, -3.05, T - X.shoe_t - .125, T - X.shoe_t)
    elev = prism([(-s, T - 1), (-s, T - 2.7, .6), (-6.6, T - 3.6, 2.5), (-4.4, T - 6.1, 3), (-5.3, 1.5, 2), (-5.3, -1.0, 2), (-3.4, -4.2, 1), (-2.1, -5.8, 1), (2.1, -5.8, 1), (3.3, -4.6, 1.5), (5.2, -4.25, 1.5), (n - 3, -4.25), (n - 3, 4.25), (7.6, 4.25, 1.2), (7.6, T - 3.6, 2.2), (s, T - 2.9, .6), (s, T - 1)], 0, 7)
    prof = prism([(3.0, T - 1), (3.0, T - 2.7), (4.0, 5.0, .5), (4.75, 4.3, .4), (4.75, -5.9), (3.125, -5.9), (3.125, 4.6, .4), (2.375, T - 3.3, .3), (2.375, T - 1)], -s - 1, n, 'YZ')
    c = fuse(elev & prof, cyl('y', 5.5, 3.125, 4.75), pipe('y', 4.375, 2.7, 2.75, 5.25))
    c = c - rev([(2.7, 2.98), (5.3, 3.1), (5.3, 0), (2.7, 0)], 'y')
    body = fuse(shoe, c, flip(c), box(-2.1, 2.1, -4.6, 4.6, -6.25, -5.25), box(6.375, 7.375, -4.6, 4.6, -4.25, 4.25), cyl('x', 4.25, 7, n), rev([(n - 3, 5.5, .4), (n, 5.5, .5), (n, 1), (n - 3, 1)]),
                box(-4.2, -3.7, -2.6, 2.6, 6.2, T - 1), box(3.7, 4.2, -2.6, 2.6, 6.2, T - 1), box(7, n - 2.5, -4.5, 4.5, -3.2, 3.2))
    bore = rev([(n - 9, 2.3125), (n + .1, 2.6), (n + .1, 0), (n - 9, 0)]) + cyl('x', .8, 6, 8)
    slot = Rot(30, 0, 0) * (box(n - 6.5, n - 2.5, -8, 8, -.6875, .6875)); key = Rot(30, 0, 0) * prism([(n - 6.4, .66), (n - 2.55, .66), (n - 2.55, -.66), (n - 6.4, -.66)], -6.4, 6.4)
    body = body - bore - slot
    r = P.rods_K4s.wrist_pin_d / 2; yo = P.union_y - P.main_y
    pin = cyl('y', r, -2.75, 2.75) + rev([(2.75, r + .23), (5.2, r + .33), (5.2, 0), (2.75, 0)], 'y') + rev([(-2.75, r + .23), (-5.3, r + .33), (-5.3, 0), (-2.75, 0)], 'y') + cyl('y', 1.37, -yo - 1.1, -5.2) - cyl('y', .8, -yo - 2, 6)
    pin = pin + hexnut('y', 2.4, -yo - 2.1, -yo - 1.2, (0, 0)) + cyl('y', 1.7, -yo - 1.2, -yo - 1.05)
    return dict(body=body, tin=tin, pin=pin, key=key)
