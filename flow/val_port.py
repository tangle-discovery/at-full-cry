"""Validation (b): discharge through an opening, at several pressure ratios and several lifts.
orifice  Callaghan and Bowden, NACA TN 1947 (1949), https://ntrs.nasa.gov/citations/19930082624 : circular hole .625 in in a 1/16 in plate, 6 in plenum, air at 70 F into still air.
         Their fit of their own measurements (over-all accuracy 2 %): C = e (.948 + 4.83/(Re 1e-4 + 53.8)), e = .151 r + .44 for r = 1.15 to 2.09, .060 r + .656 for 2.09 to 3.2.
poppet   Lewis and Nutting, NACA TR 24 (1918), https://ntrs.nasa.gov/citations/19930091052 , table 3: one valve 2 1/2 in, 30 degree seat, air, 10 to 25 in of water. C on pi D lift and the drop between the statics in the passage and in the cylinder.
iso      Standard sharp-edged orifice plate, ISO 5167-2: discharge coefficient (Reader-Harris/Gallagher, a fit of thousands of measurements, 0.5 to 0.7 %) at several openings beta, and its expansibility (3 to 4 %) at several pressure ratios. Corner taps.
         Of the poppet: ours is a figure of revolution: straight passage, valve in the middle of the 5 in cylinder. Theirs: a bent passage, valve leaning 15 degrees and off the middle. Valve head rim and fillet scaled from their plate 4.
  python val_port.py orifice RATIO LEVEL | poppet LIFT LEVEL | iso BETA LEVEL RATIO"""
import sys, json, os, numpy as np
from foam import *
TR24 = {.05: .96, .10: .95, .20: .856, .30: .756, .40: .728, .50: .710, .75: .605, 1.0: .509, 1.5: .373}
F = {0: 1.41, 1: 1., 2: .71, 3: .5}
AX = .004          # the axis is a slip line at this radius, in, not a point
def polygon(g, occ, ring, scale=INCH):
    ring = [(x, max(y, AX)) for x, y in ring]
    pt = [occ.addPoint(x * scale, y * scale, 0) for x, y in ring]; L = [occ.addLine(pt[i], pt[(i + 1) % len(pt)]) for i in range(len(pt))]; return occ.addPlaneSurface([occ.addCurveLoop(L)])
def choke_flux(p0, T0, p, gas):
    g = gas['cp'] / (gas['cp'] - R0 / gas['W']); R = R0 / gas['W']; r = max(p / p0, (2 / (g + 1)) ** (g / (g - 1))); return p0 / math.sqrt(R * T0) * math.sqrt(2 * g / (g - 1) * (r ** (2 / g) - r ** ((g + 1) / g)))
def orifice(ratio, level, end=1300):
    d, h = .625, F[level]; R = d / 2; t = 1 / 16; case = f'{RUN}/or{ratio}_L{level}'; ring = [(-6, 0), (-6, 3), (0, 3), (0, R), (t, R), (t, 6), (12, 6), (12, 0)]
    def b(g, occ):
        s = polygon(g, occ, ring); I = INCH
        def size(x, r): x /= I; r /= I; e = math.hypot(max(-x, 0, x - t), max(0, r - R) if r > R else (R - r)); jet = .035 + .012 * max(0, x) if r < R + .1 * max(x, 0) + .05 and x > -.3 else 9; far = .035 + .16 * math.hypot(x if x < 0 else 0, max(0, r - R - .1 * max(x, 0))) + .012 * max(x, 0); return min(.006 + .10 * e, jet, far, .5) * h * I
        return [s], {'symaxis': lambda x, y, bb: y < 1.01 * AX * I, 'inlet': lambda x, y, bb: x < -5.99 * I, 'outlet': lambda x, y, bb: x > 11.99 * I or y > 5.99 * I and x > t * I, 'wall_plate': lambda x, y, bb: True}, size
    n = mesh2d(case, b, axi=True); T0 = 294.; p0 = ratio * ATM; thermo(case, AIR); W = dict(kind='wedge')
    fields(case, dict(p=ATM, T=T0), dict(front=W, back=W, symaxis=dict(kind='sym'), wall_plate=dict(kind='wall'), inlet=dict(kind='ptot', p0=p0, T0=T0, ramp=(ATM, 300), gamma=1.4, L=.05, I=.01, Uref=20.), outlet=dict(kind='pout', p=ATM, T=T0)))
    system(case, end, end, funcs=flow_fn(['inlet', 'outlet'])); solve(case, 1, end); m = {q: tail(case, 'm_' + q)[:, 1] for q in ('inlet', 'outlet')}; k = len(m['inlet']) // 8; mi = abs(m['inlet'][-k:].mean()) * 360 / 2.5
    A = math.pi * (R * INCH) ** 2; g = 1.4; C = mi / (A * choke_flux(p0, T0, ATM, AIR)); pj = max(ATM, p0 * .5283); Tj = T0 * (pj / p0) ** (.4 / 1.4); a = math.sqrt(1.4 * 287.1 * Tj); V = math.sqrt(2 * 1005 * (T0 - Tj)); Re = pj / 287.1 / Tj * V * d * INCH / (1.458e-6 * Tj ** 1.5 / (Tj + 110.4)); e = .151 * ratio + .44 if ratio < 2.09 else .060 * ratio + .656; Ct = e * (.948 + 4.83 / (Re * 1e-4 + 53.8))
    return dict(kind='orifice', ratio=ratio, level=level, cells=n, C=C, C_test=Ct, miss=C / Ct - 1, Re=Re, swing=float(np.ptp(m['inlet'][-k:]) / abs(m['inlet'][-k:].mean())), imbalance=float(abs(m['outlet'][-k:].mean() / m['inlet'][-k:].mean()) - 1))
