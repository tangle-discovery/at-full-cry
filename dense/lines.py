#!/usr/bin/env python
"""Follows every air, signal and steam heat line through the solids, from end to end.
     . ~/shop/env.sh; python dense/lines.py [--dir raw|out] [--only WORD] [--cocks] [--faults]
A line passes when the open space inside its pipe, started in one bore, reaches every end it is meant to have and never gets out into the open air.
The space is counted in small cells.  Solids are thickened by one cell, so the fine clearances of a screwed joint count as tight; a hole wider than about three cells does not.
--faults also breaks every line twice, to show that the test sees it: once with a plug in the bore, once with a hole through the wall.
Then every cock of the brake is tried by itself, its key as drawn and turned a quarter: air must pass in one and not in the other, the handle must say which (across the pipe is open; on an angle cock along the pipe is open: Air Brake Catechism, 1910, p. 133, question 70),
and it must be drawn as it stands in service, engine and tender alone, nothing coupled at either end: the list SERVICE below, printed first with the reason for each.  --cocks tries the cocks only.
--faults spoils every cock three times: a key cut short so that it misses the bore, a handle put on a quarter wrong, and the whole cock left in the other position.
The brake pipe and the signal pipe end in the open air at the front of the engine and the rear of the tender.  There the air must stop at the shut angle cock; with that cock opened it must come through to the mouth.  The planted fault is one free end left open.
Between engine and tender the pipes go from union to union, and the cut-out cocks just behind, at the front of the tender, stand open: there the air must go through.
Exit status 1 when a line fails or a planted fault is not seen."""
import sys,os,json,time
import numpy as np, manifold3d as m3
from scipy import ndimage as nd
HERE=os.path.dirname(os.path.abspath(__file__)); M=m3.Manifold; N=64; SUBS=('brakes','tendertrucks','mountings','cab','trucks','frontend','tender')
# name, cell, start in a bore, {end: a point in the mouth of what it opens into, radius of the ball that closes it there}
def L(name,h,start,turned=None,free=None,**ends): return dict(name=name,h=h,start=start,turned=turned,free=free,ends={k.replace('_',' '):v for k,v in ends.items()})
# turned: a cock that is opened for the test; free: the end behind it, which must hold the air while the cock stands as drawn
# an end is a ball at the mouth of the pipe or fitting; it closes the mouth, and the line is good when the air comes up to it.  A choke is far finer than the cells of its line, so the line is followed on both sides of it and the choke by itself
B=-474.5          # body bolster of the tender
LINES=[
 L('pump to left reservoir',.08,(10,55.9,83.3),pump=((-24.6,52.8,67.3),1.3),left_reservoir=((-88.,42.2,80),1.3)),
 L('left to right reservoir',.08,(-46,20,64.),left_reservoir=((-61.0,50.6,74),1.3),right_reservoir=((-18.9,-50.6,74),1.3)),
 L('right reservoir to the brake valve',.06,(-180,-50.6,70.8),right_reservoir=((-103.4,-50.6,74),1.3),dead_engine_fixture=((-254,-47.6,64.),.6),cab=((-266.5,-41,77.3),1.)),
 L('left reservoir to the distributing valve',.06,(-113,50.6,75.8),left_reservoir=((-103.4,50.6,74),1.3),distributing_valve=((-121.2,50.6,82.),1.)),
 L('dead engine fixture, brake pipe to its check valve',.03,(-266.5,-46.,61),turned='dead engine cut-out cock',brake_pipe=((-266.5,-38.9,61),.6),strainer=((-262.,-47.6,61),.45)),
 L('distributing valve to brake cylinders',.05,(-80,36.54,70.5),distributing_valve=((-124,51.9,73.8),.8),upright_cylinder_left=((60.6,3.5,54.6),.8),level_cylinder=((93.4,-12.2,61.8),.8),truck_brake_choke=((-31.9,16.2,45.9),.6),tender_brake_choke=((-31.9,12.9,38.6),.75)),
 L('choke of the truck brake',.012,(-31.9,16.2,45.08),cock_side=((-31.9,16.2,45.7),.36),truck_side=((-31.9,16.2,44.3),.36)),
 L('choke of the tender brake',.02,(-31.9,12.9,37.6),cock_side=((-31.9,12.9,38.4),.5),tender_side=((-31.9,12.9,36.6),.5)),
 L('truck brake pipe to the hose',.05,(-180,14.4,37.5),choke=((-31.9,16.2,44.1),.6),hose=((-255.6,10.5,23.2),.6)),
 L('truck brake hose to the cylinder',.05,(-255.6,10.5,18.),pipe=((-255.6,10.5,25.4),.6),cylinder=((-249.4,2.2,12.2),.6)),
 L('third pipe of the engine',.05,(-180,14.1,35.),choke=((-31.9,12.9,36.5),.75),rear_union=((-286.2,-14.6,21.6),.75)),
 L('distributing valve release pipe',.05,(-180,55.2,87.3),distributing_valve=((-136.6,50.2,77.5),.6),cab=((-268.2,-26.6,64.3),.6)),
 L('distributing valve application pipe',.05,(-180,53.6,87.3),distributing_valve=((-136.6,52.6,81.5),.6),cab=((-270.5,-26.6,64.3),.6)),
 L('brake pipe of the engine',.08,(0,-14,26),turned='brake pipe angle cock',free='front angle cock',front_angle_cock=((281,-14,24.6),1.3),rear_union=((-286.9,-14,25),1.2),brake_valve=((-266.5,-37.6,77.3),1.2),dead_engine_fixture=((-266.5,-39.4,61),.6),distributing_valve=((-127.4,51.9,73.7),.9)),
 L('signal pipe of the engine',.05,(0,-17,26),turned='signal pipe angle cock',free='front angle cock',front_angle_cock=((280.26,-17,25.5),.85),rear_union=((-286.2,-17,26),.75),signal_valve=((-266.5,-34.2,77.3),.75),check_valve=((-269.2,-39.,46),.6)),
 L('signal supply down to its check valve',.03,(-269.4,-41,70),cab=((-269.4,-41,77.3),.55),strainer=((-269.2,-45.6,46),.45)),
 L('steam heat pipe of the engine',.08,(-275,14,25),cab=((-266.5,38,77.3),1.3),rear_union=((-285.4,14,25),1.3)),
 L('pump governor air pipe',.03,(-56.9,47.,90),governor=((-58.9,50.7,100.1),.4),reservoir=((-56.9,37.8,79.5),.4)),
 L('governor pipe from the feed valve',.03,(-180,-48.75,63.7),cab=((-264.2,-32.4,77.2),.45),governor=((-64.6,52.15,102.6),.45)),
 L('governor pipe from the brake valve',.03,(-180,-48.75,65.4),cab=((-270.2,-32.4,77.2),.45),governor=((-63.4,51.7,99.9),.45)),
 L('second governor head to the governor piston',.02,(-61.5,52.8,98.9),second_head=((-64.2,52.8,99.45),.3),piston=((-58.9,52.8,97.65),.35)),
 L('sander air pipe',.04,(-150,-49.2,68.75),cab=((-257.5,-50,77.2),.45),riser=((60,-45.4,92.),.75)),
 L('cylinder cock air pipe',.04,(-150,-49.2,66.65),cab=((-257.5,-55.2,77.2),.45),riser=((126,-45,76.6),.75)),
 L('brake pipe of the tender',.08,(-460,-14,35.3),turned='angle cock',free='rear hose',engine_union=((-285.6,-14,25),1.2),rear_hose=((-664.1,-17.2,11.5),.8),triple_valve=((B-30.5,43.5,21.6),1.1)),
 L('signal pipe of the tender',.05,(-460,-17,36.6),turned='angle cock',free='rear hose',engine_union=((-285.4,-17,26),.75),rear_hose=((-663.9,-23.8,12.5),.75)),
 L('steam heat pipe of the tender',.08,(-460,14,35.6),engine_union=((-285.7,14,25),1.6),rear_hose=((-663.6,11.9,9.),1.9)),
 L('third pipe of the tender',.05,(-440,-14.6,33.35),engine_union=((-285.4,-14.6,21.6),.75),double_check_valve=((B+3.,46.5,16.7),.8)),
 L('triple valve to the double check valve',.05,(B-12,46.5,16.7),triple_valve=((B-24.5,46.,21.6),.75),double_check_valve=((B-6.2,46.5,16.7),.75)),
 L('double check valve to the tender brake cylinder',.05,(B-8,42.7,16.7),double_check_valve=((B-2.9,45.2,16.7),.7),brake_cylinder=((B-9.6,43.6,22.3),.75)),
 L('tender brake cylinder to the reducing valve',.05,(B-20.,49.1,30.4),brake_cylinder=((B-9.6,49.1,30.3),.75),reducing_valve=((B-35.6,49.5,30.9),.75)),
 L('triple valve to the auxiliary reservoir',.05,(B-25.4,32,22.4),triple_valve=((B-25.4,41.3,22.4),.75),reservoir=((B-11.9,24.4,22.4),.75)),
]
class World:
    def __init__(s,d):
        s.P=[]; s.C={}
        for f in SUBS:
            z=np.load(os.path.join(HERE,d,f+'.npz')); m=json.loads(str(z['meta'])); m=m['parts'] if isinstance(m,dict) else m
            for i,q in enumerate(m):
                V=z[f'V{i}'].astype(float)
                for T in z[f'T{i}'].reshape(-1,4,4).astype(float): W=V@T[:3,:3].T+T[:3,3]; s.P.append((q['name'],W,z[f'F{i}'],T))
        s.lo=np.array([p[1].min(0) for p in s.P]); s.hi=np.array([p[1].max(0) for p in s.P])
    def sol(s,i):
        if i not in s.C:
            n,W,F,T=s.P[i]; F=F.astype(np.uint32); F=F if np.linalg.det(T[:3,:3])>0 else F[:,::-1]; s.C[i]=M(m3.Mesh(vert_properties=W.astype(np.float32),tri_verts=F))
        return s.C[i]
    def turn(s,stem):
        "the key and the handle of a cock turned a quarter; a second call with the same name turns them back"
        for i,(n,W,F,T) in enumerate(s.P):
            if n in(stem+' key',stem+' handle'):
                V=(W-T[:3,3])@np.linalg.inv(T[:3,:3]).T; W=quarter(V)@T[:3,:3].T+T[:3,3]; s.P[i]=(n,W,F,T); s.lo[i],s.hi[i]=W.min(0),W.max(0); s.C.pop(i,None)
