"""Frame, trucks, rigging, cab, mountings and tender nodes."""
import math
from kit import *
import frame, body, tender, boiler
def put(n, d, tol=.06, ang=.38):
    for k, v in d.items():
        for s in v: n.add(k, s, tol, ang)
    return n
def n_frame(P):
    f = frame.frames(P); t = frame.trucks(P); n = Node('frame'); put(n, f); put(n, t); g = P.g
    r = Node('reverse_shaft', (g.shaftX, 0, P.axle_z + g.shaftZ), P.arm, 'reverse shaft; angle = lifting arm')
    for s in frame.reverse_shaft(P): r.add('steel', s, .03, .3)
    # reach rod: pinned to the reverse-shaft arm; runs back to the screw in the cab
    a = P.arm + math.pi / 2; p = (g.shaftX + 23.5 * math.cos(a), -40 - .0, P.axle_z + g.shaftZ + 23.5 * math.sin(a)); e = (P.roof_x0 + 4, -50, 112 + P.bz - body.SET_OUT); d = np.array(e) - np.array(p); L = np.linalg.norm(d)
    q = Node('reach_rod', p, 0, 'pin on the reverse-shaft arm; follow it in x and z'); q.add('steel', sweep([(-3.4, 0, 0), (d[0] * .12, -9.0, d[2] * .12), (d[0], -10, d[2])], 1.05, bend=20), .04).add('steel', (cyl('y', 1.7, -1.9, 1.9) + box(-4, 0, -1.9, 1.9, -1.4, 1.4)) - box(-2.3, 3, -.83, .83, -3, 3) - cyl('y', .8, -3, 3), .03).add('steel', cyl('y', .78, -2.3, 2.3), .03)          # forked over the arm, with its pin
    return [n, r, q]
def n_rig(P):
    return [put(Node('springs'), frame.springs(P)), put(Node('brakes'), frame.brakes(P)), put(Node('guides'), frame.guides(P), .03), put(Node('link_bracket'), frame.link_bracket(P), .03)]
def n_body(P):
    c, (x0, x1, w) = body.cab(P); n = put(Node('cab'), c); xm = x0 + 33.5; up = P.bz - body.SET_OUT
    n.add('letters', body.letters(str(P.number), 9, .06, (xm, -w, 91 + P.bz - body.SET_OUT), 'R'), .05).add('letters', body.letters(str(P.number), 9, .06, (xm, w, 91 + P.bz - body.SET_OUT), 'L'), .05)
    for s in (1, -1):
        for q in body.lining(x0 + 8, x0 + 59.5, 84.6 + up, 97.2 + up, w, s, 1.2): n.add('letters', q, .05)
    n.many('rivets', rivet_head(), cab_rivets(P, x0, x1, w, up), light=light_rivet())
    bh = put(Node('cab_fittings'), body.backhead_fittings(P), .03); b = Node('running_boards'); [b.add('plate', s) for s in body.boards(P)]
    d = body.details(P); n2 = put(Node('details'), d, .05); return [n, bh, b, n2, put(Node('injectors'), body.injectors(P), .05), put(Node('pilot'), body.pilot(P))]
def n_tender(P):
    a, b, (s, pts), (lump, coal, fill), (x0, x1, w, z0, z1) = tender.build(P); t = put(Node('tender_tank'), a); f = put(Node('tender_frame'), b); f.many('springs', s, pts, .1)
    xm = (x0 + x1) / 2 - 8
    for sd, y in (('R', -w), ('L', w)): t.add('letters', body.letters('PENNSYLVANIA', 15, .06, (xm, y, z0 + 34), sd), .06)
    for s in (1, -1):
        for a, b in ((x0 + 6, x0 + 295), (x0 + 302, x0 + 314.6)):
            for q in body.lining(a, b, z0 + 9.5, z0 + 50.5, w, s): t.add('letters', q, .06)
    c = Node('coal'); c.many('coal', None, coal, light=light_lump()); c.add('coal', fill, .2); return [t, f, c]
def rivet_head(): return mv(Part((Sphere(.62) & box(-1, 1, -1, 1, .18, 1)).wrapped), 0, 0, -.2)
def q(n):
    """Shortest rotation taking +z to n."""
    n = np.array(n, float); n /= np.linalg.norm(n); w = 1 + n[2]
    if w < 1e-6: return (1, 0, 0, 0)
    v = np.array([-n[1], n[0], 0, w]); v /= np.linalg.norm(v); return tuple(v)
