#!/usr/bin/env python
"""Does anything touch when engine and tender stand on a curve?   . ~/shop/env.sh; cd ~/machine/dense; python slot.py geo python curvecheck.py
    --curve 12      the curve in degrees (degree = 100 ft chord)       --folder out     --selftest   planted faults that must be caught
    --nose 3        the same with the trailing truck's nose 3 in up (or -3): the travel its hinge allows, printed for the E6s (February 1914 p. 66)
    --poses         only write dense/curve.json, the poses for the page
WHAT IS POSED (function `poses`, pure numpy; the engine's frame stands still, the track bends under it)
  engine truck    centre on the track, square to the chord of its own axles; its centre stays in the round housing under the saddle and turns there with the truck, while the domed seat and its discs stay with the long equaliser; the links hang
                  on one upper pin, so the engine rises: written here as the truck going down by the same amount
  trailing truck  turned about its hinge pin until its axle is on the track; the links of driver 3's rear hangers follow its nose; the ball cap goes with the truck but stays level under its plate; the hinge ball slides on the pin when the nose rises
  drivers         boxes against the frame, wheels moved by the hub play the solids have, to each side; the side rods go with them, because the bosses and collars of the pins push them along
  LIMIT           the wheels are swept through every angle, but the RODS, crossheads and valve gear stand in one crank position, the one they are drawn in. The rods over a whole turn with the axles sideways: rodcheck.py
  tender          both truck centres on the track, the drawbar at its length; drawbar, safety bars and brake pull rods follow their two ends
WHAT IS TESTED  exact shared volume of the solids of dense/out, every group against every other that has moved against it, curve to the left and to the right. Every wheel set is the body its
  solids sweep in a whole turn, so every angle of every wheel is covered. A pair that already shares space on straight track is a fault of strict.py's and is only listed here if the curve makes it worse.
  Then the smallest gap of what moves, down to half an inch, and by arithmetic: flanges against rails, travel left in links and under the sliding plates, chains long enough.
A LINE THAT CHANGED FROM NO TO OK, 24 Dec 2026. Drivers against the rail: the middle of the track lies .30 in off the frame's. First the widest flange of the whole engine and the tender was used, measured nearer the tread
  (28.18 in from the middle; room .20: NO). Now it is the drivers' own flange, 5/8 in under the tread, where a rail is touched (27.83; room .55: ok). The line proves the drivers only, so the trucks and the tender have lines of their own.
A WHEEL THAT LEFT THAT LINE, 24 Dec 2026. The main driver has a plain tyre (Engineering, 29 Sept 1916, plate XXVI fig. 169), so no flange holds it: the line now rests on drivers 1 and 3. Driver 2 has a line of its own instead: its flat tread must cover the whole rail head
  when the engine stands as far over as the flanges of 1 and 3 and the hub play let it, both ways, on the widened gauge.
THE SWEPT WHEEL, 24 Dec 2026. It was the largest radius at every width alone. That filled the hollow of a face: the plugs of the main weight stand further in than the hub, so the hub liner, .177 in clear of its ring, was called a touch of 29 cu in. Now the
  section is also cut by how far the wheel reaches at every radius. The self-test puts two million random points of the wheels' faces to it. The first try of the new section failed there (10 in out), and so did the old sweep: it stopped at |y| 35, so the
  journals and axle ends of the trailing truck and the tender, out to |y| 45, had never been swept. They are now. The drivers still end at 35: beyond are crank pins and rods, which rodcheck.py and turncheck.py turn. The self-test has a bar in the path of the plugs (caught) and one in the hollow (silent).
WHAT IS NOT     hoses, wires and chains bend; they are left out by name and printed. Of the chains only the length is tested.
THE CURVE. No source read so far gives this engine's own figure. 12 degrees (478 ft) is assumed: sharper than any main line curve we know of, easier than some yard tracks. Printed for comparison: engine trucks of heavy locomotives need a bolster travel up to 4 1/2 in, those with less than
  26 ft of wheelbase up to 3 1/2 (Locomotive Dictionary 1916, p. 912, Economy trucks)."""
