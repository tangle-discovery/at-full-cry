"""What the running model needs of the machine, read from the present solids: bore, clearance, chest, pipes, exhaust passages, nozzle, moving masses. Writes solids.json; `python solids.py` also prints them beside physics/params.mjs.
Clearance and passage volumes are those of dense/passages.py (exact test, both sides alike); its printed figures are read from the log given as first argument."""
import sys, os, json, re, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D = HERE + '/../dense'; sys.path.insert(0, D); os.chdir(D); import pick
CU = .0254 ** 3; S = pick.Pieces(); R = {}
def vol(i): v, t = S.mesh(i); a = v[t].astype(float); a = a - a[:, 0].mean(0); return abs(np.einsum('ij,ij->i', a[:, 0], np.cross(a[:, 1], a[:, 2])).sum() / 6)
def ring(sel, k=0, axis=0):          # inside and outside diameter of a plain round pipe
    i = S.take(sel)[k]; v = S.mesh(i)[0]; o = [q for q in range(3) if q != axis]; c = (v.min(0) + v.max(0)) / 2; r = np.hypot(v[:, o[0]] - c[o[0]], v[:, o[1]] - c[o[1]]); return 2 * r.min(), 2 * r.max(), v[:, axis].max() - v[:, axis].min()
di, do, _ = ring('boiler/dry pipe, front length'); Ld = 149.9 + 15.9; R['dry pipe bore, length'] = [di, Ld]
# superheater elements: metal volume and outside surface give the bore
J = json.load(open(HERE + '/results/port_geom.json')) if os.path.exists(HERE + '/results/port_geom.json') else None
OD = 1.5; L = 1153.9 * 144 / math.pi / OD; ID = 1.2; Vsh = math.pi / 4 * ID ** 2 * L; R['superheater elements: length for 1,153.9 sq ft of 1 1/2 in pipe, volume (bore 1.2 assumed)'] = [L, Vsh]
P0 = np.array([S.mid[i] for i in S.take('smokebox/steam pipe ball ring')]); P1 = np.array([S.mid[i] for i in S.take('smokebox/steam pipe lower ball ring')]); f = np.array([S.mid[i] for i in S.take('smokebox/outside steam pipe foot flange')]); k = lambda P: P[np.argmin(P[:, 1])]
Lp = 8 + 1.08 * (np.linalg.norm(k(P0) - k(P1)) + np.linalg.norm(k(P1) - k(f))); Ap = 38.4; R['steam pipe of one side: length, clear area at the casting'] = [Lp, Ap]
log = open(sys.argv[1]).read() if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else ''
swept = math.pi / 4 * 27 ** 2 * 28; m = re.search(r'live steam (\d+) cu in.*?exhaust (\d+) cu in', log, re.S); live, exh = (float(m[1]), float(m[2])) if m else (1119., 5848.); q = re.findall(r'(front|back)[^\n]*?([\d,]+) cu in = ([\d.]+) %', log); clear = [float(dict((a, c) for a, b, c in q)[e]) / 100 for e in ('front', 'back')] if len({a for a, *_ in q}) == 2 else [.1003, .0561]
R['live steam space, exhaust passages of one side'] = [live, exh]; between = math.pi * (6.02 ** 2 - 2.9 ** 2) * 24 - 400; ends = 2 * math.pi * 6.02 ** 2 * 5 + math.pi * 2.75 ** 2 * 24 * .8
V = dict(head=(Vsh / 2 + 4000) * CU, chest=(live + between + Ap * Lp) * CU, exh=(exh + ends) * CU, pipe=(math.pi / 4 * (12.2 * 7.0) * 18.2 + 270) * CU); z = .018 * Lp / 7 + .5 + 2 * .25
def node(n): I = [i for i in range(len(S.id)) if S.node[i] == n]; g = {}; [g.__setitem__(S.mat[i], g.get(S.mat[i], 0) + vol(i)) for i in I]; return sum(v * {'bronze': .32, 'brass': .31, 'babbitt': .27, 'lead': .41}.get(m, .283) for m, v in g.items())
W = {n: round(node(n + '_R'), 1) for n in ('piston', 'valve', 'mainrod', 'siderod_front', 'siderod_rear', 'ecc_rod')}
o = dict(clear=clear, V=V, Kside=z / 2 / (Ap * .0254 ** 2) ** 2, Aexh=57.7 * .0254 ** 2 * .8, weights_lb=W, read=R, assumed=['superheater bore 1.2 in', 'half of the superheater counts to the space ahead of the chests, 4,000 cu in for its header', 'steam pipe loss: friction .018, entry .5, two bends .25 each', 'exhaust pipe entered at .8 of its half area'])
json.dump(o, open(HERE + '/solids.json', 'w'), indent=0, default=float); print(json.dumps(o, default=float))
