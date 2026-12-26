
"""Mountings of K4s No. 1737: headlight, bell, whistle, hand rails, feed and overflow pipes under the cab, sand traps and sand pipes, air to the sanders, oil pipes, steam and exhaust of the air pump, blower pipe, pipe to the stack, blow-off rods, bell cord, whistle rod, sockets for flags and lamps.
Inches; x forward from the main axle, y to the left, z up from the rail.
SOURCES
  E16      Engineering, London, 4 Aug and 1 Sept 1916: the works' elevation of No. 1737 (fig. 2), front view (fig. 4) and the cab (figs 71 to 75). Every place marked "printed" or "scaled" is from here; the crop, the scale and the points of each are in making/print1916-fitter.tsv.
  J14 343  photograph of 1737, Railway Age Gazette Mech. Ed., July 1914 p. 343, right side only: what is there and what it looks like. It is refitted within some 2 in and settles no place that E16 shows.
  LD       Locomotive Dictionary 1916: figs 1676, 1677, 1673 the road's standard 16 in oil headlight and burner; 381 its bracket; 1657 its bell and stand; 1670 its chime whistle; 1656 bell rope bushing; D636 ends of sand pipes.
SIZES
  headlight   case 20 3/4 wide, 23 high to the eaves, roof 2 in high, axis of the glass 11 3/4 up, ventilator 6 x 7 1/2 and 6 high, its cap 3 3/4 more, glass 15 1/4 in the clear, casing 17 5/8, reflector 7 1/8 deep, its mirror 16 in across and its rim 17 (printed). Depth of the case, door, number slides, handles scaled off the same drawing, which prints no depth.
              The print gives the door opening as 8 1/2 x 13 1/2; here it is 8 1/2 x 11 1/2, so that the door clears the number slide and the foot angle. The flame stands in the focus of a mirror of that depth, 2.25 in ahead of its back (calculated). Chimney, font shelf and fastenings assumed.
              It stands at x 229.4 to 244.2, 1.8 in ahead of E16 fig. 2: there it would cut into the smokebox front of this model. z 143.4 to 166.4.
  bell        printed form at .95 of its size, to the figure; x 122, z of the trunnions 172.1. Swung by the cord, with a spring stop. No ringer: none is seen on the photograph.
  whistle     printed form at .75 of its size (scaled), leaning back 21.8 degrees (E16 fig. 2, scaled).
  hand rail   axis z 135.0, the printed figure; measured on the same fig. 2 it lies at 138, a contradiction that is not resolved. Rail 1.05 in, 3/4 in pipe (assumed).
  sand        the outside pipe of the main driver goes down ahead of the edge of its tyre, between the two tyres, at |y| 34 and at least 41.3 in from the axle: .5 in to the tread, 1.2 in to the side rod (.54 with all worn), and nothing of it beside the tyre's face. It turns in below the rod and ends with its nozzle some 4 in over the rail head, close before the tread, 24 in ahead of the axle. The photograph does not show the pipe: behind the rods it is dark. It does show the white ground in front of the wheel, and no pipe against it: at 5 in over the rail nothing stands farther ahead of the axle than 25 in (crop of validation/photo/photo.png, 12.35 px to the inch between the axles of drivers 1 and 2), so the end must lie closer than that. Ends after LD D636, course assumed.
  feeds       2 3/4 in copper at |y| 24.25, overflows 3 in (E16 figs 74, 75). The overflow goes down outside the frame at |y| 29.6 (assumed) to its printed mouth.
              pump steam 1 1/4 in class, exhaust 2 in class, blower and stack pipe 1 in class, oil and air pipes 1/2 in (assumed).
JOINTS        are taken where possible from the neighbours' solids and from layout.py; the clips of the rails and pipes stand on the jacket as the boiler was last built (barrel(), at(), sk()).
LANES         left side: hand rail 135, oil pipes above it, pump steam, blower and pump exhaust below it. The right side stays bare, as in the photograph.
GUESSED     the whole left side, of which no picture was found; the course of everything below the running boards; the air pipe that works the cylinder cocks (no rod is seen on the photograph); the size of every clip, union and cotter; the two small pipes to the sand traps.
NOT KNOWN   what the pipe at the right of the stack is for: the photograph shows it, no print names it. The slanting shape near x -98 to -81 is, in the specialist's judgement, the front edge of the firebox jacket and its shadow; the tall box ahead of the cab is the one over the screw reverse (valvegear).
"""
from kit import *; import layout as L
from letin import give
from kit import _hex
S=Sub('mountings'); XF=224.02
# ------------------------------------------------------------------ the skin of the boiler
ZF=L.Z_BOARD_FRONT
_X=[-82.,-5.,71.,143.,150.6]; _R=[46.52,46.52,43.93,42.47,42.27]; _C=[121.,121.,119.41,117.69,117.69]
def barrel(x):
    "axis height and outside radius of the jacket or of the smokebox"
    if x>151: return L.SBZ,L.R_SMOKEBOX
    return float(np.interp(x,_X,_C)),float(np.interp(x,_X,_R))
from kit import load_all,RAW
import json
def coated(names):
    "the pieces of these sections, but the boiler's covering as it was before it was opened for our own pieces (boiler.py, store_skin)"
    o=load_all(names,RAW)
    if 'boiler' in names:
        z=np.load(os.path.join(RAW,'boiler.skin')); q=[dict(m,sub='boiler',V=z[f'V{i}'],F=z[f'F{i}'],T=z[f'T{i}']) for i,m in enumerate(json.loads(str(z['meta'])))]; n={p['name'] for p in q}; o=[p for p in o if p['sub']!='boiler' or p['name'] not in n]+q
    return o
def _tris():
    o=[]
    for s,w in(('boiler',('jacket sheet','belly jacket sheet','hip casing','throat casing plate','jacket front closing ring')),('smokebox',('smokebox shell plate',))):
        for q in coated([s]):
            if q['name'].startswith(w) and not q['name'].endswith(('heel plate','screw')):
                for T_ in q['T'].astype(float): V=q['V']@T_[:3,:3].T+T_[:3,3]; o.append(V[q['F']])
    return np.concatenate(o)
_TR=_tris(); _A=_TR[:,0]; _E1=_TR[:,1]-_A; _E2=_TR[:,2]-_A; _NN=np.cross(_E1,_E2); _X0,_X1=_TR[:,:,0].min(1),_TR[:,:,0].max(1)
def hit(o,d):
    "first point of the jacket or smokebox as built that a line from o along d meets, and its outward normal; None if it meets nothing"
    o=np.array(o,float); d=np.array(d,float); I=np.where((_X0<=o[0])&(_X1>=o[0]))[0]; e1,e2=_E1[I],_E2[I]      # every line here lies square to the engine's length
    if not len(I): return None
    h=np.cross(d,e2); a=(h*e1).sum(1); ok=abs(a)>1e-9; f=np.where(ok,1/np.where(ok,a,1),0); s=o-_A[I]; u=f*(s*h).sum(1); q=np.cross(s,e1); v=f*(q@d); t=f*(q*e2).sum(1); m=ok&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(t>0)
    if not m.any(): return None
    k=np.where(m)[0][np.argmin(t[m])]; n=_NN[I[k]]/np.linalg.norm(_NN[I[k]]); return o+d*t[k],(n if n@d<0 else -n)
def _near(f,good):
    "the hit of f at the place itself or, where a hole of the sheet lets the line through, just beside it"
    for e in(0,.35,-.35,1.2,-1.2,2.4,-2.4):
        r_=f(e)
        if r_ is not None and good(r_[0]): return r_
def sk(x,z,s,h=0.):
    "a point h off the skin as built, at height z on side s, and the outward normal"
    z0=z
    for _ in range(3):
        r_=_near(lambda e: hit((x+e,s*75,z0),(0,-s,0)),lambda p: s*p[1]>(20 if z<150 else 5))
        if r_ is None: zc,R=barrel(x); q=max(-1,min(1,(z-zc)/(R+h))); return np.array((x,s*(R+h)*math.sqrt(1-q*q),z)),np.array((0,s*math.sqrt(1-q*q),q))
        p,n=r_; n=np.array((0,n[1],n[2])); n/=np.linalg.norm(n); z0=z-n[2]*h
    q=p+n*h; q[0]=x; return q,n
def at(x,a,h=0.):
    "a point h off the skin at angle a (0 left, 90 top, 180 right)"
    zc,R=barrel(x); t=math.radians(a); n=np.array((0,math.cos(t),math.sin(t))); c=np.array((x,0,zc)); r_=_near(lambda e: hit(c+(e,0,0)+n*75,-n),lambda p: (p-c)@n>36); R=R if r_ is None else float((r_[0]-c)@n); return c+n*(R+h),n
def roof(x,y,h=0.):
    "a point h above the roof of the firebox jacket"
    r_=_near(lambda e: hit((x+e,y,190.),(0,0,-1.)),lambda p: p[2]>150); return np.array((x,y,r_[0][2]+h))
def fr(p,n,d=(1,0,0)): "frame with z along n and x along d"; z=np.array(n,float); z/=np.linalg.norm(z); x=np.array(d,float); x=x-(x@z)*z; x/=np.linalg.norm(x); T=np.eye(4); T[:3,0]=x; T[:3,1]=np.cross(z,x); T[:3,2]=z; T[:3,3]=p; return T
def seat(q,T,r=L.R_SMOKEBOX): return q-cyl(2*r,30,'x',c=0,n=180).transform((np.linalg.inv(T)@P(T[0,3],0,L.SBZ))[:3])
def uni(l): return M.batch_boolean(l,m3.OpType.Add)
def along(s,pts,step=14):
    "[(x,z,h)] along the skin -> points of a pipe"
    o=[]
    for (x0,z0,h0),(x1,z1,h1) in zip(pts,pts[1:]):
        n=max(1,int(abs(x1-x0)/step)); o+=[sk(x0+(x1-x0)*t,z0+(z1-z0)*t,s,h0+(h1-h0)*t)[0] for t in np.arange(n)/n]
    x,z,h=pts[-1]; return o+[sk(x,z,s,h)[0]]
def hollow(pts,od,id_,r=None):
    p=path(pts,3*od if r is None else r); k=int(np.clip(6+5*math.sqrt(od),8,24)); c=lambda d:[(d/2*math.cos(a),d/2*math.sin(a)) for a in np.linspace(0,2*PI,k,endpoint=False)]
    q=[p[0]+(p[0]-p[1])/np.linalg.norm(p[0]-p[1])*.1]+p[1:-1]+[p[-1]+(p[-1]-p[-2])/np.linalg.norm(p[-1]-p[-2])*.1]; return sweep(c(od),p)-sweep(c(id_),q)
def on(pts,ts):
    "frames on a polyline at distances ts: x along it"
    X=np.array(pts,float); d=np.linalg.norm(np.diff(X,axis=0),axis=1); c=np.r_[0,np.cumsum(d)]; o=[]
    for t in ts: t=t if t>=0 else c[-1]+t; i=int(np.clip(np.searchsorted(c,t)-1,0,len(d)-1)); u=(X[i+1]-X[i])/d[i]; o.append((X[i]+u*(t-c[i]),u))
    return o
# ------------------------------------------------------------------ clamps, unions, small things
def un(od,mat='brass'):
    b=cyl(od+.02,20*od+20,c=0); return {'union nut':(mat,_hex(1.75*od+.3,.9*od+.25).translate((0,0,-.45*od))-b),'union tail':(mat,rev([(0,-1.3*od),(.62*od+.04,-1.25*od),(.70*od+.06,-.46*od),(0,-.46*od)])-b),'union spud':(mat,_hex(1.45*od+.2,.55*od).translate((0,0,.45*od+.26))-b)}
def clamp(od,h):
    "standing clip: foot screwed to the jacket (z=0), pipe along x with its centre at height h"
    w=1.1; e=od/2+.42; fs=max(1.1,e+.6); q=cyl(od,9,'x',c=0).translate((0,0,h)); foot=uni([box(1.6,2*fs+.7,.2,.04,(0,0,.1)),box(.8,.55,h-od/2+.1,.04,(0,0,(h-od/2+.1)/2)),box(w,od+.34,od/2+.16,.05,(0,0,h-(od/2+.16)/2)),box(w,2*e+.62,.2,.04,(0,0,h-.12))])-q
    cap=uni([box(w,2*e+.62,.18,.04,(0,0,h+.11)),(cyl(od+.34,w,'x',c=.03).translate((0,0,h))^box(9,9,9,0,(0,0,h+4.52)))])-q; d=.3
    return {'clip foot':('paint_black',foot),'clip cap':('paint_black',cap),'clip bolt':('paint_black',(head(d)+shank(d,.95)).translate((0,e,h+.2))),'clip bolt ':('paint_black',(head(d)+shank(d,.95)).translate((0,-e,h+.2))),'clip nut':('paint_black',(nut(d).rotate((180,0,0))).translate((0,e,h-.22))),'clip nut ':('paint_black',(nut(d).rotate((180,0,0))).translate((0,-e,h-.22))),'clip foot screw':('paint_black',rivet(.34).translate((0,fs,.2))),'clip foot screw ':('paint_black',rivet(.34).translate((0,-fs,.2)))}
def rack(od,h,n,gap):
    "one clip for n pipes side by side"
    w=1.; W=(n-1)*gap; ys=[-W/2+gap*i for i in range(n)]; q=uni([cyl(od,9,'x',c=0).translate((0,y,h)) for y in ys]); L_=W+od+2.1; foot=uni([box(w,L_,.2,.04,(0,0,.1)),box(w,L_,.3,.05,(0,0,h-.15))]+[box(w*.8,.3,h-.1,.03,(0,y,(h-.1)/2)) for y in (-L_/2+.86,L_/2-.86,0)])-q
    cap=uni([box(w,L_,.14,.03,(0,0,h+.08))]+[cyl(od+.28,w,'x',c=.03).translate((0,y,h))^box(9,99,9,0,(0,0,h+4.51)) for y in ys])-q; d=.28; B=(-L_/2+.32,L_/2-.32); o={'oil pipe clip foot':('paint_black',foot),'oil pipe clip cap':('paint_black',cap)}
    for i,y in enumerate(B): o['oil pipe clip bolt'+' '*i]=('paint_black',(head(d)+shank(d,.9)).translate((0,y,h+.15))); o['oil pipe clip nut'+' '*i]=('paint_black',nut(d).rotate((180,0,0)).translate((0,y,h-.3)))
    return o
