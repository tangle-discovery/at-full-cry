"""The parts kit. Every piece is a closed solid (manifold3d). Inches. Axes: x forward, y to the engine's LEFT, z up; rail top z=0; main (second) driving axle at x=0, z=40.
The camera looks from the RIGHT side, so y<0 is the near side.

    from kit import *; import layout as L
    S=Sub('brakes')
    S.add('main reservoir','paint_black', cyl(20,96,'x',c=.4)-cyl(19.4,95.2,'x'), at=[P(-60,-48,66)], both=True)      # one solid, many places; both=True: also mirrored to the left side
    S.bolts('hanger bolt', .75, [face(x,-48,70,(0,0,1)) for x in(-90,-60,-30)], grip=1.5)                              # head, shank, nut: separate pieces
    S.save()

Local frames: every solid is made about the origin and placed by 4x4 matrices. P(x,y,z,rx,ry,rz) turns about x, then y, then z (degrees), then moves. face(x,y,z,n,spin) puts local +z along n: for anything that sits on a surface (bolt heads, rivets, flanges, plugs).
Moving parts: give node='mainrod_R' and build in that part's own frame: origin at its pivot (layout.NODES), axes x along the rod at rest, y left, z up, in inches. S.pair(..., node='mainrod') makes the right one and the mirrored left one.
A script writes dense/raw/<sub>.npz: shapes as drawn, bolts through undrilled plates. fitup.py drills them by joints.json and writes dense/out/<sub>.npz, which every picture, page, list and test reads. A script run by hand calls fitup.py itself at the end; under make.py that happens once, after the last script. In a script load_all() reads dense/raw.
File format (read by load_all with numpy alone, also inside Blender): meta = json list of {name,mat,node,cut,tag,n,tri}; V{i} float32 (nv,3); F{i} int32 (nf,3); T{i} float32 (n,4,4), already in the engine frame at the photograph's pose; K{i} int32 (n), only in dense/out: the number of each place among the pieces of that name (the k of sub/name#k), because drilling can part the places of one solid into several solids.
"""
import json, math, os, sys, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'out'); RAW=os.path.join(HERE,'raw'); PI=math.pi; _BUILDER=False
if os.environ.get('MAKE_READS'):   # make.py builds a section again when one it read has changed, so every solid file a script opens is written down
    def _reads(e,a,_on=[1]):
        if e=='open' and _on and isinstance(a[0],str) and a[0].endswith('.npz') and os.path.dirname(os.path.abspath(a[0]))==RAW and 'w' not in str(a[1]) and 'x' not in str(a[1]):
            _on.clear(); open(os.environ['MAKE_READS'],'a').write(os.path.basename(a[0])[:-4]+'\n'); _on.append(1)
    import sys as _s; _s.addaudithook(_reads)
try:
    import manifold3d as m3; M=m3.Manifold; CS=m3.CrossSection
except ImportError: m3=M=CS=None
# ------------------------------------------------------------------ placing
def _R(ax,deg):
    c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); R=np.eye(4); i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax]; R[i,i]=R[j,j]=c; R[i,j]=-s; R[j,i]=s; return R
def P(x=0,y=0,z=0,rx=0,ry=0,rz=0): T=_R('z',rz)@_R('y',ry)@_R('x',rx); T[:3,3]=(x,y,z); return T
def face(x,y,z,n=(0,0,1),spin=0):
    n=np.array(n,float); n/=np.linalg.norm(n); a=np.array((0,0,1.) if abs(n[2])<.9 else (1.,0,0)); u=np.cross(a,n); u/=np.linalg.norm(u); v=np.cross(n,u); T=np.eye(4); T[:3,0]=u; T[:3,1]=v; T[:3,2]=n; T[:3,3]=(x,y,z); return T@_R('z',spin)
def circle(n,r,c=(0,0,0),nrm=(0,0,1),start=0,spin=0):
    "n placements on a bolt circle of radius r about c, standing on the plane with normal nrm"
    B=face(*c,nrm); return [B@P(r*math.cos(math.radians(start+360*i/n)),r*math.sin(math.radians(start+360*i/n)),0,rz=start+360*i/n+spin) for i in range(n)]
