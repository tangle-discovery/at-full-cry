"""springcheck.py: what each axle carries, from the lever arms of the rigging and the weight of our own solids, against the printed figures.
    . ~/shop/env.sh; python springcheck.py [--folder raw]
Rigging as drawn, two groups, each side alike:
  front   driver 1's rear hanger pulls on the frame; its two front hangers pull on a cross beam, and that on the long equaliser to the engine truck. (Engineering, 1 Sept 1916, plate XXII, and 30 July 1915, plate VIII)
  rear    driver 2's front hanger pulls on the frame, its rear one and driver 3's front one on an equaliser with even arms; driver 3's rear hangers lift the nose of the trailing truck's casting, which bears on the frame at the ball seats and on its own springs at the axle.
So two pulls, T1 and T2, set every load. The engine's weight and its centre of gravity set those two. Nothing is left to choose: the length of a hanger moves the engine up or down and changes no load while the levers stand level.
1. Levers alone: from the PRINTED load of driver 1 to the engine truck's, and from the PRINTED load of driver 3 to the trailing truck's (Engineering, 4 Aug 1916, p. 99). No weight of the engine is used, only what our wheels, boxes and trucks weigh.
2. Our own weight and centre of gravity, from the solids, with nothing fitted, on the same levers.
3. What the springs carry at the printed loads."""
import sys, os, re, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, layout as L
kit.OUT = os.path.join(HERE, sys.argv[sys.argv.index('--folder') + 1] if '--folder' in sys.argv else 'raw')
# pounds per cubic inch; ordinary book values
RHO = dict(bronze=.318, brass=.306, copper=.323, lagging=.011, wood=.025, leather=.035, firebrick=.07, soot=.03, lime=.05, coal=.047, fire=.047, glass=.09, rubber=.045, hose=.045, white=.05)
WATER = (25300., -10.)          # pounds, and where: 805,000 cu in below a water line at z 147, cut every 8 in through boiler and firebox solids; water at 390 F weighs .0314 lb a cubic inch. About +-6 %. Counted on the boiler as it stood on 23 Dec 2026
EM = 27e6          # elasticity and working stress as A. Schmidt gives them, Elliptic Spring Tables, Railway Age Gazette, Mech. Ed., July 1914: 27,000,000 and 75,000 lb/sq in
X = {k: v[0] for k, v in L.AXLES.items()}; D1, D2, D3, XT = X['drv1'], X['drv2'], X['drv3'], X['trl']; XE = (X['truck1'] + X['truck2']) / 2
W_ = json.load(open(os.path.join(HERE, '..', 'machine.json')))['weights']; PR = W_['by_axle_group']; PRINT = [PR[k] for k in ('engine_truck', 'driver_1', 'driver_2', 'driver_3', 'trailing')]
def place(sub, name):
    "middle of a piece of frame or trucks (all its places together), so that the arms are those of the solids"
    b = [(p, T) for p in kit.load_all([sub]) if p['name'] == name for T in p['T'].astype(float)]; assert b, name; Q = [p['V'] @ T[:3, :3].T + T[:3, 3] for p, T in b]; return (np.min([q.min(0) for q in Q], 0) + np.max([q.max(0) for q in Q], 0)) / 2
def rho(name, mat): return .4 if '/lead ' in name else .26 if mat == 'cast' and name.startswith(('cylinders', 'smokebox')) else .058 if name == 'boiler/sand' else RHO.get(mat, .2836)
def weigh():
    "pounds and place of: the engine; what stands on the driver boxes; the engine truck; what stands on the trailing boxes; the trailing truck's casting with its brake; the long equaliser"
    G = {k: [0., np.zeros(3)] for k in ('engine', 'driver', 'etruck', 'trailer', 'casting', 'beam')}
    onbox = re.compile(r'^frame/(driving spring|spring (saddle|roller|band))'); box = re.compile('shoe|wedge|jaw|binder|frame|liner, screwed')
    fixed = re.compile(r'^trucks/(frame bracket|bearing bracket|wearing plate|oil pipe to|trailer bearing oil|safety chain staple)'); axle = re.compile(r'^trucks/(trailing (journal|spring)|hub |dust guard|journal b|white metal|cellar|oily|front cover|cover stud|journal box|foundry mark on the lid|strap|mouth|lid|spring (saddle|band))')
    for p in kit.load_all():
        if p['sub'] in ('tender', 'tendertrucks'): continue
        V = p['V'].astype(float); F = p['F']; a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; v = np.einsum('ij,ij->i', a, np.cross(b, c)) / 6; vol = v.sum()
        if abs(vol) < 1e-9: continue
        m = ((a + b + c) / 4 * v[:, None]).sum(0) / vol; n = p['sub'] + '/' + p['name']; r = rho(n, p['mat'])
        for T in p['T'].astype(float):
            w = abs(vol * np.linalg.det(T[:3, :3])) * r; q = T[:3, :3] @ m + T[:3, 3]; ks = ['engine']
            if n.startswith('drivers/') and not box.search(n) or onbox.match(n): ks.append('driver')
            elif n.startswith('trucks/') and not fixed.match(n): ks.append('etruck' if q[0] > 100 else 'trailer' if (p['node'] or '').startswith('wheels_') or axle.match(n) else 'casting')
            elif n.startswith('brakes/truck ') and 'hose' not in n: ks.append('casting')
            elif n == 'frame/long equaliser to the engine truck': ks.append('beam')
            for k in ks: G[k][0] += w; G[k][1] += w * q
    G['engine'][0] += WATER[0]; G['engine'][1] += WATER[0] * np.array((WATER[1], 0, 110.)); return {k: (w, m / w) for k, (w, m) in G.items()}
