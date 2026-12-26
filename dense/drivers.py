"""Driving wheels, axles, crank pins, driving boxes, shoes and wedges of K4s 1737.
JOINTS
 frame : jaw legs |y| 18 to 24, faces L.JAW_TOP (z 53.5) to L.JAW_BOT (z 28.625) from the axle, the taper behind. Shoe in front, wedge behind directly on the jaw; binder top z 28.6 (Z_BIND), its underside z 22.6 (Z_UNDER) for the wedge bolt nut, bolt at axle x -9.5. Oil box on the outside face of the top rail, x axle+9.95 to +18.05, z 54.2 to 58.4 (front axle: the same behind the axle).
 brakes: tread r 40.0 at |y| 29.6; nothing fixed inside r 41.6 of the axles between |y| 26.2 and 32.8, nor inside r 22 out to |y| 50.2.
 rods  : planes from machine.json: side rods |y| 38, main rod 44.5. Side rod journal |y| 35.48 to 40.23 (outer pins) and 35.0 to 41.0 (main); main rod journal 41.0 to 47.94, the return crank at 48.0 is its collar. Collars of the outer pins are made here, from |y| 40.23 out. Hub face 34.25, axle end 34.45.
 valvegear : return crank sits on the pin's crank seat, 5 3/4 dia, |y| 48.0 to 50.75, with a keyway and a half-round groove for the clamp bolt (Engineering, 29 Sept 1916, plate XXVII figs 181 to 183); it brings its clamp bolts and key.
 frame/springs : saddle stands on the box top z=49.5.
Local frames. Wheel: u = toward the crank, v = 90 deg from it, w = outward along the axle. Box: u = x forward, v = up, w = outward. Axle centre is the origin of both.
SIZES and where they come from (inches). P printed, S scaled from a photograph, A assumed. The road's own drawings of the K4s wheel and box were not found.
 P  80 over the tread, tyre 4 thick and 5.5 wide with a flange (drivers 1 and 3), back to back 53.375, axle 11 with a 3 in bore, axle spacing 83 : machine.json wheels_K4s (Railway Age Gazette, Mech. Ed., July 1914, pp. 344-348)
 P  crank radius 14; main pin 8 dia x 7, side rod journal of the main pin 9 x 6, outer pins 6 x 4 3/4 : machine.json rods_K4s (same journal, March 1915, pp. 114-115; Locomotive Dictionary 1916, p. 440 fig. 885)
 S  main driver: plain tyre 6.95 wide, |y| 26.55 to 33.5; rim borrowed from the L1s. See TYRE
 S  17 spokes, hub ring 15 dia, counterweights with a straight inner edge (main wheel drawn at 19.75 from the axle; measured 19.4 to 19.8 on Engineering, 15 Sept 1916, fig. 166, where five ribs step on that line, and 18.8 here; end wheels 25.4 ASSUMED, no edge is to be seen on them), pale line where tyre meets rim : photograph of No. 1737, July 1914, p. 343
 A  after the same road's E6s: driving box (cast steel, crown brass, bronze hub liner on yellow brass studs riveted over, copper oil tubes, cored pockets) and cellar with grease cake, perforated plate, follower, cone spring, two indicator rods and hand-hole lid : Locomotive Dictionary 1916, p. 447 figs 913, 914. Enlarged here from a 9.5 to an 11 in journal
 A  tyre held by segments 3/8 thick let into its back, screws through the rim : same book p. 728 fig. 2018 (E6 trailing wheel; the driving wheel is assumed to follow it). Eight segments with three screws each is a guess
 A  left crank a quarter turn ahead of the right : see machine.json wheels_K4s.left_ahead
 A  spoke section 2.26 x 4.84 at the hub to 1.88 x 3.2 at the rim, fillets about 1.5, lead pockets, cover plate behind the counterweight, the weight's depth (a guess, not measured, and too small for the printed balance), all marks stamped or cast on wheels and axles, box walls, oil box and pipes
 P  gaps for shoe and wedge and the taper of the wedge, 1 1/2 in 18 1/2 : pedestals of the K4s frame, Engineering, 1 Sept 1916, plate XXII fig. 97; the wedge bolt's place is scaled there
"""
from kit import *; from kit import _hex; import layout as L
S=Sub('drivers'); add=S.add; W=L.J['wheels_K4s']; RK=L.J['rods_K4s']
v_=lambda k: W[k]['v'] if isinstance(W[k],dict) else W[k]
RW=40.; WI=v_('back_to_back')/2; WO=WI+v_('tyre_w'); RI=RW-v_('tyre_t'); NS=v_('spokes'); AX=v_('axle_d')/2; BORE=v_('axle_bore')/2; CR=14.   # P
JTP=L.JAW_TOP; JF,JB=L.JAW_BOT; jf=lambda v: JTP+(JF-JTP)*(13.5-v)/24.875; jb=lambda v: JTP+(JB-JTP)*(13.5-v)/24.875; BX=JTP-1.; YM=-L.Y_MAINROD if L.Y_MAINROD<0 else L.Y_MAINROD; Z0,Z1=L.Z_BOX[0]-40,L.Z_BOX[1]-40; Z_BIND=28.6; Z_UNDER=22.6
def union_(l): return M.batch_boolean(l,m3.OpType.Add)
def cz(r,a,b,c=.06,u=0,v=0): "cylinder of radius r along w from a to b"; return cyl(2*r,b-a,c=c,n=108 if r>4.4 else None).translate((u,v,(a+b)/2))
def tz(ro,ri,a,b,c=.03): return tube(2*ro,2*ri,b-a,c=c,n=160 if ro>30 else 72 if ro>4 else 28).translate((0,0,(a+b)/2))
def slab(poly,a,b,c=0,holes=()): return ext(poly,b-a,holes=holes,c=c).translate((0,0,(a+b)/2))
def rnd(prof,q,n=5): return outline([(*p[:2],p[2] if len(p)>2 else q) for p in prof],0,n)
# ------------------------------------------------------------------ frames
R_W=P(rx=90)                                                    # right wheel or box: local (u,v,w) -> engine (u,-w,v)
Q90=P(ry=90)                                                    # the left crank a quarter turn ahead
L_W=Q90@mir(R_W)                                                # mirror image, for everything without letters
L_T=Q90@np.array([[-1.,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])  # a true turn, for letters: u = away from the crank
NODE=['wheels_drv1','wheels_drv2','wheels_drv3']; XA=[L.AXLES['drv1'][0],0.,L.AXLES['drv3'][0]]
def wheel(name,mat,s,at=None,axles=(0,1,2),**k):
    at=[np.eye(4)] if at is None else [at] if isinstance(at,np.ndarray) else at; k.setdefault('cut',False)
    for i in axles: add(name,mat,s,[F@t for F in(R_W,L_W) for t in at],node=NODE[i],**k)
def boxp(name,mat,s,at=None,axles=(0,1,2),**k):
    at=[np.eye(4)] if at is None else [at] if isinstance(at,np.ndarray) else at
    add(name,mat,s,[P(XA[i],0,40)@R_W@t for i in axles for t in at],both=True,**k)
def pol(r,a,w=0,spin=None): "place on the wheel face at radius r, angle a (deg), +z outward"; return P(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),w,rz=a if spin is None else spin)
# ================================================================== TYRE
# The MAIN wheel has a plain tyre, no flange: Engineering, 29 Sept 1916, plate XXVI fig. 169 (K4s plan), |y| 26.55 to 33.5, good to .15, two lines and a rounded end; driver 1 beside it shows a third line, the flange. Drawn so in 1916, taken for 1914; no text says it.
#   its rim   BORROWED from the L1s (plate XXVII fig. 176: tyre 7 1/2, rim 4 7/8): rim set back 1.1 from the tyre's inner face and 1.5 from its outer one.
#   its lip   ASSUMED, as on the other wheels; the L1s section shows none.
#   spokes    shown edge-on by nothing found. Rule, fixed 24 Dec 2026 before the balance was worked out again: their middle plane runs from the middle of the hub to the middle of the rim, on all three wheels.
HI=WI-.6+.35; HO=34.25; YE=HO+.2; HR=9.5; ROOT=33.1                # hub inner face; outer face 34.1 to 34.4 on the front view (Engineering, 4 Aug 1916, p. 98 fig. 4, +-.3); axle end ASSUMED .2 further out; hub barrel radius; underside of the rim
WI_,WO_=WI,WO
def widths(main):
    "tyre faces, rim faces, outer face of the lip, middle plane of the spokes at hub and rim"
    global WI,WO,FI,FO,LP,WS0,WS1
    if main: WI,WO=26.55,33.5; FI,FO=WI+1.1,WO-1.5; LP=FO+.5
    else: WI,WO=WI_,WO_; FI,FO=WI+.41,WO-.5; LP=WO
    WS0,WS1=(HI+HO)/2,(FI+FO)/2
