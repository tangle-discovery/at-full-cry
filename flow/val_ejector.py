"""Validation (a): a plane air ejector with a choked slot nozzle in a shaped mixing section and diffuser.
Gilbert and Hill, Analysis and testing of two-dimensional slot nozzle ejectors with variable area mixing sections, NASA CR-2251, 1973.  https://ntrs.nasa.gov/citations/19730015307
Table 1 (mixing section), Table 4 (runs), Table 5 (mass flows by traverse and by orifice), Table 6 (wall pressures of runs 4, 8, 11).
Given to the solver: nozzle total pressure and temperature, room pressure and temperature, the wall pressure measured at the last tap (x = 23 in) as outlet pressure.
Asked of it: how much air the jet draws in, and the wall pressure along the mixing section.
Not printed, so assumed: the inside and outside of the nozzle (walls 1/4 in, straight 12 deg taper scaled from figure 1); lip .03 in thick. The corner suction (1 to 2 % of the flow) is left out.
  python val_ejector.py RUN LEVEL [3d]    RUN 4, 8 or 11; LEVEL 0, 1, 2 3d: the section as built, 8 in wide between flat side walls (half of it to the middle plane), no corner suction (cell size halves each time by sqrt2 or as named)"""
import sys, json, os, numpy as np
from foam import *
HERE = os.path.dirname(os.path.abspath(__file__))
X1 = '''-3.0 4.7 -2.937 4.496 -2.875 4.288 -2.812 4.128 -2.750 3.982 -2.687 3.860 -2.625 3.740 -2.562 3.628 -2.5 3.510 -2.437 3.412 -2.375 3.310 -2.312 3.226 -2.25 3.140 -2.187 3.064 -2.125 2.998 -2.062 2.918 -2.0 2.840 -1.937 2.778 -1.875 2.708 -1.812 2.646 -1.75 2.586 -1.687 2.520 -1.625 2.464 -1.562 2.404 -1.5 2.350 -1.437 2.296 -1.375 2.246 -1.312 2.196 -1.25 2.152 -1.187 2.110 -1.125 2.070 -1.062 2.030 -1.0 1.990 -.937 1.960 -.875 1.922 -.812 1.886 -.75 1.850 -.687 1.814 -.625 1.782 -.562 1.746 -.5 1.715 -.437 1.688 -.375 1.658 -.312 1.632 -.25 1.608 -.187 1.586 -.125 1.562 -.062 1.540 0 1.519 .062 1.502 .125 1.486 .187 1.470 .25 1.452 .312 1.438 .375 1.422 .437 1.406 .5 1.394 .562 1.380 .625 1.366 .687 1.354 .75 1.340 .812 1.328 .875 1.318 .937 1.304 1.0 1.288 1.062 1.280 1.125 1.268 1.187 1.256 1.25 1.244 1.312 1.234 1.375 1.222 1.437 1.210 1.5 1.2 1.562 1.192 1.625 1.182 1.687 1.174 1.75 1.162 1.812 1.154 1.875 1.146 1.937 1.138 2.0 1.130 2.125 1.116 2.25 1.1 2.375 1.086 2.5 1.077 2.625 1.066 2.75 1.058 2.875 1.050 3.0 1.042 3.125 1.038 3.25 1.034 3.375 1.030 3.5 1.024 3.625 1.018 3.75 1.014 3.875 1.010 4.0 1.007 8.0 .938 11.0 .938 23.5 1.593'''
T1 = np.array(X1.split(), float).reshape(-1, 2)
RUNS = {4: dict(pN=35.61, TN=659, pb=14.61, Ta=553, Wn=.0874, Wm=.396, src='best match of the authors own analysis, the run was not traversed', dy=.3125), 8: dict(pN=31.80, TN=642, pb=14.80, Ta=543, Wn=.0782, Wm=.424, src='as run 4', dy=0), 11: dict(pN=35.68, TN=652, pb=14.68, Ta=548, Wn=.0876, Wm=.506, src='as run 4', dy=0)}
TAP = [-1.62, -1.25, -.87, -.46, .03, .56, .99, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7, 8, 9, 10.5, 12, 13, 15, 17, 19, 21, 23]
P = {4: '-8.05 -11.2 -13.7 -17.1 -19.5 -19.5 -20.7 -21.5 -28.0 -32.2 -35.7 -37.5 -39.5 -40.7 -41.9 -42.7 -43.1 -48.7 -54.3 -55.8 -58.1 -42.2 -30.1 -13.2 -2.3 4.9 9.9 13.2',
     8: '-6.8 -9.1 -10.7 -13.0 -14.2 -13.9 -14.2 -13.9 -16.5 -17.7 -18.6 -18.3 -18.6 -18.3 -18.3 -18.0 -18.0 -18.6 -19.2 -18.5 -17.7 -13.0 -9.1 -2.5 2.2 5.9 8.6 10.9',
     11: '-10.4 -13.7 -16.3 -19.5 -21.5 -20.9 -21.5 -22.4 -26.6 -28.6 -30.1 -30.1 -31.0 -31.3 -31.6 -31.9 -32.5 -33.6 -35.4 -35.4 -35.1 -28.6 -23.3 -15.1 -8.3 -5.1 0.7 3.7'}