def quarter(V): return np.c_[-V[:,1],V[:,0],V[:,2]]
class Cock:
    "one cock in its own frame: pipe along x, key along z"
    def __init__(s,P): s.P=[(n,V,F,np.eye(4)) for n,V,F in P]; s.lo=np.array([p[1].min(0) for p in s.P]); s.hi=np.array([p[1].max(0) for p in s.P]); s.C={}
    sol=World.sol
# how each cock stands in service, and why; the first word found in its name counts
SERVICE=[
 ('drain','shut','opened by hand to let the water out, then shut again; open it would empty the reservoir or pipe'),
 ('dead engine','shut','opened only when the engine is hauled without steam (E-T Pocket Book, 1909, p. 170)'),
 ('brakes/brake pipe angle cock','shut','front end, nothing coupled there; shut on the leading engine, as the maker\'s plan draws it (E-T Pocket Book, 1909, fig. 1)'),
 ('brakes/signal pipe angle cock','shut','front end, nothing coupled there; it stays shut on the leading engine (our conclusion from the brake pipe)'),
 ('tendertrucks/angle cock','shut','rear end, nothing coupled there; opened after the hoses of a train are joined (Air Brakes, 1918, p. 168: all open but the one at the rear end of the last car)'),
 ('signal cut-out cock','open','lets the reducing valve feed the signal pipe'),
 ('double-heading','open','joins the brake valve to the brake pipe; shut on the second engine of two, where the first one works the brakes'),
 ('reservoir cut-out','open','feeds the distributing valve; shut only for work on it'),
 ('brake branch','open','brings the brake pipe to the distributing valve; shut only for work on it'),
 ('driver brake','open','shut only to put the drivers\' brake out of use'),
 ('truck brake','open','shut only to put the truck\'s brake out of use'),
 ('tender brake','open','shut only to put the tender\'s brake out of use'),
 ('tendertrucks/cut-out cock','open','in the through pipes at the front of the tender, the coupled end: the air must go on to the tender and to a train behind it'),
]
def service(n): return next(((p,r) for w,p,r in SERVICE if w in n),(None,'not in the list SERVICE'))
def cocks(d):
    "every cock of the brake: (name, its pieces in the cock's own frame)"
    o=[]
    for f in('brakes','tendertrucks','backhead'):
        z=np.load(os.path.join(HERE,d,f+'.npz')); m=json.loads(str(z['meta'])); m=m['parts'] if isinstance(m,dict) else m; A=[]
        for i,q in enumerate(m):
            for T in z[f'T{i}'].reshape(-1,4,4).astype(float): A.append((q['name'],z[f'V{i}'].astype(float),z[f'F{i}'],T))
        for n,V,F,T in A:
            if f=='backhead' and not any(w in n for w in('double-heading','equalizing reservoir drain','cross piece drain')): continue
            if n.endswith('drain cock'): o.append((f+'/'+n,None)); continue
            if not n.endswith(' cock body'): continue
            stem=n.rsplit(' ',1)[0]; near=lambda k:[a for a in A if a[0]==stem+' '+k and np.linalg.norm(a[3][:3,3]-T[:3,3])<.5]; Q=[('body',V,F)]
            for k in('key','plug','cap','bottom cap','nut','handle'): Q+=[('key' if k=='plug' else k,((W@t[:3,:3].T+t[:3,3])-T[:3,3])@np.linalg.inv(T[:3,:3]).T,G) for _,W,G,t in near(k)[:1]]
            o.append((f+'/'+stem+(' at x %.0f'%T[0,3]),Q))
    return o
