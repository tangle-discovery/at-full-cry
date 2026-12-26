#!/usr/bin/env python
"""Can the engine be put together in the order of dense/order/*.json, and taken apart by the same file read backwards?
    . ~/shop/env.sh; cd ~/machine/dense
    python order/prove.py --only frame              the steps of order/frame.json (or a step id, or a glob: 'fg_*'); everything that came earlier stands in the way
    python order/prove.py                           all of it: writes order/proof.json and order/PROOF.md; exit status 0 only if nothing is blocked and nothing is missing
    python order/selftest.py                        planted faults that must be caught, and good orders that must pass

THE TEST. A body is one piece, or a finished bench as one rigid body. It goes in along `way`; that is the same as coming out along -way, and that is what is computed.
Rays run along the way, h apart. On every ray, how near does the body begin and how far does each piece already there reach? If on a patch of rays w wide a piece reaches
farther than the body begins by more than eps, it stands in the way. The whole straight path from outside the engine is decided at once; nothing is stepped.
For a way of several legs all but the first are finite: there each ray keeps every stretch of metal of both bodies, and the body's stretches are drawn out by the length of the leg.
Without `way`, or if the declared one fails, straight ways are tried: the axes of the engine, then the body's own axes and flat faces. A failed declaration is reported even if another way is free.

TOLERANCES, and why (inches)
  h   .010  rays. The bolts are 1/2 to 1 1/2 in, their holes 1/32 to 1/16 larger, the thinnest sheets .03. For a pair with a thinner piece h is a third of that thickness, down to .002.
  w   2 h   = .020: two neighbouring rays both ways. Any overlap .028 wide is seen at any slant, .020 wide along the grid; under .010 none is. Circles are polygons of 10 to 160 sides:
            a 1 in shank drawn with 10 sides misses its circle by .024, and two such polygons turned against each other meet by about as much though the true cylinders clear.
  eps .020  along the way. A jacket of 40 in radius drawn with 160 sides leaves its circle by .008; two such sheets in contact cross by twice that.
  No joint is forgiven anything: fitup.py bores a declared thread or press fit to the outside of the piece that goes in, so a screw is judged as if it slid.
  graze .012  two solids meet when what they share is thicker than this in the mean (twice its volume over its skin); used for the exact cuts, backwards and for pieces that turn.
            It is the limit of joints.json for two faces bearing on each other.
            The solids have the last word both ways. Whatever the rays stop is slid out again as solids, looked at every .02 in of the way: the block stands if they meet by this measure, or by
            half the thickness of the thinner piece where that is less. If they share only a film the body passes, and such bodies are counted. What they share is measured whole and in parts down to 1/4 in, and the thickest part
            counts, so that a real overlap at one place is not thinned out by a film beside it; less than .0001 cu in is nothing.
            A wedge can be thicker at its edge than in the mean. The thickest place (the widest ball that goes into it) of every body that passed as a film is measured too; those over .012 pass, but are listed by name, and there is no yes until each has a reason in its step: `thick`, good up to the thickness it names. (Rays measure along the way: along a wall that is
            nearly parallel to it a film .002 thick is deep.) Whatever the rays let pass is slid out as a solid as well; if it meets something it is blocked.
  A piece whose step says `screw` must also turn: its solid, turned about its axis by 12 angles, may meet nothing. In its place, not on the way there. If it has no axis of its own that is listed as not judged.
  touch .030  a piece touches what is within this of it: two shanks and holes drawn with 10 sides stand .024 apart where the true ones meet.
  tool  see TOOLS below, taken from Machinery's Handbook, 6th ed. 1924, pp. 412, 832 and 848, https://archive.org/details/machineryshandbo00indu ; what is assumed there says so.
What the test cannot judge is listed by name with the reason, and is never counted as passed. The word on the step frees only what it is true of:
  hot rivet   nothing: a rivet is judged by its shape before one head was made, see ENDS MADE IN PLACE. Only one from which no such shape can be made is listed, with the reason
  bent        a piece that has a free way in as drawn is judged and passes; the rest is listed. A bench never bends: it is judged
  poured, laid   the pieces of the step, not a bench
  a split pin is judged by its shape before the legs were spread, see SPLIT PINS. One from which no such shape can be made is listed if nothing but the pieces it goes through stops it, else it is blocked."""
import sys, os, re, json, time, math, fnmatch, argparse, collections, multiprocessing as mp, numpy as np, numba as nb
HERE = os.path.dirname(os.path.abspath(__file__)); DENSE = os.path.dirname(HERE); sys.path[:0] = [DENSE, HERE]
import join as jn
from numba.core import caching as _nc
def _save(self, sig, data, _f=_nc.Cache._save_overload if hasattr(_nc.Cache, '_save_overload') else None):          # two runs that compile the same new file at once may trip over each other's cache; the cache is only for speed
    try: _f(self, sig, data)
    except KeyError: pass
if hasattr(_nc.Cache, '_save_overload'): _nc.Cache._save_overload = _save
H, K, EPS, HMIN, CELL = .010, 2, .020, .002, 16; GRAZE = .012
AXES = [(0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0)]                          # ways OUT
# ------------------------------------------------------------------ the pictures
@nb.njit(cache=True)
def band(ax, ay, bx, by, dx, dy, u, v):
    "how far a triangle reaches in x between the lines y=u and y=v"
    l_ = 1e300; h_ = -1e300
    for e in range(3):
        if e == 0: px, py, qx, qy = ax, ay, bx, by
        elif e == 1: px, py, qx, qy = bx, by, dx, dy
        else: px, py, qx, qy = dx, dy, ax, ay
        if py > qy: px, py, qx, qy = qx, qy, px, py
        if qy < u or py > v: continue
        a = px if py >= u else px + (u - py) / (qy - py) * (qx - px); b = qx if qy <= v else px + (v - py) / (qy - py) * (qx - px); l_ = min(l_, a, b); h_ = max(h_, a, b)
    return l_, h_
@nb.njit(cache=True)
def coarse(V, F, x0, y0, c, nx, ny, lo, hi, zcut, up):
    """lowest and highest metal a cell could hold, never too tight. Triangles that cannot matter are left out: up: all below zcut; else all above zcut. Gives those kept"""
    keep = np.empty(len(F), np.int64); m = 0
    for t in range(len(F)):
        a, b, d = F[t, 0], F[t, 1], F[t, 2]; ax, ay, az = V[a, 0], V[a, 1], V[a, 2]; bx, by, bz = V[b, 0], V[b, 1], V[b, 2]; dx, dy, dz = V[d, 0], V[d, 1], V[d, 2]; zl = min(az, bz, dz); zh = max(az, bz, dz)
        if (up and zh < zcut) or (not up and zl > zcut): continue
        i0 = int(np.floor((min(ax, bx, dx) - x0) / c - 1e-6)); i1 = int(np.floor((max(ax, bx, dx) - x0) / c + 1e-6)); j0 = int(np.floor((min(ay, by, dy) - y0) / c - 1e-6)); j1 = int(np.floor((max(ay, by, dy) - y0) / c + 1e-6))
        if i1 < 0 or j1 < 0 or i0 >= nx or j0 >= ny: continue
        i0 = max(i0, 0); j0 = max(j0, 0); i1 = min(i1, nx - 1); j1 = min(j1, ny - 1); keep[m] = t; m += 1
        if i0 == i1 and j0 == j1:
            if zl < lo[j0, i0]: lo[j0, i0] = zl
            if zh > hi[j0, i0]: hi[j0, i0] = zh
            continue
        A = (bx - ax) * (dy - ay) - (by - ay) * (dx - ax); s = 1. if A > 0 else -1.; flat = abs(A) > 1e-9; gx = gy = 0.
        if flat: gx = ((bz - az) * (dy - ay) - (dz - az) * (by - ay)) / A; gy = ((dz - az) * (bx - ax) - (bz - az) * (dx - ax)) / A
        for j in range(j0, j1 + 1):
            cy = y0 + (j + .5) * c; l_, h_ = band(ax, ay, bx, by, dx, dy, y0 + j * c - 1e-6, y0 + (j + 1) * c + 1e-6)
            if h_ < l_: continue
            for i in range(max(i0, int(np.floor((l_ - x0) / c - 1e-6))), min(i1, int(np.floor((h_ - x0) / c + 1e-6))) + 1):
                cx = x0 + (i + .5) * c; r = c * .5000001
                if flat:                                                      # the cell lies wholly outside one side of the triangle
                    e = s * ((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) + r * (abs(bx - ax) + abs(by - ay))
                    if e < 0: continue
                    e = s * ((dx - bx) * (cy - by) - (dy - by) * (cx - bx)) + r * (abs(dx - bx) + abs(dy - by))
                    if e < 0: continue
                    e = s * ((ax - dx) * (cy - dy) - (ay - dy) * (cx - dx)) + r * (abs(ax - dx) + abs(ay - dy))
                    if e < 0: continue
                    z = az + gx * (cx - ax) + gy * (cy - ay); q = r * (abs(gx) + abs(gy)) + 1e-6; l_ = max(zl, z - q); h_ = min(zh, z + q)
                else: l_ = zl; h_ = zh
                if l_ < lo[j, i]: lo[j, i] = l_
                if h_ > hi[j, i]: hi[j, i] = h_
    return keep[:m]
@nb.njit(cache=True)
def fine(V, F, keep, x0, y0, h, nx, r0, r1, S, ix, c0, c1, zn, zf, cnt, Z):
    """every ray of the chosen cells against every triangle. Half-open along both ways and each edge taken in one direction, so a closed solid is struck an even number of times.
    Z is None: nearest and farthest only. Else every crossing is kept"""
    m = CELL; deep = Z.shape[3]; full = False
    for u in range(len(keep)):
        t = keep[u]; P0 = (V[F[t, 0], 1] - y0) / h; P1 = (V[F[t, 1], 1] - y0) / h; P2 = (V[F[t, 2], 1] - y0) / h; X0 = (V[F[t, 0], 0] - x0) / h; X1 = (V[F[t, 1], 0] - x0) / h; X2 = (V[F[t, 2], 0] - x0) / h
        A = (X1 - X0) * (P2 - P0) - (P1 - P0) * (X2 - X0)
        if A == 0: continue
        z0 = V[F[t, 0], 2]; z1 = V[F[t, 1], 2]; z2 = V[F[t, 2], 2]; gx = ((z1 - z0) * (P2 - P0) - (z2 - z0) * (P1 - P0)) / A; gy = ((z2 - z0) * (X1 - X0) - (z1 - z0) * (X2 - X0)) / A; zl = min(z0, z1, z2); zh = max(z0, z1, z2)
        for cj in range(max(r0, int(np.floor((min(P0, P1, P2) - S) / m))), min(r1, int(np.floor(max(P0, P1, P2) / m))) + 1):
            l_, h_ = band(X0, P0, X1, P1, X2, P2, cj * m - 1e-6, cj * m + S - 1 + 1e-6)
            if h_ < l_: continue
            d0 = max(0, int(np.floor((l_ - S) / m))); d1 = min(nx - 1, int(np.floor(h_ / m))); some = False
            for ci in range(d0, d1 + 1):
                if c0 <= ix[cj, ci] < c1: some = True; break
            if not some: continue
            for y in range(max(cj * m, int(np.ceil(min(P0, P1, P2)))), min(cj * m + S - 1, int(np.floor(max(P0, P1, P2)))) + 1):
                xl = 1e300; xr = -1e300
                for e in range(3):
                    p, q = (0, 1) if e == 0 else (1, 2) if e == 1 else (2, 0); a, b = F[t, p], F[t, q]
                    if a > b: a, b = b, a
                    ya = (V[a, 1] - y0) / h; yb = (V[b, 1] - y0) / h
                    if (ya <= y) == (yb <= y): continue
                    xa = (V[a, 0] - x0) / h; x = xa + (y - ya) / (yb - ya) * ((V[b, 0] - x0) / h - xa); xl = min(xl, x); xr = max(xr, x)
                if xr < xl: continue
                i0 = int(np.floor(xl)) + 1; i1 = int(np.floor(xr)); yy = y - cj * m
                for ci in range(d0, d1 + 1):
                    n = ix[cj, ci]
                    if n < c0 or n >= c1: continue
                    n -= c0
                    for x in range(max(i0, ci * m), min(i1, ci * m + S - 1) + 1):
                        z = min(max(z0 + gx * (x - X0) + gy * (y - P0), zl), zh); xx = x - ci * m
                        if deep == 0:
                            if z < zn[n, yy, xx]: zn[n, yy, xx] = z
                            if z > zf[n, yy, xx]: zf[n, yy, xx] = z
                        else:
                            q_ = cnt[n, yy, xx]
                            if q_ < deep: Z[n, yy, xx, q_] = z; cnt[n, yy, xx] = q_ + 1
                            else: full = True
    return full
@nb.njit(cache=True)
def patch(hit, S, k):
    "is there a k by k block of struck rays?"
    run = np.zeros(S, np.int64)                                               # rays struck without a break up the column
    for y in range(S):
        w = 0
        for x in range(S):
            run[x] = run[x] + 1 if hit[y, x] else 0
            w = w + 1 if run[x] >= k else 0
            if w >= k: return True
    return False
@nb.njit(cache=True)
def pair(Vi, Fi, bi, Vj, Fj, bj, L, h, k, eps):
    """Body i travels L along +z (L < 0: without end). Does piece j stand in its way? 0 no, 1 yes. b: box of each, 6 numbers, in the same frame"""
    x0 = max(bi[0], bj[0]); x1 = min(bi[3], bj[3]); y0 = max(bi[1], bj[1]); y1 = min(bi[4], bj[4])
    if x1 - x0 < (k - 1) * h or y1 - y0 < (k - 1) * h or bj[5] <= bi[2] + eps or (L >= 0 and bj[2] >= bi[5] + L - eps): return 0
    x0 += .3171 * h; y0 += .4537 * h; S = CELL + k - 1; c = CELL * h; nx = int((x1 - x0) / c) + 1; ny = int((y1 - y0) / c) + 1
    li = np.full((ny, nx), np.inf); hi = np.full((ny, nx), -np.inf); lj = np.full((ny, nx), np.inf); hj = np.full((ny, nx), -np.inf); far = L < 0
    # triangles outside the window by less than a tile's margin belong to the last cells: the window is widened by nothing because no ray beyond it can strike both
    ki = coarse(Vi, Fi, x0, y0, c, nx, ny, li, hi, bj[5] - eps if far else np.inf, False)
    if len(ki) == 0: return 0
    kj = coarse(Vj, Fj, x0, y0, c, nx, ny, lj, hj, bi[2] + eps if far else -np.inf, True)
    if len(kj) == 0: return 0
    need = np.zeros((ny, nx), np.bool_)
    for a in range(ny):
        for b in range(nx):                                                   # a cell and its three neighbours up and right share the margin of the tile
            l_ = np.inf; h_ = -np.inf; m_ = np.inf; q_ = -np.inf
            for d in range(2):
                for e in range(2):
                    if a + d < ny and b + e < nx: l_ = min(l_, li[a + d, b + e]); q_ = max(q_, hi[a + d, b + e]); h_ = max(h_, hj[a + d, b + e]); m_ = min(m_, lj[a + d, b + e])
            need[a, b] = h_ > l_ + eps if far else (h_ > l_ + eps and q_ + L > m_ + eps)
    n = 0; ix = np.full((ny, nx), -1, np.int64); row = np.empty(ny * nx, np.int64)
    for a in range(ny):
        for b in range(nx):
            if need[a, b]: ix[a, b] = n; row[n] = a; n += 1
    if n == 0: return 0
    step = 8; non = np.empty((0, 0, 0)); nc = np.empty((0, 0, 0), np.int64); hit = np.zeros((S, S), np.bool_); c1 = 0
    while c1 < n:                                                              # few cells first: most pieces that are stopped are stopped at once
        c0 = c1; step = min(step * 3, 192 if far else 48)
        c1 = min(n, c0 + step); q = c1 - c0; r0 = row[c0]; r1 = row[c1 - 1]
        if far:
            ni = np.full((q, S, S), np.inf); fi = np.full((q, S, S), -np.inf); nj = np.full((q, S, S), np.inf); fj = np.full((q, S, S), -np.inf); ze = np.empty((q, S, S, 0))
            fine(Vi, Fi, ki, x0, y0, h, nx, r0, r1, S, ix, c0, c1, ni, fi, nc, ze); fine(Vj, Fj, kj, x0, y0, h, nx, r0, r1, S, ix, c0, c1, nj, fj, nc, ze)
            for t in range(q):
                any_ = 0
                for a in range(S):
                    for b in range(S): hit[a, b] = fj[t, a, b] > ni[t, a, b] + eps; any_ += hit[a, b]
                if any_ >= k * k and patch(hit, S, k): return 1
        else:
            deep = 24
            while True:
                Zi = np.empty((q, S, S, deep)); Zj = np.empty((q, S, S, deep)); ci = np.zeros((q, S, S), np.int64); cj = np.zeros((q, S, S), np.int64)
                a_ = fine(Vi, Fi, ki, x0, y0, h, nx, r0, r1, S, ix, c0, c1, non, non, ci, Zi); b_ = fine(Vj, Fj, kj, x0, y0, h, nx, r0, r1, S, ix, c0, c1, non, non, cj, Zj)
                if not (a_ or b_) or deep > 1000: break
                deep *= 4
            for t in range(q):
                any_ = 0
                for a in range(S):
                    for b in range(S):
                        hit[a, b] = False; na = ci[t, a, b]; nb_ = cj[t, a, b]
                        if na < 2 or nb_ < 2: continue
                        p = np.sort(Zi[t, a, b, :na]); r = np.sort(Zj[t, a, b, :nb_])
                        for u in range(0, na - 1, 2):
                            for v in range(0, nb_ - 1, 2):
                                if r[v + 1] - p[u] > eps and p[u + 1] + L - r[v] > eps: hit[a, b] = True
                        any_ += hit[a, b]
                if any_ >= k * k and patch(hit, S, k): return 1
    return 0
@nb.njit(cache=True)
def turned(W, a, b, R, off):
    V = np.empty((b - a, 3)); B = np.array([np.inf, np.inf, np.inf, -np.inf, -np.inf, -np.inf])
    for i in range(a, b):
        x, y, z = W[i, 0] + off[0], W[i, 1] + off[1], W[i, 2] + off[2]
        for q in range(3):
            v = R[q, 0] * x + R[q, 1] * y + R[q, 2] * z; V[i - a, q] = v
            if v < B[q]: B[q] = v
            if v > B[q + 3]: B[q + 3] = v
    return V, B
@nb.njit(cache=True)
def sweep(I, J, R, off, L, eps, most, W, vo, F, fo, mesh, lo, hi, thin, wide):
    """The body made of pieces I, moved by off, travels L along R[2] (L<0: without end) past the pieces J. Gives up to `most` pieces of J that stand in the way.
    thin: thickness of each piece. wide: 0, or rays so far apart, one enough: finds quickly that something is struck, never proves that nothing is"""
    out = np.empty(most, np.int64); n = 0; tests = 0; bi = np.empty((len(I), 6)); b = np.empty(6); A = np.abs(R)
    for u in range(len(I)):
        i = I[u]
        for q in range(3): m = R[q, 0] * ((lo[i, 0] + hi[i, 0]) / 2 + off[0]) + R[q, 1] * ((lo[i, 1] + hi[i, 1]) / 2 + off[1]) + R[q, 2] * ((lo[i, 2] + hi[i, 2]) / 2 + off[2]); r = (A[q, 0] * (hi[i, 0] - lo[i, 0]) + A[q, 1] * (hi[i, 1] - lo[i, 1]) + A[q, 2] * (hi[i, 2] - lo[i, 2])) / 2 + 1e-5; bi[u, q] = m - r; bi[u, q + 3] = m + r
    U = np.array([np.inf, np.inf, np.inf, -np.inf, -np.inf, -np.inf])
    for u in range(len(I)):
        for q in range(3): U[q] = min(U[q], bi[u, q]); U[q + 3] = max(U[q + 3], bi[u, q + 3])
    zero = np.zeros(3); at = np.zeros(len(I) + 1, np.int64); done = np.zeros(len(I), np.bool_)                      # the body's own pieces are turned once
    for u in range(len(I)): at[u + 1] = at[u] + vo[I[u] + 1] - vo[I[u]]
    VI = np.empty((at[-1], 3)); BI = np.empty((len(I), 6))
    for v in range(len(J)):
        j = J[v]; miss = False
        for q in (2, 0, 1):
            m = (R[q, 0] * (lo[j, 0] + hi[j, 0]) + R[q, 1] * (lo[j, 1] + hi[j, 1]) + R[q, 2] * (lo[j, 2] + hi[j, 2])) / 2; r = (A[q, 0] * (hi[j, 0] - lo[j, 0]) + A[q, 1] * (hi[j, 1] - lo[j, 1]) + A[q, 2] * (hi[j, 2] - lo[j, 2])) / 2 + 1e-5; b[q] = m - r; b[q + 3] = m + r
            if (q == 2 and (b[5] <= U[2] + eps or (L >= 0 and b[2] >= U[5] + L))) or (q < 2 and (b[q] >= U[q + 3] or b[q + 3] <= U[q])): miss = True; break
        if miss: continue
        Vj = np.empty((0, 3)); Bj = np.empty(6); got = False
        for u in range(len(I)):
            a = bi[u]
            if b[5] <= a[2] + eps or b[0] >= a[3] or b[3] <= a[0] or b[1] >= a[4] or b[4] <= a[1] or (L >= 0 and b[2] >= a[5] + L): continue
            i = I[u]
            if not done[u]: v_, b_ = turned(W, vo[i], vo[i + 1], R, off); VI[at[u]:at[u + 1]] = v_; BI[u] = b_; done[u] = True
            if not got: Vj, Bj = turned(W, vo[j], vo[j + 1], R, zero); got = True
            h = max(HMIN, min(H, thin[i] / 3, thin[j] / 3)); k = K
            if wide > 0: h = wide; k = 1
            mi, mj = mesh[i], mesh[j]; tests += 1
            if pair(VI[at[u]:at[u + 1]], F[fo[mi]:fo[mi + 1]], BI[u], Vj, F[fo[mj]:fo[mj + 1]], Bj, L, h, k, eps): out[n] = j; n += 1; break
        if n == most: break
    return out[:n].copy(), tests
# ------------------------------------------------------------------ the machine as flat arrays
def rigid(T): return abs(T[:3, :3].T @ T[:3, :3] - np.eye(3)).max() < 1e-3
def mean_thick(V, F): V = V.astype(float); V = V - V[0]; a, b, c = (V[F[:, i]] for i in range(3)); n = np.cross(b - a, c - a); return 2 * abs(np.einsum('ij,ij->', a, n) / 6) / max(1e-12, np.linalg.norm(n, axis=1).sum() / 2)          # twice volume over skin: the thickness of a sheet
class Machine:
    def __init__(s, P):
        "P: pick.Pieces, or anything with id, sub, name, node, P (meshes with V, F), src, T, lo, hi"
        s.S = P; s.n = len(P.id); s.mesh = np.array([k for k, _ in P.src], np.int64); s.fo = np.cumsum([0] + [len(p['F']) for p in P.P]).astype(np.int64); s.F = np.concatenate([p['F'] for p in P.P]).astype(np.int32); s.vo = np.cumsum([0] + [len(P.P[k]['V']) for k in s.mesh]).astype(np.int64); s.W = np.empty((s.vo[-1], 3), np.float32); s.thin = np.empty(s.n); T_ = {}
        for k, p in enumerate(P.P):
            T_[k] = mean_thick(p['V'], p['F'])
        for i in range(s.n): M = P.T[i]; s.W[s.vo[i]:s.vo[i + 1]] = P.P[s.mesh[i]]['V'] @ M[:3, :3].T + M[:3, 3]; s.thin[i] = T_[s.mesh[i]] if rigid(M) else mean_thick(s.W[s.vo[i]:s.vo[i + 1]], P.P[s.mesh[i]]['F'])
        s.lo = np.minimum.reduceat(s.W, s.vo[:-1]).astype(float); s.hi = np.maximum.reduceat(s.W, s.vo[:-1]).astype(float); s.thin = np.minimum(s.thin, (s.hi - s.lo).min(1)); s.dirs = {}; s.cuts = {}; s.org = {}; s.solids = {}
    def sweep(s, I, J, d, off=(0, 0, 0), L=-1., most=1, wide=0.):
        return sweep(I, J, basis(d), np.asarray(off, float), float(L), EPS, most, s.W, s.vo, s.F, s.fo, s.mesh, s.lo, s.hi, s.thin, wide)
    def own(s, i):
        "ways a piece suggests by itself: its axes and its largest flat faces, both senses"
        k = s.mesh[i]
        if k not in s.dirs:
            p = s.S.P[k]; v = p['V'].astype(float); f = p['F']; a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; n = np.cross(b - a, c - a); w = np.linalg.norm(n, axis=1); o = w > 1e-12; g = n[o] / w[o, None]; w = w[o]; m = (a + b + c)[o] / 3; m = m - np.average(m, axis=0, weights=w); U = np.linalg.eigh((m * w[:, None]).T @ m)[1].T
            g = g * np.where(g[:, :1] + g[:, 1:2] * 1e-3 + g[:, 2:] * 1e-6 < 0, -1, 1); u, inv = np.unique(np.round(g * 50), axis=0, return_inverse=True); A = np.bincount(inv.ravel(), w); o = []
            for x in [*([s.dirs['pin', k]] if ('pin', k) in s.dirs else []), np.eye(3)[2], *[u[q] / np.linalg.norm(u[q]) for q in np.argsort(-A)[:3] if A[q] > .08 * w.sum()], *U]:
                if not any(abs(x @ y) > .9998 for y in o): o.append(x)
            s.dirs[k] = o
        R = s.S.T[i][:3, :3]; o = []
        for x in s.dirs[k]: d = R @ x; d = d / np.linalg.norm(d); o += [d, -d]
        return o
def prints_of(dense):
    "page's fingerprint of solids, order and joints. Reading all solids takes 10 s, so the answer is kept for as long as no file of dense/out has another size, time or inode"
    from fingerprint import fingerprint; import hashlib; D = os.path.join(dense, 'out'); one = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16] if os.path.exists(p) else ''; sig = lambda: [[f, q.st_size, q.st_mtime_ns, q.st_ino] for f in sorted(os.listdir(D)) if f.endswith('.npz') and '.tmp' not in f for q in [os.stat(os.path.join(D, f))]]; f = os.path.join(D, '.prove.sig'); a = sig()
    try: k = json.load(open(f)); solids = k['solids'] if k['sig'] == a else None
    except Exception: solids = None
    if not solids:
        solids = fingerprint(dense)['solids']
        if sig() == a:
            with open(f'{f}.{os.getpid()}.tmp', 'w') as h: json.dump(dict(sig=a, solids=solids), h)
            os.replace(f'{f}.{os.getpid()}.tmp', f)
        else: solids = 'changing'
    return dict(solids=solids, order=one(os.path.join(dense, 'order.json')), joints=one(os.path.join(dense, 'joints.json')))
