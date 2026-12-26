"""Reduces a run of engine3d.py turn by turn: work of each cylinder end, steam per turn, the four beats, draught, and how far each turn is from the one before.   python turns.py SERIES.npz [SERIES.npz ...]      python turns.py repeats SERIES.npz: ends with 0 if the last turn repeats the one before"""
import sys, json, numpy as np, engine3d as e3
LB, HP = .45359237, 745.7
def read(f):
    z = np.load(f); n = [str(q) for q in z['names']]; S = z['ser']; st = json.loads(str(z['state'])); return {k: S[:, i] for i, k in enumerate(n)}, st, json.loads(str(z['info']))
def turns(f):
    D, st, info = read(f); T = 60. / st['rpm']; N = int(D['t'][-1] / T + .002); out = []
    up = sum(D[q + '_m'] for q in e3.GROUPS[:6] + e3.GROUPS[7:13])          # all gas ahead of the exhaust pipe
    for k in range(N):
        i = np.where((D['t'] >= k * T) & (D['t'] <= (k + 1) * T * 1.00001))[0]; t = D['t'][i]; r = dict(turn=k + 1); w = {}
        for e in ('cyl_fR', 'cyl_bR', 'cyl_fL', 'cyl_bL'): w[e] = float(np.trapezoid(D[e + '_p'][i], D[e + '_V'][i]))
        r['hp'] = sum(w.values()) / T / HP; r['work_share'] = {e: v / sum(w.values()) for e, v in w.items()}; r['steam_in_lb'] = float(-np.trapezoid(D['out_R'][i] + D['out_L'][i], t)) / LB; m = D['nozzle_fz'][i] ; r['steam_nozzle_lb'] = float(np.trapezoid(m, t)) / LB
        r['draught_box_in'] = float(-(np.trapezoid(D['box_p'][i], t) / (t[-1] - t[0]) - 101325.) / 249.09); r['draught_fire_in'] = float(-np.trapezoid(D['pf'][i], t) / (t[-1] - t[0]) / 249.09)
        r['steam_left_valves_lb'] = r['steam_in_lb'] - float(up[i[-1]] - up[i[0]]) / LB; r['plane_factor'] = r['steam_left_valves_lb'] / r['steam_nozzle_lb']; m = m * r['plane_factor']          # the flow at the nozzle is read in the middles of the cells of one layer, where the bore narrows, and comes out low (11.6 % at .4 in); beat by beat the shortfall against the steam that has left the valves is the same within .4 %, wrong and right setting, so one factor a turn mends it: what leaves the valves in a turn leaves the nozzle
        g = np.arange(0, 720) / 2 + st['start']; a = D['deg'][i] - 360 * k; q = np.interp(g, a, m); mo = e3.motion(st['setting'], st['gear']); ed = info['slots']; x = np.arange(0, 720) / 2 + st['start']; op = []
        for nm, (_, v) in mo.items():
            for end, sg in (('f', 1), ('b', -1)): o = np.array([max(abs(z) for z in ed[end]) - e3.XB - sg * v(d) for d in x]); j = np.where((o <= 0) & (np.roll(o, -1) > 0))[0][0]; op.append((int(j), nm + end))          # half degrees after the start at which an exhaust edge opens
        op.sort(); F = np.convolve(np.r_[q[-6:], q, q[:6]], np.ones(5) / 5, 'same')[6:-6]; tr = []
        for j, _ in op:
            u = j
            while u < j + 100 and F[(u + 2) % 720] <= F[u % 720]: u += 1
            tr.append(u)
        if all(b > a for a, b in zip(tr, tr[1:] + [tr[0] + 720])):          # where two beats run into one there is no trough between them: no figures for beats then
            c = np.r_[0, np.cumsum(np.r_[q, q, q])] * T / 720 / LB; w4 = [(tr[z], tr[z + 1] if z < 3 else tr[0] + 720) for z in range(4)]; b = [c[y] - c[z] for z, y in w4]; Q = np.r_[q, q]; pk = [Q[z:y].max() / LB for z, y in w4]; on = []
            for (z, y), p in zip(w4, pk): u = z; lo = Q[z] / LB; u = z + int(np.argmax(Q[z:y] / LB >= (lo + p) / 2)); on.append(u / 2 + st['start'])
            r.update(beats_of=[n for _, n in op], beats_lb=b, peaks_lb_s=pk, onset_deg=on, gaps_deg=[(on[(z + 1) % 4] + (360 if z == 3 else 0)) - on[z] for z in range(4)], beats_apart_pct=(max(b) - min(b)) / np.mean(b) * 100)
        else: r.update(beats_of=[n for _, n in op], beats_lb=[float('nan')] * 4, peaks_lb_s=[float('nan')] * 4, onset_deg=[float('nan')] * 4, gaps_deg=[float('nan')] * 4, beats_apart_pct=float('nan'))
        r['cards'] = {e: np.interp(np.arange(0, 720) / 2 + st['start'], a, D[e + '_p'][i]) for e in w}; out.append(r)
    return out, st, info
