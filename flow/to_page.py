"""The solved flow of one turn, reduced for the page: flow/page/flow.json and flow.bin (format: page/INTERFACE.md, "Flow over one turn").  Every number of the pictures is a cell of the run nearest in the plane; nothing on the left is copied from the right.
  python to_page.py OUTDIR WRONG_RUN RIGHT_RUN SAID.json TURN_WRONG,TURN_RIGHT      run folders of engine3d.py (series.npz, f*.npz); turns counted from 1.  SAID.json: validated (the sentence on the published tests), not_solved (more sentences), error, draught (false: this mesh may claim none, and none is written)
A turn that does not repeat the one before it (turns.py, limits written before the runs) is refused.
Run folders whose head says 'not a result', or says nothing, are written with made_up true: the page refuses them outside a trial."""
import sys, os, json, glob, zlib, subprocess, numpy as np, engine3d as e, turns as tn
HERE = os.path.dirname(os.path.abspath(__file__)); PSI, FT, ATM, LB = 6894.757, .3048, 101325., .45359237
d = np.array([0, e.YV - e.YC, e.ZV - e.ZC]); UP = d / np.linalg.norm(d)
REG = [('cyl_R', 'side_R', [e.X0, e.YC, e.ZC], [1, 0, 0], UP.tolist(), (-24, 24), (-15, 38)), ('cyl_L', 'side_L', [e.X0, -e.YC, e.ZC], [1, 0, 0], (UP * (1, -1, 1)).tolist(), (-24, 24), (-15, 38)), ('exhaust', 'middle', [0, 0, 0], [1, 0, 0], [0, 0, 1], (145, 232), (66, 182))]
SIZE = dict(p=(72, 60), vu=(36, 30), vv=(36, 30))
def frames(run, turn, nt):
    "the pictures nearest to the wanted crank angles of that turn, values per region: p psi gauge, speeds along u and v in ft/s, nan where there is no gas"
    F = []; deg = []
    for f in sorted(glob.glob(run + '/f*.npz')):
        with np.load(f) as z: deg.append(float(z['deg']))
        F.append(f)
    deg = np.array(deg); st = json.loads(str(np.load(run + '/series.npz')['state'])); lo = st['start'] + 360 * (turn - 1); out = {r[0]: [] for r in REG}; off = []
    for i in range(nt):
        a = 360. * i / nt; a += 360 * np.ceil((lo - a) / 360); j = int(np.argmin(np.abs(deg - a))); off.append(deg[j] - a); z = np.load(F[j])
        for nm, pic, o, u, v, su, sv in REG: W = z[pic]; out[nm].append(np.stack([(W[..., 4] - ATM) / PSI, W[..., 1:4] @ np.array(u) / FT, W[..., 1:4] @ np.array(v) / FT]))
    if np.abs(off).max() > 1.5: raise RuntimeError(f'no picture within 1.5 deg of a wanted angle: {np.abs(off).max():.1f}')
    return {k: np.array(v) for k, v in out.items()}, st
def shrink(A, nu, nv):
    "each point of the small grid takes the picture's point nearest to its middle: no mean across a wall"
    n1, n0 = A.shape[-2:]; j = ((np.arange(nv) + .5) / nv * n1).astype(int); i = ((np.arange(nu) + .5) / nu * n0).astype(int); return A[..., j[:, None], i[None]]