Machine.__module__ = 'prove'; sys.modules.setdefault('prove', sys.modules[__name__])          # one name in the cache, whoever wrote it
def load(print_):
    "pieces and arrays of the solids whose content hash is print_: kept in dense/out/.prove.pkl, so that the many small runs need not work them out again"
    import pick, pickle, hashlib; f = os.path.join(DENSE, 'out', '.prove.pkl'); key = print_ + hashlib.sha256(b''.join(open(os.path.join(DENSE, q), 'rb').read() for q in ('pick.py', 'kit.py', 'order/prove.py'))).hexdigest()[:16]
    try:
        with open(f, 'rb') as h:
            if pickle.load(h) == key: m = pickle.load(h); return m.S, m
    except Exception: pass
    m = Machine(pick.Pieces()); m.S.memo = {}; t = f'{f}.{os.getpid()}.tmp'
    if print_ != 'changing' and prints_of(DENSE)['solids'] == print_:      # nothing was rebuilt while they were read
        with open(t, 'wb') as h: pickle.dump(key, h, 5); pickle.dump(m, h, 5)
        os.replace(t, f)
    return m.S, m
def basis(d):
    d = np.asarray(d, float); d = d / np.linalg.norm(d); d[abs(d) < 1e-9] = 0; a = np.eye(3)[int(np.argmin(abs(d)))]; u = a - d * (a @ d); u /= np.linalg.norm(u); return np.ascontiguousarray(np.stack([u, np.cross(d, u), d]))
# ------------------------------------------------------------------ one move
def ways(m, I): 
    "straight ways OUT that are tried: a single piece's own axis first, then the axes of the engine, then its other axes and flat faces"
    I = np.array([m.org.get(int(i), int(i)) for i in I]); big = I[0] if len(I) == 1 else I[int(np.argmax(np.prod(m.hi[I] - m.lo[I], axis=1)))]; own = m.own(big); D = []
    for d in ([own[0], own[1]] if len(I) == 1 else []) + [np.array(a, float) for a in AXES] + own:
        if not any(d @ e > .9998 for e in D): D.append(d)
    return D
FINE = .02; CUTS = 40000; SOME = .0001; PART = .25
def deep(X, least, some):
    """how thick is what two solids share, where it is thickest? Twice the volume over the skin, of the whole and then of its parts, halved until they are PART in long: a real overlap at one place is not
    thinned out by a broad film beside it. Stops at the first part thicker than `least`; parts of less than `some` cu in do not count"""
    v = X.volume()
    if v <= some: return 0.
    th = 2 * v / max(1e-12, X.surface_area())
    if th > least: return th
    b = X.bounding_box(); e = [b[3] - b[0], b[4] - b[1], b[5] - b[2]]; k = max(range(3), key=e.__getitem__)
    if min(e) <= least or e[k] <= PART: return th
    g = X.to_mesh(); W = np.asarray(g.vert_properties)[:, :3].astype(float); F = np.asarray(g.tri_verts); W = W - W[0]; n = np.cross(W[F[:, 1]] - W[F[:, 0]], W[F[:, 2]] - W[F[:, 0]]); q = n / np.sqrt(np.maximum(np.linalg.norm(n, axis=1), 1e-30))[:, None]
    if np.ptp(W @ np.linalg.eigh(q.T @ q)[1][:, 2]) <= least: return th      # it lies between two planes nearer than that, square to its broadest faces: no part of it can be thicker
    for Y in X.split_by_plane(tuple(float(q == k) for q in range(3)), (b[k] + b[k + 3]) / 2):
        th = max(th, deep(Y, least, some))
        if th > least: break
    return th
@nb.njit(cache=True)
def ball(V, F, n):
    """the widest ball found inside a closed solid: from the middle of every triangle and from n places spread over the skin straight in to the other side; half way there, how near is the skin? Twice the farthest of these.
    A ball found is really there, so this never says too much; a place between the n may hold a slightly wider one"""
    k = len(F); S_ = np.empty(k); tot = 0.; best = 0.
    for t in range(k): a, b, c = V[F[t, 0]], V[F[t, 1]], V[F[t, 2]]; tot += np.sqrt((((b - a)[1] * (c - a)[2] - (b - a)[2] * (c - a)[1])) ** 2 + ((b - a)[2] * (c - a)[0] - (b - a)[0] * (c - a)[2]) ** 2 + ((b - a)[0] * (c - a)[1] - (b - a)[1] * (c - a)[0]) ** 2); S_[t] = tot
    for q in range(n + k):
        if q < n: t = min(np.searchsorted(S_, (q + .5) / n * tot), k - 1); g = np.sqrt((q * .7548776662 + .31) % 1); w = (q * .5698402910 + .17) % 1
        else: t = q - n; g = 2 / 3; w = .5
        a, b, c = V[F[t, 0]], V[F[t, 1]], V[F[t, 2]]; u = b - a; v = c - a; dx = -(u[1] * v[2] - u[2] * v[1]); dy = -(u[2] * v[0] - u[0] * v[2]); dz = -(u[0] * v[1] - u[1] * v[0]); r = np.sqrt(dx * dx + dy * dy + dz * dz)
        if r < 1e-14: continue
        dx /= r; dy /= r; dz /= r; P_ = a * (1 - g) + b * (g * (1 - w)) + c * (g * w); far = np.inf
        for e in range(k):
            if e == t: continue
            A = V[F[e, 0]]; ex, ey, ez = V[F[e, 1], 0] - A[0], V[F[e, 1], 1] - A[1], V[F[e, 1], 2] - A[2]; fx, fy, fz = V[F[e, 2], 0] - A[0], V[F[e, 2], 1] - A[1], V[F[e, 2], 2] - A[2]; hx, hy, hz = dy * fz - dz * fy, dz * fx - dx * fz, dx * fy - dy * fx; D = ex * hx + ey * hy + ez * hz
            if abs(D) < 1e-16: continue
            sx, sy, sz = P_[0] - A[0], P_[1] - A[1], P_[2] - A[2]; x = (sx * hx + sy * hy + sz * hz) / D
            if x < -1e-9 or x > 1 + 1e-9: continue
            kx, ky, kz = sy * ez - sz * ey, sz * ex - sx * ez, sx * ey - sy * ex; y = (dx * kx + dy * ky + dz * kz) / D
            if y < -1e-9 or x + y > 1 + 1e-9: continue
            z = (fx * kx + fy * ky + fz * kz) / D
            if 1e-7 < z < far: far = z
        if far == np.inf or far <= best: continue
        px, py, pz = P_[0] + dx * far / 2, P_[1] + dy * far / 2, P_[2] + dz * far / 2; near = far * far / 4
        for e in range(k):                                                    # distance from there to each triangle
            if 4 * near <= best * best: break
            A = V[F[e, 0]]; B = V[F[e, 1]]; C = V[F[e, 2]]; m0, m1, m2 = 0., 0., 0.; u = B - A; v = C - A; nx = u[1] * v[2] - u[2] * v[1]; ny = u[2] * v[0] - u[0] * v[2]; nz = u[0] * v[1] - u[1] * v[0]; nn = nx * nx + ny * ny + nz * nz; inside = nn > 0
            for f in range(3):
                G_ = A if f == 0 else B if f == 1 else C; H_ = B if f == 0 else C if f == 1 else A; m0 = H_[0] - G_[0]; m1 = H_[1] - G_[1]; m2 = H_[2] - G_[2]; w0 = px - G_[0]; w1 = py - G_[1]; w2 = pz - G_[2]
                if (m1 * w2 - m2 * w1) * nx + (m2 * w0 - m0 * w2) * ny + (m0 * w1 - m1 * w0) * nz < 0: inside = False
                L = m0 * m0 + m1 * m1 + m2 * m2; h = 0. if L == 0 else min(1., max(0., (w0 * m0 + w1 * m1 + w2 * m2) / L)); near = min(near, (w0 - h * m0) ** 2 + (w1 - h * m1) ** 2 + (w2 - h * m2) ** 2)
            if inside: near = min(near, ((px - A[0]) * nx + (py - A[1]) * ny + (pz - A[2]) * nz) ** 2 / nn)
        best = max(best, 2 * np.sqrt(near))
    return best
def thickest(X):
    "the thickest place of what two solids share: the widest ball that goes into it, in"
    b = X.bounding_box()
    if min(b[3] - b[0], b[4] - b[1], b[5] - b[2]) <= GRAZE: return 0.          # it cannot hold a ball that matters
    g = X.to_mesh(); V = np.asarray(g.vert_properties)[:, :3].astype(float); return float(ball(V - V[0], np.asarray(g.tri_verts).astype(np.int64), 200))
def meets(m, I, j, d, off=(0, 0, 0), L=-1.):
    """do the closed solids of I, slid out along d, meet piece j? 1 yes; 0 no: looked at every FINE in of the way, nothing but a film is shared; -1 that would take more than CUTS cuts, and the rays keep the word.
    A film is what solid_way lets pass: mean thickness under GRAZE, but for a thin piece under half its own thickness"""
    d = np.asarray(d, float); off = np.asarray(off, float); n = 0; todo = []; import manifold3d as m3
    for i in I:
        lo, hi = m.lo[i] + off, m.hi[i] + off; p, q = 0., 1e9 if L < 0 else L
        for a in range(3):
            if abs(d[a]) < 1e-9:
                if m.lo[j][a] >= hi[a] or m.hi[j][a] <= lo[a]: p, q = 1., 0.
            else: u, v = sorted(((m.lo[j][a] - hi[a]) / d[a], (m.hi[j][a] - lo[a]) / d[a])); p, q = max(p, u), min(q, v)
        if p < q: todo.append((int(i), p, q))
    for i, p, q in todo if len(todo) < 50 else ():                               # quick: most blocks stand within 3 in of the seat, and a cut-out of the big piece serves all ways and the neighbours too
        if p > 3: continue
        si = solid(m, i); least, some = limits(m, i, j); near = cutout(m, j, m.lo[i] + off - 3, m.hi[i] + off + 3)
        for t in np.linspace(p, min(q, 3.), 13)[1:-1]:
            X = si.translate(tuple(off + d * t)) ^ near
            if not X.is_empty():
                if deep(X, least, some) > least: return 1
    G['top'] = 0., 0., None
    for fine in (False, True):
        for i, p, q in todo:
            k = int(np.ceil((q - p) / FINE)); T_ = np.linspace(p, q, 26)[:-1] + (q - p) / 60 if not fine else np.linspace(p, q, k + 1)[np.argsort(np.minimum(np.arange(k + 1), np.arange(k, -1, -1)), kind='stable')]          # from both ends inwards: a bead or a head is at an end
            if fine and n + k > CUTS: return -1
            si = solid(m, i); least, some = limits(m, i, j); a, b = m.lo[i] + off, m.hi[i] + off; A, Z = np.minimum(a + d * p, a + d * q) - .01, np.maximum(b + d * p, b + d * q) + .01; near = solid(m, j) ^ m3.Manifold.cube(tuple(Z - A)).translate(tuple(A)); n += k * fine
            if near.is_empty(): continue
            for t in T_:
                X = si.translate(tuple(off + d * t)) ^ near
                if not X.is_empty():
                    if deep(X, least, some) > least: return 1
                    if fine:
                        w = thickest(X)
                        if w > G['top'][0]: b_ = X.bounding_box(); G['top'] = w, float(np.linalg.norm(off + d * t)), [round((b_[q] + b_[q + 3]) / 2, 2) for q in range(3)]
    return 0