def put(d,T,pre=None,**k):
    for n,(m,q) in d.items(): S.add((pre+' '+n if pre else n).strip(),m,q,T,**k)
def clamps(pts,od,xs,s,pre,**k):
    "clips at places xs along a pipe that follows the skin: each stands on the skin under the pipe"
    X=np.array(pts); by={}
    for x in xs:
        i=int(np.clip(np.searchsorted(X[:,0],x)-1,0,len(X)-2)); a,b=X[i],X[i+1]; t=(x-a[0])/max(1e-6,b[0]-a[0]); p=a+(b-a)*t; z=p[2]
        for _ in range(6): q,n=sk(x,z,s); z=p[2]-n[2]*np.linalg.norm(p-q)
        h=round(float((p-q)@n)+.004,2); by.setdefault(h,[]).append(fr(p-n*h,n,b-a))
    for h,T in by.items(): put(clamp(od,max(h,od/2+.25)),T,pre,**k)
def unions(pts,od,ts,pre,**k): put(un(od,'paint_black' if pre.split(' pipe')[0] in('sand','pump steam','blower','stack','exhaust','blow-off','air','overflow','cock air') else 'brass'),[fr(p,u,(0,0,1) if abs(u[2])<.8 else (1,0,0)) for p,u in on(pts,ts)],pre,**k)
def thimble(x,y,od,z=90.): "split collar where a pipe passes the running board"; b=cyl(od+.06,20,c=0); T=P(x,y,z); S.add('running board thimble','cast',rev([(0,0),(od/2+1.5,0),(od/2+1.5,.3),(od/2+.35,.35),(od/2+.3,.9),(0,.9)])-b,T); S.add('running board thimble screw','turned',rivet(.4),[T@P((od/2+.98)*math.cos(a),(od/2+.98)*math.sin(a),.32) for a in (.6,2.2,3.8,5.3)])
# ------------------------------------------------------------------ headlight: LD Fig 1676, 1677, 1673; frame: x forward from the back sheet, z up from the shelf
# case 14.8 deep and z 143.4 to 166.4 after fig. 2 of Engineering, 4 Aug 1916 (scaled); the class drawing prints no depth. Fig. 2 has the back of the case at x 227.6; here it stands 1.8 ahead of that, because our pressed smokebox front reaches x 228.9 behind it
def headlight():
    H=P(229.4,0,143.4); D,W,Z=14.8,20.75,23.; zl=11.75; t=.11; xw,zw=7.4,17.3; di=-2.4      # di: the inside stands that much further back than in a case 17.2 deep
    # the case is open on top and the pressed roof is its lid: the angles, the lamp and the number glasses go in from above. printed: only parts that carry a dimension in Fig 1676/1677; the rest of the lamp is taken off those drawings by scale
    tags=dict.fromkeys(('headlight case','case roof','ventilator','ventilator cap','front rim','front glass casing','headlight glass','reflector','lighting hole slide','slide guide'),'printed'); tags.update(dict.fromkeys(('headlight flame','wick','wick wheel','oil in the font','font filler cap','font strap','oil feed pipe','case rivet','casing rivet','case door rivet','rim screw','number slide screw','reflector bead'),'assumed'))
    A=lambda n,m,q,T=None,tag=None,**k: S.add(n,m,q,[H@a for a in T] if T is not None else H,tag=tag or tags.get(n.strip(),'scaled'),**k)
    win=ext(outline([(-6.2,-2.2),(6.2,-2.2),(6.2,2.2),(-6.2,2.2)],.8),3,'y').translate((xw,0,zw)); inner=box(D-2*t,W-2*t,Z-2*t,0,(D/2,0,Z/2)); hole=cyl(17.1,3,'x',c=0).translate((D,0,zl)); slide=box(3,5.5,5.5,0,(0,0,5.))
    A('headlight case','paint_black',box(D,W,Z,.05,(D/2,0,Z/2))-inner-inner.translate((0,0,1.))-hole-win.translate((0,W/2,0))-win.translate((0,-W/2,0))-slide-box(8.5,3,11.5,0,(xw,W/2,7.2)))
    ang=lambda l: ext([(0,0),(1.1,0),(1.1,.12),(.12,.12),(.12,1.1),(0,1.1)],l); A('case corner angle','paint_black',ang(Z-.4),[P(t,-W/2+t,Z/2),P(D-t,-W/2+t,Z/2,rz=90),P(D-t,W/2-t,Z/2,rz=180),P(t,W/2-t,Z/2,rz=270)])
    foot=ext([(0,0),(1.25,0),(1.25,.14),(.14,.14),(.14,1.25),(0,1.25)],D+.4,'x'); A('case foot angle','paint_black',foot,[P(D/2,W/2,0),mir(P(D/2,W/2,0))])
    rv=[P(x,s*W/2,z,rx=-90*s) for s in(1,-1) for x in(.5,D-.5) for z in np.linspace(1.9,21.9,9)]+[P(x,s*(W/2+.14),.62,rx=-90*s) for s in(1,-1) for x in np.linspace(2.3,D-2.3,6)]+[face(D,y,z,(1,0,0)) for y in(-W/2+.6,W/2-.6) for z in np.linspace(1.9,21.9,9)]+[face(D,y,.7,(1,0,0)) for y in np.linspace(-7.6,7.6,7)]+[face(0,y,z,(-1,0,0)) for y in(-W/2+.6,W/2-.6) for z in np.linspace(1.9,21.9,9)]
    A('case front angle, foot','paint_black',ext([(0,0),(-1.1,0),(-1.1,.12),(-.12,.12),(-.12,1.1),(0,1.1)],W-3.,'y'),[P(D-t,0,t)]); A('case rivet','paint_black',rivet(.27),rv); A('foot bolt','steel',head(.5)+shank(.5,2.2),[P(x,s*(W/2+.75),.14) for s in(1,-1) for x in(2.7,7.4,12.4)],'assumed'); A('foot bolt nut','steel',nut(.5),[P(x,s*(W/2+.75),-.86,180) for s in(1,-1) for x in(2.7,7.4,12.4)],'assumed')
    rect=lambda a,b,z: M.cube((a,b,.02),True).translate((D/2,0,z)); lev=[(1,0),(.9,.75),(.72,1.45),(.45,2.0)]; sh=lambda g: M.batch_hull([rect((D+.5)*k-2*g,(W+.5)*k-2*g,z-g) for k,z in lev]); vent=lambda g,h,z: ext(outline([(-3+g,-3.75+g),(3-g,-3.75+g),(3-g,3.75-g),(-3+g,3.75-g)],max(.1,1.2-g)),h).translate((D/2,0,z))
    A('case roof','paint_black',(sh(0)-sh(.1)-vent(.12,4,2.)).translate((0,0,Z-.03))); A('roof drip edge','paint_black',box(D+.6,W+.6,.7,.06,(D/2,0,Z-.1))-box(D+.12,W+.12,3,0,(D/2,0,Z))-sh(0).translate((0,0,Z-.03)))
    A('ventilator','paint_black',vent(0,6.4,Z+5.0)-vent(.1,9,Z+5)); A('ventilator flange','paint_black',vent(-.7,.12,Z+2.045)-vent(.02,3,Z+2)); A('ventilator flange rivet','paint_black',rivet(.2),[P(D/2+x,y,Z+2.105) for x in(-3.3,3.3) for y in(-2.4,0,2.4)]+[P(D/2+x,y,Z+2.105) for y in(-4.1,4.1) for x in(-1.6,1.6)])
    hood=vent(-1.15,1.9,Z+8.05)-vent(-1.05,1.9,Z+7.95)-uni([cyl(1.3,20,'x',c=0).translate((0,y,Z+7.1)) for y in np.linspace(-3.9,3.9,5)]+[cyl(1.3,20,'y',c=0).translate((D/2+x,0,Z+7.1)) for x in np.linspace(-3,3,4)])-vent(.4,4,Z+9); A('ventilator hood, scalloped','paint_black',hood)
    u=lambda g,l: ext(outline([(-3.375+g,-.1,0),(3.375-g,-.1,0),(3.375-g,3.75-g,1.1-g),(-3.375+g,3.75-g,1.1-g)]),l,'x'); A('ventilator cap','paint_black',(u(0,5.4)-u(.1,9).translate((0,0,-.05))).translate((D/2,0,Z+9.0))); A('ventilator cap rivet','paint_black',rivet(.18),[P(D/2+x,s*3.37,Z+9.35,rx=-90*s) for s in(1,-1) for x in(-2,0,2)]); A('hood stay','paint_black',box(1.12,.6,.1,.01),[P(D/2+a_*3.52,b_*2.,Z+7.85) for a_ in(-1,1) for b_ in(-1,1)],'assumed'); A('baffle strap','paint_black',uni([box(.7,6.5,.1,.01)]+[box(4.9,.1,.8,.01,(0,s*3.215,.35)) for s in(1,-1)]),[P(D/2,0,Z+8.97)],'assumed'); A('ventilator baffle','paint_black',cyl(2.9,2.1,c=.03).translate((D/2,0,Z+10.05)))
    A('smoke funnel','steel',hollow([(12.45+di,0,20.6),(11.6+di,0,22.6),(7.4,0,24.4),(7.4,0,31.5)],2.5,2.3,2)); lh=pipe([(-2.1,0,0),(-2.1,0,1.75),(2.1,0,1.75),(2.1,0,0)],.36,.45)+box(.9,.5,.12,.02,(-2.4,0,.02))+box(.9,.5,.12,.02,(2.4,0,.02)); A('lifting handle','paint_black',lh,[P(D/2,s*6.6,Z+1.665,rx=-10.85*s) for s in(1,-1)]); A('lifting handle screw','turned',rivet(.24),[P(D/2,s*6.6,Z+1.665,rx=-10.85*s)@P(q*2.6,0,.08) for s in(1,-1) for q in(1,-1)])
    # number panels: black stencil, white glass behind it, frame outside
    fo=lambda g:ext(outline([(-6.7+g,-2.65+g),(6.7-g,-2.65+g),(6.7-g,2.65-g),(-6.7+g,2.65-g)],.9-.6*g),.16,'y'); lens=ext(outline([(-6.3,-2.3),(6.3,-2.3),(6.3,2.3),(-6.3,2.3)],.8),.07,'y')
    for s in(1,-1):
        c=P(xw,s*(W/2+.08),zw); A('number slide frame','paint_black',fo(0)-fo(.42).scale((1,9,1)),[c]); num=text('1737',3.5,1.,plane='right' if s<0 else 'left'); bw=num.bounding_box(); num=num.scale((min(1,11.2/(bw[3]-bw[0])),1,1)); A('number stencil, 1737','paint_black',lens-num,[P(xw,s*(W/2-.09),zw)]); A('number glass','white',lens.scale((1,1.4,1)),[P(xw,s*(W/2-.19),zw)]); A('number slide screw','turned',rivet(.17),[c@P(x,s*.08,z,rx=-90*s) for x in(-6.48,6.48) for z in(-.8,.8)]+[c@P(x,s*.08,z,rx=-90*s) for x in(-3.6,0,3.6) for z in(-2.44,2.44)])
    A('case door','paint_black',ext(outline([(-5,-6.4),(5,-6.4),(5,6.4),(-5,6.4)],.3),.1,'y')+ext([(-4.2,-5.6),(4.2,-5.6),(4.2,5.6),(-4.2,5.6)],.22,'y',c=.06),[P(xw,W/2+.06,7.2)]); A('case door rivet','paint_black',rivet(.17),[P(xw+x,W/2+.11,7.2+z,rx=-90) for x in(-4.65,4.65) for z in np.linspace(-5.,5.6,6)]+[P(xw+x,W/2+.11,7.2+z,rx=-90) for z in(-6.2,6) for x in(-2.4,0,2.4)])
    A('door handle','steel',uni([cyl(.55,.8,'y').translate((0,.4,0)),pipe([(0,.7,0),(0,.95,-.5),(0,.95,-3.2)],.5,.4)]),[P(3.4,W/2+.1,10.8)]); A('door plate','steel',ext(outline([(-.6,-1),(.6,-1),(.6,1),(-.6,1)],.2),.1,'y'),[P(3.4,W/2+.16,10.8)]); hp=uni([cyl(.26,14.6,c=.03).translate((0,0,7.2)),turn(tube(.58,.3,.14),'x').translate((0,0,14.7))]); A('door hinge pin','steel',hp,[P(D-1.35,W/2+.45,.6)]); A('door hinge knuckle','paint_black',tube(.55,.28,1.6)+box(1.2,.24,1.6,.01,(-.74,-.29,0)),[P(D-1.35,W/2+.45,z) for z in(2.2,5.6,9.,12.4)])
    A('lighting hole slide','paint_black',box(.1,6.4,6.2,.02,(-.17,0,5.))+cyl(.5,.5,'x').translate((-.45,2.2,5.))); A('slide guide','paint_black',box(.3,12.7,1.1,.04,(-.2,0,0))-box(.14,13,.5,0,(-.17,0,.35)),[P(0,0,1.55),P(0,0,8.45)@P(rx=180)]); A('slide guide rivet','paint_black',rivet(.18),[face(-.35,y,z,(-1,0,0)) for z in(1.25,8.75) for y in np.linspace(-5.6,5.6,5)])
    # front glass casing, rim, glass
    ca=rev([(8.55,-.35),(9.35,-.35),(9.35,-.2),(8.95,-.12),(8.95,.5),(9.08,.62),(8.92,.78),(8.88,1.3),(8.98,1.42),(8.84,1.56),(8.8,2.5),(8.62,2.5),(8.66,.0),(8.55,-.2)],'x'); A('front glass casing','paint_black',ca,[P(D+.36,0,zl)]); A('casing rivet','paint_black',rivet(.17),[face(D+.165,0,zl,(1,0,0))@P(9.13*math.cos(a),9.13*math.sin(a)) for a in np.linspace(PI/16,2*PI+PI/16,16,endpoint=False)])
    A('front rim','paint_black',rev([(7.62,2.45),(9.0,2.45),(9.1,2.55),(9.1,3.0),(8.95,3.12),(7.8,3.12),(7.62,2.95)],'x'),[P(D+.36,0,zl)]); R0=26.; a=np.linspace(0,math.asin(8.58/R0),9); arc=[(R0*math.sin(q),R0*math.cos(q)-R0+3.75) for q in a]; A('headlight glass','glass',rev(arc+[(r,z-.16) for r,z in arc[::-1]],'x',64),[P(D+.04,0,zl)])
    zg=lambda r: math.sqrt(R0*R0-r*r)-R0+3.79; A('glass ring','brass',rev([(8.,zg(8.)+.014),(8.29,zg(8.29)+.014),(8.57,zg(8.57)+.014),(8.57,2.806),(8.,2.806)],'x'),[P(D,0,zl)],'assumed')      # the twelve rim screws pull this ring; it presses the glass into the casing
    A('rim hinge','brass',uni([cyl(.42,2.2),box(1.3,.5,.9,.05,(-.5,.25,0))])-cyl(18.22,9,'x',c=0).translate((0,9.2,0)),[P(D+3.05,-9.2,zl)]); A('rim hinge pin','steel',cyl(.2,2.7)+cyl(.36,.2).translate((0,0,1.4)),[P(D+3.05,-9.2,zl)]); A('rim latch','brass',uni([box(1.9,.3,.7,.06,(-.75,0,0)),cyl(.5,.9,'y').translate((0,.35,0)),box(.3,.7,1.2,.06,(0,.95,0))]),[P(D+3.05,9.225,zl)]); A('rim screw','turned',rivet(.2),[face(D+3.46,0,zl,(1,0,0))@P(8.29*math.cos(b),8.29*math.sin(b)) for b in np.linspace(.2,2*PI+.2,12,endpoint=False)])
    # reflector: mirror 16 in across and 7 1/8 deep, flat rim out to 17 in (printed), so the focus is 2.25 in ahead of its back; flame there
    x0=10.2+di; xm=x0+7.125; f=8.**2/(4*7.125); par=[(r,x0+r*r/(4*f)) for r in np.linspace(0,8.,16)]+[(8.5,xm)]; bur=x0+f; rf=rev(par+[(r,z-.09) for r,z in par[::-1]],'x',72).translate((0,0,zl))
    A('reflector','ground',rf-cyl(2.5,9,c=0).translate((bur,0,zl+4.6))-cyl(2.7,9,c=0).translate((bur,0,zl-4.9))); A('reflector bead','brass',rev([(8.4,-.12),(8.54,-.12),(8.54,.12),(8.4,.12)],'x',64),[P(xm-.21,0,zl)]); A('reflector stand','paint_black',uni([box(.12,14.5,8.5,.02,(x0-1.4,0,4.4)),box(2.4,14.5,.14,.02,(x0-1.4,0,.18))])-cyl(9,3,'x',c=0).translate((x0-1.4,0,zl-1))); A('reflector stand bolt','steel',head(.3)+shank(.3,.6),[P(x0-1.4+x,q,.25) for x in(-.8,.8) for q in(-6,0,6)],'assumed'); A('reflector stud','brass',uni([cyl(.5,2.2,'x').translate((.1,0,0)),cyl(1.1,.2,'x').translate((-.7,0,0))]),[P(x0-1.,q,zl) for q in(-1.4,1.4)],'assumed')
    A('burner','brass',rev([(0,-1.9),(.95,-1.9),(1.0,-1.1),(.75,-1.),(.75,-.6),(1.12,-.45),(1.12,-.1),(.62,.05),(.35,.12),(.35,-.3),(0,-.3)]),[P(bur,0,zl-.4)]); A('wick','white',tube(.66,.4,.7,c=.02),[P(bur,0,zl-.35)]); A('headlight flame','fire',rev([(0,-.2),(.36,-.1),(.42,.35),(.22,1.0),(0,1.5)]),[P(bur,0,zl+.1)]); A('wick wheel','brass',cyl(.16,1.8,'x')+cyl(.75,.16,'x').translate((-.9,0,0)),[P(bur-.7,0,zl-1.5)])
    A('burner base','brass',rev([(0,0),(1.1,0),(1.18,.2),(1.18,3.6),(1.0,3.9),(.95,4.3),(0,4.3)]),[P(bur,0,zl-6.6)]); A('lamp chimney','glass',rev([(.95,0),(1.05,0),(1.2,1.2),(1.12,2.6),(1.0,9.3),(.9,9.3),(1.02,2.6),(1.1,1.2),(.95,.1)]),[P(bur,0,zl-.45)],'assumed'); A('chimney holder','steel',tube(2.3,2.1,.5)+box(3.6,.4,.07,.01,(-2.8,0,0)),[P(bur,0,zl+7.8)])
    A('oil font','brass',ext(outline([(-7.4,0),(7.4,0),(7.4,5.4),(-7.4,5.4)],1.1),3.6,'x',c=.05)-ext(outline([(-7.3,.1),(7.3,.1),(7.3,5.3),(-7.3,5.3)],1.),3.4,'x'),[P(6.2+di,0,zl-5.2)]); A('oil in the font','leather',ext(outline([(-7.2,.12),(7.2,.12),(7.2,3.4,.01),(-7.2,3.4,.01)],.9),3.3,'x'),[P(6.2+di,0,zl-5.2)]); A('font filler cap','brass',_hex(1.3,.35)+cyl(.9,.5).translate((0,0,.5)),[P(6.2+di,-4.4,zl+.2)]); A('oil feed pipe','brass',pipe([(7.8+di,0,zl-4.9),(bur-.9,0,zl-4.9)],.5)); A('font strap','steel',box(4.2,.7,.1,.02,(0,0,2.72))+box(.1,.7,5.6,.02,(-2.0,0,0)),[P(6.2+di,q,zl-2.45) for q in(-5,5)]); A('font shelf','paint_black',uni([box(4.6,15.4,.12,.02,(6.1+di,0,zl-5.27))]+[box(4.4,.12,zl-5.4,.02,(6.1+di,q,(zl-5.3)/2+.05)) for q in(-7.2,7.2)]+[box(4.4,1.1,.12,.02,(6.1+di,q,.17)) for q in(-6.7,6.7)]),tag='assumed'); A('font shelf rivet','steel',rivet(.24),[P(6.1+di+x,q,.23) for x in(-1.5,1.) for q in(-6.6,6.6)],'assumed')
    # two bracket arms, LD Fig 381 (P.R.R. headlight bracket): feet on the smokebox front on a radius of 35 1/4 in outside the door clamps, 18 1/4 in reach, an angle on which the lamp stands
    B=lambda s_:P(0,0,143.4) if s_>0 else mir(P(0,0,143.4)); xf=224.02; ft=[(5.6,7.7),(11.4,6.45),(16.6,4.15)]; ol=lambda r:uni([ext(bar(a,b,r,r),1.15,'x') for a,b in zip(ft,ft[1:])])
    foot=ol(1.5)+uni([cyl(3.1,1.4,'x').translate((.1,y_,z_)) for y_,z_ in ft]); web=ext(outline([(0,3.7,.2),(0,8.4,1),(6,6.6,4),(14,3.2,6),(21.5,1.6,.5),(21.5,-.86,.2),(8.2,-.86,.3),(7.4,2.6,1.5)],.5),.75,'y',c=.12).translate((0,12.25,0)); rib=ext(outline([(0,3.0),(0,3.8),(6.4,2.7),(6.4,2.0)],.2),2.2,'y',c=.08).translate((0,11.4,0)); arm=uni([foot,web,rib,box(16.4,3.2,.85,.1,(12.9,11.0,-.43)),turn(cyl(2.3,1.5,c=.08),'y').translate((20.3,12.25,-1.75))])-uni([cyl(.92,5,'x',c=0).translate((0,y_,z_)) for y_,z_ in ft])-cyl(.9,5,'y',c=0).translate((20.3,12.25,-1.75))-box(4,60,60,0,(-2.5,10,5))
    for s_ in(1,-1): Q=B(s_)@P(xf+.5,0,0); S.add('headlight bracket arm','cast',arm,Q,tag='assumed'); S.add('headlight bracket bolt','steel',head(.875)+shank(.875,2.75),[Q@face(.99,y_,z_,(1,0,0)) for y_,z_ in ft],tag='assumed'); S.add('headlight bracket washer','steel',washer(.875),[Q@face(.83,y_,z_,(1,0,0)) for y_,z_ in ft]); S.add('bracket tie rod nut','steel',turn(nut(.88),'y'),Q@P(20.3,13.05,-1.75)); S.add('bracket tie rod nut ','steel',turn(nut(.88),'-y'),Q@P(20.3,11.45,-1.75))
    S.add('bracket tie rod','steel',cyl(.875,28.6,'y'),P(xf+20.8,0,141.65)); S.add('lamp step on the tie rod','cast',uni([ext(outline([(-1.6,-7),(1.9,-7),(1.9,7),(-1.6,7)],.5),.4,c=.05).translate((.2,0,.75))]+[cyl(1.7,1.2,'y').translate((0,q,0)) for q in(-5.6,5.6)]+[box(1.2,1.2,.6,.05,(0,q,.5)) for q in(-5.6,5.6)]+[box(3.,.16,.14,.02,(.2,q,1.)) for q in np.arange(-6,6.1,1.5)])-cyl(.89,30,'y',c=0),P(xf+20.8,0,141.65))
