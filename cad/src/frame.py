"""Cast frames, spring rigging, brakes, guides, link bracket, trucks. World coordinates."""
from kit import *
from rods import hexnut
def frames(P):
    a, b = P.layout_K4s.frame_y; z = P.axle_z; f, m, r = P.drv_x; xc = P.cyl_x; top = z + 15; rail = z + 9.5; lo = z - 12; T = P.trim_K4s; e = T.beam_x0 - 5
    pts = [(f + 40, top - 2, 3), (xc - 24, z + 9, 2), (xc + 24, z + 9), (xc + 32, T.deck_z - .5), (e + 5, T.deck_z - .5, 1), (e + 5, z - 1, 1), (xc + 24, z - 5), (xc - 22, z - 5, 2), (f + 34, z - 2, 4), (f + 22, lo, 3), (r - 24, lo, 3), (r - 34, z + 2, 5), (P.ring_x0 + 34, z + 2, 3), (P.ring_x0 + 20, z - 3, 2), (P.ring_x0 - 4, z - 3), (P.ring_x0 - 4, z + 11), (r - 40, z + 11, 4), (r - 26, top, 3), (f + 26, top, 6)]
    s = prism(pts, a, b)
    for x in (f, m, r): s = s - prism([(x - 8, lo - 1), (x + 8.6, lo - 1), (x + 8, z + 8.6, 1.5), (x - 8, z + 8.6, 1.5)], a - 1, b + 1)
    for x0, x1 in ((r + 14.5, m - 14.5), (m + 14.5, f - 14.5)): s = s - prism([(x0, z - 7.5, 4), (x0, rail, 4), (x1, rail, 4), (x1, z - 7.5, 4)], a - 1, b + 1)
    s = s - prism([(P.ring_x0 + 44, z + 5, 1), (P.ring_x0 + 44, z + 8, 1), (r - 44, z + 8, 1), (r - 44, z + 5, 1)], a - 1, b + 1)
    bind = [prism([(x - 13, lo - 1.5, .5), (x - 13, lo - .02), (x + 13, lo - .02), (x + 13, lo - 1.5, .5)], a + .3, b - .3) + cyl('z', .8, lo - 3, lo + .5, (x - 11, (a + b) / 2)) + cyl('z', .8, lo - 3, lo + .5, (x + 11, (a + b) / 2)) for x in (f, m, r)]
    boxes = [prism([(x - 7.9, z - 8.5, .5), (x - 7.9, z + 8, 2), (x + 7.9, z + 8, 2), (x + 7.9, z - 8.5, .5)], a - 1.6, b + 2.05) - cyl('y', P.wheels_K4s.axle_d / 2 + .02, a - 3, b + 4, (x, z)) for x in (f, m, r)]
    ties = [box(x - 1, x + 1, -a, a, z - 9, z + 9) + box(x - 5, x + 5, -a, a, z + 8, z + 9.2) for x in ((f + m) / 2, (m + r) / 2)] + [box(f + 33, f + 35, -a, a, z - 1, z + 11)]
    d = T.deck_z; x0, x1, w = T.beam_x0, T.beam_x1, T.deck_w / 2; hb = T.beam_w / 2          # front end from the side photograph: flat deck with a deep edge, a narrower beam under it, the tail-rod tubes passing outside the beam
    ties.append(prism([(x0, 32, .6), (x0, d - .5), (x1 - .6, d - .5), (x1 - .6, 32, .6)], -hb, hb) - box(x0 - 1, x0 + 7, a + 7, hb - 1.2, 34, d - 1.7) - box(x0 - 1, x0 + 7, 1.2 - hb, -a - 7, 34, d - 1.7) - box(x0 - 1, x0 + 7, 1.2 - a, a - 1.2, 34, d - 1.7) - box(x1 - 6.5, x1 + 1, -3, 3, 31, 38.4))
    ties.append(prism([(T.deck_x0, -w), (T.deck_x0, w), (x1, w, 5), (x1, -w, 5)], d - .5, d, 'XY') + (prism([(T.deck_x0, -w), (T.deck_x0, w), (x1, w, 5), (x1, -w, 5)], d - T.deck_edge, d - .4, 'XY') - prism([(T.deck_x0 - 1, -w + .5), (T.deck_x0 - 1, w - .5), (x1 - .5, w - .5, 4.5), (x1 - .5, -w + .5, 4.5)], d - T.deck_edge - 1, d, 'XY')) + prism([(-12, d - .1), (12, d - .1), (10.5, d + 2.4, .8), (-10.5, d + 2.4, .8)], x0, x1 - .8, 'YZ'))
    c = sum(P.trk_x) / 2; ties.append(box(c - 9, c + 9, -a, a, z - 5, z - 1) + cyl('z', 8, P.wheels.truck_d / 2 + 13, z - 4, (c, 0)))          # engine truck centre casting
    q = P.ring_x0 - 4; ties.append(box(q, q + 8, -a, a, z - 2.5, z + 10.5)); ties.append(box(P.tnd_x[0] + 27, q, -3, 3, z - 1.5, z + 1))          # rear tie and drawbar
    # brake cylinder carrier, and the cross-tie behind the drivers with the trailing truck's hinge pin
    k = r - 28; ties.append(box(k - 9.5, k + 9.5, -a, a, z + 8.6, z + 10) - cyl('z', 8.62, z + 8, z + 11, (k, 8.98)) - cyl('z', 8.62, z + 8, z + 11, (k, -8.98)))
    ties.append(box(r - 50, r - 39, -a, a, z + 2.4, z + 4.4) + cyl('z', 2, P.wheels.trailer_d / 2 - 4, z + 3, (r - 44, 0)))
    return dict(cast=[s, flip(s)], fit=[q for x in bind for q in (x, flip(x))] + ties, boxes=[q for x in boxes for q in (x, flip(x))])