def cutout(m, j, lo, hi, g=8.):
    "the part of piece j in the box lo, hi widened to a grid of g inches. Small pieces come whole"
    if len(m.F[m.fo[m.mesh[j]]:m.fo[m.mesh[j] + 1]]) < 400: return solid(m, j)
    import manifold3d as m3; a = np.floor(lo / g); b = np.ceil(hi / g); k = (int(j), *a, *b)
    if k not in m.cuts:
        if len(m.cuts) > 400: m.cuts.clear()
        m.cuts[k] = solid(m, j) ^ m3.Manifold.cube(tuple((b - a) * g)).translate(tuple(a * g))
    return m.cuts[k]
def limits(m, i, j): return min(GRAZE, m.thin[i] / 2, m.thin[j] / 2), min(SOME, .01 * solid(m, i).volume(), .01 * solid(m, j).volume())
NONE_ = 0., -1, 0., None                                                        # the thickest place of what passed as a film: inches, the piece it is shared with, how far from the seat, where
def stops(m, I, J, d, off=(0, 0, 0), L=-1., most=1):
    "what is in the way along d: the rays find it, the solids confirm it. Nothing, if the solids confirm none of what the rays name. The first one named is a confirmed one, or the last number is 0: the rays alone"
    hit, t = m.sweep(I, J, d, off, L, most)
    if not len(hit): return hit, t, 1
    seen = {}; top = 0., -1, 0., None
    for more in (False, True):
        if more:
            if len(hit) < most: break
            hit, n = m.sweep(I, J, d, off, L, 10**6); t += n
        for j in hit:
            j = int(j)
            if j not in seen:
                seen[j] = meets(m, I, j, d, off, L)
                if seen[j] == 0 and G['top'][0] > top[0]: top = G['top'][0], j, *G['top'][1:]
                if seen[j] == 1: return np.array([j] + [int(x) for x in hit if x != j and seen.get(int(x)) != 0][:most - 1], np.int64), t, 1
    left = [j for j, v in seen.items() if v < 0]
    if not left:
        G['films'] = G.get('films', 0) + 1
        if top[0] > G.get('thick', NONE_)[0]: G['thick'] = top
    return np.array(left[:most], np.int64), t, 0 if left else 1
def legs_out(m, I, J, way, most):
    """the declared legs backwards: the last one first, the first one without end. A last leg [0,0,0,inches] means: each piece in its own straight way, found by the test, for that length.
    Gives what is in the way, the number of the leg, pairs looked at, and the legs out as [(direction, length or -1)]"""
    last = way[-1]; best = None; t = 0; first = ways(m, I) if not any(last[:3]) else [-np.array(last[:3], float)]
    f0 = G.get('films', 0), G.get('thick', NONE_)
    for d0 in first:
        off = np.zeros(3); out = []; h = (); G['films'], G['thick'] = f0              # what an earlier try let through does not count for this one
        for q, l in enumerate(reversed(way)):
            d = d0 if q == 0 else -np.array(l[:3], float); d = d / np.linalg.norm(d); end = q == len(way) - 1; L = -1. if end else float(l[3]); h, n, sure = stops(m, I, J, d, off, L, most); t += n; out.append(([float(x) for x in d], L))
            if len(h): break
            off = off + d * l[3]
        if not len(h): return h, 0, t, out
        if best is None or (len(way) - q, len(h)) < best[1:3]: best = h, len(way) - q, len(h), sure
    G['sure'] = best[3]; return best[0], best[1], t, None
def judge(m, I, J, way, search=True, most=6):
    """-> dict. way: None, [x,y,z] or a list of legs, as declared: the direction of travel going IN. out: the way proven, as legs OUT"""
    r = {}; tests = 0; declared = way is not None and len(way) > 0
    if declared and isinstance(way[0], (list, tuple)):
        hit, leg, t, out = legs_out(m, I, J, way, most)
        if out: return dict(ok=1, way='legs', tests=t, out=out)
        r = dict(ok=0, way='legs', leg=int(leg), sure=G['sure'], by=[int(j) for j in hit]); tests += t
    elif declared:
        d = -np.array(way, float); d /= np.linalg.norm(d); hit, t, sure = stops(m, I, J, d, most=most); tests += t
        if not len(hit): return dict(ok=1, way='declared', tests=t, out=[([float(x) for x in d], -1.)])
        r = dict(ok=0, way='declared', sure=sure, by=[int(j) for j in hit])
    if not search: return dict(r, tests=tests)
    D = ways(m, I); best = None
    kept = []
    for q, d in enumerate(D):
        hit, t, sure = stops(m, I, J, d, most=4 if q < 4 else 1); tests += t
        if q < 4: kept.append((d, hit, sure))
        if not len(hit):
            f = [round(float(-x), 4) + 0. for x in d]
            return dict(r, found=f, tests=tests) if declared else dict(ok=1, way='found', dir=f, tests=tests, out=[([float(x) for x in d], -1.)])
    if not declared:                                                          # nothing is free: name the way with the fewest pieces in it
        for d, hit, sure in kept:
            if best is None or len(hit) < len(best[1]): best = d, hit, sure
        r = dict(ok=0, way='none', sure=best[2], nearest=[round(float(-x), 3) + 0. for x in best[0]], by=[int(j) for j in best[1]])
    return dict(r, tests=tests)
# ------------------------------------------------------------------ all moves of the order
PAINT = .050                                                                    # in, thickness (see depth_of). Finish (finish.json) no thicker than this is paint, gilding or a film: put on last, over bolts and joints
FILM = f'paint, marks or film no thicker than {PAINT} in (finish.json): put on when all else is in place, so it has no way in and stops nobody'
def moves(O, film=()):
    """every body that arrives, in order: dict(step, bench, I, at) ; and for each bench the pieces in the order they came. The pieces already there are bench[:at].
    Finish that is thicker (a raised letter, a turned face) is metal of the piece it lies on: it travels with it and stands in the way like it. `film`: the pieces that come last and are left out here"""
    B = collections.defaultdict(list); M = []
    for n, s in enumerate(O['steps']):
        b = s.get('bench') or ''
        own = collections.defaultdict(list); [own[h].append(i) for q in s['moves'] for i, h in zip(q['ix'] if 'hosts' in q else [], q.get('hosts', [])) if i not in film]
        for q in s['moves']:
            if 'hosts' in q: continue
            if 'bench' in q: G = [list(B[q['bench']])]; nm = 'bench:' + q['bench']
            else: G = [[i] + own[i] for i in q['ix'] if i not in film]; nm = None
            for g in G:
                if g: M.append(dict(n=n, step=s['id'], bench=b, I=g, at=len(B[b]), name=nm)); B[b] += g
    return M, B
SPLIT = re.compile(r'cotter|split pin|split key'); COTTER = 'it is called a cotter or split pin, and nothing but the pieces it goes through stands in its way'
def in_seat(m, i, J):
    "what a piece shares metal with where it sits, more than a film: no way of putting it in can mend that"
    q = solid(m, i); o = []
    for j in J[((m.lo[J] < m.hi[i]) & (m.hi[J] > m.lo[i])).all(1)]:
        X = q ^ solid(m, int(j)); w = limits(m, i, int(j))
        if not X.is_empty() and deep(X, *w) > w[0]: o.append(int(j))
    return o
def only_its_own(m, i, J):
    "is there a way out for a split pin when the pieces it touches in its place are left out?"
    n = J[((m.lo[J] <= m.hi[i] + TOUCH) & (m.hi[J] >= m.lo[i] - TOUCH)).all(1)]; own = [j for j in n if solid(m, i).min_gap(solid(m, int(j)), TOUCH * 1.01) < TOUCH]; I = np.array([i]); K_ = np.setdiff1d(J, own)
    return any(not len(m.sweep(I, K_, d)[0]) for d in ways(m, I))
def by_paint(m, q, r, Iw, J, tl):
    "a body that passed: would it be stopped, or its tool, if the paint on the pieces already there, and its own, were metal?"
    f, on, at = G['paint']; there = np.isin(on, J) | ((on < 0) & (at <= q['n']) & (q['bench'] == '')); own = np.isin(on, q['I']); off = np.zeros(3)
    if not (there.any() or own.any()): return 0
    for d, L in r.get('out') or []:
        if there.any() and len(stops(m, Iw, f[there], np.array(d), off, L)[0]) or own.any() and len(J) and len(stops(m, f[own], J, np.array(d), off, L)[0]): return 1
        off = off + np.array(d) * max(L, 0)
    return int(bool(tl and there.any() and tl(np.r_[J, f[there]]).get('ok') != 1))
UNASKED = 'its step screws it in, but it is no bolt, nut, stud or screw by name, so the test knows no tool for it: whether there is room to turn it was not asked'
def work(c): return [(k, one(k)) for k in c]
def one(k):
    m = G['m']; q = G['M'][k]; s = G['steps'][q['n']]; I = np.array(q['I'], np.int64); J = G['B'][q['bench']][:q['at']]; r = dict(tests=0)
    how = s.get('how'); nm = '' if q['name'] else m.S.name[q['I'][0]].lower()
    before = G['before'].get(int(I[0])) if nm else None; T_ = None; Iw = I; hot = nm and how == 'hot rivet' and 'rivet' in nm
    if how in ('poured', 'laid') and nm: r['state'] = 'not judged'
    elif hot and isinstance(before, str): r.update(state='not judged', reason=f'one end is made in place, but no shape before can be made from it: {before}')
    elif isinstance(before, list):                                              # an end is made in place: in goes the shape before, and there must be room to make the end
        best = None
        if len(before) > 1 and len(J) and not s.get('way'):                     # first the one whose head lies on the side that is open
            z = spindle(m, int(I[0]))[1]; before = sorted(before, key=lambda e: len(stops(m, np.array([e[1]]), J, -z if e[0][0] else z)[0]) > 0)
        for made, v in before:
            Iv = np.r_[v, I[1:]].astype(np.int64); G['films'] = 0; G['thick'] = NONE_; x = judge(m, Iv, J, s.get('way')) if len(J) else dict(ok=1, way='first', tests=0); x['film'] = G['films'] > 0; x['thick'] = G['thick']; t = make_room(m, int(I[0]), J, G['ring'][int(I[0])], made, s.get('made')); key = (x['ok'], t['ok'])
            if best is None or key > best[0]: best = key, x, t, Iv
            if key == (1, 1): break
        _, r, T_, Iw = best; r['state'] = 'first' if r['way'] == 'first' else 'proven' if r['ok'] else 'blocked'; r['as'] = int(Iw[0])
        if 'pin' in G['ring'][int(I[0])]: r['pin'] = 1
    elif not len(J): r['state'] = 'first'
    else:
        G['films'] = 0; G['thick'] = NONE_; r = judge(m, I, J, s.get('way')); r['film'] = G['films'] > 0; r['thick'] = G['thick']; r['state'] = 'proven' if r['ok'] else 'blocked'
        if not r['ok'] and nm and how == 'bent': r['state'] = 'not judged'
        elif not r['ok'] and nm and SPLIT.search(nm) and only_its_own(m, int(I[0]), J) and not in_seat(m, int(I[0]), J): r.update(state='not judged', reason=COTTER + (f'. No shape before could be made: {before}' if isinstance(before, str) else ''))
        if isinstance(before, str): r['before'] = before
    if r['state'] == 'blocked' and not q['name'] and r['by']:                    # does it share metal with it already in its seat? Then no order helps
        X = solid(m, int(Iw[0])) ^ solid(m, r['by'][0]); v = 0. if X.is_empty() else X.volume()
        if v > .0001: r['seat'] = [round(v, 4), round(2 * v / X.surface_area(), 4)]
    if s.get('how') == 'screw' and r['state'] == 'proven' and not q['name'] and 'as' not in r:
        t = turns(m, int(I[0]), J, r['out'][0][0])
        if t is None: r['turn'] = 'no axis can be found in its shape'
        elif len(t): r.update(state='blocked', ok=0, way='turn', by=t)
    if nm and only_head(m, int(I[0])): r['head'] = 1
    if len(J) and not s.get('held') and not touches(m, I if q['name'] else I[:1], J): r['floats'] = 1
    if not q['name'] and not G.get('plain'):
        t = dict(ok=-1, why=str(s['no_tool'])) if s.get('no_tool') and kindof(m.S, int(I[0])) else T_ or tool(m, int(I[0]), J) or (dict(ok=-1, why=UNASKED) if s.get('how') == 'screw' and 'washer' not in nm else None)
        if t:
            r['tool'] = t; made = next((e for e, v in before if v == r['as']), None) if 'as' in r else None; o = other_order(m, int(I[0]), J, t, (lambda m, i, K_: make_room(m, i, K_, G['ring'][i], made, s.get('made'))) if made else None) if t['ok'] == 0 else None
            if o: t['order'] = o
    if r['state'] in ('proven', 'first') and not r.get('floats') and r.get('tool', {}).get('ok', 1) == 1:
        made = next((e for e, v in before if v == r['as']), None) if 'as' in r else None; again = None if r.get('tool') is None else (lambda K_: make_room(m, int(I[0]), K_, G['ring'][int(I[0])], made, s.get('made'))) if made else (lambda K_: tool(m, int(I[0]), K_))
        if by_paint(m, q, r, Iw, J, again): r['paint'] = 1
    return r
# ------------------------------------------------------------------ does it touch anything
def solid(m, i):
    import manifold3d as m3
    if i not in m.solids:
        if len(m.solids) > 500: m.solids.clear()
        V, F = m.W[m.vo[i]:m.vo[i + 1]], m.F[m.fo[m.mesh[i]]:m.fo[m.mesh[i] + 1]]; F = F[:, ::-1] if np.linalg.det(m.S.T[m.org.get(i, i)][:3, :3]) < 0 else F; q = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
        if q.status() != m3.Error.NoError or q.volume() <= 0: raise SystemExit(f'{m.S.id[i]} is not a closed solid: {q.status()}, {q.volume():.4f} cu in')
        m.solids[i] = q
    return m.solids[i]
def turns(m, i, J, d):
    """a piece that is screwed in turns as it goes: its corners sweep a circle. Turned by 15 to 345 degrees about its own axis, in its place, does the solid meet anything? None: it has no axis"""
    q = spindle(m, i)
    if q is None or abs(q[1] @ np.asarray(d)) < .99: return None
    c, z = q[0], q[1]; r = q[2].max(); e = np.sqrt(np.maximum(0, 1 - z * z)) * r + abs(z) * abs(q[3]).max(); hit = []; me = solid(m, i); import manifold3d as m3; room = m3.Manifold.cube(tuple(2 * e + .02), True).translate(tuple(c))
    for j in J[((m.lo[J] < c + e) & (m.hi[J] > c - e)).all(1)]:
        near = solid(m, int(j)) ^ room
        if near.is_empty(): continue
        for a in range(15, 360, 30):
            C, S_ = np.cos(np.radians(a)), np.sin(np.radians(a)); K_ = np.array([[0, -z[2], z[1]], [z[2], 0, -z[0]], [-z[1], z[0], 0]]); R = np.eye(3) + S_ * K_ + (1 - C) * K_ @ K_; X = me.transform(np.c_[R, c - R @ c]) ^ near
            if not X.is_empty() and deep(X, *limits(m, i, int(j))) > limits(m, i, int(j))[0]: hit.append(int(j)); break
        if len(hit) == 4: break
    return hit
TOUCH = .030
def touches(m, I, J):
    """does it touch? If a move of TOUCH + EPS some way goes EPS deep into something, the gap that way was under TOUCH. Tried along the axes, the body's own axes and faces, and the eight corners.
    This is stricter than the distance itself: a gap that closes only at a point (rays .02 apart, .08 for a body over 12 in), or only along another way, is called no touch"""
    lo, hi = m.lo[I].min(0) - TOUCH, m.hi[I].max(0) + TOUCH; J = J[((m.lo[J] <= hi) & (m.hi[J] >= lo)).all(1)]
    if not len(J): return False
    D = ways(m, I) + [np.array(c, float) for c in np.ndindex(3, 3, 3) for c in [np.subtract(c, 1)] if abs(c).sum() == 3]; return any(len(m.sweep(I, J, d, L=TOUCH + EPS, wide=w)[0]) for w in ((.08, .02) if (hi - lo).max() < 12 else (.08,)) for d in D)
