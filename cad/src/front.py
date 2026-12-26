"""Smokebox, stack, internal-projection nozzle, superheater header: RAG July 1914 p346, RAG April 1915."""
from kit import *
from rods import hexnut
import boiler
def steam_pipe(P, s):
    """Centre lines of the inside pipe and of the casing outside the smokebox, side s."""
    B = P.boiler_K4s; z = P.sz; zd = z + B.dry_pipe_z; x0 = P.fts_x; x = P.stack_x; ze = P.axle_z + P.gear_K4s.valveZ + P.cylinder_K4s.valve_bush_od / 2 + 5.8; end = [(x, s * (P.valve_y - 1.0), ze + 9), (x, s * (P.valve_y - 1.0), ze)]
    return [(x0 + 19.5, s * 20, zd - 1), (x - 8, s * 22, zd - 3), (x + 1, s * 31, z + 5), (x, s * 42.5, z - 14)] + end, [(x + 1.2, s * 34.6, z + 1), (x, s * 42.8, z - 14)] + end
def smokebox(P):
    F = P.front_end; B = P.boiler_K4s; ri = F.smokebox_id / 2; t = B.plate_smokebox; x0 = P.fts_x + 9.05; x1 = P.sbx_x; z = P.sz; sx = P.stack_x
    sh = pipe('x', ri + t, ri, x0, x1, (0, z)) - cyl('z', F.stack_top_d / 2 - .6, z + 20, z + 60, (sx, 0)) - cyl('z', 10.3, z - 60, z - 20, (sx, 0)) - fuse(*[sweep(steam_pipe(P, s)[1], 6.64, bend=9) for s in (1, -1)])          # openings for stack, exhaust stand and steam pipes
    liner = pipe('x', ri + t + .55, ri + t, P.fts_x + 3, P.fts_x + 13.5, (0, z)); S, bot = boiler.prof(P); liner = liner - cyl('x', S[3][1] + .005, P.fts_x, P.fts_x + 9.02, (0, bot + S[3][1])); r1 = pipe('x', ri, ri - 2.6, x1 - 2.6, x1, (0, z)); r2 = pipe('x', ri, ri - 2.2, sx + 18, sx + 22, (0, z))
    R = ri + t + .9
    front = rev([(x1, R - 3.2), (x1 + .4, R, .4), (x1 + 1.3, R, .4), (x1 + 2.2, ri - 6, 3), (x1 + 3.8, 22), (x1 + 4.6, 20.6), (x1 + 4.0, 20.4), (x1 + 2.6, 20), (x1 + 1.3, ri - 6), (x1 + .7, ri - 3)], 'x', (0, z))
    door = rev([(x1 + 4.0, 22.3), (x1 + 5.0, 22.5, .3), (x1 + 8.2, 12, 9), (x1 + 9, .01), (x1 + 8.3, .01), (x1 + 7.5, 12, 9), (x1 + 4.3, 20)], 'x', (0, z))
    dogs = [Pos(0, 0, z) * Rot(30 * i + 15, 0, 0) * (box(x1 + 3.6, x1 + 5.9, -.9, .9, 20.2, 24.4) + hexnut('x', 1.7, x1 + 5.9, x1 + 7, (0, 22.8))) for i in range(12)]
    hinge = [box(x1 + 2.5, x1 + 8.6 - 1.5, 6, 25.5, z + s * 9 - 1.4, z + s * 9 + 1.4) & rev([(x1 + 1, 30), (x1 + 5.6, 27), (x1 + 6.0, 22), (x1 + 8.9, 12), (x1 + 9.7, .01), (x1 + 1, .01)], 'x', (0, z)) for s in (1, -1)] + [cyl('z', 1.1, z - 13, z + 13, (x1 + 4.6, 25.6))]
    # exhaust table, deflecting plate, netting frame, diaphragm behind the stack
    tz = z - 16.625; w = math.sqrt(ri ** 2 - 16.625 ** 2) - .3
    table = box(P.fts_x + 6, sx + 20, -w, w, tz - .25, tz) - cyl('z', 10.8, tz - 3, tz + 3, (sx, 0))
    dia = (box(sx - 14.95, sx - 14.55, -ri + .1, ri - .1, tz, z + ri - .5) & cyl('x', ri - .1, sx - 20, sx, (0, z))) - fuse(*[sweep(steam_pipe(P, s)[0], 4.3, bend=9) for s in (1, -1)])
    net = (prism([(sx + 20, tz), (sx + 33, z + ri), (sx + 33.6, z + ri), (sx + 20.6, tz)], -ri, ri) & cyl('x', ri - .1, sx, sx + 45, (0, z)))
    return dict(shell=[sh, liner], frame=[r1, r2], front=[front, door] , fittings=dogs + hinge, plates=[table, dia, net])