def trucks(P):
    z = P.wheels.truck_d / 2; a, b = P.trk_x; yb = 21; c = (a + b) / 2
    fr = prism([(b - 11, z + 6, 2), (b - 11, z - 6, 1), (b + 11, z - 6, 1), (b + 12, z + 3, 3), (a - 12, z + 3, 3), (a - 11, z - 6, 1), (a + 11, z - 6, 1), (a + 11, z + 6, 2), (a - 8, z + 9.5, 4), (b + 8, z + 9.5, 4)], yb - 2, yb + 2) - box(b - 5, b + 5, 0, 60, z - 7, z + 5) - box(a - 5, a + 5, 0, 60, z - 7, z + 5)
    bx = [box(x - 5, x + 5, yb - 4, yb + 4, z - 5, z + 5) - cyl('y', 3.57, 0, 60, (x, z)) for x in (a, b)]
    bol = box(c - 7, c + 7, 2 - yb, yb - 2, z + 4, z + 9.4) + cyl('z', 8, z + 9, z + 13, (c, 0)); tie = [box(b + 13, b + 15, -yb, yb, z, z + 7), box(a - 15, a - 13, -yb, yb, z, z + 7)]
    x = P.trl_x; zt = P.wheels.trailer_d / 2; y0 = 37; h = P.drv_x[2] - 44          # the arms pass outside the rear drivers' rods and end behind the wheels; trailing truck: one casting, also the rear equaliser
    t = prism([(x - 25, zt - 4, 3), (x - 20, zt - 11, 3), (x - 9, zt - 9, 2), (x - 9, zt + 6, 2), (x + 9, zt + 6, 2), (x + 9, zt - 9, 2), (x + 26, zt - 13, 6), (x + 50, zt - 15, 8), (h - 4, zt - 6, 4), (h, zt - 4, 2), (h, zt + 3, 2), (h - 18, zt + 3, 5), (x + 34, zt - 1, 6), (x + 20, zt + 4, 6), (x + 17, zt + 21, 7), (x - 17, zt + 21, 7), (x - 22, zt + 6, 5)], y0, y0 + 4)
    t = t - prism([(x + 28, zt - 11, 2), (h - 12, zt - 5, 2), (h - 12, zt - 0, 2), (x + 34, zt - 4, 2)], y0 + 3, y0 + 6)
    bt = box(x - 9, x + 9, y0 - 1, y0 + 5.5, zt - 8, zt + 6) - cyl('y', 3.77, 0, y0 + 4.4, (x, zt)); t = t + (box(x + 44, x + 52, 27, y0 + 1, zt + .5, zt + 8.2)); lid = prism([(x - 6, zt - 6, 1), (x - 6, zt + 5, 1), (x + 6, zt + 5, 1), (x + 6, zt - 6, 1)], y0 + 5.4, y0 + 6.6)
    cr = box(x + 40, x + 46, -y0, y0, zt - 12, zt - 5); rad = box(h - 3, h + 3, -y0, y0, zt - 3, zt + 3) + cyl('z', 4.2, zt - 3, zt + 4, (h, 0)) - cyl('z', 2.03, zt - 5, zt + 6, (h, 0))
    return dict(truck=[fr, flip(fr), bol] + tie + [t, flip(t), cr, rad], boxes=[q for b_ in bx for q in (b_, flip(b_))] + [bt, flip(bt), lid, flip(lid)])
