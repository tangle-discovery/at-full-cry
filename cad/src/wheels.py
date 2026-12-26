"""Wheel sets. Reference attitude: right crank pin at +X (front dead centre), left pin at -Z (90 deg ahead, running forward) or +Z, as wheels_K4s.left_ahead says."""
from kit import *
from rods import hexnut
def driver(P, kind):
    """kind: 'main' | 'side'. Returns material -> [solids], and instanced spokes."""
    W = P.wheels_K4s; R = P.axle_z; yi = W.back_to_back / 2; yo = yi + W.tyre_w; ri = R - W.tyre_t; rr = ri - 2.6; c = P.crank; hub = W.hub_d / 2
    main = kind == 'main'; Rk = P.rods_K4s; ys = P.side_y; out = {}
    ty = rev([(yi, ri), (yi, R + W.flange - .5), (yi + .45, R + W.flange, .35), (yi + 1.0, R + W.flange - .15, .4), (yi + 1.55, R + .05, .5), (yo - .4, R - .12), (yo, R - .5), (yo, ri)], 'y')
    rim = rev([(yi + .4, ri), (yi + .4, rr + .4, .4), (yo - .5, rr + .4, .4), (yo - .5, ri)], 'y')
    yh = 34.2; yb = ys - (Rk.side_main_l if main else Rk.side_pin_l) / 2 - .06
    h = cyl('y', hub, yi - .6, yh)
    rp = 7.2 if main else 5.6
    ang = math.asin(max(-.9, min(.9, (hub - rp) / c))) if hub > rp else 0; n = np.array([math.sin(ang), math.cos(ang)])
    web = prism([(0 + n[0] * hub, n[1] * hub), (c + n[0] * rp, n[1] * rp), (c + n[0] * rp, -n[1] * rp), (n[0] * hub, -n[1] * hub)], yi + .6, yb)
    boss = cyl('y', rp, yi + .3, yb, (c, 0))
    r0, hw = (27.0, 1.12) if main else (29.2, .72)          # crescent at the rim, as the photograph shows (spokes visible to about 30 in)
    r0 *= R / 40; ts = np.linspace(-hw, hw, 13); q = [(-(rr + .6) * math.cos(t), (rr + .6) * math.sin(t)) for t in ts] + [(-r0 * math.cos(t) / math.cos(t * .28), r0 * math.sin(t) / math.cos(t * .28)) for t in ts[::-1]]
    bal = prism(q, yi + .9, yo + (.9 if main else .2))
    ctr = fuse(h, web, boss, rim) - cyl('y', W.axle_d / 2, 0, yh + 1) - cyl('y', 4.6 if main else 3.4, yi + .3, yb + 1, (c, 0))
    axle = pipe('y', W.axle_d / 2, W.axle_bore / 2, -yh - .02, yh + .02)
    pins = []
    if main:
        e = P.main_y + Rk.main_pin_l / 2; m0 = P.main_y - Rk.main_pin_l / 2
        pins = [rev([(yi + .3, 4.6), (yb, 4.6), (yb, Rk.side_main_d / 2), (m0, Rk.side_main_d / 2, .3), (m0, Rk.main_pin_d / 2, .2), (e, Rk.main_pin_d / 2), (e, 2.55), (e + 1.9, 2.55), (e + 1.9, 1.2), (yi + .3, 1.2)], 'y', (c, 0))]
    else:
        e = ys + Rk.side_pin_l / 2
        pins = [rev([(yi + .3, 3.4), (yb, 3.4), (yb, Rk.side_pin_d / 2), (e, Rk.side_pin_d / 2), (e, 3.7, .2), (e + .9, 3.6, .3), (e + .9, 1), (yi + .3, 1)], 'y', (c, 0))]
    n = W.spokes; r0, r1 = hub - .3, rr + .7
    w1 = Wire(Edge.make_ellipse(1.6, 1.0, Plane((r0, yi + 3.2, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)))); w2 = Wire(Edge.make_ellipse(1.25, .8, Plane((r1, yi + 2.7, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))))
    sp = Part(Solid.make_loft([w1, w2]).wrapped); sps = []
    for i in range(n):
        t = 2 * math.pi * (i + .5) / n
        if abs((t + math.pi) % (2 * math.pi) - math.pi) < .25: continue   # hidden inside the crank boss
        sps.append(t)
    la = W.left_ahead                       # degrees; a turn of +90 about y carries a pin from +X to -Z
    def side(s, sgn):                       # right side is y<0, turned so its pin is at +X
        return Rot(180, 0, 0) * s if sgn < 0 else Rot(0, la, 0) * s
    res = dict(tyre=[], wheel_paint=[], balance=[], steel_ground=[axle], steel_pin=[], spokes=[])
    for sg in (-1, 1):
        res['tyre'].append(side(ty, sg)); res['wheel_paint'] += [side(ctr, sg)]; res['balance'].append(side(bal, sg)); res['steel_pin'] += [side(x, sg) for x in pins]
        for t in sps:                       # quaternion of the instanced spoke
            Q = (Rot(180, 0, 0) if sg < 0 else Rot(0, la, 0)) * Rot(0, -math.degrees(t), 0); res['spokes'].append(Q)
    return res, sp
def disc_set(P, d, jd, kind='truck'):
    """Truck / tender / trailer wheel set."""
    W = P.wheels_K4s; R = d / 2; yi = W.back_to_back / 2; yo = yi + W.tyre_w; b = 2.6 if R < 20 else 3.0; ri = R - b
    ty = rev([(yi, ri), (yi, R + 1), (yi + .45, R + 1.1, .35), (yi + 1.5, R, .5), (yo - .4, R - .12), (yo, R - .5), (yo, ri)], 'y')
    h = 5.4 if R < 20 else 7
    disc = rev([(yi + .4, ri), (yi + .4, ri - 1.6, .4), (yi + 2.2, ri - 2, 1), (yi + 1.6, h + 1.5, 1), (yi - .4, h, .8), (yi - .4, jd / 2), (yo + .8, jd / 2), (yo + .8, h, .5), (yi + 3.6, h + 1.2, 1), (yi + 3.8, ri - 2.2, 1), (yo - .5, ri - 1.6, .4), (yo - .5, ri)], 'y')
    ax = cyl('y', jd / 2 + .3, -yi - .5, yi + .5) + cyl('y', jd / 2, -yo - (9 if kind != 'truck' else 1), yo + (9 if kind != 'truck' else 1))
    return dict(tyre=[ty, flip(ty)], wheel_paint=[disc, flip(disc)], steel_ground=[ax])