def main(out, wrong, right, said, turn, nt=36, less=1.):          # less: share of the points kept along each side of the small grids
    os.makedirs(out, exist_ok=True); runs = dict(wrong=wrong, right=right); said = json.load(open(said)); turn = dict(zip(runs, turn))
    for k, r in runs.items():
        ok, by = tn.repeats(tn.turns(r + '/series.npz')[0][:turn[k]]); print(k, 'turn', turn[k], 'repeats' if ok else 'DOES NOT REPEAT', by)
        if not ok: raise SystemExit(f'{r}: turn {turn[k]} does not repeat the one before it: not a result, nothing written')
    fr = {k: frames(r, turn[k], nt) for k, r in runs.items()}; buf = bytearray(); regs = []; info = {k: json.loads(str(np.load(r + '/series.npz')['info'])) for k, r in runs.items()}; note = info['right'].get('note', '')
    for nm, pic, o, u, v, su, sv in REG:
        uv, vv = np.array(u, float), np.array(v, float); org = np.array(o, float) + uv * su[0] + vv * sv[0]; f = {}
        for q, (k, (nu, nv)) in enumerate((k, (round(a * less), round(b * less))) for k, (a, b) in SIZE.items()):
            A = {c: shrink(fr[c][0][nm][:, q], nu, nv) for c in runs}; B = np.concatenate([A[c].ravel() for c in runs]); B = B[np.isfinite(B)]; lo, hi = np.percentile(B, [.05, 99.95]) if q else (B.min(), B.max()); sc = max((hi - lo) / 254, 1e-6); of = (hi + lo) / 2; at = {}
            for c in runs: at[c] = len(buf); buf += np.where(np.isfinite(A[c]), np.clip(np.round((A[c] - of) / sc), -127, 127), -128).astype(np.int8).tobytes()
            f[k] = dict(nu=nu, nv=nv, scale=float(sc), offset=float(of), at=at)
        regs.append(dict(id=nm, kind='slice', origin=org.round(3).tolist(), u=u, v=np.round(vv, 5).tolist(), size=[su[1] - su[0], sv[1] - sv[0]], fields=f))
    cases = {}
    for c, r in runs.items():
        D, st, _ = tn.read(r + '/series.npz'); T = 60. / st['rpm']; mo = e.motion(st['setting'], st['gear']); a = 360. * np.arange(nt) / nt; w = a + 360 * np.ceil((st['start'] + 360 * (turn[c] - 1) - a) / 360); at = lambda k, s=1., o=0.: (((np.interp(w, D['deg'], D[k]) - o) / s).round(2)).tolist()
        R = tn.turns(r + '/series.npz')[0]; t = R[turn[c] - 1]; dr = said['draught']; cases[c] = dict(valves=st['setting'], x_piston={q: [round(mo[q][0](x), 3) for x in a] for q in 'RL'}, x_valve={q: [round(mo[q][1](x), 3) for x in a] for q in 'RL'}, draught_fire_inH2O=at('pf', -249.09) if dr else [], draught_box_inH2O=at('box_p', -249.09, ATM) if dr else [], p={'cyl_RF': at('cyl_fR_p', PSI, ATM), 'cyl_RB': at('cyl_bR_p', PSI, ATM), 'cyl_LF': at('cyl_fL_p', PSI, ATM), 'cyl_LB': at('cyl_bL_p', PSI, ATM)}, nozzle_lb_s=at('nozzle_fz', LB / t['plane_factor']), clearance_cu_in=e.CLEAR,
            hp=round(t['hp']), steam_lb=round(t['steam_in_lb'], 3), beats_lb=[round(x, 3) for x in t['beats_lb']], gaps_deg=t['gaps_deg'], beats_apart_pct=round(t['beats_apart_pct'], 1), turn=turn[c])
    st = fr['right'][1]; c = lambda *q: subprocess.run(['git', '-C', HERE, *q], capture_output=True, text=True).stdout.strip(); src = info['right']['geo']; notes = [i.get('note') or '' for i in info.values()]; bad = any(not q or 'not a result' in q for q in notes); note = note or 'a run without a note'          # a run that does not say what it is counts as a trial
    J = dict(version=1, made_up=bad, trial_note=note, commit=open(HERE + '/COMMIT').read().split()[1] if os.path.exists(HERE + '/COMMIT') else c('log', '-1', '--format=%h'), hash_of_solids=src['cylinders_npz'], method=f'Calculated: three-dimensional flow of a gas, without friction on the walls, through both cylinders, both chests, the exhaust passages, nozzle, smokebox and stack, with both valves and both pistons moving, cells down to {info["right"]["h"]} in; the gas side of the boiler by a simple model. Nothing of it was measured on an engine.', validated=said['validated'], not_solved=['The hiss of the jet: cells this size carry no sound that high.', 'Friction on the walls and heat to them; no steam condenses.', 'Two gases: steam and flue gas are carried as one.', 'Leakage past the rings, and the throttle.', 'The faults of the wrong valve setting are assumed; the equal lead aimed at is inferred.'] + said['not_solved'], error=said['error'], solids=src, cell_in=info['right']['h'], mph=round(st['rpm'] * np.pi * 80 / 12 * 60 / 5280, 1), rpm=st['rpm'], cutoff_pct=38 if '38' in st['gear'] else 82, throttle=1, n_theta=nt, cases=cases, regions=regs)
    json.dump(J, open(out + '/flow.json', 'w'), default=float); open(out + '/flow.bin', 'wb').write(bytes(buf)); z = len(zlib.compress(bytes(buf), 9)) + len(zlib.compress(open(out + '/flow.json', 'rb').read(), 9)); print(f'{nt} angles, flow.bin {len(buf) / 1e3:.0f} kB, both deflated {z / 1e3:.1f} kB', 'TRIAL, made_up true: ' + note if bad else ''); return z
MOST = 300_000          # bytes deflated: the page's ceiling is 400,000 as it lies there, encoding included
if __name__ == '__main__':
    a = sys.argv[1:]
    for nt, less in ((36, 1.), (24, 1.), (24, .85), (24, .7)):          # fewer steps first, then coarser slices, until it fits; both settings always
        z = main(a[0], a[1], a[2], a[3], [int(q) for q in a[4].split(',')], nt, less); print('fits' if z <= MOST else 'too large', z, 'bytes deflated of', MOST)
        if z <= MOST: break
    sys.exit(z > MOST)
