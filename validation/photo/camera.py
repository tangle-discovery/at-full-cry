"""The camera that took the photograph of No. 1737 in the Railway Age Gazette, Mechanical Edition, July 1914, p. 343, found again from sizes that are printed.
A pinhole camera (place, yaw, tilt, roll, focal length) is fitted together with one more unknown, the place of the tender along the track. Known points, printed sizes only: the three driving axles 83 in apart and 40 in high, two driving wheels on the rail, the top of the far rail, the top of the stack 15 ft above the rail, the top of the smokebox (axis 117.7, outside radius 41), and the tender wheels, whose places among themselves are printed (truck wheelbase 77 in, truck centres 212 in, Locomotive Dictionary 1916, figs 1763 and 1909).
The tender slides as one body, so that an error in its place cannot bend the places read along the engine.
Read again on 24 Dec 2026, level by level in the light gaps between the wheels: (1) the first tender wheel stands at u 894, not 884 as was read before; the wrong reading alone had made the photograph seem to put the tender 7 in further back than the prints; (2) the light edge under the tender is the top of the far rail, not the foot of the near wheels: at the drivers the near feet stand 6 pixels below it. The near tender wheels' feet are lost in the dark, so only their place along the track is used.
Left out since then, because they are our own reckoning and not printed: firebox top, running board, front board.
Everything else was never in the fit, so the photograph can say where it is. Inches: x forward from the main axle, y to the engine's left, z up from the rail.
Pixels are those of photo.png, which fetch_photo.py cuts from the public scan. proj(q, points) -> pixels; solve(u, v, y) -> (x, z) of a pixel in the plane y; spread(u, v, y) -> its uncertainty (one sigma): every known point is left out in turn and the camera fitted again (jackknife), and 2 pixels are added for reading the halftone. It does not contain an error in the assumed plane y, nor paper or lens distortion.   Run it to see what is left over at each point, in pixels (about 3 to the inch)."""
import numpy as np
from scipy.optimize import least_squares
def pm(x,y): return 820+x*.54,160+y*.54
def pt_(x,y): return 60+x*.53,300+y*.53
def pf(x,y): return 1850+x/2,120+y/2
N=None # known: (x,y,z) (u,v) weight   (None = that pixel coordinate not used)
KN=[((0,-37,40),(1887.5,587.5),1),((83,-37,40),(2146,587.5),1),((-83,-37,40),(1637,591),1),((83,-30,0),(2151,709),1),((0,-30,0),(1890,708),1),((184,0,180),(N,149),.7),((160,0,158.7),(N,120+182/2),.7),
((-346.,-30,0),(894,N),.7),((-423.,-30,0),(692.3,N),.7),((-558.,-30,0),(346,N),.7),((-635.,-30,0),(157,N),.7),((-346.,30,0),(952,N),.5),((-423.,30,0),(753.4,N),.5),((-558.,30,0),(420,N),.5),((-635.,30,0),(236.9,N),.5),
((-645.,30,0),(N,699.3),.7),((-500.,30,0),(N,701.3),.7),((-335.,30,0),(N,702.8),.7),((-45.,30,0),(N,702.8),.7),((130.,30,0),(N,702.9),.7)]
W=np.array([k[0] for k in KN],float); U=np.array([[np.nan if a is None else a for a in k[1]] for k in KN],float); G=np.array([k[2] for k in KN])
def proj(q,X):
    cx,cy,cz,yaw,pit,rol,f=q[:7]; X=np.atleast_2d(X)-np.array((cx,cy,cz)); c,s=np.cos(yaw),np.sin(yaw); x=c*X[:,0]-s*X[:,1]; d=s*X[:,0]+c*X[:,1]; z=X[:,2]
    c,s=np.cos(pit),np.sin(pit); d,z=c*d+s*z,-s*d+c*z; u=f*x/d; v=-f*z/d; c,s=np.cos(rol),np.sin(rol); return np.stack([1418+c*u-s*v,394+s*u+c*v],1)
T=W[:,0]<-300; X8=(100,300,50,.1,.05,.02,500,3)          # T: the points that slide with the tender
def res(p,use=slice(None)): X=W.copy(); X[T,0]+=p[7]; return np.nan_to_num((proj(p[:7],X)-U)*G[:,None])[use].ravel()
_r=least_squares(res,(160,-1320,90,-.24,.01,-.01,3950,0),x_scale=X8,loss='soft_l1',f_scale=3); q=_r.x[:7]; SLIDE=_r.x[7]          # SLIDE: how far ahead of its printed place (+) the photograph has the tender
_out=None
def left_out():
    "the camera and slide with each known point left out in turn"
    global _out
    if _out is None: _out=[least_squares(res,_r.x,x_scale=X8,loss='soft_l1',f_scale=3,args=(np.arange(len(W))!=i,)).x for i in range(len(W))]
    return _out
def solve(u,v,y,q=q): return least_squares(lambda a:(proj(q,(a[0],y,a[1]))[0]-np.array((u,v))).ravel(),(0,80)).x
def jack(a): a=np.array(a); n=len(a); return np.sqrt((n-1)/n*((a-a.mean(0))**2).sum(0))
def spread(u,v,y,tender=False):
    a=solve(u,v,y); r=np.abs(solve(u+2,v+2,y)-a); return np.hypot(jack([solve(u,v,y,p[:7])-((p[7],0) if tender else 0) for p in left_out()]),r)
if __name__=='__main__':
    print('camera',np.round(q,3)); print(f'tender {SLIDE:+.1f} +- {jack([p[7] for p in left_out()]):.1f} in along the track from its printed place')
    X=W.copy(); X[T,0]+=SLIDE
    for k,e,p in zip(KN,proj(q,X)-U,left_out()): print(k[0],'left over',np.round(e,1),' without it: tender',round(p[7],1),' camera',np.round(p[:3],0))
    h=least_squares(lambda p:res(np.append(p,0)),q,x_scale=X8[:7],loss='soft_l1',f_scale=3); print(f'tender held at its printed place: cost {h.cost:.1f} against {_r.cost:.1f} free; left over at the near tender wheels',np.round((proj(h.x,W)-U)[7:11,0],1))