# ------------------------------------------------------------------ room for the tool
TOOLS = """Each fastening, when its turn comes and with everything there that came before it, must have room for one of its tools.
  open spanner  size from the width across flats A by the table 'Dimensions of Wrenches', Machinery's Handbook 1924 p. 848: head B, thickness H, handle F and L. The head needs a circle of .48 B
                about the bolt (p. 832), the handle a swing of 30 degrees, for the heads stand at 15 degrees and the spanner is turned over (drawing on p. 832). Head and handle lie in one slab of thickness H.
  box spanner   for a hexagon: same page, second table: outside A + 2 F_, a swing of 60 degrees; we allow it from 1/2 in up (the table begins at 1 1/2 in) - ASSUMED below that: wall .16 of A.
  socket        ASSUMED: outside = across corners + 3/8 in, straight free length 10 in over the nut, then the T handle, 10 in long, turns outside: no swing asked.
  held head     the head of a bolt that has a nut is only held: same spanner, no swing.
  screwdriver   ASSUMED: as wide as the head, 8 in free. Stud: a stud box as wide as twice the stud, 6 in free. Nail, tack: a hammer face 1 in wide, 6 in free.
  rivet snap    head + 3/8 in all round: 'one-half the diameter of the head plus 3/8 inch', Cambria Steel rule, same book p. 412. Free length: the hammer's length over all, by the thickness of the shank: 15 3/4 in up to 1/2 in, 18 1/4 up to 3/4, 20 1/4 up to 1, 21 1/4 up to 1 1/4, 22 1/4 above
                (that one is made for 1 3/8): 'Crown' hammers 55-H, 70-H, 71-H, 72-H and 73-H, Ingersoll-Rand Bulletin 2010, 1910, p. 12, https://archive.org/details/IngersollRandCrownPneumaticHammersBulletin2010 . It does not say whether the set is counted in;
                we add nothing for it. A shank drawn as thick as its hole is 1/16 in more than the rivet's name says, so the steps lie 1/16 in higher. That the hammer is no wider than the snap: ASSUMED.
  holder-up     on the other head, as wide as the snap, 4 in long: ASSUMED, a bar or dolly. The one holder-on found in a catalogue is longer, 10 1/2 in at the shortest with its set, on a piston 3 1/8 in thick (Thor, Independent Pneumatic Tool Co.,
                Catalog 9, 1912, p. 39, https://archive.org/details/IndependentPneumaticToolCoCatNo91912 ); that is what one maker sold, not the least that holds a rivet, so it is not asked. No source for the shortest dolly was found.
  the hand      4 in wide: 95 of 100 men measure 3.82 in or less over the four knuckles, the widest of 148 measured 3.94 (Anthropometry of the hands of male Air Force flight personnel, AMRL-TR-69-42, 1970, p. 10,
                https://archive.org/details/DTIC_AD0709883 ); bare, the thumb not counted. It is asked over the last 4 in of a spanner's handle and of the hammer that makes an end in place; that length is ASSUMED. Behind the hammer of a rivet whose step does not say
                that its end is made in place, only the hammer's own room is asked.
Straight room (socket, screwdriver, hammer, snap) is first looked at on squares 1/30 of its radius wide; what they stop is cut as a solid cylinder, and a film as defined under graze does not count.
The room of a spanner is looked at on squares 1/160 of its length wide, .05 in at least; then the solids have the last word, whatever the picture said: head, handle and hand, swept over the angle asked,
as one solid against every neighbour, where the picture found the room, or else beginning at every 5 degrees.
Who is asked: by the last word of its name a bolt, nut, stud, screw, rivet, nail or tack, a split pin, and a stay whose step makes an end of it. Any other piece in a step that says `screw` (a cap, a plug, a sleeve) is listed as not judged,
for no tool is known for it. A piece that screws in while its step does not say so is asked nothing.
A step may give its own sizes for the tools of an end made in place (`made`, with the source); how many ends passed by such sizes is counted. With a tool 4 in long or less the hand behind it is not asked.
Whether a man can get to the place is not covered."""
SPAN = np.array([(.5, 1, .25, .5, 5.5), (.594, 1.1875, .3125, .5625, 6), (.6875, 1.375, .375, .625, 7), (.781, 1.5625, .4375, .6875, 8), (.875, 1.75, .5, .75, 9), (.969, 1.9375, .5625, .875, 10), (1.0625, 2.125, .625, 1, 11), (1.25, 2.5, .6875, 1.125, 12.5), (1.4375, 2.9375, .75, 1.3125, 14.5), (1.625, 3.3125, .875, 1.5, 16.5), (1.8125, 3.6875, .9375, 1.625, 18), (2, 4.0625, 1, 1.75, 20), (2.1875, 4.4375, 1.125, 1.875, 22), (2.375, 4.8125, 1.25, 2, 24), (2.5625, 5.1875, 1.25, 2.25, 26), (2.75, 5.5625, 1.375, 2.375, 28), (2.9375, 6, 1.375, 2.5, 30), (3.125, 6.375, 1.5, 2.625, 33), (3.5, 7.125, 1.625, 3, 35), (3.875, 7.875, 1.75, 3.25, 39), (4.625, 9.375, 2, 3.875, 46), (5.375, 10.875, 2.25, 4.5, 53)])          # A, B, H, F, L
HAMMER = ((.5, 15.75), (.75, 18.25), (1., 20.25), (1.25, 21.25), (9., 22.25))        # rivet up to, length of the hammer over all: see TOOLS
def hammer(m, i):
    "length over all of the hammer for piece i, by its shank: the thinnest slice of the solid as placed, its outer 15 % at both ends left out"
    c, z, _, h = spindle(m, i); q = upright(m.W[m.vo[i]:m.vo[i + 1]].astype(float), m.F[m.fo[m.mesh[i]]:m.fo[m.mesh[i] + 1]], c, z); a = [q.slice(float(t)).area() for t in np.linspace(h.min(), h.max(), 21)[3:-3]]; d = 2 * np.sqrt(max(min(a), 0) / np.pi)
    return next(l for t, l in HAMMER if d <= t + .07 or t == 9.) if d > .01 else HAMMER[-1][1]
def kindof(S, i):
    w = S.name[i].split(',')[0].lower().replace('-', ' ').split(); l = w[-1] if w else ''; l = l[:-1] if l.endswith('s') else l
    return l if l in ('bolt', 'nut', 'stud', 'screw', 'rivet', 'nail', 'tack') else None
def spindle(m, i):
    """axis of a fastening from its own shape: middle, direction, points as (radius, height). None if it has none"""
    k = m.mesh[i]
    if ('ax', k) not in m.dirs:
        p = m.S.P[k]; V = p['V'].astype(float); t = V[p['F']]; d = np.einsum('ij,ij->i', t[:, 0], np.cross(t[:, 1], t[:, 2])); v = d.sum()
        if abs(v) < 1e-9: m.dirs['ax', k] = None
        else:
            c = (t.sum(1) * d[:, None]).sum(0) / 4 / v; t = t - c; d = np.einsum('ij,ij->i', t[:, 0], np.cross(t[:, 1], t[:, 2])); s = t.sum(1); X = (np.einsum('ni,nj,n->ij', s, s, d) + sum(np.einsum('ni,nj,n->ij', t[:, q], t[:, q], d) for q in range(3))) / 20 / d.sum(); w, U = np.linalg.eigh(X); a, b = (w[1] - w[0]) / w[2], (w[2] - w[1]) / w[2]
            z = U[:, 2] if a < b else U[:, 0]
            if min(a, b) > .15: z = None
            elif w[2] - w[0] < .12 * w[2]: z = np.eye(3)[2]                      # as thick as wide: the kit makes its fastenings standing on z
            m.dirs['ax', k] = None if z is None else (c, z)
    q = m.dirs['ax', k]
    if q is None: return None
    T = m.S.T[i]; c = T[:3, :3] @ q[0] + T[:3, 3]; z = T[:3, :3] @ q[1]; z /= np.linalg.norm(z); W = m.W[m.vo[i]:m.vo[i + 1]] - c; h = W @ z; return c, z, np.linalg.norm(W - h[:, None] * z, axis=1), h
@nb.njit(cache=True)
def slab(V, F, u0, u1, g, n, mask, flip):
    "marks the squares of a picture, g wide, middle at 0, that hold metal between the heights u0 and u1. A thin plate on edge is marked along its edges"
    flip[:] = False; r = n // 2; any_ = False
    for t in range(len(F)):
        a, b, c = F[t]; zl = min(V[a, 2], V[b, 2], V[c, 2]); zh = max(V[a, 2], V[b, 2], V[c, 2])
        if zh < u0: continue
        ax, ay, bx, by, cx, cy = V[a, 0] / g + r, V[a, 1] / g + r, V[b, 0] / g + r, V[b, 1] / g + r, V[c, 0] / g + r, V[c, 1] / g + r
        if max(ax, bx, cx) < -1 or max(ay, by, cy) < -1 or min(ax, bx, cx) > n or min(ay, by, cy) > n: continue
        if zl <= u1:
            for e in range(3):
                p, q = (a, b) if e == 0 else (b, c) if e == 1 else (c, a); dz = V[q, 2] - V[p, 2]; s0, s1 = 0., 1.
                if abs(dz) > 1e-12:
                    k0 = (u0 - V[p, 2]) / dz; k1 = (u1 - V[p, 2]) / dz; s0 = max(0., min(k0, k1)); s1 = min(1., max(k0, k1))
                if s1 < s0: continue
                X0 = V[p, 0] / g + r; Y0 = V[p, 1] / g + r; dx = (V[q, 0] - V[p, 0]) / g; dy = (V[q, 1] - V[p, 1]) / g
                for ax_ in range(2):                                            # only the part inside the picture
                    o, d_ = (X0, dx) if ax_ == 0 else (Y0, dy)
                    if abs(d_) > 1e-12: k0 = (-1 - o) / d_; k1 = (n - o) / d_; s0 = max(s0, min(k0, k1)); s1 = min(s1, max(k0, k1))
                if s1 < s0: continue
                m = int(max(abs(dx), abs(dy)) * (s1 - s0) * 2) + 1
                for u in range(m + 1):
                    s = s0 + (s1 - s0) * u / m; x = int(np.floor(X0 + dx * s + .5)); y = int(np.floor(Y0 + dy * s + .5))
                    if 0 <= x < n and 0 <= y < n: mask[y, x] = True
        A = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        if A == 0: continue
        gx = ((V[b, 2] - V[a, 2]) * (cy - ay) - (V[c, 2] - V[a, 2]) * (by - ay)) / A; gy = ((V[c, 2] - V[a, 2]) * (bx - ax) - (V[b, 2] - V[a, 2]) * (cx - ax)) / A
        for y in range(max(0, int(np.ceil(min(ay, by, cy) - .137))), min(n - 1, int(np.floor(max(ay, by, cy) - .137))) + 1):
            yy = y + .137; xl = 1e300; xr = -1e300
            for e in range(3):
                p, q = (a, b) if e == 0 else (b, c) if e == 1 else (c, a)
                if p > q: p, q = q, p
                ya = V[p, 1] / g + r; yb = V[q, 1] / g + r
                if (ya <= yy) == (yb <= yy): continue
                x_ = V[p, 0] / g + r + (yy - ya) / (yb - ya) * (V[q, 0] - V[p, 0]) / g; xl = min(xl, x_); xr = max(xr, x_)
            for x in range(max(0, int(np.floor(xl - .211)) + 1), min(n - 1, int(np.floor(xr - .211))) + 1):
                z = V[a, 2] + gx * (x + .211 - ax) + gy * (yy - ay)
                if z > u1: flip[y, x] = not flip[y, x]; any_ = True
                elif z >= u0: mask[y, x] = True
    if any_:
        for y in range(n):
            for x in range(n):
                if flip[y, x]: mask[y, x] = True
@nb.njit(cache=True)
def swing(mask, g, rin, rhead, F_, L, hand, need):
    "room for a head of radius rhead and a handle F_ wide and L long, over `need` degrees in one piece? The degree where the first such room begins, or -1"
    n = mask.shape[0]; r = n // 2; bad = np.zeros(360, np.bool_)
    for y in range(n):
        for x in range(n):
            if not mask[y, x]: continue
            q = np.hypot(x - r, y - r) * g
            if q <= rin or q > L: continue
            if q < rhead: return -1
            hw = (hand if q > L - 4 else F_) / 2 + g / 2; a = np.degrees(np.arctan2(y - r, x - r)); w = np.degrees(np.arcsin(min(1., hw / q)))
            for k in range(int(np.floor(a - w)), int(np.ceil(a + w)) + 1): bad[k % 360] = True
    run = 0
    for k in range(720):
        run = 0 if bad[k % 360] else run + 1
        if run > need: return (k - need) % 360
    return -1
def spanner(m, i, J, c, z, rm, u0, H_, rhead, F_, L_, hand, need, first, skip):
    """the same room asked of the solids: the head, and the handle with the hand at its end, swept over `need` degrees, less the fastening itself. first: where the picture found it, or -1: then every 5 degrees.
    A film as defined under graze does not count. True or False"""
    import manifold3d as m3; Bz = basis(z); core = m3.Manifold.cylinder(H_ + 2, rm + .01, rm + .01, 96).translate((0, 0, -1)); put = lambda q: q.transform(np.c_[Bz[0], Bz[1], z, c + z * u0]); o = max(L_ - 4, .1)
    def met(room, P_):
        if room.is_empty(): return False
        for u, (q, w) in enumerate(P_):
            X = room ^ q
            if not X.is_empty() and deep(X, w, SOME) > w: P_.insert(0, P_.pop(u)); return True      # what stood in the way is asked first the next time
        return False
    disc = put(m3.Manifold.cylinder(H_, np.hypot(L_, hand / 2), np.hypot(L_, hand / 2), 96) - core); lo, hi = np.array(disc.bounding_box()).reshape(2, 3); P_ = []; hits = {}      # what there is of each neighbour in the whole slab
    for j in J[((m.lo[J] < hi) & (m.hi[J] > lo)).all(1)]:
        if j != i and int(j) not in skip:
            X = cutout(m, int(j), lo, hi) ^ disc
            if not X.is_empty(): P_.append((X, min(GRAZE, m.thin[j] / 2)))
    if met(put(m3.Manifold.cylinder(H_, rhead, rhead, 96) - core), P_): return False
    bar = lambda a: [m3.Manifold.cube((o, F_, H_)).translate((0, -F_ / 2, 0)).rotate((0, 0, a)), m3.Manifold.cube((min(4., L_), hand, H_)).translate((max(L_ - 4, 0), -hand / 2, 0)).rotate((0, 0, a))]
    def stuck(a):                                                              # the handle standing still at one angle: where it has no room, no swing over that angle has
        a %= 360
        if a not in hits: hits[a] = met(put(m3.Manifold.batch_boolean(bar(a), m3.OpType.Add)), P_)
        return hits[a]
    for a0 in ([float(first)] if first >= 0 else []) + [float(a) for a in range(0, 360, 5)]:
        if a0 % 5 == 0 and any(stuck(a0 + b) for b in range(0, int(need) + 1, 5)): continue
        A = np.linspace(a0, a0 + need, int(np.ceil(need / 3)) + 1); X = bar(a0) if not need else [m3.Manifold.batch_hull([u, v]) for p, q in zip(A, A[1:]) for u, v in zip(bar(p), bar(q))]      # 3 degrees at a time: the hull is .01 in off the arc at 30 in
        if not met(put(m3.Manifold.batch_boolean(X, m3.OpType.Add) - core), P_): return True
    return False
def occupied(m, i, J, c, z, u0, u1, R, g, skip):
    "picture of what stands within R of the axis between the heights u0 and u1"
    n = 2 * int(R / g) + 3; mask = np.zeros((n, n), np.bool_); flip = np.zeros((n, n), np.bool_); B = basis(z); mid = c + z * (u0 + u1) / 2; e = np.abs(B[0]) * R + np.abs(B[1]) * R + np.abs(z) * (u1 - u0) / 2; who = []
    for j in J[((m.lo[J] < mid + e) & (m.hi[J] > mid - e)).all(1)]:
        if j == i or j in skip: continue
        V = (m.W[m.vo[j]:m.vo[j + 1]] - c) @ B.T
        if V[:, 2].min() > u1 or V[:, 2].max() < u0: continue
        slab(V, m.F[m.fo[m.mesh[j]]:m.fo[m.mesh[j] + 1]], u0, u1, g, n, mask, flip); who.append(int(j))
    return mask, who
