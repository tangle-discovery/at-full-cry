"""look.py OUT.png SUB[,SUB|all] [azimuth=-55] [elevation=12] [width=1000] [lo=x:y:z|-] [hi=x:y:z|-] [cut=y:VALUE|x:VALUE|z:VALUE] [at=PX:PY,...]
A picture of dense/out in a few seconds, without Blender: own z-buffer with sun shadow, contact darkness and part edges. azimuth 0 = from ahead, -90 = from the engine's right, 180 = from behind.
lo hi: a window in inches, clipped sharply. cut=y:0 takes away everything nearer the camera's side than that plane and shows cut solids in red. at=: names the pieces under those pixels (of the picture as saved)."""
import sys,os,math,numpy as np,numba as nb; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import kit
from PIL import Image
C=dict(paint_green=(.028,.052,.04),paint_black=(.075,.075,.08),smokebox=(.11,.11,.115),cast=(.13,.12,.115),forged=(.17,.16,.15),turned=(.30,.30,.30),ground=(.42,.42,.42),steel=(.2,.2,.205),rail_dirty=(.2,.13,.09),brass=(.36,.25,.10),bronze=(.28,.18,.09),copper=(.26,.14,.09),lagging=(.55,.52,.45),brick=(.38,.17,.1),firebrick=(.52,.38,.24),fire=(1.,.42,.08),coal=(.05,.05,.055),rubber=(.05,.05,.05),hose=(.09,.08,.075),wood=(.27,.15,.07),glass=(.55,.66,.68),gauge_face=(.85,.83,.75),leather=(.14,.075,.04),gold=(.8,.57,.16),red=(.42,.05,.035),white=(.85,.85,.83),soot=(.03,.03,.03),lime=(.6,.58,.52),tube=(.24,.2,.17),face=(.5,.06,.04))
@nb.njit(cache=True,fastmath=True)
def draw(Q,F,Z,I,pid,lo,hi,ax,av,sg,X):
    h,w=Z.shape
    for t in range(len(F)):
        i,j,k=F[t]; ax0,ay0,bx,by,cx,cy=Q[i,0],Q[i,1],Q[j,0],Q[j,1],Q[k,0],Q[k,1]; d=(bx-ax0)*(cy-ay0)-(cx-ax0)*(by-ay0)
        if abs(d)<1e-9: continue
        x0=max(0,int(np.ceil(min(ax0,bx,cx)-.5))); x1=min(w-1,int(np.floor(max(ax0,bx,cx)-.5))); y0=max(0,int(np.ceil(min(ay0,by,cy)-.5))); y1=min(h-1,int(np.floor(max(ay0,by,cy)-.5)))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                px=x+.5; py=y+.5; u=((px-ax0)*(cy-ay0)-(cx-ax0)*(py-ay0))/d; v=((bx-ax0)*(py-ay0)-(px-ax0)*(by-ay0))/d
                if u<-1e-7 or v<-1e-7 or u+v>1.0000001: continue
                z=Q[i,2]+u*(Q[j,2]-Q[i,2])+v*(Q[k,2]-Q[i,2])
                if z<=Z[y,x]: continue
                ok=True
                for a in range(3):
                    p=X[i,a]+u*(X[j,a]-X[i,a])+v*(X[k,a]-X[i,a])
                    if p<lo[a] or p>hi[a] or (a==ax and (p-av)*sg>0): ok=False; break
                if ok: Z[y,x]=z; I[y,x]=pid if d>0 else -pid
@nb.njit(cache=True,parallel=False,fastmath=True)
def shade(Z,I,Z2,M,bias,rad):
    h,w=Z.shape; A=np.ones((h,w),np.float32); S=np.ones((h,w),np.float32); D=((1.,0.),(0.,1.),(-1.,0.),(0.,-1.),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7))
    for y in range(h):
        for x in range(w):
            if I[y,x]==0: continue
            o=0.
            for r in (1.5,4.,9.):
                for dx,dy in D:
                    xx=int(x+dx*r*rad); yy=int(y+dy*r*rad)
                    if 0<=xx<w and 0<=yy<h and I[yy,xx]!=0:
                        q=Z[yy,xx]-Z[y,x]
                        if q>.15: o+=min(1.,q/2.)*(1. if q<14 else .35)
            A[y,x]=max(.22,1-o/24*1.35)
            px=x+.5; py=h-y-.5; a=M[0,0]*px+M[0,1]*py+M[0,2]*Z[y,x]+M[0,3]; b=M[1,0]*px+M[1,1]*py+M[1,2]*Z[y,x]+M[1,3]; c=M[2,0]*px+M[2,1]*py+M[2,2]*Z[y,x]+M[2,3]; n=0; k=0
            for u in range(-1,2):
                for v in range(-1,2):
                    i=int(a)+u; j=int(b)+v
                    if 0<=i<Z2.shape[1] and 0<=j<Z2.shape[0]: k+=1; n+=Z2[j,i]>c+bias
            if k: S[y,x]=1-n/k
    return A,S