P = {k: np.array(v.split(), float) for k, v in P.items()}; assert all(len(v) == len(TAP) for v in P.values())
IN = [(-7, .95), (-3.9, .95), (-.12, .0608), (0, .0608)]; OUT = [(0, .0908), (-.3, .19), (-3.9, 1.2), (-7, 1.2)]
def build(run, h):
    dy = RUNS[run]['dy']; W = [(x, y - dy) for x, y in T1 if x < 23] + [(23., np.interp(23, T1[:, 0], T1[:, 1]) - dy)]
    ring = [(-7, 0)] + IN + OUT + [(-7, 7.5), (-3, 7.5)] + W + [(23, 0)]
    def b(g, occ):
        pt = [occ.addPoint(x * INCH, y * INCH, 0) for x, y in ring]; L = [occ.addLine(pt[i], pt[(i + 1) % len(pt)]) for i in range(len(pt))]; s = occ.addPlaneSurface([occ.addCurveLoop(L)]); I = INCH; n = len(ring)
        pat = {'sym': lambda x, y, bb: y < 1e-7, 'outlet': lambda x, y, bb: x > 22.999 * I, 'jet': lambda x, y, bb: x < -6.999 * I and y < .96 * I, 'room': lambda x, y, bb: (x < -6.999 * I and y > 1.21 * I) or y > 7.49 * I, 'wall_nozzle': lambda x, y, bb: x < .001 * I and y < 1.3 * I, 'wall_mix': lambda x, y, bb: True}
        xw, yw = np.array(W).T
        def size(x, y):
            x /= I; y /= I; yb = np.interp(x, xw, yw); base = .008 + .0035 * max(0, x) if x > 0 else .008 + .06 * -x
            dj = max(0, y - .12 - .12 * max(x, 0)); s = min(base, .06) + .10 * dj; dw = abs(yb - y); s = min(s, .012 + .12 * dw) if x > -3 else s
            lip = math.hypot(x + 3, max(0, y - (4.7 - dy)) if y > 4.7 - dy else 0); s = min(s, .02 + .10 * lip) if y > 3.5 else s
            if x > -4.5: s = min(s, .10)          # the bellmouth entry: cells of .4 in here cost 2 to 8 in of water of total pressure
            if x < 0: ni = np.interp(x, [-7, -3.9, -.12, 0], [.95, .95, .0608, .0608]); no = np.interp(x, [-7, -3.9, -.3, 0], [1.2, 1.2, .19, .0908]); s = min(.008 + .07 * math.hypot(x, max(0, y - .08)), s if y > no else 9, .012 + .15 * abs(y - no) + .02 * -x)
            return min(s, .3) * h * I
        return [s], pat, size
    return b
