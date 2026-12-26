#!/usr/bin/env python
"""One command from a clean clone to the whole engine:

    python make.py                 build all sixteen subsystems until each fits its neighbours (3 passes or more), count them, write parts-dense.csv, say what changed
    python make.py tender rods     build only these; the rest is taken as it stands in dense/out
    python make.py --count         build nothing, only count and list what is in dense/out
    (the scripts write shapes as drawn to dense/raw; the fit-up, dense/fitup.py, drills them by dense/joints.json into dense/out, always all of them)
    python make.py --step          also write the STEP files (cad/dense/)
    python make.py --water         also measure the water in the boiler anew (cad/dense/water.py: many minutes on many processors); without it the kept measurement is taken, and called old if it is
    python make.py --jobs 4        this many scripts at a time (two if you say nothing; each wants up to 1.5 GB)

You need Python 3.10 or newer with `pip install numpy scipy manifold3d numba` (made with numpy 2.5, scipy 1.18, manifold3d 4.0, numba 0.68). Nothing is fetched from the network. A size is changed in dense/layout.py or machine.json; which sizes carry through is written in cad/dense/README.md."""
import os, sys, csv, json, time, signal, subprocess, collections, contextlib, faulthandler
ROOT = os.path.dirname(os.path.abspath(__file__)); DENSE = ROOT + '/dense'; sys.path.insert(0, DENSE); LIST = ROOT + '/parts-dense.csv'
# pounds in a cubic inch. Paint and polish are names of a finish: the metal under them is steel. Cast = cast steel. Coal = solid lumps, soot = coal dust lying loose. The metals as in parts.csv; the rest are ordinary handbook figures (assumed)
RHO = dict(paint_green=.2836, paint_black=.2836, smokebox=.2836, cast=.2836, forged=.2836, turned=.2836, ground=.2836, steel=.2836, rail_dirty=.2836, tube=.2836, brass=.306, bronze=.32, copper=.323, lagging=.0100, brick=.070, firebrick=.075, fire=.020, coal=.047, rubber=.043, hose=.043, wood=.025, glass=.090, gauge_face=.2836, leather=.035, gold=.0600, red=.2836, white=.0600, soot=.029, lime=.0600)
STEAM_RHO = 54.05    # water at 205 lb gauge, 390 F: steam tables, .0185 cu ft a pound
AFTER = {'boiler': ('firebox',)}      # the boiler's covering leaves room for the firebox's stay caps and reads them from the finished firebox
LIMIT = dict(script=1800, fit=1800, count=600, water=5400)      # seconds; on two processors the longest script takes about 3 minutes, the fit-up about 4, the count 10 s
@contextlib.contextmanager
def stage(name, most):
    "a stage that takes longer than this ends the program and says which it was and on what line it stood; a second process watches, so that it works inside a long calculation too"
    faulthandler.register(signal.SIGTERM, chain=True); sys.stdout.flush(); me = os.getpid(); w = os.fork()
    if not w:
        t = time.time()
        while time.time() - t < most:
            time.sleep(.5)
            if os.getppid() != me: os._exit(0)
        os.write(1, f'\n  STOPPED: {name} took longer than {most} s\n'.encode()); os.kill(me, signal.SIGTERM); os._exit(0)
    try: yield
    finally: os.kill(w, signal.SIGKILL); os.waitpid(w, 0); faulthandler.unregister(signal.SIGTERM)
def run_(name, cmd, most, **k):
    "a program of its own with a time limit; it and all it started are ended together"
    p = subprocess.Popen(cmd, start_new_session=True, **k)
    try: return p.wait(most)
    except subprocess.TimeoutExpired: os.killpg(p.pid, signal.SIGKILL); p.wait(); print(f'\n  STOPPED: {name} took longer than {most} s', flush=True); return 1
    except BaseException: os.killpg(p.pid, signal.SIGKILL); raise