def leaf(x, y, z, L=42, n=14, w=5, t=.44, camber=3.4):
    """Laminated spring as one stepped solid: every leaf end shows, the faces between leaves do not."""
    c = lambda q, i: z + i * t - camber * (q / (L / 2)) ** 2; l = [L / 2 * (1 - i / n * .86) for i in range(n)]; right = []
    for i in range(n): right += [(l[i], c(l[i], i)), (l[i], c(l[i], i) + t * .96)]
    low = [(q, c(q, 0)) for q in np.linspace(-L / 2, L / 2, 9)[1:-1]]; pts = low + right + [(-u, v) for u, v in right[::-1]]
    s = prism([(x + u, v) for u, v in pts], y - w / 2, y + w / 2); return [s], box(x - 2.2, x + 2.2, y - w / 2 - .7, y + w / 2 + .7, z - .8, z + n * t + 1.0) - s
def springs(P):
    y = sum(P.layout_K4s.frame_y) / 2; z = P.axle_z + 21; lv = []; ot = []; A = P.axle_z
    for x in P.drv_x:
        l, b = leaf(x, y, z); lv += l; ot.append(b); q = [(x - 5, A + 8), (x + 5, A + 8), (x + 2, z - .8), (x - 2, z - .8)]; ot += [prism(q, y - 4.2, y - 3.1), prism(q, y + 3.1, y + 4.2)]
    f, m, r = P.drv_x
    for x in ((f + m) / 2, (m + r) / 2):
        w = (f - m) / 2 - 21; T = A + 15          # equaliser rocks on the frame between the spring ends and is shackled to them
        ot.append(prism([(x - w + .6, T + .6, .4), (x - w + .6, T + 3, .6), (x, T + 5, 6), (x + w - .6, T + 3, .6), (x + w - .6, T + .6, .4), (x, T, 2)], y - 1.5, y + 1.5) - fuse(*[cyl('y', .6, y - 4, y + 4, (x + s * (w - 1.8), T + 1.8)) for s in (1, -1)]))
        for s in (1, -1): ot.append(fuse(*[box(min(x + s * (w - 2.8), x + s * (w + 1.6)), max(x + s * (w - 2.8), x + s * (w + 1.6)), min(y + e * 2.5, y + e * 3.1), max(y + e * 2.5, y + e * 3.1), T + .6, T + 4.4) for e in (1, -1)], cyl('y', .6, y - 3.1, y + 3.1, (x + s * (w - 1.8), T + 1.8))))
    ot += [cyl('z', .8, A + 15, z - 3.35, (x, y)) for x in (f + 20.4, r - 20.4)]
    xs, zs = P.trl_x + 48, P.wheels.trailer_d / 2 + 9; l, b = leaf(xs, 30, zs, 36, 12); lv += l; ot.append(b)
    for s in (1, -1): ot.append(fuse(box(xs + s * 16.6 - 1.2, xs + s * 16.6 + 1.2, 24, 33.1, A + 2.2, A + 4.6), *[box(xs + s * 16.6 - .8, xs + s * 16.6 + .8, 30 + e * 2.8 - .3, 30 + e * 2.8 + .3, zs - 4.4, A + 2.4) for e in (1, -1)], cyl('y', .5, 26.9, 33.1, (xs + s * 16.6, zs - 3.4 * (16.6 / 18) ** 2 - .58))))
    return dict(leaf=lv + [flip(q) for q in lv], hanger=ot + [flip(q) for q in ot])