import sys, os, re, json, math, time, argparse, collections, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit, layout as L
rad = math.radians
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = x, y, z; return m
def Rz(a): c, s = math.cos(a), math.sin(a); m = np.eye(4); m[:2, :2] = [[c, -s], [s, c]]; return m
def Rx(a): c, s = math.cos(a), math.sin(a); m = np.eye(4); m[1:3, 1:3] = [[c, -s], [s, c]]; return m
def turn_about(k, a): x, y, z = k; K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); m = np.eye(4); m[:3, :3] = np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K; return m
def about(p, R): return T(*p) @ R @ T(*[-v for v in p])
# ------------------------------------------------------------------ the pose, without solids
_A = L.AXLES; DRV = tuple(float(_A['drv%d' % k][0]) for k in (1, 2, 3)); TRK = float(_A['truck1'][0]), float(_A['truck2'][0]); XC = (TRK[0] + TRK[1]) / 2; XTRL = float(_A['trl'][0])
HINGE = (-107., 0., 29.6); SEAT = (-171., 33.); NOSE = 0.; RIDE = False; BALL = 31.07          # hinge ball, and the middle of the ball cap's face: trucks.py. `where` measures them on the solids and stops if they moved
REACH = 6.; PLATE = dict(front=7., side=7.)          # radius of the ball cap, half sizes of the plate over it
LINK = dict(up=23.1, low=14.1, half=1.7, y=8.875); TB, TF = L.TENDER_TRUCK_CENTRES[1], L.TENDER_TRUCK_CENTRES[0]; EP, TP = L.DRAWBAR_PIN['engine'], L.DRAWBAR_PIN['tender']
GAUGE = 56.5; FLANGE = 27.93          # half the width over the flanges at the gauge line: read off the wheels' own section by `flange_half`
def radius(deg): "in inches; the railway degree: 100 ft of chord turn the track by that angle"; return 600. / math.sin(rad(deg) / 2)
def widening(deg): "extra gauge on a curve: 1/8 in for each 2 degrees or fraction over 8, at most 3/4 (4 ft 9 1/4 in): American Railway Engineering Association, Manual, 1921, p. 188, Gage on Curves (archive.org, 1921manualara00ameruoft). Rule of 1921; the railroad's own rule of 1914 not found"; return min(.75, .125 * math.ceil(max(0., deg - 8) / 2 - 1e-9))
WORN = .375         # driving wheels 3/4 in sideways in all, the most the federal rules of 1916 let run: Locomotive Dictionary 1916 pp. 71-72
HEAD = 2.75          # width of the rail head: ASSUMED; the railroad's own section was not read. It bears on the outer margin only: the inner one is measured from the gauge line. The answer holds for every head up to 3.5 in wide
def track(x, R, b): "how far the middle of the track stands to the left at x (curve to the left)"; return R - math.sqrt(R * R - x * x) + b
def poses(deg=12., side=1):
    """{group: 4x4} in the engine's frame, and the numbers. side 1: the curve goes to the left. Groups: see `group_of`"""
    R = radius(deg); b = -(R - math.sqrt(R * R - 83. ** 2)) / 2; tr = lambda x: track(x, R, b); s = side; o = {}
    y1, y2 = tr(TRK[0]), tr(TRK[1]); psi = math.atan2(y1 - y2, TRK[0] - TRK[1]); t = (y1 + y2) / 2; h0 = LINK['up'] - LINK['low']; r = math.hypot(LINK['half'], h0); a0 = math.asin(LINK['half'] / r); a1 = math.asin(min(1., (LINK['half'] + t) / r)); rise = h0 - r * math.cos(a1)
    o['truck'] = T(XC) @ Rz(s * psi) @ T(-XC, s * t, -rise); o['bolster'] = about((XC, 0, 0), Rz(s * psi))
    for n, y in (('left', LINK['y']), ('right', -LINK['y'])): o['link ' + n] = o['truck'] @ about((0, y + s * LINK['half'], LINK['up']), Rx(-s * (a1 - a0)))
    # trailing axle: on the track, turned about the hinge
    d = HINGE[0] - XTRL; f = lambda a: d * math.sin(a) - tr(HINGE[0] - d * math.cos(a)); lo, hi = 0., .3
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    th = lo; tip = math.atan2(NOSE, HINGE[0] - SEAT[0]); Q = np.eye(4); Q[:3, :3] = [[math.cos(tip), 0, -math.sin(tip)], [0, 1, 0], [math.sin(tip), 0, math.cos(tip)]]; eye = Q @ np.array((HINGE[0] - SEAT[0], 0, HINGE[2] - BALL, 1)); slip = HINGE[0] - SEAT[0] - eye[0]; o['trailer'] = about(HINGE, Rz(-s * th)) @ T(slip) @ about((SEAT[0], 0, BALL), Q)          # NOSE: the truck tips about its two ball faces, its nose up or down by so many inches; the hinge pin keeps the eye where it is, so the truck slides a little under the engine
    arm = math.hypot(HINGE[0] - SEAT[0], SEAT[1]); go = arm * th
    o['hinge ball'] = T(0, 0, eye[2] - (HINGE[2] - BALL))
    # the ball cap slides under the plate and does not tip
    for n, q in (('left', 1), ('right', -1)): p = np.array((SEAT[0], q * SEAT[1], BALL)); o['shoe ' + n] = T(*((o['trailer'] @ np.r_[p, 1])[:3] - p))
    # tender: truck centres on the circle, pin to pin the length of the bar
    c = lambda a: np.array((R * math.sin(a), b + R - R * math.cos(a))); wb = TF - TB; da = 2 * math.asin(wb / 2 / R)
    def body(a): F, B = c(a), c(a - da); u = (F - B) / wb; return F, u, F + u * (TP[0] - TF)
    bar = EP[0] - TP[0]; lo, hi = (TF - 9) / R, (TF + 9) / R
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if np.linalg.norm(body(m)[2] - (EP[0], 0)) > bar else (lo, m)
    F, u, pin = body(lo); ang = math.atan2(u[1], u[0]); o['tender'] = T(F[0], s * F[1]) @ Rz(s * ang) @ T(-TF); O = {}
    for n, x, a in (('front', TF, lo), ('back', TB, lo - da)): p = c(a); g = L.TENDER_TRUCK_WB / 2; O[n] = a - ang; o['tender truck ' + n] = T(p[0], s * p[1]) @ Rz(s * a) @ T(-x)
    num = dict(degree=deg, side='left' if s > 0 else 'right', radius_ft=round(R / 12, 1), truck_travel=round(t, 2), truck_turn_deg=round(math.degrees(psi), 2), engine_rise_at_truck=round(rise, 2), link_turn_deg=round(math.degrees(a1 - a0), 1), trailing_axle_travel=round(tr(XTRL), 2), trailing_turn_deg=round(math.degrees(th), 2), ball_seat_travel=round(go, 2),
               track_off_drivers=[round(tr(x), 2) for x in DRV], tender_turn_deg=round(math.degrees(ang), 2), tender_pin_off=round(float(pin[1]), 2), tender_truck_turn_deg=[round(math.degrees(v), 2) for v in O.values()], flange_room=round((GAUGE + widening(deg)) / 2 - FLANGE, 2), gauge_widening=round(widening(deg), 2))
    return o, num
# ------------------------------------------------------------------ which piece goes with what
TENDER_TRUCK = set('''truck side frame;spring seat pad on frame;pedestal liner;liner rivet;pedestal thimble;pedestal tie bolt;pedestal tie bolt nut;pedestal tie bolt lock nut;lifting staple;column bolt seat washer;raised road initials on truck frame;spring yoke;yoke distance bolt;yoke distance bolt nut;lower spring seat;spring cap;journal spring, outer coil;journal spring, inner coil;yoke pin;yoke pin washer;yoke pin cotter;journal box;journal box flange bolt;journal box flange bolt nut;dust guard;journal brass;journal brass lining;journal wedge;oily waste;journal box lid;lid hinge pin;hinge pin cotter;lid spring;lid spring rivet;raised road initials;truck transom;transom bolt;transom bolt nut;column bolt;column bolt nut;column bolt lock nut;truck bolster;truck centre plate;centre plate rivet;centre plate bronze disc;side bearing block;side bearing wear plate;side bearing rivet;bolster chafing plate;transom chafing plate;chafing plate rivet;elliptic spring main leaf;elliptic spring leaf;spring band;spring end clip;spring end bolt;spring plank seat;cross shaft of swing links;spring plank;spring plank rivet;swing link;swing link pin;swing link pin cotter;swing link collar;brake shoe;brake head;brake shoe key;brake hanger;brake hanger pin;hanger pin cotter;brake hanger bracket;hanger bracket bolt;hanger bracket bolt nut;brake beam;brake beam truss rod;truss rod nut;brake beam strut;truck brake lever;lever fulcrum pin;fulcrum pin cotter;bottom connecting rod;bottom rod jaw;jaw pin;jaw pin cotter;dead lever guide;guide foot;dead lever pin;dead lever pin cotter;safety strap under brake beam;truck safety chain eye'''.split(';'))
FLEX = re.compile(r'chain link|\bhoses?\b|hose (clamp|coupling|spiral|support|nipple)|coupling gasket|steam hose|hose clamp screw|coal|spray')
ENGINE_BUFFER = ('engine chafing head', 'buffer housing', 'buffer housing tap bolt', 'buffer spring', 'buffer spring, inner', 'buffer spring seat')          # drawn with the coupling, but bolted to the engine
TRAIL_FIXED = re.compile(r'staple in the frame|frame bracket over the trailer|bearing bracket|wearing plate|oil pipe to the trailer|trailer bearing oil')
def ride(sub, name, node, mid):
    "with the nose up or down: what of the gear of drivers 2 and 3 goes with a box, a spring, the equaliser or a hanger; None: nothing of that"
    x, y, z = mid
    if node in ('wheels_drv2', 'wheels_drv3'): return 'box ' + node[-1]
    if sub == 'drivers' and not node and x < 25: return 'bends' if name.startswith('oil pipe to the') else None if re.search(r'shoe|wedge|clamp block|strap|screwed|oil box|oil in the box|union (tail|ring|spud)', name) else 'box 2' if x > -41.5 else 'box 3'          # the oil boxes hang on the frame; their copper pipes are tied to frame and box and bend between them, so with the nose off level they are not posed, like the hoses, and are named among what bends
    if sub != 'frame' or x > 15 or x < -112 or abs(y) < 13: return None
    if re.match(r'driving spring leaf|spring band|band rivet', name): return 'spring 2' if x > -41.5 else 'spring 3'
    if re.match(r'spring (saddle|roller)', name): return 'box 2' if x > -41.5 else 'box 3'
    if name == 'driving equaliser': return 'equaliser'
    if re.match(r'spring hanger|hanger (pin|loop|link|gib under the equaliser)', name): return 'hanger behind driver 2' if abs(x + 24) < 5 else 'hanger ahead of driver 3' if abs(x + 59) < 5 else None
    return None
