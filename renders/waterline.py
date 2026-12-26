"""The water in the boiler, found from the boiler's own solids: the space that a flood fills behind the cut, between the sheets, as high as it stands in the gauge glass.
    python renders/waterline.py [folder]      prints level, area and corners"""
import numpy as np
SHEETS = ('course sheet', 'dome course', 'back head sheet', 'throat sheet', 'door sheet', 'tube sheet', 'crown sheet', 'combustion chamber sheet', 'mud ring', 'side sheet', 'roof sheet', 'fire door ring', 'course, ', 'smokebox sheet', 'barrel')


def section(P, y0, sub=('boiler', 'firebox'), names=SHEETS):
    "segments (x, z) where the plane y = y0 goes through the sheets"
    out = []; seen = set()
    for p in P:
        if p['sub'] not in sub or not any(k in p['name'] for k in names) or any(k in p['name'] for k in ('jacket', 'lagging', 'rivet', 'bolt', 'stay', 'washer', 'liner')): continue
        for T in p['T']:
            V = p['V'] @ T[:3, :3].T.astype(float) + T[:3, 3]; t = V[p['F']]; s = t[:, :, 1] - y0; k = (s.min(1) < 0) & (s.max(1) >= 0); t, s = t[k], s[k]
            if not len(t): continue
            seen.add(p['name']); q = []
            for a, b in ((0, 1), (1, 2), (2, 0)): m = (s[:, a] < 0) != (s[:, b] < 0); w = np.where(m, s[:, a] / np.where(m, s[:, a] - s[:, b], 1), np.nan); q.append(t[:, a] + (t[:, b] - t[:, a]) * w[:, None])
            q = np.stack(q, 1)[:, :, [0, 2]]; good = ~np.isnan(q[:, :, 0]); q = q[good.sum(1) == 2]; good = ~np.isnan(q[:, :, 0]); q = q[good].reshape(-1, 2, 2); out.append(q)
            if p['name'] in ('front tube sheet', 'back tube sheet') and len(q): x = np.median(q[..., 0]); out.append(np.array([[[x, q[..., 1].min()], [x, q[..., 1].max()]]]))      # its holes are stopped by the tubes
    return np.concatenate(out), sorted(seen)


def level(P):
    "the top of the water that stands in the gauge glass, one of the solids; without that piece the middle one of the three gauge cocks. Inches"
    z = [float((p['V'] @ T[:3, :3].T + T[:3, 3])[:, 2].max()) for p in P if p['sub'] == 'backhead' and p['name'] == 'water in the glass' for T in p['T']]
    if z: return z[0]
    z = sorted(float((T[:3, :3] @ ((p['V'].min(0) + p['V'].max(0)) / 2) + T[:3, 3])[2]) for p in P if p['sub'] == 'backhead' and p['name'] == 'gauge cock body' for T in p['T'] if (p['V'] @ T[:3, :3].T + T[:3, 3])[:, 1].max() < -25); assert len(z) == 3, f'no water in the glass, and {len(z)} gauge cocks, not three'; return z[1]


