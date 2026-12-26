"""The gas space of the smokebox, cut out of the machine's own solids (dense/out, through pick.py). Inches in, metres out.
Right half (y<0), mirrored at the middle plane: the left half also holds the blower pipe and the pump's exhaust pipe, which are left out.
Taken as they stand: exhaust pipe bore, nozzle bore with its four lugs, header branches, ball joints and steam pipes, damper box, flap opening, apron.
Read from the solids and drawn again: shell bore, rings, petticoat and stack bores (smallest radius at each height).
Thin plates (diaphragm, table, damper box, petticoat) keep the face that guides the main flow and are thickened on the other side to 1 in, so that the mesh can hold them.
Left out: bolts, rivets, clamps, stays, superheater elements in the damper box, cinders. The netting is a sheet with a pressure loss, not wires.
  python front_geom.py OUT.stl   writes the surface with its patches and prints every size it read"""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../dense'); os.chdir(D + '/../dense')
import manifold3d as m3, pick, kit
M, CS = m3.Manifold, m3.CrossSection; ADD = m3.OpType.Add
import layout as L
XS, ZC = float(L.X_STACK), float(L.SBZ)
S = pick.Pieces(['smokebox', 'firebox', 'cylinders', 'boiler'], os.environ.get('FLOW_SOLIDS'))
def V(sel, k=None): I = S.take(sel); I = I if k is None else [I[k]]; return np.vstack([S.mesh(i)[0] for i in I])
def solid(sel):
    o = []
    for i in S.take(sel): v, f = S.mesh(i); o.append(M(m3.Mesh(np.asarray(v, np.float32), np.asarray(f, np.uint32))))
    return M.batch_boolean(o, ADD) if len(o) > 1 else o[0]
def rmin(sel, lo=-1e9, hi=1e9): v = V(sel); v = v[(v[:, 0] > lo) & (v[:, 0] < hi)]; return float(np.hypot(v[:, 1], v[:, 2] - ZC).min())
def bore(sel, z0, z1, n):
    "smallest radius about the stack axis at n heights, by cutting the solid"
    s = solid(sel); o = []
    for z in np.linspace(z0, z1, n):
        c = s.slice(float(z)).to_polygons(); r = 1e9
        for p in c:
            q = np.array(p) - (XS, 0); a, b = q, np.roll(q, -1, 0); d = b - a; t = np.clip(-(a * d).sum(1) / np.maximum((d * d).sum(1), 1e-12), 0, 1); r = min(r, np.hypot(*(a + d * t[:, None]).T).min())
        o.append((float(z), r))
    return o
