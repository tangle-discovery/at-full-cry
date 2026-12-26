#!/usr/bin/env python
"""Change the engine in machine.json terms and prove the build follows: every part is rebuilt, every body tested for validity, and the changed size is measured on the new solids.
   python variants.py [name ...]      writes variants.json.  It shows that the model rebuilds and that the parts named below still pass and meet; it says nothing about strength or running.
   drivers_84 is there to fail: 84 in drivers cannot stand at the K4s's 83 in spacing, and the check must say so."""
import sys, os, json, math, time, traceback, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/src')
from concurrent.futures import ProcessPoolExecutor
CASES = {'as_built': {}, 'bore_25': {'cylinder.bore': 25}, 'bore_29': {'cylinder.bore': 29}, 'stroke_26': {'cylinder.stroke': 26}, 'stroke_30': {'cylinder.stroke': 30}, 'drivers_72': {'wheels.driver_d': 72}, 'drivers_84': {'wheels.driver_d': 84},
         'tubes_204': {'boiler.tube_len': 204}, 'tubes_240': {'boiler.tube_len': 240}, 'all_four': {'cylinder.bore': 25.5, 'cylinder.stroke': 30, 'wheels.driver_d': 76, 'boiler.tube_len': 216}}
def group(a):
    import assembly, params, kit; from build123d import Compound; case, name = a; P = assembly.setup(params.load(overrides=CASES[case])); f = next(g for g in assembly.GROUPS if g.__name__ == name); r = dict(case=case, bodies=0, invalid=[], empty=[], error=None, size={})
    try:
        for n in f(P):
            if n.twin: continue
            L = [(p['mat'], p['shape']) for p in n.parts] + [(q['mat'], q['shape']) for q in n.inst if q['shape'] is not None]; box = {}
            for m, s in L:
                r['bodies'] += len(s.solids()) or 1
                if not s.is_valid: r['invalid'].append(f'{n.name}.{m}')
                if kit.volume(s) <= 0: r['empty'].append(f'{n.name}.{m}')
                b = s.bounding_box(); q = box.setdefault(m, [b.min.X, b.max.X, b.min.Z, b.max.Z]); q[:] = [min(q[0], b.min.X), max(q[1], b.max.X), min(q[2], b.min.Z), max(q[3], b.max.Z)]
            if n.name in ('wheels_drv2', 'piston_R', 'cylinders', 'boiler_shell', 'mainrod_R', 'smokebox', 'frame'): r['size'][n.name] = dict(pivot=list(map(float, n.pivot)), box=box)
            if n.name == 'boiler_shell' or n.name == 'firebox':                                     # least gap from the drivers, flanges included, to the plate
                R = P.wheels.driver_d / 2 + P.wheels_K4s.flange if hasattr(P, 'wheels_K4s') else P.wheels.driver_d / 2 + 1.1
                D = [kit.cyl('y', R, 26.6, 32.2, (x, P.axle_z)) for x in P.drv_x]; r['size'][n.name + '_gap'] = min(p['shape'].distance_to(d) for p in n.parts if p['mat'] in ('plate', 'ring', 'jacket') for d in D)
            if n.name == 'cylinders':
                H = [p['shape'] for p in n.parts if p['mat'] in ('heads', 'cast', 'bore')]; pn = next(m for m in assembly.n_piston(P) if m.name == 'piston_R'); hd = [p['shape'] for p in pn.parts if p['mat'] == 'head'][0]; sg = 1 if H[0].bounding_box().max.Y > 1 else -1; c = {}
                ends = [p['shape'] for p in n.parts if p['mat'] == 'heads']; k = P.cylinder.stroke / 2
                for tag, dx in (('front', 0), ('back', -2 * k)):
                    m = kit.mv(kit.flip(hd) if sg > 0 else hd, pn.pivot[0] + dx, sg * abs(pn.pivot[1]), pn.pivot[2]); c[tag + '_gap'] = min(e.distance_to(m) for e in ends); c[tag + '_overlap'] = sum(kit.volume(kit.common(m, h)) for h in H)
                r['size']['piston_fit'] = c
            for q in n.inst:
                if n.name == 'tubes': r['size']['tubes'] = dict(length=float(max(v[0] for v in q['light'][0]) - min(v[0] for v in q['light'][0])) if q['light'] else 0, count=len(q['pts']), x0=float(q['pts'][0][0]))
    except Exception: r['error'] = f'{name}: ' + traceback.format_exc()[-400:]
    return r
def main():
    import assembly, params; pick = [a for a in sys.argv[1:] if a in CASES] or list(CASES); jobs = [(c, g.__name__) for c in pick for g in assembly.GROUPS]; t = time.time(); out = {}; bad = 0
    with ProcessPoolExecutor(2) as ex: res = list(ex.map(group, jobs))
    for c in pick:
        R = [r for r in res if r['case'] == c]; Z = {}; [Z.update(r['size']) for r in R]; P = assembly.setup(params.load(overrides=CASES[c])); fit = []; err = [r['error'] for r in R if r['error']]; inv = sum((r['invalid'] for r in R), []); emp = sum((r['empty'] for r in R), []); C = {}
        if not err:
            w = Z['wheels_drv2']; q = w['box']['tyre']; od = q[1] - q[0]; p = Z['piston_R']['box']['head']; f = Z['piston_fit']; T = Z['tubes']
            C = {'axle above rail': w['pivot'][2], 'driver over the flanges': od, 'gap between driver flanges': P.wheels.driver_spacing - od, 'drivers to boiler and firebox plate': min(Z['boiler_shell_gap'], Z['firebox_gap']), 'piston diameter': p[3] - p[2], 'piston to front head at dead centre': f['front_gap'], 'piston to back head at dead centre': f['back_gap'], 'piston inside metal, cu in': f['front_overlap'] + f['back_overlap'], 'tubes and flues': len(P.tubes) + len(P.flues), 'tube over the beads': T['length'], 'front tube sheet to back tube sheet': P.fts_x - P.bts_x}
            C = {k: round(float(v), 3) for k, v in C.items()}
            want = {'axle above rail': P.wheels.driver_d / 2, 'piston diameter': P.cylinder.bore - .1875, 'front tube sheet to back tube sheet': P.boiler.tube_len, 'tube over the beads': P.boiler.tube_len + .4}
            fit = [f'{k} is {C[k]}, should be {v}' for k, v in want.items() if abs(C[k] - v) > .02] + [k + f' {C[k]}' for k in ('gap between driver flanges', 'drivers to boiler and firebox plate', 'piston to front head at dead centre', 'piston to back head at dead centre') if C[k] <= .1] + ([f"piston cuts {C['piston inside metal, cu in']} cu in"] if C['piston inside metal, cu in'] > .02 else [])
        out[c] = dict(change=CASES[c], bodies=sum(r['bodies'] for r in R), invalid=inv, empty=emp, errors=err, measured_in=C, does_not_fit=fit); bad += bool(inv or emp or err or (fit and c != 'drivers_84'))
        print(f"{c:12s} {out[c]['bodies']:4d} bodies, {len(inv)} invalid {inv[:4]}, {len(emp)} empty, {len(err)} errors {err[:1]}, {'fits' if not fit else 'DOES NOT FIT ' + '; '.join(fit)}  {C}", flush=True)
    json.dump(out, open(HERE + '/variants.json', 'w'), indent=1); print(f'{time.time() - t:.0f} s'); return bad
if __name__ == '__main__': sys.exit(1 if main() else 0)
