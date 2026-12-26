"""A stand-in engine of plain rings, slots and pipes, with none of her shapes: it proves the mesher (engine_mesh.py), the sliding round valves, the moving pistons and the run file (engine_run.py) before her castings go in, and times them.
Checked against sums that must close: mass of every space against what crossed its edges; the area each valve edge uncovers.  Its flow says nothing about the engine.
  python mock.py geom OUTDIR"""
import sys, os, json, numpy as np
HERE0 = os.getcwd()          # the imports below change the folder
import engine_geom as e
M, Q, un = e.M, e.Q, e.un; X0, YC, ZC, YV, ZV, RV, RC = e.X0, e.YC, e.ZC, e.YV, e.ZV, e.RV, e.RC
def side():
    v = lambda r, a, b: Q.cx(r, a, b, YV, ZV, 256); c = lambda r, a, b: Q.cx(r, a, b, n=256); box = lambda a, b: M.cube(tuple(np.subtract(b, a))).translate(tuple(a)); bore = v(RV, -40, 40) + c(RC, -40, 40)
    o = {'steam': v(8.2, -7, 7) + M.cylinder(8.3, 3.5, 3.5, 64).translate((X0, YV, 71.05))}
    for n, g in (('front', 1), ('back', -1)):
        a, b = sorted((g * 13.32, g * 15.31)); d, f = sorted((g * 15.38, g * 17.4)); ring = v(7.6, a, b); duct = M.hull_points(np.array([(X0 + x, y, z) for x, z in ((a, 61.), (b, 61.)) for y in (-56, -41)] + [(X0 + x, y, z) for x, z in ((d, 53.), (f, 53.)) for y in (-54, -34)])); duct = duct + box((X0 + d, -54, 45), (X0 + f, -34, 53.05)); o[n] = ring + duct
    ex = v(8.6, 19, 22.2) + v(8.6, -22.2, -19); ex = ex + un([box((X0 + g * 20.6 - 1.6, YV, 73.), (X0 + g * 20.6 + 1.6, 1.5, 77.5)) for g in (1, -1)]) + box((X0 - 22.2, -7, 73), (X0 + 22.2, 1.5, 77.5)); o['exhaust'] = ex
    return {k: max((p - bore).decompose(), key=lambda q: q.volume()) for k, p in o.items()}
def main(out):
    os.makedirs(out, exist_ok=True); S = side(); parts = {}
    for k in ('steam', 'front', 'back'): parts[k + '_R'], parts[k + '_L'] = S[k], e.flip(S[k])
    pipe = M.cylinder(24, 5.6, 4.2, 96).translate((X0, 0, 77)) + M.cylinder(29.2, 4.2, 6.5, 96).translate((X0, 0, 100.9)); parts['exhaust'] = max(un([S['exhaust'], e.flip(S['exhaust']), pipe]).decompose(), key=lambda q: q.volume())
    info = dict(source='mock.py, no solids of hers', inside=dict(steam_R=[184, YV - 7.1, ZV], steam_L=[184, -YV + 7.1, ZV], front_R=[198.4, YV, 58.5], front_L=[198.4, -YV, 58.5], back_R=[169.6, YV, 58.5], back_L=[169.6, -YV, 58.5], exhaust=[184.1, .1, 85.]), volumes={k: p.volume() for k, p in parts.items()})
    e.write(out + '/engine.stl', parts, dict(X0=-1e4, top=130.1, B=[(1e4, 0)], nz=-1e4), info); json.dump(info, open(out + '/engine.json', 'w'), indent=1, default=float); print(info['volumes'])
if __name__ == '__main__': main(os.path.join(HERE0, os.path.expanduser(sys.argv[2])))
