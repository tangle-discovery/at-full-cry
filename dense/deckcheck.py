#!/usr/bin/env python
"""Does the casting between the frames carry the pull of the two 16 in brake cylinders?     . ~/shop/env.sh; python dense/deckcheck.py [--dir raw|out] [--p 68] [--h .3] [--bolts]
The two solids as drawn, cut into cubes of side h, linear elastic, solved whole (8-node bricks, conjugate gradients).
  loads   air at p lb/sq in on 201 sq in.  Upright cylinder: straight up on its pressure head, so that its flange presses against the casting.  Level cylinder: forward on its pressure head, so that its barrel and foot bend with the casting.
  held    round the eight bolts at the frames only; the foot is tied to the casting only round its eight bolts.  Both are harder than the truth, where whole faces bear.  The flange of the upright one is one with the casting where they touch.
  prints  the highest stress in casting and barrel (von Mises, mean of a cube; the highest of all, and the value that 99.5 per cent stay below), how far they give, and the pull on the foot bolts.
Not in it: fillets, blow holes, repeated load, heat.  68 lb is the setting of the safety valve, so the most that can stand in the cylinders."""
import sys,os,json,math,numpy as np
def bolts(p):
    """hand sum for the frame bolts (--bolts, under a second): casting and cylinders one stiff body, every bolt gives way in proportion to its area, in shear and in pull alike.
    Left out: friction of the joint, clearance of the holes, the bending of casting and frame, blows.  A bolt with clearance carries nothing until the others give."""
    F=p*math.pi*64; B=[(x,s*18.,56.2,1.,.419,'rear') for x in(62.1,63.88) for s in(1,-1)]+[(96.9,s*16.,z,1.,.551,'front') for z in(54.4,57.) for s in(1,-1)]          # place in the joint, body, area at the root of the thread
    q=np.array([b[:3] for b in B]); a=np.array([math.pi/4*b[3]**2 for b in B]); c=(q*a[:,None]).sum(0)/a.sum(); J=[np.c_[np.eye(3),[[0,r[2],-r[1]],[-r[2],0,r[0]],[r[1],-r[0],0]]] for r in q-c]
    L=[((0,0,F),(60.625,3.5,51.9)),((F,0,0),(96.,-3.5,64.9))]; W=sum(np.r_[f,np.cross(np.array(x)-c,f)] for f,x in L); u=np.linalg.solve(sum(k*j.T@j for k,j in zip(a,J)),W); print(f'air {p:.0f} lb/sq in, {F:.0f} lb on each piston')
    for b,k,j in zip(B,a,J): f=k*(j@u); s=math.hypot(f[0],f[2]); print(f'  {b[5]:5} bolt x {b[0]:6.2f} y {b[1]:+4.0f} z {b[2]:.1f}: shear {s:5.0f} lb, {s/k:5.0f} lb/sq in of the body; pull or push {abs(f[1]):4.0f} lb, {abs(f[1])/b[4]:4.0f} lb/sq in of the thread')
if '--bolts' in sys.argv: bolts(float(sys.argv[sys.argv.index('--p')+1]) if '--p' in sys.argv else 68.); sys.exit()
import numba as nb,manifold3d as m3
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); from lines import raster
A=sys.argv[1:]; opt=lambda k,d: type(d)(A[A.index(k)+1]) if k in A else d
h=opt('--h',.3); p=opt('--p',68.); D=opt('--dir','raw'); E,NU=29e6,.3
z=np.load(os.path.join(HERE,D,'brakes.npz')); m=json.loads(str(z['meta'])); m=m['parts'] if isinstance(m,dict) else m
def get(n,pick=lambda c:True):
    o=[]
    for i,q in enumerate(m):
        if q['name']==n:
            for T in z[f'T{i}'].reshape(-1,4,4).astype(float):
                W=z[f'V{i}']@T[:3,:3].T+T[:3,3]
                if pick(W.mean(0)): F=z[f'F{i}'].astype(np.uint32); F=F if np.linalg.det(T[:3,:3])>0 else F[:,::-1]; o.append((m3.Manifold(m3.Mesh(vert_properties=W.astype(np.float32),tri_verts=F)),T))
    return o
