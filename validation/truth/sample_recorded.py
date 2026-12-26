"""Draws 15 'recorded' and 15 'borrowed' steps, at random with a fixed seed, from dense/order/*.json of a NAMED COMMIT (never the working copy).
   python3 validation/truth/sample_recorded.py COMMIT [SEED] > sample_recorded_COMMIT.json"""
import json, random, subprocess, sys, collections
commit = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1737
git = lambda *a: subprocess.check_output(['git', *a], text=True)
steps = []
for f in sorted(git('ls-tree', '--name-only', commit, 'dense/order/').split()):
    if not f.endswith('.json'): continue
    d = json.loads(git('show', f'{commit}:{f}')); L = d if isinstance(d, list) else d.get('steps', [])
    for i, s in enumerate(L):
        if isinstance(s, dict): steps.append(dict(file=f, index=i, **s))
def words(v):                                   # the mark can stand at the top of a step or inside one of its fields
    if isinstance(v, dict):
        for k, x in v.items(): yield from ((k + '.' + a if a else k, b) for a, b in words(x))
    elif isinstance(v, str): yield '', v
where = collections.Counter((k, b) for s in steps for k, b in words(s) if b in ('recorded', 'borrowed', 'assumed'))
print('steps', len(steps), dict(('%s=%s' % k, n) for k, n in where.items()), file=sys.stderr)
out = {}
for kind in ('recorded', 'borrowed'):
    pool = sorted((s for s in steps if any(b == kind for _, b in words(s))), key=lambda s: (s['file'], s['id']))
    print(kind, len(pool), file=sys.stderr)
    out[kind] = random.Random(f'{seed}-{kind}').sample(pool, 15)
json.dump(dict(commit=git('rev-parse', commit).strip(), seed=seed, **out), sys.stdout, indent=1, ensure_ascii=False)