def outline(P, y0=-3.31, top=None, h=.2, seed=(0., 95.), say=print):
    "corners (x, z) in inches, in order round each part of the water that the cut shows"
    top = level(P) if top is None else top; S, names = section(P, y0); lo = S.min((0, 1)) - 4 * h; n = ((S.max((0, 1)) - lo) / h + 6).astype(int); wall = np.zeros(n, bool)
    L = np.linalg.norm(S[:, 1] - S[:, 0], axis=1); k = np.ceil(L / (h * .35)).astype(int) + 1; i = np.repeat(np.arange(len(S)), k); t = np.concatenate([np.linspace(0, 1, j) for j in k]); q = ((S[i, 0] + (S[i, 1] - S[i, 0]) * t[:, None] - lo) / h).astype(int); wall[q[:, 0], q[:, 1]] = True
    grow = int(1.2 / h); solid = wall.copy()
    for _ in range(grow): m = wall.copy(); m[1:] |= wall[:-1]; m[:-1] |= wall[1:]; m[:, 1:] |= wall[:, :-1]; m[:, :-1] |= wall[:, 1:]; wall = m            # rivet holes and laps are closed: thick walls first, the flood then grows back to the sheets
    wall[[0, -1]] = True; wall[:, 0] = True; wall[:, int((top - lo[1]) / h):] = True; w = np.zeros_like(wall); seeds = [seed]; leg = [section(P, y0, names=(k,))[0] for k in ('back head sheet', 'door sheet')]; zz = leg[1][..., 1].min() + 12; seeds.append((np.mean([q[np.argsort(abs(q.mean(1)[:, 1] - zz))[:2]].mean((0, 1))[0] for q in leg]), zz))      # and the leg below the fire door, which the cut parts from the rest
    for q in seeds: w[tuple(((np.array(q) - lo) / h).astype(int))] = True
    free = ~wall
    while True:
        a = w.sum(); m = w.copy(); m[1:] |= w[:-1]; m[:-1] |= w[1:]; m[:, 1:] |= w[:, :-1]; m[:, :-1] |= w[:, 1:]
        for ax in (0, 1):                       # run on along rows and columns as far as nothing stands in the way
            for flip in (1, -1):
                f, g = np.moveaxis(free, ax, 0)[::flip], np.moveaxis(m, ax, 0)[::flip]; r = np.zeros(g.shape[1], bool)
                for j in range(len(g)): r = (r | g[j]) & f[j]; g[j] = r
        w = m & free
        if w.sum() == a: break
    solid[:, int((top - lo[1]) / h):] = True
    for _ in range(grow): m = w.copy(); m[1:] |= w[:-1]; m[:-1] |= w[1:]; m[:, 1:] |= w[:, :-1]; m[:, :-1] |= w[:, 1:]; w = m & ~solid
    reach = (np.flatnonzero(w.any(1))[[0, -1]] * h + lo[0]).round(1); depth = (np.flatnonzero(w.any(0))[[0, -1]] * h + lo[1]).round(1)
    E = {}                                      # walk round the edge of the flood
    for (dx, dz), (a, b) in {(1, 0): ((1, 0), (1, 1)), (0, 1): ((1, 1), (0, 1)), (-1, 0): ((0, 1), (0, 0)), (0, -1): ((0, 0), (1, 0))}.items():
        for x, z in np.argwhere(w & ~np.roll(w, (-dx, -dz), (0, 1))): E.setdefault((x + a[0], z + a[1]), []).append((x + b[0], z + b[1]))
    loops = []
    while E:
        s = next(iter(E)); c = [s]; v = s
        while True:
            u = E[v].pop(); E[v] or E.pop(v)
            if u == s: break
            c.append(u); v = u
        loops.append(c)
    loops = [np.array(c, float) for c in loops if len(c) * h > 30]

    def thin(q, e):
        if len(q) < 3: return q
        a, b = q[0], q[-1]; d = b - a; L = np.hypot(*d); r = abs((q[:, 0] - a[0]) * d[1] - (q[:, 1] - a[1]) * d[0]) / L if L else np.hypot(*(q - a).T); i = int(r.argmax()); return np.array([a, b]) if r[i] < e else np.vstack([thin(q[:i + 1], e)[:-1], thin(q[i:], e)])
    for i, c in enumerate(loops): j = int(np.hypot(*(c - c[0]).T).argmax()); c = np.vstack([thin(c[:j + 1], 1.3)[:-1], thin(np.vstack([c[j:], c[:1]]), 1.3)[:-1]]) * h + lo; loops[i] = c
    say('water: level', round(top, 1), 'in; from x', reach, 'z', depth, 'area', round(w.sum() * h * h / 144, 1), 'sq ft in', len(loops), 'parts, corners', [len(c) for c in loops], '; sheets', len(names)); return loops, top, names


if __name__ == '__main__':
    import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../dense'); import kit
    c, top, names = outline(kit.load_all(folder=sys.argv[1] if len(sys.argv) > 1 else HERE + '/../dense/out')); print(names); [print(q.round(1).tolist()[:12]) for q in c]
