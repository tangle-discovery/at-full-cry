"""gas3d: compressible flow in time through real shapes with parts that move, on a graphics card (NVIDIA warp) or, slowly, on processors.
Finite volumes on a cubic grid whose cells are cut by the walls. A cell that a thin wall divides becomes two cells, so nothing leaks through a plate thinner than the grid.
Euler equations, one perfect gas; HLLC flux with the low-Mach correction of Thornber (2008), second order in space (van Albada, limited face by face) and time (Heun). Friction on walls is NOT solved; mixing is what the grid resolves.
Mass and energy are carried as amounts per cell in double precision, not densities: they cannot be lost, whatever moves. A cell smaller than half its cube shares one state with its largest neighbour.
Cells: V volume, X centre.  Faces: a, b cells (b<0: a boundary, -1-b its number), A area, N direction from a to b.  What is missing from a cell's closed surface is wall, and pushes with the cell's own pressure."""
import numpy as np, warp as wp, os
wp.config.quiet = True; wp.init()
f5 = wp.types.vector(length=5, dtype=wp.float32); M53 = wp.types.matrix(shape=(5, 3), dtype=wp.float32); f = wp.float32; v3 = wp.vec3; dd = wp.float64; d5 = wp.types.vector(length=5, dtype=wp.float64)
@wp.func
def own(q: f5): return f5(q[0], q[1], q[2], q[3], q[4])          # a copy: warp hands out references
@wp.func
def prim(E: f5, V: f, g: f):
    r = wp.max(E[0] / V, 1e-6); u = v3(E[1] / (r * V), E[2] / (r * V), E[3] / (r * V)); p = wp.max((g - 1.) * (E[4] / V - .5 * r * wp.dot(u, u)), 50.); return f5(r, u[0], u[1], u[2], p)
@wp.func
def flux(L: f5, R: f5, n: v3, g: f, fix: f):
    ul = v3(L[1], L[2], L[3]); ur = v3(R[1], R[2], R[3]); al = wp.sqrt(g * L[4] / L[0]); ar = wp.sqrt(g * R[4] / R[0])
    z = wp.min(1., wp.max(wp.length(ul) / al, wp.length(ur) / ar)); z = wp.max(z, fix); m = .5 * (ul + ur); d = .5 * z * (ul - ur); ul = m + d; ur = m - d
    ql = wp.dot(ul, n); qr = wp.dot(ur, n); w = wp.sqrt(R[0] / L[0]); wl = 1. / (1. + w); q = wl * ql + (1. - wl) * qr; Hl = al * al / (g - 1.) + .5 * wp.dot(ul, ul); Hr = ar * ar / (g - 1.) + .5 * wp.dot(ur, ur)
    ua = wl * ul + (1. - wl) * ur; a = wp.sqrt(wp.max((g - 1.) * (wl * Hl + (1. - wl) * Hr - .5 * wp.dot(ua, ua)), 1.)); sl = wp.min(ql - al, q - a); sr = wp.max(qr + ar, q + a)
    if sl >= 0.: mm = L[0] * ql; return f5(mm, mm * ul[0] + L[4] * n[0], mm * ul[1] + L[4] * n[1], mm * ul[2] + L[4] * n[2], mm * Hl)
    if sr <= 0.: mm = R[0] * qr; return f5(mm, mm * ur[0] + R[4] * n[0], mm * ur[1] + R[4] * n[1], mm * ur[2] + R[4] * n[2], mm * Hr)
    kl = L[0] * (sl - ql); kr = R[0] * (sr - qr); s = (R[4] - L[4] + kl * ql - kr * qr) / (kl - kr)
    if s >= 0.:
        c = kl / (sl - s); el = L[4] / (g - 1.) + .5 * L[0] * wp.dot(ul, ul); us = ul + (s - ql) * n; es = c * (el / L[0] + (s - ql) * (s + L[4] / kl)); m0 = L[0] * ql
        return f5(m0 + sl * (c - L[0]), m0 * ul[0] + L[4] * n[0] + sl * (c * us[0] - L[0] * ul[0]), m0 * ul[1] + L[4] * n[1] + sl * (c * us[1] - L[0] * ul[1]), m0 * ul[2] + L[4] * n[2] + sl * (c * us[2] - L[0] * ul[2]), m0 * Hl + sl * (es - el))
    c = kr / (sr - s); er = R[4] / (g - 1.) + .5 * R[0] * wp.dot(ur, ur); us = ur + (s - qr) * n; es = c * (er / R[0] + (s - qr) * (s + R[4] / kr)); m0 = R[0] * qr
    return f5(m0 + sr * (c - R[0]), m0 * ur[0] + R[4] * n[0] + sr * (c * us[0] - R[0] * ur[0]), m0 * ur[1] + R[4] * n[1] + sr * (c * us[1] - R[0] * ur[1]), m0 * ur[2] + R[4] * n[2] + sr * (c * us[2] - R[0] * ur[2]), m0 * Hr + sr * (es - er))