def brakes(P):
    """Shoes behind the drivers, low enough to leave the 3 in between the treads clear; hangers drop through that gap from the frame."""
    out = []; R = P.axle_z; y = P.wheels_K4s.back_to_back / 2 + 3.5; sh = []; BX = math.sqrt((R + 3.8) ** 2 - 29.0 ** 2) + 1.05          # brake beam centre behind each axle
    for x in P.drv_x:
        xb = lambda r, t: (x - r * math.cos(t), R - r * math.sin(t)); ts = np.linspace(.40, .82, 9)
        sh.append(prism([xb(R + .25, t) for t in ts] + [xb(R + 2.2, t) for t in ts[::-1]], y - 1.8, y + 1.8)); ts = np.linspace(.42, .80, 7)
        hd = prism([xb(R + 2.2, t) for t in ts] + [xb(R + 3.8, t) for t in ts[::-1]], y - 1, y + 1)
        hx = x - P.wheels.driver_spacing / 2; q0, q1 = xb(R + 3.0, .60), xb(R + 3.0, .50); out.append(fuse(hd, prism([(hx - .7, R + 13.4, .4), (hx + .7, R + 13.4, .4), (hx + .7, R - 9), q1, q0, (hx - .7, R - 11)], y - .8, y + .8), cyl('y', .8, y - .8, y + 1.3, (hx, R + 11.8)))); y0 = 25.4 if x == P.drv_x[0] else 24          # the front pair hang from the link bracket's flange
        out.append(cyl('y', .8, y0, y - .8, (hx, R + 11.8)))
    pull = box(P.drv_x[2] - BX - 2.6, P.drv_x[0] - BX + 1.4, 12, 13, R - 29.0 + 1.1, R - 29.0 + 3.4); beams = [cyl('y', 1.1, -y - 1, y + 1, (x - BX, R - 29.0)) for x in P.drv_x]
    cy = [rev([(R - 6, 8.6), (R + 10, 8.6), (R + 10, 8.94, .1), (R + 11.4, 8.94, .1), (R + 13, 4, 1), (R + 13, .01), (R - 6, .01)], 'z', (P.drv_x[2] - 28, s * 8.98)) for s in (1, -1)]
    q = out + [pull]; return dict(shoe=sh + [flip(s) for s in sh], gear=q + [flip(s) for s in q] + cy + beams)
