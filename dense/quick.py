"""Can two solids share space at all?  Used by fitup.py to leave out the pairs that only stand near or touch, before the exact sum.
Yes when a triangle of one goes through a triangle of the other by more than EPS, or when a point just under the skin of one lies inside the other (that also finds a shaft in a bore of its own size, whose skins only touch).
Trees: fitcheck.tree. strict.py plain does without this file."""
import numpy as np, numba as nb
from fitcheck import near
EPS = 2e-4
@nb.njit(cache=True)
def cross(a, b):
    "how deep two triangles go through each other, on the axes that can part them; not above 0: apart or touching"
    ax = np.empty((11, 3)); ea = np.empty((3, 3)); eb = np.empty((3, 3)); best = 1e9
    for k in range(3):
        for x in range(3): ea[k, x] = a[(k + 1) % 3, x] - a[k, x]; eb[k, x] = b[(k + 1) % 3, x] - b[k, x]
    n = 0
    for e in (ea, eb):
        ax[n, 0] = e[0, 1] * e[1, 2] - e[0, 2] * e[1, 1]; ax[n, 1] = e[0, 2] * e[1, 0] - e[0, 0] * e[1, 2]; ax[n, 2] = e[0, 0] * e[1, 1] - e[0, 1] * e[1, 0]; n += 1
    for i in range(3):
        for j in range(3): ax[n, 0] = ea[i, 1] * eb[j, 2] - ea[i, 2] * eb[j, 1]; ax[n, 1] = ea[i, 2] * eb[j, 0] - ea[i, 0] * eb[j, 2]; ax[n, 2] = ea[i, 0] * eb[j, 1] - ea[i, 1] * eb[j, 0]; n += 1
    for k in range(n):
        l = (ax[k, 0] ** 2 + ax[k, 1] ** 2 + ax[k, 2] ** 2) ** .5
        if l < 1e-9: continue
        p0 = q0 = 1e30; p1 = q1 = -1e30
        for v in range(3): p = (a[v, 0] * ax[k, 0] + a[v, 1] * ax[k, 1] + a[v, 2] * ax[k, 2]) / l; q = (b[v, 0] * ax[k, 0] + b[v, 1] * ax[k, 1] + b[v, 2] * ax[k, 2]) / l; p0 = min(p0, p); p1 = max(p1, p); q0 = min(q0, q); q1 = max(q1, q)
        d = min(p1 - q0, q1 - p0)
        if d < best: best = d
        if best <= EPS: return best
    return best
@nb.njit(cache=True)
def _box(lo, hi, L, H, A, B, T, out, st):
    "numbers of the triangles whose boxes meet lo..hi"
    n = 1; st[0] = 0; c = 0
    while n:
        n -= 1; k = st[n]
        if L[k, 0] > hi[0] or L[k, 1] > hi[1] or L[k, 2] > hi[2] or H[k, 0] < lo[0] or H[k, 1] < lo[1] or H[k, 2] < lo[2]: continue
        if B[k] <= 0:
            for t in range(A[k], -B[k]):
                ok = True
                for x in range(3):
                    if min(T[t, 0, x], T[t, 1, x], T[t, 2, x]) > hi[x] or max(T[t, 0, x], T[t, 1, x], T[t, 2, x]) < lo[x]: ok = False
                if ok: out[c] = t; c += 1
        else: st[n] = A[k]; st[n + 1] = B[k]; n += 2
    return c
@nb.njit(cache=True)
def _under(T, ix, n, R, sg, L, H, A, B, U, st, most):
    "a point just under the skin at some of these triangles, carried by R: inside the other solid?"
    p = np.empty(3); step = max(1, n // most)
    for q in range(0, n, step):
        t = T[ix[q]]; e = t[1] - t[0]; f = t[2] - t[0]; m = np.array((e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0])); l = (m[0] ** 2 + m[1] ** 2 + m[2] ** 2) ** .5
        if l < 1e-7: continue
        for x in range(3): p[x] = (t[0, x] + t[1, x] + t[2, x]) / 3 - 1e-3 * m[x] / l
        w0 = R[0, 0] * p[0] + R[0, 1] * p[1] + R[0, 2] * p[2] + R[0, 3]; w1 = R[1, 0] * p[0] + R[1, 1] * p[1] + R[1, 2] * p[2] + R[1, 3]; w2 = R[2, 0] * p[0] + R[2, 1] * p[1] + R[2, 2] * p[2] + R[2, 3]
        if w0 < L[0, 0] or w1 < L[0, 1] or w2 < L[0, 2] or w0 > H[0, 0] or w1 > H[0, 1] or w2 > H[0, 2]: continue
        d, s = near(w0, w1, w2, L, H, A, B, U, 1e9, st)
        if s < 0 and d > 4e-8: return True
    return False
@nb.njit(cache=True)
def share(La, Ha, Aa, Ba, Ta, Lb, Hb, Ab, Bb, Tb, R, Ri):
    "R carries b into a's frame, Ri back. Triangles outward in both"
    st = np.empty(256, np.int64); s2 = np.empty(256, np.int64); lo = np.empty(3); hi = np.empty(3)
    # b's triangles in a's box, laid in a's frame
    c = np.empty(3); h = np.empty(3)
    for x in range(3): c[x] = (La[0, x] + Ha[0, x]) / 2; h[x] = (Ha[0, x] - La[0, x]) / 2
    for x in range(3): m = Ri[x, 0] * c[0] + Ri[x, 1] * c[1] + Ri[x, 2] * c[2] + Ri[x, 3]; g = abs(Ri[x, 0]) * h[0] + abs(Ri[x, 1]) * h[1] + abs(Ri[x, 2]) * h[2]; lo[x] = m - g; hi[x] = m + g
    ib = np.empty(len(Tb), np.int64); nb_ = _box(lo, hi, Lb, Hb, Ab, Bb, Tb, ib, st)
    for x in range(3): c[x] = (Lb[0, x] + Hb[0, x]) / 2; h[x] = (Hb[0, x] - Lb[0, x]) / 2
    for x in range(3): m = R[x, 0] * c[0] + R[x, 1] * c[1] + R[x, 2] * c[2] + R[x, 3]; g = abs(R[x, 0]) * h[0] + abs(R[x, 1]) * h[1] + abs(R[x, 2]) * h[2]; lo[x] = m - g; hi[x] = m + g
    ia = np.empty(len(Ta), np.int64); na = _box(lo, hi, La, Ha, Aa, Ba, Ta, ia, st)
    t = np.empty((3, 3)); l = np.empty(3); u = np.empty(3); out = np.empty(len(Ta), np.int64)
    if nb_ and na:
        for q in range(nb_):
            v = Tb[ib[q]]
            for k in range(3):
                for x in range(3): t[k, x] = R[x, 0] * v[k, 0] + R[x, 1] * v[k, 1] + R[x, 2] * v[k, 2] + R[x, 3]
            for x in range(3): l[x] = min(t[0, x], t[1, x], t[2, x]); u[x] = max(t[0, x], t[1, x], t[2, x])
            n = _box(l, u, La, Ha, Aa, Ba, Ta, out, st)
            for i in range(n):
                if cross(t, Ta[out[i]]) > EPS: return True
    if _under(Tb, ib, nb_, R, 1., La, Ha, Aa, Ba, Ta, s2, 150): return True
    return _under(Ta, ia, na, Ri, 1., Lb, Hb, Ab, Bb, Tb, s2, 150)
