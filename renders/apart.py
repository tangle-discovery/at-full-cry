"""Every piece of the engine laid out by itself on a floor, in the order in which it is wanted: row after row, left to right, the first row nearest. The order is dense/order.json as it is written there.
Each piece only turned to lie flat on its broadest side and moved; none is scaled, none left out. plan(P) -> {id: 4x4 in metres}, extent, and what the order does not reach (laid last)."""
import json, math, os, numpy as np
IN = .0254; HERE = os.path.dirname(os.path.abspath(__file__)); STATE = {}


def flat(V, F):
    "rotation that lays a shape down: thinnest way up, longest way along x; an arch stands on its two edges, not on its back"
    a, b, c = (V[F[:, i]] for i in range(3)); w = np.linalg.norm(np.cross(b - a, c - a), axis=1) + 1e-12; m = (a + b + c) / 3; g = (m * w[:, None]).sum(0) / w.sum(); d = m - g; best = None
    _, E = np.linalg.eigh((d * w[:, None]).T @ d)
    for B in (np.eye(3), E.T):
        U = V @ B.T; e = np.ptp(U, axis=0); o = np.argsort(-e); B = B[o]; vol = np.prod(e)
        if best is None or vol < best[0] * .98: best = (vol, B)
    B = best[1].copy(); z = V @ B[2]
    if (g @ B[2]) < (z.max() + z.min()) / 2: B[2] = -B[2]
    if np.linalg.det(B) < 0: B[1] = -B[1]
    return B


def shelves(sizes, width, gap):
    "rows of boxes in the given order; places of their middles, and the size of the whole"
    x = y = row = wide = 0.; out = []
    for a, b in sizes:
        if x > 0 and x + a > width: y += row + gap; x = row = 0.
        out.append((x + a / 2, y + b / 2)); x += a + gap; row = max(row, b); wide = max(wide, x - gap)
    return out, (wide, y + row)


def plan(P, width=52.):
    import collections, sequence; where = {}; count = collections.Counter(); shape = []
    for q, p in enumerate(P):
        base = f"{p['sub']}/{p['name']}"; K = p.get('K'); n = len(p['T'])
        for i in range(n): where[f'{base}#{K[i] if K is not None else count[base] + i}'] = (q, i)
        count[base] += n; B = flat(p['V'].astype(float), p['F']); U = p['V'] @ B.T; shape.append((B, U.min(0), U.max(0)))
    seen = set(); groups = []
    for s in sequence.O['steps']:
        g = [i for m in s['moves'] if 'bench' not in m for r in m['pieces'] for i in sequence.spread(r) if i in where and i not in seen]; seen.update(g); g and groups.append((s['id'], g))
    left = [i for i in where if i not in seen]; left and groups.append(('not in the order', left)); tiles = []; gap = .035
    for name, g in groups:
        g = sorted(g, key=lambda i: -np.prod((shape[where[i][0]][2] - shape[where[i][0]][1])[:2] + 1.)); size = [tuple((shape[where[i][0]][2] - shape[where[i][0]][1])[:2] * IN) for i in g]; area = sum((a + gap) * (b + gap) for a, b in size); w = max(max(a for a, _ in size), 1.35 * math.sqrt(area)); at, (a, b) = shelves(size, w, gap); tiles.append((g, at, a, b))
    # tiles in order on a skyline: each goes to the lowest place near the front where it fits, so the order runs from near to far
    G = .12; step = .05; N = int(width / step); sky = np.zeros(N); spots = []
    for g, at, a, b in tiles:
        n = min(N, int(math.ceil((a + G) / step))); top = np.lib.stride_tricks.sliding_window_view(sky, n).max(1); waste = top + .15 * (top - np.lib.stride_tricks.sliding_window_view(sky, n).mean(1)); j = int(np.argmin(np.round(waste, 2))); spots.append((j * step, top[j])); sky[j:j + n] = top[j] + b + G
    deep = float(sky.max()); out = {}
    for (g, at, _, _), (x0, y0) in zip(tiles, spots):
        for i, (cx, cy) in zip(g, at):
            q, k = where[i]; B, lo, hi = shape[q]; M = np.eye(4); M[:3, :3] = B; mid = (lo + hi) / 2; M[:3, 3] = np.array((x0 + cx - width / 2, y0 + cy, 0.)) - np.array((mid[0], mid[1], lo[2])) * IN; out[i] = M
    STATE.update(width=width, deep=deep, net=sum(a * b for _, _, a, b in tiles), biggest=sorted(((round(a, 1), round(b, 1), i[0]) for (_, i), (_, _, a, b) in zip(groups, tiles)), key=lambda q: -q[0] * q[1])[:12], left=left, laid=len(out)); return out
