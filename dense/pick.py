#!/usr/bin/env python
"""One address for every piece of the machine, used by the joints, the order, the tests and the page.
    python pick.py 'rods/main rod*' 'drivers/tyre* x>50'      lists what a selector takes
A piece is  sub/name#k  : k counts the pieces of that name in that file, from 0, in the order the script made them (K in the file, when drilling has parted them into several solids).
A selector is  sub/name  with * and ?, then an optional  #k  or  #a-b , then optional windows on the middle of the piece in inches:  x>50  x<90  y<0  z>40 , and  node=mainrod_R .
A selector that takes nothing is an error: names change when a shape is redrawn, and the order must then be mended in the same commit."""
import sys, re, fnmatch, collections, numpy as np, kit
class Pieces:
    def __init__(s, subs=None, folder=None):
        s.id, s.sub, s.name, s.node, s.mat, s.src, lo, hi, s.T = [], [], [], [], [], [], [], [], []; s.P = kit.load_all(subs, folder); c = collections.Counter()
        for k, p in enumerate(s.P):
            V = p['V'].astype(float)
            for i, T in enumerate(p['T'].astype(float)):
                q = f"{p['sub']}/{p['name']}"; s.id.append(f"{q}#{p['K'][i] if 'K' in p else c[q]}"); c[q] += 1; W = V @ T[:3, :3].T + T[:3, 3]; lo.append(W.min(0)); hi.append(W.max(0)); s.sub.append(p['sub']); s.name.append(p['name']); s.node.append(p['node'] or ''); s.mat.append(p['mat']); s.src.append((k, i)); s.T.append(T)
        s.lo, s.hi = np.array(lo), np.array(hi); s.mid = (s.lo + s.hi) / 2; s.ix = {q: i for i, q in enumerate(s.id)}; s.by = collections.defaultdict(list); [s.by[f'{a}/{b}'].append(i) for i, (a, b) in enumerate(zip(s.sub, s.name))]; [L.sort(key=lambda i: int(s.id[i].rsplit('#', 1)[1])) for L in s.by.values()]; s.memo = {}
    def mesh(s, i): "corners in the engine frame, and faces turned right side out"; k, _ = s.src[i]; T = s.T[i]; F = s.P[k]['F']; return s.P[k]['V'] @ T[:3, :3].T + T[:3, 3], F[:, ::-1] if np.linalg.det(T[:3, :3]) < 0 else F
    def take(s, sel):
        if sel in s.memo: return s.memo[sel]
        m = re.match(r'^(.*?)(?:#(\d+)(?:-(\d+))?)?((?:\s+(?:[xyz][<>]-?[\d.]+|node=\S+))*)$', sel); q, a, b, w = m.groups(); keys = [q] if q in s.by else [k for k in s.by if fnmatch.fnmatchcase(k, q.replace('[', '[[]'))]; o = []
        for k in keys: L = s.by[k]; o += L if a is None else L[int(a):int(b or a) + 1]
        for t in w.split():
            if t.startswith('node='): o = [i for i in o if fnmatch.fnmatchcase(s.node[i], t[5:])]
            else: x, v = 'xyz'.index(t[0]), float(t[2:]); o = [i for i in o if (s.mid[i, x] > v) == (t[1] == '>')]
        s.memo[sel] = o; return o
if __name__ == '__main__':
    S = Pieces()
    for a in sys.argv[1:]:
        o = S.take(a); print(f'{a}: {len(o)} pieces')
        for i in o[:40]: print('  ', S.id[i], S.node[i], np.round(S.mid[i], 1).tolist())
