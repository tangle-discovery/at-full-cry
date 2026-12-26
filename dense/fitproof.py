#!/usr/bin/env python
"""Proof of the fit-up on a machine with many processors (the farm). Run in a COPY of the project (it empties dense/raw and dense/out): python dense/fitproof.py 4 32 96
Builds the whole engine from nothing (make.py), then runs fitup.py and strict.py from an empty cache with each number of processes and compares every result byte for byte; once more with the cache; then the planted test, the film test and
the comparison of dense/out with dense/raw (addresses, places, materials, closed solids, volumes, triangles). Prints seconds and the peak memory of all processes together (Pss). Exit 1 if any of it fails; undeclared pairs are counted, not a failure here."""
import os, sys, re, time, glob, json, shutil, hashlib, subprocess, collections, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT, RAW = HERE + '/out', HERE + '/raw'; FIT = os.path.expanduser('~/render/fit'); bad = []
def kids(r):
    k = collections.defaultdict(list); o = [r]
    for f in glob.glob('/proc/[0-9]*/stat'):
        try: k[int(open(f).read().rsplit(')', 1)[1].split()[1])].append(int(f.split('/')[2]))
        except (OSError, IndexError): pass
    for q in o: o += k[q]
    return o
def run(what, cmd, ok=(0,), cwd=HERE, **env):
    t = time.time(); log = open(HERE + '/proof.log', 'w+'); p = subprocess.Popen([sys.executable] + cmd, cwd=cwd, env=dict(os.environ, **env), stdout=log, stderr=subprocess.STDOUT); top = 0
    while p.poll() is None:
        m = 0
        for q in kids(p.pid):
            try: m += int(re.search(r'^Pss:\s+(\d+)', open(f'/proc/{q}/smaps_rollup').read(), re.M)[1])
            except (OSError, TypeError): pass
        top = max(top, m); time.sleep(.5)
    log.seek(0); x = log.read().strip().split('\n'); print(f'==== {what}: exit {p.returncode}, {time.time() - t:.0f} s, {top / 1e6:.1f} GB', flush=True)
    if p.returncode not in ok: bad.append(what)
    return x
def sums(): return {os.path.basename(f): hashlib.sha256(open(f, 'rb').read()).hexdigest() for f in sorted(glob.glob(OUT + '/*.npz') + [OUT + '/joined.json', FIT + '/strict.json'])}
def compare():
    import kit, pick; A = pick.Pieces(folder=RAW); B = pick.Pieces(folder=OUT); op = []
    for p in B.P:
        F = p['F'].astype(np.int64); e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); n = len(p['V']); k = e[:, 0] * n + e[:, 1]
        if len(np.unique(k)) != len(k) or not np.array_equal(np.sort(k), np.sort(e[:, 1] * n + e[:, 0])): op.append(p['sub'] + '/' + p['name'])
    def st(S):
        v = collections.Counter()
        for p in S.P: x = p['V'].astype(float)[p['F']]; v[p['sub'], p['name']] += abs(np.einsum('ij,ij->i', x[:, 0], np.cross(x[:, 1], x[:, 2])).sum() / 6) * len(p['T'])
        return v, sum(len(p['F']) for p in S.P)
    same = sorted(A.id) == sorted(B.id) and len(set(A.id)) == len(A.id); print(f'{len(A.id)} pieces drawn, {len(B.id)} fitted; same addresses, each once: {same}'); (va, ta), (vb, tb) = st(A), st(B); up = [k for k in vb if vb[k] > va[k] + 1e-3 * max(1, va[k])]
    move = max(abs(A.T[i] - B.T[B.ix[q]]).max() for i, q in enumerate(A.id)) if same else 9.; kept = same and all((A.node[i], A.mat[i], A.sub[i], A.name[i]) == (B.node[B.ix[q]], B.mat[B.ix[q]], B.sub[B.ix[q]], B.name[B.ix[q]]) for i, q in enumerate(A.id)); print(f'greatest move of a place {move}; node and material kept: {kept}; {len(B.P)} stored solids, not closed: {len(op)} {op[:5]}; volume {sum(va.values()):.0f} to {sum(vb.values()):.0f} cu in, grown: {up[:5]}; triangles stored {ta} to {tb}')
    gone = json.load(open(OUT + '/joined.json')); print(f"joints say {len(gone['joints'])}, refused {len(gone['refused'])}")
    if not same or move > 0 or not kept or op or up: bad.append('comparison of out with raw')
if __name__ == '__main__':
    if not os.path.exists(HERE + '/PROOF_COPY'): sys.exit('this empties dense/raw and dense/out: make a copy and put a file dense/PROOF_COPY in it')
    N = [int(q) for q in sys.argv[1:]] or [4, 32]; [shutil.rmtree(d, ignore_errors=True) for d in (RAW, OUT)]; os.makedirs(FIT, exist_ok=True); first = None
    x = run(f'make.py from nothing, FIT_JOBS={max(N)}', ['make.py', '--jobs', '16'], cwd=os.path.dirname(HERE), FIT_JOBS=str(max(N))); print('\n'.join(q[:260] for q in x[-45:]))
    for n in N:
        shutil.rmtree(OUT, ignore_errors=True); [os.path.exists(f) and os.remove(f) for f in (RAW + '/.fit.pkl', FIT + '/strict.pkl')]
        a = run(f'fitup, {n} processes, no cache', ['fitup.py'], FIT_JOBS=str(n)); b = run(f'strict, {n} processes, no cache', ['strict.py'], ok=(0, 1), FIT_JOBS=str(n)); s = sums()
        if first is None: first = s; print('\n'.join(q[:400] for q in a + b))
        d = [k for k in set(s) | set(first) if s.get(k) != first.get(k)]; print(f'     {len(s)} files, different from the first run: {d}', flush=True)
        if d: bad.append(f'{n} processes give another result')
    run('fitup with its cache', ['fitup.py'], FIT_JOBS=str(max(N))); d = [k for k, v in sums().items() if v != first[k]]; print('     different from the first run:', d)
    if d: bad.append('the cache changes the result')
    print('\n'.join(run('planted test', ['fitup.py', 'test'])[-7:])); print('\n'.join(q[:170] for q in run('films', ['fitup.py', 'films'], ok=(0, 1), FIT_JOBS=str(max(N)))[:70])); compare(); print('FAILED: ' + '; '.join(bad) if bad else 'PASS'); sys.exit(1 if bad else 0)