def guides(P):
    """Alligator-over guide: upper bar and two lower bars clasping the crosshead shoe; yoke at the back end."""
    y = P.main_y; T = P.cyl_z + P.crosshead_K4s.shoe_top + .14; x1 = P.cyl_x - P.cylinder.stroke / 2 - 11.6; x0 = P.rods.main_len - P.crank - 13.6; t = P.crosshead_K4s.shoe_t + .28
    up = prism([(x0, T), (x1, T), (x1, T + 2.2), (x0 + 30.5, T + 4.0, 10), (x0 + 22.5, T + 4.0, 10), (x0, T + 2.2)], y - 6.05, y + 6.05) - prism([(x0 + 6, T + 1.4), (x1 - 6, T + 1.4), (x1 - 8, T + 6), (x0 + 8, T + 6)], y - 3.8, y + 3.8)
    lo = [prism([(x0, T - t), (x1, T - t), (x1, T - t - 1.8), (x0, T - t - 1.8)], min(y + s * 3.35, y + s * 6.05), max(y + s * 3.35, y + s * 6.05)) for s in (1, -1)]
    sp = [box(xx - hw, xx + hw, min(y + s * 3.35, y + s * 6.05), max(y + s * 3.35, y + s * 6.05), T - t, T) for xx, hw in ((x0 + .7, .7), (x1 - 1.2, 1.2)) for s in (1, -1)]
    blt = [cyl('z', q_, T - t - 3, T + 3.2, (xx, y + s * 5.0)) + hexnut('z', q_ * 3, T + 2.2, T + 3.6, (xx, y + s * 5.0)) for xx, q_ in ((x0 + .7, .4), (x1 - 1.2, .6)) for s in (1, -1)]
    yk = prism([(24, T + 5.6), (y + 6.1, T + 5.6, 1), (y + 6.1, T + 4.0), (y - 7.2, T + 4.0), (y - 7.2, T - 14, 2), (24, T - 14, 2)], x0 + 26, x0 + 27.2, 'YZ')
    q = sp + [yk, box(x0 + 23, x0 + 30, 24, 25.2, T - 14, T + 2), box(x0 + 23, x0 + 30, y - 6, y + 6, T + 4.0, T + 5.0)]
    vy, vz = P.valve_y, P.axle_z + P.gear_K4s.valveZ; vx = P.gear_K4s.valveX; h = P.cylinder_K4s.chest_half_len
    q += [box(vx - 9, P.cyl_x - h - 1.1, min(vy + e * 2.75, vy + e * 3.9), max(vy + e * 2.75, vy + e * 3.9), vz + s * 1.6 - .62, vz + s * 1.6 + .62) for s in (1, -1) for e in (1, -1)] + [prism([(P.cyl_x - h - 7.4, vz - 2.2), (P.cyl_x - h - 7.4, vz + 2.2), (P.cyl_x - h - 1.1, vz + 4.6), (P.cyl_x - h - 1.1, vz - 4.6)], min(vy + s * 2.75, vy + s * 3.9), max(vy + s * 2.75, vy + s * 3.9)) - box(P.cyl_x - h - 9, P.cyl_x - h - 3, 0, 90, vz - .98, vz + .98) for s in (1, -1)]
    q += [box(vx - 9.5, vx - 8.6, min(vy + e * 2.75, vy + e * 3.9), max(vy + e * 2.75, vy + e * 3.9), vz - 2.22, vz + 2.22) for e in (1, -1)]
    g = [up] + lo; return dict(bar=g + [flip(s) for s in g], cast=q + [flip(s) for s in q], bolts=blt + [flip(s) for s in blt])