def go(run, level, np_=1, end=6000, solid=False):
    R = RUNS[run]; case = f'{RUN}/ej{run}_L{level}{os.environ.get("TAG", "")}'; case = case.replace('/ej', '/ej3d') if solid else case; w = 4 * INCH if solid else .01; f_ = [2., 1.41, 1., .71][level]; q = np.cumsum(1 / np.interp(np.linspace(0, 1, round(34 / f_)), [0, .5, 1], [1., 1.6, 14.])); n = mesh2d(case, build(run, f_), depth=w, layers=q / q[-1] if solid else None)
    thermo(case, AIR); pb = R['pb'] * PSI
    bc = dict(sym=dict(kind='sym'), **(dict(symz=dict(kind='sym'), wall_side=dict(kind='wall')) if solid else dict(front=dict(kind='empty'), back=dict(kind='empty'))), wall_nozzle=dict(kind='wall'), wall_mix=dict(kind='wall'), jet=dict(kind='ptot', p0=R['pN'] * PSI, T0=R['TN'] / 1.8, ramp=(pb, 500), gamma=1.4, L=.04, Uref=100.), room=dict(kind='ptot', p0=pb, T0=R['Ta'] / 1.8, gamma=1.4, L=.05, I=.01), outlet=dict(kind='pout', p=pb, tab=[(0, pb - 500), (100, pb - 500), (600, pb + P[run][-1] * INH2O), (1e9, pb + P[run][-1] * INH2O)], T=R['Ta'] / 1.8))
    fields(case, dict(p=pb, T=R['Ta'] / 1.8), bc); system(case, end, end // 4, funcs=flow_fn(['jet', 'room', 'outlet']) + f'wallp{{type surfaces;libs (sampling);writeControl writeTime;surfaceFormat raw;fields (p yPlus);interpolationScheme cell;surfaces{{w{{type patch;patches (wall_mix);interpolate false;}}}}}}yPlus{{type yPlus;libs (fieldFunctionObjects);writeControl writeTime;}}', np_=np_)
    solve(case, np_, end); return report(run, level, case, n, w)
def report(run, level, case, n, w=.01):
    import glob
    R = RUNS[run]; m = {q: tail(case, 'm_' + q) for q in ('jet', 'room', 'outlet')}; k = len(m['jet']) // 5; av = {q: abs(v[-k:, 1].mean()) * 2 / w * INCH / LB for q, v in m.items()}; sw = np.ptp(m['room'][-k:, 1]) / abs(m['room'][-k:, 1].mean())
    f = sorted(glob.glob(f'{case}/postProcessing/wallp/*/p_w.raw') + glob.glob(f'{case}/postProcessing/wallp/*/w.raw'), key=lambda f: float(f.split('/')[-2]))[-1]; d = np.loadtxt(f); d = d[d[:, 2] < 1.5 * d[:, 2].min()]; d = d[np.argsort(d[:, 0])]; g = (np.interp(np.array(TAP) * INCH, d[:, 0], d[:, 3]) - R['pb'] * PSI) / INH2O
    out = dict(run=run, level=level, cells=n, Wn=av['jet'], Wn_test=R['Wn'], Ws=av['room'], Ws_test=R['Wm'] - R['Wn'], swing=sw, p=[round(v, 2) for v in g], p_test=P[run].tolist(), x=TAP, imbalance=(av['jet'] + av['room']) / av['outlet'] - 1)
    e = g - P[run]; out['p_rms_in'] = float(np.sqrt((e[:-1] ** 2).mean())); out['p_rms_share_of_depth'] = out['p_rms_in'] / -P[run].min(); return out
if __name__ == '__main__':
    r, l = int(sys.argv[1]), int(sys.argv[2]); solid = '3d' in sys.argv; o = go(r, l, np_=int(os.environ.get('FLOW_NP', 1)), end=int(os.environ.get('FLOW_END', 4000)), solid=solid); os.makedirs(HERE + '/results', exist_ok=True); o = {k: float(v) if isinstance(v, np.floating) else v for k, v in o.items()}; o['p'] = [float(v) for v in o['p']]; o['solid'] = solid
    json.dump(o, open(f'{HERE}/results/ejector{"3d" if solid else ""}_{r}_L{l}.json', 'w')); print({k: round(v, 4) if isinstance(v, float) else v for k, v in o.items() if k not in ('x', 'p', 'p_test')})