def iso(beta, level, pr=.98, end=1300, flat=False):
    "standard sharp-edged plate in a 4 in pipe, corner taps; pr = static pressure behind over ahead of the plate"
    D = 4.; h = F[level]; R = D / 2; r0 = beta * R; e = .02 * D; case = f'{RUN}/iso{beta}_{pr}_L{level}'; ring = [(-24, 0), (-24, R), (0, R), (0, r0), (.02, r0), (e, r0 + e - .02), (e, R), (28, R), (28, 0)]
    def b(g, occ):
        s = polygon(g, occ, ring); I = INCH; w = R - r0
        def size(x, r): x /= I; r /= I; q = math.hypot(x, r - r0); return min(.012 + .10 * q, .05 + .06 * abs(x) if r > r0 - .3 else .09 + .03 * abs(x), .16 if x > -8 else .3) * h * I
        return [s], {'symaxis': lambda x, y, bb: y < 1.01 * AX * I, 'inlet': lambda x, y, bb: x < -23.99 * I, 'outlet': lambda x, y, bb: x > 27.99 * I, 'wall_pipe': lambda x, y, bb: True}, size
    n = mesh2d(case, b, axi=True); T0 = 294.; p1 = 4 * ATM; gm = 1.4; thermo(case, AIR); W = dict(kind='wedge'); x = pr; eps = 1 - (.351 + .256 * beta ** 4 + .93 * beta ** 8) * (1 - x ** (1 / gm)); A = math.pi * (r0 * INCH) ** 2; rho = p1 / 287.1 / T0
    def Cd(Re): q = (19000 * beta / Re) ** .8; return .5961 + .0261 * beta ** 2 - .216 * beta ** 8 + .000521 * (1e6 * beta / Re) ** .7 + (.0188 + .0063 * q) * beta ** 3.5 * (1e6 / Re) ** .3
    mt = .61 * eps * A / math.sqrt(1 - beta ** 4) * math.sqrt(2 * rho * p1 * (1 - x)); U = mt / rho / (math.pi * (R * INCH) ** 2)
    fields(case, dict(p=p1, T=T0, k=1.), dict(front=W, back=W, symaxis=dict(kind='sym'), wall_pipe=dict(kind='wall'), inlet=dict(kind='mdot', m=0, Uraw=None if flat else f'type exprFixedValue;value uniform ({U} 0 0);valueExpr "vector({U * 60 / 49}*min(1,.1+time()/200)*pow(max(1e-3,1-mag(vector(0,pos().y(),pos().z()))/{R * INCH}),1./7),0,0)";', T=T0, L=.1, I=.04, Uref=U), outlet=dict(kind='pout', p=p1, T=T0)))
    tap = f'taps{{type probes;libs (sampling);fields (p T);writeControl timeStep;writeInterval 10;probeLocations (({-.06 * INCH} {(R - .06) * INCH} 0)({(e + .06) * INCH} {(R - .06) * INCH} 0));}}'
    system(case, end, end, funcs=flow_fn(['inlet', 'outlet']) + tap); solve(case, 1, end); q = np.array([[float(v) for v in l.split()] for l in open(f'{case}/postProcessing/taps/0/p') if l[0] != '#']); k = len(q) // 8; mt = -tail(case, 'm_inlet')[-k:, 1].mean() * 360 / 2.5; pa, pb = q[-k:, 1].mean(), q[-k:, 2].mean(); xx = pb / pa; rho = pa / 287.1 / T0
    eps = 1 - (.351 + .256 * beta ** 4 + .93 * beta ** 8) * (1 - xx ** (1 / gm)); Re = 4 * mt / math.pi / (2 * R * INCH) / 1.81e-5; C = mt / (eps * A / math.sqrt(1 - beta ** 4) * math.sqrt(2 * rho * (pa - pb))); Ct = Cd(Re)
    return dict(kind='iso plate', inlet='developed (1/7 power)', beta=beta, ratio=xx, level=level, cells=n, C=C, C_test=Ct, miss=C / Ct - 1, Re=Re, swing=float(np.ptp(q[-k:, 1] - q[-k:, 2]) / (pa - pb)))