sk=.05; JT=.07                                                  # the joint between tyre and rim shows as a fine open groove
# retaining segments, let into the back of the tyre and riveted through the rim (as on the E6s, Loco. Dict. 1916 p. 728)
NSEG=8; a=np.radians(np.linspace(-20.5,20.5,12)); SR=(RI-1.78,RI+.37); segp=[(SR[1]*math.cos(t),SR[1]*math.sin(t)) for t in a]+[(SR[0]*math.cos(t),SR[0]*math.sin(t)) for t in a[::-1]]; ra=[-15,0,15]; RR=RI-.95
def tyre_(main):
    ax=dict(axles=(1,) if main else (0,2)); B=FI-.41
    if main: tread=[(RW-.35,WI),(RW-.1,WI+.1),(RW,WI+.35),(RW,WO-.35),(RW-.1,WO-.1),(RW-.35,WO)]; first=RW-.35; lip=[(RI,WO),(RI,LP+.1),(RI-.35,LP)]
    else: tread=[(RW+1.0,WI+.12),(RW+1.10,WI+.34),(RW+1.10,WI+.62),(RW+.98,WI+.88),(RW+.72,WI+1.08),(RW+.38,WI+1.24),(RW+.17,WI+1.46),(RW+.07,WI+1.8),(RW,WI+2.9),(RW-.09,WI+4.3),(RW-.2,WO-.3),(RW-.33,WO-.1),(RW-.55,WO)]; first=RW+.4; lip=[(RI-.35,LP)]
    w_,r_=[w for _,w in tread],[r for r,_ in tread]; t=sorted([(w,r) for r,w in tread]+[(x,float(np.interp(x,w_,r_))) for x in(WI+.699,WI+.7,WO-.12,WO-.119)]); inner=[(r-(sk if WI+.7<=w<=WO-.12 else 0),w) for w,r in t]
    if main: inner=inner[1:]
    wheel('tyre','paint_black',rev([(RI,FI+.01),(RI+.4,FI+.01),(RI+.4,WI),(first,WI)]+inner+lip+[(RI-.45,LP-.1),(RI-.45,LP-.42),(RI-.38,FO+JT),(RI,FO+JT)],n=160),tag='scaled' if main else 'printed',**ax)
    def skin(lo,hi): w=np.r_[lo,[x for x in w_ if lo<x<hi],hi]; q=np.interp(w,w_,r_); return rev([(a,b) for a,b in zip(q,w)]+[(a-sk,b) for a,b in zip(q,w)][::-1],n=160)
    wheel('tyre tread, polished band','ground',skin(WI+(.7 if main else 1.55),WO-.95),tag='assumed',**ax); wheel('tyre tread, outer edge','rail_dirty',skin(WO-.95,WO-.12),**ax)
    if not main: wheel('tyre flange, rubbed face','turned',skin(WI+.7,WI+1.55),**ax)
    wheel('tyre retaining segment','forged',slab(segp,B+.03,B+.41,.05,[(RR*math.cos(math.radians(t)),RR*math.sin(math.radians(t)),.8) for t in ra])-union_([cone(1.13,.76,.26,n=16).translate((RR*math.cos(math.radians(t)),RR*math.sin(math.radians(t)),B+.17)) for t in ra])-union_([cyl(1.13,.2,c=0,n=16).translate((RR*math.cos(math.radians(t)),RR*math.sin(math.radians(t)),B-.055)) for t in ra]),[P(rz=45*i+11.25) for i in range(NSEG)],**ax)
    riv=(cyl(.75,FO-B-.16,c=0,n=14).translate((0,0,(FO+B+.13)/2+.03))+cone(1.12,.75,.26,n=16).translate((0,0,B+.17)))-box(.9,.1,.16,0).translate((0,0,B+.06))
    wheel('retaining segment screw, countersunk','forged',riv,[pol(RR,45*i+11.25+t,0,45*i+t*3) for i in range(NSEG) for t in ra],**ax)
    wheel('painted line at the tyre joint','lime',tz(RI+.05 if not main else RI-.01,RI-.34,LP-.01,LP+.012,0),tag='scaled',**ax)
widths(0)
# ================================================================== WHEEL CENTRE: one casting
def se(a,b,n,e): t=np.linspace(0,2*PI,n,endpoint=False); c,s=np.cos(t),np.sin(t); return np.c_[a*np.sign(c)*abs(c)**(2/e),b*np.sign(s)*abs(s)**(2/e)]
def loft(secs):
    "closed solid through rings of equal length"
    X=np.array(secs); n,k=X.shape[:2]; V=np.vstack([X.reshape(-1,3),X[:1].mean(1),X[-1:].mean(1)]); F=[]
    for i in range(n-1):
        for j in range(k): p,q=i*k+j,i*k+(j+1)%k; F+=[(p,q,q+k),(p,q+k,p+k)]
    for j in range(k): F+=[(n*k,(j+1)%k,j),(n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k)]
    s=M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=np.array(F,np.uint32))); return s if s.volume()>0 else M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=np.array(F,np.uint32)[:,::-1]))
SA=[360*(i+.5)/NS for i in range(NS)]                            # a spoke gap on the crank line, as the present solids have it
def spk(r): t=min(1.,max(0.,(r-HR)/(ROOT-HR))); return 1.13-.19*t,2.42-.82*t,WS0+(WS1-WS0)*t      # half width, half depth, middle plane
def spoke(rs,n=24): return loft([np.c_[np.full(n,r),(q:=se(spk(r)[0],spk(r)[1],n,2.5))[:,0],q[:,1]+spk(r)[2]] for r in rs])
# hub, crank web, boss and the spoke roots are one blended surface: distances to the plain shapes, joined with a soft minimum, k = size of the fillet
def smin(a,b,k): h=k-abs(a-b); return min(a,b) if h<=0 else min(a,b)-h*h/(4*k)
def dbox(p,q,hp,hq,r): p,q=abs(p)-hp+r,abs(q)-hq+r; return math.hypot(max(p,0.),max(q,0.))+min(max(p,q),0.)-r
def dspoke(x,y,w):
    if x<4: return 9.
    a,b,m=spk(x); u,v=abs(y)/a,abs(w-m)/b; q=(u**2.5+v**2.5)**.4
    if q<.2: return -.8*a
    g=q**-1.5*math.hypot(u**1.5/a,v**1.5/b); return (q-1)/g