def row(p,q,n,nrm=(0,0,1),spin=0): "n placements evenly from p to q"; p,q=np.array(p,float),np.array(q,float); return [face(*(p+(q-p)*(i/(n-1) if n>1 else .5)),nrm,spin) for i in range(n)]
def ring_x(x,cy,cz,r,a0,a1,n,spin=0): "n placements round a barrel whose axis runs along x, from angle a0 to a1 (degrees; 0 = left side +y, 90 = top, 180 = right side), normal outward"; return [face(x,cy+r*math.cos(t),cz+r*math.sin(t),(0,math.cos(t),math.sin(t)),spin) for t in np.radians(np.linspace(a0,a1,n))]
def mir(T): return np.diag([1.,-1.,1.,1.])@T
# ------------------------------------------------------------------ solids, centred on the origin unless told
def seg(d): return int(np.clip(round(8*math.sqrt(max(d,.05))),10,160))
def turn(s,axis):
    "a solid made along z, laid along another axis (+z goes to the axis named; '-x' and so on point the other way)"
    sg=-1 if axis[0]=='-' else 1; a=axis[-1]; s=s if sg>0 else s.rotate((180,0,0)); return s if a=='z' else s.rotate((0,90,0)) if a=='x' else s.rotate((-90,0,0))
def move(s,x=0,y=0,z=0): return s.translate((x,y,z))
def rot(s,rx=0,ry=0,rz=0): return s.rotate((rx,ry,rz))
def box(x,y,z,c=.06,at=(0,0,0)):
    "block with all edges broken by c"
    c=min(c,.24*min(x,y,z)); 
    if c<=0: return M.cube((x,y,z),True).translate(at)
    return M.batch_hull([M.cube((x-2*c,y-2*c,z),True),M.cube((x-2*c,y,z-2*c),True),M.cube((x,y-2*c,z-2*c),True)]).translate(at)
def rev(profile,axis='z',n=None):
    "solid of revolution. profile: closed list of (radius, height along the axis)"
    p=np.array(profile,float); a=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if a>0 else p[::-1]; return turn(CS([p.tolist()]).revolve(n or seg(2*p[:,0].max())),axis)
def cyl(d,l,axis='z',c=None,n=None,at=(0,0,0)):
    c=min(.06 if c is None else c,.2*d,.24*l); r=d/2; return rev([(0,-l/2),(r-c,-l/2),(r,-l/2+c),(r,l/2-c),(r-c,l/2),(0,l/2)] if c>0 else [(0,-l/2),(r,-l/2),(r,l/2),(0,l/2)],axis,n or seg(d)).translate(at)
def tube(od,id_,l,axis='z',c=.03,n=None,at=(0,0,0)):
    r,i=od/2,id_/2; c=min(c,.24*(r-i),.24*l); return rev([(i,-l/2+c),(i+c,-l/2),(r-c,-l/2),(r,-l/2+c),(r,l/2-c),(r-c,l/2),(i+c,l/2),(i,l/2-c)],axis,n or seg(od)).translate(at)
def cone(d0,d1,l,axis='z',n=None): return turn(M.cylinder(l,d0/2,d1/2,n or seg(max(d0,d1)),True),axis)
def ball(d,n=None): return M.sphere(d/2,n or seg(d))
def dome(d,h,axis='z'): "spherical cap, flat side at the origin"; R=(d*d/4+h*h)/(2*h); a=np.linspace(0,math.asin(min(1,d/2/R)) if h<=d/2 else PI-math.asin(min(1,d/2/R)),8); return rev([(R*math.sin(t),R*math.cos(t)-R+h) for t in a][::-1]+[(0,0)],axis)
def ext(poly,h,axis='z',holes=(),c=0):
    """a plate of thickness h, centred, cut to an outline. poly: points in the plane across the axis: axis 'z' (x,y); 'y' (x,z); 'x' (y,z). holes: list of (u,v,d). c: broken edge"""
    s=CS.non_zero([list(map(tuple,poly))]) if not isinstance(poly,CS) else poly
    if holes: s=s-CS.batch_boolean([CS.circle(d/2,seg(d)).translate((u,v)) for u,v,d in holes],m3.OpType.Add)
    if c>0: b=s.offset(-c,m3.JoinType.Miter); a=M.extrude(s,h-2*c).translate((0,0,-h/2+c))+M.extrude(b,h).translate((0,0,-h/2))
    else: a=M.extrude(s,h).translate((0,0,-h/2))
    return a if axis=='z' else a.transform([[1,0,0,0],[0,0,-1,0],[0,1,0,0]]) if axis=='y' else a.transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])