def passes(P,angle):
    "does air pass the key from one mouth to the other, and does it stay inside"
    B=next(V for k,V,F in P if k=='body'); X0,X1,Z0,Z1=B[:,0].min(),B[:,0].max(),B[:,2].min(),B[:,2].max(); plug=any(k=='nut' for k,_,_ in P)
    if angle: d=Z1/1.3; a,b,r1,r2,st,h=(X0,0,0),(2*d,0,Z0),1.03*d,.9*d,(-1.3*d,0,0),.05*d
    elif plug: q=Z1; a,b,r1,r2,st,h=(X0,0,0),(1.7*q,0,0),.4*q,.4*q,(-.93*q,0,0),.03*q          # q: the size the small cocks are drawn by; a thread before the mouth only makes the first one longer
    else: od=Z1/1.25; a,b,r1,r2,st,h=(X0-.2*od,0,0),(X1+.2*od,0,0),.66*od,.66*od,(-(.32*od+X1)/2,0,0),.045*od
    w=Cock([p for p in P if p[0]!='handle']); g,esc,n=follow(w,dict(h=h,start=st,ends={'in':(a,r1),'out':(b,r2)})); return 'in' in g,'out' in g,esc
def judge(n,P):
    "list of what is wrong with a cock"
    if P is None: return ['is one piece and cannot be turned']
    angle='angle cock' in n; H=[V for k,V,F in P if k=='handle']; bad=[]
    if not H or not any(k=='key' for k,_,_ in P): return ['has no handle or no key']
    c=H[0].mean(0); along=abs(c[0])>abs(c[1]); says=along if angle else not along; T=[(k,quarter(V) if k=='key' else V,F) for k,V,F in P]
    R=[passes(P,angle),passes(T,angle)]; now,then=R[0][1],R[1][1]
    for q,x in zip(('as drawn','turned'),R):
        if x[2]: bad.append(f'{q}: {x[2]}')
        elif not x[0]: bad.append(f'{q}: no way from its mouth to the key')
    if now and then: bad.append('cannot shut: air passes in both positions')
    if not now and not then: bad.append('cannot open: no air in either position')
    if now!=then and says!=now: bad.append(f"handle says {'open' if says else 'shut'}, the key is {'open' if now else 'shut'}")
    want=service(n)[0]=='open'
    if service(n)[0] is None: bad.append(service(n)[1])
    if now!=then and now!=want: bad.append(f"stands {'open' if now else 'shut'}, should stand {'open' if want else 'shut'}")
    return bad