def relief_skin(q,T): "cut a casting that lies on the jacket to the jacket's own round"; zc=barrel(T[0,3])[0]; R0,R1=[at(T[0,3]+d,90)[0][2]-zc+.01 for d in(-8.,8.)]; return q-M.cylinder(16.,R0,R1,240,True).rotate((0,90,0)).translate((0,0,zc-T[2,3]))
# ------------------------------------------------------------------ bell: LD Fig 1657 in true inches about the trunnion, then .85
def bell():
    k=.95; X=122.; zt=at(X,90)[0][2]; B=P(X,0,172.1); f=lambda q:q.scale((k,k,k)); A=lambda n,m,q,T_=None,**kw: S.add(n,m,f(q),[B@P(*(np.array(t)*k)) for t in T_] if T_ is not None else B,**dict(dict(tag='scaled'),**kw))
    out=[(.8,6.7),(1.25,4.1),(1.45,3.85),(3.2,3.75),(3.95,3.3),(4.4,2.2),(4.6,.1),(4.93,-2.05),(5.67,-4.2),(6.6,-5.9),(7.7,-7.3),(8.12,-8.1),(8.1,-8.45),(7.9,-8.5)]; inn=[(6.6,-7.3),(5.8,-5.9),(4.9,-4.),(4.25,-1.8),(4.0,.5),(3.6,2.2),(3.1,2.85),(.62,2.9),(.62,6.7)]; A('bell','bronze',rev(out+inn,n=72))
    yoke=uni([sweep([(.95*math.cos(a),.8*math.sin(a)) for a in np.linspace(0,2*PI,14,endpoint=False)],path([(0,s*1.4,5.2),(0,s*4.9,4.8),(0,s*5.35,1.6),(0,s*5.35,0)],2.2)) for s in(1,-1)]+[rev([(0,3.95),(1.9,3.95),(2.25,4.3),(2.25,6.2),(1.95,6.6),(0,6.6)]).scale((.9,1,1))]+[cyl(2.7,1.3,'y').translate((0,s*5.35,0)) for s in(1,-1)]+[cyl(2.,4.6,'y').translate((0,s*7.7,0)) for s in(1,-1)])-rev([(0,3.9),(1.28,3.9),(.82,6.8),(0,6.8)]); A('bell yoke','paint_black',yoke)
    A('tongue hanger washer','paint_black',rev([(.55,6.62),(1.5,6.62),(1.45,6.9),(1.05,7.15),(.55,7.15)])); A('tongue hanger','forged',uni([cyl(1.05,6.9).translate((0,0,4.8)),box(1.1,1.4,2.7,.1,(0,0,1.9))])-cyl(.7,3,'x',c=0).translate((0,0,1.05))); A('tongue hanger nut','steel',nut(1.05),[(0,0,7.15)]); A('tongue pin','turned',cyl(.6,2.2,'x').translate((0,0,1.012)))
    A('bell tongue','forged',uni([ext([(-.2,-1.9),(.2,-1.9),(1.3,.6),(1.25,1.4),(.8,1.75),(-.8,1.75),(-1.25,1.4),(-1.3,.6)],.8,'x',c=.1).scale((2.4,1,1))-box(1.2,1.6,3.9,.0,(0,0,1.6)),cyl(.95,6.6,c=.1).translate((0,0,-4.9)),ball(3.3,24).scale((1,1,.75)).translate((0,0,-8.9)),cyl(1.05,1.6).translate((0,0,-10.4))]))
    # stand: two legs on one saddle plate that lies on the jacket (form of the legs fig. 95, foot plate 13 in long fig. 2, scaled); in the plate a round opening under the tongue. The left leg carries the seat of the spring stop
    foot=lambda y: (at(X,90-math.degrees(math.asin(y/43.)))[0][2]+.35-B[2,3])/k; prof=[(1.25,-.75),(1.25,.75),(.95,1.05),(-.95,1.05),(-1.25,.75),(-1.25,-.75),(-.95,-1.05),(.95,-1.05)]
    legs=[sweep(prof,[(p[0],s*p[1],p[2]) for p in path([(0,7.62,-1.2),(0,7.62,-2.2),(0,8.7,-4.4),(0,9.5,-6.4),(0,9.3,-8.6),(0,8.4,foot(8.4*k))],3.)]) for s in(1,-1)]; R_=zt-barrel(X)[0]
    ax_=P(0,0,barrel(X)[0]-B[2,3]); plate=(M.cylinder(13.6,R_+.72,R_+.72,220,True)-M.cylinder(20,R_-3,R_-3,220,True)).rotate((0,90,0)).translate((0,0,ax_[2,3]))^(ext(outline([(-6.6,-9.6),(6.6,-9.6),(6.6,9.6),(-6.6,9.6)],1.6),30,'z').translate((0,0,-10))-cyl(6.6,60,c=0)); plate=plate.scale((1/k,1/k,1/k))
    stand=uni(legs+[box(2.6,3.,2.2,.2,(0,s*7.62,-.95)) for s in(1,-1)]+[box(3.8,3.,.9,.15,(0,s*7.62,-.45)) for s in(1,-1)]+[plate,box(5.0,1.7,2.2,.15,(0,10.2,-7.5))]+[ext([(-2.6,-.4),(2.6,-.4),(1.2,1.6),(-1.2,1.6)],2.2,'y',c=.1).translate((0,s*8.45,foot(8.4*k)+.35)) for s in(1,-1)])-uni([cyl(2.3,4,'y',c=0).translate((0,s*7.62,0)) for s in(1,-1)]+[box(9,4,4,0,(0,s*7.62,2.02)) for s in(1,-1)]); TS=np.array(B); S.add('bell stand','paint_black',relief_skin(f(stand),B),B,tag='assumed')
    for n_,m_,q_ in(('bell stand stud','steel',stud(.7,1.15,1.5)),('bell stand nut','steel',nut(.7))): S.add(n_,m_,q_,[fr(p_+u_*.74,u_) for x in(-5.2,5.2) for y in(-6.6,6.6) for p_,u_ in(at(X+x,90-math.degrees(math.asin(y/43.))),)],tag='scaled' if n_[-1]=='t' else 'assumed')
    A('bell bearing brass','brass',tube(2.28,2.02,3.1,'y'),[(0,s*7.62,0) for s in(1,-1)]); cap=(box(3.9,3.,.8,.15,(0,0,.45))+cyl(3.3,3.,'y'))-cyl(2.3,9,'y',c=0)-box(9,9,9,0,(0,0,-4.46)); A('bell bearing cap','paint_black',cap,[(0,s*7.62,0) for s in(1,-1)]); A('bearing cap stud','steel',stud(.6,1.5,.8),[(x,s*7.62,.05) for s in(1,-1) for x in(-1.6,1.6)]); A('bearing cap nut','steel',nut(.6),[(x,s*7.62,.86) for s in(1,-1) for x in(-1.6,1.6)]); oc=oilcup(1.1); A('trunnion oil cup','brass',oc['cup'][1],[(0,s*7.62,1.55) for s in(1,-1)]); A('trunnion oil cup lid','brass',oc['cup lid'][1],[(0,s*7.62,1.55) for s in(1,-1)])
    # figs. 94 and 95: an arm at each end of the trunnion hangs down to its cord eye; under the left one a crank pulls the rod of the spring stop up, whichever way the bell swings, until the spring is solid
    arm=lambda pts: sweep([(.55*math.cos(a),.42*math.sin(a)) for a in np.linspace(0,2*PI,12,endpoint=False)],path(pts,1.6)); eye=lambda y,z: turn(tube(1.5,.75,.55),'x').translate((0,y,z))
    A('bell lever','paint_black',uni([cyl(2.8,1.0,'y').translate((0,-9.7,0)),cyl(1.3,2.3,'y').translate((0,-10.55,-1.62)),arm([(0,-11.2,-1.7),(0,-11.7,-2.6),(0,-11.9,-4.4),(0,-13.,-6.4),(0,-13.1,-7.8)]),eye(-13.1,-8.3)])-cyl(2.02,9,'y',c=0).translate((0,-9.7,0)))
    A('bell crank','paint_black',uni([cyl(2.8,1.,'y').translate((0,9.7,0)),cyl(1.3,5.2,'y').translate((0,12.0,-1.62)),arm([(0,14.3,-1.7),(0,14.9,-2.2),(0,15.,-4.),(0,15.,-7.8)]),eye(15.,-8.3)]+[box(1.3,.4,2.6,.08,(0,12.2+d,-2.7)) for d in(-.52,.52)])-cyl(2.02,1.9,'y',c=0).translate((0,9.7,0))-cyl(.56,4,'y',c=0).translate((0,12.2,-3.3)))
    A('trunnion end washer','steel',(tube(2.7,.56,.16,'y')-box(4,1,2,0,(0,0,-1.94))).translate((0,-10.28,0)),tag='assumed'); A('trunnion end tap bolt','steel',turn(head(.5)+shank(.5,1.5),'-y'),[(0,-10.36,0)],tag='assumed')
    U_=lambda n,m,q,T_=None,**kw: A(n,m,q.translate((0,12.2,0)),T_,**kw)
    U_('stop rod pin','turned',cyl(.52,1.46,'y').translate((0,0,-3.3))); U_('stop rod','steel',uni([box(1.15,.58,1.5,.1,(0,0,-3.45)),cyl(.62,6.4).translate((0,0,-6.95))])-cyl(.56,3,'y',c=0).translate((0,0,-3.3)))
    U_('stop spring cap','cast',rev([(.4,-4.45),(.95,-4.45),(.95,-4.9),(1.35,-4.95),(1.35,-5.95),(1.13,-5.95),(1.13,-5.4),(.4,-5.4)])); U_('stop spring case','cast',(rev([(1.12,-5.45),(1.12,-9.5),(.72,-9.5),(.72,-9.15),(.88,-9.15),(.88,-5.45)])+box(4.6,.5,2.0,.1,(0,-.9,-7.5)))-cyl(1.76,3.68).translate((0,0,-7.3)))
    U_('stop spring','steel',coil(1.22,.24,10,3.5).translate((0,0,-8.94))); U_('stop rod washer','steel',tube(1.68,.66,.2).translate((0,0,-9.05))); U_('stop rod nut','steel',nut(.6),[(0,0,-9.76)]); A('stop case bolt','steel',turn(head(.55)+shank(.55,1.9),'y'),[(x,11.55,-7.5) for x in(-1.8,1.8)])
    global BELLEYE; BELLEYE=(B@np.array((0,-13.1*k,-8.3*k,1)))[:3]
