"""Page file: flow/page.json (under 400 kB). One turn of pressures, flows and draught from the running model (turn.mjs) and thin pictures of the solved fields: the jet from nozzle to stack top, and the port at several openings, both ways.
Pictures are sections, nearest solved cell, one byte a point. Format: README.md.   python fields.py"""
import sys, os, json, glob, re, base64, subprocess, numpy as np
from foam import *
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); I = INCH
def last(c): return sorted([d for d in glob.glob(c + '/[0-9]*') if os.path.basename(d) != '0' and os.path.exists(d + '/U')], key=lambda d: float(os.path.basename(d)))[-1]
def fld(f, n=1):
    b = open(f, 'rb').read(); m = re.search(rb'internalField\s+nonuniform List<\w+>\s+(\d+)\s*\(', b); k = int(m[1]); a = np.frombuffer(b[m.end():m.end() + 8 * n * k]); return a.reshape(k, n) if n > 1 else a
def cells(c):
    if not os.path.isdir(c + '/constant/polyMesh') or not glob.glob(c + '/[1-9]*'): of('reconstructPar -latestTime', c)
    t = last(c); 
    if not os.path.exists(t + '/C'): of('postProcess -func writeCellCentres -latestTime', c, 'log.cc'); of('postProcess -func writeCellVolumes -latestTime', c, 'log.cv')
    return t, fld(t + '/C', 3) / I, np.cbrt(fld(t + '/V')) / I
def grid(tree, h, o, u, v, nu, nv, du):
    P = np.array(o) + (np.arange(nu)[None, :, None] + .5) * du * np.array(u) + (np.arange(nv)[:, None, None] + .5) * du * np.array(v); d, i = tree.query(P.reshape(-1, 3)); return i.reshape(nv, nu), (d < .9 * h[i]).reshape(nv, nu)
def byte(a, ok, lo, hi): q = np.clip(np.round((a - lo) / (hi - lo) * 254), 0, 254).astype(np.uint8) + 1; q[~ok] = 0; return base64.b64encode(q.tobytes()).decode()
def jet(case, d, du=.5):
    t, C, h = cells(case); i, ok = grid(cKDTree(C), h, (184, -.12, 97), (-1, 0, 0), (0, 0, 1), 36, 167, du); U = np.linalg.norm(fld(t + '/U', 3), axis=1); T = fld(t + '/T'); p = fld(t + '/p'); import front; T1 = front.tstar(d['p1'], d['Ts']); j, ok2 = grid(cKDTree(C), h, (184, -.12, 97), (1, 0, 0), (0, 0, 1), 36, 167, du); sh = lambda a, k: np.hstack([a[k[0]][:, ::-1], a[k[1]]]); k = (i, j); OK = np.hstack([ok[:, ::-1], ok2]); s = (T - d['Tg']) / (T1 - d['Tg'])
    return dict(plane='x 166 to 202, z 97 to 180.5, y 0', x0=166., z0=97., d=du, nx=72, nz=167, speed_max=float(U.max()), p_lo=float((p.min() - ATM) / INH2O), p_hi=float((p.max() - ATM) / INH2O), speed=byte(sh(U, k), OK, 0, U.max()), steam=byte(sh(np.clip(s, 0, 1), k), OK, 0, 1), given=d)
def port_(case, end, way, op, du=.5):
    t, C, h = cells(case); a = np.array((0, 5.75, -26.)); a /= np.linalg.norm(a); g = 1 if end == 'front' else -1; o = np.array((184., -49.75, 67.)) - 7.5 * a; best = None; W = fld(t + '/U', 3); U = np.linalg.norm(W, axis=1); p = fld(t + '/p'); tr = cKDTree(C); i, ok = grid(tr, h, o, (g, 0, 0), a, 48, 100, du)
    return dict(end=end, way=way, opening=op, x0=184., ax=g, d=du, nx=48, nz=100, origin=[round(float(q), 3) for q in o], down=[round(float(q), 4) for q in a], speed_max=float(U.max()), p_lo_psi=float(p.min() / PSI), p_hi_psi=float(p.max() / PSI), speed=byte(U[i], ok, 0, U.max()), pressure=byte(p[i], ok, p.min(), p.max()))
if __name__ == '__main__':
    out = dict(note='computed, not measured; nothing here has been built in metal'); R = [json.load(open(f)) for f in glob.glob(HERE + '/results/fr4059_lug_L*.json')]; r = max(R, key=lambda r: r['level']); out['jet'] = dict(level=r['level'], cells=r['cells'], **jet(f'{RUN}/fr4059_lug_L{r["level"]}', r['given'])); out['ports'] = []
    for f in sorted(glob.glob(HERE + '/results/port_front_*_L0.json')): q = json.load(open(f)); out['ports'].append(port_(f'{RUN}/po_{q["end"]}_{q["way"]}_{q["opening"]}_L0', q['end'], q['way'], q['opening']))
    out['turn'] = json.loads(subprocess.check_output(['node', HERE + '/turn.mjs'])); s = json.dumps(out, separators=(',', ':')); open(HERE + '/page.json', 'w').write(s); print(len(s) / 1e3, 'kB'); assert len(s) < 4e5