@wp.func
def lim(q: f, dq: f, slope: f):          # q at the cell, dq to the neighbour, slope: gradient along the way there
    b = 2. * slope - dq
    if b * dq <= 0.: return q
    return q + .5 * dq * b * (dq + b) / (dq * dq + b * b + 1e-30)
@wp.func
def wide(q: f5): return d5(dd(q[0]), dd(q[1]), dd(q[2]), dd(q[3]), dd(q[4]))
@wp.func
def slim(q: d5): return f5(f(q[0]), f(q[1]), f(q[2]), f(q[3]), f(q[4]))
@wp.kernel
def k_prim(E: wp.array(dtype=d5), V: wp.array(dtype=f), g: f, W: wp.array(dtype=f5), G: wp.array(dtype=M53), hit: wp.array2d(dtype=wp.int32)):
    i = wp.tid(); G[i] = M53()
    if V[i] > 0.:
        W[i] = prim(slim(E[i]), V[i], g)          # prim holds density above 1e-6 kg/m3 and pressure above 50 Pa; the amounts in E are not touched, so no mass or energy is added, but the flow it gives is not true: every time is counted
        if W[i][0] <= 1e-6: hit[i, 0] = hit[i, 0] + 1
        if W[i][4] <= 50.: hit[i, 1] = hit[i, 1] + 1
@wp.kernel
def k_grad(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), N: wp.array(dtype=v3), W: wp.array(dtype=f5), V: wp.array(dtype=f), G: wp.array(dtype=M53)):
    k = wp.tid(); i = a[k]; j = b[k]
    if A[k] <= 0. or j < 0: return
    d = .5 * (W[j] - W[i]); n = N[k] * A[k]; m = wp.outer(d, n); wp.atomic_add(G, i, m * (1. / wp.max(V[i], 1e-12))); wp.atomic_add(G, j, m * (1. / wp.max(V[j], 1e-12)))          # mean less own value: wall faces drop out
v6 = wp.types.vector(length=6, dtype=wp.float32)
@wp.kernel
def k_grad1(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), N: wp.array(dtype=v3), W: wp.array(dtype=f5), G: wp.array(dtype=M53), O: wp.array(dtype=v6)):
    k = wp.tid(); i = a[k]; j = b[k]
    if A[k] <= 0. or j < 0: return
    m = wp.outer(.5 * (W[j] - W[i]), N[k] * A[k]); wp.atomic_add(G, i, m); wp.atomic_add(G, j, m); u = v6(); w = v6()
    for d in range(3):
        n = N[k][d] * A[k]; u[2 * d] = wp.max(n, 0.); u[2 * d + 1] = wp.max(-n, 0.); w[2 * d] = wp.max(-n, 0.); w[2 * d + 1] = wp.max(n, 0.)
    wp.atomic_add(O, i, u); wp.atomic_add(O, j, w)
@wp.kernel
def k_grad2(V: wp.array(dtype=f), H: wp.array(dtype=f), O: wp.array(dtype=v6), G: wp.array(dtype=M53)):          # each direction by its own room: the wider of its two openings times the cube's edge, not less than the volume. By the volume alone a cell with one side walled up had its slope 1 / (share filled) too steep
    i = wp.tid(); o = O[i]; g = G[i]
    for d in range(3):
        r = 1. / wp.max(wp.max(V[i], H[i] * wp.max(o[2 * d], o[2 * d + 1])), 1e-12)
        for c in range(5): g[c, d] = g[c, d] * r
    G[i] = g
# Slopes since 24 December 2026, 20 h: least squares over the open neighbours, from middle of gas to middle of gas, joined cells as one.  A field that rises linearly gives its slope back in every cell, however little of it is left (slope_test.py)
@wp.kernel
def k_open(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), N: wp.array(dtype=v3), O: wp.array(dtype=v6)):
    k = wp.tid(); i = a[k]; j = b[k]
    if A[k] <= 0.: return
    u = v6(); w = v6()
    for d in range(3): n = N[k][d] * A[k]; u[2 * d] = wp.max(n, 0.); u[2 * d + 1] = wp.max(-n, 0.); w[2 * d] = wp.max(-n, 0.); w[2 * d + 1] = wp.max(n, 0.)
    wp.atomic_add(O, i, u)
    if j >= 0: wp.atomic_add(O, j, w)
@wp.kernel
def k_mid(X: wp.array(dtype=v3), V: wp.array(dtype=f), Vs: wp.array(dtype=f), H: wp.array(dtype=f), O: wp.array(dtype=v6), Os: wp.array(dtype=v6), to: wp.array(dtype=wp.int32), M: wp.array(dtype=wp.vec4d)):          # a cell partly filled by a moving body: its gas lies away from the side the body has covered, fixed walls (Os: openings without the body) left out of it (exact for a flat face square to an axis)
    i = wp.tid()
    if V[i] <= 0.: return
    x = X[i]; q = 1. - V[i] / Vs[i]
    if q > 1e-4:
        for d in range(3):
            p = Os[i][2 * d]; m = Os[i][2 * d + 1]
            if p > 0. and m > 0.: x[d] = x[d] + .5 * H[i] * q * (O[i][2 * d] / p - O[i][2 * d + 1] / m)
    v = dd(V[i]); wp.atomic_add(M, to[i], wp.vec4d(v * dd(x[0]), v * dd(x[1]), v * dd(x[2]), v))