def riding(n):
    """the poses for it. Every wheel keeps its load, so the two ends of a spring move by twice the travel of its box: ends of spring 2: 0 at the frame, n/2 behind; the equaliser turns that into -n/2 ahead of driver 3, and the nose is n behind it.
    So the two boxes rise n/2 together, taken as n/4 each. (Drivers up n/4, trailing axle down .6 n against the frame.)"""
    def tilt(p, a, b): f = b / a; c = math.sqrt(1 - f * f); return about(p, np.array([[c, 0, -f, 0], [0, 1, 0, 0], [f, 0, c, 0], [0, 0, 0, 1.]]))          # the point a ahead of p goes up by b
    return {'box 2': T(0, 0, n / 4), 'box 3': T(0, 0, n / 4), 'spring 2': T(0, 0, n / 4) @ tilt((0, 0, 65.155), -24, n / 4), 'spring 3': T(0, 0, n / 4) @ tilt((-83, 0, 65.155), -24, .75 * n), 'equaliser': tilt((-41.5, 0, 49.32), 17.5, n / 2), 'hanger behind driver 2': T(0, 0, n / 2), 'hanger ahead of driver 3': T(0, 0, -n / 2)}
def group_of(sub, name, node, mid):
    "the name of the group that carries this piece; '' is the engine's own frame; None: bends, not posed"
    x, y, z = mid; lr = 'left' if y > 0 else 'right'
    if FLEX.search(name) and not re.search(r'truck brake$', name) and x < 280: return None
    if sub == 'trucks':
        if TRAIL_FIXED.search(name): return ''
        if x > 120: return 'link ' + lr if name == 'swing link' else '' if re.search(r'domed seat|steel disc under', name) else 'bolster' if re.search(r'swing bolster|lower swing link pin', name) else 'truck'
        return 'shoe ' + lr if name == 'ball cap of the trailer bearing' else 'hinge ball' if name == 'ball of the hinge pin' else 'trailer'
    if sub == 'brakes' and name.startswith('truck ') and x < -215: return 'trailer'
    if sub == 'tendertrucks':
        if name in ENGINE_BUFFER: return ''
        if name in TENDER_TRUCK or (node or '').startswith('wheels_'): return 'tender truck ' + ('front' if x > (TF + TB) / 2 else 'back')
        if name in ('drawbar', 'drawbar pin key'): return 'drawbar' if name == 'drawbar' else 'tender'
        if name == 'safety bar': return 'safety bar ' + lr
        if name in ('brake pull rod', 'pull rod jaw', 'pull rod weld collar'): return 'pull rod ' + ('front' if x > (TF + TB) / 2 else 'back')
        if re.search(r'^hopper|^rock shaft|hand lever|^operating rod|^damper rod|^rod guide|^shaft collar', name): return ''
        return 'tender' if x < -298 else ''
    if sub == 'frame' and name in ('spring hanger link to the truck', 'hanger gib under the truck'): return 'nose link ' + lr
    if sub == 'frame' and abs(x - HINGE[0]) < 3 and abs(y) > 15 and z > 55 and re.match(r'spring hanger|hanger (pin|loop|link)', name): return 'lifted'
    return 'tender' if sub == 'tender' else ''
def follow(p, q, P, Q):
    "the pose of a bar whose end p goes with P and whose end q goes with Q"
    p, q = np.array(p, float), np.array(q, float); p1, q1 = (P @ np.r_[p, 1])[:3], (Q @ np.r_[q, 1])[:3]; u, v = (q - p) / np.linalg.norm(q - p), (q1 - p1) / np.linalg.norm(q1 - p1); w = np.cross(u, v); c = float(u @ v); K = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]); R = np.eye(4); R[:3, :3] = np.eye(3) + K + K @ K / (1 + c); return T(*p1) @ R @ T(*-p)
