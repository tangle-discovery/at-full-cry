"""python order/solve.py SECTION step=ID[+ID...] out=FILE : takes one step, or several of one bench together, apart backwards with prove.py's own tests (imported, unchanged) and writes the order of its pieces, split where the way changes.
In turn it takes out what comes straight and can be reached by its tool, keeping near the order written; then what comes out in two legs (its own way for a few inches, then clear);
then pipes that must be sprung (how: bent); then what is free but has no room for its tool; at last what never comes free. The last two are printed by kind with what stands in the way: the shape or the stage is wrong there.
The solids have the last word, as in prove.py: a film the rays see stops nobody. A hot rivet goes in with one head, in the shape prove.py makes for it, and needs a free way and room for snap and holder-up. python order/solve.py merge SECTION... DIR puts the answers into the section files."""
import sys,os,json,re,time,collections; D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[D,D+'/order']
PIPE=re.compile(r'(\bpipe|hose|conduit|cord|wire|cable)( to the .*| behind .*|, .*| \(.*)?$'); RIV='A rivet gets its second head in place and cannot slide in; every other piece of the step is tested'; BENT='A pipe is cut and bent to its template and sprung into place; a pipe that has a straight way is tested, the rest are not'
OUT=[(-1.,0,0),(0,1.,0),(0,-1.,0),(0,0,1.),(1.,0,0),(0,0,-1.)]; REACH=(1.5,4.,10.,24.)          # the last for what hangs under a roof or a board; it is tried when the shorter ones fail
def merge(secs,src):
    import glob
    for sec in secs:
        f=f'{D}/order/{sec}.json'; F=json.load(open(f)); by={s['id']:s for s in F}; got={}
        for q in glob.glob(f'{src}/{sec}@*.json'):
            ids=os.path.basename(q)[len(sec)+1:-5].split('+'); got[ids[0]]=(ids,json.load(open(q)))
        done=set(); o=[]
        for s in F:
            if s['id'] in done: continue
            if s['id'] not in got: o.append(s); print('no answer for',s['id']); continue
            ids,P=got[s['id']]; done|=set(ids); P=[p for p in P if p['step']['add']]; own=[p['of'] for p in P]; num=collections.Counter(); prev=None
            for i in ids:
                if i not in own: print('!! no part is mostly of',i)
            for k,p in enumerate(P):
                b=by[p['of']]; num[p['of']]+=1; n=own.count(p['of']); last=num[p['of']]==n; base=re.sub(r' \(part \d+ of \d+: .*\)$','',b['title'])
                t={a:c for a,c in b.items() if a not in('way','how','why_not_tested','add','after')}; t['id']=b['id'] if last else f'{b["id"]}_{num[p["of"]]}'
                if n>1: t['title']=f'{base} (part {num[p["of"]]} of {n}: {", ".join(p["kinds"][:2])})'
                t['after']=[prev] if prev else sorted({a for i in ids for a in by[i].get('after',[]) if a not in ids}); prev=t['id']; t.update(p['step']); o.append(t)
        json.dump(o,open(f,'w'),indent=1,ensure_ascii=False); print(sec,len(F),'steps ->',len(o))
if sys.argv[1]=='merge': merge(sys.argv[2:-1],os.path.abspath(sys.argv[-1])); sys.exit()
os.chdir(D); import numpy as np,pick,prove as pv,join as jn
t0=time.time(); sec=sys.argv[1]; ST=next(a[5:] for a in sys.argv[2:] if a.startswith('step=')); OF=next(a[4:] for a in sys.argv if a.startswith('out='))
S=pick.Pieces(); O,err=jn.join(S); m=pv.Machine(S); film=pv.films(m,O) if hasattr(pv,'films') else (); M,B=pv.moves(O,film)
ids=ST.split('+')
for s_ in O['steps']:
    if s_['id'] in ids: s_['how']='hot rivet'