# ------------------------------------------------------------------ whistle: LD Fig 1670 in true inches, stem along z from the lip, then .75; lies back off the dome (J14 343)
def whistle():
    k=.75; b=math.radians(21.8); foot=np.array((-54.5,0,170.5)); ax=np.array((-math.cos(b),0,math.sin(b))); T=fr(foot+ax*10.2*k+np.array((-1.6,0,.1)),ax,(math.sin(b),0,math.cos(b)))@P(rz=-50);      # leans back 21.8 degrees (fig. 2, scaled); the lever stands 50 degrees over to the left, so that its rod passes beside the bell
    A=lambda n,m,q,**kw: S.add(n,m,q.scale((k,k,k)),T,**dict(dict(tag='scaled'),**kw)); n=48
    mouths=uni([(cyl(2,3,'x',c=0,n=24).scale((1,1.25,2.3)).translate((3,0,0))).rotate((0,0,72*i+36)) for i in range(5)]); wedge=lambda i:ext([(0,0),(9,0),(9*math.cos(.63),9*math.sin(.63)),(9*math.cos(1.2566),9*math.sin(1.2566))],1).rotate((0,0,72*i)); disc=tube(6.02,1.4,.1,c=0,n=n); walls=uni([box(2.3,.1,11.9,.0,(1.9,0,6.2)).rotate((0,0,72*i)) for i in range(5)]+[disc.translate((0,0,12.1))]+[(disc^wedge(i)).translate((0,0,h)) for i,h in((0,10.2),(1,8.2),(2,6.4),(3,9.2))]); A('whistle bell','brass',tube(6.16,6.,12.25,c=.02,n=n).translate((0,0,6.125))+walls-mouths)
    A('whistle stem casing','brass',tube(1.5,1.26,12.1,n=20).translate((0,0,6.1))); dm=[(3.02*math.cos(a),12.25+2.05*math.sin(a)) for a in np.linspace(0,PI/2-.32,9)]; A('whistle cap','brass',rev([(3.3,12.15),(3.32,12.5)]+[(r+.1,z+.12) for r,z in dm[1:]]+[(.65,14.45),(.65,14.2)]+[(r-.02,z-.02) for r,z in dm[::-1]],n=n)); A('whistle stem','turned',cyl(1.1,18.4,n=20).translate((0,0,6.2))); A('whistle stem nut','brass',_hex(2.1,.95).translate((0,0,14.4))-cyl(1.08,99,c=0)); A('whistle cap nut','brass',_hex(2.1,.85).translate((0,0,15.4))+dome(1.75,.95).translate((0,0,16.2)))
    A('whistle lip disc','brass',rev([(0,-.02),(2.81,-.02),(2.7,-.28),(1.3,-.4),(1.2,-1.5),(0,-1.5)],n=n)-cyl(1.09,9,c=0)); A('whistle bowl','brass',rev([(3.0,-.02),(3.2,-.02),(3.24,-.25),(3.0,-.9),(2.3,-1.75),(1.75,-2.15),(1.75,-2.6),(1.3,-2.6),(1.3,-2.),(2.1,-1.55),(2.75,-.85),(2.95,-.3)],n=n)); A('whistle bowl hexagon','brass',_hex(3.3,.8).translate((0,0,-3.4))-cyl(2.4,9,c=0)); A('whistle riser','brass',rev([(0,-1.5),(1.18,-1.5),(1.18,-5.2),(.9,-5.4),(.9,-7.5),(0,-7.5)])-cyl(1.09,3.1,c=0).translate((0,0,-1.5)))
    body=rev([(1.2,-3.4),(1.65,-3.4),(1.72,-3.7),(1.72,-5.5),(1.5,-5.6),(1.62,-5.8),(1.62,-7.6),(1.2,-7.6)]); ch=uni([rev([(0,-5.6),(1.35,-5.6),(1.4,-5.4),(1.4,-3.3),(1.2,-2.9),(0,-2.9)]).translate((4,0,0)),box(3.2,1.9,2.4,.25,(2.6,0,-4.5)),box(1.0,.9,3.,.15,(5.3,0,-5.4))])-cyl(2.42,20,c=0)-uni([cyl(1.6,1.5,c=0).translate((4,0,-3.9)),cyl(.66,9,c=0).translate((4,0,-5)),box(3,.9,.55,0,(2.6,0,-3.9)),box(2.6,.9,.55,0,(2.4,0,-5.05)),box(2.,.52,3.4,0,(6.25,0,-5.5))]); A('whistle valve body','brass',body+ch); A('whistle base','brass',_hex(3.9,1.3).translate((0,0,-8.9))+cyl(2.3,1.2).translate((0,0,-9.4))+cyl(3.0,.4).translate((0,0,-7.7))-cyl(1.12,2.6,c=0).translate((0,0,-8.9))); A('whistle valve cap','brass',rev([(0,0),(1.05,0),(1.05,.25),(.8,.9),(.35,1.35),(0,1.4)]).translate((4,0,-2.95)))
    A('whistle valve','turned',uni([cyl(.62,3.9).translate((4,0,-5.1)),rev([(0,-4.),(.7,-4.),(.86,-3.6),(0,-3.6)]).translate((4,0,0))])); A('whistle lever','forged',uni([ext(outline([(3.4,-7.35),(5.4,-7.6),(6.4,-7.0),(6.6,-5.8),(6.05,4.6),(5.5,4.6),(5.7,-5.6),(5.3,-6.6),(3.4,-6.9)],.3),.45,'y',c=.05),turn(tube(1.3,.75,.45),'y').translate((5.78,0,5.1))])); A('whistle lever pin','turned',cyl(.5,1.5,'y').translate((5.55,0,-6.6))); A('whistle lever spring','steel',ext([(5.3,-6.),(5.42,-6.),(5.62,1.),(5.4,1.4),(5.3,1.3),(5.5,.9)],.4,'y')); A('lever pin cotter','steel',cotter(.12,.9).translate((5.55,.62,-6.6)))
    e=(T@np.array((0,0,-10.*k,1)))[:3]; S.add('whistle elbow','brass',hollow([foot+(.1,0,0),foot+(-.9,0,0),e-ax*.2,e+ax*.01],2.3,1.3,1.6)); F=face(*foot,(-1,0,0)); S.add('whistle flange','cast',cyl(5.6,.6,c=.06).translate((0,0,.35))-cyl(2.28,3,c=0)-uni([cyl(.56,3,c=0).translate((2.15*math.cos(a),2.15*math.sin(a),0)) for a in np.arange(4)*PI/2+PI/4]),F)
    global WHISTLEYE,WHISTLT; WHISTLEYE=(T@np.array((5.78*k,0,5.1*k,1)))[:3]; WHISTLT=T