def outline(points,r=0,n=6):
    "round the corners of a polygon: points (x,y) or (x,y,r) -> list for ext()"
    o=[]; k=len(points)
    for i in range(k):
        p,a,b=(np.array(points[j%k][:2],float) for j in(i,i-1,i+1)); q=points[i][2] if len(points[i])>2 else r; u,v=a-p,b-p; lu,lv=np.linalg.norm(u),np.linalg.norm(v); u/=lu; v/=lv; cs=float(np.clip(u@v,-1,1)); th=math.acos(cs)
        if q<=0 or th>PI-.02: o.append(tuple(p)); continue
        d=min(q/math.tan(th/2),.49*lu,.49*lv); q=d*math.tan(th/2); m=(u+v)/np.linalg.norm(u+v); c=p+m*(q/math.sin(th/2)); s=p+u*d-c; e=p+v*d-c; a0=math.atan2(s[1],s[0]); da=(math.atan2(e[1],e[0])-a0+PI)%(2*PI)-PI; o+=[tuple(c+q*np.array((math.cos(a0+da*t),math.sin(a0+da*t)))) for t in np.linspace(0,1,n)]
    return o
def bar(p,q,ro,ri=None): "outline of a link with round ends: p,q (u,v), radii at each end"; p,q=np.array(p,float),np.array(q,float); ri=ri or ro; t=math.atan2(*(q-p)[::-1]); L_=np.linalg.norm(q-p); b=math.acos((ro-ri)/L_); f=lambda c,r,a,e: [(c[0]+r*math.cos(x),c[1]+r*math.sin(x)) for x in np.linspace(a,e,14)]; return f(p,ro,t+b,t+2*PI-b)+f(q,ri,t-b,t+b)
# ------------------------------------------------------------------ pipes and other things drawn along a path
def path(pts,r=0,step=12):
    "polyline with its corners bent to radius r"
    P_=[np.array(p,float) for p in pts]; o=[P_[0]]
    for i in range(1,len(P_)-1):
        p,a,b=P_[i],P_[i-1],P_[i+1]; u,v=a-p,b-p; lu,lv=np.linalg.norm(u),np.linalg.norm(v)
        if lu<1e-6 or lv<1e-6: continue
        u/=lu; v/=lv; th=math.acos(float(np.clip(u@v,-1,1)))
        if r<=0 or th>PI-.02: o.append(p); continue
        d=min(r/math.tan(th/2),.49*lu,.49*lv); q=d*math.tan(th/2); m=u+v; m/=np.linalg.norm(m); c=p+m*(q/math.sin(th/2)); s,e=p+u*d-c,p+v*d-c; w=PI-th; n=max(3,int(math.degrees(w)/step)); o+=[c+(s*math.sin((1-t)*w)+e*math.sin(t*w))/math.sin(w) for t in np.linspace(0,1,n)]
    o.append(P_[-1]); return [o[0]]+[b for a,b in zip(o,o[1:]) if np.linalg.norm(b-a)>1e-4]
def sweep(section,pts,twist=0):
    "a convex section [(u,v)] carried along a path (list of points); ends closed"
    X=np.array(pts,float); T=np.diff(X,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; t=np.vstack([T[:1],(T[:-1]+T[1:]),T[-1:]]); t/=np.linalg.norm(t,axis=1)[:,None]; a=np.array((0,0,1.)) if abs(t[0][2])<.9 else np.array((0,1.,0)); u=np.cross(a,t[0]); u/=np.linalg.norm(u); s=np.array(section,float); ar=np.sum(s[:,0]*np.roll(s[:,1],-1)-np.roll(s[:,0],-1)*s[:,1]); s=s if ar>0 else s[::-1]; k=len(s); V=[]
    for i in range(len(X)):
        u=u-(u@t[i])*t[i]; u/=np.linalg.norm(u); v=np.cross(t[i],u); f=1.
        if 0<i<len(X)-1: f=1/max(.5,float(t[i]@T[i])) # keep the bore through a corner
        V.append(X[i]+np.outer(s[:,0],u)+np.outer(s[:,1],v))
    n=len(X); V=np.vstack(V+[X[:1],X[-1:]]); F=[]
    for i in range(n-1):
        for j in range(k): a_,b_=i*k+j,i*k+(j+1)%k; F+=[(a_,b_,b_+k),(a_,b_+k,a_+k)]
    for j in range(k): F+=[(n*k,(j+1)%k,j),(n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k)]
    return M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=np.array(F,np.uint32)))
