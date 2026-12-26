"""autoway.py OUT.json STEP[,STEP..]: for every body the prover blocks in these steps, look for a way out of up to three legs.
Prints per step and kind the way IN that was found, or what holds the piece. Uses prove.py's own sweep, so what it finds the prover will pass."""
import sys,os,json,collections,multiprocessing as mp,numpy as np,fnmatch
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[D,D+'/order',D+'/../page/tests']; os.chdir(D); import prove as P,pick
LEN=[.6,1.2,1.5,2,2.5,3,5,8,12,18,26,36]; AX=[np.array(a,float) for a in((0,0,-1),(0,0,1),(0,-1,0),(0,1,0),(-1,0,0),(1,0,0))]
def free(m,I,J,d,off,L): return not len(m.sweep(I,J,d,off,L,1,.08)[0]) and not len(m.sweep(I,J,d,off,L,1)[0])
def reach(m,I,J,d,off):
    o=[]
    for L in LEN:
        if not free(m,I,J,d,off,L): break
        o.append(L)
    return o
def who(m,I,J,d,off,L): return ', '.join(sorted(m.S.id[x] for x in m.sweep(I,J,d,off,L,5)[0])[:3])
def find(m,I,J,deep):
    side=np.sign(((m.lo[I].min(0)+m.hi[I].max(0))/2)[1]) or 1; ax=sorted(AX,key=lambda a:(a[1]*side!=1,a[2]!=-1,abs(a[0])))
    z=np.zeros(3); F=[]; first=P.ways(m,I)
    for d in first:
        r=reach(m,I,J,d,z)
        if r: F.append((d,r))
    for d,r in F:                                   # two legs
        for L in r:
            for a in ax:
                if abs(a@d)>.99: continue
                if free(m,I,J,a,d*L,-1.): return [[*(-a),60.],[*(-d),L]]
    if deep:
        for d,r in F:
            for L in r[-1:]+r[len(r)//2:len(r)//2+1]:
                for a in ax:
                    if abs(a@d)>.99: continue
                    r2=reach(m,I,J,a,d*L)
                    for L2 in r2[::-1][:4]:
                        for b in ax:
                            if abs(b@a)>.99: continue
                            if free(m,I,J,b,d*L+a*L2,-1.): return [[*(-b),60.],[*(-a),L2],[*(-d),L]]
    if F:                                           # nothing found: who stands there
        T=[]
        for d,r in F:
            T.append(f'{np.round(-d,2).tolist()} {r[-1]}, then '+who(m,I,J,d,z,-1.))
            T+=[f'  from there in along {(-a).astype(int).tolist()}: '+(who(m,I,J,a,d*r[-1],-1.) or 'free') for a in ax if abs(a@d)<.99] if len(F)<3 else []
        return 'moves only '+'; '.join(T)
    best=None
    for d in first:
        for L in(.1,.3,.6):
            h=m.sweep(I,J,d,z,L,6)[0]
            if len(h): break
        if best is None or len(h)<len(best[1]): best=(d,h,L)
    return 'held: '+str(np.round(-best[0],2).tolist())+f' within {best[2]} by '+', '.join(m.S.id[j] for j in best[1])
def job(k):
    m=P.G['m']; q=P.G['M'][k]; s=P.G['steps'][q['n']]; I=np.array(q['I'],np.int64); J=P.G['B'][q['bench']][:q['at']]; J=np.array(J,np.int64)
    r=P.one(k)
    if r['state']!='blocked': return k,r['state'],None,s.get('way')
    if s.get('way') is not None:
        r2=P.judge(m,I,J,None)
        if r2['ok']: return k,'straight',None,None
    return k,'blocked',find(m,I,J,True),None
if __name__=='__main__':
    out=os.path.abspath(sys.argv[1]); sel=[x for f in sys.argv[2].split(',') for x in ([q['id'] for q in json.load(open(f'{D}/order/{f}.json'))] if os.path.exists(f'{D}/order/{f}.json') else [f])]; S,m=P.load(P.prints_of(D)['solids']); O,err=P.jn.join(S,D+'/order')
    O['film']=P.films(m,O); f_=set(O['film']); M,B=P.moves(O,f_); L_=[(i,h,n) for n,q0 in enumerate(O['steps']) for q in q0['moves'] for i,h in zip(q.get('ix',[]),q.get('hosts') or [-1]*len(q.get('ix',[]))) if i in f_]; P.G['paint']=tuple(np.array([x[k] for x in L_],np.int64) for k in range(3)); bf,ring=P.made_here(m,O,lambda q: any(fnmatch.fnmatch(q['id'],p) for p in sel)); P.G.update(before=bf,ring=ring,plain=1)
    P.G.update(m=m,M=M,B={b:np.array(x,np.int64) for b,x in B.items()},steps=O['steps']); S.by=collections.Counter(S.kinds) if hasattr(S,'kinds') else {}
    K=[k for k,q in enumerate(M) if any(fnmatch.fnmatch(q['step'],p) for p in sel)]
    J=int(os.environ.get('FARM_CPUS') or 4); print(len(K),'moves',flush=True)
    with mp.get_context('fork').Pool(J) as p: R=p.map(job,K,chunksize=1)
    A=collections.OrderedDict()
    for k,st,w,dw in R:
        q=M[k]; i=q['I'][0]; nm='bench:'+q['name'][6:] if q['name'] else S.id[i]; w2=None if w is None else ([[round(float(x),4)+0. for x in l] for l in w] if not isinstance(w,str) else w)
        A.setdefault(q['step'],[]).append([nm,st,w2])
    json.dump(A,open(out,'w'),indent=0)
    for s,x in A.items():
        g=collections.OrderedDict()
        for nm,st,w in x:
            if st in('blocked','straight'): g.setdefault((nm.split('#')[0],json.dumps(w) if st=='blocked' else 'straight, drop the declared way'),[]).append(nm)
        if g: print('##',s)
        for (n,w),v in g.items(): print('  ',v[0],f'x{len(v)}',w[:1500])