def tool(m, i, J):
    "None: no fastening. Else dict(ok, tool) or dict(ok=0, why, by)"
    S = m.S; kind = kindof(S, i)
    if not kind: return None
    q = spindle(m, i)
    if q is None: return dict(ok=-1, why='has no axis that can be found')
    c, z, r, h = q; J = np.asarray(J); near = J[((m.lo[J] < m.hi[i] + .1) & (m.hi[J] > m.lo[i] - .1)).all(1)] if len(J) else J; skip = set()
    rm = r.max(); top = h[r > .85 * rm]; a, b = top.min(), top.max()
    for j in near:                                                              # the bolt through this nut, the washer under it: they lie about the same axis, inside the tool
        W = m.W[m.vo[j]:m.vo[j + 1]] - c; k = W @ z; e = np.linalg.norm(W - k[:, None] * z, axis=1); mid = ((W.max(0) + W.min(0)) / 2); mid = mid - z * (mid @ z)
        if e.max() < 1.02 * rm and np.linalg.norm(mid) < .12 * rm: skip.add(int(j))
    def free(rad, u0, u1):
        g = max(.03, rad / 30); M_, who = occupied(m, i, J, c, z, u0, u1, rad + g, g, skip); n = M_.shape[0]; y, x = np.nonzero(M_)
        if not (np.hypot(x - n // 2, y - n // 2) * g < rad).any(): return True, who, 0
        import manifold3d as m3; B = basis(z); room = m3.Manifold.cylinder(u1 - u0, rad, rad, 64).transform(np.c_[B[0], np.cross(z, B[0]), z, c + z * u0]); bb = np.array(room.bounding_box()).reshape(2, 3)          # the squares are g wide: the solid cylinder has the last word
        for j in who:
            X = cutout(m, j, *bb) ^ room
            if not X.is_empty() and deep(X, w_ := min(GRAZE, m.thin[j] / 2), SOME) > w_: return False, who, 0
        return True, who, 1
    up = 1 if (b + a) >= (h.max() + h.min()) else -1; ends = [(up, b if up > 0 else a)]                                                         # the head's side
    def axial(rad, length, both=False):
        for s, e in (ends + [(-up, a if up > 0 else b)] if both else ends):
            lo_, hi_ = (e + .02, e + length) if s > 0 else (e - length, e - .02); ok, who, cut = free(rad, lo_, hi_)
            if ok: return True, [], cut
        return False, culprits(who, rad, lo_, hi_), 0
    def culprits(who, rad, u0, u1, rin=0.):                                     # those whose metal lies in the room that is wanted
        o = []; g = max(.03, rad / 30)
        for j in who:
            y, x = np.nonzero(occupied(m, i, np.array([j]), c, z, u0, u1, rad + g, g, skip)[0]); n = int((rad + g) / g) + 1; q = np.hypot(x - n, y - n) * g; k = int(((q < rad) & (q >= rin)).sum())
            if k: o.append((-k, j))
        return [j for _, j in sorted(o)][:4]
    cn = corners(m, i, c, z, r)
    if kind in ('nut', 'bolt') or (kind == 'screw' and cn):
        A = (1.414 if cn == 4 else 1.732) * rm; k = [np.interp(A, SPAN[:, 0], SPAN[:, t]) if A <= SPAN[-1, 0] else SPAN[-1, t] * A / SPAN[-1, 0] for t in range(5)]; held = kind == 'bolt' and f'{S.sub[i]}/{S.name[i]} nut' in getattr(S, 'by', {}); _, B_, H_, F_, L_ = k; g = max(.05, L_ / 160); who = []
        for u0 in ([a + .02, b - H_ - .02] if kind == 'nut' else [a + .02 if up > 0 else b - .02 - H_]):
            M_, w = occupied(m, i, J, c, z, u0, u0 + H_, L_, g, skip); y, x = np.nonzero(M_); n = M_.shape[0] // 2; q = np.hypot(x - n, y - n) * g; stop = 'its head' if ((q > rm + g) & (q < .48 * B_)).any() else 'its handle'; who = who or culprits(w, .48 * B_ if stop == 'its head' else L_, u0, u0 + H_, rm + g)
            f_ = swing(M_, g, rm + g, .48 * B_, F_, L_, 4., 0 if held else 30)
            if spanner(m, i, J, c, z, rm, u0, H_, .48 * B_, F_, L_, 4., 0 if held else 30, f_, skip): return dict(ok=1, tool='spanner', cut=int(f_ < 0))
            f_ = swing(M_, g, rm + g, rm + max(.16 * A, .1), F_, L_, 4., 0 if held else 60)
            if spanner(m, i, J, c, z, rm, u0, H_, rm + max(.16 * A, .1), F_, L_, 4., 0 if held else 60, f_, skip) and (x_ := axial(rm + max(.16 * A, .1), H_ + .3, kind == 'nut'))[0]: return dict(ok=1, tool='box spanner', cut=int(f_ < 0 or x_[2]))
        ok, w, cut = axial(rm + .1875, 10., kind == 'nut')
        return dict(ok=1, tool='socket', cut=cut) if ok else dict(ok=0, why=f'no room for a spanner {A:.2f} in across flats, {L_:.0f} in long ({stop} finds none), nor for a socket {2 * rm + .375:.1f} in wide', by=who[:4])
    if kind == 'rivet':                                                         # a snap head stands on its widest ring; the ring lies at one end of a countersunk one
        up_, dn = h.max() - b, a - h.min(); dome = lambda t: .05 * rm < t < .95 * rm; H2 = [(s, e) for s, e, t in ((1, b, up_), (-1, a, dn)) if dome(t)]
        if not H2: H2 = [(1, b)] if up_ <= dn else [(-1, a)]
        far = hammer(m, i)
        res = [[free(rm + .375, *((e + .06, e + n) if s > 0 else (e - n, e - .06))) for n in (far, 4.)] for s, e in H2]
        ok = res[0][0][0] if len(res) == 1 else (res[0][0][0] and res[1][1][0]) or (res[1][0][0] and res[0][1][0])          # snap on one head, holder-up on the other
        cut = 0 if not ok else res[0][0][2] if len(res) == 1 else min([max(res[p][0][2], res[1 - p][1][2]) for p in (0, 1) if res[p][0][0] and res[1 - p][1][0]])
        return dict(ok=1, tool='snap', cut=cut) if ok else dict(ok=0, why=f'no room for the snap and hammer: head and 3/8 in round it, {far:g} in long' + (' (or for the holder-up on the other head)' if len(res) > 1 else ''), by=sorted({j for (s_, e_), r_ in zip(H2, res) for n_, (o_, w_, _) in zip((far, 4.), r_) if not o_ for j in culprits(w_, rm + .375, *((e_ + .06, e_ + n_) if s_ > 0 else (e_ - n_, e_ - .06)))})[:8])
    rad, ln, nm = dict(screw=(rm, 8., 'screwdriver'), stud=(2 * rm, 6., 'stud box'), nail=(.5, 6., 'hammer'), tack=(.5, 6., 'hammer')).get(kind)
    ok, w, cut = axial(max(rad, .1), ln, kind == 'stud'); return dict(ok=1, tool=nm, cut=cut) if ok else dict(ok=0, why=f'no room for the {nm}, {2 * rad:.1f} in wide and {ln:.0f} in long', by=w)
def other_order(m, i, J, t, again=None):
    """no room: would there be, if what stands in the way came later? Only for bodies .15 in or more from the fastening: what it holds or goes through must be there. The fastening counts as blocked all the same; this only says where to look first"""
    out = []; 
    for _ in range(4):
        new = [int(j) for j in t.get('by', []) if j not in out]
        if not new or any(solid(m, i).min_gap(solid(m, j), .16) < .15 for j in new): return None
        out += new; t = (again or tool)(m, i, np.setdiff1d(J, out))
        if t['ok'] == 1: return out
    return None
def corners(m, i, c, z, r):
    "corners of the head: 6, 4, or 0 when it is round"
    W = m.W[m.vo[i]:m.vo[i + 1]] - c; B = basis(z); a = np.degrees(np.arctan2(W @ B[1], W @ B[0]))[r > .97 * r.max()]; a = np.sort(a); n = 1 + int((np.diff(a) > 3).sum()) - int(len(a) > 1 and a[0] + 360 - a[-1] < 3); return n if n in (4, 6) else 0
# ------------------------------------------------------------------ an end that is made in place: the shape before
MADE = """A rivet has one head when it goes in, and a stay riveted over is a plain bar; the other end is made in place. Such a piece goes in as it was BEFORE: the finished solid, with the made end
taken away and the shank going on instead, as long as holds the same metal. Nobody draws this shape: it is made from the piece's own finished solid, and it is accepted only if (is_before)
  the piece is called a rivet or a stay; it is round about one axis at the made end (a hexagon is not); that end is at most 1.1 shank diameters high and 2.2 wide;
  before and finished are the same metal below the made end; what is new lies within the shank's own circle beyond it; and it holds as much metal as the made end did, within 2 %.
Which end is made is not asked: with one made end both are tried, and the way in and the room for the tools must be there for the same one.
A rivet as drawn fills its hole, a cold one is 1/16 in thinner: the test asks for more room than there was.
Room: a rivet's snap goes round the head and stands on the plate, so its room begins there, .06 in clear. A stay is hammered over, and hammer and bar stand on its end: their room begins at the tip.
Going out, the made end comes off first (chipped, or drilled and punched), and the same body goes out by the same way. That the end can be cut off is not tested apart from the room for the tools."""
MADE_NAME = re.compile(r'(rivet|staybolt|stay|stay body)s?(,.*)?$|riveted over', re.I)          # the piece itself, not its nut, cap, washer or sleeve
def upright(V, F, c, z):
    "the closed solid with its axis stood up on z and its middle at 0"
    import manifold3d as m3; B = basis(z); return m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray((V - c) @ B.T, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
def above(q, h, up=True):
    n = (0., 0., 1.) if up else (0., 0., -1.); return q.trim_by_plane(n, h if up else -h)
def is_before(fin, bef, h, up, rs):
    """may `bef` stand for `fin` before its end beyond height h was made? '' or the reason why not. Both upright, up: the made end is the upper one; rs: radius of the shank. Judges the two solids alone, whoever made them"""
    v = fin.volume(); lost, new = fin - bef, bef - fin; tol = 1e-4 * v + 1e-6; end = above(fin, h, up)
    if end.is_empty(): return 'there is no metal beyond that height'
    b = end.bounding_box(); high = (b[5] - h) if up else (h - b[2]); P_ = end.to_mesh().vert_properties[:, :2]; wide = float(np.hypot(*P_.T).max())
    if high > 2.2 * rs: return f'the made end is {high:.2f} in high on a shank {2 * rs:.2f} thick'
    if wide > 2.2 * rs: return f'the made end is {2 * wide:.2f} in wide on a shank {2 * rs:.2f} thick'
    hs = np.linspace(h, h + high if up else h - high, 9)[1:-1]
    Q = max((fin.slice(float(t)) for t in hs), key=lambda q: q.area()); X = np.concatenate(Q.to_polygons())                                   # where it is widest; hammered heads are lumpy above that
    if Q.hull().area() < .88 * np.pi * np.hypot(*X.T).max() ** 2: return 'the made end is not round'
    if above(lost, h, not up).volume() > tol: return 'metal is missing that does not belong to the made end'
    if above(new, h, not up).volume() > tol: return 'metal is added below the made end'
    if not new.is_empty() and np.hypot(*new.to_mesh().vert_properties[:, :2].T).max() > 1.01 * rs + 1e-4: return 'the bar beyond is thicker than the shank'
    if abs(bef.volume() - v) > .02 * end.volume() + tol: return f'the bar holds {bef.volume() - v:+.4f} cu in more metal than the made end'
    if len(bef.decompose()) != 1: return 'it falls into several pieces'
    return ''
PIN = """A split pin is drawn with a leg spread, but goes in with both legs straight. It is judged by that shape, which nobody draws: it is made from the finished solid, and only if (make_pin, pin_before)
  the solid is, but for 1 % of its metal, the split pin of dense/kit.py in some size: eye, two half round legs, flat to flat, together one round, one of them bent away. Anything else called split pin or cotter is not guessed at;
  above the bend the two shapes are the same metal; the straightened leg lies within its own section drawn on; and it holds as much metal as the bent one did, within 2 % of the leg.
Room, in inches, ASSUMED: nothing stands between the straight leg and the spread one (the hull of both); at the spread end, straight on or up to 45 degrees to one side, pliers or a light hammer 1 wide and 3 long, and behind them the hand, 4 wide up to 8; at the eye the same, straight on or
to one side, for it is held there going in and drawn there coming out. Going out, the leg is straightened first; then the pin is drawn out by the eye in the same shape."""
def make_pin(V, F):
    "(axis towards the eye, spread end, eye end, V, F) of the split pin before it was spread, all in the frame of the mesh; or the reason why it cannot be made"
    import manifold3d as m3, itertools, kit
    fin = m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))
    if fin.volume() < 0: return 'it is inside out'
    c = (V.max(0) + V.min(0)) / 2; e = np.ptp(V, axis=0); d, L = float(e.min()), float(e.max()); d *= d / float(np.ptp(np.array(kit.cotter(d, 10 * d).bounding_box()).reshape(2, 3), axis=0).min()); long_ = lambda l: (lambda b: b[4] - b[1])(kit.cotter(d, l).bounding_box()); a, b = .2 * L, 1.2 * L; no = 'it is not drawn as the split pin of dense/kit.py, so nothing is guessed about it'
    if long_(a) > L or long_(b) < L: return no
    for _ in range(40): t = (a + b) / 2; a, b = (t, b) if long_(t) < L else (a, t)
    l = (a + b) / 2; K = kit.cotter(d, l); bb = np.array(K.bounding_box()).reshape(2, 3); kc = bb.mean(0)
    if abs(K.volume() - fin.volume()) > .01 * fin.volume() or abs(np.sort(bb[1] - bb[0]) - np.sort(e)).max() > .01: return no
    for q in itertools.permutations(range(3)):                                 # it may have been turned before it was placed
        for sg in itertools.product((1, -1), repeat=3):
            R = np.zeros((3, 3)); R[range(3), q] = sg
            if np.linalg.det(R) < 0 or abs(abs(R) @ (bb[1] - bb[0]) - e).max() > .01: continue
            A = np.c_[R, c - R @ kc]; Q = K.transform(A)
            if (fin - Q).volume() + (Q - fin).volume() < .01 * fin.volume(): break
        else: continue
        break
    else: return no
    q = fin.transform(np.c_[R.T, -R.T @ A[:, 3]]); h = -.45 * l; S_ = pin_legs(q, h)                          # as kit draws it: the eye at +y, the leg at +z bent
    if S_ is None: return no
    A_, end = S_; v = pin_part(q, h, True).volume(); g = v / A_.area()                                         # the same metal, straight on
    leg = A_.extrude(g + .01).transform(np.array([[1, 0, 0, 0], [0, 0, -1, h + .01], [0, 1, 0, 0]], float)); bef = q - pin_part(q, h, True) + leg; why = pin_before(q, bef, h)
    if why: return why
    fan = m3.Manifold.batch_hull([pin_part(q, h, True), pin_part(bef, h, True)]).transform(A); M_ = bef.transform(A).to_mesh(); out = lambda y: A @ np.array([0, y, 0, 1.]); return R @ np.array([0, 1., 0]), out(min(h - g, end)), out(bb[1][1]), np.array(M_.vert_properties[:, :3], np.float32), np.array(M_.tri_verts, np.int32), np.array(fan.to_mesh().vert_properties[:, :3], float), d
def owners():
    "{file: owner} from the crew's list"
    own = {}; f = os.path.expanduser('~/render/fit/OWNERS.txt')
    for l in (open(f) if os.path.exists(f) else ()):
        q = re.match(r'=+ (.+?) \((.+?)\)', l)
        if q: own.update({t.strip(): q[1] for t in q[2].split(',')})
    return own
LEG = 1.5                                                                        # of d: less leg than this outside the hole is reported (asked for by the lead; it is a list, no verdict)
def leg_out(m, i, r, J):
    """(length of the straight leg from the mouth of its hole to its end, the piece the mouth is in), or (None, None) if there is no hole. Round the pin a ring is laid, from its own skin out to d from the axis. At a height where one piece
    fills half of this ring or more the pin is still in its hole; the last such height towards the spread end is the mouth, found to .01 in. A slot in a castle nut fills half as a rule, so it counts as hole; a wall on one side does not"""
    import manifold3d as m3; T = m.S.T[i]; at = lambda p: T[:3, :3] @ p + T[:3, 3]; d = r[6]; tip, eye = at(r[1]), at(r[2]); z = (eye - tip) / np.linalg.norm(eye - tip); B = basis(z); X_ = np.c_[B[0], np.cross(z, B[0]), z, tip]
    L = np.linalg.norm(eye - tip) - 2 * d; w = .475 * d; q = (m3.Manifold.cylinder(L, d, d, 48) - m3.Manifold.cylinder(L, w, w, 48)); full = q.volume() / L; q = q.transform(X_); inv = np.c_[X_[:, :3].T, -X_[:, :3].T @ tip]; b = np.array(q.bounding_box()); best = None, None
    for j in J[((m.lo[J] < b[3:]) & (m.hi[J] > b[:3])).all(1)]:
        X = q ^ solid(m, int(j))
        if X.is_empty(): continue
        X = X.transform(inv); u = X.bounding_box()[2]
        for h in np.arange(max(u, 0) + .005, min(X.bounding_box()[5], L), .01):
            if X.slice(float(h)).area() >= .5 * full:
                if best[0] is None or h - .005 < best[0]: best = max(0., float(h) - .005), f'{m.S.sub[j]}/{m.S.name[j]}'
                break
    return best
def pins_list(only, m, say=print):
    "split pins in their places: which cut into a neighbour, as drawn or with straight legs. By owner. Judged like everything else: more than a film, see graze. The order is not asked, nor the way in; every other piece counts, also one that comes later"
    import manifold3d as m3; S = m.S; own = owners(); want = {t.strip() for q in only or () for t in q.split(',')}; memo = {}; J = np.arange(m.n); C_ = collections.OrderedDict(); g = {}; short = {}; none = collections.Counter()
    for i in (i for i in range(m.n) if SPLIT.search(S.name[i].lower()) and (not want or S.sub[i] in want)):
        k = int(m.mesh[i]); o = own.get(S.sub[i], 'NO OWNER NAMED'); c = C_.setdefault(o, collections.Counter()); c['pins'] += 1
        if k not in memo: memo[k] = make_pin(S.P[k]['V'].astype(float), S.P[k]['F']) if rigid(S.T[i]) else 'it is stretched as it is placed'
        r = memo[k]; T = S.T[i]; Q = [('as drawn', solid(m, i))]; hit = {}
        if isinstance(r, str): none[S.id[i].rsplit('#', 1)[0] + ': ' + r] += 1
        else: Q.append(('straight', m3.Manifold(m3.Mesh(vert_properties=(r[3] @ T[:3, :3].T + T[:3, 3]).astype(np.float32), tri_verts=r[4].astype(np.uint32)))))
        for nm, q in Q:
            b = np.array(q.bounding_box())
            for j in J[((m.lo < b[3:]) & (m.hi > b[:3])).all(1) & (J != i)]:
                X = q ^ solid(m, int(j)); w = limits(m, i, int(j))
                if not X.is_empty() and deep(X, *w) > w[0]: hit.setdefault(nm, {})[f'{S.sub[j]}/{S.name[j]}'] = X.volume()
        if not isinstance(r, str):
            ln, into = leg_out(m, i, r, J[J != i]); c['short'] += ln is not None and ln < LEG * r[6] - 1e-6; c['no hole'] += ln is None
            if ln is None or ln < LEG * r[6] - 1e-6: short.setdefault((o, S.id[i].rsplit('#', 1)[0], round(r[6], 3), into), []).append((99. if ln is None else ln, int(S.id[i].rsplit('#', 1)[1]), tuple(np.round(S.T[i][:3, :3] @ r[1] + S.T[i][:3, 3], 1))))
        c['cut as drawn'] += 'as drawn' in hit; c['cut only when straight'] += 'straight' in hit and 'as drawn' not in hit; half = isinstance(r, str) and not hit; c['not tried straight'] += half; c['cut nothing'] += not hit and not half
        if hit: q = g.setdefault((o, S.id[i].rsplit('#', 1)[0], tuple(hit), tuple(sorted({x for v in hit.values() for x in v}))), [0, 0.]); q[0] += 1; q[1] = max(q[1], *(x for v in hit.values() for x in v.values()))
    t = sum(C_.values(), collections.Counter()); line = lambda c: f'{c["pins"]} pins: {c["cut nothing"]} cut nothing, straight or as drawn; {c["cut as drawn"]} cut a neighbour as drawn, {c["cut only when straight"]} only with straight legs; {c["not tried straight"]} cut nothing as drawn but could not be made straight: NOT TESTED so. {c["short"]} have less than {LEG} d of leg outside the hole, {c["no hole"]} go through no hole'
    say(f'SPLIT PINS in their places   {line(t)}')
    for o, c in C_.items():
        say(f'\n======== {o}: {line(c)}')
        for (o_, a, how, by), (n, v) in sorted(g.items(), key=lambda q: -q[1][0]):
            if o_ == o: say(f'{n:5d}  {a} | {" and ".join(how)} | into {", ".join(by)} | most {v:.4f} cu in')
        for (o_, a, d, into), v in sorted(short.items(), key=lambda q: str(q[0])):
            for ln, n, p in sorted(v):
                if o_ == o: say(f'  LEG  {a}#{n}, d {d}, its straight end at x {p[0]:.1f} y {p[1]:.1f} z {p[2]:.1f}: ' + ('no hole found round it' if into is None else f'{ln:.2f} in outside the hole in {into}, {ln / d:.1f} d'))
    for a, n in none.items(): say(f'NOT MADE STRAIGHT {n} x {a}')
    return t
def pin_part(q, h, bent):
    "what lies beyond y = h of the leg that is bent (z > 0) or of the other"
    return q.trim_by_plane((0., -1., 0.), -h).trim_by_plane((0., 0., 1. if bent else -1.), 0.)
def pin_legs(q, h):
    "(section of the leg at z > 0 at height h, how far the other leg reaches); None if there are not two half round legs, flat to flat, that make one round. The section is drawn in x and z"
    import manifold3d as m3; s_ = q.transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]], float)).slice(-h); o = []; R_ = np.hypot(*np.concatenate(s_.to_polygons()).T).max() if s_.area() > 0 else 0
    for k in (1, -1):
        w = s_ ^ m3.CrossSection.square((200, 100), True).translate((0, 50 * k)); a = w.area(); D_ = [x for x in w.decompose() if x.area() > 1e-4 * a]          # no slivers where the legs touch
        if len(D_) != 1 or not .9 < D_[0].area() / (np.pi / 2 * R_ ** 2) < 1.001: return None                                                          # a many-sided half round about the axis of the pin; two full rounds side by side fill half as much
        o.append(D_[0])
    if abs(o[0].area() - o[1].area()) > .02 * o[0].area(): return None
    return o[0], float(pin_part(q, h, False).bounding_box()[1])
def pin_before(fin, bef, h):
    "may `bef` stand for the split pin `fin` before its leg was bent below y = h? '' or the reason why not. Judges the two solids alone, both as kit draws them"
    v = fin.volume(); tol = 1e-4 * v + 1e-6; up = lambda q: q.trim_by_plane((0., 1., 0.), h); leg = pin_part(fin, h, True); g = pin_legs(fin, h); f = pin_legs(bef, h)
    if g is None or f is None: return 'there are not two half round legs that make one round'
    if up(fin - bef).volume() > tol: return 'metal is missing that does not belong to the bent end'
    if up(bef - fin).volume() > tol: return 'metal is added above the bent end'
    if (pin_part(bef, h, False) - fin).volume() + (pin_part(fin, h, False) - bef).volume() > tol: return 'the other leg was changed'
    new = pin_part(bef, h, True); A_ = g[0]
    if new.is_empty(): return 'the leg is cut off'
    far = -new.bounding_box()[1] + h + 1; bar = A_.offset(.002 * np.sqrt(A_.area())).extrude(far).transform(np.array([[1, 0, 0, 0], [0, 0, -1, h + .001], [0, 1, 0, 0]], float))
    if (new - bar).volume() > tol: return 'the leg is not straight, or thicker than it was'
    if abs(new.volume() - leg.volume()) > .02 * leg.volume() + tol: return f'the straight leg holds {new.volume() - leg.volume():+.4f} cu in more metal than the bent one'
    return '' if len(bef.decompose()) == 1 else 'it falls into several pieces'