def pipe(pts,od,r=None,n=None): "round pipe along points, bent to centreline radius r (default 3 diameters)"; k=n or int(np.clip(6+5*math.sqrt(od),8,28)); return sweep([(od/2*math.cos(a),od/2*math.sin(a)) for a in np.linspace(0,2*PI,k,endpoint=False)],path(pts,3*od if r is None else r))
def coil(d,wire,turns,h,n=18,axis='z'): "coil spring, mean diameter d, free height h, ends closed flat"; k=int(turns*n)+1; a=np.linspace(0,2*PI*turns,k); t=np.linspace(0,1,k); z=wire/2+(h-wire)*np.clip((t*turns-.75)/(turns-1.5),0,1); return turn(sweep([(wire/2*math.cos(b),wire/2*math.sin(b)) for b in np.linspace(0,2*PI,10,endpoint=False)],np.c_[d/2*np.cos(a),d/2*np.sin(a),z]),axis)
def chain(p,q,link=1.6,wire=.25,sag=2.): "placements for chainlink() hanging from p to q"; p,q=np.array(p,float),np.array(q,float); n=max(2,int(np.linalg.norm(q-p)/(link-2*wire*1.05))); o=[]; f=lambda t: p+(q-p)*t-np.array((0,0,4*sag*t*(1-t))); return [face(*f((i+.5)/n),f((i+1)/n)-f(i/n),spin=90*(i%2)) for i in range(n)]
def chainlink(link=1.6,wire=.25): w=.6*link/2; h=link/2; p=path([(0,-0,-h+wire/2),(w-wire/2,0,-h+wire/2),(w-wire/2,0,h-wire/2),(-w+wire/2,0,h-wire/2),(-w+wire/2,0,-h+wire/2),(0,0,-h+wire/2)],w*.8); return sweep([(wire/2*math.cos(b),wire/2*math.sin(b)) for b in np.linspace(0,2*PI,8,endpoint=False)],p)
# ------------------------------------------------------------------ fastenings: bearing face at z=0, head toward +z
def _hex(af,h,c=True,k=6): s=M.extrude(CS([[(af/2/math.cos(PI/k)*math.cos(2*PI*(i+.5)/k),af/2/math.cos(PI/k)*math.sin(2*PI*(i+.5)/k)) for i in range(k)]]),h); return s^rev([(0,0),(af*.72,0),(af*.72,h-.16*af),(af*.46,h),(0,h)],n=24) if c else s
AF=lambda d:1.5*d+.125
def head(d,square=False): "bolt head"; return _hex(AF(d),.66*d+.06,k=4 if square else 6)
def nut(d,square=False): return _hex(AF(d),d,k=4 if square else 6)-cyl(d,3*d,c=0)
def shank(d,l,proud=None): "the bolt's body from z=0 down to -l, rounded point"; return rev([(0,0),(d/2,0),(d/2,-l+.12*d),(d*.34,-l),(0,-l)])
def stud(d,up,down=1.): "stud end standing up from z=0, rounded top"; return rev([(0,-down),(d/2,-down),(d/2,up-.14*d),(d*.33,up),(0,up)])
def washer(d,t=None): return tube(2.1*d+.1,1.08*d,t or .12*d+.03,c=.02).translate((0,0,(t or .12*d+.03)/2))
def castle(d): s=nut(d); a=AF(d); return M.batch_boolean([s]+[M.cube((2*a,.22*d,.5*d),True).rotate((0,0,60*i)).translate((0,0,1.0*d)) for i in range(3)],m3.OpType.Subtract)
def cotter(d=.16,l=1.4):
    "split pin along y through a stud at height 0: one half-round wire folded flat to flat, eye at +y. Both legs together make a round of .95 d for a hole of d (.95 is assumed). The leg at +z turns 60 degrees outward from y=-.45 l on; laid straight it is as long as the other, to y=-.55 l"
    r=.475*d; a=np.linspace(0,PI,13); h=[(r*math.cos(t),r*math.sin(t)) for t in a]; y0,y1,e,c=-.45*l,.35*l,.1*l,.35*l+d; A=PI/3; g=.42*r; R=max(1.12*r,min(2.6*r,e/A+g)); A=min(A,e/(R-g)); k=8
    def bend(p):
        t=y0-p[1]
        if t<=0: return tuple(p)
        f=min(A,t/(R-g)); s=t-f*(R-g); return (p[0],y0-(R-p[2])*math.sin(f)-s*math.cos(f),R-(R-p[2])*math.cos(f)+s*math.sin(f))
    up=lambda n,q: M.extrude(CS([h]),q,n).rotate((90,0,0))                                  # half round on z=0, from y=0 down to -q
    bent=up(k,e).translate((0,y0,0)).warp(bend)
    eye=turn(CS([[(1.15*d-r+v,-u) for u,v in h]]).revolve(28),'x').translate((0,c,0))             # the same half round, flat inward
    return M.batch_boolean([bent,up(0,.8*l+.1*d).translate((0,y1+.1*d,0)),up(0,.9*l+.1*d).rotate((0,180,0)).translate((0,y1+.1*d,0)),eye],m3.OpType.Add)