def frame(az,el): a,e=math.radians(az),math.radians(el); d=np.array((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))); r=np.array((-math.sin(a),math.cos(a),0.)); return np.stack([r,np.cross(d,r),d])
def picture(out,subs,az=-55,el=12,w=1000,lo=None,hi=None,cut=None,at=()):
    P=kit.load_all(None if subs==['all'] else subs); win=lo is not None; ax,av=(-1,0.) if not cut else ('xyz'.index(cut[0]),float(cut[1])); R=frame(az,el); sg=1. if ax<0 else (1. if R[2,ax]>0 else -1.); L=[]; b0,b1=np.full(3,1e9),np.full(3,-1e9)
    for p in P:
        V=p['V']; a,b=V.min(0),V.max(0); K=np.array([[x,y,z,1] for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])])
        for T in p['T']:
            q=(K@T.T)[:,:3]; q0,q1=q.min(0),q.max(0)
            if win and ((q1<lo).any() or (q0>hi).any()): continue
            if ax>=0 and ((q0[ax]>av) if sg>0 else (q1[ax]<av)): continue
            L.append((p,T)); b0=np.minimum(b0,q0); b1=np.maximum(b1,q1)
    if win: b0,b1=np.maximum(b0,lo),np.minimum(b1,hi)
    if ax>=0: (b1 if sg>0 else b0)[ax]=av
    lo=np.full(3,-1e9) if not win else lo; hi=np.full(3,1e9) if not win else hi; k=np.array([[x,y,z] for x in(b0[0],b1[0]) for y in(b0[1],b1[1]) for z in(b0[2],b1[2])]); c=k@R.T; m0,m1=c.min(0),c.max(0); W=w*2; s=(W-8)/(m1[0]-m0[0]); H=int((m1[1]-m0[1])*s)+8
    if H>W*1.05: s*=W*1.05/H; H=int(W*1.05)
    Z=np.full((H,W),-1e18); I=np.zeros((H,W),np.int32); L2=frame(az+(38 if az>-90 else -38),el+42); c2=k@L2.T; n0,n1=c2.min(0),c2.max(0); s2=2600/max(n1[0]-n0[0],n1[1]-n0[1]); Z2=np.full((int((n1[1]-n0[1])*s2)+2,int((n1[0]-n0[0])*s2)+2),-1e18); I2=np.zeros(Z2.shape,np.int32); nt=0
    for i,(p,T) in enumerate(L):
        X=p['V']@T[:3,:3].T.astype(np.float64)+T[:3,3]; F=p['F']; F=F[:,::-1] if np.linalg.det(T[:3,:3])<0 else F; Q=X@R.T; Q[:,0]=(Q[:,0]-m0[0])*s+4; Q[:,1]=H-((Q[:,1]-m0[1])*s+4); F=F[:,::-1]; draw(Q,F,Z,I,i+1,lo,hi,ax,av,sg,X); nt+=len(F)
        if len(F)<6000 or i%1==0: G=X@L2.T; G[:,:2]=(G[:,:2]-n0[:2])*s2; draw(G,F,Z2,I2,1,lo,hi,ax,av,sg,X)
    B=np.eye(4); B[0,0]=B[1,1]=1/s; B[0,3]=m0[0]-4/s; B[1,3]=m0[1]-4/s; W2=np.eye(4); W2[:3,:3]=R.T; S2=np.eye(4); S2[:3,:3]=L2; D2=np.diag([s2,s2,1,1.]); D2[0,3]=-n0[0]*s2; D2[1,3]=-n0[1]*s2; M=D2@S2@W2@B
    A,S=shade(Z,I,Z2,M,max(.35,2.2/s2),max(1.,w/900)); del Z2,I2; sun=R@L2[2]; up=R@np.array((0,0,1.)); CT=np.array([C.get(p['mat'],(.6,0,.6)) for p,_ in L]+[(0,0,0)],np.float32); MT=np.array([p['mat'] in('turned','ground','steel','brass','bronze','copper','gold') for p,_ in L]+[0]); hv=sun+np.array((0,0,1.)); hv/=np.linalg.norm(hv); OUT=np.zeros((H,W,3),np.uint8)
    for r0 in range(0,H,300):   # in strips, to stay small in memory
        g0,g1=max(0,r0-1),min(H,r0+301); z=np.where(I[g0:g1]==0,0,Z[g0:g1]); ii=I[g0:g1]; h_=g1-g0; yy,xx=np.mgrid[g0:g1,0:W]; pos=np.stack([xx/s,-yy/s,z],-1); gx=np.zeros_like(pos); gy=np.zeros_like(pos); a=pos[:,1:-1]-pos[:,:-2]; b=pos[:,2:]-pos[:,1:-1]; gx[:,1:-1]=np.where(np.abs(a[...,2:])<np.abs(b[...,2:]),a,b); a=pos[1:-1]-pos[:-2]; b=pos[2:]-pos[1:-1]; gy[1:-1]=np.where(np.abs(a[...,2:])<np.abs(b[...,2:]),a,b)
        n=np.cross(gx,-gy); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-12; n*=np.where(n[...,2:]<0,-1,1); col=CT[np.abs(ii)-1]; met=MT[np.abs(ii)-1]; Sg=S[g0:g1]; Ag=A[g0:g1]
        dif=np.clip(n@sun,0,1)*Sg; sky=.55+.45*(n@up); sp=np.clip(n@hv,0,1)**np.where(met,18,40)*Sg; rim=(1-np.clip(n[...,2],0,1))**3
        im=col*(.95*dif+.62*sky*Ag)[...,None]+(np.where(met[...,None],col*1.1,.07)*sp[...,None])+(np.where(met[...,None],col*.35,.035)*(rim*Ag*np.clip(sky,0,1))[...,None])
        if ax>=0: im[ii<0]=np.array(C['face'])*.75
        e=np.zeros((h_,W)); j=np.abs(ii); zz=np.where(ii==0,-1e4,Z[g0:g1])
        for q in(0,1): dz=np.abs(np.diff(zz,axis=q)); sl=(slice(0,-1),slice(None)) if q==0 else (slice(None),slice(0,-1)); e[sl]=np.maximum(e[sl],(np.diff(j,axis=q)!=0)*np.clip(.18+dz/3,0,.6))
        im*=(1-e)[...,None]; bg=np.linspace(.60,.42,H)[g0:g1,None,None]*np.array((1,1.01,1.03)); im=np.where((ii==0)[...,None],bg,im); im=np.clip(1-np.exp(-im*2.1),0,1)**(1/2.2); c0=r0-g0; c1=c0+min(300,H-r0); OUT[r0:r0+c1-c0]=(im[c0:c1]*255).astype(np.uint8)
    g=Image.fromarray(OUT).resize((W//2,H//2),Image.LANCZOS); g.save(out); print(f'{out}: {len(L)} pieces, {nt} triangles, {W//2}x{H//2} px, box {np.round(b0,1).tolist()} {np.round(b1,1).tolist()}')
    for u,v in at:
        t=I[min(H-1,int(v*2)),min(W-1,int(u*2))]
        if t==0: print(f'  at {u}:{v} nothing'); continue
        p=L[abs(t)-1][0]; pt=np.array(((u*2+.5-4)/s+m0[0],(H-v*2-.5-4)/s+m0[1],Z[min(H-1,int(v*2)),min(W-1,int(u*2))]))@R; print(f"  at {u}:{v} {p['sub'] if 'sub' in p else ''} '{p['name']}' {p['mat']} at x {pt[0]:.1f} y {pt[1]:.1f} z {pt[2]:.1f}")
if __name__=='__main__':
    a=[v for v in sys.argv[1:] if '=' not in v]; o=dict(v.split('=',1) for v in sys.argv[1:] if '=' in v); t=lambda q: None if q=='-' else np.array([float(v) for v in q.split(':')])
    picture(a[0],a[1].split(','),float(a[2]) if len(a)>2 else -55,float(a[3]) if len(a)>3 else 12,int(a[4]) if len(a)>4 else 1000,t(a[5]) if len(a)>5 else None,t(a[6]) if len(a)>6 else None,o['cut'].split(':') if 'cut' in o else None,[tuple(float(x) for x in q.split(':')) for q in o['at'].split(',')] if 'at' in o else ())