def revz(p, n=96): return M.revolve(CS([[(float(r), float(z)) for r, z in p]]), n).translate((XS, 0, 0))
def rod(r, x0, x1, n=128): return M.cylinder(x1 - x0, r, r, n).rotate((0, 90, 0)).translate((x0, 0, ZC))
def box(x0, x1, y0, y1, z0, z1): return M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def lim(sel): v = V(sel); return v.min(0), v.max(0)
def build(lugs=True, half=True):
    G = {}; g = lambda k, v: G.__setitem__(k, np.round(v, 3).tolist() if hasattr(v, '__len__') else round(float(v), 3)); T = float(V('firebox/front tube sheet')[:, 0].max()); X0 = 148.4
    rs = [rmin('boiler/front ring'), rmin('smokebox/smokebox liner plate'), rmin('smokebox/middle ring'), rmin('smokebox/smokebox shell plate', lo=206), rmin('smokebox/front ring')]; g('bores first, liner, middle ring, shell, front ring', rs)
    mr, fr = lim('smokebox/middle ring'), lim('smokebox/front ring'); room = [rod(rs[0], X0, lim('smokebox/smokebox liner plate')[0][0] + .01), rod(rs[1], lim('smokebox/smokebox liner plate')[0][0], mr[0][0] + .01), rod(rs[2], mr[0][0], mr[1][0]), rod(rs[3], mr[1][0] - .01, fr[0][0] + .01), rod(rs[4], fr[0][0], fr[1][0] + .01), rod(27., fr[1][0], fr[1][0] + 4.6)]
    # petticoat and stack
    pz0 = lim('smokebox/petticoat lip bead')[0][2] + .3 if len(S.take('smokebox/petticoat lip bead')) else lim('smokebox/stack extension (petticoat)')[0][2]; pz1 = lim('smokebox/stack extension (petticoat)')[1][2]; st = lim('smokebox/stack casting')[1][2]
    P = bore('smokebox/stack extension (petticoat)', pz0 + .06, pz1 - .02, 60); Q = [q for q in bore('smokebox/stack casting', pz1 + .3, st - .05, 14)]; B = P + Q; (za, ra), (zb, rb) = B[-3], B[-2]; B[-1] = (st, rb + (rb - ra) / (zb - za) * (st - zb));          # the rounded lip of the last half inch left off: the taper runs straight to the top
    g('petticoat lip z, r', B[0]); k = min(B, key=lambda b: b[1]); g('choke z, r', k); g('stack top z, r', B[-1])
    stackbore = revz([(0, B[0][0])] + [(r, z) for z, r in B] + [(0, st)]); tin = revz([(r, z) for z, r in B] + [(B[-1][1] + 1.2, st), (B[-1][1] + 1.2, 166)] + [(r + 1.0, z) for z, r in B[::-1] if 118 < z < 160] + [(B[0][1] + .5, B[0][0] + .55), (B[0][1] + .35, B[0][0])])
    # nozzle: the solids themselves; the blower ring's cavity is filled
    noz = [solid('smokebox/exhaust pipe'), solid('smokebox/exhaust nozzle with blower ring')] + ([solid('smokebox/nozzle internal projection')] if lugs else [])
    nz = lim('smokebox/exhaust nozzle with blower ring')[1][2]; g('nozzle top z', nz); ez = lim('smokebox/exhaust pipe')[0][2] + 1.5; noz.append(revz([(4.25, 97.), (5.25, 97.), (5.25, nz - .15), (3.95 + .35, nz - .05)])); noz = M.batch_boolean(noz, ADD); 
    if not lugs: noz = noz + revz([(3.625, nz - .7), (4.4, nz - .7), (4.4, nz - .02), (3.625, nz - .02)])          # the lug slots filled: a round nozzle of the same bore
    a = noz.slice(nz - .1).to_polygons(); n0 = noz.slice(nz - .1); A = (CS.circle(4.1, 128).translate((XS, 0)) - n0).area(); g('clear area at the lugs, sq in', A)
    pipebore = revz([(0, ez), (5.6, ez), (5.6, nz - .3), (4., nz + .2), (0, nz + .2)])
    fluid = M.batch_boolean(room, ADD) + pipebore; bodies = [noz]
    # plates
    tb = lim('smokebox/table plate, middle'); tw = lim('smokebox/table plate, wing'); dg = lim('smokebox/diaphragm plate, middle'); ap = lim('smokebox/adjustable apron'); al = lim('smokebox/apron lip of the table plate'); dt = lim('smokebox/damper table plate'); zt = tb[1][2]; g('table top z, front edge x', [zt, tb[1][0]]); g('diaphragm x', dg[1][0]); g('apron lower edge x, z', [ap[1][0], ap[0][2]])
    pan = lim('smokebox/nozzle pan'); g('nozzle pan r, bottom z', [pan[1][0] - XS, pan[0][2]])
    bodies += [box(dg[0][0], tb[1][0], -40, 40, zt - 1., zt) - M.cylinder(3, 9.2, 9.2, 72).translate((XS, 0, zt - 2)), revz([(6.45, pan[0][2]), (9.1, zt - 1.1), (9.3, zt), (8.0, zt), (6.45, pan[0][2] + .9)]) + revz([(4.9, pan[0][2] - .1), (6.6, pan[0][2] - .1), (6.6, pan[0][2] + .8), (4.9, pan[0][2] + .8)])]
    bodies += [box(dg[1][0] - 1., dg[1][0], -40, 40, zt - .5, 160)]                                # diaphragm
    bodies += [M.hull_points(np.array([(x, y, z) for x, z in ((al[0][0], zt), (al[0][0] + 1.4, zt), (ap[1][0], ap[0][2]), (ap[1][0] - 1.1, ap[0][2])) for y in (-ap[1][1] - 2, ap[1][1] + 2)]))]
    bw = dt[1][1]; o0, o1 = [float(V('smokebox/damper opening stop bar', k)[:, 0].mean()) for k in (0, 1)]; g('damper opening x', [o0 + .9, o1]); g('damper box half width', bw)
    bodies += [(box(153.7, dg[1][0], -bw, bw, zt - 1.2, zt - .2) + M.hull_points(np.array([(x, y, z) for x, z in ((X0 - .1, 104.3), (X0 - .1, 103.0), (153.9, zt - 1.2), (153.9, zt - .2)) for y in (-bw, bw)]))) - box(o0 + .9, o1, -21.6, 21.6, 98, 103)]
    bx = lim('smokebox/damper box side plate'); bodies += [box(X0 - .1, dg[1][0], s * bw - .5, s * bw + .5, zt - .5, bx[1][2]) for s in (1, -1)] + [box(X0 - .1, dg[1][0], -bw, bw, bx[1][2], bx[1][2] + 1)]
    hd = lim('firebox/superheater header'); bodies += [box(X0 - .1, hd[1][0], -hd[1][1], hd[1][1], hd[0][2], hd[1][2])]
    pipes = [solid('smokebox/' + q) for q in ('steam pipe header branch', 'steam pipe ball ring', 'steam pipe loose flange', 'steam pipe, inside the smokebox', 'steam pipe lower flange', 'steam pipe lower ball ring')]; fill = [M.batch_hull([M.sphere(3.4, 24).translate(tuple(p)), M.sphere(3.4, 24).translate(tuple(q))]) for s in (1, -1) for p, q in zip([(168, s * 16, 146.7), (178, s * 16, 146.7), (184, s * 20, 141), (184, s * 28, 118)], [(178, s * 16, 146.7), (184, s * 20, 141), (184, s * 28, 118), (184, s * 40, 106)])]
    bodies += pipes + fill
    fluid = (fluid - M.batch_boolean(bodies, ADD) - tin) + (stackbore - noz)
    # the gas comes in over the field of tube and flue ends, a short way ahead of the sheet
    te = [i for q in ('firebox/fire tube', 'firebox/superheater flue') for i in S.take(q)]; c = np.array([(np.r_[S.lo[i][1], S.hi[i][1]].mean(), np.r_[S.lo[i][2], S.hi[i][2]].mean(), (S.hi[i][1] - S.lo[i][1]) / 2) for i in te]); g('tubes and flues', len(te)); G['tube ends'] = c.round(2).tolist()
    hull = M.batch_hull([M.cylinder(3.2, r, r, 12).rotate((0, 90, 0)).translate((X0 - 3., y, z)) for y, z, r in c]); fluid = fluid + hull; g('field of tube ends, sq ft', hull.slice(0).area() / 144 if False else hull.volume() / 3.2 / 144)
    parts = sorted(fluid.decompose(), key=lambda q: -q.volume()); f = parts[0]; g('gas space whole, cu ft', f.volume() / 1728); g('parts dropped, cu in', sum(q.volume() for q in parts[1:])); g('smokebox ahead of the diaphragm, cu ft', (f ^ box(dg[1][0], 240, -45, 45, zt, pz0 + 50)).volume() / 1728); f = f ^ box(100, 260, -50, 3 if half else 50, 60, 200); return f, G, dict(X0=X0, top=st, ez=ez, nz=nz, B=B, dia=float(dg[1][0]))