DA=2*PI/NS
def dspokes(x,y,w):
    r=math.hypot(x,y); t=math.atan2(y,x)/DA; i=math.floor(t); f=(t-i-.5)*DA; d=dspoke(r*math.cos(f),r*math.sin(f),w); f-=math.copysign(DA,f) if f else DA; return smin(d,dspoke(r*math.cos(f),r*math.sin(f),w),.9)
def hubfield(rp,yb):
    w0,w1=HI,33.4; z0,z1=ZB[yb],yb; k=(8.1-(rp-.35))/CR; c=math.sqrt(1-k*k)
    def f(x,y,w):
        r=math.hypot(x,y); d=dbox(r,w-(w0+w1)/2,9.35,(w1-w0)/2,.9); d=smin(d,dbox(r,w-(29+HO)/2,7.5,(HO-29)/2,.12),1.1)
        q=abs(y); e=-k*x+c*q if 0 else k*x+c*q; t=c*x-k*q                    # crank web: outline of two circles joined by tangents
        g=(r-8.1) if t<0 else (math.hypot(x-CR,y)-(rp-.35)) if t>c*CR else e-8.1
        d=smin(d,dbox(max(g,-2.)+2.,w-30.4,2.,2.7,.9),1.5); d=smin(d,dbox(math.hypot(x-CR,y),w-(z0+z1)/2,rp,(z1-z0)/2,.28),1.2)
        return -smin(d,dspokes(x,y,w),2.3) if r>5 else -d
    return f
def rimfield(x,y,w): r=math.hypot(x,y); return -smin(dbox(r-ROOT-2.,w-(FI+.03+FO)/2,2.,(FO-FI-.03)/2,.55),dspoke(x,y,w),2.3)
def blended(name,f,box_,edge,*key):
    "level_set takes a minute, so its mesh is kept in __pycache__ until a size changes"
    import hashlib,inspect; src=''.join(inspect.getsource(q) for q in(spk,smin,dbox,dspoke,dspokes,hubfield,rimfield)); h=hashlib.md5(repr((src,box_,edge,key,HR,ROOT,WS0,WS1,HI,HO,WI,FI,FO,CR,NS,ZB)).encode()).hexdigest()[:12]; d=os.path.join(HERE,'__pycache__'); os.makedirs(d,exist_ok=True); fn=f'{d}/drivers_{name}_{h}.npz'
    if not os.path.exists(fn): g=M.level_set(f,box_,edge).to_mesh(); np.savez(fn[:-4]+'.tmp.npz',V=np.array(g.vert_properties)[:,:3],F=np.array(g.tri_verts)); os.replace(fn[:-4]+'.tmp.npz',fn)
    z=np.load(fn); return M(m3.Mesh(vert_properties=z['V'].astype(np.float32),tri_verts=z['F'].astype(np.uint32)))
def segment(d,inset=0):
    "the counterweight's outline: the rim side a circle, the other a straight edge square to the crank, d from the axle"
    Ro=ROOT+.45-inset; h=math.acos((d+inset)/Ro); return [(-Ro*math.cos(t),Ro*math.sin(t)) for t in np.linspace(-h,h,60)][::-1]
YR=abs(L.NODES['siderod_front_R'][1])                            # plane of the side rod
YP=YR-RK['side_eye_w']/2-.5+RK['side_pin_l']/2; E0,E1=YP-RK['side_end_pin_l']/2,YP+RK['side_end_pin_l']/2   # journal of the end pins: their bush stands .5 in out of the eye toward the wheel (Locomotive Dictionary fig. 885)
YB={0:E0-.12,1:YR-RK['side_main_pin_l']/2-.12}                   # face of the crank boss; the pin's fillet is .12 long
ZB={YB[1]:YB[1]-7.3125,YB[0]:WI+.35}                               # inner face of the crank boss: main, the pin's 7 5/16 in the wheel (fig. 182)
FACE_=31.                                                        # end wheels; main 31.43. Both level with the crests of the spokes at the rim, the ribs drawn .2 prouder
KIND={1:dict(rp=7.2,rf=4.5,r0=19.75,top=31.43,yb=YB[1],np=99,rj=RK['side_main_d']/2),0:dict(rp=5.6,rf=3.4,r0=25.4,top=FACE_,yb=YB[0],np=99,rj=RK['side_pin_d']/2)}
                                # hub inner face behind its bearing ring, hub outer face, axle end