# ------------------------------------------------------------------ the solids
class Machine:
    def __init__(s, folder=None):
        import pick, manifold3d as m3; s.m3 = m3
        if folder: kit.OUT = folder
        s.S = S = pick.Pieces(); s.g = [group_of(S.sub[i], S.name[i], S.node[i], S.mid[i]) for i in range(len(S.id))]; s.mem = {}; s.flex = sorted({S.id[i].split('#')[0] for i, g in enumerate(s.g) if g is None}); s.extra = []; s.g = [(ride(S.sub[i], S.name[i], S.node[i], S.mid[i]) or g) if RIDE or NOSE else g for i, g in enumerate(s.g)]; s.flex = sorted(set(s.flex) | {S.id[i].split('#')[0] for i, g in enumerate(s.g) if g == 'bends'}); s.g = [None if g == 'bends' else g for g in s.g]; s.wheels()
        s.where(); s.ends()
    def where(s):
        "the numbers above against the solids: hinge ball, ball caps, link pins"
        S = s.S
        for n, want in (('trucks/ball of the hinge pin', (HINGE[0], 0, HINGE[2])), ('trucks/ball cap of the trailer bearing', (SEAT[0], SEAT[1], None)), ('trucks/lower swing link pin', (XC, LINK['y'], LINK['low'])), ('frame/hanger gib under the truck', (HINGE[0], None, None))):
            for i in S.by[n]:
                for k, w in enumerate(want):
                    if w is not None and abs((abs(S.mid[i][k]) if k == 1 else S.mid[i][k]) - w) > .06: raise SystemExit(f'{S.id[i]} stands at {np.round(S.mid[i], 2).tolist()}, curvecheck.py expects {want}: put its numbers right')
    def mesh(s, V, F): return s.m3.Manifold(s.m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
    def solid(s, i):
        if i not in s.mem: s.mem[i] = s.body[i] if i in s.body else s.mesh(*s.S.mesh(i))
        return s.mem[i]
    def wheels(s):
        "every wheel set becomes the body it sweeps in a whole turn: the largest radius at every .05 in of width, cut by the least and greatest width at every .05 in of radius"
        S = s.S; s.body = {}; s.wh = {}; s.sec = {}; by = collections.defaultdict(list)
        for i, n in enumerate(S.node):
            if n.startswith('wheels_'): by[n].append(i)
        for n, I in by.items():
            x0, z0 = L.NODES[n][0], L.NODES[n][2]; h = .05; Y0 = 35 if n.startswith('wheels_drv') else 50; N = int(2 * Y0 / h); r = np.zeros(N); near, far = np.full((2, N), 99.), np.full((2, N), -99.)          # one pair for each side of the engine
            for i in I:
                V, F = S.mesh(i); a = V[F]
                for u, v in ((0, 1), (1, 2), (2, 0)):          # the largest radius of an edge at a given width lies on the edge itself
                    w = np.abs(a[:, v, 1] - a[:, u, 1]); Q = []
                    for lo_, hi_, m in ((-1, .4, 9), (.4, 3, 121), (3, 99, 2801)):          # enough points along each edge to leave no width without one
                        e = a[(w > lo_) & (w <= hi_)]
                        if len(e): Q.append((e[:, u, None] + (e[:, v] - e[:, u])[:, None] * np.linspace(0, 1, m)[None, :, None]).reshape(-1, 3))
                    Q = np.vstack(Q); j = np.clip(((Q[:, 1] + Y0) / h).astype(int), 0, N - 1); q = np.hypot(Q[:, 0] - x0, Q[:, 2] - z0); np.maximum.at(r, j, q)
                # and the other way: how far in and out the set reaches at every radius, so that the hollow of a face stays hollow. On a flat face the furthest point at a given radius lies on an edge,
                # or on the line through the axle along which the face slopes: both are walked
                p = a[:, :, (0, 2)] - (x0, z0); c2 = lambda u, v: u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]; area = c2(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]); n3 = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); d = n3[:, (0, 2)]; ln = np.linalg.norm(d, axis=1)
                q = (np.abs(area) > 1e-9) & (ln > 1e-9 * np.abs(area)) & (ln > 1e-12); p, d, area, ay = p[q], d[q] / ln[q, None], area[q], a[q][:, :, 1]
                al = np.stack([c2(p[:, (k + 1) % 3], p[:, (k + 2) % 3]) for k in range(3)], 1) / area[:, None]; be = np.stack([c2(d, p[:, (k + 2) % 3] - p[:, (k + 1) % 3]) for k in range(3)], 1) / area[:, None]          # weights of the corners at t along the line: al + be t
                with np.errstate(divide='ignore', invalid='ignore'): t = -al / be
                t0, t1 = np.where(be > 0, t, -np.inf).max(1), np.where(be < 0, t, np.inf).min(1); q = (t1 > t0) & np.isfinite(t0) & np.isfinite(t1) & (np.where(be == 0, al, 0).min(1) >= -1e-9); al, be, ay, t0, t1 = al[q], be[q], ay[q], t0[q], t1[q]
                k = np.ceil((t1 - t0) / .04).astype(int) + 1; I_ = np.repeat(np.arange(len(k)), k); f = (np.arange(len(I_)) - np.repeat(np.cumsum(k) - k, k)) / np.maximum(1, k - 1)[I_]; t = t0[I_] + (t1 - t0)[I_] * f; D = [np.c_[np.abs(t) + x0, ((al[I_] + be[I_] * t[:, None]) * ay[I_]).sum(1), np.full(len(t), z0)]]
                ed = np.sort(np.vstack([F[:, (0, 1)], F[:, (1, 2)], F[:, (2, 0)]]), 1); ed = ed[np.unique(ed[:, 0].astype(np.int64) << 32 | ed[:, 1], return_index=True)[1]]; e0, e1 = V[ed[:, 0]], V[ed[:, 1]]; p0, dd = e0[:, (0, 2)] - (x0, z0), (e1 - e0)[:, (0, 2)]
                mid = np.clip(-(p0 * dd).sum(1) / np.maximum((dd * dd).sum(1), 1e-12), 0, 1)[:, None]; em = e0 + (e1 - e0) * mid; ra = lambda v: np.hypot(v[:, 0] - x0, v[:, 2] - z0)
                for u, v in ((e0, em), (em, e1)):          # each edge in two runs, down to its nearest point to the axle and up again; one that crosses several steps of radius is walked in points .04 in apart
                    k = np.where(np.abs(ra(v) - ra(u)) > .02, np.ceil(np.linalg.norm(v - u, axis=1) / .04), 1).astype(int) + 1; I_ = np.repeat(np.arange(len(k)), k); f = (np.arange(len(I_)) - np.repeat(np.cumsum(k) - k, k)) / (k - 1)[I_]; D.append(u[I_] + (v - u)[I_] * f[:, None])
                D = np.vstack(D); j = np.clip((np.hypot(D[:, 0] - x0, D[:, 2] - z0) / h).astype(int), 0, N - 1); sd = (D[:, 1] > 0).astype(int); np.minimum.at(near, (sd, j), D[:, 1]); np.maximum.at(far, (sd, j), D[:, 1])
            on = np.where(r > 0)[0]; ys = np.arange(N) * h - Y0 + h / 2; rr = np.interp(ys, ys[on], r[on]); rr = np.array([rr[max(0, j - 0):j + 1].max() for j in range(N)]); a, b = on[0], on[-1]; pts = [(0., ys[a])] + [(rr[j], ys[j]) for j in range(a, b + 1)] + [(0., ys[b])]
            # each wheel by itself between its innermost and outermost face at every radius, so that the hollow of the INNER face stays hollow too; the axle, which runs through from one to the other, by its radius alone
            core = int(rr[(np.abs(ys) < 1)].max() / h) + 1; sec = None
            for sd in (0, 1):
                nr, fr = near[sd], far[sd]; q = np.where(fr > -99)[0]; q = np.arange(q[-1] + 1); have = fr[q] > -99; nr, fr = np.interp(q, q[have], nr[q][have]), np.interp(q, q[have], fr[q][have])
                if sd: nr[:core] = 0
                else: fr[:core] = 0
                nr, fr = np.minimum.reduce([nr, np.r_[nr[1:], nr[-1]], np.r_[nr[0], nr[:-1]]]) - .01, np.maximum.reduce([fr, np.r_[fr[1:], fr[-1]], np.r_[fr[0], fr[:-1]]]) + .01
                ring = kit.CS([[((c + e) * h, v[c]) for v, cs in ((nr, q), (fr, q[::-1])) for c in cs for e in ((0, 1) if v is nr else (1, 0))]]); sec = ring if sec is None else sec + ring
            sec = kit.CS([pts]) ^ sec
            sec = sec.simplify(.004); s.sec[n] = sec; sol = kit.M.revolve(sec, 180).rotate((-90, 0, 0)); bb = sol.bounding_box(); sol = sol.translate((x0, 0, z0)); keep = I[0]; s.body[keep] = sol; bb = np.array(sol.bounding_box()); S.lo[keep], S.hi[keep] = bb[:3], bb[3:]; s.wh[n] = (keep, rr, ys)
            for i in I[1:]: s.g[i] = 'swept'          # part of the swept body now
    def flange_half(s, n):
        "half the width over the flanges, 5/8 in below the tread"
        k, r, y = s.wh[n]; q = y > 0; tread = np.median(r[(y > 30) & (y < 31.5)]); w = (r > tread + .625) & (y > 26) & (y < 29.4); return float(y[w].max()) if w.any() else 0.
    def tread(s, n):
        "inner and outer end of the tread, as far as it is within .05 in of its full height"
        k, r, y = s.wh[n]; q = np.where((y > 0) & (r > np.median(r[(y > 30) & (y < 31.5)]) - .05))[0]; return float(y[q[0]]), float(y[q[-1]])
    def ends(s):
        S = s.S; s.bars = {'drawbar': (TP, EP, 'tender', '')}
        for y, n in ((12.5, 'left'), (-12.5, 'right')): s.bars['safety bar ' + n] = ((L.SAFETY_PIN_TENDER[0], math.copysign(L.SAFETY_PIN_TENDER[1], y), 33), (EP[0], y, 33), 'tender', '')
        for q, n in ((1, 'left'), (-1, 'right')):
            s.bars['nose link ' + n] = ((HINGE[0], q * 21., 62.15), (HINGE[0], q * 21., 18.), 'lifted', 'trailer')          # both plates of a hanger with the gib between them
        for n in ('front', 'back'):
            I = [i for i, g in enumerate(s.g) if g == 'pull rod ' + n]
            if I:
                lo, hi = np.min(S.lo[I], 0), np.max(S.hi[I], 0); m = (lo + hi) / 2; V = np.vstack([S.mesh(i)[0] for i in I]); a, b = V[V[:, 0] < lo[0] + 1.5].mean(0), V[V[:, 0] > hi[0] - 1.5].mean(0); ce = TF if n == 'front' else TB; a, b = (a, b) if abs(a[0] - ce) < abs(b[0] - ce) else (b, a); s.bars['pull rod ' + n] = (a, b, 'tender truck ' + n, 'tender')
    def pose(s, deg, side):
        o, num = poses(deg, side); o[''] = np.eye(4); o.update(riding(NOSE)); o['lifted'] = T(0, 0, NOSE)          # the end of the driving spring that the links hang from goes with the nose
        for k, (p, q, P, Q) in s.bars.items(): o[k] = follow(p, q, o[P], o[Q])
        return o, num
    def test(s, deg, side, play=0., gaps=.5, say=print, jobs=None):
        "[(kind a, kind b, places, volume, thickness, where, volume on straight track)], [(gap, a, b)]"
        o, num = s.pose(deg, side); S = s.S; n = len(S.id); I = [i for i in range(n) if s.g[i] not in (None, 'swept')]; W = {}; t0 = time.time()
        for i in I:
            m = o[s.g[i]]
            if play and S.node[i].startswith(('wheels_drv', 'siderod')): m = T(0, play) @ m
            W[i] = m
        lo, hi = S.lo.copy(), S.hi.copy()
        for i in I:
            if np.allclose(W[i], np.eye(4)): continue
            c = np.array([[x, y, z, 1] for x in (S.lo[i][0], S.hi[i][0]) for y in (S.lo[i][1], S.hi[i][1]) for z in (S.lo[i][2], S.hi[i][2])]) @ W[i].T; lo[i], hi[i] = c[:, :3].min(0), c[:, :3].max(0)
        I = np.array(I); I = I[np.argsort(lo[I, 0])]; g = max(gaps, .02); cand = []; L0 = lo[I]; H0 = hi[I]; key = [(s.g[i], S.node[i] if S.node[i].startswith(('wheels_drv', 'siderod')) and play else '') for i in I]
        for a in range(len(I)):
            b = np.searchsorted(L0[:, 0], H0[a, 0] + g); J = np.arange(a + 1, b)
            if not len(J): continue
            J = J[(L0[J, 1] < H0[a, 1] + g) & (H0[J, 1] > L0[a, 1] - g) & (L0[J, 2] < H0[a, 2] + g) & (H0[J, 2] > L0[a, 2] - g)]; cand += [(int(I[a]), int(I[j])) for j in J if key[j] != key[a]]
        import multiprocessing as mp; global _M, _W, _G; _M, _W, _G = s, W, gaps
        with mp.get_context('fork').Pool(jobs or int(os.environ.get('FIT_JOBS', 3))) as pool: R = [r for q in pool.imap_unordered(_work, [cand[a:a + 60] for a in range(0, len(cand), 60)]) for r in q]
        hit = {}; gap = {}
        for i, j, v, th, at, v0, d in R:
            a, b = (S.id[i].split('#')[0], S.id[j].split('#')[0]); a, b = (a, b) if s.g[i] else (b, a); k = (a, b)
            if v is not None: e = hit.setdefault(k, [0, 0., 0., None, 0.]); e[0] += 1; e[1:] = [v, th, at, v0] if v > e[1] else e[1:]
            else:
                if k not in gap or d < gap[k]: gap[k] = d
        say(f"  {deg:g} degrees to the {num['side']}, drivers {play:+.2f}: {len(cand)} pairs, {len(hit)} kinds touch; {time.time() - t0:.0f} s", flush=True)
        return [(a, b, *e) for (a, b), e in sorted(hit.items(), key=lambda q: -q[1][1])], sorted((d, a, b) for (a, b), d in gap.items() if (a, b) not in hit), num