deck=get('brake cylinder deck casting')[0][0]; barrel=get('brake cylinder barrel',lambda c:c[0]>75)[0][0]; stand=get('brake cylinder barrel',lambda c:c[0]<75)[0][0]+m3.Manifold.cylinder(1.2,8.3,8.3,72).translate((60.625,3.5,50.7)); up=[T[:3,3] for n in('upright cylinder flange bolt',) for _,T in get(n)]; fb=[T[:3,3] for _,T in get('level cylinder foot bolt')]; fr=[T for _,T in get('deck casting bolt')]
b=np.array([deck.bounding_box(),barrel.bounding_box(),stand.bounding_box()]); lo=b[:,:3].min(0)-h; n=np.ceil((b[:,3:].max(0)+h-lo)/h).astype(int); n[1]=max(n[1],n[0])
N=int(max(n[:2]))
def vox(s): return np.stack([raster([np.asarray(q) for q in s.slice(lo[2]+(k+.5)*h).to_polygons()],lo[0]+h/2,lo[1]+h/2,h,N) for k in range(n[2])])          # [z,y,x]
a=vox(deck); c=vox(barrel); cap=vox(m3.Manifold.cylinder(1.2,8.3,8.3,72).rotate((0,90,0)).translate((94.9,-3.5,64.9))); c|=cap; c&=~a
kz=int(round((50.9-lo[2])/h)); zz,yy,xx=np.meshgrid(*[lo[i]+h*(np.arange(s)+.5) for i,s in((2,n[2]),(1,N),(0,N))],indexing='ij')
gap=c&(np.abs(zz-50.9)<h*1.01); tie=np.zeros_like(gap)
for q in fb: tie|=(xx-q[0])**2+(yy-q[1])**2<1.1**2
c&=~(gap&~tie)          # the foot floats but round its bolts
col=np.zeros_like(a); [col.__ior__(((xx-q[0])**2+(yy-q[1])**2<1.1**2)&(np.abs(zz-50.9)<1.5*h)) for q in fb]; c|=col&~a          # and there it surely touches
S_=vox(stand)&~a; c|=S_; occ=a|c; e=np.argwhere(occ); isdeck=a[occ]; S=np.array((n[2]+1,N+1,N+1)); nid=lambda q:(q[...,0]*S[1]+q[...,1])*S[2]+q[...,2]
CO=np.array([(0,0,0),(0,0,1),(0,1,1),(0,1,0),(1,0,0),(1,0,1),(1,1,1),(1,1,0)]); en=nid(e[:,None]+CO[None]); used,en=np.unique(en,return_inverse=True); en=en.reshape(-1,8); X=np.stack([lo[0]+h*(used%S[2]),lo[1]+h*(used//S[2]%S[1]),lo[2]+h*(used//(S[1]*S[2]))],1)
# one brick
C=np.zeros((6,6)); l_=E*NU/(1+NU)/(1-2*NU); mu=E/2/(1+NU); C[:3,:3]=l_; C[range(3),range(3)]+=2*mu; C[range(3,6),range(3,6)]=mu; sg=np.array([(q[2],q[1],q[0]) for q in CO])*2-1.
def Bm(r):
    d=np.array([[sg[k,i]*np.prod([1+r[j]*sg[k,j] for j in range(3) if j!=i])/8*2/h for i in range(3)] for k in range(8)]); B=np.zeros((6,24))
    for k in range(8): x,y,w=d[k]; B[0,3*k]=x; B[1,3*k+1]=y; B[2,3*k+2]=w; B[3,3*k:3*k+2]=y,x; B[4,3*k+1:3*k+3]=w,y; B[5,3*k]=w; B[5,3*k+2]=x
    return B
g=1/math.sqrt(3); K=sum(Bm(r).T@C@Bm(r) for r in np.array(np.meshgrid(*[(-g,g)]*3)).reshape(3,-1).T)*(h/2)**3
@nb.njit(fastmath=True)
def mul(en,K,u):
    o=np.zeros_like(u); v=np.empty(24)
    for i in range(len(en)):
        for k in range(8):
            for d in range(3): v[3*k+d]=u[3*en[i,k]+d]
        for k in range(24):
            w=0.
            for d in range(24): w+=K[k,d]*v[d]
            o[3*en[i,k//3]+k%3]+=w
    return o
fix=np.zeros(len(X),bool)
for T in fr:
    s=np.sign(T[1,3]); face=(np.abs(X[:,0]-T[0,3])<2.6)&(s*X[:,1]>(17.98 if T[0,3]<75 else 15.98)-1.2*h); fix|=face&((X[:,0]-T[0,3])**2+(X[:,2]-T[2,3])**2<1.)
P=p*math.pi*64; f=np.zeros((len(X),3)); r=np.hypot(X[:,0]-60.625,X[:,1]-3.5); dn=np.zeros(len(X),bool); dn[np.unique(en[isdeck])]=True
low=(r<8.)&(X[:,2]>51.8)&(X[:,2]<52.8)&~dn; f[low,2]=P/low.sum(); cp=(np.hypot(X[:,1]+3.5,X[:,2]-64.9)<8.)&(X[:,0]>95.9); f[cp,0]+=P/cp.sum()
free=np.repeat(~fix,3).astype(float); F=f.ravel()*free; dg=np.zeros(3*len(X)); np.add.at(dg,(3*en[:,:,None]+np.arange(3)).reshape(len(en),24),np.tile(np.diag(K),(len(en),1))); u=np.zeros_like(F); R=F.copy(); Z=R/dg; q=Z.copy(); rz=R@Z; r0=math.sqrt(R@R)
for it in range(20000):
    w=mul(en,K,q)*free; al=rz/(q@w); u+=al*q; R-=al*w
    if math.sqrt(R@R)<1e-6*r0: break
    if it%1000==999: print(f'  round {it+1}, left {math.sqrt(R@R)/r0:.1e}',flush=True)
    Z=R/dg; rn=R@Z; q=Z+rn/rz*q; rz=rn
v=u[(3*en[:,:,None]+np.arange(3)).reshape(len(en),24)]; s=v@(C@Bm((0,0,0))).T; vm=np.sqrt(((s[:,0]-s[:,1])**2+(s[:,1]-s[:,2])**2+(s[:,2]-s[:,0])**2)/2+3*(s[:,3:]**2).sum(1)); ce=X[en].mean(1)
U_=u.reshape(-1,3); react=(mul(en,K,u)-f.ravel()).reshape(-1,3)[fix].sum(0)
print(f'{len(en)} cubes of {h} in, {len(X)} corners, {it+1} rounds; load {P:.0f} lb each at {p:.0f} lb; the frame gives back {np.round(react).tolist()}')
nr=np.zeros(len(en),bool)
for T in fr: nr|=(np.abs(ce-T[:3,3])[:,[0,2]]<1.6).all(1)&(np.sign(ce[:,1])==np.sign(T[1,3]))&(np.abs(ce[:,1])>15.5)
for n_,k in(('casting',isdeck),('barrels, foot and flange',~isdeck)):
    w=vm[k&~nr]; i=np.argmax(np.where(k&~nr,vm,0)); print(f'{n_}: highest {w.max():.0f} lb/sq in at {np.round(ce[i],1).tolist()}, 99.5 per cent below {np.percentile(w,99.5):.0f}, half below {np.median(w):.0f}; largest pull along one axis {s[k&~nr][:,:3].max():.0f}')
print(f'at the frame bolts (held stiffly, reads high): {vm[nr].max():.0f}'); print(f'moves: casting {np.linalg.norm(U_[dn],axis=1).max():.4f} in, end of the level cylinder {np.linalg.norm(U_[cp],axis=1).max():.4f} in')
for q in sorted(map(tuple,np.round(fb,1).tolist())): k=(np.hypot(ce[:,0]-q[0],ce[:,1]-q[1])<1.15)&(np.abs(ce[:,2]-50.9)<.8*h)&~isdeck; print('  foot bolt',q[:2],f'{s[k,2].sum()/max(1,len(np.unique(ce[k,2])))*h*h:.0f} lb')