def write(path, f, K):
    m = f.to_mesh(); v = np.asarray(m.vert_properties)[:, :3].astype(float); t = np.asarray(m.tri_verts); c = v[t]; mid = c.mean(1); n = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
    r = np.hypot(mid[:, 0] - XS, mid[:, 1]); tag = np.full(len(t), 'wall_box', object); tag[(n[:, 0] < -.99) & (mid[:, 0] < K['X0'] - 2.9)] = 'tubes'; tag[(n[:, 2] > .99) & (mid[:, 2] > K['top'] - .01)] = 'stacktop'; tag[(n[:, 2] < -.99) & (mid[:, 2] < K['ez'] + .01) & (r < 6)] = 'steam'
    tag[(r < 14) & (mid[:, 2] > K['B'][0][0] - .1) & (tag == 'wall_box')] = 'wall_stack'; tag[(r < 6.8) & (mid[:, 2] < K['nz'] + .5) & (tag == 'wall_box')] = 'wall_nozzle'; os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w') as o:
        for q in ('wall_box', 'tubes', 'stacktop', 'steam', 'wall_stack', 'wall_nozzle'):
            I = np.where(tag == q)[0]; o.write(f'solid {q}\n')
            for i in I: a = c[i] * .0254; o.write('facet normal %.6g %.6g %.6g\nouter loop\n' % tuple(n[i]) + ''.join('vertex %.7g %.7g %.7g\n' % tuple(p) for p in a) + 'endloop\nendfacet\n')
            o.write(f'endsolid {q}\n'); print(q, len(I))
if __name__ == '__main__':
    p = os.path.join(os.environ.get('PWD0', D), sys.argv[1]) if len(sys.argv) > 1 else '/dev/null'; f, G, K = build('round' not in sys.argv); print(json.dumps({k: v for k, v in G.items() if k != 'tube ends'}, indent=0)); write(os.path.expanduser(sys.argv[1]), f, K); json.dump(dict(G, K=K), open(os.path.expanduser(sys.argv[1]).replace('.stl', '.json'), 'w'))