def _work(c):
    s, W, G = _M, _W, _G; o = []
    for i, j in c:
        A, B = s.solid(i), s.solid(j); X = A.transform(W[i][:3]); Y = B.transform(W[j][:3]); Z = X ^ Y; v = Z.volume()
        if v > .004:
            Z0 = A ^ B; v0 = Z0.volume(); b = Z.bounding_box(); th = min(b[k + 3] - b[k] for k in range(3))
            if v > .02 + 1.5 * v0 and th > .012: o.append((i, j, round(v, 3), round(th, 2), [round((b[k] + b[k + 3]) / 2, 1) for k in range(3)], round(v0, 3), 0.))
        elif G > .02:
            d = X.min_gap(Y, G); d0 = A.min_gap(B, G)
            if d < G - 1e-6 and d < d0 - .02: o.append((i, j, None, 0., None, 0., round(d, 3)))          # nearer than on straight track
    return o
# what meets by design when she turns: said here once, with the reason
MEET = [('drivers/', 'x', 'x')][:0] + [
    (r'tendertrucks/engine chafing head', r'tendertrucks/tender chafing block', 'the head is pressed on the block by its springs; it gives way, 1 in at most'),
    (r'rods/', r'rods/', 'rod on rod: here the rods are pushed over stiff with the axles; their end play and lean are let out in rodcheck.py, which is the judge of them'),
    (r'tendertrucks/safety (bar|pin)', r'tendertrucks/safety (bar|pin)|frame/', 'loose bar, its hole is long')]