def pin_room(m, i, J, ring):
    "room to spread the legs, and to hold the eye"
    import manifold3d as m3; T = m.S.T[i]; z = T[:3, :3] @ ring['pin']; z /= np.linalg.norm(z); bad = []; by = []; B = basis(z); G['let'] = 0; soft = 0
    for what, at, s in (('to spread its legs', ring['spread'], -1), ('to hold it by the eye', ring['eye'], 1)):
        c = T[:3, :3] @ at + T[:3, 3]; worst = None
        for t, f in [(0, 0)] + [(t, f) for t in (22.5, 45) for f in range(0, 360, 45)]:
            t, f = np.radians(t), np.radians(f); u = s * z * np.cos(t) + np.sin(t) * (B[0] * np.cos(f) + B[1] * np.sin(f)); G['let'] = 0; q = clear(m, i, J, c, u, .5, .1, 3.) or clear(m, i, J, c, u, 2., 3., 8.)
            if not q: soft |= G['let']; break
            if worst is None or len(q) < len(worst): worst = q
        else: bad.append(f'no room {what}: pliers or a light hammer 1 in wide and 3 long, and the hand behind it'); by += [j for j in worst if j not in by]
    fan = m3.Manifold.hull_points(ring['fan'] @ T[:3, :3].T + T[:3, 3]); lo, hi = np.array(fan.bounding_box()).reshape(2, 3); hit = []
    for j in J[((m.lo[J] < hi) & (m.hi[J] > lo)).all(1)]:                       # the leg goes from straight to spread through this room
        X = cutout(m, int(j), lo, hi) ^ fan; w = limits(m, i, int(j))
        if not X.is_empty() and deep(X, *w) > w[0]: hit.append(int(j))
    if hit: bad.append('something stands between the straight leg and the spread one'); by += [j for j in hit if j not in by]
    return dict(ok=1, tool='pliers', cut=soft) if not bad else dict(ok=0, why='; '.join(bad), by=by[:8])
def head_at(q, lo, hi, up):
    "where the shank ends under the head at one end: the first plain stretch from the tip, within three radii of it, that has something wider beyond it. None if there is none"
    P_ = q.to_mesh().vert_properties; far = min(3.2 * float(np.hypot(P_[:, 0], P_[:, 1]).max()), hi - lo); n = 64; st = far / n; at = lambda t: (hi - t) if up else (lo + t)
    A = np.array([q.slice(float(at((k + .5) * st))).area() for k in range(n)]); need = max(3, int(np.ceil(.3 * np.sqrt(max(A.max(), 1e-9) / np.pi) / st / 2))); best = None; plain = False; k = 0
    while k < n:                                                                # runs of one thickness
        e = k
        while e + 1 < n and abs(A[e + 1] - A[k]) < .012 * A[k]: e += 1
        if e - k + 1 >= need and A[k] > 0:
            plain = True
            if k and A[:k].max() >= 1.06 * A[k]: best = A[k], k; break
        k = e + 1
    if best is None: return None if plain else 'its shank is not a plain bar near that end'
    a, k = best
    x, y = (k + .5) * st, (k - .5) * st
    for _ in range(16): t = (x + y) / 2; x, y = (t, y) if abs(q.slice(float(at(t))).area() - a) < .012 * a else (x, t)
    return float(at(x))
def make_before(V, F, c, z, every):
    """from the finished mesh (V, F) with axis c, z: [(made ends, up True / down False, V, F)], or the reason why there is none. every: all ends with a head were made in place (a stay), else one of them (a rivet)"""
    q = upright(V, F, c, z); bb = q.bounding_box(); lo, hi = bb[2], bb[5]; cut = {up: head_at(q, lo, hi, up) for up in (True, False)}; no = [x for x in cut.values() if isinstance(x, str)]; heads = tuple(u for u in cut if isinstance(cut[u], float))
    if not heads: return no[0] if no else 'it has no head'
    if len(heads) == 2 and cut[True] <= cut[False]: return 'its shank is not a plain bar near that end'
    o = []; why = ''
    for made in ([heads] if every else [(u,) for u in heads]):
        b = q
        for up in made:
            h = cut[up]; end = above(b, h, up); S_ = b.slice(h - .01 if up else h + .01); rs = float(np.hypot(*np.concatenate(S_.to_polygons()).T).max()); e = end.volume() / S_.area(); f = b; b = above(b, h, not up) + S_.extrude(e + .01).translate((0, 0, h - .01 if up else h - e)); why = is_before(f, b, h, up, rs)
            if why: break
        if why: continue
        g = b.to_mesh(); B = basis(z); o.append((made, (np.array(g.vert_properties[:, :3], float) @ B + c).astype(np.float32), np.array(g.tri_verts, np.int32)))
    if not o: return why
    P_ = q.to_mesh().vert_properties; r = np.hypot(P_[:, 0], P_[:, 1]); ring = {}
    for up in (True, False):                                                    # where each end bears: the outermost ring of its head, or the tip of the bar
        e = (P_[:, 2] >= cut[up] - 1e-4 if up else P_[:, 2] <= cut[up] + 1e-4) if up in heads else np.ones(len(r), bool); w = e & (r > .97 * r[e].max()); ring[up] = (float(P_[w, 2].max() if up else P_[w, 2].min()) if up in heads else hi if up else lo, float(r[e].max()), hi if up else lo)
    return o, ring
RIVET = re.compile(r'\brivet(s\b|\b)(?! (nut|washer|hole))', re.I)
def only_head(m, i):
    "is piece i, a rivet by name, only a head: one hump, no higher than it is wide, with no shank drawn?"
    if not RIVET.search(m.S.name[i]): return False
    k = int(m.mesh[i])
    if ('head', k) not in m.dirs:
        p = m.S.P[k]; r = spindle(m, i) is not None
        if r:
            q = upright(p['V'].astype(float), p['F'], *m.dirs['ax', k]); b = q.bounding_box(); A = np.array([q.slice(float(h)).area() for h in np.linspace(b[2], b[5], 42)[1:-1]]); t = int(A.argmax()); d = np.diff(A); tol = .02 * A.max()
            thin = (A < .55 * A.max()) & (np.r_[abs(d), 1e9] < .004 * A.max())                                                       # a shank, however short, is a plain stretch clearly thinner than the head
            r = bool(b[5] - b[2] <= 2.05 * np.sqrt(A.max() / np.pi) and (d[:t] > -tol).all() and (d[t:] < tol).all() and thin.sum() < 4)
        m.dirs['head', k] = r
    return m.dirs['head', k]
def made_here(m, O, pick=None):
    "for every rivet or stay whose step makes an end in place: its shapes before, added to the machine as bodies of their own. {piece: [(made ends, body)] or the reason why none}, {piece: where its ends bear}"""
    out = {}; ring = {}; memo = {}; new = []; S = m.S
    for n, s in enumerate(O['steps']):
        if pick and not pick(s): continue
        both = (s.get('made') or {}).get('ends') == 'both'
        for i in (i for q in s['moves'] for i in q.get('ix', [])):
            k = int(m.mesh[i])
            if SPLIT.search(S.name[i].lower()):
                if ('pin', k) not in memo: memo['pin', k] = make_pin(S.P[k]['V'].astype(float), S.P[k]['F']) if rigid(S.T[i]) else 'it is stretched as it is placed'
                r = memo['pin', k]
                if isinstance(r, str): out[i] = r; continue
                T = S.T[i]; ring[i] = dict(pin=r[0], spread=r[1], eye=r[2], fan=r[5]); m.dirs['pin', k] = r[0]; m.dirs.pop(k, None); out[i] = [('legs', m.n + len(new))]; new.append((i, (r[3] @ T[:3, :3].T + T[:3, 3]).astype(np.float32), r[4], ('pin', k))); continue
            if (s['how'] != 'hot rivet' and not s.get('made')) or not MADE_NAME.search(S.name[i]): continue
            if (k, both) not in memo:
                p = S.P[k]; memo[k, both] = 'it has no axis' if spindle(m, i) is None else make_before(p['V'].astype(float), p['F'], *m.dirs['ax', k], both)
            r = memo[k, both]
            if isinstance(r, str): out[i] = r; continue
            T = S.T[i]; a_ = T[:3, :3] @ m.dirs['ax', k][1]; up_ = float(np.linalg.norm(a_)); out_ = float(np.sqrt(abs(np.linalg.det(T[:3, :3])) / up_)); ring[i] = {u: (h * up_, w * out_, t * up_) for u, (h, w, t) in r[1].items()}; out[i] = []          # some pieces share one drawn shape and are stretched to length as they are placed
            for made, V, F in r[0]: out[i].append((made, m.n + len(new))); new.append((i, (V @ T[:3, :3].T + T[:3, 3]).astype(np.float32), F, (k, both, made)))
    if new:
        kinds = {}; Fs = []; a0 = len(m.fo) - 1
        for _, _, F, k in new:
            if k not in kinds: kinds[k] = a0 + len(Fs); Fs.append(F)
        m.org = {m.n + a: i for a, (i, *_) in enumerate(new)}; m.mesh = np.r_[m.mesh, [kinds[k] for *_, k in new]].astype(np.int64); m.fo = np.r_[m.fo, m.fo[-1] + np.cumsum([len(F) for F in Fs])].astype(np.int64); m.F = np.concatenate([m.F, *Fs]).astype(np.int32); m.vo = np.r_[m.vo, m.vo[-1] + np.cumsum([len(V) for _, V, _, _ in new])].astype(np.int64)
        m.W = np.concatenate([m.W] + [V for _, V, _, _ in new]).astype(np.float32); m.thin = np.r_[m.thin, [m.thin[i] for i, *_ in new]]; m.lo = np.r_[m.lo, [V.min(0) for _, V, _, _ in new]].astype(float); m.hi = np.r_[m.hi, [V.max(0) for _, V, _, _ in new]].astype(float)
    return out, ring
def clear(m, i, J, c, z, rad, u0, u1):
    "what stands in the round room of radius rad between the heights u0 and u1 on the axis; exact solids, a film as defined under graze does not count"
    import manifold3d as m3; B = basis(z); room = m3.Manifold.cylinder(u1 - u0, rad, rad, 64).transform(np.c_[B[0], np.cross(z, B[0]), z, c + z * u0]); lo, hi = np.array(room.bounding_box()).reshape(2, 3); o = []
    for j in J[((m.lo[J] < hi) & (m.hi[J] > lo)).all(1)]:
        X = cutout(m, int(j), lo, hi) ^ room
        if X.is_empty(): continue
        w = min(GRAZE, m.thin[j] / 2)
        if deep(X, w, SOME) > w: o.append((-X.volume(), int(j)))
        elif X.volume() > 1e-6: G['let'] = 1                                   # a film was let through
    return [j for _, j in sorted(o)]
def make_room(m, i, J, ring, made, spec):
    """room to make the ends `made`: at a made end the snap or hammer and, behind it, the hand; at the other end the bar or dolly that holds against it. When both ends are made, one after the other, each end needs both"""
    if 'pin' in ring: return pin_room(m, i, J, ring)
    c, z, _, _ = spindle(m, i); bad = []; by = []; G['let'] = 0
    for up in (True, False):
        h, r, tip = ring[up]
        if not RIVET.search(m.S.name[i]): h = tip                                # hammered over, no snap goes round it: hammer and bar stand on the end itself
        for what in (('drive',) if up in made else ()) + (('hold',) if up not in made or len(made) == 2 else ()):
            w, l = (spec or {}).get(what) or (2 * r + .75, hammer(m, i) if what == 'drive' else 4.); parts = [(w / 2, .06, l)] + ([(max(w / 2, 2.), l - 4, l)] if what == 'drive' and l > 4.1 else [])
            for rad, a, b in parts:
                q = clear(m, i, J, c, z, rad, *((h + a, h + b) if up else (h - b, h - a)))
                if q: bad.append(f'no room for {"the tool that makes the end" if what == "drive" and rad == w / 2 else "the hand behind it" if what == "drive" else "what holds against it"}, {2 * rad:.1f} in wide and {b:g} in long'); by += [j for j in q if j not in by]
    return dict(ok=1, tool='snap', cut=G['let']) if not bad else dict(ok=0, why='; '.join(dict.fromkeys(bad)), by=by[:8])
# ------------------------------------------------------------------ backwards, on the solids
BACK = """The moves are straight slides of rigid bodies, so sliding out along the declared way reversed meets the same metal as sliding in: by itself that proves nothing new.
What is new is this. (1) It starts from the FINISHED engine as it lies in dense/out, so pieces that no step brings are there and stand in the way; the forward run cannot see them. (Not in a run with --only: there the other sections may still be unwritten.)
(2) It is another method: no rays; the two closed solids are intersected exactly (manifold3d) with the body moved out by steps, so the two methods check each other.
(3) A bench leaves whole, past everything the finished engine still holds, and is taken apart afterwards by its own steps reversed; pieces of one step, which arrive one by one, leave one by one in
the reverse order: the last of a ring first. (4) An end made in place is cut off first; then the piece goes out as it came, in its shape before. A cotter is straightened, lagging and brick are broken out.
Between two steps of the slide the solids are not looked at: a step is at most 1/8 in for the first inch, and later at most a quarter of the shorter of the two bodies along the way or 1/2 in, whichever is less."""
def steps_of(t0, t1, size):
    o = []; t = t0
    while t < t1 and len(o) < 20000: o.append(t); t += .125 if t < 1 else max(.125, min(.5, size / 4))
    return o + [t1 - 1e-3]
def solid_way(m, I, J, out, most=3, least=None, some=None):
    "slides the solids of I along the legs `out`; gives [(piece of I, piece of J, distance out, volume shared, mean thickness of what is shared)] and the number of cuts"
    bad = []; cuts = 0; off = np.zeros(3)
    for d, L in out:
        d = np.array(d); lo, hi = m.lo[I] + off, m.hi[I] + off; end = 2000. if L < 0 else L; A, Z = np.minimum(lo, lo + d * end).min(0), np.maximum(hi, hi + d * end).max(0); near = J[((m.lo[J] < Z) & (m.hi[J] > A)).all(1)]
        for u, i in enumerate(I):
            with np.errstate(divide='ignore', invalid='ignore'): a = (m.lo[near] - hi[u]) / d; b = (m.hi[near] - lo[u]) / d
            still = abs(d) < 1e-9; t0 = np.where(still, -np.inf, np.minimum(a, b)).max(1); t1 = np.where(still, np.inf, np.maximum(a, b)).min(1); side = (((m.lo[near] < hi[u]) & (m.hi[near] > lo[u])) | ~still).all(1); on = side & (np.maximum(t0, 0) < np.minimum(t1, end) - 1e-3)
            for j, p, q in zip(near[on], np.maximum(t0[on], 0), np.minimum(t1[on], end)):
                size = min(float(abs(d) @ (hi[u] - lo[u])), float(abs(d) @ (m.hi[j] - m.lo[j]))); worst = None; sj = solid(m, int(j)); si = solid(m, int(i)); le, so = limits(m, int(i), int(j)); le = le if least is None else least; so = so if some is None else some
                T_ = steps_of(p, q, size)
                if len(T_) > 3 and len(m.F[m.fo[m.mesh[j]]:m.fo[m.mesh[j] + 1]]) > 400:     # many cuts by one big piece: only the part of it along the way
                    import manifold3d as m3; a_, b_ = m.lo[i] + off, m.hi[i] + off; a_, b_ = np.minimum(a_ + d * p, a_ + d * q) - .01, np.maximum(b_ + d * p, b_ + d * q) + .01; sj = sj ^ m3.Manifold.cube(tuple(b_ - a_)).translate(tuple(a_))
                    if sj.is_empty(): continue
                for t in T_:
                    v = off + d * t; X = si.translate(tuple(v)) ^ sj; cuts += 1
                    if X.is_empty(): continue
                    vol = X.volume(); th = deep(X, le, so)
                    if vol > so and (worst is None or th > worst[4]): worst = (int(i), int(j), round(float(t), 3), round(vol, 4), round(th, 4))
                    if worst and worst[4] > 2 * le: break
                if worst and worst[4] > le:
                    bad.append(worst)
                    if len(bad) >= most: return bad, cuts
        off = off + d * (0 if L < 0 else L)
    return bad, cuts
def back_work(c):
    m = G['m']; o = []
    for k in c:
        q = G['M'][k]; I = np.array(([q['as']] + q['I'][1:]) if 'as' in q else q['I'], np.int64); B = G['B'][q['bench']]; J = B[:q['at']]
        if q['bench'] == '' and len(G['never']): J = np.concatenate([J, G['never']])
        b, n = solid_way(m, I, J, q['out']); o.append((k, [(m.org.get(x[0], x[0]), *x[1:]) for x in b], n))
    return o
def backward(m, M, R, never, jobs, sample=None, seed=1):
    "R: moves that the forward run proved. Runs them last first, on solids"
    G['never'] = np.array(never, np.int64); K = [k for k, q in enumerate(M) if q.get('state') == 'proven' and q.get('out')][::-1]; pick_ = set(q['n'] * 10**7 + q['at'] for q in R); K = [k for k in K if M[k]['n'] * 10**7 + M[k]['at'] in pick_]; allk = len(K)
    if sample is not None and sample < len(K): b = [k for k in K if M[k]['name']]; s_ = [k for k in K if not M[k]['name']]; K = b + [s_[i] for i in sorted(np.random.default_rng(seed).permutation(len(s_))[:sample])]
    C = [K[a:a + 20] for a in range(0, len(K), 20)]; bad = {}; cuts = 0
    if not K: return dict(tried=0, of=allk, cuts=0, bad={})
    if jobs > 1 and len(C) > 1:
        with mp.get_context('fork').Pool(jobs) as pool: Q = [x for r in pool.imap_unordered(back_work, C) for x in r]
    else: Q = [x for c in C for x in back_work(c)]
    for k, b, n in Q:
        cuts += n
        if b: bad[k] = b
    return dict(tried=len(K), of=allk, cuts=cuts, bad=bad)
# ------------------------------------------------------------------ pieces that share space when the engine stands finished
def share_work(c):
    m = G['m']; o = []
    for i, j in c:
        X = solid(m, int(i)) ^ solid(m, int(j))
        if not X.is_empty():
            v = X.volume()
            if v > .0001: o.append((int(i), int(j), round(v, 4), 2 * v / X.surface_area()))
    return o
