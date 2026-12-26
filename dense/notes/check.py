"""Check dense/notes/*.json against the solids they speak for.   . ~/shop/env.sh; python dense/notes/check.py [subsystem ...] [-u]
Errors: file does not load, a name that is not in dense/out/<subsystem>.npz, a name in two notes, an unknown field, a note over 130 words (it was 90 before every note had to say how it is made and fails), a bad basis, a source without title, page or link.
-u lists the names that have no note yet, most pieces first."""
import json,os,re,sys,glob
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'..','out')
SAY=('surprise','does','why','made','fails','learned'); ALL=('names','title','basis','src','size_from')+SAY; BASIS=('published','measured','computed','assumed')
# how the finished part is tried: one or two sentences for every note, kept by section and title in inspection.json, shown after "made"
INSP=os.path.join(H,'inspection.json'); TRY=json.load(open(INSP,encoding='utf-8')) if os.path.exists(INSP) else {}
def names(sub):   # name -> pieces
    z=np.load(os.path.join(OUT,sub+'.npz'),allow_pickle=False); m=json.loads(str(z['meta'])); m=m['parts'] if isinstance(m,dict) and 'parts' in m else m; c={}
    for p in m: c[p['name']]=c.get(p['name'],0)+p.get('n',1)
    return c
def check(f,show=False):
    sub=os.path.basename(f)[:-5]; bad=[]; seen={}
    try: N=json.load(open(f,encoding='utf-8'))
    except Exception as e: return [f'{sub}: does not load: {e}'],0
    if not os.path.exists(os.path.join(OUT,sub+'.npz')): return [f'{sub}: no dense/out/{sub}.npz'],0
    c=names(sub)
    for k,e in enumerate(N):
        w=f"{sub} #{k} {e.get('title','?')}"
        for x in e:
            if x not in ALL: bad.append(f'{w}: unknown field {x}')
        if not e.get('names') or not e.get('title'): bad.append(f'{w}: names and title are needed')
        for n in e.get('names',[]):
            if n not in c: bad.append(f'{w}: no such piece: {n}')
            if n in seen: bad.append(f'{w}: {n} already in {seen[n]}')
            seen[n]=e.get('title')
        t=' '.join(e.get(x,'') for x in SAY); q=len(t.split())
        if q>130: bad.append(f'{w}: {q} words')
        if not t.strip(): bad.append(f'{w}: says nothing')
        for x in SAY:
            if x in e and not e[x].strip(): bad.append(f'{w}: empty field {x}')
            if x in e and len(re.findall(r'[.!?](?:\s|$)',e[x]))>3: bad.append(f'{w}: {x} runs on')
        y=TRY.get(sub,{}).get(e.get('title'),'')
        if not y.strip(): bad.append(f'{w}: does not say how the finished part is tried (inspection.json)')
        elif len(y.split())>40: bad.append(f'{w}: inspection has {len(y.split())} words')
        if e.get('basis') not in BASIS: bad.append(f'{w}: basis {e.get("basis")}')
        if e.get('basis')=='published' and not e.get('src'): bad.append(f'{w}: published, but no source')
        for s in e.get('src',[]):
            if not (s.get('t') and s.get('p') and str(s.get('u','')).startswith('http')): bad.append(f'{w}: source incomplete {s}')
    for t in TRY.get(sub,{}):
        if t not in {e.get('title') for e in N}: bad.append(f'{sub}: inspection of a note that is not there: {t}')
    left=sorted(((v,k) for k,v in c.items() if k not in seen),reverse=True); a=sum(c.values())
    print(f"{sub:14s} {len(N):4d} notes   {len(c)-len(left):4d} of {len(c)} names   {100*(a-sum(v for v,_ in left))/a:5.1f} % of {a} pieces   {len(bad)} errors")
    if show and left: print('   without a note: '+', '.join(f'{k} ({v})' for v,k in left))
    return bad,len(N)
if __name__=='__main__':
    want=[a for a in sys.argv[1:] if not a.startswith('-')]; F=[f for f in sorted(glob.glob(H+'/*.json')) if f!=INSP and (not want or os.path.basename(f)[:-5] in want)]; B=[]; T=0
    for f in F: b,n=check(f,'-u' in sys.argv); B+=b; T+=n
    print('\n'.join(B)); print(f'{T} notes, {len(B)} errors'); sys.exit(bool(B))
