"""Whole screws, nails and tacks for cab.py and backhead.py. They are placed in the section's file by the head, standing on what they hold; here each gets its shank.
whole(S, table, others): table is {name: (diameter, length under the head)}; the length may be a function of the placing. Sizes are assumed: ordinary wood screws and cap screws of these heads.
Then the line of each is followed through the metal and wood, and what is badly placed is printed, never hidden:
  holds nothing    its last quarter inch stands in no piece
  sticks out       its point comes out of the last piece into the open
Holes: fitup.py cuts them by the joint of a thread; for nails and tacks the script cuts them itself with letin.give."""
import collections, fnmatch, numpy as np
from kit import *; from riveting import Rays
def whole(S, table, others=()):
    X = Rays([p for p in S.p if p['name'] not in table] + list(others)); bad = collections.defaultdict(list); out = []; n = 0
    for p in S.p:
        if p['name'] not in table: out.append(p); continue
        d, L = table[p['name']]; V = p['V']; hd = M(m3.Mesh(np.asarray(V, np.float32), np.asarray(p['F'], np.uint32))); G = collections.defaultdict(list)
        for T in p['T'].astype(float):
            l = L(T) if callable(L) else L; G[l].append(T); o = T[:3, 3]; z = T[:3, 2] / np.linalg.norm(T[:3, 2]); u = T[:3, 0] * .013 + T[:3, 1] * .017; R = X.cross(o + u, -z, -.3, 14.); n += 1
            if not any(a < l - .02 and b > l - .25 for a, b, _ in R): bad['holds nothing', p['name']].append(o)
            elif not any(a < l - .02 and b > l - .03 for a, b, _ in R): bad['sticks out', p['name']].append(o)
        for l, Ts in G.items(): m = (hd + rev([(0, .02), (d / 2, .02), (d / 2, -l + .8 * d), (.12 * d, -l), (0, -l)], n=10)).to_mesh(); out.append(dict(p, V=np.array(m.vert_properties[:, :3], np.float32), F=np.array(m.tri_verts, np.int32), T=np.array(Ts, np.float32)))
    for k in table:
        if not any(p['name'] == k for p in S.p): print(f'  !! {S.name}: screws: nothing is named', k)
    S.p[:] = out; print(f'  -- {S.name}: {n} screws, nails and tacks drawn whole')
    for (w, k), l in sorted(bad.items(), key=lambda x: -len(x[1])): print(f'     {len(l):4d} {w} | {k}, first', np.round(l[0], 2).tolist())
