"""My verdict on each reason of sample_reasons_dbda333.json, and the count.  python3 validation/truth/verdict_reasons.py [-l]
source: a cited page, opened, carries it | part: carries some of it | ours: the sentence itself says it is our reasoning | none: nothing behind it, plausible, sentence does not say so
order: only agrees with our own order file | false"""
import json, math, os, sys
D = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/sample_reasons_dbda333.json'))
N = dict(source=[2,6,10,14,15,18,20,24,28,31,36,38,41,42,43,46,49,50,53,54,55,57,59], ours=[9,11,16,21,27,30,56], part=[4,5,13,58], false=[23,52],
         none=[0,1,3,7,8,12,17,19,22,25,26,29,32,33,34,35,37,39,40,44,45,47,48,51])
S = dict(source=[1,16,30], ours=[3,14,21,31,32], order=[0,4,9,10,15,18,19,20,22,25,26,28,35,37,38], none=[2,5,6,7,8,11,12,13,17,23,27,29,33,34,36,39], false=[24])
def w(k, n, z=1.96): p = k/n; d = 1+z*z/n; c = (p+z*z/2/n)/d; h = z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return f'{k} of {n}, {100*p:.0f} % ({max(0,100*(c-h)):.0f} to {100*(c+h):.0f})'
for name, V, L in (('notes', N, D['notes']), ('steps', S, D['steps'])):
    assert sorted(i for v in V.values() for i in v) == list(range(len(L)))
    for k, v in V.items():
        print(name, k, w(len(v), len(L)))
        if '-l' in sys.argv:
            for i in v: print('    ', i, L[i]['file'], '|', L[i]['title'], '|', L[i].get('field', 'why'), '|', L[i].get('text') or L[i]['why'])
