"""balancecheck.py: the counterbalance of the driving wheels, from the volumes of our own solids, beside what is printed.
    . ~/shop/env.sh; python balancecheck.py [--folder raw]
Every piece is weighed (volume times book density, springcheck.py) and its moment about the axle taken in the place it stands in. Rods are laid on their pins as on scales, the rear side rod hanging on the knuckle of the front one: the way the time weighed them (Fowler and Mellin, Locomotive Design, part 3, 1910, p. 42).
Main rod: the end weights are those of the scales. What the rail feels of the back end is a little less, because the rod swings (analysis/hammer.py).
PRINTED  weights and the balanced share, 60 per cent: Railway Age Gazette, Mechanical Edition, March 1915, p. 111, table VI. Limit for the blow, 30 per cent of the standing load at 70 mph: the same journal, July 1914, p. 343.
MAIN ROD counted as the print splits it: back end 565 of 930 lb turns, front end 365 goes to and fro. The Master Mechanics' practice (Railway Age, 12 June 1915, p. 1292) took about half the main rod as turning; the result by that rule is printed beside ours.
RULE     American Railway Master Mechanics' Association, as Fowler and Mellin give it, p. 42: leave 1/400 of the engine's weight unbalanced, split the rest evenly over the wheels; the balanced share between 55 and 65 per cent.
Nothing is fitted. The lead stands as frame of the pockets allows; how much lead the shop poured is not known."""
import sys, os, re, json, numpy as np, springcheck as SC, kit, layout as L
sys.path.insert(0, os.path.join(SC.HERE, '..', 'analysis')); from common import W as PW, RECIP as PRECIP, R, g, om
LEAD = '--nolead' not in sys.argv
def spread(tab, st):
    """the least and the most the weight can be, since no print or photograph found gives its depth. Columns over its outline, set against the solid as built (main wheel: face 31.43, inner plate 26.65; end wheels 31.0, 26.79).
    least: face on the middle plane of the spokes, inner plate level with their backs. most: face .2 behind the crests of the spokes (photograph: ribs stand proud), inner plate as near as box and brake gear allow. Both hang on the ASSUMED section of the spokes."""
    ST, LD, RO, h = .2836, .41, 33.1, .05; U, V = np.meshgrid(np.arange(15, RO, h), np.arange(-RO, RO, h)); r = np.hypot(U, V); p = 360 / 17; off = r * np.sin(np.radians(np.abs((np.degrees(np.arctan2(V, U)) + p / 2) % p - p / 2)))
    t = np.clip((r - 7.5) / 25.5, 0, 1); mids = {2: 30.345 - .52 * t, 1: 30.345 - .95 * t}; ax = (4.84 - 1.64 * t) / 2; sp = off < (2.26 - .38 * t) / 2; one = np.ones_like(r)
    def m(d, f, b, mid):
        ins = (U > d) & (r < RO); dep = np.maximum(f - b, 0); col = np.where((off < .375) | (U < d + .75) | (r > RO - .75), dep * ST, np.minimum(dep, 1.5) * ST + np.maximum(dep - 1.5, 0) * LD)
        return ((col + np.where(sp, (np.maximum(mid + ax - f, 0) + np.maximum(b - mid + ax, 0) - 2 * ax) * ST, 0)) * U)[ins].sum() * h * h / R
    print('   DEPTH NOT KNOWN: least and most that is possible, the driver, left over, blow at 50 and 70 mph; an even 275 lb a wheel is our own split of the printed 60 per cent'); tot_ = {'least': 0., 'most': 0.}; LM = []; HALF = PW['rod_back'] - (PW['rod_back'] + PW['rod_front']) / 2
    for i, ob in sorted(tab):
        mid = mids[2 if i == 2 else 1]; d, ff, bb = (19.75, 31.43, 26.65) if i == 2 else (25.4, 31., 26.79); b0 = m(d, ff * one, bb * one, mid); w = []
        for k, f, b in (('least', mid, mid - ax), ('most', mid + ax - .2, bb * one)):
            o = ob + m(d, f, b, mid) - b0; tot_[k] += o; LM = LM + [o] if i == 2 else LM; w.append(f'{k} {o:+6.0f} lb, ' + ' and '.join(f'{abs(o) / g * om(v) ** 2 * R:6,.0f} lb = {100 * abs(o) / g * om(v) ** 2 * R / st[i - 1]:.0f} %' for v in (50, 70)))
        print(f'      driver {i}: ' + ' | '.join(w))
    print(f"      to and fro weight balanced: {100 * tot_['least'] / PRECIP:.0f} to {100 * tot_['most'] / PRECIP:.0f} per cent; printed 60")
    print(f'      by the practice of 1915, half the main rod turning, driver 2 has {HALF:.0f} lb less to carry: least {LM[0] + HALF:+.0f}, most {LM[1] + HALF:+.0f}; what goes to and fro is then {PRECIP + HALF:.0f} lb, and 60 per cent of it wants {.2 * (PRECIP + HALF):.0f} a wheel')
    mid = mids[2]; f = mid + ax - .2; b = 26.65 * one; M = m(19.75, f, b, mid); print('      what else could add to the most in the main wheel, lb at the crank: ' + ', '.join(f'{n} {m(*a, mid) - M:+.0f}' for n, a in (('inner plate at 26.3', (19.75, f, 26.3 * one)), ('edge .5 in nearer', (19.25, f, b)), ('no ribs, face at the crests', (19.75, mid + ax, b)), ('spokes 1 in further out, the face with them', (19.75, f + 1, b)))))
    B = lambda o: 100 * abs(o) / g * om(70) ** 2 * R / st[1]
    print(f"   IN SHORT, main wheel at 70 mph: {B(LM[0]):.0f} to {B(LM[1]):.0f} per cent from the least to the most possible depth, printed limit 30; balanced share {100 * tot_['least'] / PRECIP:+.0f} to {100 * tot_['most'] / PRECIP:+.0f}, printed 60: NOT REACHED. Assumed in it: the weight's depth, crank boss, place and section of the spokes, the tyre's holding lip")