def rivet(d,flat=False): "snap head, flat side at z=0"; return dome(1.65*d,.62*d) if not flat else cone(1.7*d,1.3*d,.3*d).translate((0,0,.15*d))
def taperpin(d,l): return rev([(0,-l/2),(d*.44,-l/2),(d*.5,l/2-.06),(d*.42,l/2),(0,l/2)])
# ------------------------------------------------------------------ pipe fittings and small brass, each a dict {piece: (material, solid)}, along local z
def union(od,mat='brass'): "pipe union: two shouldered ends and the hexagon ring"; return {'union ring':(mat,_hex(1.75*od+.3,.9*od+.25).translate((0,0,-.45*od))),'union tail':(mat,rev([(od/2-.02,-1.3*od),(.62*od+.06,-1.25*od),(.72*od+.08,-.5*od),(od/2-.02,-.45*od)])),'union spud':(mat,_hex(1.45*od+.2,.55*od).translate((0,0,.55*od+.2)))}
def flange(od,pipe_od,t=.75,bolts=0,bc=None,bd=.75): s=rev([(pipe_od/2-.05,0),(od/2-.08,0),(od/2,.08),(od/2,t-.08),(od/2-.08,t),(pipe_od/2+.35,t),(pipe_od/2+.12,t+.45),(pipe_od/2-.05,t+.45)]); return s if not bolts else s-M.batch_boolean([cyl(bd+.06,4*t,c=0).translate((bc/2*math.cos(2*PI*i/bolts),bc/2*math.sin(2*PI*i/bolts),0)) for i in range(bolts)],m3.OpType.Add)
def globe(s=1.,mat='brass'):
    "globe valve for pipe size s, pipe along x, stem up z"; b=ball(2.1*s+.4)+cyl(1.5*s+.3,3.2*s+.6,'x')+turn(_hex(1.7*s+.35,.5*s),'x').translate((1.35*s+.1,0,0))+turn(_hex(1.7*s+.35,.5*s),'-x').translate((-1.35*s-.1,0,0))+cyl(1.35*s+.3,1.6*s).translate((0,0,1.2*s)); h=3.6*s+.6; w=3.0*s+.8
    return {'valve body':(mat,b),'valve bonnet':(mat,_hex(1.6*s+.35,.7*s+.1).translate((0,0,1.9*s))),'gland nut':(mat,_hex(1.05*s+.25,.55*s).translate((0,0,2.65*s))),'valve stem':('turned',cyl(.35*s+.12,2.2*s).translate((0,0,2.9*s))),'handwheel':('paint_black',(turn(rev([(w/2-.32*s,-.16*s),(w/2-.12*s,-.2*s),(w/2,0),(w/2-.12*s,.2*s),(w/2-.32*s,.16*s)]),'z')+box(w-.4*s,.3*s,.18*s,.03)+box(.3*s,w-.4*s,.18*s,.03)+cyl(.9*s,.36*s)).translate((0,0,h))),'wheel nut':('steel',nut(.3*s+.1).translate((0,0,h+.18*s)))}
