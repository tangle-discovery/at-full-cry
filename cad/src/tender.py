"""Seven-thousand-gallon water-bottom tender on two four-wheel trucks; proportions from the p343 photograph."""
from kit import *
import body
def build(P):
    T = P.tender_K4s; f = P.tnd_x[0]; x1 = f + 20; x0 = x1 - T.tank_len; w = T.tank_w / 2; z0 = T.deck_z; z1 = z0 + T.tank_h; t = .25; sl = x0 + T.tank_len * .46; cw = 38
    rb = lambda b, r: fillet(b.edges().filter_by(Axis.Z), r)
    tank = rb(box(x0, x1, -w, w, z0, z1), 5) - prism([(x1 + 1, z0 + 16), (x1 - 60, z0 + 16), (sl + 8, z0 + 46), (sl, z1 + 1), (x1 + 1, z1 + 1)], -cw, cw)
    inn = rb(box(x0 + t, x1 - t, -w + t, w - t, z0 + t, z1 - t), 4.75) - prism([(x1 + 1, z0 + 16 - t), (x1 - 60 - t, z0 + 16 - t), (sl + 8 - t, z0 + 46), (sl - t, z1 + 1), (x1 + 1, z1 + 1)], -cw - t, cw + t)
    rim = rb(box(x0 - .3, x1 + .3, -w - .3, w + .3, z1 - 3, z1 + 3), 5.2) - rb(box(x0, x1, -w, w, z1 - 4, z1 + 4), 5)
    man = rev([(z1, 13), (z1 + 5, 13), (z1 + 5, 14), (z1 + 6, 14, .4), (z1 + 7.5, 6, 3), (z1 + 7.5, .01), (z1, .01)], 'z', (x0 + 48, 0)); vent = sweep([(x0 + 24, 40, z1), (x0 + 24, 40, z1 + 16), (x0 + 30, 40, z1 + 16), (x0 + 30, 40, z1)], .8, bend=2.8)
    lad = [cyl('y', .5, 38, 52, (x0 - 3, z0 + 6 + 9 * i)) for i in range(7)] + [cyl('z', .5, z0, z1 + 8, (x0 - 3, y)) for y in (38, 52)]
    sz = z0; fr = [box(x0 + 1, x1, 48, 52, sz - 8, sz - 1), box(x0 + 1, x1, -52, -48, sz - 8, sz - 1), box(x0 + 1, x1, 10, 16, sz - 12, sz - 1), box(x0 + 1, x1, -16, -10, sz - 12, sz - 1), box(x0 - 5, x0 + 1, -58, 58, sz - 10, sz - 1), box(x1, x1 + 7, -56, 56, sz - 10, sz - 1), box(x0 - 5, x1 + 7, -w + 1, w - 1, sz - 1, sz)]
    tk = []; bx = []; sp = []; zc = P.wheels.tender_d / 2; h = T.truck_wb / 2
    for c in ((P.tnd_x[0] + P.tnd_x[1]) / 2, (P.tnd_x[2] + P.tnd_x[3]) / 2):
        for s in (1, -1):
            y = s * 38.5; pr = lambda p, d=3: prism(p, y - d, y + d)
            tk.append(pr([(c - h - 9, zc + 6, 1), (c - h - 9, zc + 9, 1), (c - h + 10, zc + 10, 4), (c - 11, zc + 15, 4), (c + 11, zc + 15, 4), (c + h - 10, zc + 10, 4), (c + h + 9, zc + 9, 1), (c + h + 9, zc + 6, 1), (c + h - 8, zc + 5, 4), (c + 12, zc - 7, 4), (c - 12, zc - 7, 4), (c - h + 8, zc + 5, 4)], 1.8) - pr([(c - 8, zc - 3, 1), (c - 8, zc + 11, 1), (c + 8, zc + 11, 1), (c + 8, zc - 3, 1)]) - pr([(c + 11, zc - 3, 1), (c + 11, zc + 11, 1), (c + 21, zc + 6.6, 1)]) - pr([(c - 11, zc - 3, 1), (c - 21, zc + 6.6, 1), (c - 11, zc + 11, 1)]))
            for e in (-1, 1): q = c + e * h; bx += [prism([(q - 5.5, zc - 6, 1.5), (q - 5.5, zc + 6), (q + 5.5, zc + 6), (q + 5.5, zc - 6, 1.5)], y - s * 1.5, y + s * 5.5) - cyl('y', 2.77, -41.6, 41.6, (q, zc)), box(q - 5, q + 5, min(y + s * 5.4, y + s * 6.1), max(y + s * 5.4, y + s * 6.1), zc - 3.5, zc + 5)]
            sp += [(c + q, y, zc - 3) for q in (-3.8, 0, 3.8)]
        tk += [box(c - 7, c + 7, -41, 41, zc + 7.5, zc + 10.9) + box(c - 7, c + 7, -34, 34, zc + 7.5, zc + 13), cyl('z', 8, zc + 13, sz - 11, (c, 0)), box(c - 6, c + 6, -10, 10, sz - 11, sz - 1)]
    B = lambda x, X, s, y, Y, z, Z: box(x, X, min(s * y, s * Y), max(s * y, s * Y), z, Z)
    st = [q for s in (1, -1) for i in range(2) for q in (B(x1 + 2, x1 + 8, s, 50, 59, 14 + 14 * i, 15 + 14 * i), B(x1 + 2, x1 + 2.5, s, 50, 59, 14 + 14 * i, 28 + 14 * i))] + [q for s in (1, -1) for q in (B(x0 - 8, x0 - 1, s, 50, 58, 14, 15), B(x0 - 4, x0 - 3, s, 50, 51, 14, 34))]
    m = sum(P.tnd_x) / 4; scoop = prism([(m - 6, 34), (m + 2, 34), (m - 22, 8), (m - 32, 6), (m - 34, 9), (m - 26, 12)], -6, 6) + box(m - 6, m + 2, -10, 10, 32.6, 34)
    # coal: lumps on the slope sheet, seeded so every build is the same
    rng = np.random.default_rng(1737); coal = []
    for i in range(230):
        x = rng.uniform(sl - 4, x1 - 5); y = rng.uniform(-cw + 3, cw - 3); u = (x - sl) / (x1 - sl); hh = z1 + 13 - 16 * abs(2 * u - .8) ** 1.6 - 13 * (abs(y) / cw) ** 2.2; ax = rng.normal(size=4); ax /= np.linalg.norm(ax); hh = min(hh, z0 + 19 + (x1 - 6 - x) * 1.35); coal.append((x, y, hh - rng.uniform(0, 3), *ax))
    u = np.linspace(0, 1, 9); fill = prism([(sl + v * (x1 - 2 - sl), min(z1 + 6 - 16 * abs(2 * v - .8) ** 1.6, z0 + 15.5 + (1 - v) * (x1 - 2 - sl) * 1.33)) for v in np.linspace(0, .985, 14)] + [(sl + 60, z0 + 16.2), (sl + 12, z0 + 46)], -cw + 6, cw - 6)
    lump = None
    # coal gates: planks across the pit mouth with a shovelling door at the deck (form assumed; the photograph does not show the tender front)
    npl = 6; ph = (z1 - z0 - 16) / npl; gates = [box(x1 - 2.2, x1 - .4, y0, y1, z0 + 16 + k * ph + .2, z0 + 16 + (k + 1) * ph - .2) for k in range(npl) for y0, y1 in (((-cw, -13), (13, cw)) if k < 3 else ((-cw, cw),))]
    gates += [box(x1 - .4, x1 + .2, y - 1.2, y + 1.2, z0 + 16, z1) for y in (-cw + 2, -14, 14, cw - 2)]
    return dict(paint=[tank - inn, rim, man] + gates, pipes=[vent] + lad), dict(paint=fr + tk + st, boxes=bx, cast=[body.coupler(x0 - 3, -1, 34.5), scoop]), (pipe('z', 1.8, .9, 0, 10.5), sp), (lump, coal, fill), (x0, x1, w, z0, z1)