@wp.kernel
def k_mids(M: wp.array(dtype=wp.vec4d), to: wp.array(dtype=wp.int32), X: wp.array(dtype=v3), XG: wp.array(dtype=v3)):
    i = wp.tid(); m = M[to[i]]; XG[i] = X[i]
    if m[3] > dd(0.): XG[i] = v3(f(m[0] / m[3]), f(m[1] / m[3]), f(m[2] / m[3]))
@wp.kernel
def k_ls1(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), X: wp.array(dtype=v3), W: wp.array(dtype=f5), to: wp.array(dtype=wp.int32), G: wp.array(dtype=M53), O: wp.array(dtype=v6)):
    k = wp.tid(); i = a[k]; j = b[k]
    if A[k] <= 0. or j < 0: return
    if to[i] == to[j]: return
    d = X[j] - X[i]; w = A[k] / wp.max(wp.dot(d, d), 1e-20); m = wp.outer(W[j] - W[i], d * w); wp.atomic_add(G, to[i], m); wp.atomic_add(G, to[j], m); o = v6(d[0] * d[0], d[1] * d[1], d[2] * d[2], d[0] * d[1], d[0] * d[2], d[1] * d[2]) * w; wp.atomic_add(O, to[i], o); wp.atomic_add(O, to[j], o)
@wp.kernel
def k_ls2(O: wp.array(dtype=v6), G: wp.array(dtype=M53)):
    i = wp.tid(); o = O[i]; t = o[0] + o[1] + o[2]
    if t <= 0.: G[i] = M53(); return
    e = dd(1e-6); q = dd(1.) / dd(t); I = wp.inverse(wp.mat33d(dd(o[0]) * q + e, dd(o[3]) * q, dd(o[4]) * q, dd(o[3]) * q, dd(o[1]) * q + e, dd(o[5]) * q, dd(o[4]) * q, dd(o[5]) * q, dd(o[2]) * q + e)); g = G[i]; h = M53()          # e: a direction without any neighbour gets no slope
    for c in range(5):
        for d in range(3): h[c, d] = f((dd(g[c, 0]) * I[0, d] + dd(g[c, 1]) * I[1, d] + dd(g[c, 2]) * I[2, d]) * q)
    G[i] = h
@wp.struct
class Bound:
    kind: wp.array(dtype=wp.int32)          # 1, 2 open end: pressure outside (total pressure of what comes in), T0   3 mass flow (kg/s m2), T0
    p: wp.array(dtype=f)
    T: wp.array(dtype=f)
    m: wp.array(dtype=f)
@wp.kernel
def k_flux(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), N: wp.array(dtype=v3), X: wp.array(dtype=v3), W: wp.array(dtype=f5), G: wp.array(dtype=M53), B: Bound, g: f, R: f, dt: f, order: wp.int32, fix: f, gi: wp.array(dtype=wp.int32), dE: wp.array(dtype=d5), F: wp.array(dtype=d5)):
    k = wp.tid(); i = a[k]; j = b[k]; S = A[k]
    if S <= 0.: return
    n = N[k]; L = W[i]; Q = f5()
    if j < 0:
        q = -1 - j; un = L[1] * n[0] + L[2] * n[1] + L[3] * n[2]; cp = g * R / (g - 1.); K = own(L); e = B.kind[q]
        if e < 3:          # an open end.  Out: the outside pressure.  In: from rest outside, so with no sideways speed (gas let in with the speed of the cell behind it feeds itself and runs away)
            if un > 0.:
                K[4] = B.p[q]; K[0] = L[0] * wp.pow(B.p[q] / L[4], 1. / g); Q = flux(L, K, n, g, 1.)
            else:
                pr = wp.clamp(L[4] / B.p[q], .53, 1.); T = B.T[q] * wp.pow(pr, (g - 1.) / g); u = wp.sqrt(wp.max(2. * cp * (B.T[q] - T), 0.)); K = f5(pr * B.p[q] / (R * T), -u * n[0], -u * n[1], -u * n[2], pr * B.p[q]); Q = flux(K, K, n, g, 1.)
        else:
            T = B.T[q]; m = B.m[q]; u = 0.
            for _ in range(4): r = L[4] / (R * T); u = m / r; T = B.T[q] - u * u / (2. * cp)
            r = L[4] / (R * T); Q = f5(-m, m * u * n[0] + L[4] * n[0], m * u * n[1] + L[4] * n[1], m * u * n[2] + L[4] * n[2], -m * cp * B.T[q])
        Q = Q * (S * dt); wp.atomic_sub(dE, i, wide(Q)); wp.atomic_add(F, q, wide(Q))
        n4 = S * dt * L[4]; wp.atomic_add(dE, i, wide(f5(0., n4 * n[0], n4 * n[1], n4 * n[2], 0.))); return
    P = W[j]; Lq = own(L); Rq = own(P)
    if order > 1:
        d = X[j] - X[i]; Gi = G[gi[i]]; Gj = G[gi[j]]
        for c in range(5): dq = P[c] - L[c]; Lq[c] = lim(L[c], dq, Gi[c, 0] * d[0] + Gi[c, 1] * d[1] + Gi[c, 2] * d[2]); Rq[c] = lim(P[c], -dq, -(Gj[c, 0] * d[0] + Gj[c, 1] * d[1] + Gj[c, 2] * d[2]))
        if Lq[0] <= 0. or Lq[4] <= 0. or Rq[0] <= 0. or Rq[4] <= 0.: Lq = own(L); Rq = own(P)
    Q = flux(Lq, Rq, n, g, fix) * (S * dt); pi = L[4] * S * dt; pj = P[4] * S * dt          # the wall's push: own pressure over the open faces, taken off here
    wp.atomic_add(dE, i, wide(f5(-Q[0], pi * n[0] - Q[1], pi * n[1] - Q[2], pi * n[2] - Q[3], -Q[4]))); wp.atomic_add(dE, j, wide(f5(Q[0], Q[1] - pj * n[0], Q[2] - pj * n[1], Q[3] - pj * n[2], Q[4])))