def pieces():
    for p in kit.load_all(['drivers', 'rods', 'valvegear', 'cylinders']):
        n = p['node'] or ''
        if not n.startswith(('wheels_drv', 'mainrod', 'siderod', 'piston', 'ecc_', 'union_link', 'comb_lever')): continue
        V = p['V'].astype(float); F = p['F']; a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; v = np.einsum('ij,ij->i', a, np.cross(b, c)) / 6; vol = v.sum()
        if abs(vol) < 1e-9: continue
        m = ((a + b + c) / 4 * v[:, None]).sum(0) / vol; r = SC.rho(p['sub'] + '/' + p['name'], p['mat']); r = .41 if p['name'].startswith('lead in') else r
        for T in p['T'].astype(float): yield n, p['name'], abs(vol * np.linalg.det(T[:3, :3])) * r, T[:3, :3] @ m + T[:3, 3]
Q = list(pieces()); X = {1: SC.D1, 2: SC.D2, 3: SC.D3}
def tot(f): q = [(w, c) for n, k, w, c in Q if f(n, k, c)]; w = sum(a for a, _ in q); return w, (sum(a * c for a, c in q) / w if w else np.zeros(3))
if __name__ == '__main__':
    out = []; worst = []
    for side, s in (('right', '_R'), ('left', '_L')):
        sg = -1 if s == '_R' else 1; on = lambda c: c[1] * sg > 5
        pin = {i: tot(lambda n, k, c: n == f'wheels_drv{i}' and on(c) and k in ('main crank pin', 'side rod pin', 'crank pin', 'end crank pin') )[1] for i in X}; e = pin[2] - (X[2], 0, 40); e[1] = 0; e /= np.linalg.norm(e); q = np.array((-e[2], 0, e[0]))          # toward the crank; square to it
        axle = {i: np.array((X[i], 0., 40.)) for i in X}; crank = {i: axle[i] + R * e for i in X}
        wr, cr = tot(lambda n, k, c: n == 'mainrod' + s); P = L.pose('mainrod' + s)[:3, 3]; d = crank[2] - P; d[1] = 0; back = wr * float((cr - P) @ d / (d @ d)); front = wr - back
        wf, cf = tot(lambda n, k, c: n == 'siderod_front' + s); wb, cb = tot(lambda n, k, c: n == 'siderod_rear' + s); xk = crank[2][0] - 14.5; x3 = crank[3][0]; r3 = wb * (xk - cb[0]) / (xk - x3); kn = wb - r3; r1 = (wf * (cf[0] - crank[2][0]) - kn * 14.5) / 83.; r2 = wf + kn - r1
        rec = tot(lambda n, k, c: n == 'piston' + s)[0]; un = tot(lambda n, k, c: n == 'union_link' + s)[0]; recip = rec + front + PW['comb']
        we, ce = tot(lambda n, k, c: n == 'ecc_crank' + s); wl, cl = tot(lambda n, k, c: n == 'ecc_rod' + s)
        ep = tot(lambda n, k, c: n == 'ecc_crank' + s and k == 'eccentric pin')[1]
        rows = [('main rod, back end', back, PW['rod_back']), ('main rod, front end', front, PW['rod_front']), ('side rods on pin 1', r1, PW['side_front']), ('side rods on the main pin', r2, PW['side_main']), ('side rods on pin 3', r3, PW['side_back']), ('piston, rod, crosshead, pin', rec, PW['piston'] + PW['xhd']), ('all that goes to and fro', recip, PRECIP)]
        print(f'{side} side, pounds: ours, printed, miss')
        for k, a, b in sorted(rows, key=lambda t: -abs(t[1] / t[2] - 1)): print(f'   {k:32s}{a:8.0f}{b:8.0f}{100 * (a / b - 1):+7.1f} %')
        share = 0; tab = []
        for i in X:
            w, c = tot(lambda n, k, c: n == f'wheels_drv{i}' and on(c) and (LEAD or not k.startswith('lead in'))); m = w * (c - axle[i])          # wheel with its crank pin, half the axle has no moment
            cw = tot(lambda n, k, c: n == f'wheels_drv{i}' and on(c) and k.startswith('lead in')); rods = {1: r1, 2: r2 + back, 3: r3}[i]; pr = {1: PW['side_front'], 2: PW['side_main'] + PW['rod_back'], 3: PW['side_back']}[i]
            own = m + rods * R * e; prt = m + pr * R * e
            if i == 2: x_ = we * (ce - axle[2]) + (wl * .5) * (ep - axle[2]); own += x_; prt += x_
            ob = -float(own @ e) / R; obp = -float(prt @ e) / R; sq = float(own @ q) / R; share += ob; tab.append((i, -float(m @ e) / R, rods, ob, obp, sq, cw[0]))
        need = .6 * PRECIP / 3; st = [SC.PRINT[i] / 2 for i in X]
        print(f'   to balance: 60 per cent of {PRECIP:.0f} over three wheels, {need:.0f} lb each. Rule of 1/400: {(PRECIP - sum(SC.PRINT) / 400) / 3:.0f} each, {100 * (1 - sum(SC.PRINT) / 400 / PRECIP):.0f} per cent, which its own floor of 55 lifts to {.55 * PRECIP / 3:.0f}')
        for i, cwt, rods, ob, obp, sq, ld in sorted(tab, key=lambda t: -abs(t[3] - need)):
            blow = lambda o, v: o / g * om(v) ** 2 * R; print(f'   driver {i}: the wheel alone balances {cwt:5.0f} lb at the crank (lead {ld:.0f} lb in it); rods and gear on it {cwt - ob:5.0f}; left over {ob:+5.0f} lb, wanted {need:.0f}: miss {ob - need:+.0f}. With the printed rod weights left over {obp:+.0f}. Square to the crank {sq:+.0f}')
            print('             blow on the rail: ' + ', '.join(f'{v} mph {abs(blow(ob, v)):,.0f} lb = {100 * abs(blow(ob, v)) / st[i - 1]:.0f} %' for v in (50, 70, 80)) + f' of {st[i - 1]:,.0f} standing')
        print(f'   to and fro weight balanced: {100 * share / recip:.0f} per cent of ours, {100 * share / PRECIP:.0f} of the printed weight; printed 60. Blow allowed at 70 mph: 30 per cent')
        if side == 'right': spread([(t[0], t[3]) for t in tab], st)