if __name__ == '__main__':
    W = weigh(); E, xe = W['engine'][0], W['engine'][1][0]; ud = W['driver'][0] / 3; ut, wc, g, ue = W['trailer'][0], W['casting'][0], W['casting'][1][0] - XT, W['etruck'][0]; wb, xb = W['beam'][0], W['beam'][1][0]
    xs, xf = place('frame', 'stirrup under the long equaliser')[0], place('frame', 'fulcrum gib of the long equaliser')[0]; xd = place('trucks', 'domed seat of the long equaliser')[0]; xn = place('frame', 'hanger gib under the truck')[0]; xr = place('trucks', 'ball cap of the trailer bearing')[0]
    print(f'arms, from the solids: long equaliser {xf - xs:.2f} in behind its fulcrum, {xd - xf:.2f} ahead; trailing truck: nose {xn - XT:.1f} ahead of the axle, ball seats {xr - XT:.1f}')
    print(f'weights, from the solids: engine in working order {E:,.0f} lb (water {WATER[0]:,.0f} of it), printed {W_["engine_working"]:,}: miss {100 * (E / W_["engine_working"] - 1):+.1f} %. Centre of gravity x {xe:.1f}\n   on the axles without springs between: a driver pair with boxes, saddles and springs {ud:,.0f}; trailing pair with boxes and springs {ut:,.0f}; trailing truck casting with brake {wc:,.0f} at {g:.0f} in ahead of its axle; engine truck complete {ue:,.0f}')
    up, dn = xf - xs, xd - xf; no, rk = xn - XT, xr - XT          # T1, T2: pull of one hanger
    truck = lambda T1: ue + (2 * T1 * up + wb * (xf - xb)) / dn          # the beam's own weight hangs behind the fulcrum and helps the pull
    trail = lambda T2: (2 * T2 * no - wc * g) / rk - 2 * T2 + wc + ut          # moments about the axle, where the trailing springs push: hangers up at the nose, casting down, ball seats down
    say = lambda v: 'engine truck %s | drivers %s %s %s = %s | trailing %s' % (*[f'{q:,.0f}' for q in v[:4]], f'{sum(v[1:4]):,.0f}', f'{v[4]:,.0f}'); miss = lambda v: ', '.join(f'{100 * (a / b - 1):+.1f}' for a, b in zip(v, PRINT))
    print('printed: ' + say(PRINT)); T1, T2 = (PRINT[1] - ud) / 4, (PRINT[3] - ud) / 4; a, b = truck(T1), trail(T2)
    print(f'1. levers alone, from the printed loads of drivers 1 and 3: engine truck {a:,.0f} against {PRINT[0]:,}, miss {100 * (a / PRINT[0] - 1):+.1f} %; trailing truck {b:,.0f} against {PRINT[4]:,}, miss {100 * (b / PRINT[4] - 1):+.1f} %. Each ball seat carries {(2 * T2 * no - wc * g) / rk / 2:,.0f} lb, the fulcrum of the long equaliser {2 * T1 * (up + dn) / dn + wb * (1 + (xf - xb) / dn):,.0f}')
    # two unknown pulls, two sums: total, and moment about x 0
    f = lambda t: np.array([truck(t[0]), ud + 4 * t[0], ud + 4 * t[1], ud + 4 * t[1], trail(t[1])]); xs_ = np.array((XE, D1, D2, D3, XT)); r = lambda t: np.array((f(t).sum() - E, f(t) @ xs_ - E * xe)); r0 = r((0., 0.)); K = np.column_stack([r((1., 0.)) - r0, r((0., 1.)) - r0]); own = f(np.linalg.solve(K, -r0))
    print('2. our own weight and centre of gravity, nothing fitted: ' + say(own) + f'\n   miss in per cent: {miss(own)}')
    xp = float(np.dot(PRINT, xs_) / sum(PRINT)); print(f'   the printed loads put the centre of gravity at x {xp:.1f}; ours is at {xe:.1f}' + (f'. The {sum(PRINT) - E:,.0f} lb between print and ours would have to sit at x {(sum(PRINT) * xp - E * xe) / (sum(PRINT) - E):.0f}' if abs(sum(PRINT) - E) > 1000 else ''))
    print('3. springs at the printed loads, against 75,000 lb/sq in of the time (leaf counts and sections from frame.py and trucks.py)')
    for nm, q, L_, n_, b2, t2 in (('driving, 13 leaves 5 x 5/8, 48 in', (PRINT[2] - ud) / 2, 48., 13, 5., .625), ('trailing, 14 leaves 5 x 1/2, 44 in', (PRINT[4] - ut) / 2, 44., 14, 5., .5), ('engine truck, 14 leaves 5.1 x 1/2, 36 in', (PRINT[0] - .3 * ue) / 2, 36., 14, 5.1, .5)): print(f'   {nm}: {q:,.0f} lb, {1.5 * q * L_ / (n_ * b2 * t2 * t2):,.0f} lb/sq in, {3 * q * L_ ** 3 / (8 * EM * n_ * b2 * t2 ** 3):.1f} in down')