BEF,RING=pv.made_here(m,O,lambda s_:s_['id'] in ids); pv.G.update(m=m,ring=RING)
L=[q for q in M if q['step'] in ids]; bench=L[0]['bench']; assert all(q['bench']==bench for q in L),'steps of two benches'; allB=np.array(B[bench],np.int64); G=[np.array(q['I'],np.int64) for q in L]; n=len(G); lo_at=min(q['at'] for q in L)
there=np.zeros(len(m.lo),bool); there[allB[:lo_at]]=True
for g in G: there[g]=True
name=[q['name'] or S.name[q['I'][0]] for q in L]; LIMP=re.compile(r'chain link$|^hand rail$|^grab iron|^whistle rod$|^uncoupling lever$|piston ring\b|(lagging|jacket) band$|truss rod$|^release spring$|packing ring')          # what is hung in limp, sprung over or bent round: like a pipe it need not slide
riv=[not q['name'] and 'rivet' in S.name[q['I'][0]].lower() for q in L]; bent=[not q['name'] and bool(PIPE.search(S.name[q['I'][0]]) or LIMP.search(S.name[q['I'][0]])) for q in L]; cot=[not q['name'] and bool(pv.SPLIT.search(S.name[q['I'][0]].lower())) for q in L]
print(f'{ST}: {n} bodies, {sum(riv)} rivets, {sum(bent)} pipes, loaded in {time.time()-t0:.0f} s',flush=True); t0=time.time()
W=[None]*n; WL=[None]*n; watch=collections.defaultdict(set); free={}; freeL={}; tbad={}; left=set(range(n)); seq=[]; noroom=collections.Counter(); nr=collections.defaultdict(collections.Counter); stuck=collections.Counter(); why=collections.defaultdict(collections.Counter); loose=collections.Counter()
own=np.full(len(m.lo),-1); 
for k_,g in enumerate(G): own[g]=k_
def contacts():
    "who touches whom: gap under pv.TOUCH between the closed solids. -1 is all that stood there before the step"
    A=[set() for _ in range(n)]; T_=pv.TOUCH
    for k_,g in enumerate(G):
        for i in g:
            c=np.where(there&(own!=k_)&(m.lo<=m.hi[i]+T_).all(1)&(m.hi>=m.lo[i]-T_).all(1))[0]
            for j in c:
                a=int(own[j])
                if a in A[k_] or 0<=a<k_ and k_ in A[a]: continue
                try: near=pv.solid(m,int(i)).min_gap(pv.solid(m,int(j)),T_)<T_
                except Exception: near=True
                if near:
                    A[k_].add(a)
                    if a>=0: A[a].add(k_)
    return A
ADJ=None; HELD=lo_at>0
def bridges():
    "pieces that cannot go yet: without them something else that is still there would hang in the air (articulation points of the net of contacts)"
    R=-1; ch=collections.defaultdict(set)
    N=lambda v:[a for a in ADJ[v] if a==-1 or a in left] if v>=0 else [a for a in left if -1 in ADJ[a]]
    cut=set(); seen={}; low={}; t_=0
    for root in ([-1] if HELD else [])+sorted(left):
        if root in seen: continue
        seen[root]=low[root]=t_; t_+=1; st=[(root,None,iter(N(root)))]; kids=0
        while st:
            v,par,it=st[-1]
            for w in it:
                if w==par: continue
                if w in seen: low[v]=min(low[v],seen[w])
                else:
                    seen[w]=low[w]=t_; t_+=1; st.append((w,v,iter(N(w)))); kids+=v==root; break
            else:
                st.pop()
                if st:
                    u=st[-1][0]; low[u]=min(low[u],low[v])
                    if u!=root and low[v]>=seen[u]: cut.add(u)
        if root!=-1 and kids>1: cut.add(root)
    return cut
def J_(k): j=there.copy(); j[G[k]]=False; return np.where(j)[0]
def straight(k):
    if riv[k]: free[k]=None; return
    J=J_(k)
    if cot[k] and pv.only_its_own(m,int(G[k][0]),J): free[k]=np.zeros(3); return          # split pins: prove.py lets their spread legs pass
    if W[k] is None: W[k]=[[d,-1] for d in pv.ways(m,G[k])]
    for w in W[k]:
        if w[1]>=0 and there[w[1]]: continue
        h=pv.stops(m,G[k],J,w[0],most=1)[0]
        if not len(h): free[k]=w[0]; return
        w[1]=int(h[0]); watch[w[1]].add(k)
def legs(k):
    J=J_(k)
    if WL[k] is None: WL[k]=[[d,o,r,-1] for r in REACH for o in OUT for d in pv.ways(m,G[k]) if d@np.array(o)<.99]
    short={}
    for w in WL[k]:
        if w[3]>=0 and there[w[3]]: continue
        a=(tuple(np.round(w[0],4)),w[2])
        if a not in short: h=pv.stops(m,G[k],J,w[0],L=w[2],most=1)[0]; short[a]=int(h[0]) if len(h) else -1
        if short[a]<0: h=pv.stops(m,G[k],J,np.array(w[1]),off=w[0]*w[2],most=1)[0]; b=int(h[0]) if len(h) else -1
        else: b=short[a]
        if b<0: freeL[k]=(w[1],w[2]); return
        w[3]=b; watch[b].add(k)
def tool_ok(k):
    if L[k]['name']: return True
    b=tbad.get(k)
    if b is not None and len(b) and all(there[j] for j in b): return False
    i=int(G[k][0]); J=J_(k); opts=BEF.get(i) if riv[k] else None
    if isinstance(opts,list) and opts:                                          # one head made in place: a way in for the shape before, and room to make the head
        by=[]
        for made,v in opts:
            t=pv.make_room(m,i,J,RING[i],made,None)
            if t['ok']!=1: by+=[int(j) for j in t['by'][:2]]; continue
            hits=[]
            for d in pv.ways(m,[v])[:2]:
                h=pv.stops(m,np.array([v]),J,d,most=1)[0]
                if not len(h): tbad.pop(k,None); return True
                hits.append(int(h[0]))
            by+=hits
        tbad[k]=by; return False
    t=pv.tool(m,i,J)
    if t is None or t['ok']!=0: tbad.pop(k,None); return True
    tbad[k]=[int(j) for j in t.get('by',[])]; return False