def cock(s=.75,mat='brass'): "plug cock, pipe along x, handle along x"; return {'cock body':(mat,cyl(1.6*s,2.0*s)+cyl(1.35*s,3.4*s,'x')+turn(_hex(1.7*s,.5*s),'x').translate((1.2*s,0,0))+turn(_hex(1.7*s,.5*s),'-x').translate((-1.2*s,0,0))),'cock plug':(mat,cyl(1.0*s,.5*s).translate((0,0,1.2*s))+box(.5*s,.5*s,.5*s,.03).translate((0,0,1.6*s))),'cock handle':('steel',ext(bar((0,0),(3.6*s,0),.45*s,.28*s),.22*s).translate((0,0,1.75*s))),'cock nut':(mat,nut(.45*s).translate((0,0,-1.45*s)))}
def clip(od,w=.9,t=.16,mat='steel'): "pipe strap for a pipe along local x lying on the plane z=0: strap and its two bolts"; a=outline([(-od/2-.95,0),(od/2+.95,0),(od/2+.95,t),(od/2+t,t),(od/2+t,od/2)],0); arc=[((od/2+t)*math.cos(x),od/2+(od/2+t)*math.sin(x)) for x in np.linspace(0,PI,14)]; s=ext([(od/2+.95,0),(od/2+.95,t),(od/2+t,t)]+arc+[(-od/2-t,t),(-od/2-.95,t),(-od/2-.95,0)],w,'x')-cyl(od,3*w,'x',c=0).translate((0,0,od/2)); b=M.batch_boolean([(head(.375)+shank(.375,.6)).translate((0,y,t)) for y in(-od/2-.55,od/2+.55)],m3.OpType.Add); return {'pipe strap':(mat,s),'strap bolts':(mat,b)}
def oilcup(s=1.,mat='brass'): "grease or oil cup standing on z=0"; return {'cup':(mat,_hex(1.0*s,.35*s)+rev([(0,.3*s),(.36*s,.3*s),(.62*s,.62*s),(.62*s,1.35*s),(0,1.35*s)])),'cup lid':(mat,rev([(0,1.36*s),(.68*s,1.36*s),(.68*s,1.5*s),(.42*s,1.68*s),(0,1.72*s)])+cyl(.22*s,.3*s).translate((0,0,1.8*s)))}
def washout(d=2.25): "washout plug: square head on a tapered brass plug, in its sleeve ring"; return {'washout sleeve':('brass',rev([(d*.42,0),(d*.78,0),(d*.74,.42),(d*.42,.42)])),'washout plug':('brass',rev([(0,.2),(d*.45,.2),(d*.47,.62),(0,.62)])+box(.95,.95,1.0,.08).translate((0,0,1.05)))}
# ------------------------------------------------------------------ lettering
_FONT={}
def text(s,h,t=.1,font='droid_serif_bold',gap=0,plane='right'):
    "raised letters, height h, thickness t, centred. plane 'right' reads from the right side (y<0), 'left' from the left, 'front' from ahead, 'top' flat on z=0. fonts: droid_serif_bold, helvetiker_bold, gentilis_bold, optimer_bold"
    if font not in _FONT: import glob; f=glob.glob(HERE+'/fonts/'+font+'.typeface.json') or glob.glob(HERE+'/../page/node_modules/three/examples/fonts/**/'+font+'.typeface.json',recursive=True); _FONT[font]=json.load(open(f[0]))
    F=_FONT[font]; x=0; C=[]
    for ch in s:
        g=F['glyphs'].get(ch) or F['glyphs']['?']; o=(g.get('o') or '').split(); i=0; cur=[]; cs=[]
        while i<len(o):
            c=o[i]; i+=1
            if c=='m':
                if cur: cs.append(cur)
                cur=[(float(o[i]),float(o[i+1]))]; i+=2
            elif c=='l': cur.append((float(o[i]),float(o[i+1]))); i+=2
            elif c=='q': e,q=np.array((float(o[i]),float(o[i+1]))),np.array((float(o[i+2]),float(o[i+3]))); a=np.array(cur[-1]); cur+=[tuple((1-u)**2*a+2*u*(1-u)*q+u*u*e) for u in(.25,.5,.75,1)]; i+=4
            elif c=='b': e,q,r=[np.array((float(o[i+2*k]),float(o[i+2*k+1]))) for k in range(3)]; a=np.array(cur[-1]); cur+=[tuple((1-u)**3*a+3*u*(1-u)**2*q+3*u*u*(1-u)*r+u**3*e) for u in(.2,.4,.6,.8,1)]; i+=6
        if cur: cs.append(cur)
        if cs: C.append(CS.even_odd([[(a,b) for a,b in c] for c in cs]).translate((x,0)))
        x+=g['ha']+gap*F['resolution']/h if gap else g['ha']
    A=CS.batch_boolean(C,m3.OpType.Add); b=A.bounds(); ref=CS([[(0,0),(1,0),(1,1)]]); cap=F['glyphs']['H']['o'].split(); H=max(float(v) for v in cap[2::3]) if 0 else (b[3]-b[1]); k=h/H; A=A.translate((-(b[0]+b[2])/2,-(b[1]+b[3])/2)).scale((k,k)); s=M.extrude(A,t).translate((0,0,-t/2))
    return s if plane=='top' else s.transform([[1,0,0,0],[0,0,-1,0],[0,1,0,0]]) if plane=='right' else s.transform([[-1,0,0,0],[0,0,1,0],[0,1,0,0]]) if plane=='left' else s.transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])
