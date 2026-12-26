"""Whole rivets for the fitter's sections (cab, backhead, mountings, tender): a rivet is placed in the section's file by its outer head only, standing on the sheet; here it gets its shank and its second head.
whole(S) follows the axis of each rivet from the seat of its head through the sheets that lie one on another, ends where the metal ends, and draws the whole rivet: the head as placed, the shank, a snap head on the far side.
Heads that were drawn by themselves on the far side ("inside head", "rivet points inside") go. What cannot be joined, or what is badly placed, is printed and counted, never hidden:
  one sheet     only one sheet lies under the head: nothing is held
  hangs         no metal under the head
  edge          the middle of the hole is nearer than one diameter to the edge of a sheet
  far head      the second head does not find a flat seat all round
The holes in the sheets are cut by fitup.py, by the rivets themselves."""
import re, collections, math, numpy as np, manifold3d as m3
from kit import *
NOT=re.compile(r'rivet|bolt|nut\b|screw|stud|washer|pin\b|cotter|^coal, |^coal fines|^water\b(?! (leg|bottom))|water in |pipe\b|lagging|paint|letter|numeral|number|felt|canvas|cord|glass$|streak')
FAR=re.compile(r'inside head|rivet points')
GAP=.07; EDGE=1.0
def body(d,g,flat=False,low=0.,n=10):
    "axis z, seat of the placed head at z 0, sheets from 0 to -g. flat: head sunk flush, 82 degrees. low: height of a flattened head"
    R,h=.82*d,.6*d; far=[(0,-g-h),(R*.5,-g-h*.9),(R*.86,-g-h*.55),(R,-g),(d/2,-g)]
    if flat: return rev(far+[(d/2,-.45*d),(.86*d,-.012),(.86*d,0),(0,0)],n=n)
    if low: return rev(far+[(d/2,0),(R,0),(R*.8,low),(0,low)],n=n)
    return rev(far+[(d/2,0),(R,0),(R*.86,h*.55),(R*.5,h*.9),(0,h)],n=n)
class Rays:
    def __init__(s,P):
        A=[];I=[];s.P=P; k=0; s.at=[]
        for p in P:
            t=p['V'][p['F']].astype(float)
            for T in p['T']: A.append(np.einsum('ij,nkj->nki',T[:3,:3].astype(float),t)+T[:3,3]); I.append(np.full(len(t),k)); s.at.append(p); k+=1
        s.t=np.concatenate(A); s.i=np.concatenate(I); s.lo=s.t.min(1); s.hi=s.t.max(1); s.c=6.; g=collections.defaultdict(list); a=np.floor(s.lo/s.c).astype(int); b=np.floor(s.hi/s.c).astype(int)
        for n,(u,v) in enumerate(zip(a,b)):
            for x in range(u[0],v[0]+1):
                for y in range(u[1],v[1]+1):
                    for z in range(u[2],v[2]+1): g[x,y,z].append(n)
        s.g={k:np.array(v) for k,v in g.items()}
    def cross(s,o,d,a=-.3,b=3.2):
        "stretches of metal along o+t*d for t from a to b: sorted list (t in, t out, piece)"
        p,q=o+a*d,o+b*d; lo=np.floor(np.minimum(p,q)/s.c).astype(int); hi=np.floor(np.maximum(p,q)/s.c).astype(int); C=[s.g[k] for k in ((x,y,z) for x in range(lo[0],hi[0]+1) for y in range(lo[1],hi[1]+1) for z in range(lo[2],hi[2]+1)) if k in s.g]
        if not C: return []
        n=np.unique(np.concatenate(C)); m=(s.lo[n]<=np.maximum(p,q)+1e-6).all(1)&(s.hi[n]>=np.minimum(p,q)-1e-6).all(1); n=n[m]
        if not len(n): return []
        t=s.t[n]; e1=t[:,1]-t[:,0]; e2=t[:,2]-t[:,0]; h=np.cross(np.broadcast_to(d,e2.shape),e2); det=(e1*h).sum(1); ok=np.abs(det)>1e-10; f=np.where(ok,1/np.where(ok,det,1),0); r=o-t[:,0]; u=f*(r*h).sum(1); qq=np.cross(r,e1); v=f*(qq@d); w=f*(e2*qq).sum(1); m=ok&(u>=0)&(v>=0)&(u+v<=1)
        R=[]; H=collections.defaultdict(list)
        for i,x,sg in zip(s.i[n][m],w[m],np.sign(det[m])): H[i].append((x,sg))
        for i,l in H.items():
            l.sort(); st=None
            for x,sg in l:
                if sg<0 or sg>0 and False: pass
            xs=[x for x,_ in l]; ys=[xs[0]]
            for x in xs[1:]:
                if x-ys[-1]>1e-5: ys.append(x)
            if len(ys)%2: continue
            R+=[(ys[k],ys[k+1],i) for k in range(0,len(ys),2) if ys[k+1]>a and ys[k]<b]
        return sorted(R)
def stack(R,seat=.09):
    "from the seat of the head (t about 0) down through sheets lying on one another: (t of the top, t of the far face, pieces)"
    if not R: return None
    top=min(R,key=lambda r:abs(r[0]));
    if abs(top[0])>seat: return None
    e=top[1]; got=[top]
    for r in R:
        if r is top or r[1]<=top[0]+.02: continue
        if r[0]<=e+GAP and r[1]>r[0]+.02:
            if r not in got: got.append(r); e=max(e,r[1])
    return top[0],e,got
