"""12 in piston valve, RAG April 1915 fig 15, with its spindle and valve crosshead. Origin at the spool centre."""
from kit import *
from rods import hexnut
def spool(P):
    V = P.valve_K4s; a = V.len_between_rings / 2; b = V.len_over_rings / 2; e = V.len_over_all / 2; r = P.valve.dia / 2; f = V.follower_d / 2; s = V.seat_d / 2; t = .1875; q = V.body_id / 2
    body = pipe('x', q + V.body_t, q, -a + 4.2, a - 4.2)          # tube butt-welded to the flanged heads
    fl = rev([(a - 4.2, q), (a - 4.2, q + t), (a - 3.7, q + t, 2.6), (a - .7, q + .9, 3), (a - .17, s + .55, .2), (a - .17, f), (a, f), (a, s - .4, .3), (a - .55, q + .75, 3), (a - 3.6, q, 2.6)])
    ring = lambda x: pipe('x', r + .016, r - .44, x, x + V.ring_w)
    bull = rev([(a + .52, r - .03), (b - .52, r - .03), (b - .52, r - .45), (b, r - .45), (b, s), (a, s), (a, r - .45), (a + .52, r - .45)]) - pipe('x', r - .28, s + .3, a + .9, b - .9)
    foll = rev([(b, f), (e, f - .3, .2), (e, s - .3, .1), (a, s - .55), (a, s), (b, s)])
    hub = pipe('x', 1.7, V.stem_d / 2, b - 1.6 - V.hub_l, b - 1.6)
    arms = [Rot(45 + 90 * i, 0, 0) * prism([(b - 3.9, 1.5), (b - 1.8, 1.5), (e - .15, s - .3), (e - 1.9, s - .3)], -.22, .22) for i in range(4)]
    end = [fl, bull, foll, hub] + arms; mk = lambda s: mirror(s, about=Plane.YZ)
    rods = [cyl('x', .3125, -b + 1, b - 1, (0, 0 + sg * 2.05)) for sg in (1, -1)]
    return dict(body=[body, fuse(*end[:1]), mk(fl)], ci=[bull, mk(bull)], steel=[fuse(foll, hub, *arms), mk(fuse(foll, hub, *arms))] + rods, rings=[ring(x) for x in (a, b - .5, -a - .5, -b)])
def spindle(P, xpin):
    """Stem, nuts, and valve crosshead whose pin carries the combination lever at x = xpin (negative)."""
    V = P.valve_K4s; r = V.stem_d / 2 - .01; b = V.len_over_all / 2
    stem = cyl('x', r, -b + .2, b + 2) + cyl('x', 1.25, xpin + 7.3, -b + .4) + cyl('x', 1.25, b, b + 13) + hexnut('x', 3.4, b - 1.4, b + .1, (0, 0)) + hexnut('x', 3.4, -b - .1, -b + 1.4, (0, 0))
    xh = box(xpin - 4, xpin + 8, -2.4, 2.4, -1.6, 1.6) + box(xpin - 4, xpin + 6, -3.75, 3.75, -.95, .95) - box(xpin - 5, xpin + 5, -1.8, 1.8, -3, 3) + cyl('x', 1.9, xpin + 7.5, xpin + 10) + hexnut('x', 3, xpin + 10, xpin + 11.2, (0, 0)) - cyl('y', .75, -5, 5, (xpin, 0))
    pin = cyl('x', .3, xpin + 8.4, xpin + 8.8)
    return stem, xh, pin