# ------------------------------------------------------------------ old solids, to keep or to measure
def old(node,mat=None):
    "the present CAD solids of one node, in that node's own frame: list of (material, solid, volume), split into single bodies. python -c \"from kit import *; print(old_names())\""
    import layout as L; Z=np.load(L.HERE+'/old.npz'); d=json.loads(str(Z['meta'])); o=[]
    for i,p in enumerate(d):
        if p['node']!=node or (mat and p['material']!=mat): continue
        V=Z[f'V{i}'].astype(float); F=Z[f'F{i}']
        T=np.linalg.inv(L.rest(node)) if node in L.NODES else np.eye(4); V=V@T[:3,:3].T+T[:3,3]; s=M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=F.astype(np.uint32)))
        if s.is_empty() and nf: print('   old',node,p['material'],'is not closed:',s.status()); continue
        o+=[(p['material'],q,q.volume()) for q in s.decompose()]
    return o
def old_names(): d=json.loads(str(np.load(os.path.dirname(os.path.abspath(__file__))+'/old.npz')['meta'])); return sorted({(p['node'],p['material']) for p in d})
# ------------------------------------------------------------------ a subsystem
MATS='paint_green paint_black smokebox cast forged turned ground steel rail_dirty brass bronze copper lagging brick firebrick fire coal rubber hose wood glass gauge_face leather gold red white soot lime tube'.split()
_HELD=[]
def _turn():
    "wait for one of the three short building places on this small machine (slot.py) and keep it until the script ends"
    if _HELD or os.environ.get('SLOT_HELD'): return
    import slot,atexit; c=slot.slot('build'); c.__enter__(); _HELD.append(c); os.environ['SLOT_HELD']='1'; atexit.register(lambda: c.__exit__(None,None,None))
