"""Is a space shut? Finds slits narrower than its cubes; used by paths.py. Python: . ~/shop/env.sh; python leaktight.py = the planted faults alone.
A cube counts as shut only if it is metal all through. Points are set on every surface, closer than half a cube. A point is bare when, one thousandth of an inch off its surface, it stands in no other piece.
A bare point opens its cube, however narrow the slit. A cube without any surface is judged by its middle. What is let in spreads through the open cubes, face to face. A wall must be two cubes thick, or it lets through.
A slit is taken as shut only between two pieces that are a declared tight joint, and only up to .02 in: rivet, stay, thread, expanded, press, shrink, pipe joint and dowel from joints.json, and the pairs named in OWN below,
each with its reason. Every slit shut in this way is printed: the two pieces, the greatest width, the kind, the number of places."""
import os, sys, math, time, json, collections, fnmatch, numpy as np, numba as nb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import manifold3d as m3, kit
WIDE = .02; OFF = .001; KINDS = ('rivet', 'stay', 'thread', 'expanded', 'press', 'shrink', 'pipe joint', 'dowel')
# (piece, piece, kind, reason): tight joints whose pieces are drawn side by side and so are not in joints.json. Only joints that a shop made tight stand here. Pins, rods, clamps, hangers, lagging and anything that slides do not
_SHELL = 'boiler/*course*sheet|boiler/*butt strap|boiler/front ring|firebox/roof sheet|firebox/left side sheet|firebox/right side sheet|firebox/throat sheet|firebox/back head sheet|firebox/side seam * strap|firebox/front tube sheet|firebox/mud ring|boiler/steam dome'.split('|')
_FIRE = 'firebox/crown sheet|firebox/left inner side sheet|firebox/right inner side sheet|firebox/door sheet|firebox/inner throat sheet|firebox/combustion chamber sheet|firebox/back tube sheet|firebox/fire door ring|firebox/mud ring|firebox/back head sheet'.split('|')
_FRONT = 'smokebox/smokebox shell plate|smokebox/butt strap of the shell seam|smokebox/front ring|smokebox/middle ring|smokebox/smokebox liner plate|boiler/front ring'.split('|')
_GAS = 'smokebox/diaphragm plate*|smokebox/diaphragm ring angle|smokebox/diaphragm foot*angle|smokebox/diaphragm steam pipe collar plate|smokebox/table plate*|smokebox/apron lip*|smokebox/nozzle pan|smokebox/exhaust nozzle*|smokebox/netting frame*|smokebox/netting clamp bar*|smokebox/table side angle|smokebox/smokebox liner plate|smokebox/smokebox shell plate|smokebox/butt strap of the shell seam'.split('|')
OWN = [(a, b, 'rivet', why) for l, why in ((_SHELL, 'riveted seam of the shell, its edge calked'), (_FIRE, 'riveted seam of the firebox, its edge calked'), (_FRONT, 'riveted seam of the smokebox')) for i, a in enumerate(l) for b in l[i:]] + \
      [('*/*rivet', a, 'rivet', 'rivet driven hot in this sheet') for a in _SHELL+_FIRE+_FRONT] + \
      [(a, b, 'bolted sheets', 'plates bolted face to face, as smokebox plates are: tight against cinders and gas') for i, a in enumerate(_GAS) for b in _GAS[i:]] + [
 ('firebox/tube ferrule', 'firebox/fire tube', 'expanded', 'the tube is rolled out in its copper ferrule'), ('firebox/tube ferrule', 'firebox/back tube sheet', 'expanded', 'the same rolling sets the ferrule in the sheet'), ('firebox/flue ferrule', 'firebox/superheater flue', 'expanded', 'the flue is rolled out in its copper ferrule'), ('firebox/flue ferrule', 'firebox/back tube sheet', 'expanded', 'the same rolling sets the ferrule in the sheet'),
 ('boiler/dome cap', 'boiler/dome joint ring', 'ground joint', 'ring between ground faces, drawn down by its studs'), ('boiler/steam dome', 'boiler/dome joint ring', 'ground joint', 'the same ring'),
 ('boiler/dome cap', 'boiler/dome cap nut', 'thread', 'nut faced and drawn down on the cap'),
 ('boiler/throttle * seat ring', 'boiler/throttle valve*', 'ground seat', 'the discs are ground into their seats'), ('boiler/throttle * seat ring', 'boiler/throttle box', 'press', 'seat rings pressed into the box'),
 ('boiler/throttle stem*', 'boiler/throttle valve*', 'thread', 'stem shouldered and drawn up by its nut in the hub of the valve'),
 ('boiler/standpipe joint ring', 'boiler/throttle box', 'ground joint', 'ball ring between box and standpipe'), ('boiler/standpipe joint ring', 'boiler/standpipe and elbow', 'ground joint', 'the same ring'),
 ('boiler/dry pipe flange', 'boiler/dry pipe joint ring', 'ground joint', 'ring between ground faces, four bolts'), ('boiler/dry pipe flange', 'boiler/dry pipe, back length', 'expanded', 'pipe rolled into the flange'),
 ('boiler/dry pipe flange', 'boiler/dry pipe flange bolt*', 'thread', 'bolt drawn up on the flange'), ('boiler/dry pipe sleeve', 'boiler/dry pipe, * length', 'rivet', 'sleeve riveted and calked on both lengths'),
 ('boiler/dry pipe collar at the tube sheet', 'boiler/dry pipe, front length', 'rivet', 'collar riveted and calked on the pipe'), ('boiler/dry pipe collar at the tube sheet', 'firebox/front tube sheet', 'ground joint', 'collar drawn against the sheet'),
 ('firebox/dry pipe joint ring', 'boiler/dry pipe, front length', 'expanded', 'pipe rolled out in the ring'), ('firebox/dry pipe joint ring', 'firebox/front tube sheet', 'ground joint', 'ring between ground faces, drawn up with the header'),
 ('firebox/dry pipe joint ring', 'firebox/superheater header', 'ground joint', 'the same ring'), ('firebox/header finger plug', 'firebox/superheater header', 'thread', 'screwed plug with a faced collar'),
 ('firebox/element * pipe, row *', 'firebox/superheater header', 'ground joint', 'ball end ground into its seat and held up by the clamp'), ('firebox/element return bend*', 'firebox/element pipe', 'thread', 'pipe screwed into the socket of the bend'),
 ('firebox/element return bend*', 'firebox/element * pipe, row *', 'thread', 'pipe screwed into the socket of the bend'), ('firebox/element pipe', 'firebox/element * pipe, row *', 'thread', 'one pipe in truth, drawn in two lengths that meet in the socket of the bend'),
 ('smokebox/header joint ring', 'firebox/superheater header', 'ground joint', 'ball ring between header and steam pipe'), ('smokebox/header joint ring', 'smokebox/steam pipe*', 'ground joint', 'the same ring'),
 ('smokebox/steam pipe ball ring', 'smokebox/*steam pipe*', 'ground joint', 'ball ring of the steam pipe'), ('cylinders/copper gasket', 'smokebox/outside steam pipe foot flange', 'pipe joint', 'copper gasket under the foot of the steam pipe'),
 ('cylinders/copper gasket', 'cylinders/half-saddle cylinder casting', 'pipe joint', 'the same gasket'),
 ('smokebox/exhaust pipe joint ring', 'smokebox/exhaust pipe', 'ground joint', 'ring under the exhaust pipe'), ('smokebox/exhaust pipe joint ring', 'cylinders/half-saddle cylinder casting', 'ground joint', 'the same ring'),
 ('firebox/superheater flue', 'firebox/front tube sheet', 'expanded', 'flue rolled into the sheet'), ('firebox/superheater flue', 'firebox/back tube sheet', 'expanded', 'flue rolled into the sheet'),
 ('firebox/flexible stay cap*', 'firebox/flexible stay washer*', 'pipe joint', 'copper washer under the screwed cap'), ('firebox/flexible stay sleeve*', 'firebox/flexible stay washer*', 'pipe joint', 'the same washer'),
 ('firebox/expansion stay cap', 'firebox/expansion stay sleeve', 'thread', 'cap screwed down on the sleeve'), ('firebox/expansion stay sleeve', 'firebox/*sheet', 'thread', 'sleeve screwed into the roof'),
 ('boiler/washout sleeve body', '*/*sheet', 'thread', 'sleeve screwed into the sheet'), ('boiler/washout sleeve', 'boiler/washout sleeve body', 'thread', 'bush screwed into the sleeve'), ('boiler/washout sleeve', 'boiler/washout plug', 'thread', 'taper plug'),
 ('firebox/washout sleeve', 'firebox/washout seat bushing*', 'thread', 'bush screwed into the seat'), ('boiler/washout sleeve', 'firebox/washout seat bushing*', 'thread', 'bush screwed into the seat'), ('firebox/washout seat bushing*', 'firebox/*sheet', 'thread', 'seat screwed into the sheet'),
 ('boiler/belly washout pad', 'boiler/third course sheet', 'rivet', 'pad riveted and calked on the sheet'), ('boiler/whistle elbow stub', 'boiler/steam dome', 'thread', 'stub screwed into the dome'),
 ('boiler/whistle elbow stub', 'boiler/whistle stub joint', 'ground joint', 'joint of the whistle flange'), ('boiler/whistle stub joint', 'mountings/whistle flange', 'ground joint', 'the same joint'),
 ('cylinders/half-saddle cylinder casting', 'smokebox/smokebox shell plate', 'bolted sheets', 'saddle chipped to the shell and bolted'), ('cylinders/exhaust stand*', 'smokebox/exhaust pipe', 'thread', 'studs through the foot of the exhaust pipe'),
 ('cylinders/smokebox * bolt', 'smokebox/*', 'thread', 'body bolt driven through shell and liner'), ('cylinders/smokebox bolt', 'smokebox/*', 'thread', 'body bolt driven through shell and liner'), ('*/* bolt*', 'smokebox/smokebox shell plate', 'thread', 'bolt drawn up on the shell'),
 ('smokebox/smokebox front*', 'smokebox/front ring', 'bolted sheets', 'pressed front drawn on the ring by its rim bolts'), ('smokebox/smokebox front*', 'smokebox/smokebox shell plate', 'bolted sheets', 'the same joint')]