@wp.kernel
def k_stage(E0: wp.array(dtype=d5), E: wp.array(dtype=d5), dE: wp.array(dtype=d5), W: wp.array(dtype=f5), V0: wp.array(dtype=f), V1: wp.array(dtype=f), h: f, to: wp.array(dtype=wp.int32), Q: wp.array(dtype=d5), VQ: wp.array(dtype=dd)):
    i = wp.tid(); j = i
    if V0[i] <= 0.: j = to[i]          # a cell just uncovered has no pressure of its own yet: that of the cell it joins
    w = -dd(W[j][4]) * (dd(V1[i]) - dd(V0[i])); e = E[i] + dE[i] + d5(dd(0.), dd(0.), dd(0.), dd(0.), w)
    if h > 0.: e = dd(.5) * (E0[i] + e)
    E[i] = e; m = to[i]; wp.atomic_add(Q, m, e); wp.atomic_add(VQ, m, dd(V1[i]))
@wp.kernel
def k_share(E: wp.array(dtype=d5), V: wp.array(dtype=f), to: wp.array(dtype=wp.int32), Q: wp.array(dtype=d5), VQ: wp.array(dtype=dd)):
    i = wp.tid(); m = to[i]
    if VQ[m] > dd(0.): E[i] = Q[m] * (dd(V[i]) / VQ[m])
@wp.kernel
def k_speed(W: wp.array(dtype=f5), V: wp.array(dtype=f), H: wp.array(dtype=f), g: f, s: wp.array(dtype=f)):
    i = wp.tid()
    if V[i] > 0.: w = W[i]; wp.atomic_max(s, 0, (wp.abs(w[1]) + wp.abs(w[2]) + wp.abs(w[3]) + 1.7 * wp.sqrt(g * w[4] / w[0])) / H[i])
# The law of entropy kept.  After a step of second order: a cell whose p / rho^g has fallen below the least lawful value AND below all that stood in it and round it before the step takes its flows of this step again by first order, which obeys the law.  What leaves one cell enters the other, so nothing is added or lost.
ROUND = 1e-4          # rounding of single precision, no more
@wp.func
def ent(W: f5, g: f): return W[4] / wp.pow(W[0], g)
@wp.func
def raw(E: d5, V: f, g: f):          # as prim without its floors; -1 where there is no gas or no heat left
    r = E[0] / dd(V); p = dd(g - 1.) * (E[4] - dd(.5) * (E[1] * E[1] + E[2] * E[2] + E[3] * E[3]) / E[0]) / dd(V)
    if r > dd(0.) and p > dd(0.): return f(p) / wp.pow(f(r), g)
    return f(-1.)
@wp.kernel
def k_ask(E: wp.array(dtype=d5), V: wp.array(dtype=f), V0: wp.array(dtype=f), W: wp.array(dtype=f5), g: f, s0: wp.array(dtype=f), to: wp.array(dtype=wp.int32), E0: wp.array(dtype=d5), Vo: wp.array(dtype=f), old: wp.int32, flag: wp.array(dtype=wp.int32), sm: wp.array(dtype=f)):
    i = wp.tid(); m = to[i]
    if V[i] <= 0.: return
    if old == 1 and Vo[i] > 0.:          # the second half step is blended with the state before the whole step: that stands among what was there
        so = raw(E0[i], Vo[i], g)
        if so > 0.: wp.atomic_min(sm, m, so)
    if raw(E[i], V[i], g) < s0[i] * (1. - ROUND): wp.atomic_max(flag, m, 1)
    if V0[i] > 0.: wp.atomic_min(sm, m, ent(W[i], g))