def whole(S,others=(),keep=(),most=2.6,say=True,jig=(0,.011,.017)):
    "others: pieces of other sections (load_all) whose plates these rivets also go through"
    riv=[p for p in S.p if 'rivet' in p['name'] and p['name'] not in keep and p['V'][:,2].min()>-.06 and not FAR.search(p['name'])]; far=[p for p in S.p if FAR.search(p['name'])]
    X=Rays([p for p in S.p if not NOT.search(p['name'])]+[p for p in others if not NOT.search(p['name'])]); bad=collections.defaultdict(list); new=[]; ends=[]
    for p in riv:
        V=p['V']; w=float(np.ptp(V[:,0])); h=float(V[:,2].max()); flat=h<.03; d=round((w/1.65 if not flat else w/1.6)*16)/16; d=max(d,.125) if w>.3 else round(w/1.65,2); low=h if not flat and h<.45*d else 0.; G=collections.defaultdict(list)
        for T in p['T'].astype(float):
            o=T[:3,3]; n=T[:3,2]/np.linalg.norm(T[:3,2]); u=T[:3,0]/np.linalg.norm(T[:3,0]); v=np.cross(n,u); st=None
            for e in jig:          # a hair beside the axis, when the line falls on an edge of the net
                st=stack(X.cross(o+u*e+v*e*.61,-n))
                if st: break
            if not st: bad['hangs',p['name']].append(o); G[None].append(T); continue
            t0,t1,got=st; g=t1-t0; ps={X.at[r[2]]['name'] for r in got}
            if g>most: bad['too long',p['name']].append((*o,g)); G[None].append(T); continue
            if len({r[2] for r in got})<2: bad['one sheet: '+'+'.join(sorted(ps)),p['name']].append(o)
            r=EDGE*d; thin=set(); seat=0
            for a in np.linspace(0,2*PI,8,endpoint=False):
                c=o+(u*math.cos(a)+v*math.sin(a))*r; q=X.cross(c,-n); I={k[2] for k in q if k[1]>t0+.01 and k[0]<t1-.01}
                for k in got:
                    if k[2] not in I and not any(X.at[j]['name']==X.at[k[2]]['name'] for j in I): thin.add(X.at[k[2]]['name'])
                c=o+(u*math.cos(a)+v*math.sin(a))*.72*d; q=X.cross(c,-n); m=[k[1] for k in q if k[0]<t1-.01 and k[1]>t1-.3]
                seat+=bool(m) and abs(max(m)-t1)<.05
            if thin: bad['edge: '+'+'.join(sorted(thin)),p['name']].append(o)
            if seat<8: bad['far head',p['name']].append((*o,seat))
            K=T.copy(); K[:3,3]=o-n*t0; ends.append((o-n*t0,o-n*t1,d,p['name'])); G[round(g,2)].append(K)
        for g,Ts in G.items():
            if g is None: q=dict(p,T=np.array(Ts,np.float32)); new.append((p,q)); continue
            s=body(d,g,flat,low); m=s.to_mesh(); new.append((p,dict(p,V=np.array(m.vert_properties[:,:3],np.float32),F=np.array(m.tri_verts,np.int32),T=np.array(Ts,np.float32))))
    # do two rivets meet?
    if ends:
        from scipy.spatial import cKDTree
        A=np.array([e[0] for e in ends]); B=np.array([e[1] for e in ends]); D=np.array([e[2] for e in ends]); c=(A+B)/2; L=np.linalg.norm(A-B,axis=1)/2+.6*D
        for i,j in cKDTree(c).query_pairs(2*L.max()+1):
            ta=np.linspace(0,1,9)[:,None]; P0=A[i]+(B[i]-A[i])*ta*1.0; P1=A[j]+(B[j]-A[j])*ta; m=np.linalg.norm(P0[:,None]-P1[None],axis=2).min()
            if m<.82*(D[i]+D[j]): bad['two rivets meet',' + '.join(sorted((ends[i][3],ends[j][3])))].append((*c[i],m))
    out=[]
    for p in S.p:
        if any(p is q for q in far): continue
        r=[q for o,q in new if o is p]; out+=r if r else [p]
    n=sum(len(p['T']) for p in riv); S.p[:]=out
    if say:
        print(f'  -- {S.name}: {len(ends)} of {n} rivets drawn whole; {sum(len(p["T"]) for p in far)} loose far heads taken out')
        for (w,k),l in sorted(bad.items(),key=lambda x:(x[0][0].split(":")[0],-len(x[1]))): print(f'     {len(l):4d} {w} | {k}, first', np.round(l[0],2).tolist())
    return bad
def near(sub,names): return [p for p in load_all(names,RAW)]
if __name__=='__main__':          # try it on what stands in raw/, without writing:  python riveting.py cab [other sections]
    import sys; S=Sub(sys.argv[1]); S.p=load_all([sys.argv[1]],RAW); whole(S,load_all(sys.argv[2:],RAW) if len(sys.argv)>2 else ())