def cab_rivets(P, x0, x1, w, up, p=3.4):
    """Edge seams of the cab sides and the three rows that tie the roof to its ribs. The pitch is assumed; the print shows seams, not single heads."""
    o = []; z0, z1 = 79.6 + up, 137.2 + up
    for s in (1, -1):
        for x in (x0 + 1.5, x1 - 1.5): o += [(x, s * w, z, *q((0, s, 0))) for z in np.arange(z0, z1, p)]
        for z in (z0, 134.6 + up - 2.6): o += [(x, s * w, z, *q((0, s, 0))) for x in np.arange(x0 + 1.5 + p, x1 - 2, p)]
    f = body.roof_outline(P); a = P.roof_x0 + 13.5
    for x in (a + 6 - 114.75 + 1.7, a - 67.75 + .6, a - .8, a - 34): o += [(x, y, z + up, *q((0, ny, nz))) for y, z, ny, nz in f(p)]
    return o
def n_rivets(P):
    """Rivet and staybolt heads as instanced points, set normal to the sheet."""
    head = rivet_head(); out = []; S, bot = boiler.prof(P); Lg = 0
    R = P.front_end.smokebox_id / 2 + P.boiler_K4s.plate_smokebox; sm = []
    for x, m, r, h in ((P.fts_x + 10.6, 64, R + .55, .5), (P.fts_x + 13.8, 64, R + .55, 0), (P.stack_x + 19, 56, R, .5), (P.stack_x + 21.6, 56, R, 0), (P.sbx_x - 1.4, 72, R, .5)):          # double rows staggered, as the photograph shows
        for i in range(m):
            t = 2 * math.pi * (i + h) / m
            if math.sin(t) < -.82 and abs(x - P.stack_x) < 24: continue
            sm.append((x, r * math.cos(t), P.sz + r * math.sin(t), *q((0, math.cos(t), math.sin(t)))))
    n = Node('fine_rivets_smokebox'); n.many('rivets', head, sm, light=light_rivet()); out.append(n)
    T = P.tender_K4s; f = P.tnd_x[0]; x1 = f + 20; x0 = x1 - T.tank_len; w = T.tank_w / 2; z0 = T.deck_z; z1 = z0 + T.tank_h; tr = []
    for s in (1, -1):
        for z in (z0 + 1.6, z1 - 4): tr += [(x, s * w, z, *q((0, s, 0))) for x in np.arange(x0 + 8, x1 - 7, 3.6)]
        for x in (x0 + 62, x0 + 124, x0 + 196, x0 + 258): tr += [(x, s * w, z, *q((0, s, 0))) for z in np.arange(z0 + 5, z1 - 6, 3.6)]
    tr += [(x0, y, z, *q((-1, 0, 0))) for z in (z0 + 1.6, z1 - 4) for y in np.arange(-w + 7, w - 6, 3.6)]
    n = Node('fine_rivets_tender'); n.many('rivets', head, tr, light=light_rivet()); out.append(n)
    # staybolts of the water legs and radial stays over the crown, 4 in pitch, seen in the half section
    st = []; B = P.boiler_K4s
    n = Node('fine_staybolts'); W = P.boiler.firebox_w / 2; bolt = cyl('y', .5, -.2, 6.4)
    for x in np.arange(P.ring_x0 + 26, P.roof_x1 - 3, 8.0):
        for z in np.arange(P.bz - 46, P.bz + 7, 8.0):
            if z < boiler.flange_line(P, B.throat_inner, x + 3, 0) or x < P.ring_x0 + 12 + (z - P.bz - B.ring_back_z) * .27: continue
            st.append((x, W + .2 + float(np.interp(z - P.bz, (-60, -20, -3, 8), (0, -.2, -.75, -1.9))), z))
    n.many('stays', bolt, st, .2, 1.3); rs = []; cr = cyl('z', .56, 0, 1.0)
    for i, x in enumerate(np.arange(P.roof_x0 + 14, P.bts_x - 6, 8.0)):
        t = (x - P.roof_x0) / (P.roof_x1 - P.roof_x0); a = P.bz + B.crown_back_z + t * (B.crown_front_z - B.crown_back_z); b = P.bz + B.roof_back_z + t * (B.roof_front_z - B.roof_back_z)
        for y in (4, 12, 20, 28): n.add('stays', cyl('z', .56, a - .02 * y - .9 * (y / 28) ** 2 * 1.4, b - .3 - y * y / 2 / 192, (x, y)), .2, 1.3)
    out.append(n); return out
GROUPS2 = [n_frame, n_rig, n_body, n_tender, n_rivets]