@wp.kernel
def k_round(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), W: wp.array(dtype=f5), g: f, to: wp.array(dtype=wp.int32), flag: wp.array(dtype=wp.int32), sm: wp.array(dtype=f)):
    k = wp.tid(); i = a[k]; j = b[k]
    if A[k] <= 0. or j < 0: return
    if flag[to[i]] > 0: wp.atomic_min(sm, to[i], ent(W[j], g))
    if flag[to[j]] > 0: wp.atomic_min(sm, to[j], ent(W[i], g))
@wp.kernel
def k_judge(E: wp.array(dtype=d5), V: wp.array(dtype=f), g: f, to: wp.array(dtype=wp.int32), flag: wp.array(dtype=wp.int32), sm: wp.array(dtype=f), turn: wp.int32, done: wp.array(dtype=wp.int32), n: wp.array(dtype=dd), hits: wp.array(dtype=wp.int32)):
    i = wp.tid(); m = to[i]
    if V[i] <= 0. or flag[m] == 0: return
    if raw(E[i], V[i], g) < sm[m] * (1. - ROUND):
        if done[m] > 0 and done[m] < turn: wp.atomic_add(n, 2, dd(1.))          # of first order already and still below: must not happen
        else: wp.atomic_max(done, m, turn); wp.atomic_add(n, 0, dd(1.)); wp.atomic_add(n, 1, E[i][0]); hits[i] = hits[i] + 1
@wp.kernel
def k_again(a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), N: wp.array(dtype=v3), X: wp.array(dtype=v3), W: wp.array(dtype=f5), G: wp.array(dtype=M53), g: f, dt: f, fix: f, to: wp.array(dtype=wp.int32), done: wp.array(dtype=wp.int32), turn: wp.int32, share: f, gi: wp.array(dtype=wp.int32), Q: wp.array(dtype=d5)):
    k = wp.tid(); i = a[k]; j = b[k]
    if A[k] <= 0. or j < 0: return
    di = done[to[i]]; dj = done[to[j]]
    if di != turn and dj != turn: return
    if (di > 0 and di < turn) or (dj > 0 and dj < turn): return          # this face is of first order already
    L = W[i]; P = W[j]; d = X[j] - X[i]; Gi = G[gi[i]]; Gj = G[gi[j]]; Lq = own(L); Rq = own(P)
    for c in range(5): dq = P[c] - L[c]; Lq[c] = lim(L[c], dq, Gi[c, 0] * d[0] + Gi[c, 1] * d[1] + Gi[c, 2] * d[2]); Rq[c] = lim(P[c], -dq, -(Gj[c, 0] * d[0] + Gj[c, 1] * d[1] + Gj[c, 2] * d[2]))
    if Lq[0] <= 0. or Lq[4] <= 0. or Rq[0] <= 0. or Rq[4] <= 0.: Lq = own(L); Rq = own(P)
    q = wide((flux(L, P, N[k], g, fix) - flux(Lq, Rq, N[k], g, fix)) * (A[k] * dt * share)); wp.atomic_sub(Q, to[i], q); wp.atomic_add(Q, to[j], q)
@wp.kernel
def k_gate(gate: wp.array(dtype=wp.int32), a: wp.array(dtype=wp.int32), b: wp.array(dtype=wp.int32), A: wp.array(dtype=f), N: wp.array(dtype=v3), W: wp.array(dtype=f5), g: f, dt: f, to: wp.array(dtype=wp.int32), done: wp.array(dtype=wp.int32), S: wp.array(dtype=dd)):          # mass through the faces of the gate this half step, and through those of them set to first order
    k = gate[wp.tid()]; i = a[k]; j = b[k]
    if A[k] <= 0. or j < 0: return
    q = flux(W[i], W[j], N[k], g, 0.); m = dd(wp.abs(q[0]) * A[k] * dt * .5); wp.atomic_add(S, 0, m)
    if done[to[i]] > 0 or done[to[j]] > 0: wp.atomic_add(S, 1, m)
@wp.kernel
def k_law(E: wp.array(dtype=d5), V: wp.array(dtype=f), W: wp.array(dtype=f5), g: f, s0: wp.array(dtype=f), tol: f, low: wp.array(dtype=f), now: wp.array(dtype=dd)):          # entropy: s = p / rho^g may not lie below the least s of the gases there at the start and let in
    i = wp.tid()
    if V[i] <= 0.: return
    q = W[i]; r = q[4] / (wp.pow(q[0], g) * s0[i]); low[i] = wp.min(low[i], r); wp.atomic_add(now, 0, dd(1.)); wp.atomic_add(now, 1, E[i][0])
    if r < 1. - tol: wp.atomic_add(now, 2, dd(1.)); wp.atomic_add(now, 3, E[i][0])