# ------------------------------------------------------------------ hand rails: posts where the photograph has them
def handrails():
    XP=[-205.1,-125.,-44.,33.5,113.,196.]; z=135.; od=1.05; zc=L.SBZ; Rr=48.4      # Rr: radius of the arch over the smokebox, fig. 4
    ys=lambda x,s: abs(sk(x,z,s)[0][1]); yr={s:[ys(-205.1,s)+3.3,ys(-125,s)+3.3,ys(-44,s)+3.3,ys(33.5,s)+3.3,44.6,45.2] for s in(1,-1)}; rp=lambda x,s: np.array((x,s*float(np.interp(x,XP,yr[s])),z)); ring=lambda x,a,s,R=Rr: np.array((x,s*R*math.cos(math.radians(a)),zc+R*math.sin(math.radians(a))))
    def post(T,l,base):
        S.add('hand rail stanchion','paint_black',ball(1.9,20).translate((0,0,l))+uni([cyl(1.55,.35,'x').translate((d,0,l)) for d in(-1.1,1.1)])+rev([(0,.2),(.48,.2),(.48,1.34),(.8,1.39),(.8,1.6),(.42,1.82),(.4,l-1.2),(.62,l-.8),(0,l-.8)],n=18)-cyl(od+.03,9,'x',c=0).translate((0,0,l)),T)
        if base: S.add('stanchion base','paint_black',seat(rev([(0,-1.9),(1.75,-1.9),(1.75,.3),(1.15,.3),(1.0,1.2),(0,1.2)],n=24),T)-cyl(.8,9,c=0),T); S.add('stanchion base stud','steel',rivet(.4),[T@P(1.4*math.cos(a),1.4*math.sin(a),.3) for a in(0,PI/2,PI,1.5*PI)])
        S.add('stanchion set screw','turned',head(.26,True)+shank(.26,.4),T@P(0,0,l+.92)); S.add('stanchion cotter','steel',cotter(.13,1.3),T@P(0,0,.85))      # the collars either side of the ball are one piece with it: as loose rings they could never come onto a rail that stands in its posts
    for s in(1,-1):
        pts=[rp(x,s) for x in(-209.6,*XP[1:5],XP[5],203.)]+[ring(x,a,s) for x,a in((210.,21.6),(215.5,25.),(218.4,31.),(219.,38.),(219.,46.),(219.,54.),(219.,62.),(219.,70.),(219.,78.),(219.,86.),(219.,90.))]; pc=lambda x,d: rp(x,s)+(d,0,0)      # three lengths a side, none over 20 ft: butted under split sleeves at x -85 and 150
        for l_ in([p for p in pts if p[0]<-85]+[pc(-85.,-.01)],[pc(-85.,.01)]+[p for p in pts if -85<p[0]<150]+[pc(150.,-.01)],[pc(150.,.01)]+[p for p in pts if p[0]>150]): S.add('hand rail','paint_black',pipe(l_,od,1.2),tag='scaled')
        for x in XP[:-1]: c=rp(x,s); q=np.array((x,s*ys(x,s),z)); post(fr(q,(0,s,0)),float(np.linalg.norm(c-q)),False)
        c=rp(XP[-1],s); a=math.degrees(math.atan2(c[2]-zc,abs(c[1]))); p_,n=at(XP[-1],a if s>0 else 180-a); post(fr(p_,n),float((c-p_)@n),True)      # square to the smokebox, so that all four studs have the sheet under them
        a=36.; q=ring(219.,a,s,Rr); n=np.array((0,s*math.cos(math.radians(a)),math.sin(math.radians(a)))); p_=at(219.,a if s>0 else 180-a)[0]; post(fr(p_,n,(0,-n[2],n[1])),float((q-p_)@n),True)
        S.add('hand rail end knob','paint_black',uni([ball(1.75,20),rev([(0,.5),(.7,.5),(.75,1.3),(0,1.3)],'x')])-cyl(1.07,3,'x',c=0).translate((2.,0,0)),P(*(rp(-209.6,s)-(.6,0,0))),tag='assumed')
        for x in(-85.,150.): c,u=rp(x,s),rp(x+1,s)-rp(x-1,s); S.add('hand rail sleeve','paint_black',tube(1.5,od,2.6,'x')^box(9,4,9,0,(0,2.005,0)),[fr(c,(0,0,1),u),fr(c,(0,0,1),u)@P(rx=180)],tag='assumed'); S.add('hand rail sleeve pin','turned',taperpin(.25,1.7).rotate((90,0,0)),[fr(c,(0,0,1),u)@P(d) for d in(-.8,.8)])
        # short grab iron at the front of the smokebox, figs. 2 and 4: from the height of its centre down 22 in, 6 in off the shell
        gx=211.; g=[ring(gx,-a_,s,48.6) for a_ in np.linspace(-1.3,27.2,9)]; S.add('grab iron on the smokebox','paint_black',pipe(g,od,1.),tag='assumed')
        for a_ in(0.,24.): n=np.array((0,s*math.cos(math.radians(a_)),-math.sin(math.radians(a_)))); p_=at(gx,-a_ if s>0 else 180+a_)[0]; post(fr(p_,n,(0,-n[2],n[1])),48.6-float(np.linalg.norm(p_-(gx,0,zc))),True)
    n=np.array((0,0,1.)); p_=at(219.,90)[0]; post(fr(p_,n,(0,1,0)),zc+Rr-p_[2],True)
# ------------------------------------------------------------------ joints taken from the neighbours
PUMP_S=(-64.1,52.8,92.3); PUMP_X=(-21.2,52.8,92.3); BLOW0=(-228.,49.5,118.); BLOW1=(152.6,44.5,98.4); TURRET=(-218.6,27.,167.3); OILZ=165.1; XU,XL=-224.96,-224.77; SBOX=(46.,20.6,160.6); BANDS=(-230.8,-167,-122,-68.4,-8.1,70.5,149.2)
CHEST=0
def off(xs,m=2.4): "keep clips off the jacket bands"; return [x+(m-abs(x-b)+.0)*(1 if x>=b else -1) if (b:=min(BANDS,key=lambda q:abs(q-x))) is not None and abs(x-b)<m else x for x in xs]
def ferrule(p,od,n=(1,0,0)): "collar on the front face of the cab's front sheet: x XU above z 145.6, XL below"; e=.52 if od<1 else 1.; b=cyl(od+.03,9,c=0); T=face(*p,n); S.add('pipe collar on the cab front','cast',rev([(0,0),(od/2+e,0),(od/2+e,.25),(od/2+.4*e,.4),(od/2+.35*e,.9),(0,.9)])-b,T); S.add('pipe collar screw','turned',rivet(.3*e**.5),[T@P((od/2+.7*e)*math.cos(a),(od/2+.7*e)*math.sin(a),.26) for a in(1.35,3.4,4.95)])
def dcock(p,n,d,pre): "small drain or frost cock on the under side of a pipe"; k=cock(.5); T=fr(np.array(p)+np.array(n,float)*.9,d,n)@P(rx=0); put(k,T,pre)
# ------------------------------------------------------------------ under the cab deck: copper feed pipes from the backhead builder's injectors to the tender hoses, and the overflow pipes
FEED0=(-267.4,24.25,62.); OVER0=(-267.4,14.3,62.)
def tf(s,T): return s.transform(np.asarray(T)[:3].tolist())
def cabpipes():
    # Engineering, 1 Sept 1916, figs. 74 to 76: water supply 2 3/4 in copper, turning back under the frame to a union at x -302; overflow 3 in wrought iron, sloping 30 degrees to an open end 11 in above the rail in line with the end of the frame, |y| 34, held by a strap. The photograph of 1737 shows the overflow's end in the same place.
    # Between z 61 and 40 the overflow goes round outside the frame, for inside it our rear casting fills the room (assumed)
    for s in(1,-1):
        T0=lambda q:[np.array((x,s*y,z)) for x,y,z in q]; od=2.75; q=path(T0([FEED0,(-267.6,24.25,34.6),(-269.3,25.,31),(-273.5,25.25,28.2),(-297.,25.25,26.9),(-302.3,25.25,26.9)]),5.); S.add('injector feed pipe','copper',hollow(q,od,2.45,0),tag='printed'); unions(q,od,[4.5],'feed pipe'); dcock(np.array((-284.,s*25.25,26.4)),(0,0,-1),(1,0,0),'feed pipe frost cock'); e=q[-1]; u=e-q[-2]
        S.add('feed pipe hose union','brass',uni([rev([(1.385,-1.6),(1.75,-1.55),(1.75,-.6),(2.35,-.5),(2.35,-.1),(1.385,-.1)]),rev([(1.385,-.1),(1.95,-.1),(1.95,1.5),(1.385,1.5)])]),fr(e,u,(0,0,1)),tag='assumed')
        o=3.; r=path(T0([OVER0,(-267.4,14.3,60.2),(-271.5,20,58.4),(-271.5,29.6,57),(-271.5,29.6,42),(-272.,31.5,29.5),(-276.5,34,22.),(-295.,34,11.35)]),2.6); S.add('injector overflow pipe','paint_black',hollow(r,o,2.7,0),tag='printed'); unions(r,o,[25.5],'overflow pipe'); a=[r[-1]*.4+r[-2]*.6,r[-1]]; S.add('lime streak on the overflow','lime',M.batch_hull([ball(1.,10).scale((1,1,.12)).translate(tuple(np.array(c)+(-.0,0,-1.48))) for c in(a[1]+(a[0]-a[1])*.05,a[1]+(a[0]-a[1])*.35)])-hollow([a[0]*3-a[1]*2,a[1]*1.2-a[0]*.2],o,.1,0))
        # strap of the overflow, figs. 74 and 75: a pad bolted to the sloping underside of the rear casting's arm ((|y| 41.7, z 44.5) to (23.2, 32.2), scaled), a bar hanging straight above the pipe, and two half bands with a bolt above and a bolt below the pipe
        C=np.array((-285.,s*34.,17.12)); T=np.eye(4); T[:3,0]=(.866,0,.5); T[:3,1]=(0,1,0); T[:3,2]=(-.5,0,.866); T[:3,3]=C; hb=lambda e: uni([(cyl(3.86,2.6,'x',c=0)^box(4,3,9,0,(0,e*1.55,0))),*[box(2.6,.4,2.,.06,(0,e*.25,d*2.55)) for d in(-1,1)]])-cyl(o+.16,9,'x',c=0)
        sl=lambda y: 44.5-(41.7-y)*.6649; th=math.atan(.6649); pad=box(3.,7.4,.5,.06,(0,0,-.26)).rotate((math.degrees(th)*s,0,0)).translate((-286.8,s*36.95,sl(36.95)))
        S.add('overflow pipe strap','forged',uni([tf(hb(s),T),M.hull(uni([tf(box(2.6,.4,.3,.05,(0,s*.25,3.4)),T),box(2.6,.4,.3,.05,(-286.8,s*34.25,21.6))])),box(2.6,.4,17.6,.05,(-286.8,s*34.25,30.25)),pad]),tag='scaled'); S.add('overflow pipe strap, inner half','forged',tf(hb(-s),T),tag='scaled')
        S.bolts('overflow strap bolt',.625,[T@face(0,s*.45,d*2.9,(0,s,0)) for d in(-1,1)],.9)
        S.bolts('overflow strap pad bolt',.75,[face(-286.8,s*(y_+.52*math.sin(th)),sl(y_)-.52*math.cos(th),(0,s*math.sin(th),-math.cos(th))) for y_ in(35.4,38.2)],1.32)
        # clip of the feed on the frame
        z=38.; y=24.4; S.add('pipe bracket on the frame','forged',uni([box(3.4,.7,3.6,.1,(-267.6,s*20.86,z)),box(1.2,3.,.8,.08,(-267.6,s*22.,z)),box(2.8,.4,1.6,.08,(-267.6,s*22.9,z))])-cyl(od+.02,9,c=0).translate((-267.6,s*y,z)),tag='assumed'); S.add('pipe U bolt','steel',pipe([(-267.6-od/2-.3,s*22.1,z),(-267.6-od/2-.3,s*(y+od/2+.27),z),(-267.6+od/2+.3,s*(y+od/2+.27),z),(-267.6+od/2+.3,s*22.1,z)],.45,od*.5+.27)); S.add('pipe U bolt nut','steel',nut(.45),[face(-267.6+w*(od/2+.3),s*22.68,z,(0,-s,0)) for w in(-1,1)]); S.add('pipe bracket bolt','steel',head(.6)+shank(.6,2.),[face(-267.6+w,s*21.22,z+v,(0,s,0)) for w in(-1.15,1.15) for v in(-1.2,1.2)])
