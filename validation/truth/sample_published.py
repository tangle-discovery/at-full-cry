"""Draws 40 of the notes whose basis is 'published', at random with a fixed seed, from dense/notes/*.json of a NAMED COMMIT.
   python3 validation/truth/sample_published.py COMMIT [SEED] > sample_published_COMMIT.json"""
import json, random, subprocess, sys, collections
commit = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1737
git = lambda *a: subprocess.check_output(['git', *a], text=True)
N = []
for f in sorted(git('ls-tree', '--name-only', commit, 'dense/notes/').split()):
    if not f.endswith('.json'): continue
    d = json.loads(git('show', f'{commit}:{f}')); L = d if isinstance(d, list) else d.get('notes', d)
    if isinstance(L, dict): L = [dict(key=k, **v) if isinstance(v, dict) else dict(key=k, value=v) for k, v in L.items()]
    N += [dict(file=f, index=i, **n) for i, n in enumerate(L)]
def flat(v): return v if isinstance(v, str) else ' '.join(map(flat, v.values())) if isinstance(v, dict) else ' '.join(map(flat, v)) if isinstance(v, list) else str(v)
pool = [n for n in N if n.get('basis') == 'published']
print('notes', len(N), collections.Counter(flat(n.get('basis')) for n in N).most_common(8), 'keys', collections.Counter(k for n in N for k in n).most_common(30), file=sys.stderr)
print('published', len(pool), dict(collections.Counter(n['file'].split('/')[-1][:-5] for n in pool)), file=sys.stderr)
json.dump(dict(commit=git('rev-parse', commit).strip(), seed=seed, pool=len(pool), notes=random.Random(f'{seed}-published').sample(pool, 40)), sys.stdout, indent=1, ensure_ascii=False)