def poppet(lift, level, end=1300, drop=15.):
    D, h = 2.5, F[level]; R = D / 2; case = f'{RUN}/pp{lift}_L{level}'; w = .14; tn = math.tan(math.radians(30)); st = 5 / 32          # passage comes from x<0, the valve opens toward +x; seat cone rises 30 degrees from the plane of the head
    seat = [(0, R), (w * tn, R + w)]; hd = [(lift + w * tn, R + w), (lift + w * tn + .08, R + w), (lift + w * tn + .08, 0)]; un = [(lift, R)] + [(lift - .05 - .85 * (1 - math.cos(a)), R - .12 - (R - .12 - st) * math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)]      # tulip fillet
    ring = [(-5, st), (-5, R)] + seat + [(w * tn, 2.5), (11, 2.5), (11, 0)] + hd[::-1] + un
    def b(g, occ):
        s = polygon(g, occ, ring); I = INCH; g0 = max(.012, min(.05, lift / 14))
        def size(x, r):
            x /= I; r /= I; xc = lift / 2 + (r - R) * tn; a = max(0, abs(r - R - w / 2) - w / 2); b_ = max(0, abs(x - xc) - lift / 2); q = math.hypot(a, b_); return min(g0 + .07 * q, .16 if x < 4 else .3) * h * I
        return [s], {'symaxis': lambda x, y, bb: y < 1.01 * AX * I, 'inlet': lambda x, y, bb: x < -4.99 * I, 'outlet': lambda x, y, bb: x > 10.99 * I, 'wall_valve': lambda x, y, bb: bb[3] < 10 * I and bb[0] > -5.1 * I and (y < R * I and x > lift * I - I or bb[0] > (lift + w * tn - .001) * I and y < (R + w + .001) * I and x < (lift + 1) * I), 'wall_port': lambda x, y, bb: True}, size
    n = mesh2d(case, b, axi=True); T0 = 304.; pd = ATM * .994; thermo(case, AIR); W = dict(kind='wedge')
    fields(case, dict(p=pd, T=T0), dict(front=W, back=W, symaxis=dict(kind='sym'), wall_valve=dict(kind='wall'), wall_port=dict(kind='wall'), inlet=dict(kind='ptot', p0=pd + drop * INH2O, T0=T0, ramp=(pd, 200), gamma=1.4, L=.06, I=.03, Uref=40.), outlet=dict(kind='pout', p=pd, T=T0)))
    system(case, end, end, funcs=flow_fn(['inlet', 'outlet'])); solve(case, 1, end); m = {q: tail(case, 'm_' + q)[:, 1] for q in ('inlet', 'outlet')}; k = len(m['inlet']) // 8; mi = abs(m['inlet'][-k:].mean()) * 360 / 2.5; pi_ = tail(case, 'p_inlet')[-k:, 1].mean(); dp = pi_ - pd
    C = mi / (math.pi * D * lift * INCH ** 2 * choke_flux(pi_, T0, pd, AIR)); Ct = TR24[lift]
    return dict(kind='poppet', lift=lift, level=level, cells=n, C=C, C_test=Ct, miss=C / Ct - 1, drop_in=dp / INH2O, swing=float(np.ptp(m['inlet'][-k:]) / abs(m['inlet'][-k:].mean())), imbalance=float(abs(m['outlet'][-k:].mean() / m['inlet'][-k:].mean()) - 1))
if __name__ == '__main__':
    kind, v, l = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); os.chdir(os.path.dirname(os.path.abspath(__file__))); x = [float(sys.argv[4])] if kind == 'iso' else []
    o = dict(orifice=orifice, poppet=poppet, iso=iso)[kind](v, l, *x); o = {k: float(x) if isinstance(x, np.floating) else x for k, x in o.items()}; json.dump(o, open('results/' + '_'.join([kind, f'{v:g}'] + [f'{y:g}' for y in x] + [f'L{l}']) + '.json', 'w')); print({k: round(x, 4) if isinstance(x, float) else x for k, x in o.items()})