# ------------------------------------------------------------------ sanders: from the outlet flanges of the sand box to the rail ahead of drivers 1 and 2; the one slant pipe of the photograph on each side
def trapat(s): "frames of the sand box outlet and of the flat trap box lower on the barrel (z 153 on the photograph)"; c=np.array((SBOX[0],s*SBOX[1],SBOX[2])); n=np.array((0,s*.62,.78)); n/=np.linalg.norm(n); T0=fr(c+n*.9,n); T=fr(*at(46.,48. if s>0 else 132.)); return T0,T,1 if T[2,1]<0 else -1
def sanders():
    for s in(1,-1):
        T0,T,sg=trapat(s); c,n=T0[:3,3],T0[:3,2]; A=lambda n_,m,q,Q=None,**k: S.add(n_,m,q,[T@a for a in Q] if Q is not None else T,**k); ang=lambda a:a if s>0 else 180-a
        nk=[c+n*.2,c+n*2.6,at(46,ang(57.5),2.7)[0],at(46,ang(51.),1.8)[0]]; S.add('sand neck from the box to the trap','paint_black',(cyl(5.6,.6,c=.06).translate((0,0,.3)).transform(T0[:3])+pipe(nk,2.6,1.7))-pipe([c-n]+nk[1:],1.5,1.7)-uni([cyl(.5,3,c=0).transform((T0@P(2.25*math.cos(a),2.25*math.sin(a),0))[:3]) for a in np.arange(4)*PI/2+PI/4]))
        A('sand trap','paint_black',uni([box(10.6,5.0,2.5,.3,(0,0,1.85)),box(3.4,1.6,1.9,.3,(3.2,sg*3.,1.75))]+[cyl(1.3,.9,c=.04).translate((x,y,.4)) for x in(-4.,4.) for y in(-1.6,1.6)])-uni([box(9.6,4.0,1.7,.1,(0,0,1.95)),cyl(2.5,1.6,'y',c=0).translate((0,-sg*2.4,1.8)),cyl(1.4,3,'y',c=0).translate((3.2,sg*3.,1.75)),cyl(.72,1.4,'x',c=0).translate((5.2,-sg*1.2,1.9))]),tag='scaled'); K=[T0@P(2.25*math.cos(a),2.25*math.sin(a),0) for a in np.arange(4)*PI/2+PI/4]; S.add('sand neck stud','steel',cyl(.44,1.9).translate((0,0,.3)),K); S.add('sand neck nut','steel',nut(.45),[k_@P(0,0,.6) for k_ in K]); A('sand trap lid','paint_black',box(10.8,5.2,.35,.08)-box(1,1,1,0,(0,0,9)),[P(0,0,3.28)]); A('sand trap lid screw','steel',head(.38)+shank(.38,1.),[P(x,y,3.45) for x in(-4.7,0,4.7) for y in(-2.05,2.05)]); A('sand trap lid handle','paint_black',pipe([(-1.6,0,0),(-1.6,0,1.),(1.6,0,1.),(1.6,0,0)],.36,.4),[P(0,0,3.4)]); A('sand in the trap','firebrick',ext([(-4.7,-1.95),(4.7,-1.95),(4.7,1.95),(-4.7,1.95)],.9),[P(0,0,1.55)]); A('sander jet','brass',turn(_hex(1.1,.6),'x')+cyl(.7,1.,'x').translate((-.48,0,0))-cyl(.54,.52,'x',c=0).translate((.44,0,0)),[P(5.7,-sg*1.2,1.9)])
        st=(T@np.array((3.2,sg*3.6,1.75,1)))[:3]; so=(T@np.array((3.2,sg*5.2,1.75,1)))[:3]; od=1.66; up=[st,so]+along(s,[(54.5,144.8,1.85),(97.4,93.5,1.85)],5)+[np.array((98.4,s*37.,85.4))]; q=path(up,3); S.add('sand pipe','paint_black',hollow(q,od,1.38,0),tag='assumed'); unions(q,od,[9.],'sand pipe'); clamps(q,od,off([60,78,91]),s,'sand pipe')
        Y=np.array((98.2,s*36.4,83.4)); S.add('sand pipe breeches','cast',uni([pipe([Y+(-.9,-s*.4,2.),Y,Y+(4.2,-s*.6,-1.6)],2.5,1),pipe([Y+(-.5,0,1.),Y+(-1.4,0,-.6),Y+(-5.,-s*.0,-1.9)],2.5,1)])); Yf,Yb=Y+(4.,-s*.6,-1.5),Y+(-4.8,0,-1.85)
        rr=lambda t: float(np.interp(t,[-.32,-.15,.1,.22],[41.32,41.8,41.8,41.32])); a=np.linspace(.62,-.80,11);      # close round the tyre all the way: behind the guide yoke (its back edge x 123.5 at |y| 30), and      # lower half 2 in nearer the tyre: on a 12 degree curve the engine truck wheel swings to x 122.2
        f=[Yf,np.array((106,s*35,79.)),np.array((112.4,s*31.4,71.))]+[np.array((83+rr(t)*math.cos(t),s*30.3,40+rr(t)*math.sin(t))) for t in a]+[np.array((83+rr(-1)*math.cos(-.88),s*29.8,5.6))]; q=path(f,2.5); S.add('sand pipe to driver 1','paint_black',hollow(q,od,1.38,0),tag='assumed'); unions(q,od,[2.6,17.],'sand pipe')
        g=[Yb,np.array((74,s*34.7,80.6)),np.array((60,s*34.75,80.)),np.array((41,s*34.4,79.5)),np.array((37.3,s*34,74.5)),np.array((37.3,s*34,58.3)),np.array((41.6,s*34,45.5)),np.array((41.6,s*34,30)),np.array((40.,s*33.2,23)),np.array((34.,s*31.,12)),np.array((24.6,s*29.8,5.4))]; q2=path(g,5); S.add('sand pipe to driver 2','paint_black',hollow(q2,od,1.38,0)); unions(q2,od,[2.6,-14],'sand pipe')
        for Q in(q,q2): e_,u=Q[-1],Q[-1]-Q[-2]; N=fr(e_,u); S.add('sand nozzle','cast',(cyl(2.5,2.2,c=.08).translate((0,0,-1.9))+cone(2.2,1.5,1.8).translate((0,0,-.0)))-cyl(1.2,9,c=0),N); S.add('sand nozzle set screw','turned',head(.3,True)+shank(.3,.41),N@P(1.24,0,-1.9)@P(ry=90))
        S.add('sand pipe clip on the link bracket','steel',uni([cyl(od+.36,.9,c=0).translate((0,0,59.)),box(5.0,1.5,.35,.04,(3.2,-1.35,59.095)),box(1.5,1.9,.35,.04,(1.1,-.75,59.095))])-cyl(od,140,c=0),P(37.3,34.,0) if s>0 else mir(P(37.3,34.,0)))
        for n_,q_,z_ in(('sand clip bolt',head(.45)+shank(.45,1.85),58.92),('sand clip bolt nut',nut(.45),60.12)): S.add(n_,'steel',q_,[face(x_,s*32.6,z_,(0,0,-1 if z_<59 else 1)) for x_ in(40.2,42.4)])
        # the pipe goes down ahead of the edge of the main tyre and not beside its face: 41.3 in from the axle, so .5 clear of the tread, and .7 behind the next tyre; its outer side lies 1.2 in inside the rod, .54 when wheel and rod are worn to the limit (.625, motion)
        # driver 2: the pipe passes outside the wheel, so the arm goes through between the flange (x 39.3 at this height) and the brake hanger; its foot sits on the lower rail behind the cross-tie's bolts
        for x,y,z in[(lambda w:(w[0],abs(w[1]),23.))([np.interp(23.,[p[2] for p in q2[::-1]],[p[k] for p in q2[::-1]]) for k in(0,1)])]: S.add('sand pipe bracket','forged',uni([box(2.6,.6,10.3,.08,(36.2,s*24.3,27.65)),box(6.,.9,.9,.08,(37.75,s*24.45,z)),box(.85,y-24.9,.8,.06,(x,s*(y+23.)/2,z)),box(3.2,.35,1.3,.06,(x,s*(y-od/2-.17),z))])); S.add('sand pipe U bolt','steel',pipe([(x-1.2,s*(y-od/2-.9),z),(x-1.2,s*(y+1.2),z),(x+1.2,s*(y+1.2),z),(x+1.2,s*(y-od/2-.9),z)],.36,1.17)); S.add('U bolt nut','steel',nut(.36),[face(x+d,s*(y-od/2-.36),z,(0,-s,0)) for d in(-1.2,1.2)]); S.bolts('sand bracket bolt',.6,[face(36.2,s*24.6,z_,(0,s,0)) for z_ in(30.4,32.)],1.4,nuts=False)
        # clip of the pipe to driver 1: its arm passes in front of the flange (x 124.1), below the guide yoke's foot
        z=38.2; x=83+math.sqrt(41.8**2-(40-z)**2); S.add('sand pipe bracket, driver 1','forged',uni([box(1.4,.6,3.0,.08,(125.6,s*24.3,z)),box(.75,7.4,1.,.06,(125.6,s*27.9,z)),box(.9,2.7,2.6,.06,(125.5,s*30.3,z))])-hollow([np.array((x-.07,s*30.3,z-3)),np.array((x-.07,s*30.3,z+3))],od+.02,.1,0)); S.add('sand pipe strap','steel',pipe([(126.6,s*29.1,z),(x-od/2-.12,s*29.1,z),(x-od/2-.12,s*31.5,z),(126.6,s*31.5,z)],.24,.9)); S.add('sand strap nut','steel',nut(.25),[face(125.96,s*y_,z,(1,0,0)) for y_ in(29.1,31.5)]); S.bolts('sand bracket bolt',.6,[face(125.6,s*24.6,z+d,(0,s,0)) for d in(-1.,1.)],1.4,nuts=False)
# ------------------------------------------------------------------ air to the sanders: from the brakes builder's riser at x 60, up beside the jacket bands (at 70.5 and 102), painted: the photograph shows nothing there
def airpipes():
    od=.5; up=lambda x,A,h=.75:[at(x,a,h)[0] for a in A]
    def jet(S0): T0,T,sg=trapat(S0); return (T@np.array((5.9,-sg*1.2,1.9,1)))[:3]
    r_a=lambda a: .53 if 152<a<190 else .9
    A=(208,196,184,172,160,148,136,124,112,100,90,80,70,62); jr_,jl=jet(-1),jet(1); x=74.; q=path([np.array((60,-45.4,94.4)),np.array((60,-45.3,96.8)),np.array((63.,-42.2,100.5)),at(68,201,.72)[0]]+[at(x,a,r_a(a))[0] for a in A[1:-1]]+[jl+np.array((8.,.9,.9)),jl+np.array((1.6,0,0)),jl],2.); mp=pipe(q,od,0); S.add('sander air pipe','paint_black',mp); unions(q,od,[1.6,-2.2],'air pipe')
    t=at(x,132,.75)[0]; r=path([t,t+np.array((-4,0,0)),jr_+np.array((9.,-.6,-.6)),jr_+np.array((1.6,0,0)),jr_],1.6); br=pipe(r,od,0); S.add('sander air pipe, right branch','paint_black',br); unions(r,od,[-2.2],'air pipe'); c,n=at(x,132,.75); T=fr(c,n,(0,-n[2],n[1])); S.add('sander air tee','paint_black',cyl(1.05,2.2,'x')+cyl(1.0,1.3,'y').translate((0,.6 if (T@np.array((0,1,0,0)))[0]<0 else -.6,0))-cyl(od,9,'x',c=0)-(mp+br).transform(np.linalg.inv(T)[:3]),T)
    S.add('reducing bush on the riser','brass',_hex(1.3,.55)+cyl(1.0,.3).translate((0,0,.4))-cyl(od,3,c=0),[P(q_,-45.4,94.45) for q_ in(60,)])
    for a in(144,112,84): c,n=at(x,a); put(clamp(od,.75),fr(c,n,(0,-n[2],n[1])),'air pipe')
# ------------------------------------------------------------------ lubricator oil pipes: five from the cab over the firebox roof; two cross to the right side, two serve the left, one the air pump. Ends: cylinders builder's unions at (177 and 191, -+33.5, 87)
OILP=None
def oilpipes():
    global OILP
    od=.5; R=lambda x,y,h: (roof(x,y),np.array((0,y/193.,.988)),h); B=lambda x,a,h:(at(x,a)[0],at(x,a)[1],h)
    G=[R(-226,20.4,OILZ-roof(-226,20.4)[2]),R(-218,20.4,1.7),R(-204,30,1.),R(-198,30,1.),R(-160,30,1.),R(-120,30,1.),R(-86,30,1.15),R(-79,30,.92),B(-66,51.5,1.15),B(-52,51.5,1.),B(-20,51.5,1.),B(-6,48,1.1),B(8,41,1.),B(40,40.5,1.25),B(47,38.3,3.2),B(60,38.3,3.2),B(68,40.5,1.),B(100,40.5,1.),B(126,40.5,1.)]
    lay=lambda i:[p+np.array((0,n[2],-n[1]))*(i-2)*(2. if p[0]<-80 else 1.8)+n*h for p,n,h in G]
    names=['oil pipe to the right steam chest','oil pipe to the right cylinder','oil pipe to the left steam chest','oil pipe to the left cylinder','oil pipe to the air pump']
    LINE={}
    for i in range(5):
        p=lay(i)
        if i==4: c_=sk(-98.,126.5,1,1.7)[0]; p=p[:6]+[roof(-101.,34.9,1.7),roof(-99.3,38.,2.1)]+[sk(-98.,z_,1,1.8 if z_>155 else 1.3)[0] for z_ in(158.5,156.,150.,143.,136.)]+[c_+(0,.1,1.2)]
        else:
            s=1 if i>1 else -1; k=i%2 if s<0 else i-2; x=140.-2*k if s>0 else 139.8+1.8*i; an=(28,14,0,-14) if s>0 else (52,66,80,94,108,122,136,150,164,178,190); ex=(177.,191.)[k]; z=(93. if s>0 else 96.1,95.6)[k]; y=s*((33.6,35.4) if s>0 else (35.9,38.))[k]
            p=p[:-1]+[at(x-9,40.5-(1. if s>0 else 2.2)*(i-2),1.)[0]]+[at(x,a,1.)[0] for a in an]+[np.array((x+1.2,s*(abs(sk(x+1.2,z+5,s,1.2+.2*k if s>0 else 2.45+.6*k)[0][1])),z+5.)),np.array((x+7,s*abs(sk(x+7,z,s,2.4 if s>0 else 2.26+.9*k)[0][1]),z)),np.array((157.,y,z)),np.array((ex-5.,s*(min(abs(y),34.9) if s>0 else abs(y)),min(z,94.) if s>0 else z)),np.array((ex,s*33.5,min(z-.4,92.8))),np.array((ex,s*33.5,87.4))]
        q=path(p,1.6); LINE[i]=np.array(q); OILP=pipe(q,od,0); S.add(names[i],'paint_black',OILP); a,b=lay(i)[0],lay(i)[1]; ferrule((XU,a[1],a[2]),od); unions(q,od,[12.,-3.],'oil pipe')
        if i<4: S.add('oil pipe reducing union','brass',_hex(1.35,.7)+cyl(.95,1.7).translate((0,0,.4))-cyl(od+.01,1.64,c=0).translate((0,0,.7)),P(*(q[-1]+(0,0,.1)))); S.add('clip on the smokebox','steel',uni([box(1.,.2,1.6,.03,(0,-.35,0)),box(1.,1.6,.2,.03,(0,.4,-.7))])-cyl(od,3,'x',c=0),P(157,y,z,rx=0 if s>0 else 180))
    def lie(x,ids):
        "seat of a clip under the pipes ids where they pass x: frame on the skin, height of the pipes over it, their spacing"
        Q=[]
        for k in ids:
            q=LINE[k]; m=[a+(b-a)*(x-a[0])/(b[0]-a[0]) for a,b in zip(q,q[1:]) if min(a[0],b[0])<=x<=max(a[0],b[0]) and abs(b[0]-a[0])>1e-6][0]; Q.append(m)
        Q=np.array(Q); c=Q.mean(0); w=Q[-1]-Q[0]; g=float(np.linalg.norm(w))/(len(ids)-1); w/=np.linalg.norm(w); n=np.array((0,-w[2],w[1])); n=n if n@(c-(0,0,121))>0 else -n; ends=[hit(c+w*e+n*9,-n) for e in(-g*(len(ids)-1)/2,0.,g*(len(ids)-1)/2)]; h=min(float((c-e_[0])@n) for e_ in ends if e_ is not None); T_=np.eye(4); T_[:3,0]=(1,0,0); T_[:3,1]=np.cross(n,(1,0,0)); T_[:3,2]=n; T_[:3,3]=c-n*h; return T_,h,g
    for xs,ids,nm in(([-190,-184,-150,-138,-112],range(5),'five'),([-94,-60,-26,22,34,76,92,112],range(4),'four')):
        for x in off(xs): T_,h,g=lie(x,list(ids)); put(rack(od,h,len(ids),g),T_,nm)
    for a in(58,82,106,130,154,176): c,n=at(140.7,a,.03); put(rack(od,1.,2,1.8),fr(c,n,(0,-n[2],n[1])),'two')
    for a in(20,-6): c,n=at(139.,a,.03); put(rack(od,1.,2,2.),fr(c,n,(0,-n[2],n[1])),'two')