SPRUNG = [(r'^rods/|^valvegear/', r'^drivers/', 'with the nose up or down the pins of drivers 2 and 3 rise with their boxes; the rods, which follow them on their knuckle, are left standing here')]
def travel(M, side=1):
    "how far the nose can go up and down before something of the springs, boxes, equaliser or truck meets the frame or the boiler, on straight track"
    global NOSE; o = {}
    for sg in (1, -1):
        free = 0.; first = None
        for n in np.arange(.25, 3.51, .25):
            NOSE = float(sg * n); H, _, _ = M.test(.001, 1, 0., .02, say=lambda *a, **k: 0); F = [h for h in H if not met(h[0], h[1])]
            if F: first = (float(n), [f'{h[0]} <-> {h[1]} {h[3]} cu in, {h[4]} thick, at {h[5]}' for h in F[:6]]); break
            free = float(n)
        o['up' if sg > 0 else 'down'] = (free, first); print(f"nose {'up' if sg > 0 else 'down'}: free to {free:g} in" + (f"; at {first[0]:g} in:\n     " + '\n     '.join(first[1]) if first else ', the most tried'), flush=True)
    NOSE = 0.; return o
def met(a, b): return next((w for p, q, w in MEET + (SPRUNG if NOSE else []) if (re.search(p, a) and re.search(q, b)) or (re.search(p, b) and re.search(q, a))), None)
def swept_holds(M, n=3000):
    "random points of the real faces of every wheel set, turned into the section it sweeps: how far does the furthest stand outside?"
    from shapely.geometry import Polygon; from shapely import contains_xy, points, distance
    S = M.S; rng = np.random.default_rng(1); worst = 0.; tot = 0
    for w in M.wh:
        x0, z0 = L.NODES[w][0], L.NODES[w][2]; G = None; P = []
        for q in M.sec[w].to_polygons(): G = Polygon(q) if G is None else G.symmetric_difference(Polygon(q))
        for i in range(len(S.node)):
            if S.node[i] == w: V, F = S.mesh(i); a = V[F]; g = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1); P.append(np.einsum('ij,ijk->ik', rng.dirichlet((1, 1, 1), n), a[rng.choice(len(a), n, p=g / g.sum())]))
        P = np.vstack(P); r, y = np.hypot(P[:, 0] - x0, P[:, 2] - z0), P[:, 1]; q = np.abs(y) < (34.9 if w.startswith('wheels_drv') else 99); r, y = r[q], y[q]; out = ~contains_xy(G, r, y); tot += len(r)
        if out.any(): worst = max(worst, float(distance(G, points(np.c_[r[out], y[out]])).max()))
    return worst, tot
def on_rail(M, num):
    "the plain main wheel: does its tread still cover the rail head"
    plain = [n for n in M.wh if n.startswith('wheels_drv') and not M.flange_half(n)]; fl = [M.flange_half(n) for n in M.wh if n.startswith('wheels_drv') and n not in plain]
    if plain != ['wheels_drv2']: return False, f'drivers without a flange: {plain}; the print shows driver 2 alone'
    t = num['track_off_drivers']; g = (GAUGE + num['gauge_widening']) / 2; go = max(abs(t[0] - t[1]), abs(t[2] - t[1])) + g - max(fl) + 2 * PLAY; a, b = M.tread('wheels_drv2'); i, o = g - (a + go), b - go - (g + HEAD)
    return min(i, o) >= 0, f'driver 2, plain tyre: can stand {go:.2f} in off the middle of the track, held by the flanges of 1 and 3; tread {a:.2f} to {b:.2f}, rail head {g:.2f} to {g + HEAD:.2f}; still over it by {i:.2f} in at the inner edge and {o:.2f} at the outer. The inner figure rests on the widening ({num["gauge_widening"]} in, rule of 1921) and the hub play ({PLAY} each way, ASSUMED). With hubs worn to {WORN} each way {i - 2 * (WORN - PLAY):+.2f} and {o - 2 * (WORN - PLAY):+.2f}: under nought means so much of the rail head bare, not off the rail'
