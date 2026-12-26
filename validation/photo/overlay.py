"""overlay.py NAME[:u0:v0:u1:v1] ...   our machine through the camera of the 1914 photograph (camera.py). Writes into out/: NAME_model.png; NAME_edges.png, our edges in red on the photograph; NAME_pair.png, photograph above, machine below.
u0 v0 u1 v1: a window in pixels of photo.png (run fetch_photo.py first). Needs the parts in ../../dense/out."""
import sys; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE+'/../../dense',HERE]; os.makedirs(HERE+'/out',exist_ok=True)
import numpy as np,kit,look; from camera import q; from PIL import Image
ALL=kit.load_all(None); K=2; big=np.full(3,1e9)
cx,cy,cz,yaw,pit,rol,f=q
def P3(X,box,S):
    X=X-np.array((cx,cy,cz)); c,s=np.cos(yaw),np.sin(yaw); x=c*X[:,0]-s*X[:,1]; d=s*X[:,0]+c*X[:,1]; z=X[:,2]
    c,s=np.cos(pit),np.sin(pit); d,z=c*d+s*z,-s*d+c*z; u=f*x/d; v=-f*z/d; c,s=np.cos(rol),np.sin(rol)
    return np.stack([(1418+c*u-s*v-box[0])*S*K,(394+s*u+c*v-box[1])*S*K,-d],1)
def go(a):
    t=a.split(':'); out=HERE+'/out/'+t[0]; box=[float(v) for v in t[1:5]] or [0,0,2836,788]; S=min(4.,1900/(box[2]-box[0])); W=int((box[2]-box[0])*S*K); H=int((box[3]-box[1])*S*K)
    Z=np.full((H,W),-1e18); I=np.zeros((H,W),np.int32); M=[]; i=0
    for p in ALL:
        for T in p['T']:
            X=p['V']@T[:3,:3].T.astype(np.float64)+T[:3,3]; Q=P3(X,box,S)
            if Q[:,0].max()<0 or Q[:,0].min()>W or Q[:,1].max()<0 or Q[:,1].min()>H: continue
            i+=1; M.append(look.C.get(p['mat'],(.5,.5,.5))); look.draw(Q,p['F'],Z,I,i,-big,big,-1,0.,1.,X)
    A=np.abs(I); C=np.array([(0,0,0)]+M,np.float32)
    gy,gx=np.gradient(np.where(A==0,-3000,Z)); k=S*K/ (abs(f)/1900) ; n=np.stack([-gx*3*S*K,gy*3*S*K,np.ones_like(gx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); l=np.array((.45,.75,.5)); l/=np.linalg.norm(l); sh=.35+.85*np.clip(n@l,0,1)
    im=C[A]*sh[...,None]; im=np.clip(1-np.exp(-im*2.1),0,1)**(1/2.2); im[A==0]=.86
    e=np.zeros((H,W),bool); 
    for a in(0,1):
        dA=np.diff(A,axis=a)!=0; dz=np.abs(np.diff(np.where(A==0,-1e4,Z),axis=a)); s_=(slice(0,-1),slice(None)) if a==0 else (slice(None),slice(0,-1)); e[s_]|=dA&(dz>1.5)
    m=Image.fromarray((im*255).astype(np.uint8)).resize((W//K,H//K),Image.LANCZOS); m.save(out+'_model.png')
    ph=Image.open(HERE+'/photo.png').crop([int(v) for v in box]).resize((W//K,H//K),Image.LANCZOS).convert('RGB')
    ea=np.asarray(Image.fromarray((e*255).astype(np.uint8)).resize((W//K,H//K),Image.BOX)).astype(float)/255; pa=np.asarray(ph).astype(float); a=np.clip(ea*1.6,0,1)[...,None]; Image.fromarray((pa*(1-a)+np.array((255,30,20))*a).astype(np.uint8)).save(out+'_edges.png')
    t=Image.new('RGB',(W//K,2*(H//K)+4),(255,255,255)); t.paste(ph,(0,0)); t.paste(m,(0,H//K+4)); t.save(out+'_pair.png'); print(out,len(M),'pieces')
    sys.stdout.flush()
for a in sys.argv[1:]: go(a)
