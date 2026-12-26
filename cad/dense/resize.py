"""Does the engine follow when a size is changed? Copies the scripts to a folder outside the repository, changes one number there, rebuilds the subsystems that read it, and lists what moved, what changed size
and what stayed. The repository itself is not touched.
    python cad/dense/resize.py            all trials
    python cad/dense/resize.py jaw deck   some of them
    python cad/dense/resize.py --again jaw   only compare what the last run left"""
import os, re, sys, json, shutil, subprocess, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(HERE + '/../..'); WORK = os.environ.get('RESIZE_DIR', os.path.expanduser('~/render/size'))
# name: (what it is, text in dense/layout.py, its replacement, subsystems that read it), or for machine.json ('table.key', new value)
TRIALS = dict(
    jaw=('width of the pedestal jaws, 17.5 to 18.5 in', r'^JAW=17\.5', 'JAW=18.5', ('drivers', 'frame')),
    deck=('height of the tender deck, 38 to 41 in', r'^TENDER_DECK=38\.', 'TENDER_DECK=41.', ('tender', 'tendertrucks')),
    dome=('steam dome, 4 in further back', r'X_DOME=-36\.', 'X_DOME=-40.', ('boiler',)),
    sandbox=('sand box, 5 in further forward', r'X_SANDBOX=46\.', 'X_SANDBOX=51.', ('boiler',)),
    pin=('tender drawbar pin, 2 in further back', r"tender=\(-317\.", 'tender=(-319.', ('frame', 'tendertrucks')),
    siderod=('depth of the side rods, a quarter inch more (machine.json)', 'rods_K4s.side_depth', .25, ('rods',)))
def load(folder, sub):
    Z = np.load(f'{folder}/out/{sub}.npz'); o = {}
    for i, m in enumerate(json.loads(str(Z['meta']))):
        V = Z[f'V{i}'].astype(float); T = Z[f'T{i}'].astype(float); c = np.stack(np.meshgrid(*zip(V.min(0), V.max(0))), -1).reshape(-1, 3); W = np.einsum('nij,kj->nki', T[:, :3, :3], c) + T[:, None, :3, 3]; a = V[Z[f'F{i}']]; v = abs(np.einsum('ij,ij->', a[:, 0], np.cross(a[:, 1], a[:, 2])) / 6) * np.abs(np.linalg.det(T[:, :3, :3])); o.setdefault(m['name'], []).append(np.concatenate([np.stack([W.min(1), W.max(1)], 1), np.repeat(v[:, None, None], 3, 2)], 1))      # box and, as a third row, the volume: a rod may grow between eyes that keep its box
    return {k: np.concatenate(v) for k, v in o.items()}
def compare(a, b):
    "names of pieces -> stayed, moved, changed size, changed in number"
    same, moved, sized, count = [], {}, [], []
    for n in a:
        if n not in b or len(a[n]) != len(b[n]): count.append(n); continue
        d = b[n][:, :2] - a[n][:, :2]; full = np.abs(b[n][:, 2, 0] - a[n][:, 2, 0]).max() > 2e-3 * a[n][:, 2, 0].max() + 1e-4
        if np.abs(d).max() < .003 and not full: same.append(n)
        elif np.abs(d[:, 0] - d[:, 1]).max() < .003 and not full: moved[n] = np.round(d[:, 0].mean(0), 2).tolist()
        else: sized.append(n)
    return same, moved, sized, count + [n for n in b if n not in a]
def run(name):
    what, find, put, subs = TRIALS[name]; D = f'{WORK}/{name}'; shutil.rmtree(D, ignore_errors=True); os.makedirs(D + '/dense/out')
    for f in os.listdir(ROOT + '/dense'):
        if f.endswith(('.py', '.json')) or f == 'old.npz': shutil.copy(f'{ROOT}/dense/{f}', D + '/dense')
    shutil.copy(ROOT + '/machine.json', D); shutil.copytree(ROOT + '/dense/fonts', D + '/dense/fonts'); env = dict(os.environ, SLOT_HELD='1', PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1'); print(f'{name}: {what}', flush=True)
    for turn in ('before', 'after'):
        if turn == 'after':
            if isinstance(put, float):
                J = json.load(open(D + '/machine.json')); a, b = find.split('.'); print(f'   {find}: {J[a][b]} to {J[a][b] + put}'); J[a][b] += put; json.dump(J, open(D + '/machine.json', 'w'))
            else:
                t = open(D + '/dense/layout.py').read(); new, k = re.subn(find, put, t, count=1, flags=re.M)
                if k != 1: print('   the number is not where it was in layout.py'); return
                open(D + '/dense/layout.py', 'w').write(new)
        for s in subs:
            t0 = time.time(); p = subprocess.run([sys.executable, s + '.py'] + (['fast'] if s == 'tender' else []), cwd=D + '/dense', env=env, capture_output=True, text=True); os.makedirs(f'{D}/{turn}/out', exist_ok=True)
            if p.returncode: print(f'   {s} does not build {turn} the change: ' + (p.stderr.strip().split('\n') or ['?'])[-1][:200]); return
            shutil.move(f'{D}/dense/out/{s}.npz', f'{D}/{turn}/out/{s}.npz'); print(f'   {s} {turn}: {time.time() - t0:.0f} s', flush=True)
    tell(name)
def tell(name):
    "compare the solids saved before and after"
    subs = TRIALS[name][3]; D = f'{WORK}/{name}'
    for s in subs:
        a, b = load(D + '/before', s), load(D + '/after', s); same, moved, sized, count = compare(a, b); print(f'   {s}: {len(same)} kinds stayed, {len(moved)} moved, {len(sized)} changed size, {len(count)} changed in number'); G = {}
        for n, d in moved.items(): G.setdefault(tuple(d), []).append(n)
        for d, n in sorted(G.items(), key=lambda q: -len(q[1]))[:4]: print(f"      moved {d}: {len(n)} kinds, e.g. {', '.join(n[:4])}")
        if sized: print('      new size: ' + ', '.join(sized[:14]))
        if count: print('      new number: ' + ', '.join(count[:10]))
if __name__ == '__main__':
    again = '--again' in sys.argv                                   # compare once more what an earlier run left, building nothing
    for n in [v for v in sys.argv[1:] if v != '--again'] or TRIALS: (print(f'{n}: {TRIALS[n][0]}'), tell(n)) if again else run(n)