def shares(m, jobs, only=None):
    """pairs that share more than .0001 cu in and that no rule of dense/joints.json declares; and the number that are declared.
    fitup.py has cut every joint it accepted, so what still shares is either refused by it or drawn since. A rule counts only within its own limits (deep, most); the rule for any two pieces only up to its .012 in."""
    o = np.argsort(m.lo[:m.n, 0]); lo, hi = m.lo[o], m.hi[o]; P = near_pairs(lo, hi); P = np.sort(o[P], axis=1); P = P[(P[:, 0] % 64).argsort(kind='stable')]; P = P[np.lexsort((P[:, 1], P[:, 0]))]
    if only is not None: P = P[only[P[:, 0]] | only[P[:, 1]]]
    C = [P[a:a + 400] for a in range(0, len(P), 400)]
    with mp.get_context('fork').Pool(jobs) as pool: R = [x for r in pool.imap_unordered(share_work, C) for x in r]
    f = os.path.join(DENSE, 'joints.json'); J = json.load(open(f)) if os.path.exists(f) else {}; memo = {}; k = lambda i: m.S.id[i].split('#')[0]; fit = fnmatch.fnmatchcase
    def rules(a, b):                                                          # by the name only; what the rule measures is asked below
        if (a, b) not in memo: memo[a, b] = [q for q in J.get('joints', []) if any(fit(x, q['a']) and fit(y, q['b']) for x, y in ((a, b), (b, a))) and not (q.get('same') and a.split('/')[0] != b.split('/')[0]) and not any(fit(x, t) for x in (a, b) for t in q.get('but', []))]
        return memo[a, b]
    import finish
    def said(i, j, v, th):
        if finish.lies(k(i), k(j)) or finish.lies(k(j), k(i)): return True          # finish in the skin of a piece it may lie on, as strict.py has it
        for q in rules(k(i), k(j)):
            deep = q.get('deep', J['kinds'].get(q['kind'], {}).get('deep')); blanket = not q['a'].strip('*/') and not q['b'].strip('*/')
            if v <= q.get('most', np.inf) and th <= (deep if deep is not None else 0 if blanket else np.inf): return True
        return False
    un = [r[:3] for r in R if not said(*r)]; return un, len(R) - len(un), len(P)
@nb.njit(cache=True)
def near_pairs(lo, hi):
    n = 0; o = np.empty((1 << 16, 2), np.int64)
    for a in range(len(lo)):
        for b in range(a + 1, len(lo)):
            if lo[b, 0] > hi[a, 0] - .001: break
            if lo[b, 1] < hi[a, 1] - .001 and hi[b, 1] > lo[a, 1] + .001 and lo[b, 2] < hi[a, 2] - .001 and hi[b, 2] > lo[a, 2] + .001:
                if n == len(o): p = np.empty((2 * n, 2), np.int64); p[:n] = o; o = p
                o[n] = a, b; n += 1
    return o[:n]
# ------------------------------------------------------------------ what hangs in the air while the order is played: hangcheck.py
def hanging(m, O, M, jobs, only=None):
    """a body may touch something and hang all the same, because that hangs too, or be held by a crane for ever. hangcheck.py measures every contact between the finished solids once and plays the order;
    here its verdicts are counted: hangs, late, no end (all three are faults) and held to its end. {'count': bodies by verdict, 'rows': [...]}"""
    import hangcheck as hc; hc.G['m'] = m; st = O['steps']; use = sorted({i for q in M for i in q['I']}); C = [use[k:k + 60] for k in range(0, len(use), 60)]; near = collections.defaultdict(set)
    if jobs > 1:
        with mp.get_context('fork').Pool(jobs) as pool: Q = [x for o in pool.imap_unordered(hc.gaps, C) for x in o]
    else: Q = [x for c in C for x in hc.gaps(c)]
    for i, j in Q: near[i].add(j); near[j].add(i)
    by = collections.defaultdict(list); [by[q['n']].append(list(q['I'])) for q in M]; num = {s['id']: n for n, s in enumerate(st)}; c = collections.Counter(); g = collections.OrderedDict()
    for n, i, held, j in hc.play([(s['id'], s.get('bench') or '', by[n], s.get('held') or '') for n, s in enumerate(st)], near):
        if only and not only(st[n]): continue
        w = hc.verdict(n, held, j, num.get(st[n].get('until')), st[n].get('bench') or '').lower(); c[w] += 1
        if w != 'held': g.setdefault((w, st[n]['id'], m.S.id[i].split('#')[0], held, None if j is None else st[j]['id']), []).append(i)
    return dict(count={k: c[k] for k in ('hangs', 'late', 'no end', 'held')}, contacts=len(Q), rows=[dict(what=w, step=q, body=b, n=len(I), first=m.S.id[I[0]], held=h, joined_by=j) for (w, q, b, h, j), I in g.items()])
# ------------------------------------------------------------------ a run and its report
G = {}
@nb.njit(cache=True)
def under_skin(V, F, n):
    "the median of how much metal lies straight under the skin, from n places spread evenly over it"
    k = len(F); S_ = np.empty(k); tot = 0.; o = np.full(n, np.inf)
    for t in range(k): a, b, c = V[F[t, 0]], V[F[t, 1]], V[F[t, 2]]; x = (b[1] - a[1]) * (c[2] - a[2]) - (b[2] - a[2]) * (c[1] - a[1]); y = (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]); z = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); tot += np.sqrt(x * x + y * y + z * z); S_[t] = tot
    for q in range(n):
        t = min(np.searchsorted(S_, (q + .5) / n * tot), k - 1); g = np.sqrt((q * .7548776662 + .31) % 1); w = (q * .5698402910 + .17) % 1; a, b, c = V[F[t, 0]], V[F[t, 1]], V[F[t, 2]]
        dx = -((b[1] - a[1]) * (c[2] - a[2]) - (b[2] - a[2]) * (c[1] - a[1])); dy = -((b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2])); dz = -((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])); r = np.sqrt(dx * dx + dy * dy + dz * dz)
        if r == 0: continue
        dx /= r; dy /= r; dz /= r; px = a[0] * (1 - g) + b[0] * g * (1 - w) + c[0] * g * w; py = a[1] * (1 - g) + b[1] * g * (1 - w) + c[1] * g * w; pz = a[2] * (1 - g) + b[2] * g * (1 - w) + c[2] * g * w; best = np.inf
        for u in range(k):
            if u == t: continue
            i0, i1, i2 = F[u, 0], F[u, 1], F[u, 2]; ax, ay, az = V[i0, 0], V[i0, 1], V[i0, 2]; ex, ey, ez = V[i1, 0] - ax, V[i1, 1] - ay, V[i1, 2] - az; fx, fy, fz = V[i2, 0] - ax, V[i2, 1] - ay, V[i2, 2] - az
            hx, hy, hz = dy * fz - dz * fy, dz * fx - dx * fz, dx * fy - dy * fx; D = ex * hx + ey * hy + ez * hz
            if abs(D) < 1e-14: continue
            sx, sy, sz = px - ax, py - ay, pz - az; x = (sx * hx + sy * hy + sz * hz) / D
            if x < -1e-9 or x > 1 + 1e-9: continue
            kx, ky, kz = sy * ez - sz * ey, sz * ex - sx * ez, sx * ey - sy * ex; y = (dx * kx + dy * ky + dz * kz) / D
            if y < -1e-9 or x + y > 1 + 1e-9: continue
            z = (fx * kx + fy * ky + fz * kz) / D
            if 1e-6 < z < best: best = z
        o[q] = best
    return np.median(o)
def depth_of(m, i):
    "thickness of a finish: twice its volume over its skin, or the median of the metal under its skin where that is more, for the edges of a narrow letter make the first too small"
    k = ('deep', int(m.mesh[i]) if rigid(m.S.T[i]) else -1 - i)
    if k not in m.dirs:
        W = m.W[m.vo[i]:m.vo[i + 1]]; F = m.S.P[m.mesh[i]]['F']; x = mean_thick(W, F)
        if x < PAINT + 5e-4: y = float(under_skin(W.astype(float), F.astype(np.int64), 201)); x = max(x, y if y < 1e9 else 0)          # what is thick by the first measure need not be asked the second
        m.dirs[k] = x
    return m.dirs[k]
def films(m, O):
    import finish; o = []
    for s in O['steps']:
        for i in (i for q in s['moves'] for i in q.get('ix', [])):
            if finish.of(f'{m.S.sub[i]}/{m.S.name[i]}') and depth_of(m, i) < PAINT + 5e-4: o.append(i)          # what is drawn .050 thick measures .0500 or .0501
    return o
def run(P, O, only=None, jobs=4, m=None):
    m = m or Machine(P); O['film'] = films(m, O); M, B = moves(O, set(O['film'])); f_ = set(O['film']); L_ = [(i, h, n) for n, s in enumerate(O['steps']) for q in s['moves'] for i, h in zip(q.get('ix', []), q.get('hosts') or [-1] * len(q.get('ix', []))) if i in f_]; G['paint'] = tuple(np.array([x[k] for x in L_], np.int64) for k in range(3))
    bf, ring = made_here(m, O, only); G.update(before=bf, ring=ring, m=m, M=M, B={b: np.array(v, np.int64) for b, v in B.items()}, steps=O['steps']); pickd = [k for k, q in enumerate(M) if only is None or only(O['steps'][q['n']])]
    big = sorted(pickd, key=lambda k: -len(M[k]['I'])); z = [k for k in big if len(M[k]['I']) > 1]; z1 = [k for k in pickd if len(M[k]['I']) == 1]; C = [[k] for k in z] + [z1[a:a + 10] for a in range(0, len(z1), 10)]
    if jobs > 1 and len(C) > 1:
        t0 = time.time(); R = []; tenth = 1
        with mp.get_context('fork').Pool(jobs) as pool:
            for r in pool.imap_unordered(work, C):
                R += r
                if len(pickd) > 2000 and len(R) >= tenth * len(pickd) / 10: print(f'  forward: {len(R)} of {len(pickd)} bodies, {time.time() - t0:.0f} s', flush=True); tenth = int(10 * len(R) / len(pickd)) + 1
    else: R = [x for c in C for x in work(c)]
    for k, r in R: M[k].update(r)
    return m, [M[k] for k in pickd], M, B
def label(S, q): return q['name'] or S.id[q['I'][0]]
def kind_(S, q): return q['name'] or S.id[q['I'][0]].split('#')[0]
def collections_group(L, key):
    g = collections.OrderedDict(); [g.setdefault(key(q), []).append(q) for q in L]; return g
TRY = '. TRY ANOTHER ORDER FIRST: there is room when the bodies named come later'
def tally(S, O, R, err, extra):
    "everything the verdict needs, small enough to keep"
    import finish; steps = O['steps']; name = lambda q: '' if q['name'] else S.id[q['I'][0]].split('#')[0]; no_part = [q for q in R if name(q) and not finish.part(name(q))]; R = [q for q in R if not (name(q) and not finish.part(name(q)))]; everybody = len(R); heads = [q for q in R if q.get('head')]; R = [q for q in R if not q.get('head')]
    fault = lambda q: q['state'] == 'blocked' or bool(q.get('floats')) or q.get('tool', {}).get('ok') == 0 or bool(q.get('back')); open_ = lambda q: q['state'] == 'not judged' or q.get('tool', {}).get('ok') == -1 or bool(q.get('turn')); rows = collections.OrderedDict()
    for q in R: e = rows.setdefault(q['step'], collections.Counter()); e[q['state']] += 1; e['floats'] += q.get('floats', 0); e['tool ok'] += q.get('tool', {}).get('ok') == 1; e['no room'] += q.get('tool', {}).get('ok') == 0
    def group(f, key):
        g = collections.OrderedDict()
        for q in R:
            if f(q): g.setdefault(key(q), []).append(q)
        return g
    ids = lambda q: [S.id[j] for j in q.get('by', [])]
    block = [dict(step=st, body=nm, n=len(g), first=label(S, g[0]), way=g[0]['way'], **{k: g[0][k] for k in ('leg', 'found', 'nearest', 'seat') if k in g[0]}, **({'seated': sum('seat' in q for q in g)} if any('seat' in q for q in g) else {}), by=ids(g[0])) for (st, nm, _), g in group(lambda q: q['state'] == 'blocked', lambda q: (q['step'], kind_(S, q), tuple(sorted({S.id[j].split('#')[0] for j in q.get('by', [])})))).items()]
    room = [dict(step=st, body=nm, n=len(g), first=label(S, g[0]), why=w, by=[S.id[j] for j in g[0]['tool'].get('by', [])]) for (st, nm, w), g in group(lambda q: q.get('tool', {}).get('ok') == 0, lambda q: (q['step'], kind_(S, q), q['tool']['why'] + (TRY if 'order' in q['tool'] else ''))).items()]
    fl = [dict(step=st, body=nm, n=len(g), first=label(S, g[0])) for (st, nm), g in group(lambda q: q.get('floats'), lambda q: (q['step'], kind_(S, q))).items()]
    nj = [dict(step=st, body=nm, n=len(g), what=w, reason=why) for (st, nm, w, why), g in group(lambda q: q['state'] == 'not judged', lambda q: (q['step'], kind_(S, q), steps[q['n']]['how'], q.get('reason') or steps[q['n']].get('why_not_tested') or 'NO REASON GIVEN')).items()]
    nj += [dict(step=st, body=nm, n=len(g), what='tool', reason=why) for (st, nm, why), g in group(lambda q: q.get('tool', {}).get('ok') == -1, lambda q: (q['step'], kind_(S, q), q['tool']['why'])).items()]
    nj += [dict(step=st, body=nm, n=len(g), what='turning', reason=why) for (st, nm, why), g in group(lambda q: q.get('turn'), lambda q: (q['step'], kind_(S, q), q['turn'])).items()]
    edge = [dict(step=st, body=nm, n=len(g), first=label(S, max(g, key=lambda q: q['thick'][0])), with_=w, most=round(max(q['thick'][0] for q in g), 4), pieces=[(S.id[q['I'][0]], S.id[q['thick'][1]], round(q['thick'][0], 4), round(q['thick'][2], 2), q['thick'][3]) for q in sorted(g, key=lambda q: -q['thick'][0])]) for (st, nm, w), g in group(lambda q: q.get('film') and q['thick'][0] > GRAZE and not fault(q) and not open_(q), lambda q: (q['step'], kind_(S, q), S.id[q['thick'][1]].split('#')[0])).items()]; [x.update({'with': x.pop('with_')}) for x in edge]; said = {s['id']: s.get('thick') or [] for s in steps}
    for x in edge: x['why'] = next((t['why'] for t in said[x['step']] if t['body'] == x['body'] and t['with'] == x['with'] and x['most'] <= t['most']), '')          # a reason holds up to the thickness it was given for, no further
    here = set(rows); g = collections.Counter((s['id'], S.id[i].split('#')[0]) for s in steps if s['id'] in here for q in s['moves'] for i in q.get('ix', []) if i in set(O.get('film', []))); nj += [dict(step=st, body=nm, n=n, what='finish', reason=FILM) for (st, nm), n in g.items()]
    c = collections.Counter(q['state'] for q in R); w = collections.Counter(q.get('way') for q in R if q['state'] == 'proven'); good = [q for q in R if not fault(q) and not open_(q)]; clean = len(good); only = dict(film=sum(bool(q.get('film')) for q in good), paint=sum(bool(q.get('paint')) for q in good), tool=sum(bool(q.get('tool', {}).get('cut')) for q in good), any=sum(bool(q.get('film') or q.get('paint') or q.get('tool', {}).get('cut')) for q in good))
    v = dict(bodies=len(R), steps=len(rows), proven=clean, way=dict(proven=c['proven'], declared=w['declared'], legs=w['legs'], found=w['found'], first_on_bench=c['first'], blocked=c['blocked'], not_judged=c['not judged']), floats=sum(x['n'] for x in fl), no_room=sum(x['n'] for x in room), open=sum(open_(q) and not fault(q) for q in R), back=sum(bool(q.get('back')) for q in R), made=sum('as' in q and not q.get('pin') for q in R), own_tools=sum('as' in q and bool(steps[q['n']].get('made')) and q.get('tool', {}).get('ok') == 1 for q in R), pins=sum(bool(q.get('pin')) for q in R), pins_ok=sum(bool(q.get('pin')) for q in good), film=only['film'], only_by=only, film_thick=sum(x['n'] for x in edge), film_unnamed=sum(x['n'] for x in edge if not x['why']), rays_only=sum(q['state'] == 'blocked' and q.get('sure') == 0 for q in R), order_first=sum('order' in q.get('tool', {}) for q in R), no_part=dict(films=sum(n for x in nj if x['what'] == 'finish' for n in [x['n']]), bodies=len(no_part), stopped=sum(fault(q) for q in no_part)), tool_ok=sum(q.get('tool', {}).get('ok') == 1 for q in R), missing=len(err), **extra)
    v['blocked'] = sum(fault(q) for q in R); films_ = [x for x in nj if x['what'] == 'finish']; nj = [x for x in nj if x['what'] != 'finish']; v['heads'] = len(heads); v['bodies'] = everybody; assert v['proven'] + v['blocked'] + v['open'] + v['heads'] == everybody; return dict(verdict=v, per_step={k: dict(x) for k, x in rows.items()}, blocked=block, no_room=room, floats=fl, film_thick=edge, not_judged=nj, missing=err, heads=[dict(step=st, body=nm, n=len(g)) for (st, nm), g in collections_group(heads, lambda q: (q['step'], kind_(S, q))).items()], films=[dict(step=x['step'], body=x['body'], n=x['n']) for x in films_], no_part=[dict(step=st, body=nm, n=len(g), stopped=sum(fault(q) for q in g)) for (st, nm), g in sorted(collections_group(no_part, lambda q: (q['step'], kind_(S, q))).items())])
def found_ways(S, O, R):
    """the straight ways IN that the test found and passed, for bodies whose step names none or leaves the last leg to each piece: [[way, bodies], ...]; way as in CREW.md, [x,y,z] or legs; pieces in runs"""
    g = collections.OrderedDict()
    for q in R:
        if q['state'] != 'proven' or not (q['way'] == 'found' or (q['way'] == 'legs' and not any(O['steps'][q['n']]['way'][-1][:3]))): continue
        w = q['dir'] if q['way'] == 'found' else [list(l) for l in O['steps'][q['n']]['way'][:-1]] + [[round(-x, 4) + 0. for x in q['out'][0][0]] + [q['out'][0][1]]]
        g.setdefault(json.dumps(w), []).append(q)
    return [[json.loads(k), [q['name'] for q in L if q['name']] + jn.ranges(sorted((S.id[q['I'][0]] for q in L if not q['name']), key=lambda t: (t.rsplit('#', 1)[0], int(t.rsplit('#', 1)[1]))))] for k, L in g.items()]
