"""60 reason fields (does, why, fails, learned) of dense/notes and 40 `why` of dense/order, at random with a fixed seed, from a NAMED COMMIT.
   python3 validation/truth/sample_reasons.py COMMIT [SEED] > sample_reasons_COMMIT.json"""
import json, random, subprocess, sys
commit = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1737
git = lambda *a: subprocess.check_output(['git', *a], text=True, stderr=subprocess.DEVNULL)
def ls(d): return [f for f in sorted(git('ls-tree', '--name-only', commit, d+'/').split()) if f.endswith('.json')]
N, S = [], []
for f in ls('dense/notes'):
    try: m = json.loads(git('show', f'{commit}:' + f.replace('notes/', 'notes/said/')))
    except subprocess.CalledProcessError: m = {}
    L = json.loads(git('show', f'{commit}:{f}'))
    if not isinstance(L, list): print('no list of notes, left out:', f, file=sys.stderr); continue
    for e in L:
        for x in ('does', 'why', 'fails', 'learned'):
            if e.get(x): N.append(dict(file=f, title=e['title'], field=x, text=e[x], basis=e.get('basis'), src=e.get('src'), url=e.get('url'), mark=m.get(e['title'], {}).get(x)))
for f in ls('dense/order'):
    d = json.loads(git('show', f'{commit}:{f}')); L = d if isinstance(d, list) else d.get('steps', [])
    for i, s in enumerate(L):
        if isinstance(s, dict) and s.get('why'): S.append(dict(file=f, index=i, **s))
N.sort(key=lambda s: (s['file'], s['title'], s['field'])); S.sort(key=lambda s: (s['file'], s['id'])); print(len(N), 'reason fields,', len(S), 'steps with a why', file=sys.stderr)
json.dump(dict(commit=git('rev-parse', commit).strip(), seed=seed, notes=random.Random(f'{seed}-n').sample(N, 60), steps=random.Random(f'{seed}-s').sample(S, 40)), sys.stdout, indent=1, ensure_ascii=False)