def link_bracket(P):
    """Yoke casting bolted to the frame; an arm each side of the link carries its trunnions. The outer arm is bolted on, so that the link can be put in. Form ours."""
    g = P.gear_K4s; tx, tz = g.trX, P.axle_z + g.trZ; sx, sz = g.shaftX, P.axle_z + g.shaftZ; y = P.gear_y; px = tx - 14.5
    post = prism([(24, tz + 8, 2), (y + 9.6, tz + 8, 2), (y + 9.6, tz - 26, 1), (y + 6.9, tz - 26, 1), (y + 6.9, tz + 1.2, 1.5), (24, tz + 1.2, 1)], px - 1.1, px + 1.1, 'YZ')
    fl = box(px - 5, px + 5, 24.0, 25.4, P.axle_z + 9.6, tz + 8)          # bolted to the outside of the top rail
    arm = lambda y0, y1: prism([(px, tz + 6, 1), (tx - 3, tz + 3.6, 2), (tx + 3.2, tz + 2.6, 1.5), (tx + 3.2, tz - 2.4, 1.5), (tx - 3, tz - 2.6, 2), (px, tz - 2.6, 1)], y0, y1) - cyl('y', 1.45, y0 - 1, y1 + 1, (tx, tz))
    arms = [arm(y + 4.6, y + 6.9), arm(y - 6.7, y - 4.6)]; fp = px + 1.1; at = [(y + 3.5, tz + 2.7), (y + 3.5, tz + 6.4), (y + 8.2, tz + 5.6), (y + 8.2, tz - 3.6)]
    foot = prism([(y + 2.5, tz + 1.6, .4), (y + 2.5, tz + 7.6, .4), (y + 9.4, tz + 7.6, .4), (y + 9.4, tz - 5, .4), (y + 7.0, tz - 5, .4), (y + 7.0, tz - 2.6), (y + 4.6, tz - 2.6), (y + 4.6, tz + 1.6)], fp, fp + 1.25, 'YZ')
    holes = fuse(*[cyl('x', .51, px - 3, px + 4, c) for c in at]); arms[0] = arms[0] - box(px - 9, fp, 0, 90, tz - 20, tz + 20) + foot - holes; post = post - holes
    bolts = [cyl('x', .5, px - 2.2, fp + 1.25, c) + hexnut('x', 1.5, fp + 1.25, fp + 1.92, c) + hexnut('x', 1.5, px - 2.1, px - 1.1, c) for c in at]
    bu = [pipe('y', 1.45, 1.26, y + 4.6, y + 6.95, (tx, tz)), pipe('y', 1.45, 1.26, y - 6.75, y - 4.6, (tx, tz))]
    rs = prism([(px - 1, tz + 6), (px - 1, sz - 1, 2), (sx - 2.8, sz + 3, 2), (sx + 2.8, sz + 3, 2), (sx + 2.8, sz - 3, 2), (px + 6, tz + 6)], 30, 33) - cyl('y', 1.9, 28, 35, (sx, sz)); rs = rs + box(px - 1, px + 5, 24, 33, tz + 5.4, tz + 7)
    q = [post, fl, rs] + arms; return dict(cast=q + [flip(s) for s in q], bush=bu + [flip(s) for s in bu] + bolts + [flip(s) for s in bolts])
def reverse_shaft(P):
    """Origin on the shaft centre at y = 0; both lifting arms at angle 0, reach-rod arm up on the right-hand side."""
    g = P.gear_K4s; y = P.gear_y; L = g.liftArm; o = [cyl('y', 1.85, -y + 1.45, y - 1.45)]
    q = L - 5.0; web = prism([(0, 2.6, 1), (q, 1.9), (q, -1.9), (0, -2.6, 1)], -4.3, -1.55); step = box(q - .1, q + 1.9, -4.3, 1.24, -1.9, 1.9); end = prism([(q + 1.8, 1.9), (L, 1.7, 1.2), (L, -1.7, 1.2), (q + 1.8, -1.9)], -1.24, 1.24)
    a = web + step + end + cyl('y', 3.1, -5.2, -1.45) + cyl('y', 1.8, -1.24, 1.24, (L, 0))
    a = a - cyl('y', 1.0, -5, 5, (L, 0)) + pipe('y', 1.0, .8125, -1.24, 1.24, (L, 0))
    up = mv(prism([(-2.4, 0), (-1.3, 22), (1.3, 22), (2.4, 0)], -.8, .8) + cyl('y', 1.6, -.8, .8, (0, 23.5)) + cyl('y', 3, -1.5, 1.5) - cyl('y', .8, -3, 3, (0, 23.5)), y=-40)
    return o + [mv(a, y=y), flip(mv(a, y=y)), up]
