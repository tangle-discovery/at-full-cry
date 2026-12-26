#!/usr/bin/env python
"""What is drawn and is no part (finish.json).      python finish.py            how many, on what; exit 1 if a line takes nothing or a finish finds no host
    import finish; finish.of('rods/oil drop')        its line of finish.json, or None: the piece is a real one
    finish.load('firebox/ash')           its line among the load (fuel, ash, water, sand, oil), or None;   finish.part(name): neither finish nor load
    finish.lies('rods/oil drop', 'rods/main rod')    is the second a piece the first may lie on?
    finish.hosts(S)                                  {place of the finish in S: place of its host in S}, S = pick.Pieces()"""
import os, sys, json, fnmatch, collections, functools, numpy as np
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'finish.json'))); LOAD = R['load']; R = R['finish']
@functools.lru_cache(None)
def of(name): return next((q for q in R if fnmatch.fnmatchcase(name, q['take'])), None)
@functools.lru_cache(None)
def load(name): return next((q for q in LOAD if fnmatch.fnmatchcase(name, q['take'])), None)
def part(name): return not of(name) and not load(name)
@functools.lru_cache(None)
def lies(a, b): q = of(a); return bool(q) and not of(b) and any(fnmatch.fnmatchcase(b, t) for t in q['on'])
def hosts(S):
    "of the pieces it may lie on, moving with it and within 3 in of it, the nearest; of several within .01 in the one named first, then the largest"
    import manifold3d as m3; N = [f'{a}/{b}' for a, b in zip(S.sub, S.name)]; o = {}; size = np.prod(np.maximum(S.hi - S.lo, .05), axis=1); M = {}
    def solid(i):
        if i not in M: V, F = S.mesh(i); M[i] = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
        return M[i]
    for i, n in enumerate(N):
        q = of(n)
        if not q: continue
        for far in (.3, 3.):          # the second for a drop in the air
            c = [(round(solid(i).min_gap(solid(j), far) / .01), next(k for k, t in enumerate(q['on']) if fnmatch.fnmatchcase(N[j], t)), -size[j], int(j)) for j in np.flatnonzero((S.lo < S.hi[i] + far).all(1) & (S.hi > S.lo[i] - far).all(1)) if S.node[j] == S.node[i] and lies(n, N[j])]
            if c and min(c)[0] * .01 < far: o[i] = min(c)[3]; break
    return o
if __name__ == '__main__':
    import pick, kit; S = pick.Pieces(folder=kit.RAW if 'raw' in sys.argv else None); O = hosts(S); N = [f'{a}/{b}' for a, b in zip(S.sub, S.name)]; F = [i for i, n in enumerate(N) if of(n)]; c = collections.Counter((N[i], N[O[i]] if i in O else 'NO HOST') for i in F); [print(f'{v:4d}  {a}  on  {b}') for (a, b), v in sorted(c.items())]
    idle = [q['take'] for q in R + LOAD if not any(fnmatch.fnmatchcase(n, q['take']) for n in S.by)]; lost = [S.id[i] for i in F if i not in O]; print(f'{len(F)} of {len(N)} drawn pieces are finish and no parts; {sum(bool(load(n)) for n in N)} are load; without a host: {len(lost)} {lost[:5]}; lines that take nothing: {idle}'); sys.exit(1 if lost or idle else 0)