def plain(x): return x.item() if hasattr(x, 'item') else x.tolist() if hasattr(x, 'tolist') else str(x)          # numpy's numbers, for json
def lines(T, most=40):
    v = T['verdict']; w = v['way']; L = [f'{v["bodies"]} bodies in {v["steps"]} steps', f'PROVEN      {v["proven"]} bodies: a free way in, something to rest on, room for the tool', f'            ways: {w["declared"]} straight as declared, {w["legs"]} by legs, {w["found"]} straight ways the test found, {w["first_on_bench"]} first on their bench; tools: {v["tool_ok"]} fastenings have room']
    L += [f'BLOCKED     {v["blocked"]} bodies: {w["blocked"]} have no way in, {v["floats"]} touch nothing and nothing is said to hold them, {v["no_room"]} have no room for the tool (for {v["order_first"]} of them there is room in another order), {v["back"]} meet something when slid out as solids; one body may have several faults', f'            the solids confirm every block but {v["rays_only"]}, where the rays alone speak', f'            {v["only_by"]["any"]} of the proven bodies passed only by a rule that lets something through: {v["only_by"]["film"]} because the solids share no more than a film where the rays saw a block, {v["only_by"]["paint"]} because paint no thicker than {PAINT} in stops nobody, {v["only_by"]["tool"]} because the solids, not the picture, gave the tool its room, or let it share no more than a film with something (a body may be in two)', f'            {v["film_thick"]} of those that passed as a film share, somewhere on the way in or in the seat, something thicker than {GRAZE} in at its thickest place, though not in the mean: listed by name; {v["film_unnamed"]} of these have no reason given in their step (`thick`), and there may be none for a yes', f'            {v["made"]} rivets and stays were judged by their shape before an end was made in place, and {v["own_tools"]} of them have room for tools of the size their own step gives; {v["pins"]} split pins by their shape before the legs were spread, and {v["pins_ok"]} of these are proven', f'NOT JUDGED  {v["open"]} bodies (listed with the reason; also listed, when a body is blocked besides)', f'ONLY A HEAD {v["heads"]} rivets are drawn as a head without a shank: they fasten nothing and are counted in none of the above', f'            {v["proven"]} + {v["blocked"]} + {v["open"]} + {v["heads"]} = {v["bodies"]} bodies', f'NO PARTS    {v["no_part"]["bodies"]} bodies of load and thick finish (finish.json) are counted in none of these; {v["no_part"]["stopped"]} of them would be blocked. {v["no_part"]["films"]} films and marks come last', f'MISSING     {v["missing"]} errors in the order files (join.py)']
    if 'hanging' in v: q = v['hanging']; L += [f'HANGING     {q["hangs"]} bodies are not joined by contacts to what stands by the end of their step, and nothing is said to hold them; {q["no end"]} are held with no end named, {q["late"]} longer than was said; {q["held"]} are held and joined in time or on a bench. A line of its own: these bodies are counted above as well']
    if 'solids' in v: q = v['solids']; L += [f'BACKWARD    {q["tried"]} of {q["of"]} proven bodies slid out of the finished engine as solids, {q["cuts"]} cuts: {q["bad"]} meet something' + ' and count as blocked']
    if 'share' in v: L += [f'SHARED      {v["share"]["undeclared"]} pairs share space with no joint declared, {v["share"]["declared"]} with one']
    if most == 0: return L                                                       # the summary alone
    def part(name, X, f):
        for x in X[:most]: L.append(f'{name} {x["step"]} | {x["body"]} x{x["n"]} | {f(x)}')
        if len(X) > most: L.append(f'... and {len(X) - most} more kinds ({name.strip()}; --all shows them)')
    part('BLOCKED', T['blocked'], lambda x: f'{x["first"]}: ' + ('turning in' if x['way'] == 'turn' else 'its declared way' if x['way'] == 'declared' else f'leg {x["leg"]}' if x['way'] == 'legs' else f'no straight way; nearest {x["nearest"]}') + (f' (free along {x["found"]})' if x.get('found') else '') + ' is stopped by ' + ', '.join(x['by']) + (f'; {x["seated"]} share metal with it already in their seat' + (f' ({x["seat"][0]} cu in, {x["seat"][1]} in thick)' if 'seat' in x else '') if x.get('seated') else ''))
    part('FLOATS ', T['floats'], lambda x: f'{x["first"]} touches nothing when it arrives'); part('NO ROOM', T['no_room'], lambda x: f'{x["first"]}: {x["why"]}; near: {", ".join(x["by"])}'); part('NOT JUDGED', T['not_judged'], lambda x: f'{x["what"]}: {x["reason"]}')
    part('HANGING', T.get('hanging', []), lambda x: f'{x["what"]}: {x["first"]}' + (f', held by {x["held"]}' if x['held'] else '') + (f', joined by {x["joined_by"]}' if x['joined_by'] else ', never joined')); part('THICK FILM', T['film_thick'], lambda x: f'{x["first"]}: {x["most"]} in at the thickest place, shared with {x["with"]}; ' + '; '.join(f'{a} and {b.rsplit("/", 1)[1]}: {w} at {p}, ' + ('in its seat' if o < .005 else f'{o} in before its seat') for a, b, w, o, p in x['pieces'][:4]) + '; ' + (f'reason: {x["why"]}' if x['why'] else 'NO REASON GIVEN')); part('BACKWARD', T.get('back', []), lambda x: x['text']); part('SHARED ', T.get('shared', []), lambda x: f'{x["with"]}: most {x["most"]} cu in'); return L
def record(T, commit, prints, to=None):
    "order/proof.json and order/PROOF.md"
    to = to or HERE
    v = T['verdict']; v['ok'] = bool(v['ok'] and not prints['dirty']); head = dict(draft=bool(prints['dirty']), _='Written by dense/order/prove.py. Do not edit.', commit=commit, **prints, tolerances=dict(h=prints['h_used'], w=K * prints['h_used'], eps=EPS, touch=TOUCH, graze=GRAZE, paint=PAINT, some=SOME, part=PART)); json.dump(dict(head, **T), open(os.path.join(to, 'proof.json'), 'w'), separators=(',', ':'), default=plain); ok = v['ok']; o = [('PART ONLY, ' + ', '.join(v['part']) + ': this is not the proof of the machine.\n\n' if v.get('part') else '') + ('DRAFT: ' + str(len(prints['dirty'])) + ' files were changed and not committed when this was made.\n\n' if prints['dirty'] else '') + '# Can she be put together in this order?', '', f'Written by `python dense/order/prove.py` on the solids {prints["hash"]["solids"]} (commit {commit}{", with uncommitted changes in the tree" if prints["dirty"] else ""}). Nothing here has been built in metal: this is a test of the drawn solids.', '', f'**{"Yes: nothing is blocked, nothing is missing, no rivet is a head only; the " + str(sum(x["n"] for x in T["not_judged"])) + " entries under Not judged are not covered by this yes." if ok else "Not yet."}**', '', f'**Passed as a film, but sharing more than {GRAZE} in at one place: {v["film_thick"]} bodies, {v["film_unnamed"]} of them without a reason.** They are listed by name below.', '', '```', *lines(T, 0), '```', '']
    def table(t, X, cols, f, most=400):
        o.extend([f'## {t}', '']); o.extend(['None.', ''] if not X else ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] + ['| ' + ' | '.join(str(y).replace('|', '/') for y in f(x)) + ' |' for x in X[:most]] + ([f'', f'{len(X) - most} more rows in proof.json.'] if len(X) > most else []) + [''])
    table('Missing or wrong in the order files', [e for e in T['missing']], ('kind', 'step', 'what'), lambda e: (e['kind'], e['step'], e['text'])); table('No way in', T['blocked'], ('step', 'body', 'how many', 'what stops it', 'sharing metal with it in their seat'), lambda x: (x['step'], x['body'], x['n'], ', '.join(x['by'][:4]), x.get('seated', ''))); table('Touches nothing when it arrives', T['floats'], ('step', 'body', 'how many'), lambda x: (x['step'], x['body'], x['n'])); table('Hangs in the air while the order is played', T.get('hanging', []), ('step', 'body', 'how many', 'what', 'held by', 'joined by'), lambda x: (x['step'], x['body'], x['n'], x['what'], x['held'] or 'nothing', x['joined_by'] or 'nothing, ever')); table('Passed as a film, but thicker at one place', T['film_thick'], ('step', 'body', 'how many', 'shares it with', 'thickest place, in', 'where, and how far from its seat, in', 'reason'), lambda x: (x['step'], x['body'], x['n'], x['with'], x['most'], '; '.join(f'{a} and {b}: {p}, {o}' for a, b, w, o, p in x['pieces'][:4]), x['why'] or 'NONE GIVEN')); table('No room for the tool', T['no_room'], ('step', 'body', 'how many', 'why', 'near'), lambda x: (x['step'], x['body'], x['n'], x['why'], ', '.join(x['by'][:3])))
    table('Backwards on the solids: meets something', T.get('back', []), ('step', 'body', 'how many', 'what'), lambda x: (x['step'], x['body'], x['n'], x['text'])); table('Share space, no joint declared', T.get('shared', []), ('piece', 'with', 'places', 'most, cu in'), lambda x: (x['body'], x['with'], x['n'], x['most'])); table('Not judged by the test', T['not_judged'], ('step', 'body', 'how many', 'how', 'reason'), lambda x: (x['step'], x['body'], x['n'], x['what'], x['reason']), 2000); table('Rivets of which only a head is drawn', T['heads'], ('step', 'body', 'how many'), lambda x: (x['step'], x['body'], x['n'])); table('Load and thick finish: no parts, counted apart', T['no_part'], ('step', 'body', 'how many', 'of these would be blocked'), lambda x: (x['step'], x['body'], x['n'], x['stopped']))
    D = __doc__; o += ['## Ends made in place', '', MADE.strip().replace('\n', '  \n'), '', '## Split pins', '', PIN.strip().replace('\n', '  \n'), '', '## How it is tested', '', D[D.index('THE TEST.'):].strip().replace('\n', '  \n'), '', '## What the backward run adds', '', BACK.strip(), '', '## Tools', '', TOOLS.strip().replace('\n', '  \n'), '']; open(os.path.join(to, 'PROOF.md'), 'w').write('\n'.join(o))
def chosen(pat, O):
    if not pat: return None
    P = [p for a in pat for p in a.split(',')]; f = lambda s: any(p == s['section'] or p == s['id'] or fnmatch.fnmatchcase(s['id'], p) or s['id'].startswith(p + '.') for p in P); return f
if __name__ == '__main__':
    A = argparse.ArgumentParser(); A.add_argument('--only', action='append', help='section, step id or glob; may be repeated or have commas'); A.add_argument('--jobs', type=int, default=int(os.environ.get('FARM_CPUS') or os.environ.get('FIT_JOBS', 4))); A.add_argument('--pins', action='store_true', help='only list the split pins that cut into a neighbour in their place, straight or as drawn, by owner; --only names files here (rods,frame)'); A.add_argument('--all', action='store_true', help='print every line'); A.add_argument('--solids', default=None, help='how many proven single pieces to slide out as solids: a number or all (whole run: 1000, part: 0); benches always'); A.add_argument('--h', type=float, default=H, help='rays closer than the .010 of the rule, for a stricter look; w and all else as h goes: w = 2 h'); A.add_argument('--heads', action='store_true', help='only list the rivets that are drawn as a head without a shank, by owner'); A.add_argument('--no-share', action='store_true'); A.add_argument('--write', help='with --only: write proof.json and PROOF.md of that part into this folder, by the same lines as a whole run, to try the writing'); A.add_argument('--folder', default=HERE, help='section files elsewhere, for a trial: nothing is written'); a = A.parse_args(); t0 = time.time(); import subprocess; sys.path.insert(0, os.path.join(DENSE, '..', 'page', 'tests'))                # fingerprint.py: one definition with the page
    if a.pins:
        import slot; c_ = slot.slot('geo'); c_.__enter__(); p_ = prints_of(DENSE)['solids']
        if p_ != 'changing': m = load(p_)[1]
        if p_ == 'changing' or prints_of(DENSE)['solids'] != p_: print('dense/out is being rebuilt: no count now'); c_.__exit__(None, None, None); sys.exit(2)
        print(f'solids {p_}, made by python dense/order/prove.py --pins'); pins_list(a.only, m); c_.__exit__(None, None, None); sys.exit(0)
    if a.heads:
        S, m = load(prints_of(DENSE)['solids']); own = owners()
        g = collections.OrderedDict()
        for i in range(m.n):
            if only_head(m, i): g.setdefault(own.get(S.sub[i], 'NO OWNER NAMED'), collections.OrderedDict()).setdefault(S.id[i].rsplit('#', 1)[0], []).append(int(S.id[i].rsplit('#', 1)[1]))
        print(f'Rivets of which only a head is drawn, no shank through the plates: {sum(len(n) for q in g.values() for n in q.values())}. Made by python dense/order/prove.py --heads'); 
        for o, q in g.items(): print(f'\n======== {o}: {sum(len(n) for n in q.values())} rivets, {len(q)} kinds'); [print(f'{len(n):5d}  ' + ', '.join(jn.ranges([f'{k}#{x}' for x in n]))) for k, n in sorted(q.items(), key=lambda t: -len(t[1]))]
        sys.exit(0)
    import slot, atexit; trial = os.path.abspath(a.folder) != HERE; jobs = max(1, a.jobs if os.environ.get('FARM_CPUS') else min(a.jobs, 4))          # four on the crew's own box
    if not a.only or os.environ.pop('PROVE_BIG', None): c_ = slot.slot('geo'); c_.__enter__(); os.environ['SLOT_HELD'] = '1'; atexit.register(lambda: c_.__exit__(None, None, None))          # the queue of CREW.md, before anything is loaded
    for t in range(40):                                                          # the solids, the order and the joints of one moment
        shape0 = prints_of(DENSE)['solids']; S, m = load(shape0); O, err = jn.join(S, a.folder); only = chosen(a.only, O)
        if not only and not trial: jn.write(S, O, err)
        prints = prints_of(DENSE)
        if prints['solids'] == shape0 != 'changing': break
        time.sleep(5)
    else: print('dense/out is being rebuilt all the time: no moment of rest in 40 tries'); sys.exit(2)
    if 'SLOT_HELD' not in os.environ and sum(len(q.get('ix', [1])) for s in O['steps'] if only(s) for q in s['moves']) > 150: sys.stdout.flush(); os.execve(sys.executable, [sys.executable] + sys.argv, dict(os.environ, PROVE_BIG='1'))          # start again, with empty hands, and wait
    if only:
        ids = {s['id'] for s in O['steps'] if only(s)}; subs = {S.sub[i] for s in O['steps'] if only(s) for q in s['moves'] if 'ix' in q for i in q['ix']}
        if not ids: print('no step matches', a.only); sys.exit(2)
        show = [e for e in err if e['step'] in ids or e['kind'] == 'file']
        for e in err:
            if e['kind'] == 'never':
                mine = {k: v for k, v in e['kinds'].items() if k.split('/')[0] in subs}
                if mine: show.append(dict(kind='never', step='', text=f'of the files this section takes from ({", ".join(sorted(subs))}) {sum(mine.values())} pieces of {len(mine)} kinds have no step yet in any section: ' + ', '.join(list(mine)[:12]) + (' ...' if len(mine) > 12 else '')))
    else: show = err
    if a.h > H: print(f'h may only be made smaller than {H}'); sys.exit(2)
    m.thin = np.minimum(m.thin, 3 * a.h)                                         # the rays of a pair stand min(.010, thickness / 3) apart
    t0 = time.time(); m, R, M, B = run(S, O, only, jobs, m); extra = {}; T2 = {}; sm = a.solids if a.solids is not None else ('0' if only else '1000')
    if sm != '0':
        for k in [k for k, q in enumerate(M) if 'state' not in q]: M[k]['state'] = 'not asked'
        b = backward(m, M, R, [] if only else O['never'], jobs, None if sm == 'all' else int(sm)); extra['solids'] = dict(tried=b['tried'], of=b['of'], cuts=b['cuts'], bad=len(b['bad'])); nv = set(O['never']); g = collections.OrderedDict()
        for k, x in b['bad'].items(): g.setdefault((M[k]['step'], kind_(S, M[k]), S.id[x[0][1]].split('#')[0]), []).append((k, x[0]))
        T2['back'] = [dict(step=st, body=nm, n=len(x), text=f'{S.id[x[0][1][0]]}, {x[0][1][2]} in out, meets {S.id[x[0][1][1]]}' + (' (which no step brings)' if x[0][1][1] in nv else '') + f': {x[0][1][3]} cu in, {x[0][1][4]} in thick') for (st, nm, _), x in g.items()]; [M[k].update(back=1) for k in b['bad']]
    if a.write and (not only or os.path.realpath(a.write) == os.path.realpath(HERE)): print('--write goes with --only, and never into order/'); sys.exit(2)
    if (not only or a.write) and not a.no_share:
        un, de, np_ = shares(m, jobs, None if not only else np.isin(np.arange(m.n), [i for q in R for i in q['I']])); extra['share'] = dict(undeclared=len(un), declared=de, pairs=np_); g = {}
        for i, j, v in un: e = g.setdefault(tuple(sorted((S.id[i].split('#')[0], S.id[j].split('#')[0]))), [0, 0.]); e[0] += 1; e[1] = max(e[1], v)
        T2['shared'] = [dict(step='finished', body=x, with_=y, n=n, most=v) for (x, y), (n, v) in sorted(g.items(), key=lambda q: -q[1][1])]; [x.update({'with': x.pop('with_')}) for x in T2['shared']]
    if not only or a.write: q = hanging(m, O, M, jobs, only); extra['hanging'] = dict(q['count'], contacts=q['contacts']); T2['hanging'] = q['rows']
    T = dict(tally(S, O, R, show, extra), **T2); v = T['verdict']; bad = v['blocked'] or v['heads'] or v['film_unnamed'] or v['missing'] or v.get('share', {}).get('undeclared') or any(v.get('hanging', {}).get(k) for k in ('hangs', 'late', 'no end')); v['ok'] = not bad and not only; v['part'] = a.only; print('\n'.join(lines(T, 10**9 if a.all else 25))); jn.say([e for e in show], 40); print(f'{time.time() - t0:.0f} s')
    if only and not a.write: print('PART ONLY: this is not the proof of the machine.'); sys.exit(1 if bad else 3)
    if a.h < H and not only: json.dump(dict(h=a.h, hash=prints, verdict=v, blocked=T['blocked']), open(os.path.join(HERE, 'proof_fine.json'), 'w'), indent=0, default=plain); print(f'A STRICTER LOOK at h {a.h}: order/proof_fine.json; proof.json is left as it was.'); sys.exit(1 if bad else 0)
    if trial and not only: print('A TRIAL: nothing was written.'); sys.exit(1 if bad else 3)
    now = prints_of(DENSE); git = lambda *c: subprocess.run(['git', *c], cwd=DENSE, capture_output=True, text=True).stdout.rstrip(); T['ways'] = found_ways(S, O, R)
    dirty = os.environ['PROVE_DIRTY'].split() if 'PROVE_DIRTY' in os.environ else [l[3:] for l in git('status', '--porcelain', '--untracked-files=no', '--', '*.py', '*.json', 'order', ':!order/proof.json', ':!order/PROOF.md').splitlines()]; record(T, os.environ.get('PROVE_COMMIT') or git('log', '-1', '--format=%h'), dict(hash=prints, dirty=dirty, where='the farm, ' + os.environ['FARM_CPUS'] + ' processors' if os.environ.get('FARM_CPUS') else 'the crew\'s box', h_used=a.h, finish=__import__('hashlib').sha256(open(os.path.join(DENSE, 'finish.json'), 'rb').read()).hexdigest()[:16]), a.write)
    if now != prints: print('NOTE: solids, order or joints changed while this ran; the verdict is for', prints)
    print('PART ONLY: written to', a.write) if only else print('order/proof.json, order/PROOF.md'); sys.exit(1 if bad else 3 if only else 0)