# ------------------------------------------------------------------ air pump pipes and blower, left side
def pumppipes():
    od=1.66; T0=np.array(TURRET); p=[T0,T0+(0,8,.2),np.array((-214.,42.5,162.))]+[sk(-202.2,z,1,1.5)[0] for z in(152,144,136)]+along(1,[(-200.,126.5,1.6),(-90,126.5,1.6)])+[sk(-80,121.5,1,3.9)[0],sk(-74.5,108,1,4.2)[0],np.array((-73.,51.6,97.5)),np.array((-70.5,52.8,92.3)),np.array(PUMP_S)-(.05,0,0)]; q=path(p,3.2); S.add('air pump steam pipe','paint_black',hollow(q,od,1.4,0)); clamps(q,od,off([-180,-155,-110]),1,'pump steam pipe'); unions(q,od,[2.4,-28.],'pump steam pipe')
    c,n=sk(-140,126.5,1,1.6); gl=globe(1.35); b=cyl(od,30,'x',c=0); st,bo=gl['valve stem'][1],gl['valve bonnet'][1]; gl['valve body']=('brass',gl['valve body'][1]-b-st-bo); gl['valve bonnet']=('brass',bo-st); put(gl,fr(c,n),'pump throttle')
    c=sk(-98.,126.5,1,1.6)[0]; S.add('oil tee on the pump steam pipe','brass',cyl(2.5,3.2,'x')+cyl(1.1,1.7).translate((0,.1,1.4))-b-(OILP.translate(tuple(-c)) if OILP is not None else cyl(od,.1).translate((0,0,99))),P(*c)); dcock(np.array((-73.,51.6,97.5))+(-.83,0,-.0),(-1,0,0),(0,0,1),'pump steam drain')
    od=1.9; p=[np.array(PUMP_X)+(.05,0,0),np.array((-13,52.8,92.4)),np.array((-4,50.6,97.)),np.array((6,49.4,101.4))]+along(1,[(20,101.8,4.4),(112,101.8,3.4),(128,105,3.4),(146,120,3.6)])+[np.array((154,43.6,128.)),np.array((160.4,43.6,128.))]; q=path(p,4.); S.add('air pump exhaust pipe','paint_black',hollow(q,od,1.61,0)); clamps(q,od,off([28,58,82,110,131]),1,'exhaust pipe'); unions(q,od,[92.],'exhaust pipe')
    S.add('exhaust reducing coupling','cast',uni([_hex(3.2,2.2).rotate((0,90,0)),cyl(2.7,3.4,'x').translate((1.1,0,0))])-cyl(od+.01,3.,'x',c=0).translate((-1.1,0,0))-cyl(2.385,4,'x',c=0).translate((2.4,0,0)),P(160.,43.6,128.)); S.add('exhaust nipple to the smokebox','paint_black',cyl(2.375,7.8,'x')-cyl(2.07,9,'x',c=0),P(164.4,43.6,128.))
    od=1.315; p=[np.array(BLOW0),np.array((-219,49.5,118.))]+along(1,[(-205,118.6,1.7),(-150,121.4,1.5),(-82,121.4,1.5),(-20,121.4,1.5),(-8,116.,1.5),(4,101,1.6),(12,96.4,1.6),(60,96.4,1.6),(80,96.4,3.7),(100,96.4,3.7),(122,96.4,1.8)])+[np.array((144,44.4,99.)),np.array(BLOW1)-(.2,0,0)]; q=path(p,4); S.add('blower pipe','paint_black',hollow(q,od,1.05,0)); clamps(q,od,off([-196,-158,-130,-106,-52,-24,40,92]),1,'blower pipe'); unions(q,od,[7.,170],'blower pipe'); ferrule((XL,49.5,118.),od); dcock(on(q,[266])[0][0]-(0,0,.6),(0,0,-1),(1,0,0),'blower drain')
# ------------------------------------------------------------------ pipe up behind the stack: the photograph shows it on the right side; its use is not printed
def stackpipe():
    od=1.315; x=143.97; p=[np.array((116.4,-47.,77.5)),np.array((116.4,-47.,93.5)),np.array((126,-43.,93.5)),]+along(-1,[(132,93.5,1.3)])+[at(x,a,1.43)[0] for a in(210,204,197,190,183,176,169,162,155,148,141,134,127,120,113,106,96)]+[np.array((x,0,161.3)),np.array((147.3,0,161.3))]; q=path(p,2.6); S.add('pipe to the stack, right side','paint_black',hollow(q,od,1.05,0),tag='assumed')
    for a in(192,166,138,104): c,n=at(x,a); put(clamp(od,1.43),fr(c,n,(0,-n[2],n[1])),'stack pipe')
    L_=on(q,np.arange(0,150,.5)); i=min(range(len(L_)),key=lambda i:abs(L_[i][0][2]-125) if L_[i][0][0]>140 else 99); put(un(od,'paint_black'),fr(L_[i][0],L_[i][1],(1,0,0)),'stack pipe'); unions(q,od,[8.],'stack pipe'); thimble(116.4,-47.,od,ZF); S.add('stack pipe cap below the board','paint_black',_hex(2.4,1.2)+cyl(1.6,.6).translate((0,0,1.3))-cyl(1.32,2,c=0).translate((0,0,1.88)),P(116.4,-47,76.6))
# ------------------------------------------------------------------ air to the cylinder cocks: up through the front board to the cylinders builder's union at (161.5,-33.5,85.5)
def cockair():
    od=.84; q=path([np.array((126,-45,76.5)),np.array((126,-45,88.6)),np.array((148,-45,88.6)),np.array((157,-33.9,89.6)),np.array((161.5,-33.5,89.6)),np.array((161.5,-33.5,85.2))],2.); S.add('cylinder cock air pipe','paint_black',hollow(q,od,.7,0)); unions(q,od,[8.5,17.5,-1.7],'cock air pipe'); thimble(126,-45,od,ZF)
    for c,u in on(q,(20.,31.)): L_=c[2]-ZF-.1; S.add('pipe stand on the board','cast',uni([cyl(2.4,.35).translate((0,0,.18)),cyl(.8,L_).translate((0,0,L_/2)),cyl(1.6,1.,'x').translate((0,0,L_+.1))])-cyl(od,9,'x',c=0).translate((0,0,L_+.1)),fr((c[0],c[1],ZF+.095),(0,0,1),u)); S.add('pipe stand screw','turned',rivet(.3),[P(c[0]+.9*math.cos(a),c[1]+.9*math.sin(a),ZF+.42) for a in(.5,2.6,4.7)])
# ------------------------------------------------------------------ blow-off cocks on the firebox side sheets, with muffler and working rod
def blowoff(): # the cocks and their short pipes are the boiler builder's; the pipe goes on from (-121.2,-+40.8,44.9) to a mouth 9 in above the rail; on the left a rod, assumed, leads from the lever to the cab; its hand lever comes up through a slot in the side floor
    for s in(1,-1):
        q=path([np.array((-121.2,s*40.77,44.38)),np.array((-121.2,s*41.2,30.)),np.array((-121.2,s*41.6,14.)),np.array((-121.2,s*44.6,9.))],4.); S.add('blow-off pipe','paint_black',hollow(q,1.9,1.6,0),tag='assumed'); unions(q,1.9,[2.6],'blow-off pipe')
        if s<0: continue                                                   # no rod on the right: the one level line of the 1914 photograph there is the main reservoir pipe. That cock is opened at its own lever, from the ground. The rod on the left is assumed
        e=np.array((-119.,s*46.9,68.09)); Y=s*52.2; zr=72.2; r_=path([e+(-1.74,0,0),np.array((-121.2,s*47.1,68.09)),np.array((-122.9,s*50.25,68.12)),np.array((-130.,s*50.3,68.2)),np.array((-139.,Y,68.6)),np.array((-152.,Y,zr)),np.array((-238.6,Y,zr))],1.1); S.add('blow-off cock rod','steel',pipe(r_,.75,0,8),tag='assumed'); S.add('blow-off rod eye','forged',(cyl(1.5,.6)+box(1.7,.8,.6,.06,(-.9,0,0)))-cyl(.56,3,c=0),P(*e)); S.add('blow-off rod pin','turned',cyl(.54,2.1).translate((0,0,.15))+cyl(.95,.2).translate((0,0,1.02)),P(*e)); S.add('blow-off rod cotter','steel',cotter(.11,.8),P(*(e-(0,0,.6)),0,90,0))
        for x_,zp in((-165.1,76.4),(-197.1,75.6),(-221.1,75.0)):          # pads between the staybolt heads, arms over the pipes, eyes hanging from the arms
            y0=float(max(abs(fbox(x_+a_,zp+b_,s)[0][1]) for a_ in(-1.5,1.5) for b_ in(-.8,.8)))+.01; y1=abs(Y); S.add('rod guide','cast',uni([box(3.1,.5,1.7,.08,(x_,s*(y0+.25),zp)),box(1.,y1-y0+.3,.7,.06,(x_,s*(y0+y1+.3)/2,zp)),box(1.,.6,zp-zr,.06,(x_,Y,(zp+zr)/2)),cyl(1.25,1.4,'x').translate((x_,Y,zr))])-cyl(.8,9,'x',c=0).translate((x_,Y,zr))); S.add('rod guide screw','turned',head(.4)+shank(.4,1.06),[face(x_+q_,s*(y0+.5),zp,(0,s,0)) for q_ in(-1.1,1.1)])
        S.add('blow-off hand lever','forged',uni([ext(bar((0,-.6),(0,20.),.9,.6),.6,'y',c=.06),cyl(1.2,.7,'y').translate((0,0,9.8)),cyl(1.0,3.4,c=.2).translate((0,0,21.))])-cyl(.62,4,'y',c=0)-cyl(.62,4,'y',c=0).translate((0,0,9.8)),P(-240,Y,zr)); S.add('hand lever pin','turned',cyl(.6,2.2,'y'),P(-240,Y,zr)); S.add('hand lever jaw','forged',box(2.4,1.7,1.2,.08,(.3,0,0))-box(2.4,.66,3,0,(-.2,0,0))-cyl(.62,4,'y',c=0),P(-240,Y,zr))
        S.add('hand lever stand','cast',uni([box(1.6,.35,2.6,.06,(0,d*.62,1.3)) for d in(-1,1)]+[box(4.2,.35,.35,.05,(0,d*.62,.18)) for d in(-1,1)]+[box(.6,1.6,.35,.05,(d*1.8,0,.18)) for d in(-1,1)]+[box(1.2,.95,.35,.05,(d*1.5,e*1.1,.18)) for d in(-1,1) for e in(-1,1)]+[cyl(1.3,.35,'y').translate((0,d*.62,2.)) for d in(-1,1)])-cyl(.62,4,'y',c=0).translate((0,0,2.)),P(-240,Y,80.01)); S.add('hand lever fulcrum pin','turned',cyl(.6,2.0,'y'),P(-240,Y,82.01)); S.add('hand lever stand screw','steel',rivet(.3),[P(-240+d,Y+e,80.36) for d in(-1.5,1.5) for e in(-1.18,1.18)])
def fbox(x,z,s):
    "outer face of the firebox side sheet, bare below the jacket"
    global _FB
    if '_FB' not in globals():
        o=[]
        for q in load_all(['firebox'],RAW):
            if q['name'].startswith('paint on the'):
                for T_ in q['T'].astype(float): V=q['V']@T_[:3,:3].T+T_[:3,3]; o.append(V[q['F']])
        _FB=np.concatenate(o)
    m=_FB.reshape(-1,3); T3=_FB; P2=T3[:,:,[0,2]]-[x,z]; cr=lambda a,b:a[:,0]*b[:,1]-a[:,1]*b[:,0]; u,v,w=cr(P2[:,0],P2[:,1]),cr(P2[:,1],P2[:,2]),cr(P2[:,2],P2[:,0]); k=((u>=0)&(v>=0)&(w>=0))|((u<=0)&(v<=0)&(w<=0)); k&=abs(u+v+w)>1e-9; y=(T3[k,0,1]*v[k]+T3[k,1,1]*w[k]+T3[k,2,1]*u[k])/(u+v+w)[k]; return np.array((x,s*max(s*y),z)),np.array((0,s,0))