@wp.kernel
def k_mask(m: wp.array(dtype=f), G: wp.array(dtype=M53)): i = wp.tid(); G[i] = G[i] * m[i]
class Gas:
    "cells X (n,3), V, H (cube edge); faces a, b, A, N; bounds list of dict(kind, p, T, m); mover(t) -> (V, A, to) as warp arrays, or None when nothing moves"
    def __init__(s, X, V, H, a, b, A, N, bounds, R=287.05, g=1.4, co=.45, order=2, fix=.0, dev=None, mover=None, small=.5, lab=None, cls=None, keep=True, slope='ls'):
        s.cls = np.zeros(len(V), int) if cls is None else np.asarray(cls, int); s.keep = keep          # cls: gas of class c can only come from cells and boundaries ('cls') of class c or less
        s.dev = dev or ('cuda:0' if wp.is_cuda_available() else 'cpu'); s.n = len(V); s.R, s.g, s.co, s.order, s.fix, s.mover, s.small = R, g, co, order, fix, mover, small; A_ = lambda q, t: wp.array(q, dtype=t, device=s.dev)
        s.Xn, s.Vn, s.Hn, s.an, s.bn, s.An = X, np.asarray(V, float), H, a, b, np.asarray(A, float); s.X, s.V, s.H = A_(X, v3), A_(V, f), A_(H, f); s.a, s.b, s.A, s.N = A_(a, wp.int32), A_(b, wp.int32), A_(A, f), A_(N, v3); z = lambda t, n=s.n: wp.zeros(n, dtype=t, device=s.dev)
        s.E, s.E0, s.dE, s.W, s.Q, s.VQ, s.G, s.V1, s.sp = z(d5), z(d5), z(d5), z(f5), z(d5), z(dd), z(M53), z(f), z(f, 1); wp.copy(s.V1, s.V); s.dev_arr = A_; s.to = A_(merge(s.Vn, H, a, b, s.An, small, lab), wp.int32); s.nb = max(1, len(bounds)); s.F = z(d5, s.nb); s.B = Bound(); s.t = 0.; s.steps = 0; s.hit = z(wp.int32, (s.n, 2)); s.looks = 0; s.low = wp.full(s.n, 1e9, dtype=f, device=s.dev); s.now = z(dd, 4); s.law = np.zeros(6); s.s0 = np.full(int(s.cls.max()) + 1, 1e30); s.S0 = z(f); s.flag, s.done, s.kh = z(wp.int32), z(wp.int32), z(wp.int32); s.sm = z(f); s.kn = z(dd, 3); s.S2 = z(dd, 2); s.gate = None; s.set_gate(np.where((b >= 0) & (np.asarray(lab)[a] != np.asarray(lab)[np.maximum(b, 0)]))[0]) if lab is not None else None; s.mask = None; s.slope = slope; s.O = z(v6); s.XG = wp.clone(s.X); s.MG = z(wp.vec4d); s.Vs = A_(V, f); s.self = A_(np.arange(s.n), wp.int32); s.still = False; s.Os = z(v6); wp.launch(k_open, len(a), [s.a, s.b, s.A, s.N], [s.Os], device=s.dev); s.bn_ = [dict(q) for q in bounds]; s._least()
        for k in ('kind', 'p', 'T', 'm'): setattr(s.B, k, A_([q.get(k, 0) for q in bounds] or [0], wp.int32 if k == 'kind' else f))
    def bound(s, k, v): getattr(s.B, k).assign(np.asarray(v, np.float32)); [q.__setitem__(k, float(x)) for q, x in zip(s.bn_, v)]; s._least()
    def _least(s):          # a boundary given by its flow has no pressure of its own and is left out
        for c in range(len(s.s0)): s.s0[c] = min([s.s0[c]] + [q['p'] / (q['p'] / (s.R * q['T'])) ** s.g for q in s.bn_ if q.get('p') and q.get('T') and q.get('cls', 0) <= c])
        s.S0.assign(s.s0[s.cls].astype(np.float32))
    def watch(s, tol=.01):
        "the law of entropy, looked at now (call it often): p / rho^gamma may not lie more than tol below the least of all gas at the start and let in since. Heat taken by walls lowers it lawfully"
        if s.steps == 0 and s.law[0] == 0: s.pr()
        s.now.zero_(); wp.launch(k_law, s.n, [s.E, s.V, s.W, s.g, s.S0, tol, s.low, s.now], device=s.dev); q = s.now.numpy(); a, b = q[2] / q[0], q[3] / q[1]; s.law += [1, a, b, 0, 0, 0]; s.law[3:5] = np.maximum(s.law[3:5], [a, b]); s.law[5] = a; return a, b
    def marks(s): return dict(mk_low=s.low.numpy(), mk_law=s.law, mk_hit=s.hit.numpy(), mk_s=[s.looks, *s.s0], mk_kn=s.kn.numpy(), mk_kh=s.kh.numpy(), mk_S2=s.S2.numpy())          # counts go into a saved state and come back with it
    def remark(s, q):
        if 'mk_law' in q.files: s.low.assign(q['mk_low']); s.law[:] = q['mk_law']; s.hit.assign(q['mk_hit']); s.looks = int(q['mk_s'][0]); s.s0[:] = np.minimum(s.s0, q['mk_s'][1:]); s._least(); s.kn.assign(q['mk_kn']); s.kh.assign(q['mk_kh']); s.S2.assign(q['mk_S2'])
        else: print('the state taken up was saved before the counters: floors and entropy are counted from here on only', flush=True)
    def kept(s):
        "how often the law was kept by first order: share of cells per half step, share of mass, cells below in spite of it, and where most"
        n = s.kn.numpy(); h = s.kh.numpy(); w = np.argsort(-h)[:4]; m = max(float(s.E.numpy()[:, 0].sum()), 1e-30); k = max(2 * s.steps, 1); S = s.S2.numpy(); return dict(of_port_flow=float(S[1] / S[0]) if S[0] > 0 else None, cells=float(n[0] / k / s.n), mass=float(n[1] / k / m), in_spite=int(n[2]), ever=int((h > 0).sum()), most=[[int(i), int(h[i]), np.round(np.asarray(s.Xn)[i] / .0254, 2).tolist()] for i in w if h[i]])
    def lawful(s):
        "what watch has seen: looks, share of cells and of mass below the law (mean, most), least s over the least lawful one, and where"
        if not s.law[0]: return 'not watched'
        l = s.low.numpy(); w = np.argsort(l)[:4]; n = s.law[0]; return dict(looks=int(n), cells_mean=float(s.law[1] / n), mass_mean=float(s.law[2] / n), cells_most=float(s.law[3]), mass_most=float(s.law[4]), least=float(l.min()), ever_below=int((l < .99).sum()), ever_under_half=int((l < .5).sum()), worst=[[int(i), round(float(l[i]), 3), np.round(np.asarray(s.Xn)[i] / .0254, 2).tolist()] for i in w if l[i] < .99])
    def start(s, p, T, u=None): p, T = np.broadcast_to(p, s.n), np.broadcast_to(T, s.n); u = np.zeros((s.n, 3)) if u is None else u; r = p / (s.R * T); V = s.V.numpy(); s.s0[:] = 1e30; s.low.fill_(1e9); s.law[:] = 0; s.hit.zero_(); s.looks = 0; sv = p / r ** s.g; [s.s0.__setitem__(c, min(s.s0[c], float(sv[(V > 0) & (s.cls <= c)].min()))) for c in range(len(s.s0))]; s._least(); s.kn.zero_(); s.kh.zero_(); s.S2.zero_(); s.E.assign(np.c_[r, r[:, None] * u, p / (s.g - 1) + .5 * r * (u ** 2).sum(1)].astype(float) * V[:, None]); s.pr()
    def pr(s): s.looks += 1; wp.launch(k_prim, s.n, [s.E, s.V, s.g], [s.W, s.G, s.hit], device=s.dev)
    def dt(s): s.sp.zero_(); wp.launch(k_speed, s.n, [s.W, s.V, s.H, s.g], [s.sp], device=s.dev); return s.co / max(float(s.sp.numpy()[0]), 1e-9)
    def middles(s, V, Am, to): s.O.zero_(); s.MG.zero_(); wp.launch(k_open, s.a.shape[0], [s.a, s.b, Am, s.N], [s.O], device=s.dev); wp.launch(k_mid, s.n, [s.X, V, s.Vs, s.H, s.O, s.Os, to], [s.MG], device=s.dev); wp.launch(k_mids, s.n, [s.MG, to, s.X], [s.XG], device=s.dev)
    def slopes(s, V, V1, Am, to, k):
        "slope: ls least squares; room each direction by its own room; old by the volume alone, false in cut cells, kept to show the fault"
        nf = s.a.shape[0]
        if s.order < 2: return s.X, s.self
        if s.slope == 'ls':
            if k == 0 and (s.mover or not s.still): s.middles(V1, Am, to); s.still = not s.mover          # once a step, places at its end
            s.O.zero_(); wp.launch(k_ls1, nf, [s.a, s.b, Am, s.XG, s.W, to], [s.G, s.O], device=s.dev); wp.launch(k_ls2, s.n, [s.O], [s.G], device=s.dev); return s.XG, to
        if s.slope == 'room': s.O.zero_(); wp.launch(k_grad1, nf, [s.a, s.b, Am, s.N, s.W], [s.G, s.O], device=s.dev); wp.launch(k_grad2, s.n, [V, s.H, s.O], [s.G], device=s.dev)
        else: wp.launch(k_grad, nf, [s.a, s.b, Am, s.N, s.W, V], [s.G], device=s.dev)
        return s.X, s.self
    def step(s, dt):
        nf = s.a.shape[0]; wp.copy(s.E0, s.E)
        if s.mover: V1, Am, to = s.mover(s.t, dt)
        else: V1, Am, to = s.V, s.A, s.to
        for k in (0, 1):
            V = s.V if k == 0 else V1; wp.launch(k_prim, s.n, [s.E, V, s.g], [s.W, s.G, s.hit], device=s.dev)
            s.looks += 1
            X, gi = s.slopes(V, V1, Am, to, k)
            if s.mask is not None: wp.launch(k_mask, s.n, [s.mask, s.G], device=s.dev)
            s.dE.zero_(); s.Q.zero_(); s.VQ.zero_()
            wp.launch(k_flux, nf, [s.a, s.b, Am, s.N, X, s.W, s.G, s.B, s.g, s.R, dt, s.order, s.fix, gi], [s.dE, s.F], device=s.dev)
            wp.launch(k_stage, s.n, [s.E0, s.E, s.dE, s.W, s.V, V1, float(k), to], [s.Q, s.VQ], device=s.dev); wp.launch(k_share, s.n, [s.E, V1, to, s.Q, s.VQ], device=s.dev)
            if s.keep and s.order > 1:
                s.done.zero_()
                for q in (1, 2, 3): s.flag.zero_(); s.sm.fill_(1e30); wp.launch(k_ask, s.n, [s.E, V1, V, s.W, s.g, s.S0, to, s.E0, s.V, k, s.flag, s.sm], device=s.dev); wp.launch(k_round, nf, [s.a, s.b, Am, s.W, s.g, to, s.flag, s.sm], device=s.dev); wp.launch(k_judge, s.n, [s.E, V1, s.g, to, s.flag, s.sm, q, s.done, s.kn, s.kh], device=s.dev); wp.launch(k_again, nf, [s.a, s.b, Am, s.N, X, s.W, s.G, s.g, dt, s.fix, to, s.done, q, 1. - .5 * k, gi, s.Q], device=s.dev); wp.launch(k_share, s.n, [s.E, V1, to, s.Q, s.VQ], device=s.dev)
                if s.gate is not None: wp.launch(k_gate, s.gate.shape[0], [s.gate, s.a, s.b, Am, s.N, s.W, s.g, dt, to, s.done, s.S2], device=s.dev)
        if s.mover: wp.copy(s.V, V1)
        s.t += dt; s.steps += 1
    def set_gate(s, k): s.gate = s.dev_arr(np.asarray(k, np.int32), wp.int32) if len(k) else None; s.S2.zero_()          # faces of a port: kept() says how much of the flow through them went by first order
    def floored(s):
        "how often the two floors in prim held a value up since the start: [density, pressure]; if any, where: cells, share of all cell looks, the worst cells with their places in metres"
        h = s.hit.numpy().astype(np.int64); q = dict(density=int(h[:, 0].sum()), pressure=int(h[:, 1].sum()))
        if q['density'] or q['pressure']: t = h.sum(1); w = np.argsort(-t)[:5]; q.update(cells=int((t > 0).sum()), share=float(t.sum() / max(s.looks, 1) / s.n), worst=[[int(i), int(t[i]), np.round(np.asarray(s.Xn)[i], 4).tolist()] for i in w if t[i]])
        return q
    def out(s): return s.F.numpy() / 2          # what has left through each boundary since the start: mass, momentum, energy
    def run(s, end, every=0, do=None):
        k = 0
        while s.t < end - 1e-12:
            s.pr(); s.step(min(s.dt(), end - s.t + 1e-13)); k += 1
            if k % 50 == 0: s.pr(); s.watch()
            if do and k % every == 0: do(s)
    def prims(s): s.pr(); return s.W.numpy()
