"""What the front side rod carries in our own simulation.   python analysis/motion/rod_load.py
Steam pressures: analysis/torque_input*.csv, written by physics/engine.mjs. Each piston's push, less what its own parts take to be sped up, turns the main wheels; one third of the turning goes to the front pair, as the wheels press alike on the rail (assumed: rods without play, no slipping).
Two rods, one a side, share that third. How, depends on play and stiffness that nobody knows. Both ends are given: 'shared' as two equal springs would, and 'one side' where the other rod still floats in its play."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); R, L, D = 14., 129., 80.; AF, AB = math.pi / 4 * (27 ** 2 - 3.5 ** 2), math.pi / 4 * (27 ** 2 - 4.5 ** 2); RECIP = 1376.
for f, mph in (('torque_input.csv', 5), ('torque_input_70.csv', 70)):
    rows = [list(map(float, r)) for r in csv.reader(l for l in open(os.path.join(H, '..', f)) if not l.startswith(('#', 'c')))]; w = mph * 17.6 / (D / 2); T = []; FP = []
    def arm(t): s, c = math.sin(t), math.cos(t); return R * (s + R / L * s * c / math.sqrt(1 - (R / L * s) ** 2)), RECIP / 386.1 * w * w * R * (c + R / L * math.cos(2 * t))
    for d, a, b, e, g in rows: k, i = arm(math.radians(d)); x = a * AF - b * AB; FP.append(x); T.append([d, (x - i) * k, e, g])
    # left crank: its cards are given at the same moment; its angle is found from where its own front pressure starts
    best = None
    for lag in (90, -90):
        q = [t[1] + (lambda th: (t[2] * AF - t[3] * AB - arm(th)[1]) * arm(th)[0])(math.radians(t[0] + lag)) for t in T]; m = sum(q) / len(q); best = max(best or (-1e9,), (m, lag, q))
    m, lag, q = best; third = [v / 3 for v in q]; sh = [v / R * math.sin(math.radians(t[0])) for v, t in zip(third, T)]; one = [min(abs(v / R / math.sin(math.radians(t[0]))), 1e9) if abs(math.sin(math.radians(t[0]))) > .7071 else 0 for v, t in zip(third, T)]
    M = (355 + 57 + 31) / 2 / 386.1 * w * w * R
    print(f'{mph:3d} mph: greatest push of the piston {max(map(abs, FP)):,.0f} lb; mean pull at the rail {m / (D / 2):,.0f} lb, greatest {max(q) / (D / 2):,.0f}; front side rod, shared {max(sh):,.0f} to {min(sh):,.0f} lb, one side alone at most {max(one):,.0f} lb; its front half thrown outward {M:,.0f} lb')