def arithmetic(M, num, out):
    "flanges, links and chains: [(ok, sentence)]"
    r = []; f = max(M.flange_half(n) for n in M.wh if n.startswith('wheels_drv')); room = (GAUGE + num['gauge_widening']) / 2 - f; worst = max(abs(v) for v in num['track_off_drivers']); r.append((worst <= room + PLAY, f'drivers: the middle of the track is {worst:.2f} in off the frame\'s; flange against rail leaves {room:.2f} in (gauge {GAUGE} + {num["gauge_widening"]} widening by the rule of 1921, flanges {f:.2f} in from the middle), hub play {PLAY}')); r.append(on_rail(M, num))
    # the trucks and the tender are laid on the middle of the track by the poses, so their wheels need only fit between the rails, on the curve and on straight track
    for what, names in (('engine truck', 'wheels_trk'), ('trailing truck', 'wheels_trl'), ('tender', 'wheels_tnd')):
        h = max(M.flange_half(n) for n in M.wh if n.startswith(names)); r.append((h < GAUGE / 2, f"{what}: flanges {h:.2f} in from the middle, 5/8 in under the tread; rail at {GAUGE / 2:.2f} straight, {(GAUGE + num['gauge_widening']) / 2:.2f} on the curve"))
    r.append((num['link_turn_deg'] <= 28, f"swing links turn {num['link_turn_deg']} degrees of the 28 their upper slots allow; travel {num['truck_travel']} in")); o, _ = poses(num['degree'], 1 if num['side'] == 'left' else -1); mv = max((o['shoe ' + n][:3, 3] for n in ('left', 'right')), key=lambda v: abs(v[1])); over = max(abs(mv[0]) - (PLATE['front'] - REACH), abs(mv[1]) - (PLATE['side'] - REACH)); r.append((over <= REACH / 4 and abs(mv[2]) < .02, f"the ball caps slide {abs(mv[0]):.2f} in along and {abs(mv[1]):.2f} across under their plates; the edge stands {max(over, 0):.2f} in past the plate, at most {REACH / 4:g} taken as good"))
    S = M.S; o, _ = M.pose(num['degree'], 1 if num['side'] == 'left' else -1)
    for nm, P in (('trucks/safety chain link', 'truck'), ('tendertrucks/truck safety chain link', None)):
        I = [i for i, q in enumerate(S.id) if q.startswith(nm + '#')]; runs = []
        for i in I:
            if runs and np.linalg.norm(S.mid[i] - S.mid[runs[-1][-1]]) < 3: runs[-1].append(i)
            else: runs.append([i])
        for q in runs:
            if len(q) < 3: continue
            C = S.mid[q]; ln = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); lowf = C[0][2] < C[-1][2]; a, b = (C[0], C[-1]) if lowf else (C[-1], C[0]); G = P or 'tender truck ' + ('front' if a[0] > (TF + TB) / 2 else 'back'); B = '' if P else 'tender'; d = np.linalg.norm((o[G] @ np.r_[a, 1])[:3] - (o[B] @ np.r_[b, 1])[:3]); r.append((d <= ln + .05, f"{nm.split('/')[1]} at {np.round(a, 0).astype(int).tolist()}: {ln:.1f} in long, needs {d:.1f}"))
    out += r; return r
PLAY = .10
def write(deg):
    "dense/curve.json: for the page"
    J = dict(note='Poses on a curve, engine frame standing still, inches; matrices are rows of 4x4, multiply on the left of the piece\'s own place. group_of() in curvecheck.py says which piece goes with which group; take lists them as pick.py selectors. engine_rise_at_truck: how much the front of the engine really lifts.', assumed='the curve itself', curves={})
    for d in sorted({0., 4., 8., deg}):
        for s in (1, -1):
            if d == 0 and s < 0: continue
            o, num = poses(d if d else .001, s); num['degree'] = d; J['curves'][f"{d:g} {num['side']}" if d else 'straight'] = dict(numbers=num, poses={k: np.round(v[:3], 6).tolist() for k, v in o.items()})
    return J
def main():
    global PLAY
    ap = argparse.ArgumentParser(); ap.add_argument('--curve', type=float, default=12.); ap.add_argument('--nose', type=float, default=0.); ap.add_argument('--folder'); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--travel', action='store_true'); ap.add_argument('--poses', action='store_true'); ap.add_argument('--gap', type=float, default=.5); a = ap.parse_args()
    global NOSE; NOSE = a.nose; J = write(a.curve)
    if a.poses: json.dump(J, open(os.path.join(HERE, 'curve.json'), 'w'), indent=0); print('dense/curve.json written'); return 0
    global RIDE; RIDE = a.travel; M = Machine(a.folder)
    if a.travel: travel(M); return 0
    if a.selftest: return selftest(M, a.curve)
    take = collections.defaultdict(set)
    for i, g in enumerate(M.g):
        if g: take[g if g != 'swept' else group_of(M.S.sub[i], M.S.name[i], M.S.node[i], M.S.mid[i])].add(M.S.id[i])
    import re as _r; short = {}
    for g, ids in take.items():          # whole names where a name goes whole, numbers where it is shared
        if not g or g == 'swept': continue
        by = collections.defaultdict(list); [by[q.rsplit('#', 1)[0]].append(int(q.rsplit('#', 1)[1])) for q in ids]; short[g] = sorted(n if len(v) == len({M.S.id[i] for i in M.S.by[n]}) else n + '#' + str(k) for n, v in by.items() for k in ([0] if len(v) == len({M.S.id[i] for i in M.S.by[n]}) else sorted(v)))
    J['take'] = short; J['bends'] = M.flex; NOSE or json.dump(J, open(os.path.join(HERE, 'curve.json'), 'w'), indent=0); bad = 0; X = [f"Engine and tender on a curve of {a.curve:g} degrees (assumed), the trailing truck's nose {NOSE:+g} in, solids of {kit.OUT}. {time.strftime('%H:%M UTC', time.gmtime())}"]; allh = {}; allg = {}
    for side in (1, -1):
        for play in (PLAY, -PLAY):
            H, G, num = M.test(a.curve, side, play, a.gap)
            for h in H: k = h[:2]; allh[k] = max(allh.get(k, (0,) * 7), (h[3], h[2], h[4], h[5], h[6], num['side']))
            for d, p, q in G: allg[p, q] = min(allg.get((p, q), 9.), d)
        X.append(f"Curve to the {num['side']}: " + json.dumps(num))
        for ok, t in arithmetic(M, num, []): X.append(('  ok  ' if ok else '  NO  ') + t); bad += not ok
    F = [(k, v) for k, v in allh.items() if not met(*k)]; bad += len(F); X += ['', f'TOUCHING ({len(F)} kinds)'] + [f'  {v[0]:8.2f} cu in, {v[2]} in thick, {v[1]} places  {k[0]}  <->  {k[1]}  at {v[3]}, curve to the {v[5]}' + (f'; on straight track {v[4]}' if v[4] else '') for k, v in sorted(F, key=lambda q: -q[1][0])]
    X += ['', 'MEETS BY DESIGN'] + [f'  {k[0]}  <->  {k[1]}: {met(*k)}' for k in allh if met(*k)]; X += ['', f'NEAREST, under {a.gap} in and nearer than on straight track'] + [f'  {d:5.2f} in  {p}  <->  {q}' for (p, q), d in sorted(allg.items(), key=lambda q: q[1]) if (p, q) not in allh][:60]; X += ['', 'BENDS, not tested: ' + ', '.join(M.flex)]
    X.append(f"\n{'NOTHING TOUCHES' if not bad else str(bad) + ' FAULTS'} on a curve of {a.curve:g} degrees, both ways. Wheels at every angle; rods and gear in ONE crank position (rodcheck.py turns them)."); os.makedirs(os.path.expanduser('~/render/fit'), exist_ok=True); open(os.path.expanduser('~/render/fit/curve%s.txt' % (f'_nose{NOSE:+g}' if NOSE else '')), 'w').write('\n'.join(X) + '\n'); print('\n'.join(X)); return 1 if bad else 0