def merge(V, H, a, b, A, small=.5, lab=None):
    "a cell under `small` of its cube joins the neighbour across its widest opening, until the group is large enough"
    # lab: spaces parted by a throat; a small cell looks for its partner on its own side first, or the throat is not felt
    if lab is not None: A = np.where((b >= 0) & (np.asarray(lab)[a] != np.asarray(lab)[np.maximum(b, 0)]), 1e-3, 1.) * A
    n = len(V); to = np.arange(n); full = np.asarray(H, float) ** 3; ok = (V >= small * full) | (V <= 0); i = (b >= 0) & (A > 0); a, b, A = a[i], b[i], A[i]
    for _ in range(12):
        bad = ~ok[to]; bad &= V > 0
        if not bad.any(): break
        x = np.r_[a, b]; y = np.r_[b, a]; w = np.r_[A, A] * (1 + (V[to[y]] >= small * full[to[y]])); k = bad[x] & (to[x] != to[y]); x, y, w = x[k], y[k], w[k]
        if not len(x): break
        r = to[x]; o = np.lexsort((w, r)); r, y = r[o], y[o]; last = np.r_[r[1:] != r[:-1], True]; r, y = r[last], to[y[last]]; good = ok[y] | (y < r); to[r[good]] = y[good]
        while (to[to] != to).any(): to = to[to]
        s = np.zeros(n); np.add.at(s, to, np.where(V > 0, V, 0)); ok = ok | (s >= small * full)
    return to.astype(np.int32)
