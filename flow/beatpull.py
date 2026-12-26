"""Does the pull in the smokebox follow the beats in the solved flow?  Last turn of a run: the four-a-turn part of the nozzle's flow and of the draught ahead of and behind the diaphragm, how strong, how late, how alike.   python beatpull.py SERIES.npz [TURN]
The jet's pull is not a rule in this run, it is solved; the chest pressure and the resistance of tubes and bed are given."""
import sys, numpy as np, turns as tn
def look(f, turn=None):
    D, st, info = tn.read(f); R = tn.turns(f)[0]; k = (turn or len(R)) - 1; ok = k > 0 and tn.repeats(R[:k + 1])[0]; print(info['note'], '; turn', k + 1, 'repeats' if ok else 'DOES NOT REPEAT: a look, not a result'); g = st['start'] + 360 * k + np.arange(720) / 2; q = lambda v: np.interp(g, D['deg'], v); S = {'steam at the nozzle, lb/s': q(D['nozzle_fz']) * R[k]['plane_factor'] / tn.LB, 'draught ahead of the diaphragm, in': -(q(D['box_p']) - 101325) / 249.09, 'draught behind it, in': -q(D['p_tubes']) / 249.09, 'draught on the fire, in': -q(D['pf']) / 249.09}; a = None
    for n, v in S.items():
        c = np.fft.rfft(v) / 720; h = 2 * abs(c); share = (h[4] ** 2 + h[8] ** 2 + h[12] ** 2) / (h[1:60] ** 2).sum()
        if a is None: a = v; c0 = c
        r = [np.corrcoef(a, np.roll(v, -s))[0, 1] for s in range(-90, 180)]; j = int(np.argmax(r)) - 90; print(f'  {n}: mean {v.mean():.2f}, from {v.min():.2f} to {v.max():.2f}; four a turn {h[4]:.2f}; share of its swing that comes four times a turn {100 * share:.0f} %; likest to the steam {j / 2:+.1f} deg later, correlation {max(r):.2f}')
if __name__ == '__main__': look(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