def build(subs, jobs, args={}, early=False):
    env = dict(os.environ, SLOT_HELD='1', NO_FITUP='1', PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1'); os.makedirs(DENSE + '/raw', exist_ok=True); todo = list(subs); run = {}; bad = []; t0 = time.time()
    while todo or run:
        while todo and len(run) < jobs:
            s = next((q for q in todo if not any(a in todo or a in run for a in AFTER.get(q, ()))), None)
            if s is None: break
            todo.remove(s)
            if not os.path.exists(f'{DENSE}/{s}.py'): print(f'  {s}: no script yet'); continue
            log = open(f'{DENSE}/raw/{s}.log', 'w'); open(f'{DENSE}/raw/{s}.reads', 'w').close(); run[s] = (subprocess.Popen([sys.executable, s + '.py', *args.get(s, ())], cwd=DENSE, env=dict(env, MAKE_READS=f'{DENSE}/raw/{s}.reads'), stdout=log, stderr=subprocess.STDOUT), log, time.time())
        for s, (p, log, t) in list(run.items()):
            if p.poll() is None:
                if time.time() - t < LIMIT['script']: continue
                p.kill(); p.wait(); print(f"  STOPPED: {s}.py took longer than {LIMIT['script']} s", flush=True)
            log.close(); del run[s]; txt = open(log.name).read().strip().split('\n')
            if p.returncode and early: bad.append(s); print(f'  {s}: waits for a section that is not built yet', flush=True)
            elif p.returncode: bad.append(s); print(f'  {s}: FAILED after {time.time() - t:.0f} s\n      ' + '\n      '.join(txt[-6:]), flush=True)
            else: print(f"  {next((l for l in txt[::-1] if l.startswith(s + ':')), s + ': done')}  ({time.time() - t:.0f} s)", flush=True)
        time.sleep(.2)
    print(f'  built in {time.time() - t0:.0f} s' + (f"; failed: {', '.join(bad)}" if bad else '')); return bad
def shape(s):
    "the solids of one section as arrays, to see whether a new build changed them"
    import numpy as np; f = f'{DENSE}/raw/{s}.npz'
    if not os.path.exists(f): return None
    with np.load(f) as z: return str(z['meta']), [z[k] for k in sorted(z.files) if k != 'meta']
def same(a, b):
    import numpy as np; return a is not None and b is not None and a[0] == b[0] and len(a[1]) == len(b[1]) and all(x.shape == y.shape and np.allclose(x, y, rtol=0, atol=1e-3) for x, y in zip(a[1], b[1]))
def moved(a, b):
    "names of the kinds that differ between two builds of a section, for the line that says why another pass is needed"
    import numpy as np
    if a is None: return 'all of it'
    def kinds(x): m = json.loads(x[0]); n = len(m); k = sorted([f'{c}{i}' for c in 'FTV' for i in range(n)]); d = dict(zip(k, x[1])) if len(k) == len(x[1]) else {}; return [(q['name'], [d.get(f'{c}{i}') for c in 'VFT']) for i, q in enumerate(m)]
    A, B = kinds(a), kinds(b)
    if [x[0] for x in A] != [x[0] for x in B]: return 'other pieces: ' + ', '.join(sorted({x[0] for x in A} ^ {x[0] for x in B})[:6])
    return ', '.join(sorted({x[0] for x, y in zip(A, B) if any(p is None or q is None or p.shape != q.shape or not np.allclose(p, q, rtol=0, atol=1e-3) for p, q in zip(x[1], y[1]))})[:8])
def settle(subs, jobs, most=8):
    """Sections fit themselves to their neighbours' solids (a hole where a neighbour's bolt goes through), so one pass is not enough in an empty folder. All are built; then all once more, now that every neighbour
    is there; after that only those that read a section which changed, until nothing changes by more than .001 in. If it does not come to rest, or a script still fails, that is an error."""
    os.makedirs(DENSE + '/raw', exist_ok=True)
    if any(not os.path.exists(f'{DENSE}/raw/{s}.npz') for s in subs): print('  first pass, each section by itself', flush=True); build(subs, jobs, early=True)
    todo = list(subs); drill = {'frame': ('drill',)}      # the frame measures its neighbours' bolts first
    for k in range(1, most + 1):
        old = {s: shape(s) for s in todo}; print(f"  pass {k + 1}, sections against their neighbours: {' '.join(todo)}", flush=True); bad = build(todo, jobs, args=drill); cur = {s: shape(s) for s in todo}; new = [s for s in todo if not same(old[s], cur[s])]
        if k > 1:
            for s in new: print(f'    {s} changed: {moved(old[s], cur[s])}', flush=True)
        del old, cur
        reads = {s: set(open(f'{DENSE}/raw/{s}.reads').read().split()) for s in subs}; todo = [s for s in subs if s in bad or any(n != s and (n in reads[s] or '*' in reads[s]) for n in new)]
        print('  changed: ' + (' '.join(new) or 'nothing'), flush=True)
        if not todo: return []
    print(f"  NOT AT REST after {most} passes: {' '.join(todo)}"); return bad or todo
def fit():
    "drill and fit every joint of dense/joints.json: dense/raw to dense/out"
    env = dict(os.environ, SLOT_HELD='1', PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1'); print('  fit-up', flush=True); return ['fitup'] if run_('the fit-up (dense/fitup.py)', [sys.executable, 'fitup.py'], LIMIT['fit'], cwd=DENSE, env=env) else []
def measure():
    "one row for each name, material and source of size in each subsystem; and the same for what is finish or load and no part (dense/finish.json)"
    import numpy as np, kit, layout, finish; N = collections.OrderedDict(); R = collections.OrderedDict(); order = {s: i for i, s in enumerate(layout.SUBS)}
    for p in sorted(kit.load_all(), key=lambda p: order.get(p['sub'], 99)):
        V, F, T = p['V'].astype(float), p['F'], p['T'].astype(float); a = V[F]; d6 = np.einsum('ij,ij->i', a[:, 0], np.cross(a[:, 1], a[:, 2])) / 6; v = abs(d6.sum()); mid = (a.sum(1) / 4 * d6[:, None]).sum(0) / (d6.sum() or 1); k = np.abs(np.linalg.det(T[:, :3, :3])); s = np.sort((V.max(0) - V.min(0)) * np.cbrt(k.max()))[::-1]
        r = (R if finish.part(p['sub'] + '/' + p['name']) else N).setdefault((p['sub'], p['name'], p['mat'], p['tag']), dict(n=0, shapes=0, size=s, vol=0., tri=0, vx=0.)); r['n'] += len(T); r['shapes'] += 1; r['vol'] += float(v * k.sum()); r['vx'] += float((v * k * (T[:, 0, :3] @ mid + T[:, 0, 3])).sum()); r['tri'] += len(F) * len(T)
        if s.prod() > r['size'].prod(): r['size'] = s
    return R, N
COLS = ['subsystem', 'name', 'count', 'shapes', 'material', 'length_in', 'width_in', 'height_in', 'volume_each_in3', 'density_lb_in3', 'weight_each_lb', 'volume_total_in3', 'weight_total_lb', 'size_is']
def loads(N): import finish; return {k: r for k, r in N.items() if finish.load(k[0] + '/' + k[1])}
def boiler_water(R):
    "the kept measurement of cad/dense/water.py, or None. A count never starts the long measurement by itself, also not on the farm"
    if not {'boiler', 'firebox', 'backhead'} <= {k[0] for k in R}: return None
    sys.path.insert(0, ROOT + '/cad/dense'); import water as wt; far = os.environ.pop('FARM_CPUS', None); wet = wt.water()
    if far: os.environ['FARM_CPUS'] = far
    return wet
DRY = 'water in the boiler: NO MEASUREMENT KEPT, or it leaks, so the engine is listed dry; python make.py --count --water measures it (cad/dense/water.py)'
def write(R, N, wet):
    with open(LIST, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(COLS)
        for (sub, name, mat, tag), r in R.items(): d = RHO[mat]; w.writerow([sub, name, r['n'], r['shapes'], mat, *('%.2f' % v for v in r['size']), '%.4g' % (r['vol'] / r['n']), d, '%.4g' % (r['vol'] / r['n'] * d), '%.5g' % r['vol'], '%.5g' % (r['vol'] * d), tag])
        w.writerow(['load', 'water in the boiler' + (', measured on OLDER solids' if wet.get('old') else ''), 1, 1, '', '', '', '', '', '%.4g' % (STEAM_RHO / 1728), '', '%.5g' % wet['volume'], '%.5g' % (wet['volume'] / 1728 * STEAM_RHO), ''] if wet else ['load', DRY, 0, 0] + [''] * 10)
        for word, what, L in (('load', 'coal, ash, clinker, water, sand, oil', loads(N)), ('finish', 'paint, lettering, marks, bright faces, films, flames', {k: r for k, r in N.items() if k not in loads(N)})):
            if L: w.writerow([word, what + ': no parts, see dense/finish.json', sum(r['n'] for r in L.values()), len(L), '', '', '', '', '', '', '', '%.5g' % sum(r['vol'] for r in L.values()), '%.5g' % sum(r['vol'] * RHO[k[2]] for k, r in L.items()), ''])
def before():
    if not os.path.exists(LIST): return {}
    o = {}
    for r in csv.DictReader(open(LIST)):
        if r['subsystem'] in ('finish', 'load'): continue
        k = (r['subsystem'], r['name'], r['material']); a = o.get(k, (0, 0.)); o[k] = (a[0] + int(r['count']), a[1] + float(r['weight_total_lb']))
    return o
def report(R, old, N, wet):
    import layout; J = json.load(open(ROOT + '/machine.json')); W = collections.OrderedDict((s, [0, set(), 0., collections.Counter(), 0]) for s in layout.SUBS); load = collections.Counter()
    for (sub, name, mat, tag), r in R.items(): q = W[sub]; q[0] += r['n']; q[1].add(name); w = r['vol'] * RHO[mat]; q[2] += w; q[3][tag] += r['n']; q[4] += r['tri']
    car = loads(N); N = {k: r for k, r in N.items() if k not in car}
    for k, r in car.items(): w = r['vol'] * RHO[k[2]]; W[k[0]][2] += w; load[k[0]] += w
    print('\n  subsystem        pieces  kinds     pounds   of it load'); 
    for s, q in W.items(): print(f'  {s:14s} {q[0]:8,} {len(q[1]):6,} {q[2]:10,.0f}' + (f'{load[s]:12,.0f}' if load[s] else '') + ('' if q[0] else '   not built'))
    n, k, w = sum(q[0] for q in W.values()), sum(len(q[1]) for q in W.values()), sum(q[2] for q in W.values()); fw = {t: sum(r['vol'] * RHO[k[2]] for k, r in N.items() if (k[0] in ('tender', 'tendertrucks')) == t) for t in (False, True)}; print(f'  {"all":14s} {n:8,} {k:6,} {w:10,.0f}{sum(load.values()):12,.0f}'); print(f"  not counted: {sum(r['n'] for r in N.values()):,} drawn bits of finish of {len(N)} kinds (paint, lettering, marks, bright faces, films) and {sum(r['n'] for r in car.values()):,} pieces of load of {len(car)} kinds (coal, ash, clinker, water, sand, oil): dense/finish.json. The {sum(fw.values()):,.0f} lb of finish are the skin of real pieces and are in the weights below"); tags = sum((q[3] for q in W.values()), collections.Counter()); print('  sizes: ' + ', '.join(f'{a} {b:,}' for a, b in tags.most_common()) + ' pieces')
    P = J['weights']; T = W['tender'][2] + W['tendertrucks'][2] + fw[True]; E = w + fw[False] - W['tender'][2] - W['tendertrucks'][2]; Lt = load['tender'] + load['tendertrucks']; water = J['tender']['water_gal'] * 8.33
    if wet:
        ww = wet['volume'] / 1728 * STEAM_RHO; work = E + ww; cx = (sum(r['vx'] * RHO[k[2]] for k, r in [*R.items(), *N.items(), *car.items()] if k[0] not in ('tender', 'tendertrucks')) + ww * wet['x']) / work; A = layout.AXLES; xt = (A['truck1'][0] + A['truck2'][0]) / 2; xd = sum(A[f'drv{i}'][0] for i in (1, 2, 3)) / 3; xr = A['trl'][0]; dr = P['on_drivers']; lead = (work * cx - dr * xd - (work - dr) * xr) / (xt - xr); row = lambda a, b, c='': print(f'  {a:52s}{b:>10s}   {c}')
        print('\n  WEIGHT, pounds: added up from the solids, set beside the road\'s printed figures. Nothing is tuned to meet them'); row('engine, all pieces with the fire on the grate', f'{E:,.0f}')
        row('water in the boiler', f'{ww:,.0f}', f"{wet['volume'] / 1728:,.0f} cu ft up to z={wet['level']:.0f}, the level in its own water glass; {STEAM_RHO} lb a cu ft at 205 lb steam"); row('engine in working order', f'{work:,.0f}', f"printed {P['engine_working']:,}: {work - P['engine_working']:+,.0f}, {100 * (work / P['engine_working'] - 1):+.1f} %. Crew and tools are not in it")
        row('its centre of gravity, ahead of the main drivers', f'{cx:.1f} in', f"with the printed {dr:,} on the drivers this puts {lead:,.0f} on the engine truck and {work - dr - lead:,.0f} on the trailing truck")
    else: print(f"\n  engine, dry            {E:10,.0f} lb.  Printed in working order {P['engine_working']:,}. {DRY[0].upper() + DRY[1:]}")
    full = T - Lt + J['tender']['coal_tons'] * 2000 + water; row2 = lambda a, b, c='': print(f'  {a:52s}{b:>10s}   {c}'); d = lambda v, p: f'printed {p:,}: {v - p:+,.0f}, {100 * (v / p - 1):+.1f} %'
    row2('tender with its coal, dry', f'{T:,.0f}', f"coal {Lt:,.0f}: the load is as low as in the 1914 photograph; a full one is printed as {J['tender']['coal_tons'] * 2000:,.0f}"); row2(f"tender with that coal and {J['tender']['water_gal']:,} gallons", f'{T + water:,.0f}', d(T + water, P['tender_loaded'])); row2('tender with the printed coal and water', f'{full:,.0f}', d(full, P['tender_loaded']))
    print("  Probable reasons, none of them proved: the engine is light because crew, tools and stores are not in it, because most small sizes are assumed, and because castings scaled from small prints\n  may be thinner than the road made them. How the trucks share their load comes from our centre of gravity and the printed weight on drivers together; the road's table of 1914 prints no truck loads to test it by.")
    new = {}
    for (sub, name, mat, tag), r in R.items(): a = new.get((sub, name, mat), (0, 0.)); new[(sub, name, mat)] = (a[0] + r['n'], a[1] + r['vol'] * RHO[mat])
    add, gone = [x for x in new if x not in old], [x for x in old if x not in new]; ch = [x for x in new if x in old and (new[x][0] != old[x][0] or abs(new[x][1] - old[x][1]) > max(.002 * old[x][1], .01))]
    if not old: print('\n  no earlier list to compare with'); return
    print(f'\n  against the last list: {len(add)} kinds new, {len(gone)} gone, {len(ch)} changed'); by = collections.defaultdict(list)
    for x in add: by[x[0]].append((new[x][1], f'+ {x[1]} ({x[2]}) x{new[x][0]}'))
    for x in gone: by[x[0]].append((old[x][1], f'- {x[1]} ({x[2]}) x{old[x][0]}'))
    for x in ch: by[x[0]].append((abs(new[x][1] - old[x][1]), f'~ {x[1]}: {old[x][0]} to {new[x][0]} pieces, {old[x][1]:,.1f} to {new[x][1]:,.1f} lb'))
    for s, L in by.items(): L.sort(reverse=True); print(f'  {s}: ' + '; '.join(t for _, t in L[:6]) + (f'; and {len(L) - 6} more' if len(L) > 6 else ''))
if __name__ == '__main__':
    if '-h' in sys.argv or '--help' in sys.argv: print(__doc__); sys.exit(0)
    odd = [v for v in sys.argv[1:] if v.startswith('-') and v not in ('--count', '--step', '--water', '--jobs')]
    if odd: sys.exit(f"unknown: {' '.join(odd)}. Nothing was built. python make.py --help says what there is")
    a = sys.argv[1:]; jobs = int(a[a.index('--jobs') + 1]) if '--jobs' in a else 2; subs = [v for i, v in enumerate(a) if not v.startswith('--') and (i == 0 or a[i - 1] != '--jobs')]
    import importlib.util; miss = [m for m in ('numpy', 'scipy', 'manifold3d', 'numba') if not importlib.util.find_spec(m)]
    if miss: sys.exit(f"Python packages missing: {' '.join(miss)}. Do: pip install {' '.join(miss)}")
    import layout; wrong = [s for s in subs if s not in layout.SUBS]
    if wrong: sys.exit(f"no such subsystem: {', '.join(wrong)}. There are: {' '.join(layout.SUBS)}")
    bad = [] if '--count' in a else (build(subs, jobs) if subs else settle(layout.SUBS, jobs)) + fit(); old = before()
    if '--water' in a and run_('the water in the boiler (cad/dense/water.py)', [sys.executable, ROOT + '/cad/dense/water.py'], LIMIT['water']): bad.append('water')
    with stage('counting the parts', LIMIT['count']): R, N = measure(); wet = boiler_water(R); write(R, N, wet)
    with stage('the weights and the parts list', LIMIT['count']): report(R, old, N, wet)
    print(f'\n  parts list: {os.path.relpath(LIST)}')
    if '--step' in a: sys.path.insert(0, ROOT + '/cad/dense'); import step; step.write()
    sys.exit(1 if bad else 0)