def selftest(M, deg):
    "faults planted in the machine: each must be named; and one harmless piece that must not be"
    S = M.S; ok = True; far, tot = swept_holds(M); g = far < .03; ok &= g; print(('ok      ' if g else 'WRONG   ') + f'{tot} random points of the wheels\' own faces: the furthest stands {far:.4f} in outside the swept bodies, .03 allowed'); bx = lambda c, s: kit.box(*s, 0, tuple(c)); o, num = poses(deg, 1); t = num['truck_travel']
    plant = [('a pipe 2 in inside the reach of the truck\'s equaliser', bx((207, -15.2, 22), (10, 1, 1)), 'trucks/', True), ('a bar where the front truck wheel swings', bx((TRK[0], 25.3, 26), (2, 1, 2)), 'trucks/', True), ('a bracket by the trailing tyre', bx((XTRL, -23.6, 36), (3, 1, 3)), 'trucks/', True), ('a lug under the tender sill over a truck wheel', None, 'tendertrucks/', True), ('a bar well clear of all', bx((184, 0, 200), (4, 4, 4)), '', False), ('a bar in the hollow of a tender wheel, at radius 12.8', None, 'tendertrucks/', False)]
    n0 = len(S.id)
    wt = next(k for n, (k, *_ ) in M.wh.items() if n == 'wheels_tnd1'); q = S.hi[wt]; plant[3] = (plant[3][0], bx((S.mid[wt][0] + 8, 26.2, 33), (1.5, .8, 1.5)), 'tendertrucks/', True); plant[5] = (plant[5][0], bx((S.mid[wt][0] + 8, 26.2, 28), (1.5, .8, 1.5)), 'tendertrucks/', False)          # by the rim, radius 17, the wheel's inner face stands at |y| 26.7 and comes to 25.8 on the curve; at 12.8 it stands at 28 and comes no nearer than 27.1
    lo, hi, mid = [S.lo], [S.hi], [S.mid]
    for k, (n, b, _, _) in enumerate(plant): v = np.array(b.bounding_box()); S.id.append(f'planted/{k}#0'); S.sub.append('planted'); S.name.append(n); S.node.append(''); M.g.append('tender' if k in (3, 5) else ''); M.body[n0 + k] = b; lo.append(v[None, :3]); hi.append(v[None, 3:]); mid.append((v[None, :3] + v[None, 3:]) / 2)
    S.lo, S.hi, S.mid = np.vstack(lo), np.vstack(hi), np.vstack(mid); H = [h for s in (1, -1) for h in M.test(deg, s, 0., .02)[0]]; H0 = M.test(.001, 1, 0., .02)[0]
    for k, (n, b, w, must) in enumerate(plant):
        got = [h for h in H if f'planted/{k}' in h[:2] and (h[0] + h[1]).count(w)]; st = [h for h in H0 if f'planted/{k}' in h[:2]]; good = bool(got) == must and not st; ok &= good; print(('caught  ' if got else 'silent  ') + ('as it should' if good else 'WRONG') + f": {n}" + (f": {got[0][0]} <-> {got[0][1]}" if got else '') + ('; touches on straight track too' if st else ''))
    keep = M.wh['wheels_drv2']; k, rr, y = keep; a = M.tread('wheels_drv2')[0]
    # the hollow of the main wheel's inner face: a bar .05 clear of the deepest thing out by the weight is met when the wheel comes PLAY nearer; a bar as deep, but further in, is not
    V = np.vstack([M.S.mesh(i)[0] for i in range(n0) if S.node[i] == 'wheels_drv2' and S.name[i] in ('lead hole plug', 'cover plate screw', 'counterbalance pocket cover plate')]); V = V[V[:, 1] > 0]; q = V[V[:, 1].argmin()]; r_ = math.hypot(q[0] - L.NODES['wheels_drv2'][0], q[2] - L.NODES['wheels_drv2'][2]); W_ = M.solid(k).translate((0, -PLAY, 0))
    for what, r2, must in ((f'a bar .05 clear of the inner face at radius {r_:.1f}, wheel {PLAY} nearer', r_, True), ('the same bar at radius 16', 16., False)):
        b = kit.box(1, .3, 1, 0, (L.NODES['wheels_drv2'][0], float(q[1]) - .05 - .15, L.NODES['wheels_drv2'][2] + r2)); got = (W_ ^ b).volume() > .004; ok &= got == must; print(('caught  ' if got else 'silent  ') + ('as it should' if got == must else 'WRONG') + ': ' + what)
    for what, wh, must in (('driver 2 as drawn on the rail', keep, True), ('driver 2 with 1.5 in cut from the inner side of its tread', (k, np.where((y > 0) & (y < a + 1.5), 0, rr), y), False), ('driver 2 with 1.5 in cut from the outer side', (k, np.where(y > M.tread('wheels_drv2')[1] - 1.5, 0, rr), y), False)):
        M.wh['wheels_drv2'] = wh; got, t_ = on_rail(M, num); ok &= got == must; print(('ok      ' if got else 'caught  ') + ('as it should' if got == must else 'WRONG') + f': {what}: {t_}')
    M.wh['wheels_drv2'] = keep
    # the pose itself: every truck axle's middle must lie on the track, the drawbar keep its length
    R = radius(deg); b = -(R - math.sqrt(R * R - 83. ** 2)) / 2; C = np.array((0, b + R)); w = [np.hypot(*((o[g] @ np.array((x, 0, 0, 1)))[:2] - C)) - R for g, x in (('truck', TRK[0]), ('truck', TRK[1]), ('trailer', XTRL), ('tender truck front', TF), ('tender truck back', TB))]; pin = (o['tender'] @ np.r_[TP, 1])[:3]; bar = np.linalg.norm(pin - EP); g = max(map(abs, w)) < .02 and abs(bar - (EP[0] - TP[0])) < 1e-3; ok &= g; print(('ok      ' if g else 'WRONG   ') + f'axles off the middle of the track by {np.round(w, 3).tolist()} in; drawbar {bar:.3f} in long')
    m, _ = poses(deg, -1); f = np.diag([1, -1, 1, 1.]); g = max(np.abs(f @ o[k] @ f - m[k.replace('left', '@').replace('right', 'left').replace('@', 'right')]).max() for k in o) < 1e-9; ok &= g; print(('ok      ' if g else 'WRONG   ') + 'the curve to the right is the mirror of the curve to the left'); print('SELF-TEST ' + ('passed' if ok else 'FAILED')); return 0 if ok else 1
if __name__ == '__main__': sys.exit(main())