# ------------------------------------------------------------------ bell cord, whistle rod
def cords():
    X=[100,76,16,-14,-64,-84,-108,-150,-190]; y=-25.5; E=np.array(BELLEYE); pts=[E+(0,-.05,.1)]
    for x in off(X,2.2):
        h=5.3 if 14<x<80 else 2.2 if -100<x<-50 else 1.15 if x>-180 else 2.6
        if x>-70: c,n=at(x,90+math.degrees(math.asin(-y/(barrel(x)[1]+3))),0)
        else: c=roof(x,y); n=np.array((0,y/193.,.988))
        u=.02; T=fr(c+n*u,n); h-=u; S.add('bell cord eye','cast',uni([rev([(0,0),(1.15,0),(1.15,.25),(.5,.4),(.28,.45),(.28,h-.6),(0,h-.6)],n=16),turn(tube(1.5,.8,.4),'x').translate((0,0,h))]),T); S.add('bell cord eye screw','turned',rivet(.24),[T@P(.8*math.cos(a),.8*math.sin(a),.28) for a in(.5,2.6,4.7)]); e=c+n*(h+u); m=(pts[-1]+e)/2-(0,0,.0 if len(pts)>1 else .2)+n*.05; pts+=[m,e]
    e=np.array((XU,-24.,166.)); pts+=[(pts[-1]+e)/2-(0,0,.6),e,np.array((-231.75,-24.,165.8))]; S.add('bell cord','leather',pipe(pts,.42,2.,7)+ball(.7,12).scale((1.3,1,1)).translate(tuple(E+(0,-.05,.3))))      # with the knot at its end
    T=face(XU,e[1],e[2],(1,0,0)); S.add('bell cord bushing, glass','glass',tube(1.1,.6,2.2),T); S.add('bell cord bushing nut','brass',(_hex(2.1,.5)-cyl(1.1,3,c=0)).translate((0,0,.01)),T)
    A0=np.array((-212.,-13.6,170.6)); W=np.array(WHISTLEYE); JX=np.array((-1.,0,0)); JY=WHISTLT[:3,1]; JX=JX-(JX@JY)*JY; JX/=np.linalg.norm(JX); JT=np.eye(4); JT[:3,0]=-JX; JT[:3,1]=JY; JT[:3,2]=np.cross(-JX,JY); JT[:3,3]=W; B0=W+JX*2.2; RF=lambda x,y=17.4: roof(x,y,1.1); L_=path([A0+(2.2,0,0),np.array((-192.,-12.8,166.4)),RF(-176.,0.),RF(-160.),RF(-94.),W+JX*17+(0,2.5,-5.),W+JX*8,B0],4); S.add('whistle rod','paint_black',pipe(L_,.62,0,8))
    for P0,d,g,Q0 in((A0,1,.86,P(*A0)),(W,-1,.42,JT)): S.add('whistle rod jaw','forged',box(2.6,g+.8,1.1,.08,(d*.9,0,0))-box(2.2,g,3,0,(-d*.2,0,0))-cyl(.42,3,'y',c=0),Q0); S.add('whistle rod pin','turned',cyl(.4,g+1.25,'y'),Q0); S.add('whistle rod cotter','steel',cotter(.1,.7),Q0@P(0,g/2+.52,0))
    for x in off([-182,-150,-120,-93],2.2):
        i=next(i for i in range(len(L_)-1) if L_[i][0]<=x<=L_[i+1][0]); a,b=L_[i],L_[i+1]; p=a+(b-a)*(x-a[0])/(b[0]-a[0]); c=roof(x,p[1]); h=p[2]-c[2]-.16; T=fr(c+(0,0,.16),(0,0,1),b-a); S.add('whistle rod guide','cast',uni([rev([(0,0),(1.3,0),(1.3,.25),(.6,.4),(0,.45)],n=16),turn(tube(1.5,.72,1.1),'x').translate((0,0,h)),cyl(.8,max(.3,h-.45)).translate((0,0,max(.3,h-.45)/2))]),T); S.add('whistle rod guide screw','turned',rivet(.28),[T@P(.9*math.cos(a),.9*math.sin(a),.33) for a in(.5,2.6,4.7)])
# ------------------------------------------------------------------ flag and lamp sockets, safety chains, cleaning plugs
def brackets():
    def hang(p,q,K):
        p,q=np.array(p,float),np.array(q,float); n=4; w=.13; d=float(np.linalg.norm(q-p)); L_=(d-.45+2*n*w)/n+.004; u=(q-p)/d       # taut between its two rings: every link bears on the next within a hundredth. The two rings stand square to each other, so the links are four
        S.add('safety chain link','steel',chainlink(L_,w),[face(*(p+u*(d/2+(k-1.5)*(d-.45+2*w-L_)/(n-1))),u,spin=90*((k+1)%2)) for k in range(n)])
        S.add('safety chain ring','steel',turn(tube(.76,.47,.13),'x'),[P(*p),K@P(0,-1.15,3.915,rz=90)])
    for x,a in((211.,90),(210.5,74),(210.5,106)):
        c,n=at(x,a,0); K=fr(c+n*.05,n); up=uni([box(3.6,3.,.7,.1,(0,0,.1)),box(1.2,1.2,2.2,.12,(0,0,1.2)),cyl(1.9,3.4,c=.08).translate((0,0,3.2))])-cyl(1.15,4,c=0).translate((0,0,3.8)); up=seat(up if a==90 else uni([up,box(.7,1.02,.15,.03,(0,-1.01,1.2))])-cyl(.2,1,c=0).translate((0,-1.325,1.2)),K,L.R_SMOKEBOX+.02); S.add('flag socket' if a==90 else 'marker lamp bracket','cast',up,K); S.add('socket bolt','steel',head(.45)+shank(.45,1.1),[K@P(q,w,.45) for q in(-1.35,1.35) for w in(-.95,.95)]); S.add('socket thumb screw','brass',uni([cyl(.36,1.4,'x').translate((-.9,0,0)),box(.18,1.3,.6,.04,(-1.6,0,0))]),K@P(-.55,0,3.7))
        if a!=90: S.add('marker lamp spigot plate','steel',box(.35,1.6,4.,.05,(0,0,2.52))+cyl(1.1,1.8),K@P(0,0,4.4)); S.add('marker lamp spigot pin','turned',cyl(.25,2.9,'y').translate((0,-.15,0))+cyl(.5,.12,'y').translate((0,-1.62,0)),K@P(0,0,4.0)); hang((K@np.array((0,-1.62,1.2,1)))[:3],(K@np.array((0,-1.15,3.915,1)))[:3],K)
if __name__=='__main__':
    only=sys.argv[1:]; S.name='mountings_test' if only else 'mountings'
    for f in(headlight,bell,whistle,handrails,cabpipes,sanders,airpipes,oilpipes,pumppipes,stackpipe,cockair,blowoff,cords,brackets):
        if only and f.__name__ not in only and f.__name__ not in('bell','whistle'): continue
        n=sum(len(p['T']) for p in S.p)
        try: f()
        except Exception as e:
            import traceback; print('FAIL',f.__name__); traceback.print_exc()
        print(f.__name__,sum(len(p['T']) for p in S.p)-n,end=' | ',flush=True)
    # what is bored, bent or notched to its neighbour
    give(S,[(a,b) for b in('oil pipe to the *','air pump exhaust pipe','air pump steam pipe','blower pipe','sand pipe','sand pipe to driver 1','sand pipe to driver 2','injector overflow pipe','injector feed pipe','blow-off pipe','pipe to the stack, right side','sander air pipe','sander air pipe, right branch','cylinder cock air pipe')
      for a in('*union nut','*union tail','*union spud','*clip foot','*clip cap')],quiet=True)
    give(S,[('pump throttle gland nut','pump throttle valve stem'),('pump throttle valve bonnet','pump throttle gland nut'),('tongue hanger washer','bell'),('rim hinge','rim hinge pin'),('marker lamp spigot plate','marker lamp spigot pin'),('marker lamp bracket','marker lamp spigot pin'),('marker lamp bracket','marker lamp spigot plate'),('number glass','case corner angle'),('number stencil, 1737','case corner angle'),('number glass','door hinge pin'),('number stencil, 1737','door hinge pin'),('case door','door hinge knuckle'),('whistle lever','whistle lever pin'),('whistle valve body','whistle lever pin'),('whistle stem nut','whistle stem'),('hand rail','hand rail sleeve pin'),('hand rail sleeve','hand rail sleeve pin'),('headlight bracket washer','headlight bracket arm'),('sand pipe bracket, driver 1','sand pipe strap'),('stack pipe clip foot','two oil pipe clip foot'),
      ('sand nozzle','sand pipe to driver 1'),('sand nozzle','sand pipe to driver 2'),('sand trap','sand pipe'),('sand trap','sand in the trap'),('sand trap','sand neck from the box to the trap'),('sand trap lid','sand trap lid handle'),('sand pipe breeches','sand pipe'),('sand pipe breeches','sand pipe to driver ?'),
      ('sand pipe bracket','sand pipe to driver 2'),('sand pipe clip on the link bracket','sand pipe to driver 2'),('exhaust reducing coupling','air pump exhaust pipe'),('exhaust reducing coupling','exhaust nipple to the smokebox'),('pump throttle valve body','air pump steam pipe'),('oil tee on the pump steam pipe','air pump steam pipe'),('pump throttle handwheel','pump throttle valve stem'),
      ('lime streak on the overflow','injector overflow pipe'),('feed pipe frost cock cock body','injector feed pipe'),('pipe bracket on the frame','injector overflow pipe'),('pipe stand on the board','cylinder cock air pipe'),('stack pipe cap below the board','pipe to the stack, right side'),('reducing bush on the riser','sander air pipe'),
      ('pipe collar on the cab front','oil pipe to the *'),('pipe collar on the cab front','blower pipe'),('blow-off rod eye','blow-off cock rod'),('hand lever jaw','blow-off cock rod'),
      ('stanchion base','hand rail stanchion'),('hand rail stanchion','grab iron on the smokebox'),('hand rail stanchion','grab iron on the smokebox'),('hand rail','hand rail'),('hand rail sleeve','hand rail'),('hand rail stanchion','hand rail'),('hand rail stanchion','hand rail'),('hand rail end knob','hand rail'),
      ('bell yoke','bell'),('bell tongue','tongue pin'),('tongue hanger','tongue pin'),('tongue hanger','bell'),('bell stand','bell'),('bell bearing brass','bell yoke'),('bell bearing cap','trunnion oil cup'),('bell bearing cap','bell yoke'),('bell lever','bell cord'),('bell cord eye','bell cord'),
      ('whistle elbow','whistle flange'),('whistle base','whistle valve body'),('whistle base','whistle elbow'),('whistle cap','whistle rod'),('whistle bell','whistle rod'),('whistle cap','whistle bell'),('whistle valve body','whistle valve cap'),('whistle valve body','whistle valve'),('whistle valve body','whistle lever'),('whistle valve','whistle lever'),('whistle bowl hexagon','whistle valve body'),('whistle lip disc','whistle stem'),('whistle riser','whistle stem'),('whistle bell','whistle stem casing'),('whistle rod jaw','whistle rod'),('whistle rod guide','whistle rod'),('whistle lever spring','whistle lever'),
      ('front glass casing','front rim'),('front glass casing','reflector bead'),('headlight case','reflector bead'),('case door','case foot angle'),('case door','door plate'),('case door','door handle'),('door handle','door plate'),('case roof','ventilator*'),('ventilator flange','ventilator'),('headlight case','number stencil, 1737'),('headlight case','smoke funnel'),('font shelf','reflector stand'),('font shelf','font strap'),('font shelf','headlight case'),
      ('headlight case','headlight bracket arm'),('headlight bracket arm','bracket tie rod'),('burner base','oil feed pipe'),('oil font','oil feed pipe'),('burner','wick wheel'),('font strap','font filler cap'),('ventilator cap','ventilator hood, scalloped'),('ventilator cap','baffle strap'),('ventilator baffle','baffle strap'),('marker lamp bracket','safety chain *')])
    import functools,letin; relieve=functools.partial(letin.relieve,read=coated)
    relieve(S,['sand neck from the box to the trap'],['boiler/sand box skirt'],(0,0,1))
    relieve(S,['whistle flange','whistle elbow'],['boiler/dome casing skirt','boiler/whistle stub joint','boiler/whistle elbow stub'],(1,0,0))
    relieve(S,['sand trap'],['boiler/jacket sheet, barrel*'],(0,0,-1))
    relieve(S,['pipe collar on the cab front'],['cab/front door frame*','cab/front cab sheet*'],(1,0,0),most=.4)
    relieve(S,['whistle rod guide'],['boiler/jacket sheet, *','boiler/jacket band, *'],(0,0,-1))
    give(S,[('flag socket','socket thumb screw'),('marker lamp bracket','socket thumb screw'),('sand pipe bracket*','sand pipe U bolt'),('pipe bracket on the frame','injector feed pipe'),('pipe bracket on the frame','pipe U bolt'),('ventilator hood, scalloped','baffle strap'),('sander air pipe, right branch','sander air pipe')])
    relieve(S,['sand trap'],['mountings/oil pipe to the right steam chest'],None,gap=.01,deep=.05); relieve(S,['stanchion base'],['smokebox/petticoat stay wall bolt'],None)
    SK=['boiler/jacket sheet, *','boiler/jacket band, *','boiler/jacket screw','boiler/belly jacket sheet*']; relieve(S,['*clip foot','bell cord eye'],SK,None,gap=.012,deep=.6)      # every foot is bedded to the jacket as the boiler's builder drew it last
    relieve(S,['bell stand'],SK,(0,0,-1),gap=.012); relieve(S,['headlight bracket arm'],['smokebox/smokebox front, pressed plate'],(-1,0,0),gap=.012)
    # shanks: these stood as heads on a surface. Foot screws carry their head off the frame's axis; the frame is moved under the head first. Sizes assumed
    for p in list(S.p):
        if 'clip foot screw' in p['name']: V=p['V']; c=np.array(((V[:,0].min()+V[:,0].max())/2,(V[:,1].min()+V[:,1].max())/2,V[:,2].min()),float); p['V']=(V-c).astype(V.dtype); T=p['T'].astype(float); T[:,:3,3]+=T[:,:3,:3]@c; p['T']=T.astype(np.float32)
    SC={'lifting handle screw':(.2,.32),'number slide screw':(.15,.39),'rim screw':(.18,.93),'stanchion base stud':(.36,.84),'pipe collar screw':(.18,.62),'pipe stand screw':(.28,.9),'running board thimble screw':(.36,.95),'hand lever stand screw':(.28,1.3),'bell cord eye screw':(.16,.62),'whistle rod guide screw':(.16,.8)}; SC.update({p['name']:(.2,.66) for p in S.p if 'clip foot screw' in p['name']})
    import screws; screws.whole(S,SC,[p for p in coated(['boiler','smokebox','cab','frontend']) if p['name'].startswith(('jacket sheet','smokebox shell','front cab sheet','side floor','running board plate','outer lagging','firebox side lagging','firebox roof lagging'))])
    from riveting import whole; whole(S)
    from letin import spot; spot(S)
    print(); S.save(); import sys; sys.path.insert(0,'order'); import listcheck; listcheck.check('mountings')