class Sub:
    def __init__(s,name): global _BUILDER; _BUILDER=True; s.name=name; s.p=[]; _turn()
    def add(s,name,mat,solid,at=None,node=None,both=False,cut=True,tag='assumed'):
        """name: what a railroad man would call it. mat: one of MATS. at: list of 4x4 (default: where it was made). both: add the mirror image for the left side.
        cut: False = stays whole in the cutaway though it stands on the near side (rods, wheels, cab side do). tag: 'printed', 'scaled', 'calculated' or 'assumed' for its size"""
        assert mat in MATS,mat; import layout as L
        if solid.is_empty() or solid.status()!=m3.Error.NoError: print(f'  !! {s.name}: {name} is empty or not closed: {solid.status()}'); return
        at=[np.eye(4)] if at is None else [at] if isinstance(at,np.ndarray) and at.ndim==2 else list(at); at=at+[mir(t) for t in at] if both else at; N_=L.pose(node) if node else np.eye(4); T=np.array([N_@t for t in at],np.float32); g=solid.to_mesh(); s.p.append(dict(name=name,mat=mat,node=node or '',cut=bool(cut),tag=tag,V=np.array(g.vert_properties[:,:3],np.float32),F=np.array(g.tri_verts,np.int32),T=T))
    def pair(s,name,mat,solid,node,at=None,**k):
        "a moving part of the right side in its own frame, and its mirror image on the left: node='mainrod' gives mainrod_R and mainrod_L"
        at=[np.eye(4)] if at is None else [at] if isinstance(at,np.ndarray) and at.ndim==2 else list(at); s.add(name,mat,solid,at,node+'_R',**k); s.add(name,mat,solid,[mir(t) for t in at],node+'_L',**k)
    def kit(s,pieces,at,prefix='',mats=None,**k):
        "a fitting from the kit (a dict of pieces) at each place"
        for n,(m,q) in pieces.items(): s.add((prefix+' ' if prefix else '')+n,(mats or {}).get(n,m),q,at,**k)
    def bolts(s,name,d,at,grip,mat='steel',nuts=True,square=False,wash=False,**k):
        "through bolts: heads on the plane z=0 of each place, pointing out; nut and thread end on the far side of the grip"
        s.add(name,mat,head(d,square)+shank(d,grip+1.35*d),at,**k)
        if nuts: B=[t@P(0,0,-grip,180) for t in(at if isinstance(at,list) else [at])]; s.add(name+' nut',mat,nut(d,square),B,**k)
    def studs(s,name,d,at,mat='steel',up=None,**k): "studs with nuts standing on the plane z=0 (covers, flanges)"; s.add(name+' stud',mat,stud(d,up or 1.3*d,1.),at,**k); s.add(name+' nut',mat,nut(d),at,**k)
    def save(s):
        n=sum(len(p['T']) for p in s.p); t=sum(len(p['F']) for p in s.p); u=sum(len(p['F'])*len(p['T']) for p in s.p); D=RAW if OUT==os.path.join(HERE,'out') else OUT
        if D==RAW:
            import layout as L; assert s.name in L.SUBS, f'{s.name} is not a section of the engine: a test build goes to a folder of its own (set kit.OUT), never among the shared parts'
        os.makedirs(D,exist_ok=True); f=os.path.join(D,s.name+'.npz'); d={'meta':np.array(json.dumps([dict(name=p['name'],mat=p['mat'],node=p['node'],cut=p['cut'],tag=p['tag'],n=len(p['T']),tri=len(p['F'])) for p in s.p]))}
        for i,p in enumerate(s.p): d[f'V{i}'],d[f'F{i}'],d[f'T{i}']=p['V'],p['F'],p['T']
        np.savez(f+'.tmp.npz',**d); os.replace(f+'.tmp.npz',f); kinds=len({p['name'] for p in s.p}); print(f'{s.name}: {n} pieces, {kinds} kinds, {t} triangles stored, {u} drawn')
        if D==RAW and not os.environ.get('NO_FITUP'): import subprocess; subprocess.run([sys.executable,os.path.join(HERE,'slot.py'),'geo',sys.executable,os.path.join(HERE,'fitup.py')],check=True)          # by hand: drill at once. make.py does it once at the end
def load_all(names=None,folder=None):
    "every piece: list of dict(sub,name,mat,node,cut,tag,V,F,T). numpy only"
    D=folder or (RAW if _BUILDER and OUT==os.path.join(HERE,'out') else OUT); o=[]
    if os.environ.get('MAKE_READS'): open(os.environ['MAKE_READS'],'a').write('\n'.join(names if names else ['*'])+'\n')   # make.py builds a section again when one it read has changed
    for f in sorted(os.listdir(D)):
        if not f.endswith('.npz') or '.tmp' in f or (names and f[:-4] not in names): continue
        z=np.load(os.path.join(D,f)); 
        for i,m in enumerate(json.loads(str(z['meta']))): o.append(dict(m,sub=f[:-4],V=z[f'V{i}'],F=z[f'F{i}'],T=z[f'T{i}'],**({'K':z[f'K{i}']} if f'K{i}' in z.files else {})))
    return o