def rests(k): J=J_(k); return not len(J) or pv.touches(m,G[k] if L[k]['name'] else G[k][:1],J)
def out(k,cls,note=''):
    left.discard(k); free.pop(k,None); freeL.pop(k,None); there[G[k]]=False; seq.append((k,cls)); wake=set()
    for i in G[k]: wake|=watch.pop(int(i),set())
    for c in wake&left:
        if c not in free: straight(c)
        if c not in free and WL[c] is not None and c not in freeL: legs(c)
def pick_(P):
    if strict: P=[k for k in P if k not in CUT]
    slack=None
    for k in sorted(P,reverse=True):
        if not tool_ok(k): continue
        if strict and riv[k] or rests(k): return k
        slack=k if slack is None else slack
    return None if strict and not lone else slack
ADJ=contacts(); print(f'   contacts {sum(map(len,ADJ))//2} in {time.time()-t0:.0f} s; {sum(not a for a in ADJ)} bodies touch nothing at all',flush=True); hang=collections.Counter()
for k in range(n): straight(k)
def choose():
    cls='S'
    k=None
    if cur!='S':
        k=pick_([c for c in freeL if freeL[c]==cur])
    if k is None:
        k=pick_(free); cls='S'
        if k is None:
            for c in left:
                if c not in free and c not in freeL and WL[c] is None: legs(c)
            C=collections.Counter(freeL.values())
            for v,_ in C.most_common():
                k=pick_([c for c in freeL if freeL[c]==v]); cls=v
                if k is not None: break
        if k is None:
            p=[c for c in left if bent[c] and c not in free and not(strict and c in CUT)]; k=max(p) if p else None; cls='bent'
        if strict and k is None: return None,None
        if k is None and (free or freeL):
            k=max(free) if free else max(freeL); cls='S' if free else freeL[k]; noroom[name[k]]+=1; nr[name[k]].update(S.name[j] for j in tbad.get(k,[])[:2] if there[j])
        if k is None:
            k=max(left); cls='S'; stuck[name[k]]+=1; why[name[k]].update(S.name[w[1]] for w in W[k] if w[1]>=0 and there[w[1]])
    else: cls=cur
    return k,cls
cur='S'; tick=time.time()
while left:
    CUT=bridges(); lone=False
    for strict in(True,False):
        k,cls=choose()
        if k is not None: break
    if k in CUT: hang[name[k]]+=1
    if not riv[k] and len(J_(k)) and not rests(k): loose[name[k]]+=1
    cur=cls if cls!='bent' else 'S'; out(k,cls)
    if time.time()-tick>60: print(f'   {len(left)} of {n} left, {time.time()-t0:.0f} s',flush=True); tick=time.time()
P=[]
for k,c in seq[::-1]:                                                       # forward: a new part when the way changes, or when rivets and sprung pipes would share one
    v='S' if c=='bent' else c; r=riv[k]; b=c=='bent'
    if not P or P[-1]['v']!=v or (r and P[-1]['b']) or (b and P[-1]['r']): P.append(dict(v=v,r=False,b=False,k=[]))
    P[-1]['r']|=r; P[-1]['b']|=b; P[-1]['k'].append(k)
o=[]
for p in P:
    add=[]; run=[]
    for k in p['k']:
        if L[k]['name']: add+=jn.ranges(run)+[L[k]['name']]; run=[]
        else: run.append(S.id[G[k][0]])
    s=dict(add=add+jn.ranges(run),how='hot rivet' if p['r'] else 'bent' if p['b'] else 'straight' if p['v']=='S' else 'legs')
    if p['b']: s['why_not_tested']=BENT
    if p['v']!='S': d,r=p['v']; s['way']=[[-x+0. for x in d]+[60.],[0,0,0,r]]
    o.append(dict(step=s,of=collections.Counter(L[k]['step'] for k in p['k']).most_common(1)[0][0],kinds=[a for a,_ in collections.Counter(name[k] for k in p['k']).most_common(4)]))
json.dump(o,open(OF,'w'),indent=1,ensure_ascii=False)
print(f'{len(o)} parts, {time.time()-t0:.0f} s'); print(sum(stuck.values()),'bodies never come free, of',len(stuck),'kinds')
for a,c in stuck.most_common(): print('   STUCK ',c,a,'<-',dict(why[a].most_common(4)))
for a,c in noroom.most_common(): print('   NOTOOL',c,a,'<-',dict(nr[a].most_common(3)))
for a,c in loose.most_common(): print('   LOOSE ',c,a)
for a,c in hang.most_common(): print('   HANGS ',c,a,'has to go while something still hangs on it')