def stack(P):
    F = P.front_end; z = P.sz; r = P.front_end.smokebox_id / 2 + P.boiler_K4s.plate_smokebox; sx = P.stack_x; top = F.stack_top_above_rail; rt = F.stack_top_d / 2; rc = F.stack_choke_d / 2; bot = z - 4.0
    zc = z + 1; t = .35
    inner = lambda q: rc + (rt - rc) * (q - zc) / (top - zc)
    ext = rev([(bot, rc + 3.4), (bot, rc + 3.4 + t), (bot + 2.2, rc + 1.4 + t, 3), (zc + 1, rc + t, 2), (z + r + 2, inner(z + r + 2) + t), (z + r + 2, inner(z + r + 2)), (zc + 1, rc, 2), (bot + 2.2, rc + 1.4, 3)], 'z', (sx, 0))
    out = rev([(z + r - 7, inner(z + r + 2) + 9), (z + r - 1.2, inner(z + r) + 5, 4), (z + r + 5, inner(z + r + 5) + 1.4, 5), (top - 3, rt + 1.0), (top - 2.6, rt + 2.0, .3), (top - .5, rt + 2.4, .4), (top, rt + 1.9, .3), (top, rt), (z + r + 2, inner(z + r + 2)), (z + r - 7, inner(z + r + 2) + 1)], 'z', (sx, 0)) - cyl('x', r, sx - 60, sx + 60, (0, z))
    return ext, out
def nozzle(P):
    """Round 7 5/8 bore choked by four wedge projections so the free area is 38.19 sq in."""
    F = P.front_end; z = P.sz; sx = P.stack_x; top = z - 4.0 - F.nozzle_to_stack_bottom; a = F.nozzle_area_in2; base = z - 39.25
    d = 8.0; w = (math.pi * d * d / 4 - a) / 4                       # area each projection must block
    ln = 2.6; wd = w / (ln * .75) 
    tip = rev([(top - 6, 5.6), (top - 5, 5.6, .4), (top - .6, 4.9, .4), (top, 4.6), (top, d / 2), (top - 6, d / 2 + .8)], 'z', (sx, 0))
    # projection plan: triangle on the bore pointing at the centre, sharp edge down to meet the jet
    pr = []; r = d / 2
    lo, hi = .5, 8.0
    def area(b): return b * (r - (r - ln)) / 2 + (r * r * math.asin(b / 2 / r) - b / 2 * math.sqrt(r * r - b * b / 4))
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (m, hi) if area(m) < w else (lo, m)
    q = math.sqrt(r * r - lo * lo / 4); pl = prism([(q + .5, lo / 2), (q + .5, -lo / 2), (q, -lo / 2), (q - ln, 0), (q, lo / 2)], top - 1.1, top, 'XY')
    for i in range(4): pr.append(Pos(sx, 0, 0) * Rot(0, 0, 45 + 90 * i) * pl)
    pipe_ = rev([(base, 10.2), (base + 1.2, 10.2), (base + 1.2, 6.2, .8), (top - 6.6, 5.2), (top - 6.6, 6.6), (top - 6, 6.6), (top - 6, d / 2 + .8), (base, 5.4)], 'z', (sx, 0))
    bolts = [cyl('z', .5, top - 7.6, top - 4.6, (sx + 6.1 * math.cos(t), 6.1 * math.sin(t))) for t in (.3, 1.87, 3.44, 5.01)]
    return tip, pr, pipe_, dict(area=math.pi * r * r - 4 * area(lo), bore=d, base_width=lo, length=ln, top=top)
def header(P):
    """Superheater header casting and one row of element ends sweeping up to it."""
    B = P.boiler_K4s; z = P.sz; zd = z + B.dry_pipe_z; x0 = P.fts_x
    h = fuse(cyl('x', 6.6, x0 + 2, x0 + 7, (0, zd)), box(x0 + 6.5, x0 + 19.5, -30, 30, zd - 5.6, zd + 4.2) & cyl('x', 38, x0, x0 + 40, (0, z))) - box(x0 + 7.6, x0 + 18.4, -27, 27, zd - 4.4, zd - .6) - box(x0 + 13, x0 + 18.4, -27, 27, zd + .4, zd + 3.0) - cyl('x', 4.25, x0, x0 + 8, (0, zd))
    els = []
    for r, q in enumerate(B.flue_rows):
        for c in B.flue_cols:
            for s in (1, -1):
                xh = x0 + 9.0 + r * 2.1; zz = z + q
                for dy, dz_ in ((1.05, 1.05), (-1.05, -1.05)): els.append(sweep([(x0 + 5, s * c + dy, zz + dz_), (xh, s * c + dy, zz + dz_), (xh, s * c + dy, zd - 5.5)], .75, bend=3.2))
    # branch pipes to the valve chests
    br = [sweep(steam_pipe(P, s)[0], 4.1, 3.6, bend=9) for s in (1, -1)]; casing = [sweep(steam_pipe(P, s)[1], 6.6, 6.35, bend=9) for s in (1, -1)]
    return h, els, br, casing
