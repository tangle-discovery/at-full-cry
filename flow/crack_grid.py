"""Why one of seven grids bends in `gas3d_test.py crack`: the same slowly opening valve on six positions of the 10 mm grid and three of the 5 mm grid.  Printed at each opening: open area the grid gives and flow it passes, both over the exact ones.
  python crack_grid.py"""
import numpy as np, inspect, movers, gas3d_test as T
from gas3d_test import *
s = inspect.getsource(T.crack).replace("def crack():", "def crk(LIST, keep):").replace("in ((.01, .0017), (.0071, .0017), (.0071, .0031), (.0071, .0052), (.005, .0017), (.005, .0008), (.0037, .0017))", "in LIST")
s = s.replace("; D = [(0., q())]", "; D = [(0., q())]; za, zb = C['lab'][C['a']].astype(int), np.where(C['b'] >= 0, C['lab'][np.maximum(C['b'], 0)].astype(int), -9); th = ((za == 100) & (zb == 1) | (za == 1) & (zb == 100)); N = C['N']; S = [(0., float((G.mover.A.numpy() * th).sum()))]").replace("D.append((G.t, q()))", "D.append((G.t, q())); S.append((G.t, float((G.mover.A.numpy() * th).sum())))").replace("        up = np.interp(", "        keep.append((h, off, o, m / ide, np.array(S), C, th))\n        up = np.interp(")
exec(s); K = []; crk([(.01, q) for q in (.0017, .0, .0033, .005, .0067, .0085)] + [(.005, q) for q in (.0008, .0017, .0035)], K)
Q = (.005, .01, .015, .02, .025, .03, .035, .04, .045, .05)
for h, off, o, m, S, C, th in K:
    full = S[:, 1]; a = np.interp((np.array(o)), o[:100], (full[1:] + full[:-1])[:100] / 2); i = np.where(th)[0]; x = C['X'][np.where(C['lab'][C['a'][i]] == 1, C['a'][i], C['b'][i]), 0]; e = i[x > 0]; slot = (C['lab'] == 1) & (C['X'][:, 0] > 0); j = np.where(slot & (C['X'][:, 0] > .01 - 1.01 * h))[0]
    print(f'{h * 1e3:.0f} mm, off {off * 1e3:.1f}: outer slot edge {((.01 + .1 - off) / h) % 1:.2f} cell past a grid plane; slot cells next to it, volume in cells: {np.unique((C["V"][j] / h ** 3).round(2))[[0, -1]].tolist()}, {len(j)}')
    A = np.interp(np.array(Q) * IN, o[:100], a[:100]); print('   opening in:', *(f'{q:.3f}' for q in Q)); print('   area/last :', *(f'{v / A[-1] / (q / Q[-1]):.3f}' for q, v in zip(Q, A))); M = np.interp(np.array(Q) * IN, o[:100], m[:100]); print('   flow/ideal:', *(f'{v / (q * IN):.3f}' for q, v in zip(Q, M)), flush=True)