@nb.njit(cache=True)
def left(g, h, x, y):
    "is the edge crossed to the right of x? Always reckoned from its lower end, so that two triangles that share it give one answer"
    if (g[1] > y) == (h[1] > y): return False
    if h[1] < g[1] or (h[1] == g[1] and h[0] < g[0]): g, h = h, g
    return x < (h[0]-g[0])*(y-g[1])/(h[1]-g[1])+g[0]
@nb.njit(cache=True)
def near(p, a, b, c):
    "nearest point of a triangle"
    ab = b-a; ac = c-a; ap = p-a; d1 = ab@ap; d2 = ac@ap
    if d1 <= 0 and d2 <= 0: return a
    bp = p-b; d3 = ab@bp; d4 = ac@bp
    if d3 >= 0 and d4 <= d3: return b
    vc = d1*d4-d3*d2
    if vc <= 0 and d1 >= 0 and d3 <= 0: return a+ab*(d1/(d1-d3))
    cp = p-c; d5 = ab@cp; d6 = ac@cp
    if d6 >= 0 and d5 <= d6: return c
    vb = d5*d2-d1*d6
    if vb <= 0 and d2 >= 0 and d6 <= 0: return a+ac*(d2/(d2-d6))
    va = d3*d6-d5*d4
    if va <= 0 and d4-d3 >= 0 and d5-d6 >= 0: return b+(c-b)*((d4-d3)/((d4-d3)+(d5-d6)))
    q = va+vb+vc; return a+ab*(vb/q)+ac*(vc/q)
