"""Find ring (hollow) and disc (filled) markers in a rectified chart by normalised correlation; print candidates and save an overlay."""
import numpy as np
from scipy.ndimage import maximum_filter
from scipy.signal import fftconvolve
def tmpl(kind,r,sy=1.0,w=2.6):
    m=int(r+7); y,x=np.mgrid[-m:m+1,-m:m+1].astype(float); 
    if kind=='tri':
        # upward triangle outline
        P=np.array([(0,-r*1.15),(r*1.1,r*.8),(-r*1.1,r*.8)]); d=np.full(x.shape,1e9)
        for a,b in zip(P,np.roll(P,-1,0)):
            t=np.clip(((x-a[0])*(b-a)[0]+(y-a[1])*(b-a)[1])/((b-a)**2).sum(),0,1)
            d=np.minimum(d,np.hypot(x-a[0]-t*(b-a)[0],y-a[1]-t*(b-a)[1]))
        ink=np.clip(1.5-np.abs(d)/w*2*.75,0,1)
    elif kind=='sq': d=np.maximum(abs(x),abs(y)); ink=np.clip(1.5-np.abs(d-r)/w*1.5,0,1)
    elif kind=='ring': ink=np.clip(1.5-np.abs(np.hypot(x,y)-r)/w*1.5,0,1)
    elif kind=='disc': ink=np.clip(r-np.hypot(x,y)+.5,0,1)
    wgt=(np.hypot(x,y)<r+5).astype(float); return ink,wgt
def ncc(I,kind,r):
    t,w=tmpl(kind,r); n=w.sum(); t=(t-(t*w).sum()/n)*w; f=lambda k:fftconvolve(I,k[::-1,::-1],'same')
    mu=f(w)/n; var=f_sq=fftconvolve(I*I,w[::-1,::-1],'same')/n-mu**2
    return f(t)/np.sqrt(np.maximum(var,1e-3)*n*(t*t).sum())
def find(img,kind,r,th=.6,box=11):
    I=1-img/255.; c=ncc(I,kind,r); pk=(c==maximum_filter(c,box))&(c>th); y,x=np.nonzero(pk)
    return sorted([(int(a),int(b),float(c[b,a])) for a,b in zip(x,y)])
