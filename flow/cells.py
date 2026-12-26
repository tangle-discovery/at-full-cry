"""Cuts a cubic grid with solids: cells and faces for gas3d. The shape is read as samples at one fine pitch s everywhere; a cell of level l is n*2^(L-l) samples wide.
Inside a cell, samples that touch belong together; what does not touch becomes a cell of its own (so a thin plate parts the gas on its two sides).
Labels of a sample: 0 solid, 1..99 gas standing still, 100+z moving zone z (the round space a valve or piston runs in, with the body in it), 200+q beyond boundary q."""
import numpy as np, numba as nb
@nb.njit(cache=True)
def _slab(M, C, prev, lev, nc, L, n, cid, V, X, Hs, lab, ix, fa, fb, fd, fA, fx, nf):
    "M[z,y,x] labels of one coarse layer, C ids written here, prev ids of the sample layer below (-1 none, -2-q boundary); returns counters"
    nz, ny, nx = M.shape; w0 = nz; st = np.empty((nz * nz * nz, 3), np.int64); pa = np.empty(4096, np.int64); pc = np.empty(4096, np.int64); p0 = np.empty(4096, np.int64); p1 = np.empty(4096, np.int64)
    for J in range(ny // w0):
        for I in range(nx // w0):
            l = lev[J, I]; w = w0 >> l
            for k0 in range(0, w0, w):
                for j0 in range(J * w0, (J + 1) * w0, w):
                    for i0 in range(I * w0, (I + 1) * w0, w):
                        for k in range(k0, k0 + w):
                            for j in range(j0, j0 + w):
                                for i in range(i0, i0 + w):
                                    if C[k, j, i] != -1 or M[k, j, i] == 0: continue
                                    q = M[k, j, i]
                                    if q >= 200: C[k, j, i] = -2 - (q - 200); continue
                                    top = 1; st[0, 0] = k; st[0, 1] = j; st[0, 2] = i; C[k, j, i] = cid; cnt = 0; sx = sy = sz = 0.
                                    while top:
                                        top -= 1; a, b, c = st[top]; cnt += 1; sx += c; sy += b; sz += a
                                        for d in range(6):
                                            e = a + (d == 0) - (d == 1); f = b + (d == 2) - (d == 3); g = c + (d == 4) - (d == 5)
                                            if e < k0 or e >= k0 + w or f < j0 or f >= j0 + w or g < i0 or g >= i0 + w: continue
                                            if M[e, f, g] == q and C[e, f, g] == -1: C[e, f, g] = cid; st[top, 0] = e; st[top, 1] = f; st[top, 2] = g; top += 1
                                    V[cid] = cnt; X[cid, 0] = sx / cnt; X[cid, 1] = sy / cnt; X[cid, 2] = sz / cnt; Hs[cid] = w; lab[cid] = q; ix[cid, 0] = i0; ix[cid, 1] = j0; ix[cid, 2] = k0; cid += 1
                        # inside the cell two labels may meet as well: a zone's cell and the port around it
                        for d in range(3):
                            m = 0
                            for k in range(k0, k0 + w):
                                for j in range(j0, j0 + w):
                                    for i in range(i0, i0 + w):
                                        c = C[k, j, i]
                                        if c == -1: continue
                                        edge = (i == i0) if d == 0 else (j == j0) if d == 1 else (k == k0)
                                        if d == 0: o = C[k, j, i - 1] if i > 0 else -1
                                        elif d == 1: o = C[k, j - 1, i] if j > 0 else -1
                                        else: o = C[k - 1, j, i] if k > 0 else prev[j, i]
                                        if o == -1 or o == c or (o < 0 and c < 0): continue
                                        key = (o + 1000) * 4000000000 + (c + 1000); h = -1
                                        for u in range(m):
                                            if pa[u] == key: h = u; break
                                        if h < 0: h = m; pa[m] = key; pc[m] = 0; p0[m] = 1 << 40; p1[m] = -1; m += 1
                                        pc[h] += 1; p0[h] = min(p0[h], i); p1[h] = max(p1[h], i + 1)
                            for u in range(m): fa[nf] = pa[u] // 4000000000 - 1000; fb[nf] = pa[u] % 4000000000 - 1000; fd[nf] = d; fA[nf] = pc[u]; fx[nf, 0] = p0[u]; fx[nf, 1] = p1[u]; nf += 1
    return cid, nf
def cut(layer, lo, shape, h0, L=0, n=4, level=None, cap=4_000_000, say=None):
    """layer(k, z) -> labels [n*2^L, ny, nx] uint8 at the sample centres of coarse layer k; lo corner, shape coarse cells (x, y, z), h0 coarse cube; level(x, y, z of coarse centres) -> 0..L
    returns dict of cells (V, X, H, lab, ix) and faces (a, b, d axis, A, x extent); boundary faces have b = -1-q, their direction in `s` (+1: boundary lies at the upper side)"""
    w0 = n << L; s = h0 / w0; nx, ny, nz = shape; V = np.zeros(cap); X = np.zeros((cap, 3)); Hs = np.zeros(cap, np.int32); lab = np.zeros(cap, np.uint8); ix = np.zeros((cap, 3), np.int32); m = 4 * cap; fa = np.zeros(m, np.int64); fb = np.zeros(m, np.int64); fd = np.zeros(m, np.int8); fA = np.zeros(m); fx = np.zeros((m, 2)); cid = nf = 0
    lv = np.zeros((nz, ny, nx), np.int8)
    if level is not None: g = [lo[i] + (np.arange(q) + .5) * h0 for i, q in enumerate(shape)]; lv[:] = level(g[0][None, None], g[1][None, :, None], g[2][:, None, None])
    prev = np.full((ny * w0, nx * w0), -1, np.int32)
    for k in range(nz):
        M = layer(k, lo[2] + (k * w0 + np.arange(w0) + .5) * s); C = np.full(M.shape, -1, np.int32); c0 = cid
        cid, nf = _slab(M, C, prev, lv[k], 0, L, n, cid, V, X, Hs, lab, ix, fa, fb, fd, fA, fx, nf); X[c0:cid, 2] += k * w0; ix[c0:cid, 2] += k * w0; prev = C[-1]
        if cid > cap * .97 or nf > m * .97: raise RuntimeError('more cells than room: raise cap')
        if say and k % say == 0: print(f'layer {k}/{nz}: {cid} cells', flush=True)
    a, b, sg = fa[:nf].copy(), fb[:nf].copy(), np.ones(nf); i = a < 0; a[i], b[i] = fb[:nf][i], fa[:nf][i] + 1; sg[i] = -1; j = fb[:nf] < 0; b[j] = fb[:nf][j] + 1; N = np.zeros((nf, 3)); N[np.arange(nf), fd[:nf]] = sg
    return dict(V=V[:cid] * s ** 3, X=np.asarray(lo) + (X[:cid] + .5) * s, H=Hs[:cid] * s, lab=lab[:cid], ix=ix[:cid], a=a, b=b, N=N, d=fd[:nf], A=fA[:nf] * s * s, ex=lo[0] + fx[:nf] * s, s=s, lo=np.asarray(lo, float), n=n)
