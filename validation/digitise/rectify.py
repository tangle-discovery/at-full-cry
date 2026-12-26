"""Rectify a scanned chart using its own printed gridlines.
fig = dict(img, x=[(value, px_top, px_bottom)...two anchors], ...) anchors are rough page pixels (1464-wide view);
every gridline is then found in 9 bands and a bilinear map (value -> scan pixel) is least-squares fitted."""
import numpy as np, sys, json, os
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter1d
S=2.56
def lines(im,axis,vals,p0,p1,v0,v1,span,tol):
    """axis 'x': vertical lines at vals; position p linear from (v0,p0) to (v1,p1); span=(lo,hi) along the line."""
    out=[]
    for v in vals:
        p=p0+(v-v0)*(p1-p0)/(v1-v0)
        for b in np.linspace(span[0],span[1],10)[:-1]:
            h=(span[1]-span[0])/9
            a,c=int(b),int(b+h); q0,q1=int(p-tol),int(p+tol)
            blk=im[a:c,q0:q1] if axis=='x' else im[q0:q1,a:c].T
            prof=gaussian_filter1d(255-np.median(blk,axis=0),1.2)
            k=int(prof.argmax())
            if prof[k]-np.median(prof)<25 or k in(0,len(prof)-1): continue
            out.append((v,(a+c)/2,q0+k))
    return np.array(out,float)
def fit(L,n=6):
    v,s,p=L.T; keep=np.ones(len(v),bool)
    A=np.c_[np.ones_like(v),v,s,v*s,v*v,s*s]
    sc=np.abs(A).max(0); 
    for _ in range(n):
        c=np.linalg.lstsq(A[keep]/sc,p[keep],rcond=None)[0]; r=p-A/sc@c
        sd=max(r[keep].std(),.6); keep=np.abs(r)<2.5*sd
    return c/sc,r[keep].std(),keep.sum(),len(v)
def rectify(f,W=1500):
    im=np.array(Image.open(os.path.expanduser('~/src/img/'+f['img'])).convert('L')).astype(float)
    (xa,pa),(xb,pb)=f['x']; (ya,qa),(yb,qb)=f['y']; pa,pb,qa,qb=[k*S for k in(pa,pb,qa,qb)]
    xs=np.arange(f['xr'][0],f['xr'][1]+1e-9,f['dx']); ys=np.arange(f['yr'][0],f['yr'][1]+1e-9,f['dy'])
    X=lambda v:pa+(v-xa)*(pb-pa)/(xb-xa); Y=lambda v:qa+(v-ya)*(qb-qa)/(yb-ya)
    ty=.35*min(abs(Y(ys[1])-Y(ys[0])),60); tx=.35*min(abs(X(xs[1])-X(xs[0])),60)
    Lx=lines(im,'x',xs,pa,pb,xa,xb,sorted((Y(ys[0]),Y(ys[-1]))),tx)
    Ly=lines(im,'y',ys,qa,qb,ya,yb,sorted((X(xs[0]),X(xs[-1]))),ty)
    cx,sx,nx,mx=fit(Lx); cy,sy,ny,my=fit(Ly)
    H=int(W*abs(Y(ys[-1])-Y(ys[0]))/abs(X(xs[-1])-X(xs[0])))
    u=np.linspace(xs[0],xs[-1],W); w=np.linspace(ys[-1],ys[0],H); U,V=np.meshgrid(u,w)
    px,py=X(U),Y(V)
    ev=lambda c,v,s:c[0]+c[1]*v+c[2]*s+c[3]*v*s+c[4]*v*v+c[5]*s*s
    for _ in range(6): px,py=ev(cx,U,py),ev(cy,V,px)
    R=map_coordinates(im,[py,px],order=1)
    mpx=abs(X(1)-X(0)); mpy=abs(Y(1)-Y(0))
    info=dict(grid_sd_x=sx/mpx,grid_sd_y=sy/mpy,lines_used=[int(nx),mx,int(ny),my],px_per_x=mpx,px_per_y=mpy,W=W,H=H)
    return R.clip(0,255).astype('uint8'),info