@nb.njit(cache=True)
def columns(T, lo, w, nx, ny, tol, count, first, L):
    "which triangles stand in which upright column; first call counts, second fills"
    for t in range(len(T)):
        q = T[t]; i0 = max(0, int((q[:, 0].min()-tol-lo[0])/w)); i1 = min(nx-1, int((q[:, 0].max()+tol-lo[0])/w)); j0 = max(0, int((q[:, 1].min()-tol-lo[1])/w)); j1 = min(ny-1, int((q[:, 1].max()+tol-lo[1])/w))
        if q[:, 0].max()+tol < lo[0] or q[:, 1].max()+tol < lo[1]: continue
        for i in range(i0, i1+1):
            for j in range(j0, j1+1):
                k = i*ny+j
                if len(L): L[first[k]+count[k]] = t
                count[k] += 1
@nb.njit(cache=True)
def judge(p, n, me, T, P, N, tight, lo, w, nx, ny, first, L):
    "0 covered, 1 bare, 2 a slit shut by a declared joint; and its width and the other piece"
    i = int((p[0]-lo[0])/w); j = int((p[1]-lo[1])/w)
    if i < 0 or j < 0 or i >= nx or j >= ny: return 1, 0., -1
    k = i*ny+j; ids = np.empty(96, np.int64); par = np.zeros(96, np.int64); m = 0; best = WIDE-OFF; who = -1; b0 = WIDE-OFF; w0 = -1
    for u in range(first[k], first[k+1]):
        t = L[u]; o = P[t]
        if o == me: continue
        a, b, c = T[t, 0], T[t, 1], T[t, 2]; zt = max(a[2], b[2], c[2])
        if zt < p[2]-WIDE: continue
        d = (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if d != 0:          # does the line straight up from p cross it? edges belong to one side only
            e = 0
            for (g, h) in ((a, b), (b, c), (c, a)):
                if left(g, h, p[0], p[1]): e ^= 1
            if e:
                s = ((p[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(p[1]-a[1]))/d; r = ((b[0]-a[0])*(p[1]-a[1])-(p[0]-a[0])*(b[1]-a[1]))/d
                if a[2]+s*(b[2]-a[2])+r*(c[2]-a[2]) > p[2]:
                    f = -1
                    for v in range(m):
                        if ids[v] == o: f = v; break
                    if f < 0 and m < 96: ids[m] = o; f = m; m += 1
                    if f >= 0: par[f] ^= 1
        if min(a[2], b[2], c[2]) < p[2]+WIDE and min(a[0], b[0], c[0]) < p[0]+WIDE and max(a[0], b[0], c[0]) > p[0]-WIDE and min(a[1], b[1], c[1]) < p[1]+WIDE and max(a[1], b[1], c[1]) > p[1]-WIDE:
            v3 = near(p, a, b, c)-p; r = math.sqrt(v3@v3)
            if r < 1e-9 or v3@n > .5*r:
                if tight[N[me], N[o]]:
                    if r < best: best = r; who = o
                elif r < b0: b0 = r; w0 = o
    for v in range(m):
        if par[v]: return 0, 0., ids[v]
    return (2, best+OFF, who) if who >= 0 else (1, b0+OFF if w0 >= 0 else 0., w0)          # a bare point beside an undeclared neighbour tells its name
@nb.njit(cache=True, parallel=True)
def sample(T, P, N, tight, lo, hi, h, w, nx, ny, first, L, start, flag, cube, width, other, wide1, other1, n3):
    "sets the points; first call (flag empty) counts them for each triangle into start, second judges them"
    s = h*.45; run = len(flag) > 0
    for t in nb.prange(len(T)):
        a, b, c = T[t, 0], T[t, 1], T[t, 2]; n = np.cross(b-a, c-a); l = math.sqrt(n@n)
        if l < 1e-12: continue
        n = n/l; k = 0
        if abs(n[1]) > abs(n[0]): k = 1
        if abs(n[2]) > abs(n[k]): k = 2
        x, y = (k+1) % 3, (k+2) % 3; g = (a+b+c)/3; m = 0; at = start[t] if run else 0; wide = 0.; who = -1; w1 = 0.; o1 = -1
        p = np.empty(3); D = (b[x]-a[x])*(c[y]-a[y])-(c[x]-a[x])*(b[y]-a[y])
        i0 = int(math.ceil(max(min(a[x], b[x], c[x]), lo[x])/s)); i1 = int(math.floor(min(max(a[x], b[x], c[x]), hi[x])/s)); j0 = int(math.ceil(max(min(a[y], b[y], c[y]), lo[y])/s)); j1 = int(math.floor(min(max(a[y], b[y], c[y]), hi[y])/s))
        E = np.empty(4, np.int64); E[0] = 0
        for q, (e, f) in enumerate(((a, b), (b, c), (c, a))): E[q+1] = E[q]+int(math.sqrt((f-e)@(f-e))/s)+1
        ni = max(0, i1-i0+1); nj = max(0, j1-j0+1)
        for z in range(ni*nj+E[3]+1):
            if z < ni*nj:
                p[x] = (i0+z//nj)*s; p[y] = (j0+z % nj)*s; u = ((p[x]-a[x])*(c[y]-a[y])-(c[x]-a[x])*(p[y]-a[y]))/D; v = ((b[x]-a[x])*(p[y]-a[y])-(p[x]-a[x])*(b[y]-a[y]))/D
                if u < 0 or v < 0 or u+v > 1: continue
                p[k] = a[k]+u*(b[k]-a[k])+v*(c[k]-a[k])
            elif z < ni*nj+E[3]:
                y3 = z-ni*nj; q = 0 if y3 < E[1] else 1 if y3 < E[2] else 2; e = T[t, q]; f = T[t, (q+1) % 3]; r = (y3-E[q]+.5)/(E[q+1]-E[q]); p[:] = e+(f-e)*r; d = g-p; p += d*min(.02, .0005/(math.sqrt(d@d)+1e-12))
            else: p[:] = g
            if (p < lo).any() or (p >= hi).any(): continue
            if run:
                p2 = p+n*OFF
                if (p2 < lo).any() or (p2 >= hi).any(): m += 1; continue          # the air before it lies outside the box: it opens no cube within
                r_, wi, o = judge(p2, n, P[t], T, P, N, tight, lo, w, nx, ny, first, L); flag[at+m] = r_+1; i = int((p2[0]-lo[0])/h); j = int((p2[1]-lo[1])/h); q = int((p2[2]-lo[2])/h)
                i = min(max(i, 0), n3[0]-1); j = min(max(j, 0), n3[1]-1); q = min(max(q, 0), n3[2]-1); cube[at+m] = (i*n3[1]+j)*n3[2]+q
                if r_ == 2 and wi > wide: wide = wi; who = o
                if r_ == 1 and o >= 0 and wi > w1: w1 = wi; o1 = o
            m += 1
        if run: width[t] = wide; other[t] = who; wide1[t] = w1; other1[t] = o1
        else: start[t] = m
@nb.njit(cache=True)
def middles(T, P, lo, h, G):
    "cubes whose middle lies in a piece, by parity along z, one piece after the other. The columns looked at reach one too far on every side: left() alone decides. Until 24 December 2026 rounding could drop a face that stood exactly on a line of middles, and that column took metal for air and air for metal"
    nx, ny, nz = G.shape; o = lo+h/2; t = 0
    while t < len(T):
        e = t
        while e < len(T) and P[e] == P[t]: e += 1
        q = T[t:e]; i0 = max(0, int(math.floor((q[:, :, 0].min()-o[0])/h))); i1 = min(nx-1, int(math.ceil((q[:, :, 0].max()-o[0])/h))); j0 = max(0, int(math.floor((q[:, :, 1].min()-o[1])/h))); j1 = min(ny-1, int(math.ceil((q[:, :, 1].max()-o[1])/h)))
        k0 = max(0, int(math.ceil((q[:, :, 2].min()-o[2])/h))); k1 = min(nz-1, int(math.floor((q[:, :, 2].max()-o[2])/h)))
        if i1 >= i0 and j1 >= j0 and k1 >= k0:
            B = np.zeros((i1-i0+1, j1-j0+1, k1-k0+2), np.uint8)
            for r in range(t, e):
                a, b, c = T[r, 0], T[r, 1], T[r, 2]; d = (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
                if d == 0: continue
                for i in range(max(i0, int(math.floor((min(a[0], b[0], c[0])-o[0])/h))), min(i1, int(math.ceil((max(a[0], b[0], c[0])-o[0])/h)))+1):
                    x = o[0]+i*h
                    for j in range(max(j0, int(math.floor((min(a[1], b[1], c[1])-o[1])/h))), min(j1, int(math.ceil((max(a[1], b[1], c[1])-o[1])/h)))+1):
                        y = o[1]+j*h; s = 0
                        for (g, f) in ((a, b), (b, c), (c, a)):
                            if left(g, f, x, y): s ^= 1
                        if s:
                            u = ((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/d; v = ((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/d; z = a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]); k = max(0, int(math.ceil((z-o[2])/h))-k0)
                            if k <= k1-k0+1: B[i-i0, j-j0, k] ^= 1
            for i in range(i1-i0+1):
                for j in range(j1-j0+1):
                    s = 0
                    for k in range(k1-k0+1):
                        s ^= B[i, j, k]
                        if s: G[i0+i, j0+j, k0+k] = 1
        t = e
@nb.njit(cache=True)
def write(G, flag, cube):
    g = G.ravel()
    for i in range(len(flag)):
        if flag[i] == 1 or flag[i] == 3: g[cube[i]] = 1
    for i in range(len(flag)):
        if flag[i] == 2: g[cube[i]] = 0
@nb.njit(cache=True)
def spread(G, s, mark, back):
    "fill from cube s. back, when it is as large as G, remembers from which side each cube was reached, so that the shortest way can be told"
    nx, ny, nz = G.shape; g = G.ravel(); keep = len(back) > 0; D = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)); a = np.empty(1 << 16, np.int64); b = np.empty(1 << 16, np.int64); a[0] = s; n = 1; tot = 0; g[s] = mark
    if keep: back[s] = 9
    while n:
        m = 0
        for q in range(n):
            w = a[q]; tot += 1; k = w % nz; r = w//nz; j = r % ny; i = r//ny
            for d in range(6):
                x, y, z = i+D[d][0], j+D[d][1], k+D[d][2]
                if 0 <= x < nx and 0 <= y < ny and 0 <= z < nz:
                    c = (x*ny+y)*nz+z
                    if g[c] == 0:
                        g[c] = mark
                        if keep: back[c] = d
                        if m == len(b): b2 = np.empty(2*len(b), np.int64); b2[:m] = b; b = b2
                        b[m] = c; m += 1
        a, b = b, a; n = m
    return tot
_J = None
def joint(na, nb_):
    "kind of the declared tight joint of two kinds of piece, or None"
    global _J
    if _J is None: import fitup; _J = fitup.Rules()
    for a, b, k, why in OWN:
        if (fnmatch.fnmatchcase(na, a) and fnmatch.fnmatchcase(nb_, b)) or (fnmatch.fnmatchcase(nb_, a) and fnmatch.fnmatchcase(na, b)): return k
    k = [_J.R[n]['kind'] for n, _ in _J.of(na, nb_)]; return next((q for q in k if q in KINDS), None)
class Tight:
    "pieces: list of (name, corners, faces turned right side out)"
    def __init__(s, pieces, lo, hi, h, way=False, rule=joint, measure=False):
        t0 = time.time(); s.h = h; lo, hi = np.array(lo, float), np.array(hi, float); s.n = np.ceil((hi-lo)/h).astype(np.int64); hi = lo+s.n*h; s.lo, s.hi = lo, hi; s.names = [p[0] for p in pieces]; kinds = {}; nk = np.array([kinds.setdefault(p[0].split('#')[0], len(kinds)) for p in pieces]); s.kinds = list(kinds)
        box = np.array([np.r_[p[1].min(0), p[1].max(0)] for p in pieces]); T = np.concatenate([p[1][p[2]] for p in pieces]).astype(np.float64); P = np.concatenate([np.full(len(p[2]), i) for i, p in enumerate(pieces)])
        tight = np.zeros((len(kinds),)*2, np.uint8); seen = set(); K = {}; order = np.argsort(box[:, 0])
        for x, i in enumerate(order):          # only kinds whose pieces come near each other are looked up
            m = order[x+1:]; m = m[:np.searchsorted(box[m, 0], box[i, 3]+.05)]
            for j in m[((box[m, :3] < box[i, 3:]+.05) & (box[m, 3:] > box[i, :3]-.05)).all(1)]: seen.add((min(nk[i], nk[j]), max(nk[i], nk[j])))
        for i, j in seen:
            k = rule(s.kinds[i], s.kinds[j])
            if k: K[i, j] = k; tight[i, j] = tight[j, i] = 1
        w = max(.25, h); nx, ny = int((hi[0]-lo[0])/w)+1, int((hi[1]-lo[1])/w)+1; c = np.zeros(nx*ny, np.int64); none = np.empty(0, np.int64); columns(T, lo, w, nx, ny, WIDE+.002, c, none, none); first = np.r_[0, np.cumsum(c)]; L = np.empty(first[-1], np.int64); c[:] = 0; columns(T, lo, w, nx, ny, WIDE+.002, c, first, L)
        a = (T, P, nk, tight, lo, hi, h, w, nx, ny, first, L); start = np.zeros(len(T), np.int64); sample(*a, start, np.empty(0, np.uint8), none, np.empty(0), none, np.empty(0), none, s.n); tot = int(start.sum()); start = np.r_[0, np.cumsum(start)[:-1]]
        flag = np.zeros(tot, np.uint8); cube = np.empty(tot, np.int64); width = np.zeros(len(T)); other = np.full(len(T), -1, np.int64); wide1, other1 = width.copy(), other.copy(); sample(*a, start, flag, cube, width, other, wide1, other1, s.n)
        s.G = np.zeros(tuple(s.n), np.uint8); middles(T, P, lo, h, s.G); s.C = np.packbits(s.G, axis=2) if measure else None; write(s.G, flag, cube); s.shut = {}; s.slits = {}
        for t in np.where(other1 >= 0)[0]: i, j = P[t], other1[t]; k = tuple(sorted((s.kinds[nk[i]], s.kinds[nk[j]]))); e = s.slits.setdefault(k, [0., set()]); e[0] = max(e[0], wide1[t]); e[1].add((min(i, j), max(i, j)))
        for t in np.where(other >= 0)[0]:
            i, j = sorted((P[t], other[t])); k = (s.kinds[nk[i]], s.kinds[nk[j]]); k = tuple(sorted(k)); e = s.shut.setdefault(k, [0., K[min(nk[i], nk[j]), max(nk[i], nk[j])], set()]); e[0] = max(e[0], width[t]); e[2].add((i, j))
        s.back = np.empty(0, np.uint8); s.keep = way; print(f'   {len(pieces)} pieces, {len(T)} faces, {tot} points; {s.n[0]} x {s.n[1]} x {s.n[2]} cubes of {h} in; {time.time()-t0:.0f} s', flush=True)
    def at(s, p): q = np.clip(((np.array(p, float)-s.lo)/s.h).astype(np.int64), 0, s.n-1); return int((q[0]*s.n[1]+q[1])*s.n[2]+q[2])
    def let(s, p, mark):
        c = s.at(p); v = s.G.ravel()[c]
        if v: return 0 if v == 1 else -int(v)
        s.back = np.zeros(s.G.size, np.uint8) if s.keep else s.back; return spread(s.G, c, mark, s.back)
    def is_(s, p, mark): return bool(s.G.ravel()[s.at(p)] == mark)
    def edge(s, mark, faces='xXyYzZ'): return [f for f, q in zip('xXyYzZ', (s.G[0], s.G[-1], s.G[:, 0], s.G[:, -1], s.G[:, :, 0], s.G[:, :, -1])) if f in faces and (q == mark).any()]
    def way(s, p):
        "how the last filling came to p, first point first"
        D = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)); c = s.at(p); o = []
        while len(o) < 200000:
            q = np.array([c//(s.n[1]*s.n[2]), c//s.n[2] % s.n[1], c % s.n[2]]); o.append(tuple(np.round(s.lo+(q+.5)*s.h, 2).tolist())); d = s.back[c]
            if d == 9: break
            c -= int((D[d][0]*s.n[1]+D[d][1])*s.n[2]+D[d][2])
        return o[::-1]
    def open_slits(s, near=()):
        'slits up to .02 in that stay open because no tight joint is declared'
        for (a, b), (w, n) in sorted(s.slits.items(), key=lambda q: -len(q[1][1])): print(f'   open slit: {a} | {b}: {w:.3f} in, {len(n)} places')
    def volume(s, mark, top):
        "cu in of the space filled with mark, below z = top, and where its middle is along x; counted by cubes whose middle stands in no piece. The topmost layer counts by its part below top"
        k = min(s.n[2], int(math.ceil((top-s.lo[2])/s.h))); w = np.ones(k); w[-1] = (top-s.lo[2])/s.h-(k-1); v = np.zeros(s.n[0])
        for i in range(s.n[0]): v[i] = (((s.G[i, :, :k] == mark) & (np.unpackbits(s.C[i], axis=1, count=int(s.n[2]))[:, :k] == 0))*w).sum()
        x = s.lo[0]+(np.arange(s.n[0])+.5)*s.h; return float(v.sum()*s.h**3), float((v*x).sum()/max(v.sum(), 1e-9))
    def told(s):
        for (a, b), (w, k, n) in sorted(s.shut.items(), key=lambda q: -q[1][0]): print(f'   shut: {a} | {b}: {w:.3f} in, {k}, {len(n)} places')
        return len(s.shut)
def raw(m): g = m.to_mesh(); return np.array(g.vert_properties[:, :3], float), np.array(g.tri_verts, np.int64)
def planted(h=.1):
    "a tank in two halves with a flat joint, and a known fault each time. True when every one is found and the sound ones hold"
    B = kit.box; bad = 0; R = lambda a, b: 'rivet' if 'lap' in a and 'lap' in b else None
    half = lambda z: B(6, 5, 3, 0).translate((0, 0, z))-B(5.4, 4.4, 2.4, 0).translate((0, 0, z+(.31 if z < 0 else -.31)))
    for t, gap, name, hole, leaks in (('sound, no gap', 0, 'part', 0, False), ('slit of .03 in between pieces that are no joint', .03, 'part', 0, True), ('slit of .005 in between pieces that are no joint', .005, 'part', 0, True), ('slit of .015 in, declared riveted lap', .015, 'lap', 0, False), ('slit of .03 in, declared riveted lap: too wide', .03, 'lap', 0, True), ('hole of .1 in through a sheet', 0, 'part', .1, True)):
        lo = half(-1.5); hi = half(1.5+gap)-(kit.cyl(hole, 4).translate((1.03, .77, 3)) if hole else m3.Manifold()); q = Tight([(f't/{name} 1#0', *raw(lo)), (f't/{name} 2#0', *raw(hi))], (-4, -3.5, -4), (4, 3.5, 4), h, rule=R); q.let((0, 0, 0), 2); got = bool(q.edge(2)); ok = got == leaks; bad += not ok; print(('  yes  ' if ok else '  NO   ')+f'planted: {t}: '+('leaks' if got else 'holds'))
    # a turned solid, full of narrow triangles: no cube within it may count as open
    m = kit.rev([(0, 0), (4, 0), (4.3, .5), (3, 2), (0, 2.4)], n=40)+B(6.6, .45, 1.3, .05).translate((0, 0, -.4)); q = Tight([('t/disc#0', *raw(m))], (-5, -5, -2), (5, 5, 4), h); G = q.G; a = 0
    for i, j, k in np.argwhere(G == 0): 
        if abs(j*h-5) < .3 and abs(i*h-5) < 2.7 and .3 < k*h-2 < 1.6: a += 1
    bad += a > 0; print(('  yes  ' if not a else '  NO   ')+f'a solid disc is solid all through: {a} open cubes in it')
    # blocks whose faces and chamfers stand exactly on the lines of cube middles, at forty places: metal where there is metal, air where there is air
    a = n = 0; b = B(1.4, .5, 1.3, .05); z = np.array(b.bounding_box()).reshape(2, 3); lo = np.array((-50., -9., 160.))
    for u in range(20, 220):          # the chamfer of the end stands on line u of the middles
        at = lo+((u+.5)*.1-.65, 1.05-.25+.05*(u % 3), 3.05); V, F = raw(b.translate(tuple(at))); G = np.zeros((240, 20, 60), np.uint8); middles(V[F], np.zeros(len(F), np.int64), lo, .1, G)
        M = lo+(np.argwhere(np.ones((24, 20, 60)))+(u-18, 0, 0)+.5)*.1-at; g = G[u-18:u+6].ravel(); M = M[:len(g)]; inn = ((M > z[0]+(.049, .06, .06)) & (M < z[1]-(.049, .06, .06))).all(1); out = ((M < z[0]-.001) | (M > z[1]+.001)).any(1); a += int((g[inn] == 0).sum()+(g[out] == 1).sum()); n += int(inn.sum())
    bad += a > 0 or n == 0; print(('  yes  ' if not a and n else '  NO   ')+f'planted: faces exactly on the lines of cube middles: {a} cubes wrong, {n} looked at in the metal')
    return not bad
if __name__ == '__main__': sys.exit(not all([planted(.1), planted(.07)]))