def try_cocks(d,faults):
    bad=0; C=cocks(d); print('Cocks as they stand in service, engine and tender alone, nothing coupled at either end:')
    for n,_ in C: print(f'  {n:48} {service(n)[0]}: {service(n)[1]}')
    for n,P in C:
        t=time.time(); b=judge(n,P); bad+=bool(b); print(('FAULT cock ' if b else 'good  cock ')+n+': '+('; '.join(b) if b else 'opens, shuts, handle right, '+str(service(n)[0])+' as it should stand')+f'   ({time.time()-t:.0f} s)',flush=True)
        if faults and not b:
            q=next(V for k,V,F in P if k=='body')[:,2].max(); K=Cock([p for p in P if p[0]=='key']).sol(0); K=(K^M.cube([9,9,9]).translate((-4.5,-4.5,(.35 if any(k=='nut' for k,_,_ in P) else .5)*q)))+(K^M.cube([9,9,9]).translate((-4.5,-4.5,-9-.7*q))); g=K.to_mesh()
            f1=judge(n,[p for p in P if p[0]!='key']+[('key',np.array(g.vert_properties[:,:3],float),np.array(g.tri_verts))]); f2=judge(n,[(k,quarter(V) if k=='handle' else V,F) for k,V,F in P]); f3=judge(n,[(k,quarter(V) if k in('key','handle') else V,F) for k,V,F in P])
            s1=any('cannot shut' in x for x in f1); s2=any('handle says' in x for x in f2); s3=len(f3)==1 and 'should stand' in f3[0]; bad+=(not s1)+(not s2)+(not s3); print('      planted short key: '+('seen' if s1 else 'NOT SEEN '+str(f1))+'; planted wrong handle: '+('seen' if s2 else 'NOT SEEN '+str(f2))+'; left in the other position: '+('seen' if s3 else 'NOT SEEN '+str(f3)),flush=True)
    return bad