KEY=(1.5,.75)                                                    # axle key: width, depth in the axle
# DEPTH OF THE COUNTERWEIGHTS. It is printed nowhere we found for the K4s: ASSUMED.
#  outer face  Engineering, 15 Sept 1916, fig. 166 (leaf n17): the spokes run on as raised ribs over the weight, with a step at its straight edge. So the face lies behind the crests of the spokes; how far is not known. Drawn level with the crests at the rim, 31.0 and in the main wheel 31.43, near the most
#              that is possible with our spokes (their section is ASSUMED); a guess. balancecheck.py gives the balance for the least and the most.
#  not the L1s She has a flat plate flush with the hub and no ribs (29 Sept 1916, plate XXVII figs 175, 176, 179): read by a second person who did not know the balance; not followed, because the K4s photograph shows another form.
#  closing     How the lead is shut in is not known for the K4s. Plain way, ASSUMED: box open to the inside, walls and webs 3/4, a 3/4 plate riveted on the inner side with plugs for pouring.
#  inner face  driving box and brake gear end at |y| 26.2; the plate is put .1 inside the back of the tyre: 26.79, main wheel 26.65.
#  2.1 in deeper would give the printed 60 per cent: a sum of 24 Dec 2026, made before the second reading, not drawn.
for main,K in KIND.items():
    widths(main); tyre_(main); BACK=WI+.1; SP=spoke([12.3,16,20,24,28,31.]); ROOTP=blended(f'root{main}',rimfield,[29.8,-3.6,FI-.4,35.2,3.6,FO+.4],.3)
    ROOTP=(ROOTP^slab([(30.2,-3.3),(34.4,-3.3),(34.4,3.3),(30.2,3.3)],FI+.034,FO-.004)).simplify(.012); rim=rev(rnd([(RI,FI+.03,.1),(RI,FO,.16),(ROOT,FO,.55),(ROOT,FI+.03,.55)],.1,7),n=192)
    ax=(1,) if main else (0,2); kw=dict(axles=ax); rp=K['rp']; yb=K['yb']; q=segment(K['r0'])
    clip=M.batch_hull([cyl(25.2,30,n=120),cyl(2*rp+5.,30,n=90).translate((CR,0,0))]).translate((0,0,30))
    core=(blended(f'hub{main}',hubfield(rp,yb),[-13,-13,HI-.5,CR+rp+3,13,yb+.5],.33,rp,yb)^clip).simplify(.012)
    wt=slab(q,BACK+.3,K['top']-.3)+slab([tuple(p) for p in CS([q]).offset(-.3,m3.JoinType.Round).to_polygons()[0]],BACK,K['top'])
    # pockets for the lead, between the spokes, and the recess for the cover plate
    qi=CS([q]).offset(-.75,m3.JoinType.Miter); arms=CS.batch_boolean([CS([[(18,-.375),(36,-.375),(36,.375),(18,.375)]]).rotate(x) for x in SA],m3.OpType.Add)
    BK=BACK; pk=[c for c in (qi-arms).decompose() if c.area()>4.]; pk=sorted(pk,key=lambda c:-c.area())[:K['np']]; pk=[c.offset(-.35,m3.JoinType.Miter).offset(.35,m3.JoinType.Round) for c in pk]; lead=[M.extrude(c,K['top']-.75-BK-.77).translate((0,0,BK+.77)) for c in pk]
    qc=CS([q]).offset(-.55,m3.JoinType.Miter); qp=qc^CS([[(-40,-30),(0,-30),(0,30),(-40,30)]]); qp=qp.offset(-.4,m3.JoinType.Miter).offset(.4,m3.JoinType.Round); cover=M.extrude(qp,.75).translate((0,0,BK-.02)); rec=M.extrude(qp.offset(.05,m3.JoinType.Round),1.03).translate((0,0,BK-.28))
    ribs=[slab([(K['r0']+.3,-.45),(ROOT-.2,-.45),(ROOT-.2,.45),(K['r0']+.3,.45)],K['top']-.1,K['top']+.2).rotate((0,0,x)) for x in SA]; ribs=[t^slab([tuple(p) for p in CS([q]).offset(-.35,m3.JoinType.Miter).to_polygons()[0]],20,40) for t in ribs]
    body=union_([rim,core,wt]+ribs+[q_.rotate((0,0,x)) for x in SA for q_ in(SP,ROOTP)])
    kw_=box(2*(AX+.72),KEY[0],12,0).translate((-(AX+.72)+0,0,31))          # keyway in the hub, opposite the crank
    ctr=body-union_([cz(.38,20,40,0,RR*math.cos(math.radians(45*i+11.25+t)),RR*math.sin(math.radians(45*i+11.25+t))) for i in range(NSEG) for t in ra]+[cz(7.42,HO,HO+6,0),cz(rp+1.5,yb,yb+3,0,CR),cz(AX+.012,20,40,0),rev([(0,20),(K['rf']+.002,20),(K['rf']+.002,40),(0,40)],n=72 if main else 64).translate((CR,0,0)),box(1.45,KEY[0],14,0).translate((-(AX+.0),0,31)),rec]+[cyl(.77,20,c=0,n=16).translate((CR+K['rf']*math.cos(math.radians(a)),K['rf']*math.sin(math.radians(a)),(yb-7.3125+.42 if main else WI+.35)+1.19-10)) for a in(150,-150)]+lead)
    S_=ctr.simplify(.004) if hasattr(ctr,'simplify') else ctr
    wheel('wheel centre, cast steel','paint_green',S_,tag='scaled',**kw)
    for c,s in zip(pk,lead): wheel('lead in the counterbalance pocket','steel',s,**kw)
    holes=[]; edge=np.array(qp.offset(-.85,m3.JoinType.Round).to_polygons()[0]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([edge,edge[:1]]),axis=0),axis=1))]; n=int(d[-1]/3.1); PK=[np.array(c.to_polygons()[0]) for c in pk]; onedge=lambda s_: np.array([np.interp(s_%d[-1],d,np.r_[edge[:,k],edge[0,k]]) for k in(0,1)])
    def room(p,b):
        "how far inside the outline b the point p lies (minus: outside)"
        e_=np.roll(b,-1,0)-b; w_=p-b; t_=np.clip((w_*e_).sum(1)/(e_*e_).sum(1),0,1); dd=np.linalg.norm(w_-e_*t_[:,None],axis=1).min(); y0,y1=b[:,1],np.roll(b,-1,0)[:,1]; k_=(y0>p[1])!=(y1>p[1]); xx=b[k_,0]+(p[1]-y0[k_])*e_[k_,0]/e_[k_,1]; return dd if (xx>p[0]).sum()%2 else -dd
    steel=lambda p: max(room(p,b) for b in PK)<-.31                      # a rivet holds in the steel between the pockets, not in the lead
    rv=[]
    for i in range(n):
        for k in sorted(np.arange(-1.3,1.31,.1),key=abs):
            p=onedge(d[-1]*i/n+k)
            if steel(p) and all(np.hypot(*(p-q_))>1.1 for q_ in rv): rv.append(tuple(p)); break
    plug=[]                                                             # each plug where its pocket is widest and the cover plate reaches
    qb=np.array(qp.to_polygons()[0])
    for b in PK:
        g=[(min(room(np.array((u,v)),b),room(np.array((u,v)),qb)+.0,min(np.hypot(u-a_,v-c_) for a_,c_ in rv)-.95),u,v) for u in np.arange(b[:,0].min(),b[:,0].max(),.12) for v in np.arange(b[:,1].min(),b[:,1].max(),.12)]; g=max(g); print(f'plug in the pocket at {g[1]:.1f} {g[2]:.1f}: room {g[0]:.2f}'); plug.append(g[1:])
    cv=cover-union_([cz(.27,20,36,0,u,v) for u,v in rv]+[cz(.8,20,36,0,u,v) for u,v in plug]); wheel('counterbalance pocket cover plate','paint_green',cv,**kw)
    wheel('cover plate screw','paint_green',(rivet(.5)-box(.7,.08,.16,0).translate((0,0,.31))+cyl(.5,.9,c=0,n=12).translate((0,0,-.45))).rotate((180,0,0)),[P(u,v,BK-.02) for u,v in rv],**kw)
    wheel('lead hole plug','paint_green',(rev([(0,-.3),(.77,-.3),(.77,.06),(.95,.06),(.95,.1),(.88,.14),(0,.14)])-box(.5,.5,.6,0).translate((0,0,.1))).rotate((180,0,0)),[P(u,v,BK,rz=17*i) for i,(u,v) in enumerate(plug)],**kw)
    # hub faces and painted lines
    wheel('hub step ring, turned','paint_black',tz(6.85,AX+.02,HO-.02,HO+.06)-box(1.45,KEY[0],2,0).translate((-AX,0,HO)),**kw)
    wheel('hub ring, painted line','lime',tz(7.38,7.06,HO-.02,HO+.02,0),tag='scaled',**kw)
    # ------------------------------------------------------------- crank pins: pressed in from outside, kept from turning by two dowels half in the pin, driven from the inner face
    e0=yb-7.3125+.42 if main else WI+.35; rf=K['rf']; rj=K['rj']; ho=1.
    if main:
        m0=YM-RK['main_rod_pin_l']/2; m1=YM+RK['main_rod_pin_l']/2; rm=RK['main_pin_d']/2; prof=[(1.25,m1-1.4),(2.,m1-1.9),(2.,e0-.42),(rf-.12,e0-.42),(rf-.02,e0-.3),(rf,e0-.2),(rf,yb),(rf-.03,yb+.12),(rj-.06,m0-.06),(rm+.02,m0-.02),(rm,m0+.06),(rm,m1-.16),(rm-.1,m1-.06),(3.,m1-.06),(2.875,m1),(2.875,50.65),(2.775,50.75),(2.02,50.75),(2.0,50.4),(1.25,50.4)]          # Engineering, 29 Sept 1916, plate XXVII fig. 182, K4s and L1s: 9 in dia and 7 5/16 long in the wheel, bored 4 in, 2 1/2 in through the outer end
        gd=np.array((-14.,7.5))/math.hypot(14,7.5); groove=cyl(1.4375,9,'x',c=0,n=40).rotate((0,0,math.degrees(math.atan2(gd[1],gd[0]))+90)).translate((2.875*gd[0],2.875*gd[1],49.375))          # half-round, for the clamp bolt of the return crank: figs 181 to 183. Seat 5 3/4 dia; the key's place on it is assumed
        pin=rev(prof,n=72)-box(1.,.9,3.,0).translate((2.92,0,49.5))-groove; SW=[(1.62,a) for a in(60,180,300)]
        wheel('main crank pin','ground',pin-union_([cz(.2,49.1,51.,0,r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for r,a in SW]),P(CR),tag='printed',**kw)
        wheel('main crank pin end cap','turned',(cz(1.98,50.41,50.64,.04)-cz(.44,50.,51.,0))-union_([cz(.36,50.5,51.,0,r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for r,a in SW]),P(CR),**kw)
        wheel('main crank pin cap screw','steel',(cyl(.68,.17,c=.03,n=14).translate((0,0,-.085))+cyl(.38,.9,c=.03,n=10).translate((0,0,-.6)))-box(.6,.09,.12,0),[P(CR,0,50.66)@pol(r,a,0,a+70) for r,a in SW],**kw)
        wheel('main crank pin oil plug','brass',cyl(.86,.7,c=.04).translate((0,0,50.3))+box(.5,.5,.24,.03).translate((0,0,50.73)),P(CR),**kw)
    else:
        e=E1; prof=[(ho,e0-.42),(rf-.12,e0-.42),(rf-.02,e0-.3),(rf,e0-.2),(rf,yb),(rj,yb+.12),(rj,e-.12),(rj-.12,e),(1.5,e),(1.5,e-.45),(ho,e-.45)]
        wheel('side rod crank pin','ground',rev(prof,n=64),P(CR),tag='printed',**kw)
        wheel('crank pin collar','ground',rev([(ho+.03,e-.44),(1.47,e-.44),(1.47,e),(3.62,e),(3.7,e+.08),(3.7,e+.55),(3.55,e+.7),(1.72,e+.74),(1.58,e+.42),(ho+.03,e+.42)],n=56)-union_([cz(.27,e-1,e+2,0,2.35*math.cos(t),2.35*math.sin(t)) for t in(0,2*PI/3,4*PI/3)]),P(CR),**kw)
        wheel('collar cap screw','turned',(head(.5)+shank(.5,1.4)).translate((0,0,e+.72)),[P(CR)@pol(2.35,120*i,0,40*i+9) for i in range(3)],**kw)
        wheel('collar screw locking wire','steel',sweep([(.035*math.cos(t),.035*math.sin(t)) for t in np.linspace(0,2*PI,6,endpoint=False)],[(2.95*math.cos(t),2.95*math.sin(t),e+.92+.05*math.sin(9*t)) for t in np.linspace(.12,2*PI-.12,34)]),P(CR),**kw)
        wheel('pin through bolt','turned',(cyl(1.9,.32,c=.05).translate((0,0,e+.58))+cyl(1.92,e-e0+1.,c=.05).translate((0,0,(e+e0)/2)))-box(.32,2.4,.3,0).translate((0,0,e+.75)),P(CR),**kw)
    wheel('crank boss face, machined','turned',tz(rp-.45,rf+.02 if not main else 5.0,yb-.012,yb+.05),P(CR),**kw)
    wheel('crank pin retaining plate','forged',rev([(0,e0-.62),(rf-.9,e0-.62),(rf-.8,e0-.55),(rf-.8,e0-.43),(0,e0-.43)],n=40),P(CR),**kw)
    wheel('retaining plate cap screw','steel',(_hex(1.,.3)+cyl(.6,.9,c=.05,n=12).translate((0,0,-.4))).rotate((180,0,0)),[P(CR,0,e0-.62)@pol(2.95 if main else rf*.52,90*i+45) for i in range(4)],**kw)
    wheel('crank pin dowel','turned',cyl(.75,1.6).translate((0,0,e0+.38)),[P(CR)@pol(rf,a) for a in(150,-150)],**kw)
wheel('axle key','turned',box(1.42,KEY[0]-.01,YE-HI-.3,.05).translate((-AX,0,(YE+HI)/2-.15)))
wheel('hub bearing ring','turned',tz(8.8,AX+.03,WI-.6,HI)-box(1.45,KEY[0],14,0).translate((-AX,0,WI))-union_([cz(.3,20,30,0,7.9*math.cos(t),7.9*math.sin(t)) for t in np.radians(np.arange(8)*45+10)]))
wheel('hub ring screw','brass',cone(.58,.42,.22,n=12).translate((0,0,.15))+cyl(.42,1.1,c=0,n=10).translate((0,0,.6)),[pol(7.9,45*i+10,WI-.6) for i in range(8)])
# ================================================================== AXLE: one forging a pair, heat-treated, bored 3 in
import itertools
PF=.012; ax=rev([(BORE,-YE+.35),(BORE+.35,-YE),(AX-.2,-YE),(AX,-YE+.2),(AX,YE-.2),(AX-.2,YE),(BORE+.35,YE),(BORE,YE-.35)],n=96)
inv=lambda T: np.linalg.inv(R_W)@T                              # build it in the right wheel's frame, w from -YE to YE
def tf(s,T): return s.transform(np.array(T)[:3].tolist())
stamp=lambda a,b: text(a,.8,.12,plane='top').translate((0,3.4,0))+text(b,.8,.12,plane='top').translate((0,-3.4,0))
for i in range(3):
    n=i+1; kR=box(2*KEY[1],KEY[0],YE-HI-.1,0).translate((-AX,0,(YE+HI)/2)); kL=tf(kR,inv(Q90)@mir(np.eye(4))@R_W)
    pm=union_([cone(.02,.24,.12,n=8).translate((2.75*math.cos(t),2.75*math.sin(t),YE-.03)) for t in np.radians((0,90,180,270,45,225))]); s=ax-union_([kR,kL,pm,tf(stamp('1737',f'R{n}').translate((0,0,YE-.02)),np.eye(4)),tf(stamp('1737',f'L{n}').translate((0,0,YE-.02)),inv(np.array([[-1.,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])))])
    film=[s^cz(20,YE-.205,YE+1,0),s^cz(20,-YE-1,-YE+.205,0)]; s=s-cz(20,YE-.205,YE+1,0)-cz(20,-YE-1,-YE+.205,0)
    for f_ in film: add('axle end, blackened with oil','paint_black',f_,R_W,node=NODE[i],cut=False)
    add('driving axle','ground',s,R_W,node=NODE[i],cut=False,tag='printed')
wheel('axle bore plug, driven in','forged',rev([(0,-.5),(BORE-.01,-.5),(BORE-.01,.0),(BORE-.15,.08),(0,.08)]),P(0,0,YE-2.2))
# wheel marks: raised pattern letters on the counterweights, stamped plates would be later practice
for i in range(3):
    m=i==1; K=KIND[1 if m else 0]; t=text('K4S',1.5 if m else 1.1,.16,plane='top'); r=(K['r0']+ROOT)/2+(.1 if m else .6)
    for sd,F in(('R',R_W),('L',L_T)):
        g=lambda u,v,w,rz=0: F@(P(-u,v,w,rz=rz) if sd=='R' else P(u,v,w,rz=rz))
        add('tyre stamp, '+('right' if sd=='R' else 'left'),'paint_black',text(f'1737 {sd}{i+1}',.8,.05,plane='top'),[F@P((RW-1.9)*math.cos(math.radians(a)),(RW-1.9)*math.sin(math.radians(a)),(33.5 if m else WO)+.015,rz=a-90) for a in(35,215)],node=NODE[i],cut=False)
        add('class letters on the counterbalance','paint_green',t,[g(r,0,K['top']+.06,90 if sd=='R' else -90)],node=NODE[i],cut=False)
# ================================================================== DRIVING BOXES. Pattern: the PRR's own E6s box and cellar, Loco. Dictionary 1916 p. 447 figs 913, 914, enlarged to an 11 in journal
WA,WB=10.6,25.6; C0,C1=17.42,24.58; FX=10.1; BR=AX+1.15            # box ends; inside faces of its two flanges; half width of the flanges; outside radius of the crown brass
HL=(WB,25.91)                                                    # hub liner of bronze on the box's outer face, the hub's bearing ring turns against it
sec=outline([(-BX,Z0),(-5.6,Z0),(-5.6,-.35),(5.6,-.35),(5.6,Z0),(BX,Z0),(BX,Z1,1.),(-BX,Z1,1.)],.12,5)
fsec=outline([(-FX,Z0+.3,.5),(-5.6,Z0),(-5.6,-.35),(5.6,-.35),(5.6,Z0),(FX,Z0+.3,.5),(FX,Z1,2.2),(-FX,Z1,2.2)],0,6)
bx=slab(sec,WA,WB,.08)+slab(fsec,C1,WB,.12)+slab(fsec,15.6,C0,.14)
for sg in(-1,1):
    for v0 in(-6.2,-1.2,3.8): bx+=M.batch_hull([box(.1,.7,.1,0).translate((sg*(BX-.05),v0,WA+.7)),box(.1,.7,.1,0).translate((sg*(BX-.05),v0,15.7)),box(.1,.7,.1,0).translate((sg*(FX-.5),v0,15.65))])   # gussets that carry the inner flange
cut=[cz(BR,WA-1,WB+1,0)^box(40,20,60,0).translate((0,9.65,18)),box(11.2,.6,60,0).translate((0,-.6,18)),box(8.6,3,5.4,.4).translate((0,Z1+.2,20.7)),box(8.4,2.4,1.3,.3).translate((0,Z1+.1,12.2)),box(8.4,2.4,.9,.2).translate((0,Z1+.1,24.85))]
cut+=[box(1.15,6.4,2.3,.25).translate((sg*6.05,Z1-1.2,w)) for sg in(-1,1) for w in(19.2,22.4)]
cut+=[box(.26,14.6,5.9,.02).translate((sg*(BX-.12),.2,21.)) for sg in(-1,1)]          # seats of the brass gibs
cut+=[box(.5,4.4,8.4,.2).translate((sg*5.7,-5.6,18.8)) for sg in(-1,1)]              # relief beside the cellar
PINW=(11.6,25.08); cut+=[cyl(.8,30,'x',c=0).translate((0,Z0+.95,w)) for w in PINW]
OILH=[(sg*2.2,w) for sg in(-1,1) for w in(19.4,22.)]
cut+=[tf(cyl(.5,3.4,c=0,n=12),P(u,7.4,w,rx=90)) for u,w in OILH]
cut+=[cyl(.82,Z1+.2-(BR-.3),'y',c=0).translate((0,(Z1+.2+BR-.3)/2,w)) for w in(12.6,24.4)]          # the dowels are driven from above when the brass is in
boxp('driving box, cast steel','cast',bx-union_(cut))
pa=[math.radians(a) for a in(38,66,114,142)]                      # babbitt strips
cb=(cz(BR-.015,WA+.05,WB-.05,.1)-cz(AX+.025,0,40,0))^box(40,20,60,0).translate((0,9.68,18))
strip=lambda r0,r1,da: [(r0*math.cos(t),r0*math.sin(t)) for t in np.linspace(-da,da,5)]+[(r1*math.cos(t),r1*math.sin(t)) for t in np.linspace(da,-da,5)]
bst=slab(strip(AX+.014,AX+.34,.075)[::-1],WA+.8,WB-.8); g1=[sweep([(.16*math.cos(t),.16*math.sin(t)) for t in np.linspace(0,2*PI,8,endpoint=False)],[(AX*math.cos(a),AX*math.sin(a),18.1+sg*(a-PI/2)*7.) for a in np.linspace(PI/2-.8,PI/2+.8,14)]) for sg in(-1,1)]
cb=cb-union_([tf(bst,P(rz=math.degrees(a))) for a in pa]+g1+[tf(cyl(.5,4,c=0,n=12),P(u,7.4,w,rx=90)) for u,w in OILH])
boxp('crown brass','bronze',cb); boxp('babbitt strip of the crown brass','turned',bst,[P(rz=math.degrees(a)) for a in pa])
boxp('brass dowel, holds the crown brass','brass',cyl(.8,1.2,'y',c=.05),[P(0,BR+.35,w) for w in(12.6,24.4)])
boxp('oil tube, copper, driven in','copper',tube(.49,.3,2.4,n=12),[P(u,Z1-2.5,w,rx=90) for u,w in OILH])
rngs=np.random.RandomState(5); ww=union_([ball(1.,10).scale((rngs.uniform(1.4,2.3),rngs.uniform(.6,1.),rngs.uniform(1.,1.7))).translate((rngs.uniform(-3.2,3.2),Z1-.95+rngs.uniform(-.1,.2),20.7+rngs.uniform(-1.7,1.7))) for _ in range(26)])^box(8.4,1.6,5.2,.2).translate((0,Z1-.48,20.7))
boxp('wool waste in the oil cavity','lagging',ww)
gib=box(.25,14.5,5.8,.03).translate((0,.2,21.))-union_([box(.12,10.5,.2,0).translate((.1,.2,21+k)) for k in(-1.4,1.4)])
boxp('brass gib, wearing face','brass',gib,[P(BX-.127),P(-(BX-.127),0,42,ry=180)])
# short brass pins driven into blind holes and filed flush: a rivet could not be headed inside the box (assumed)
boxp('gib pin, filed flush','brass',cyl(.6,.5,'x',c=.02,n=12),[P(sg*(BX-.24),v,w) for sg in(-1,1) for v in(-5.6,-2,2,5.6) for w in(19.,23.)])
hl=(cz(9.,*HL,.05)-cz(AX+.12,0,40,0))-box(11.2+.2,20,60,0).translate((0,-10.3,18))-box(40,8,60,0).translate((0,-9-.35,18))
# no stud level with the axle: there the shoe and the wedge pass
la=[-24,33,52,71,90,109,128,147,204]; hb=[(7.9*math.cos(math.radians(a)),7.9*math.sin(math.radians(a))) for a in la]
hl=hl-union_([cz(.35,20,30,0,u,v) for u,v in hb]+[tf(box(3.4,.16,.2,.02),P(6.9*math.cos(a),6.9*math.sin(a),HL[1],rz=math.degrees(a)+45)) for a in np.radians((20,90,160))])
boxp('hub liner, bronze','bronze',hl); boxp('hub liner stud, riveted over','brass',cyl(.69,.34,c=.04,n=12).translate((0,0,-.17))+cyl(.5,1.5,c=0,n=10).translate((0,0,-.9)),[P(u,v,HL[1]-.015) for u,v in hb])
# ------------------------------------------------------------------ cellar with its grease lubricator
CQ=outline([(-5.5,Z0+.02,.3),(5.5,Z0+.02,.3),(5.5,-1.1,.2),(-5.5,-1.1,.2)],0,4); CW=(WA+.15,WB-.15)
cel=slab(CQ,*CW,.05)-cz(AX+.24,0,40,0)-box(6.3,12,13.3,.25).translate((0,Z0+.55+6,17.95))
cel=cel-union_([box(1.5,3.3,9.6,.25).translate((sg*5.35,-5.7,18.8)) for sg in(-1,1)]+[box(1.1,2.6,CW[1]-CW[0]-1.3,.2).translate((sg*4.35,-3.6,18.1)) for sg in(-1,1)]+[cyl(.8,30,'x',c=0).translate((0,Z0+.95,w)) for w in PINW]+[box(1.3,3,.42,0).translate((0,Z0,18.8+k)) for k in(-4.34,4.34)]+[box(4.9,1.7,2,.3).translate((0,Z0+2.2,CW[0]))]+[cyl(.44,2,c=0,n=10).translate((sg*2.95,Z0+2.2,CW[0])) for sg in(-1,1)])
boxp('cellar, cast iron','cast',cel)
for w,hl_ in zip(PINW,(8.4,10.35)):
    boxp('cellar pin','turned',cyl(.75,2*hl_+.6,'x',c=.08)+cyl(1.2,.32,'x').translate((hl_+.18,0,0)),P(0,Z0+.95,w)); boxp('cellar pin split key','steel',box(.12,1.5,.4,.02)+box(.12,.25,.6,.02).translate((0,.7,0)),P(-hl_-.1,Z0+.95,w)); boxp('cellar pin washer','steel',tube(1.16,.78,.06,'x'),P(-hl_+.11,Z0+.95,w))
fol=box(6.1,.2,12.8,.03).translate((0,Z0+2.05,17.95)); boxp('grease follower plate','steel',fol)
cake=box(6.05,4,12.7,.15).translate((0,Z0+2.17+2,17.95))-cz(AX+.15,0,40,0); boxp('grease cake','soot',cake)
hs=[(a,w) for i,a in enumerate(np.linspace(-29,29,11)) for w in np.linspace(12.5,23.7,16)+(.18 if i%2 else -.18)]
pp=slab([((AX+.12)*math.cos(t),(AX+.12)*math.sin(t)) for t in np.radians(np.linspace(-123,-57,14))]+[((AX+.02)*math.cos(t),(AX+.02)*math.sin(t)) for t in np.radians(np.linspace(-57,-123,14))],11.75,24.45)
pp=pp-union_([tf(cyl(.36,.5,'y',c=0,n=8),P(rz=a)@P(0,-(AX+.07),w)) for a,w in hs]); boxp('perforated plate under the journal','brass',pp)
def cone_coil(d0,d1,wire,turns,h,n=16): k=int(turns*n)+1; a=np.linspace(0,2*PI*turns,k); t=np.linspace(0,1,k); r=(d0+(d1-d0)*t)/2; return sweep([(wire/2*math.cos(b),wire/2*math.sin(b)) for b in np.linspace(0,2*PI,8,endpoint=False)],np.c_[r*np.cos(a),r*np.sin(a),wire/2+(h-wire)*np.clip((t*turns-.6)/(turns-1.2),0,1)])
boxp('grease spring','steel',cone_coil(2.6,4.6,.19,4.6,1.36).rotate((-90,0,0)),[P(0,Z0+.57,18.8)])
rod=ext(outline([(-.62,-.55,.5),(.62,-.55,.5),(.45,.6,.2),(.45,3.2),(-.45,3.2),(-.45,.6,.2)],0,6),.3,holes=[(0,0,.55)]); boxp('grease indicator rod','steel',rod,[P(0,Z0-1.15,18.65+k) for k in(-4.34,4.34)])
boxp('indicator rod cotter','steel',cotter(.14,1.3),[P(0,Z0+2.3,18.8+k,rx=0,rz=90) for k in(-4.34,4.34)])
lid=slab(outline([(-3.75,-1.25,1.2),(3.75,-1.25,1.2),(3.75,1.25,1.2),(-3.75,1.25,1.2)],0,7),-.32,0,.05,[(sg*2.95,0,.46) for sg in(-1,1)])+box(4.6,1.4,.3,.1).translate((0,0,.1)); LP=P(0,Z0+2.2,CW[0]-.05)
boxp('cellar hand-hole lid','cast',lid,LP); boxp('hand-hole gasket','leather',slab(outline([(-3.7,-1.2,1.2),(3.7,-1.2,1.2),(3.7,1.2,1.2),(-3.7,1.2,1.2)],0,7),0,.05)-box(4.8,1.6,1,0)-union_([cyl(.46,1,c=0,n=12).translate((sg*2.95,0,0)) for sg in(-1,1)]),LP)
boxp('hand-hole lid bolt','steel',(head(.375)+shank(.375,1.2)).rotate((180,0,0)).translate((0,0,-.32)),[LP@P(sg*2.95) for sg in(-1,1)])
# ------------------------------------------------------------------ dust guard on the inner end, in halves
dg=(cz(8.0,WA-.28,WA-.02,.03)-cz(AX+.06,0,40,0)); hf=[dg^box(40,20,60,0).translate((0,sg*10.02,18)) for sg in(1,-1)]
hf[1]=hf[1]-box(8.3,9,9,0).translate((0,Z0+1.2-.1,WA)); hf[0]=hf[0]^box(2*BX,40,60,0)
sc=[(BX-.65)*1.0]; ds=[(7.,a) for a in(20,55,90,125,160)]; dl=[(7.,a) for a in(-20,-40,-140,-160)]
hol=union_([cz(.2,5,20,0,r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for r,a in ds+dl])
boxp('dust guard, upper half','steel',hf[0]-hol); boxp('dust guard, lower half','steel',(hf[1]-hol)^box(2*BX,40,60,0))
boxp('dust guard felt ring','lagging',tz(AX+.55,AX+.01,WA-.62,WA-.28,.04)); boxp('felt ring keeper','steel',tz(AX+.75,AX+.35,WA-.72,WA-.62,.02))
boxp('dust guard screw','steel',(head(.3)+shank(.3,.8)).rotate((180,0,0)),[pol(r,a,WA-.28) for r,a in ds]+[pol(r,a,WA-.28) for r,a in dl if abs(math.sin(math.radians(a))*r)<3.])
# ------------------------------------------------------------------ shoe (front), wedge (rear) and the wedge bolt
sh0,sh1=Z_BIND+.02-40,9.45; mz=(sh0+sh1)/2; prs=lambda pts,a,b,c=.03: slab(pts,a,b,c)
shoe=prs([(BX+.004,sh0),(jf(sh0)-.005,sh0),(jf(sh1)-.005,sh1),(BX+.004,sh1)],17.52,24.48)
for a,b in((17.52,17.97),(24.03,24.48)): shoe+=prs([(BX+.1,sh0),(FX-.1,sh0),(FX-.1,sh1),(BX+.1,sh1)],a,b)
shoe=shoe-union_([box(4,30,.9,0).translate((jf(0)+2.-.3,0,w)) for w in()]+[box(.1,14,.22,0).translate((BX+.02,mz,21+k)) for k in(-1.8,0,1.8)]+[cyl(.7,4,'x',c=0,n=14).translate((jf(0),v,21)) for v in(6.5,-6.5)])
boxp('shoe, cast iron','turned',shoe); boxp('shoe grease plug','brass',cyl(.68,.6,'x',c=.05,n=12),[P(jf(v)-.45,v,21) for v in(6.5,-6.5)])
# the wedge bears directly on the slanting jaw, thick end down: pushed up it takes up the wear (gaps printed, 1 in at the top and 3 3/16 at the foot)
zw0=sh0+1.3; zw1=sh1-.5; LIP=.6; bu=-9.5
wed=prs([(-BX-.004,zw0),(-BX-.004,zw1),(-jb(zw1)+.005,zw1),(-jb(zw0)+.005,zw0)],17.52,24.48)
for a,b in((17.52,17.97),(24.03,24.48)): wed+=prs([(-BX-.1,zw0),(-BX-.1,zw1),(-jb(zw1)-LIP,zw1),(-jb(zw0)-LIP,zw0)],a,b)
wed=wed-box(3.,1.0,1.9,.05).translate((bu-.95,zw0+.75,21))-box(3.,1.6,.93,.02).translate((bu-1.03,zw0+.2,21))-union_([box(.1,13,.22,0).translate((-BX-.02,mz,21+k)) for k in(-1.8,0,1.8)])          # slot for the bolt's head, open toward the jaw
boxp('wedge, cast iron','turned',wed)
# a nut above the binder and two below it: the bolt can push the wedge up and draw it down
WD=.875; zb=Z_UNDER-40; tb=box(.84,.72,1.64,.06).translate((0,zw0+.72,0))+cyl(WD-.02,zw0+.6-(zb-3.3),'y',c=.1).translate((0,(zw0+.6+zb-3.3)/2,0)); boxp('wedge bolt','turned',tb,P(bu,0,21))
nf=lambda y,up: P(bu,y,21,rx=-90 if up else 90)
boxp('wedge bolt upper nut','steel',_hex(1.3125,.8)-cyl(WD-.02,3,c=0),[nf(Z_BIND-40+.01,1)]); boxp('wedge bolt nut','steel',nut(WD),[nf(zb,0)]); boxp('wedge bolt lock nut','steel',_hex(AF(WD),.5)-cyl(WD-.02,3,c=0),[nf(zb-.9,0)])
boxp('wedge bolt cotter','steel',cotter(.16,1.55),P(bu,zb-2.1,21,ry=90))
# ------------------------------------------------------------------ oil box on the frame, its pipes and the cups on the box
MU=np.diag([-1.,1,1,1])
def boxq(name,mat,q,at=None,**k):
    "behind the front axle instead of ahead of it: the cross-tie bolts are in the way there"
    at=[np.eye(4)] if at is None else [at] if isinstance(at,np.ndarray) else at; boxp(name,mat,q,at,(1,2),**k); boxp(name,mat,q,[MU@T for T in at],(0,),**k)
ob=(box(5,3.4,1.65,.15)-box(4.5,3.4,1.2,.1).translate((0,.4,0)))+box(.2,3.0,1.3,0).translate((-.8,-.1,0))+box(.2,3.0,1.3,0).translate((.8,-.1,0)); lug=slab(outline([(-4.05,-.6,.5),(4.05,-.6,.5),(4.05,.6,.5),(-4.05,.6,.5)],0,5),-.82,-.45,.04,[(sg*3.55,0,.5) for sg in(-1,1)]); OB=P(14.,16.3,24.84)
boxq('oil box for the driving box','paint_black',ob+lug,OB); boxq('oil box lid','paint_black',box(5.2,.18,1.62,.05).translate((0,1.8,0))+cyl(.35,1.4,'x',n=10).translate((0,1.9,-.64))+box(.8,.2,.5,.05).translate((0,1.95,.75)),OB)
boxq('oil in the box','soot',box(4.4,2.,1.1,.05).translate((0,-.2,.12))-box(.24,4,2,0).translate((-.8,0,0))-box(.24,4,2,0).translate((.8,0,0)),OB) 
boxq('oil box bolt','steel',head(.5)+shank(.5,1.6),[OB@P(sg*3.55,0,-.45) for sg in(-1,1)])
op=[((12.3,14.7,24.84),(12.3,12.6,24.84),(8.9,11.2,25.1),(8.9,8.75,25.1)),((14.,14.7,24.84),(14.,11.6,24.84),(11.05,9.4,24.84),(11.05,4.4,24.84),(9.9,4.0,24.95)),((15.7,14.7,24.84),(15.7,11.,24.84),(11.85,8.2,24.84),(11.85,-3.0,24.84),(10.,-3.4,24.95))]
for i,q in enumerate(op): boxq(['oil pipe to the hub liner','oil pipe to the shoe','oil pipe to the cellar side'][i],'copper',pipe(q,.42,1.1,9))
for n_,(m_,q_) in union(.42).items(): boxq('oil pipe '+n_,m_,q_.rotate((90,0,0)),[P(u,14.35,24.84) for u in(12.3,14.,15.7)])
ck={'oil cup, box flange':('brass',_hex(1.05,.4)+cyl(.6,1.,c=.03).translate((0,0,-.4))+rev([(0,.38),(.4,.38),(.62,.7),(.62,1.5),(0,1.5)],n=18)),'oil cup lid':('brass',rev([(0,1.5),(.68,1.5),(.68,1.63),(.3,1.8),(0,1.82)],n=18)+cyl(.2,.3,n=10).translate((0,0,1.9)))}
for n_,(m_,q_) in ck.items(): boxp(n_,m_,q_.rotate((-90,0,0)),[P(-7.6,Z1,25.08),P(-7.2,Z1,14.9),P(7.2,Z1,14.9)])
def oclip(us,v):
    "block between frame and pipes, strap over them, two cap screws"
    u0,u1=max(min(us)-1.32,10.14 if v>0 else 10.72),max(us)+1.32; m=(u0+u1)/2; w=u1-u0; bore=union_([cyl(.44,2,'y',c=0,n=12).translate((u,v,24.84)) for u in us]); bl=box(w,.8,.72,.05).translate((m,v,24.37))-bore; st=(box(w,.8,.1,.02).translate((m,v,24.8))+union_([cyl(.62,.8,'y',c=.02,n=14).translate((u,v,24.84)) for u in us]))-bore-box(9,2,1,0).translate((m,v,24.265))-union_([cyl(.34,3,c=0,n=12).translate((u,v,24.8)) for u in((u0+.38 if u0>10.2 else u0+.29),u1-.38)])
    boxq('oil pipe clamp block','forged',bl); boxq('oil pipe strap','steel',st); boxq('oil pipe strap screw','steel',head(.3125)+shank(.3125,1.3),[P(u,v,24.86) for u in((u0+.38 if u0>10.2 else u0+.29),u1-.38)])
oclip((11.05,11.85),6.2); oclip((11.85,),-.6)
from letin import give
give(S,[('driving box, cast steel','oil pipe to the *'),('driving box, cast steel','oil cup, box flange'),('cellar, cast iron','grease indicator rod',.02),('grease follower plate','grease indicator rod')])          # drilled for the pipes, tapped for the cups, slotted for the rods
S.save()