# when a turn repeats the one before; written on 24 December 2026 before any run on the solids of 8bfa189
SAME = dict(hp=1., steam=1., beat=1., draught=2., gap=.5)          # per cent, per cent, per cent of the mean beat, per cent, degrees
def repeats(R):
    a, b = R[-2:]; d = dict(hp=100 * abs(b['hp'] / a['hp'] - 1), steam=100 * abs(b['steam_in_lb'] / a['steam_in_lb'] - 1), beat=100 * max(abs(x - y) for x, y in zip(a['beats_lb'], b['beats_lb'])) / np.mean(b['beats_lb']), draught=100 * abs(b['draught_box_in'] / a['draught_box_in'] - 1), gap=max(abs(x - y) for x, y in zip(a['gaps_deg'], b['gaps_deg']))); return all(d[k] < SAME[k] for k in SAME), d
def second(R, rpm):
    "above 60 rpm, where single beats run together: the last turn against the turn one second before it, the same span as at 60 rpm, same limits for power, steam and draught (written before any run at 120 or 240 rpm)"
    n = round(rpm / 60)
    if len(R) <= n: return False, {}
    a, b = R[-1 - n], R[-1]; d = {k: 100 * abs(b[q] / a[q] - 1) for k, q in (('hp', 'hp'), ('steam', 'steam_in_lb'), ('draught', 'draught_box_in'))}; return all(d[k] < SAME[k] for k in d), d
if __name__ == '__main__' and sys.argv[1] in ('repeats', 'second'):
    R, st, info = turns(sys.argv[2]); ok, d = second(R, st['rpm']) if sys.argv[1] == 'second' else repeats(R) if len(R) > 1 else (False, {}); print(f'turn {len(R)}:', 'repeats' if ok else 'does not repeat yet', {k: f'{v:.2f} of {SAME[k]}' for k, v in d.items()}); sys.exit(not ok)
if __name__ == '__main__':
    for f in sys.argv[1:]:
        R, st, info = turns(f); print(info.get('note', '')); print(f, st['setting'], st['gear'], st['rpm'], 'rpm, finest cell', info['h'], 'in; one-dimensional model:', st['ihp'], 'hp')
        for i, r in enumerate(R):
            d = '' if i == 0 else f"; against the turn before: hp {(r['hp'] / R[i - 1]['hp'] - 1) * 100:+.2f} %, steam {(r['steam_in_lb'] / R[i - 1]['steam_in_lb'] - 1) * 100:+.2f} %, draught {(r['draught_box_in'] / R[i - 1]['draught_box_in'] - 1) * 100:+.2f} %, worst point of a card {max(np.abs(r['cards'][e] - R[i - 1]['cards'][e]).max() for e in r['cards']) / 6894.757:.2f} psi"
            print(f"  turn {r['turn']}: {r['hp']:.0f} hp, steam in {r['steam_in_lb']:.3f} lb, out of the valves {r['steam_left_valves_lb']:.3f} lb (nozzle plane read x {r['plane_factor']:.3f}), draught in box {r['draught_box_in']:.2f} in, on the fire {r['draught_fire_in']:.2f} in, beats {[round(float(x), 3) for x in r.get('beats_lb', [])]} lb, {r.get('beats_apart_pct', float('nan')):.1f} % apart, gaps {[round(x, 1) for x in r['gaps_deg']]} deg, peaks {[round(float(x), 2) for x in r['peaks_lb_s']]} lb/s" + d)