def raster(polys,x0,y0,h,n):
    "cells inside closed outlines, by counting crossings along each row"
    a=np.zeros((n,n+1),bool)
    for p in polys:
        q=np.roll(p,-1,0); up=(p[:,1]<q[:,1])[:,None]; lo=np.where(up,p,q); hi=np.where(up,q,p); j0=np.clip(np.ceil((lo[:,1]-y0)/h),0,n).astype(int); j1=np.clip(np.ceil((hi[:,1]-y0)/h),0,n).astype(int); c=j1-j0; k=np.repeat(np.arange(len(p)),c)
        if not len(k): continue
        j=np.arange(len(k))-np.repeat(np.cumsum(c)-c,c)+j0[k]; x=lo[k,0]+(hi[k,0]-lo[k,0])*(y0+j*h-lo[k,1])/(hi[k,1]-lo[k,1]); np.logical_xor.at(a,(j,np.clip(np.ceil((x-x0)/h),0,n).astype(int)),True)
    return np.logical_xor.accumulate(a,1)[:,:n]
def follow(w,line,extra=None,cut=None):
    "returns (ends reached, where it gets out or None, blocks used); extra: a ball (centre, radius) that plugs the bore, cut: a solid taken out of everything"
    h=line['h']; o=np.array(line['start'],float)-h*(N//2+.37); E=[(k,np.array(p,float),r) for k,(p,r) in line['ends'].items()]; T={}
    def tile(t):
        if t in T: return T[t]
        a=o+np.array(t)*N*h-h; n=N+2; b=a+(n-1)*h; occ=np.zeros((n,n,n),bool); B=M.cube([n*h]*3).translate(a-h/2)
        for i in np.where(((w.lo<b)&(w.hi>a)).all(1))[0]:
            s=w.sol(i)^B
            if cut is not None: s=s-cut
            if s.is_empty(): continue
            z0,z1=s.bounding_box()[2],s.bounding_box()[5]
            for k in range(max(0,int(np.ceil((z0-a[2])/h))),min(n-1,int((z1-a[2])/h))+1): occ[k]|=raster([np.asarray(p) for p in s.slice(a[2]+k*h).to_polygons()],a[0],a[1],h,n)
        occ=nd.binary_dilation(occ,iterations=1)[1:-1,1:-1,1:-1]; zz,yy,xx=np.meshgrid(*[a[q]+h*(1+np.arange(N)) for q in(2,1,0)],indexing='ij'); g=np.stack([xx,yy,zz],-1)
        if extra is not None: occ|=((g-extra[0])**2).sum(-1)<extra[1]**2
        balls=[]
        for k,p,r in E:
            if ((p+r>a)&(p-r<b)).all(): d=((g-p)**2).sum(-1)<r*r; balls.append((k,nd.binary_dilation(d)&~d)); occ|=d
        T[t]=(nd.label(~occ)[0],balls,a); return T[t]
    st=np.array(line['start'],float); lab,_,a=tile((0,0,0)); c=lab[tuple(np.round((st-a)/h).astype(int)[::-1]-1)]
    if c==0: return set(),'the start is not in a bore',0
    seen={((0,0,0),c)}; Q=[((0,0,0),c,st)]; got=set()
    while Q:
        t,c,frm=Q.pop(0); lab,balls,a=tile(t); m=lab==c
        if m.mean()>.6: return got,'gets out near '+str(np.round(frm,1).tolist()),len(T)
        for k,s in balls:
            if (s&m).any(): got.add(k)
        for ax in range(3):
            for sd in(0,1):
                f=np.take(m,-1 if sd else 0,2-ax)
                if not f.any(): continue
                u=list(t); u[ax]+=1 if sd else -1; u=tuple(u); g=np.where(f,np.take(tile(u)[0],0 if sd else -1,2-ax),0)
                for d in np.unique(g):
                    if d and (u,d) not in seen: seen.add((u,d)); ij=np.argwhere(g==d).mean(0); q=np.zeros(3); q[[i for i in(2,1,0) if i!=ax]]=ij; q[ax]=N-1 if sd else 0; Q.append((u,d,a+h*(1+q)))
    return got,None,len(T)
def holds(w,l):
    "what is wrong at the free end of a line with its cock as it stands now: the air must reach every other end and stop before this one"
    got,esc,_=follow(w,l); return [esc]*bool(esc)+[f"{l['free']} lets the air out"]*(l['free'] in got)+[f'{k} not reached' for k in l['ends'] if k!=l['free'] and k not in got]
def main():
    A=sys.argv[1:]; d=A[A.index('--dir')+1] if '--dir' in A else 'out'; only=A[A.index('--only')+1] if '--only' in A else ''; bad=0
    if not only: bad+=try_cocks(d,'--faults' in A)
    if '--cocks' in A: print(f'{bad} faults'); return bad
    w=World(d)
    for l in LINES:
        if only not in l['name']: continue
        if l['free']: x=holds(w,l); bad+=bool(x); print(('FAULT ' if x else 'good  ')+l['name']+', free end: '+('; '.join(x) if x else l['free']+' holds the air'),flush=True)
        if l['turned']: w.turn(l['turned'])
        if l['free'] and '--faults' in A: x=holds(w,l); s=any('lets the air out' in q for q in x); bad+=not s; print('      planted, free end left open: '+('seen' if s else 'NOT SEEN'),flush=True)
        t=time.time(); got,esc,n=follow(w,l); miss=[k for k in l['ends'] if k not in got]; ok=not miss and not esc; bad+=not ok
        print(('good  ' if ok else 'FAULT ')+l['name']+(', cock opened' if l['turned'] else '')+': '+', '.join(sorted(got))+(f"; not reached: {', '.join(miss)}" if miss else '')+(f'; {esc}' if esc else '')+f'   ({n} blocks, {time.time()-t:.0f} s)',flush=True)
        if ok and '--faults' in A:
            # the plug beside the start, the hole through it, along each axis in turn: which of them the bore runs along is not told, so one that is seen is enough
            p=np.array(l['start'],float); f1=f2=None; tb=sum(l['ends'][min(l['ends'],key=lambda k:l['ends'][k][1])][1:])*1.5
            for q in np.vstack([np.eye(3),-np.eye(3)]):
                if not f1: g=follow(w,l,extra=(p+q*(tb+3*l['h']),tb)); f1=set(l['ends'])-g[0] or g[1]
            for t3 in((0,0,0),(90,0,0),(0,90,0)):
                if not f2: f2=follow(w,l,cut=M.cylinder(5.,l['h']*4,l['h']*4,24,True).rotate(t3).translate(p))[1]
            print('      planted plug: '+('seen' if f1 else 'NOT SEEN')+'; planted hole: '+('seen, '+f2 if f2 else 'NOT SEEN'),flush=True); bad+=(not f1)+(not f2)
        if l['turned']: w.turn(l['turned'])
    print(f'{bad} faults'); return bad
if __name__=='__main__': sys.exit(1 if main() else 0)
