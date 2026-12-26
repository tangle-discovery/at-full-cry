"""Tender underframe, two trucks, couplers, brakes and pipes, and everything between engine and tender below the deck.
WHAT IT FOLLOWS. Sizes are read (P) or scaled off (S) there and nothing is copied in: the Locomotive Dictionary 1916, this road's own 7,000 gallon tender (underframe figs 1763 to 1777, brake piping 1767,
draft gear 1852 to 1863, water scoop 1842 to 1851, class E6s truck figs 1909 and 1911), and the photograph of 1737 in the Railway Age Gazette, July 1914, page 343, which shows that same truck.
SIZES
 wheelbase of a truck 77 in, truck centres 212 in (P 1763, 1909; the photograph, scaled on the axles, agrees).  The x in these lines are the file's own; layout.TENDER_DX, 2.5, is added to all of them     wheels 36 in (P), rolled steel, with their plate shape (S)
 sills 10 in channels (P), z 30.5 to 40.5 (layout.SILL: the photograph; fig. 1763 scaled gives 40.7 for the top of the empty tender's); body bolsters at the truck centres, middle cross-bearer at x=-477 (S 1763), one single diaphragm at -533 (assumed)     coupler centre 35 in (P), contour after the common pattern (assumed)
 truck: cast steel pedestal frame, a yoke and two nests of coil springs to every box, four full elliptic springs abreast in the middle window, spring plank on swing links (S 1909, 1911)     straps under the side sill 40 3/4 in each side of the truck centre, the last one 39 7/8 (P)
 brake cylinder 12 x 12 and reservoir 14 x 33 on the left side (P 1767); beams, levers, slack adjuster and hand brake chain gear (places assumed)
 drawbar 36 3/4 in over the outer ends of its holes (P 1854), its pins 34 apart when it pulls; the tender's pin 11.8 in behind the front (S 1763); buffer sprung on the engine, its face 10 1/4 in behind the frame (P, Engineering, 4 August 1916, p. 98), a 4 in block on the tender (P 1790)     step pocket 14 in wide, lowest step thrown back (S photograph)
 third pipe, double check valve, high-speed reducing valve: P 1765 and 1767, 'for ET equipment'; insides of both valves assumed, after the maker's list of parts (Westinghouse Air-Brake Handbook 1913, p. 367).
 Place of the frogs, the jack and the safety chains assumed
JOINTS
 deck       : top of the deck plates z=41 (layout.TENDER_DECK), x -650 to -325, |y| to 58. The tank stands on it; rivets on it are flush
 boxes      : front end sill box and step posts x -325 to -311, |y| to 52, top z=66 (layout.TENDER_PLATFORM; 5 ft 6 in printed, Engineering, 4 August 1916, p. 98). Rear box x -662 to -650, top z=53, the ladder's feet on it
 tank       : valves at (-356.5,+-47), wash-out holes (-374.5,+-47), scoop hole 18.5 x 19 centred (-494.25,0), two scoop air pipes up through the deck at (-345.8,36.1) and (-342.8,36.1) into union nuts, open to z=45
 drawbar    : layout.DRAWBAR_PIN and SAFETY_PIN_TENDER; the engine's pin must be 2 3/4 in for the bar and 1 7/8 for the safety bars. The buffer housing sits on the rear wall of the frame's deck casting, x=-294.25, |y| to 12.75, z 35.7 to 45.8, four 1 1/8 in tap bolts at |y| 11.45, z 38.35 and 43.15
 train pipes: hose nipples meet the engine's unions (brakes) at x=-286.6, y=-14 (brake); -286, -17 (signal); -286.9, +14 (steam heat), z=25, 26, 25; -286, -14.6, z=21.6 (third pipe). Cut-out cocks in front of the sill at x=-308.5; behind them the
              pipes run under the sill and rise beside the centre sill to z=35 (the truck bolster stands in the way at 26), then to z=36 and 33.6 at the rear cocks
 injectors  : feed hoses end in union nuts on the feed pipes of mountings, whose threads end at (-303.8, +-25.25, 26.9), facing back
 hand brake : shaft at (-336.5,36.5) (P 1767; the photograph shows the wheel at -335.7 +-1.5 on the engine's own scale, this one stands at -334.0 there), through a tube in the water bottom, its guide on top of the left water leg, z=107.1
MOVES       : wheels in their nodes; the two trucks turn on their centre pins; levers, beams and shoes about their pins; one journal box lid stands open (front truck, near side, rear box)
"""
from kit import *; from kit import _hex; import layout as L
import re,fnmatch
from airfit import tubing,cut_out_cock,plug_cock,angle_cock,hose_nipple,kit_into
from letin import give,drop,spot,relieve
class Sub_(Sub):
    "every nut and bolt head stands at its own angle, as spanners leave them"
    rg=np.random.default_rng(1737); dx=0.; dz=0.; tx=L.TENDER_DX   # everything added is moved by dx along the engine and dz up; tx: how far the whole tender stands forward of the numbers in this file (layout.py). The numbers in this file are from before that move; engine(f) is for what stays with the engine
    def add(s,name,mat,solid,at=None,**k):
        if re.search(r'(bolt|nut|stud|plug)$',name) and 'cock plug' not in name and at is not None and not solid.is_empty():
            b=solid.bounding_box(); at=[at] if isinstance(at,np.ndarray) and at.ndim==2 else list(at)
            if max(abs(b[0]+b[3]),abs(b[1]+b[4]))<.12 and abs((b[3]-b[0])-(b[4]-b[1]))<.25*(b[3]-b[0]): at=[t@P(rz=float(s.rg.uniform(0,60))) for t in at]
        dx=s.dx+(0. if k.get('node') else s.tx)
        if dx or s.dz: at=[P(dx,0,s.dz)@t for t in([P()] if at is None else [at] if isinstance(at,np.ndarray) and at.ndim==2 else at)]
        Sub.add(s,name,mat,solid,at,**k)
S=Sub_('tendertrucks'); DZ=38.; UP=L.TENDER_DECK-DZ; RB=.65; TC=[c-L.TENDER_DX for c in L.TENDER_TRUCK_CENTRES]; H=L.TENDER_TRUCK_WB/2; DH=H-33.; TT=[P(c,0,0) for c in TC]; ZS=DZ-.5; ZB=ZS-10; YS=58.; XF,XR=-325.,-650.; XB=-477.
U=lambda l: M.batch_boolean(l,m3.OpType.Add); RZ=P(rz=180); sgn=(-1,1)
def T2(ts): "places in the truck's own frame, on both trucks"; return [c@t for c in TT for t in(ts if isinstance(ts,list) else [ts])]
def tr(name,mat,s,at=None,both=False,**k): S.add(name,mat,s,T2([P()] if at is None else at),both=both,**k)
# The body (sills, deck and all that hangs from them) is drawn for a deck at 38 and set UP, 3 in, to layout's height; body(f) does that. How the 3 in are taken: fig. 1763, scaled, hangs a hollow centre plate about 3 7/8 below the sills, and
# fig. 1909 prints the truck's seat 27 1/4 above the rail under the empty tender (ours, loaded, 26.6): the truck bolster stands RB higher on its elliptic springs and the body's centre plate and side bearings are as deep as the print's.
def body(f):
    def g(*a,**k):
        S.dz=UP
        try: return f(*a,**k)
        finally: S.dz=0.
    g.__name__=f.__name__; return g
def engine(f):
    def g(*a,**k):
        S.tx=0.
        try: return f(*a,**k)
        finally: S.tx=L.TENDER_DX
    g.__name__=f.__name__; return g
def rv(d,g=1.): "rivet: both snap heads and the shank, light"; r=.82*d; h=.6*d; return rev([(0,-g-h),(.62*r,-g-.8*h),(r,-g),(d/2,-g),(d/2,0),(r,0),(.62*r,.8*h),(0,h)],n=9)
def rvc(d,g=1.): "rivet with the upper head sunk flush"; r=.82*d; h=.6*d; return rev([(0,-g-h),(.62*r,-g-.8*h),(r,-g),(d/2,-g),(d/2,-.3*d),(.78*d,-.01),(0,-.01)],n=9)
def chan(b,h,tw,tf): "channel section: web on v axis, flanges toward +u, foot at v=0"; return [(0,0),(b,0),(b,.75*tf),(tw+.25,1.25*tf),(tw,1.25*tf+.25),(tw,h-1.25*tf-.25),(tw+.25,h-1.25*tf),(b,h-.75*tf),(b,h),(0,h)]
def ang(a,b,t): return [(0,0),(a,0),(a,.7*t),(t+.2,t),(t,t+.2),(.7*t,b),(0,b)]
def mv(p,du=0,dv=0,su=1,sv=1): q=[(su*u+du,sv*v+dv) for u,v in p]; return q if su*sv>0 else q[::-1]
def lin(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
def jam(d): return nut(d)^M.cube((4*d,4*d,.55*d),True).translate((0,0,.275*d))
def bolts(name,d,at,grip,mat='steel',lock=False,both=False,square=False,**k):
    S.bolts(name,d,at,grip,mat=mat,both=both,square=square,**k)
    if lock: S.add(name+' lock nut',mat,jam(d),[t@P(0,0,-grip-d,180) for t in at],both=both,**k)
def links(ca,ra,cb,rb,L_,w,sag,xa,xb):
    """Places for chainlink(L_,w) between two eyes: centre and inner radius of each, axis of each ring.  Every link reaches from one point of contact to the next, so that no wire stands in another; the sag is taken as near the one asked for as whole links allow.  Needs w under .2 L_"""
    ca,cb=np.array(ca,float),np.array(cb,float); p=L_-2*w-.012; un=lambda v:v/np.linalg.norm(v)
    Q=np.linspace(0,1,161)[:,None]
    def lay(A,B,s,n):
        "the points of contact on the curve of sag s, and how much too long the n links are for it"
        d=un(B-A); dn=np.array((0,0,-1.))-d*(-d[2]); dn=un(dn) if np.linalg.norm(dn)>.3 else un(np.array((1.,0,0))-d*d[0]); X=A+(B-A)*Q+4*s*Q*(1-Q)*dn; a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; k=np.full(n,p)
        for _ in range(5): c=np.r_[0,np.cumsum(k)]*a[-1]/k.sum(); V=np.stack([np.interp(c,a,X[:,m]) for m in range(3)],1); l=np.linalg.norm(np.diff(V,axis=0),axis=1); k=np.diff(c)*p/l
        return k.sum()-a[-1],V
    def solve(n):
        A,B=ca+un(cb-ca)*ra,cb+un(ca-cb)*rb
        for _ in range(8):
            if n*p<=np.linalg.norm(B-A)+1e-3: return None
            a,b=0.,n*p
            for _ in range(26): m=(a+b)/2; a,b=(m,b) if lay(A,B,m,n)[0]>0 else (a,m)
            V=lay(A,B,b,n)[1]; A,B=ca+un(V[1]-V[0])*ra,cb+un(V[-2]-V[-1])*rb
        return b,V
    best=None
    for n in range(1,80):
        s=solve(n)
        if s is None: continue
        o=[]; u=np.array(xa,float)
        for i,(a,b) in enumerate(zip(s[1],s[1][1:])): d=un(b-a); u=un(u-d*(u@d)); v=u if i%2==0 else np.cross(d,u); T=np.eye(4); T[:3,0]=v; T[:3,1]=np.cross(d,v); T[:3,2]=d; T[:3,3]=(a+b)/2; o.append(T)
        c=abs(s[0]-sag)+(0 if abs(o[-1][:3,0]@un(np.array(xb,float)))>.7 else 50)
        if best is None or c<best[0]: best=(c,o)
        if s[0]>sag+4: break
    return best[1]
def wound(pts,L_,w,spin=45):
    "the same along a given line (round a sheave or a shaft), each link turned 45 degrees, right and left in turn, as a chain lies on a drum"
    X=np.array(pts,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; f=lambda q:np.array([np.interp(q,s,X[:,i]) for i in range(3)]); p=L_-2*w-.012; q=0.; V=[f(0)]; o=[]; u=None
    while True:
        a,b=q,q+1.6*p
        for _ in range(34): m=(a+b)/2; a,b=(m,b) if np.linalg.norm(f(m)-V[-1])<p else (a,m)
        if b>s[-1]-1e-3: break
        q=a; V.append(f(q))
    for i,(a,b) in enumerate(zip(V,V[1:])): d=(b-a)/np.linalg.norm(b-a); z_=np.array((0,0,1.)); z_=z_-d*(z_@d); z_/=np.linalg.norm(z_); y_=np.cross(z_,d); k=math.radians(spin+90*(i%2)); T=np.eye(4); T[:3,0]=z_*math.cos(k)+y_*math.sin(k); T[:3,2]=d; T[:3,1]=np.cross(d,T[:3,0]); T[:3,3]=(a+b)/2; o.append(T)
    return o
YF=38.75                                                    # centre of side frame and journal
BX=[P(k*H) for k in sgn]; B=lambda f: [p@q for p in BX for q in f]
def LID(k,op=0): "lid's own frame on the left side: x along the truck, y up the lid, z outward"; a=math.radians(-11+op); T=np.eye(4); T[:3,0]=(-1,0,0); T[:3,1]=(0,math.sin(a),math.cos(a)); T[:3,2]=(0,math.cos(a),-math.sin(a)); T[:3,3]=(k*H,45.2,25.2); return T
# =================================================================== THE TRUCK (x from the truck centre, y left, z from the rail) ===========================================================
def sideframe():
    hf=[(28.1,9.25,1.2),(30.2,6.2,.5),(33.5,6.2,.5),(33.5,26.8,1.0),(43.5,26.8,1.0),(43.5,6.2,.5),(46.8,6.2,.5),(46.8,25.9,1.0),(53.7,25.9,.5),(54.0,27.6,.8),(49.7,30.6,9),(44.0,32.6,12),(33.0,32.6,12),(23.4,29.4,14),(14.3,28.75,2)]
    s=ext(outline(hf+[(-p[0],)+tuple(p[1:]) for p in hf[::-1]]),5.,'y',c=.3)
    win=ext(outline([(-7.2,12.2),(7.2,12.2),(7.2,26.),(-7.2,26.)],2.2),20,'y')
    o1=[(11.9,12.9,2.2),(30.1,11.6,1.),(30.1,25.9,.6),(21.0,25.9,.8),(11.9,24.6,2)]; op=[ext(outline(o1),20,'y'),ext(outline([(-p[0],)+p[1:] for p in o1[::-1]]),20,'y')]
    rim=ext(outline([(-8.1,11.3),(8.1,11.3),(8.1,26.9),(-8.1,26.9)],2.8),5.7,'y',c=.2)-win
    pads=[cyl(3.0,5.5,'y',c=.15,at=(k*9.6,0,z)) for k in sgn for z in(15.2,21.4)]+[box(14,5.7,1.1,.2,at=(k*15.3,0,10.2)) for k in sgn]+[cyl(2.9,3.3,'x',c=.15,at=(k*(H+j*6.55),0,7.9)) for k in sgn for j in sgn]
    hol=[cyl(1.06,9,'y',c=0,at=(k*9.6,0,z)) for k in sgn for z in(15.2,21.4)]+[cyl(1.45,18,'x',c=0,at=(k*H,0,7.9)) for k in sgn]+[cyl(3.3,13.,'x',c=0,at=(k*(H-14.8),0,7.9)) for k in sgn]+[cyl(1.06,8,'z',c=0,at=(u,0,29.5)) for u in(-4.4,-1.47,1.47,4.4)]
    lips=[(ext(outline([(k*10.95,12.0,2.6),(k*30.4,10.5,1.),(k*30.4,25.8,.6),(k*20.6,25.8,.8),(k*10.95,25.4,2.4)][::k]),5.6,'y',c=.2)) for k in sgn]
    s=U([s,rim]+pads+lips)-U(hol+op+[win]); tr('truck side frame','cast',s,P(0,YF),both=True,cut=False,tag='scaled')
    tr('spring seat pad on frame','turned',cyl(5.4,.35,c=.05),[P(k*u,YF,25.75) for k in sgn for u in(21+DH,45+DH)],both=True)
    tr('pedestal liner','turned',box(.25,5.0,13.5,.04)-cyl(.5,2,'x',at=(0,0,5.6))-cyl(.5,2,'x',at=(0,0,-4.2)),B([P(j*4.87,YF,17.6) for j in sgn]),both=True)
    tr('liner rivet','steel',rvc(.5,3.7),B([face(j*4.74,YF,17.6+z,(-j,0,0)) for j in sgn for z in(-4.2,5.6)]),both=True)
    tr('pedestal thimble','cast',tube(2.6,1.45,9.76,'x',c=.1),B([P(0,YF,7.9)]),both=True)
    bolts('pedestal tie bolt',1.375,T2([face(k*(H+8.3),YF,7.9,(k,0,0)) for k in sgn]),16.6,lock=True,both=True,cut=False)
    tr('lifting staple','forged',pipe([(-1.1,0,-.3),(-1.1,0,2.2),(1.1,0,2.2),(1.1,0,-.3)],.75,.9,8),[P(k*30.7,YF,32.19,ry=k*-14) for k in sgn],both=True)
    tr('column bolt seat washer','turned',washer(1.),[face(k*9.6,YF+2.75,z,(0,1,0)) for k in sgn for z in(15.2,21.4)],both=True,cut=False)
    lt=text('P R R',1.5,.2,plane='top'); lw=[P(0,YF+2.55,10.05,rx=-90)@P(rz=180)]; S.add('raised road initials on truck frame','cast',lt,[c@r@t for c in TT for r in(P(),RZ) for t in lw],cut=False)
    # spring yokes straddling the box: two plates to each box
    a=[(12+2.05*math.cos(t),15.6+2.05*math.sin(t)) for t in np.linspace(PI*.93,PI*2.1,12)]
    half=[(0,24.405),(4.9,24.405,1.2),(7.6,22.2,3)]+a+[(14.2,19.5,4),(13.4,25.0,5),(9.6,28.6,4),(5.6,29.6,2),(0,29.6)]
    pol=outline(half+[(-p[0],)+tuple(p[1:]) for p in half[::-1][1:-1]]); y1=ext(pol,1.15,'y',[(12,15.6,1.56),(-12,15.6,1.56),(4.1,27.3,.9),(-4.1,27.3,.9)],c=.12)
    tr('spring yoke','cast',y1,B([P(0,YF+j*3.75) for j in sgn]),both=True,cut=False,tag='scaled')
    S.bolts('yoke distance bolt',.8,T2(B([face(j*4.1,YF+4.33,27.3,(0,1,0)) for j in sgn])),8.66,both=True,cut=False)
    SP=B([P(j*12,YF) for j in sgn])
    seat=(rev([(0,16.4),(1.4,16.4),(2.7,17.0),(2.8,17.2),(2.8,17.8),(1.15,17.8),(1.05,18.6),(0,18.6)])+box(3.0,5.6,2.4,.2,at=(0,0,15.9))+cyl(3.0,5.6,'y',c=.2,at=(0,0,15.6)))-cyl(1.56,8,'y',c=0,at=(0,0,15.6))
    tr('lower spring seat','cast',seat,SP,both=True,cut=False)
    tr('spring cap','cast',rev([(0,24.1),(1.0,24.1),(1.05,24.8),(2.85,24.9),(2.85,25.57),(0,25.57)]),SP,both=True,cut=False)
    tr('journal spring, outer coil','forged',coil(4.75,.86,5.5,7.08,14),[p@P(0,0,17.8,rz=37*i) for i,p in enumerate(SP)],both=True,cut=False,tag='scaled'); tr('journal spring, inner coil','forged',coil(2.75,.5,8,6.95,12),[p@P(0,0,17.8,rz=80) for p in SP],both=True,cut=False)
    tr('yoke pin','turned',rev([(0,-5.1),(.65,-5.1),(.75,-4.95),(.75,4.33),(1.15,4.33),(1.15,4.75),(1.0,4.9),(0,4.9)],'y')-box(1.9,.24,.24,0,at=(0,-4.72,0)),[p@P(0,0,15.6) for p in SP],both=True,cut=False)
    tr('yoke pin washer','steel',tube(2.5,1.54,.2,'y'),[p@P(0,-4.44,15.6) for p in SP],both=True); tr('yoke pin cotter','steel',cotter(.2,2.),[p@P(0,-4.72,15.6,rz=90) for p in SP],both=True)
def journalbox():
    cs=outline([(-4.65,24.4,.8),(-4.65,13.4,1.),(-3.2,11.4,1.4),(3.2,11.4,1.4),(4.65,13.4,1.),(4.65,24.4,.8)]); b=ext(cs,14.,'y',c=.12).translate((0,39.7,0))     # y 32.7 to 46.7
    slope=M.cube((20,10,30),True).translate((0,5,0)).rotate((11,0,0)).translate((0,45.5,25.2)); b=b-slope
    inn=outline([(-3.75,22.9,.6),(-3.75,13.8,.8),(-2.7,12.3,1.1),(2.7,12.3,1.1),(3.75,13.8,.8),(3.75,22.9,.6)]); cav=U([ext(inn,20,'y').translate((0,44.4,0))-M.cube((9,20,8),True).translate((0,54.6,11.3)),cyl(7.0,6,'y',c=0,at=(0,34,18)),box(8.0,.8,11.8,0,at=(0,33.55,18.8))])
    fl=[box(2.1,.85,11.0,.12,at=(j*5.45,y,17.6)) for j in sgn for y in(YF-3.05,YF+3.05)]; lug=[box(1.3,1.5,1.7,.15,at=(j*2.55,44.9,24.7)) for j in sgn]+[cyl(1.5,1.3,'x',at=(j*2.55,45.2,25.2)) for j in sgn]
    rib=[box(.6,6.,.7,.1,at=(j*2.2,YF,24.55)) for j in sgn]+[box(.7,11,.8,.1,at=(j*2.2,39.3,11.35)) for j in(-1,0,1)]+[box(9.9,.5,.9,.1,at=(0,32.97,13.2)),box(2.6,.9,1.3,.15,at=(0,46.6,13.6))]
    b=U([b-cav]+fl+lug+rib)-cyl(.7,9,'x',c=0,at=(0,45.2,25.2))-cyl(6.2,5,'y',c=0,at=(0,33,18))
    tr('journal box','cast',b,BX,both=True,tag='scaled')
    # no bolts through the flanges: they would nail the box to the frame, and it must slide in the jaw
    tr('dust guard','wood',box(7.8,.6,11.3,.05,at=(0,33.55,18.7))-cyl(6.45,3,'y',c=0,at=(0,33.55,18)),BX,both=True)
    A=lambda d,l=20: cyl(d,l,'y',c=0,at=(0,YF,18))
    br=ext([(3.05*math.cos(t),18+4.0*math.sin(t)) for t in np.linspace(.25,PI-.25,18)],8.5,'y').translate((0,YF,0))-A(5.72)
    tr('journal brass','bronze',(br+box(4.4,8.4,.9,.1,at=(0,YF,21.55)))-A(5.72),BX,both=True); tr('journal brass lining','turned',(A(5.72,8.4)-A(5.56))^box(5.0,8.4,3,0,at=(0,YF,20.6)),BX,both=True)
    w=ext([(-2.9,22.0),(2.9,22.0),(2.9,22.5),(1.7,22.893),(-1.7,22.893),(-2.9,22.5)],8.0,'y',c=.08).translate((0,YF,0))+U([box(.55,8.,1.0,.1,at=(j*2.6,YF,21.75)) for j in sgn]); tr('journal wedge','cast',w,BX,both=True)
    rng=np.random.default_rng(4); ws=[]
    for i,y in enumerate(lin(35.6,44.2,18)): x=rng.uniform(-2.5,2.5); ws.append(M.sphere(1.0,9).scale((rng.uniform(.8,1.3),rng.uniform(1.0,1.6),rng.uniform(.6,.9))).rotate((rng.uniform(0,40),0,rng.uniform(0,90))).translate((x,y,13.7+.14*x*x)))
    tr('oily waste','hose',(U(ws+[box(5.2,9.4,1.6,.4,at=(0,39.6,13.2))])-A(5.6,30))^(ext(inn,20,'y').translate((0,43.9,0))),BX,both=True)
    # lid on its pin, held shut by the broad leaf spring
    lid=U([ext(outline([(-4.0,-9.9,1.6),(4.0,-9.9,1.6),(4.35,-.5,.5),(-4.35,-.5,.5)]),.28,'z',c=.06).translate((0,0,.6)),ext(outline([(-2.9,-8.6,1),(2.9,-8.6,1),(3.0,-2.8,.6),(-3.0,-2.8,.6)]),.3,'z',c=.1).translate((0,0,.85)),box(3.4,1.4,.5,.1,at=(0,-10.0,.75)),cyl(1.25,3.5,'x'),box(3.5,1.6,.42,.08,at=(0,-.6,.52)),ext(outline([(-4.0,-9.9,1.6),(4.0,-9.9,1.6),(4.35,-1.5,.5),(-4.35,-1.5,.5)]),.2,'z').translate((0,0,.4))-ext(outline([(-3.5,-9.4,1.3),(3.5,-9.4,1.3),(3.8,-2.,.5),(-3.8,-2.,.5)]),1,'z').translate((0,0,.4))])-cyl(.68,9,'x',c=0)-U([box(1.45,1.8,3.,0,at=(j*2.55,-.6,.6)) for j in sgn])
    q=[c@r@LID(k) for c in TT for r in(P(),RZ) for k in sgn]; op=TT[0]@RZ@LID(1); shut=[t for t in q if not np.allclose(t,op)]; al=shut+[TT[0]@RZ@LID(1,-118)]
    S.add('journal box lid','cast',lid,al,cut=False); S.add('lid hinge pin','turned',cyl(.65,7.1,'x')+cyl(1.0,.3,'x',at=(3.5,0,0)),q,cut=False); S.add('hinge pin cotter','steel',cotter(.13,1.1),[t@P(-3.3,0,0) for t in q],cut=False)
    sp=sweep([(-1.05,-.07),(1.05,-.07),(1.05,.07),(-1.05,.07)],[(0,.8,-.3),(0,.87,.3),(0,.45,.95),(0,-.4,1.18),(0,-1.8,1.24),(0,-3.0,1.072),(0,-4.2,1.072),(0,-5.4,1.072),(0,-6.0,1.3)]); S.add('lid spring','steel',sp-U([cyl(.43,3,c=0,at=(j*.6,-3.7,1.2)) for j in sgn]),al,cut=False)
    S.add('lid spring rivet','steel',rv(.42,.685),[t@P(j*.6,-3.7,1.144) for t in al for j in sgn],cut=False)
    S.add('raised road initials','cast',text('P R R',1.2,.2,plane='top'),[t@P(0,-7.3,1.02) for t in al],cut=False)
def bolster():
    # cast steel transom: flanged top plate, two webs, wide ends bolted to the side frames
    top=[(10.6,-20),(13.4,-33,3),(13.4,-41.4,.6),(-13.4,-41.4,.6),(-13.4,-33,3),(-10.6,-20)]; top=outline(top+[(-10.6,20),(-13.4,33,3),(-13.4,41.4,.6),(13.4,41.4,.6),(13.4,33,3),(10.6,20)])
    hole=[(-7.75,-30.5,1.5),(7.75,-30.5,1.5),(7.75,30.5,1.5),(-7.75,30.5,1.5)]
    prf=outline([(-42,28.75),(-21,28.75,2),(-15.5,25.,2),(15.5,25.,2),(21,28.75,2),(42,28.75),(42,30.05),(20.6,30.05,2),(15.1,26.3,2),(-15.1,26.3,2),(-20.6,30.05,2),(-42,30.05)]); und=ext(outline([(-42,9),(42,9),(42,28.9),(20.9,28.9,2),(15.4,25.2,2),(-15.4,25.2,2),(-20.9,28.9,2),(-42,28.9)]),40,'x')
    t=(ext(top,12,'z',c=0).translate((0,0,27.))-ext(outline(hole),14,'z').translate((0,0,27.)))^ext(prf,40,'x')
    web=[ext(outline([(-35.85,28.9),(-35.85,11.5,.6),(-29,11.,2),(-22,9.4,4),(22,9.4,4),(29,11.,2),(35.85,11.5,.6),(35.85,28.9)]),1.1,'x',c=.1).translate((k*8.45,0,0))-U([cyl(3.4,4,'x',c=0,at=(k*8.45,y,17)).scale((1,1.6,1)).translate((0,-y*.6,0)) for y in(-9,9)]) for k in sgn]
    ft=[box(3.0,43,.9,.15,at=(k*9.4,0,9.9)) for k in sgn]; ends=[box(4.4,1.3,14.5,.15,at=(k*9.8,y*35.25,21.7)) for k in sgn for y in sgn]
    ribs=[ext([(9.0,10.3),(10.8,10.3),(10.4,28.9),(9.0,28.9)] if k>0 else [(-10.8,10.3),(-9.0,10.3),(-9.0,28.9),(-10.4,28.9)],.8,'y').translate((0,y,0)) for k in sgn for y in(-18.4,-14.5,-4,4,14.5,18.4)]
    hol=[cyl(1.06,4,'z',c=0,at=(u,y*YF,29.5)) for u in(-4.4,-1.47,1.47,4.4) for y in sgn]+[cyl(1.06,5,'y',c=0,at=(k*9.6,y*36,z)) for k in sgn for y in sgn for z in(15.2,21.4)]+[cyl(1.8,6,'x',c=0,at=(k*9,y*21,25)) for k in sgn for y in sgn]+[cyl(.46,6,c=0,at=(k*9.45,y*21,25)) for k in sgn for y in sgn]+[cyl(2.15,2.,'y',c=0,at=(k*9.6,y*33.58,z)) for k in sgn for y in sgn for z in(15.2,21.4)]
    boss=[cyl(3.4,1.9,'x',c=.15,at=(k*8.9,y*21,25.)) for k in sgn for y in sgn]
    arms=[box(9.4,3.8,1.3,.15,at=(k*14.9,y*29.9,29.4)) for k in sgn for y in sgn]+[ext([(k*8.6,28.9),(k*8.6,24.),(k*15.2,27.6),(k*15.2,28.9)][::k],1.0,'y').translate((0,y*29.9,0)) for k in sgn for y in sgn]
    tr('truck transom','cast',U([t,U(web+ft+ends+ribs+boss)^und]+arms)-U(hol),tag='scaled')
    S.bolts('transom bolt',1.,T2([face(u,YF,30.05,(0,0,1)) for u in(-4.4,-1.47,1.47,4.4)]),4.1,both=True,cut=False)
    bolts('column bolt',1.,T2([face(k*9.6,YF+2.9,z,(0,1,0)) for k in sgn for z in(15.2,21.4)]),7.07,lock=True,both=True,cut=False)
    # bolster: an inverted trough over the springs, the centre plate bowl in the middle
    side=outline([(-29.8,27.0),(-29.8,19.5,1),(-20,18.5,3),(-13,12.4,4),(13,12.4,4),(20,18.5,3),(29.8,19.5,1),(29.8,27.0),(19,27.9,2),(12,24.6,3),(-12,24.6,3),(-19,27.9,2)])
    bs=[ext(side,.75,'x',c=.08).translate((k*7.0,0,0)) for k in sgn]; prof=[(-29.8,27.3),(-19,27.3),(-12,23.9),(12,23.9),(19,27.3),(29.8,27.3),(29.8,28.4),(18.6,28.4),(11.6,25.0),(-11.6,25.0),(-18.6,28.4),(-29.8,28.4)]
    bs+=[ext(prof,14.75,'x',c=.1),box(14.2,24,.9,.1,at=(0,0,13.0)),box(.8,18.8,11,.1,at=(0,0,18.6))]+[box(12.8,.8,11,.1,at=(0,y,18.6)) for y in(-8.9,-3.95,3.95,8.9)]+[cyl(7.6,11,c=.1,at=(0,0,18.8))]
    bs+=[box(13.1,5.6,1.7,.1,at=(0,k*25,26.555)) for k in sgn]; S.dz=RB
    tr('truck bolster','cast',U(bs)-cyl(3.1,30,c=0,at=(0,0,18))-U([cyl(2.05,.7,c=0,at=(a*5.2,b*25+e*1.7,25.85)) for a in sgn for b in sgn for e in sgn]),tag='scaled')
    cp=rev([(1.55,25.01),(6.9,25.01),(6.9,26.6),(6.75,26.9),(6.1,26.9),(6.0,25.75),(2.6,25.75),(2.5,26.6),(1.55,26.6)])+(box(13.6,13.2,.74,.12,at=(0,0,25.38))-cyl(12,3,c=0,at=(0,0,25.4)))
    CB=[P(k*5.5,j*5.85,25.75) for k in sgn for j in sgn]; tr('truck centre plate','cast',cp-U([cyl(.95,4,c=0,at=(t[0,3],t[1,3],25)) for t in CB])); tr('centre plate rivet','steel',rv(.875,1.87),CB)
    tr('centre plate bronze disc','bronze',tube(11.9,5.3,.22,c=.02,at=(0,0,25.87)))
    tr('side bearing block','cast',box(12.,5.2,1.05,.2,at=(0,0,.03))+box(8,3.4,1.2,.2,at=(0,0,.2)),[P(0,25,28.9)],both=True); tr('side bearing wear plate','turned',ext(outline([(-5.2,-1.5,.4),(5.2,-1.5,.4),(5.2,1.5,.4),(-5.2,1.5,.4)]),.3,c=.05),[P(0,25,29.82)],both=True); tr('side bearing rivet','steel',rv(.75,3.25),[P(k*5.2,25+j*1.7,29.45) for k in sgn for j in sgn],both=True)
    tr('bolster chafing plate','turned',box(.25,7,7,.05),[P(k*7.5,24,23.3) for k in sgn],both=True); tr('transom chafing plate','turned',box(.27,7,8,.05),[P(k*7.765,24,23.3) for k in sgn],both=True); tr('chafing plate rivet','steel',rvc(.5,1.0),[face(k*7.625,24+j*2.6,23.3+z,(k,0,0)) for k in sgn for j in sgn for z in(-2.6,1.5)],both=True)
    S.dz=0.; h_=RB/2; zq=18.85+h_          # full elliptic springs, four abreast, each of two halves of nine leaves with bands and end clips
    y0=25.; th=.5; hl=14.6; wd=3.05; pk=[-4.86,-1.62,1.62,4.86]; cam=lambda y: (1.25+h_)*(y/hl)**2
    for i in range(9):
        l=hl-i*1.35; ys=np.linspace(-l,l,13); up=[(y,1.62+h_+i*th-cam(y)) for y in ys]; pol=up+[(y,v+th-.035) for y,v in up[::-1]]
        lf=ext(pol,wd,'x'); tr('elliptic spring leaf' if i else 'elliptic spring main leaf','forged',lf,[P(u,y0,zq,rx=r) for u in pk for r in(0,180)],both=True)
    bd=box(13.2,3.6,5.6,.15,at=(0,0,4.05+h_))-U([box(wd+.06,9,4.62,0,at=(u,0,3.9+h_)) for u in pk]); tr('spring band','cast',bd,[P(0,y0,zq,rx=r) for r in(0,180)],both=True)
    tr('spring end clip','forged',box(wd+.02,.59,1.7,.1,at=(0,.205,0))+box(wd+.02,.5,.62,.05,at=(0,-.25,0))-cyl(.53,9,'x',c=0),[P(u,y0+j*14.75,zq,rz=0 if j>0 else 180) for u in pk for j in sgn],both=True); tr('spring end bolt','steel',cyl(.5,13.1,'x')+turn(_hex(1.1,.2),'x').translate((6.4,0,0))+turn(_hex(1.1,.2),'-x').translate((-6.4,0,0)),[P(0,y0+j*14.75,zq) for j in sgn],both=True)
    # spring plank hung on four swing links
    seat=box(13.6,5.2,1.4,.2,at=(0,0,11.35))+box(5,4.2,2.0,.2,at=(0,0,10.0))+U([box(13.6,.5,.8,.1,at=(0,j*2.4,12.2)) for j in sgn]); seat=seat-cyl(2.7,9,'x',c=0,at=(0,0,7.5))-box(4.3,2.,3.,0,at=(0,-2.9,9.55)); tr('spring plank seat','cast',seat,[P(0,y0)],both=True)
    tr('cross shaft of swing links','forged',cyl(2.6,20.4,'x',c=.2),[P(0,y0,7.5)],both=True)
    pl=U([box(4.,46,.5,.06,at=(0,0,10.75)),box(.5,46,2.4,.06,at=(-1.8,0,10.)),box(.5,46,2.4,.06,at=(1.8,0,10.))]); tr('spring plank','paint_black',pl,[P(0,0,0)])
    tr('spring plank rivet','steel',rv(.75,5.02),[face(2.51,k*y,9.65,(1,0,0)) for k in sgn for y in(24.,26.2)])
    ln=ext(bar((0,0),(4.,-17.5),2.0,2.1),1.15,'x',[(0,0,1.78),(4.,-17.5,2.64)],c=.12); tr('swing link','forged',ln,[P(k*10.45,21,25) for k in sgn],both=True,tag='scaled')
    tr('swing link pin','turned',cyl(1.74,3.75,'x',c=.1,at=(.025,0,0))+cyl(2.5,.4,'x',at=(1.9,0,0)),[P(9.4,21,25),P(-9.4,21,25,rz=180)],both=True)
    tr('swing link pin cotter','steel',cotter(.2,5.),[P(k*9.45,21,25,rx=90) for k in sgn],both=True); tr('swing link collar','steel',tube(3.6,2.62,.45,'x'),[P(k*9.6,y0,7.5) for k in sgn],both=True)
    # king pin
    tr('centre pin','turned',rev([(0,11.35),(1.2,11.35),(1.5,11.7),(1.5,36.9+UP),(2.5,36.9+UP),(2.5,37.4+UP),(0,37.4+UP)])-box(5,.45,.95,0,at=(0,0,12.6))); tr('centre pin key','steel',box(4.6,.42,.85,.06),[P(0,0,12.6)])

def wheels():
    # rolled steel wheel, 36 in on the tread, flange 1 1/8 in; made in the axle's own frame (origin on the axle centre), both wheels
    pr=[(3.55,32.55),(4.9,32.55),(5.3,32.2),(5.6,31.2),(6.4,30.0),(8.5,28.9),(11.5,29.1),(13.6,30.2),(14.6,31.4),(14.9,32.0),(15.1,32.2),(17.4,32.2),(17.6,32.0),(17.75,28.6),(18.0,28.2),(18.75,27.85),(19.08,27.4),(19.0,26.95),(18.6,26.7),(15.2,26.7),(14.9,27.0),(14.6,27.6),(13.4,28.2),(11.3,27.7),(8.6,27.4),(6.6,27.6),(5.8,27.0),(5.4,26.0),(5.2,25.7),(3.55,25.7)]
    w=rev(pr,'y',72)                            # one forging, tread and flange turned on it; the bright tread is only a film .02 thick for the picture (finish.json)
    tread=rev([(17.585,32.02),(17.612,32.02),(17.762,28.6),(17.735,28.6)],'y',72)
    ax=[(0,-44.35),(3.05,-44.35),(3.1,-44.2),(3.1,-43.85),(2.95,-43.75),(2.75,-43.55),(2.75,-34.0),(2.95,-33.7),(3.05,-33.65),(3.05,-32.65),(3.55,-32.55),(3.55,-25.3),(3.3,-25.0),(3.25,-22),(2.85,-8)]; ax=ax+[(r,-y) for r,y in ax[::-1]]
    a=rev(ax,'y',36)-U([cyl(.35,1.2,'y',c=0,at=(0,k*44.2,0)) for k in sgn])
    let=[(text(c,1.5,.24,plane='top'),t) for c,t in zip('PRR 5-10 36 IN',np.linspace(150,30,14)) if c!=' ']
    ln=tube(30.9,30.5,.07,'y',c=0,n=72,at=(0,32.21,0))
    for i in range(1,5):
        n=f'wheels_tnd{i}'; r0=P(ry=(17,70,125,200)[i-1]); S.add('rolled steel tender wheel','cast',w,[r0,r0@RZ],node=n,cut=False,tag='scaled'); S.add('wheel tread','ground',tread,[r0,r0@RZ],node=n,cut=False,tag='printed'); S.add('tender axle','forged',a,r0,node=n,cut=False,tag='printed'); S.add('painted line round the wheel','white',ln,[r0,r0@RZ],node=n,cut=False)
        for q,t in let:
            for k in(1,-1): c=math.radians(t+(180 if k<0 else 0)); e=np.eye(4); rad=np.array((math.cos(c),0,math.sin(c))); e[:3,1]=rad; e[:3,2]=(0,k,0); e[:3,0]=np.cross(rad,(0,k,0)); e[:3,3]=rad*16.25+np.array((0,k*32.25,0)); S.add('raised mark on wheel rim','cast',q,r0@e,node=n,cut=False)
MX=np.diag([-1.,1,1,1]); TB=[P(TC[0]),P(TC[1])@MX]; TP=(19.1+DH,8.055,12.8+15.2*math.cos(math.radians(32)))            # the brake gear of the rear truck is the front one's mirror image: live levers toward the brake cylinder
def truckbrakes():
    q=lambda name,mat,s,at=None,sides=(0,1),**k: S.add(name,mat,s,[t@(P() if j==0 else MX)@P(DH)@a for t in TB for j in sides for a in(at if isinstance(at,list) else [P() if at is None else at])],**k)   # sides 0: the +x beam, 1: the -x beam
    W=(33.,18.); C0=PI+math.radians(14.5); arc=lambda r0,r1,d0,d1,n=10: [(W[0]+r0*math.cos(t),W[1]+r0*math.sin(t)) for t in np.linspace(C0+math.radians(d0),C0+math.radians(d1),n)]+[(W[0]+r1*math.cos(t),W[1]+r1*math.sin(t)) for t in np.linspace(C0+math.radians(d1),C0+math.radians(d0),n)]
    Y=[P(0,k*29.9,0) for k in sgn]
    shoe=ext(arc(18.03,19.385,-19,19),3.4,'y',c=.1)+ext(arc(19.2,20.2,-4,4,4),1.5,'y'); rad=lambda r0,r1,a,b,w: box(r1-r0,w,b-a,0).translate(((r0+r1)/2,0,(a+b)/2)).rotate((0,-math.degrees(C0),0)).translate((W[0],0,W[1])); shoe=shoe-rad(19.55,19.97,-9,9,.9); q('brake shoe','forged',shoe,Y,cut=False)
    pt=(W[0]+21.35*math.cos(C0-.1),W[1]+21.35*math.sin(C0-.1)); top=(12.0,25.9)
    head=U([ext(arc(19.4,21.6,5,12,4),2.6,'y',c=.1),ext(arc(19.4,21.6,-12,-5,4),2.6,'y',c=.1),ext(arc(20.3,22.4,-9,9,8),2.6,'y',c=.12)])-rad(19.5,20.,-9,9,.95)-cyl(.965,9,'y',c=0,at=(pt[0],0,pt[1])); q('brake head','cast',head,Y,cut=False)
    q('brake shoe key','steel',box(.34,.85,10.7,0).translate((19.75,0,-.15))+box(1.02,.85,.5,0).translate((20.09,0,-5.65)),[y@P(W[0],0,W[1],0,-math.degrees(C0)) for y in Y])
    hg=pipe([(pt[0],-1.9,pt[1]),(top[0],-1.9,top[1]),(top[0],1.9,top[1]),(pt[0],1.9,pt[1])],.85,.6,10)+cyl(1.9,.9,'y',at=(pt[0],-1.9,pt[1]))+cyl(1.9,.9,'y',at=(pt[0],1.9,pt[1])); q('brake hanger','forged',hg-cyl(.95,9,'y',c=0,at=(pt[0],0,pt[1])),Y,cut=False)
    S_=[P(pt[0],k*29.9,pt[1]) for k in sgn]; q('brake hanger pin','turned',cyl(.92,5.6,'y')+cyl(1.5,.3,'y',at=(0,2.7,0)),S_); q('hanger pin cotter','steel',cotter(.14,1.4),[t@P(0,-2.55,0,rz=90) for t in S_])
    q('brake hanger bracket','cast',(U([box(3.0,2.86,.8,.12,at=(-.75,0,2.45)),box(1.5,2.4,2.4,.1,at=(.25,0,1.2)),cyl(2.1,2.4,'y',at=(0,0,0))])-cyl(.95,9,'y',c=0,at=(0,0,.03))-box(.95,9,3.,0,at=(0,0,1.53))),[P(top[0],k*29.9,top[1]) for k in sgn]); S.bolts('hanger bracket bolt',.75,[t@s@P(top[0]+DH-1.55,k*29.9+j*.85,30.05) for t in TB for s in(P(),MX) for k in sgn for j in sgn],2.1)
    # trussed beam
    u0=12.35; zb=12.8; bm=ext([(-1.0,-1.5),(.2,-1.5),(.2,-.9),(-.45,-.9),(-.45,.9),(.2,.9),(.2,1.5),(-1.0,1.5)],54.6,'y').translate((u0,0,zb))+U([box(1.5,2.6,1.7,.12,at=(u0-.3,k*27.2,zb)) for k in sgn])-U([cyl(.97,6,'x',c=0,at=(u0,k*27.,zb)) for k in sgn]+[cyl(1.8,3.4,'y',c=0,at=(pt[0],k*28.8,pt[1])) for k in sgn]); q('brake beam','paint_black',bm)
    q('brake beam truss rod','steel',pipe([(u0-2.15,-27.,zb),(u0+1.2,-27.,zb),(23.2,-.9,zb),(23.2,.9,zb),(u0+1.2,27.,zb),(u0-2.15,27.,zb)],.95,.8,10)); q('truss rod nut','steel',nut(.95),[face(u0-1.07,k*27.,zb,(-1,0,0)) for k in sgn])
    LV=P(17.2,0,zb,rx=-32); tilt=lambda s: s.rotate((-32,0,0)).translate((0,0,zb))
    st=U([box(9.6,2.4,2.2,.2,at=(17.8,0,zb)),box(1.15,3.6,3.2,.15,at=(13.13,0,zb)),box(.9,3.4,1.74,.05,at=(12.4,0,zb)),cyl(2.6,2.6,'z',c=.15,at=(22.6,0,zb)),tilt(ext(outline([(14.6,-1.4),(19.6,-1.4),(18.8,1.4),(15.4,1.4)],.4),3.4,'z'))]); q('brake beam strut','cast',st-tilt(box(3.9,1.05,14,0,at=(17.2,0,0)))-tilt(cyl(1.05,9,'y',c=0,at=(17.2,0,0)))-cyl(1.2,9,'y',c=0,at=(23.2,0,zb)))
    lev=ext(bar((0,0),(1.9,15.2),1.55,1.25),.95,'y')+ext(bar((0,0),(-.6,-6.7),1.55,1.2),.95,'y')-U([cyl(d_,4,'y',c=0,at=(x,0,z)) for x,z,d_ in((0,0,1.05),(1.9,15.2,1.05),(-.6,-6.7,1.03),(1.65,12.6,1.05))]); q('truck brake lever','forged',lev,LV)
    q('lever fulcrum pin','turned',cyl(1.0,3.7,'y')+cyl(1.6,.3,'y',at=(0,1.85,0)),LV); q('fulcrum pin cotter','steel',cotter(.15,1.5),LV@P(0,-1.7,0,rz=90))
    zz=lambda x,z: (LV@np.array((x,0,z,1.)))[:3]; bt=zz(-.6,-6.7); tp=(TP[0]-DH,TP[1],TP[2])
    # bottom rod under the truck, with its two jaws
    q('bottom connecting rod','forged',cyl(1.5,2*(bt[0]+DH)-10.8,'x',at=(-DH,bt[1],bt[2])),sides=(0,)); J=P(*bt,rx=-32); q('bottom rod jaw','forged',jaw(),J); pinned(q,J)
    # dead lever guide: two bars with holes, on the transom; pin through lever and guide
    gd=ext(outline([(12.27-DH,-1.1),(22.5,-1.1,1),(22.5,1.1,1),(12.27-DH,1.1)]),.5,'y',holes=[(x,0,.95) for x in lin(15.02,21.82,6)])
    for j in sgn: q('dead lever guide','steel',gd,P(0,tp[1]+j*1.55,tp[2]),sides=(0,))
    q('guide foot','cast',box(1.6,3.8,2.6,.15,at=(11.45-DH,tp[1],tp[2])),sides=(0,)); q('dead lever pin','turned',cyl(.92,4.6,'y')+cyl(1.5,.3,'y',at=(0,1.97,0)),P(*tp),sides=(0,)); q('dead lever pin cotter','steel',cotter(.14,1.4),P(tp[0],tp[1]-2.05,tp[2],rz=90),sides=(0,))
    q('safety strap under brake beam','steel',pipe([(9.6-DH,0,8.95),(13.5,0,8.3),(20,0,9.3)],.9,2,8)+box(1.8,2.2,.5,.08,at=(9.8-DH,0,9.18)),[P(0,k*14,0) for k in sgn])
def jaw(l=4.5,gap=1.05,pin=1.02,w=2.6): "forked rod end: eye at the origin, rod running to -x"; return (ext(bar((0,0),(-l+1,0),1.2,1.15),w,'y')+cyl(1.9,2.2,'x',at=(-l+.2,0,0)))-box(l-.1,gap,4,0,at=(.6-(l-4.5)/2,0,0))-cyl(pin,6,'y',c=0)
def pinned(q,at,l=3.5,d=.98,**k): "pin, head, cotter along y"; at=at if isinstance(at,list) else [at]; q('jaw pin','turned',cyl(d,l,'y')+cyl(1.55*d,.3,'y',at=(0,l/2+.05,0)),at,**k); q('jaw pin cotter','steel',cotter(.14,1.4),[t@P(0,-l/2+.15,0,rz=90) for t in at],**k)
def flg(y0,z0,y1,z1,w,t): "sloping strip, w along x"; return ext([(y0,z0),(y1,z1),(y1,z1+t),(y0,z0+t)],w,'x')
CR=[(TC[0],8.2,1),(TC[1],8.2,1),(XB,8.2,0),(-533.,0,2)]        # cross members: x, half spread of the diaphragms, 1 body bolster, 0 centre cross-bearer, 2 single
def underframe():
    LC=lambda x0,x1: P((x0+x1)/2,0,0); x0,x1=-662.,-311.5; c10=chan(2.89,10,.53,.44)
    HBX=TC[0]+52.5          # hand brake shaft
    dk=[XR+.05,-612,-570,-524,-471,-433,-398,-362,XF]; ports=U([box(18.5,19,4,0,at=(-494.25,0,DZ))]+[cyl(15.,4,c=0,at=(x,k*47,DZ)) for x in(-356.5,-374.5) for k in sgn]+[cyl(.95,4,c=0,at=(x,36.1,DZ)) for x in(-345.8,-342.8)]+[cyl(2.,4,c=0,at=(HBX,36.5,DZ))]); wel=U([box(41,7.2,3,.0,at=(c+k*H,j*29.6,DZ-.25)) for c in TC for k in sgn for j in sgn])
    S.add('centre sill, 10 in channel','paint_black',ext(mv(c10,10,ZB),x1-x0,'x')-U([cyl(1.3,8,'y',c=0,at=(x-(x0+x1)/2,11,35.6)) for x in(-345.8,-342.8)]),LC(x0,x1),both=True,tag='printed'); side=ext(mv(c10,-YS,ZB),XF-XR,'x'); mid=(XR+XF)/2; S.add('side sill, 10 in channel','paint_black',side-U([cyl(.86,3,c=0,at=(-533.+k*8-mid,-55.8,ZB)) for k in sgn]),LC(XR,XF),cut=False,tag='printed')
    lh=U([cyl(.86,3,c=0,at=(x+k*8-mid,55.8,ZB)) for x in(-533.,) for k in sgn]+[cyl(.72,3,'y',c=0,at=(TC[0]+37.5-mid,58.,32.5))]); S.add('side sill, 10 in channel','paint_black',side.mirror((0,1,0))-lh,LC(XR,XF),cut=False,tag='printed')  # the left sill is drilled for the frog hooks and the chain eye bolt
    for i,(a,b) in enumerate(zip(dk,dk[1:])):
        pl=box(b-a-.06,2*YS,.49,.02,at=((a+b)/2,0,DZ-.25))-wel-ports; S.add('deck plate','paint_black',pl)
    S.add('deck rivet','paint_black',rvc(.75,.95),[P(x,k*y,DZ) for x in lin(XR+3,XF-3,72) for y in(12.1,55.9) for k in sgn])
    # ribbed diaphragms, plate below, filling casting between the sills
    prof=outline([(10.6,ZS),(10.6,27.5),(13.0,27.5),(19.5,32.5),(57.4,32.5),(57.4,ZS)]); hole=ext(outline([(12.6,29.2),(18.8,31.8),(18.8,35.2),(12.6,35.2)],1.4),9,'x'); hr=ext(outline([(11.9,28.6),(19.5,31.4),(19.5,35.9),(11.9,35.9)],1.8),1.1,'x')^ext(prof,3,'x')
    fl=U([flg(10.6,27.5,13,27.5,3,.5),flg(13,27.5,19.5,32.5,3,.6),flg(19.5,32.5,57.4,32.5,3,.5)]).translate((-1.4,0,0))+flg(10.6,ZS-.5,57.4,ZS-.5,3,.5).translate((1.4,0,0)); ribs=[box(2.4,.5,4.6,.05,at=(1.3,y,35.)) for y in(24,30,36,42,48,52)]+[box(3,.6,9.8,.05,at=(1.4,10.9,32.5)),box(3,.6,4.9,.05,at=(1.4,57.1,35.))]
    dia=U([ext(prof,.5,'x'),hr,fl]+ribs)-hole-U([box(12,3.1,h,0,at=(0,y,z)) for y in(11.4,56.6) for z,h in((27.8,1.4),(37.4,.9))])
    # the body bolsters' diaphragms turn top flange and ribs to each other, for the tank's wash-out well hangs 1/2 in ahead of the front one; a notch lets the well's flange past
    inner=U([flg(10.6,27.5,13,27.5,3,.5),flg(13,27.5,19.5,32.5,3,.6),flg(19.5,32.5,57.4,32.5,3,.5)]).translate((-1.4,0,0))+flg(10.6,ZS-.5,57.4,ZS-.5,3,.5).translate((-1.4,0,0))
    dib=U([ext(prof,.5,'x'),hr,inner]+[box(2.4,.5,4.6,.05,at=(-1.3,y,35.)) for y in(24,32,36,40,48,52)]+[box(3,.6,9.8,.05,at=(1.4,10.9,32.5)),box(3,.6,4.9,.05,at=(1.4,57.1,35.))])-hole-U([box(12,3.1,h,0,at=(0,y,z)) for y in(11.4,56.6) for z,h in((27.8,1.4),(37.4,.9))])-box(1.2,8.8,2.,0,at=(0,47,37.7))
    for c,o,kind in CR:
        ks=sgn if o else (1,); nm='body bolster' if kind==1 else 'cross-bearer'
        S.add(nm+' diaphragm','cast',dib if kind==1 else dia,[P(c+k*o)@(P() if k>0 else MX) for k in ks],both=True)
        S.add('diaphragm rivet','steel',rv(.75,1.15),[face(c+k*(o+2.1),y,z,(0,n,0)) for k in ks for y,n,zs in((10.0,-1,(29.05,32.5,35.95)),(58.,1,(33.6,35.95))) for z in zs],both=True)
        if kind==2: continue
        cv=U([flg(-13.2,27.0,13.2,27.0,18,.48)]+[a for y in(1,) for a in(flg(13.0,27.0,19.6,32.02,18,.42),flg(19.4,32.0,57,32.0,18,.48),flg(-19.6,32.02,-13.0,27.0,18,.42),flg(-57,32.0,-19.4,32.0,18,.48))]); S.add(nm+' cover plate','paint_black',cv,P(c))
        S.add('cover plate rivet','steel',rv(.75,1.0),[face(c+k*(o-1.4),y,32.0,(0,0,-1)) for k in sgn for y in lin(22,54,9) if(abs(y-25)>2.5 or not kind) and not(abs(c-XB)<4 and abs(y-42)<.5)],both=True); S.add('cover plate rivet','steel',rv(.75,.98),[face(c+u,12.08,27.0,(0,0,-1)) for u in((-6.5,-4.,-1.5,1.5,4.,6.5) if kind else (-6.5,0.))],both=True)     # assumed: at the cross-bearer two rivets a side, clear of the bolts of the scoop shaft's supports and the rods of its balance springs
        blk=box(15.2,19.9,9.95,.2,at=(0,0,ZB+5))-U([box(6.2,8.4,8.6,.3,at=(k*3.7,j*4.9,ZB+4.2)) for k in sgn for j in sgn])-cyl(3.2,30,c=0,at=(0,0,30))-(cyl(5.3,4,c=0,at=(0,0,38.87)) if kind==1 else M()); S.add(nm+' filling casting','cast',blk,P(c),tag='scaled'); S.add('filling casting rivet','steel',rv(.875,1.45),[face(c+u,10.55,z,(0,1,0)) for u in(-5.4,-1.9,1.9,5.4) for z in(30.5,34.6)],both=True)
        if kind==1:          # hollow ring under the bolster cover, as section A-A of fig. 1763 shows it
            zc=25.99+RB-UP; cp=rev([(1.65,26.98),(1.65,26.1),(2.75,25.9),(2.75,zc),(5.85,zc),(5.95,zc+.11),(5.95,24.75),(6.2,25.3),(6.7,26.15),(8.6,26.2),(8.7,26.3),(8.7,26.98)],n=72); core=rev([(3.4,zc+.75),(5.2,zc+.75),(5.4,27.2),(3.4,27.2)],n=60)-U([box(20,.7,9,0,at=(0,0,26)).rotate((0,0,q)) for q in(0,60,120)])
            S.add('body centre plate','cast',cp-core,P(c),tag='scaled'); S.add('body centre plate rivet','steel',rv(.75,1.28),[P(c+7.6*math.cos(q),7.6*math.sin(q),27.48) for q in np.radians((45,62,118,135,225,242,298,315))])
            zs=30.77-UP; S.add('body side bearing','cast',U([box(11,3.6,.75,.12,at=(0,25,31.6)),box(10.4,3.4,.8,.12,at=(0,25,zs+.4))]+[box(9.4,.8,31.4-zs,.05,at=(0,25+k*.95,(31.5+zs)/2)) for k in sgn]+[box(.8,3.,31.4-zs,.05,at=(u,25,(31.5+zs)/2)) for u in(-4.2,0,4.2)]+[cyl(1.6,31.4-zs,at=(k*3.0,25,(31.5+zs)/2)) for k in sgn])-U([cyl(.76,2,c=0,at=(k*3.,25,31.7)) for k in sgn]),P(c),both=True,tag='scaled'); S.add('side bearing bolt','steel',shank(.75,1.7)+head(.75),[P(c+k*3.0,25,32.5) for k in sgn],both=True)
    # end channels, diagonal braces, gussets, corner angles
    for x,f in((XF,1),(XR,-1)):
        S.add('end channel','paint_black',ext(mv(c10,0,ZB,-f),46.6,'y').translate((x,33.95,0))-(U([box(12,8.6,20,0,at=(x,14.,33)),box(12,3.6,4.2,0,at=(x,45.4,34.4))]) if f>0 else box(12,21.6,20,0,at=(x,32.8,33))+box(12,3.,20,0,at=(x,11.45,33)))-box(12,4,20,0,at=(x,57.08,33))-U([cyl(2.62,9,'x',c=0,at=(x,14,33)),cyl(1.6,9,'x',c=0,at=(x,17,30.6)),cyl(4.6,9,'x',c=0,at=(x,38,34))]),both=True)
        cb=TC[0] if f>0 else TC[1]; p,q_=np.array((cb+f*14.6,17.5)),np.array((x-f*3.2,53.0)); d=(q_-p)/np.linalg.norm(q_-p); n=np.array((-d[1],d[0])); S.add('diagonal brace','paint_black',ext([tuple(v) for v in(p+3*n,p-3*n,q_-3*n,q_+3*n)],.48,'z').translate((0,0,ZS-.26)),both=True)
        gs=outline([(x-f*3,56.9),(x-f*17,56.9),(x-f*17,53),(x-f*7,42),(x-f*3,42)],.6); S.add('corner gusset','paint_black',ext(gs,.48,'z').translate((0,0,ZS-.75)),both=True); S.add('gusset rivet','steel',rv(.75,1.0),[P(x-f*a,b,ZS-.01) for a,b in((4.5,44),(4.5,48),(4.5,52),(8,54.5),(12,54.5),(15.5,54.5),(8.6,50),(10.5,47.4),(12.4,51))],both=True)
        S.add('corner angle','paint_black',ext(mv(ang(3.5,3.5,.5),x-f*.55,57.45,-f,-1),9.0,'z').translate((0,0,ZB+5)),both=True); S.add('corner angle rivet','steel',rv(.75,1.05),[face(x-f*2.6,58,ZB+z,(0,1,0)) for z in(2.1,5,7.9)]+[face(x,54.55,ZB+z,(f,0,0)) for z in(2.1,5,7.9)],both=True)
    # straps under the side sill, as the photograph shows, 40 3/4 in each side of the truck centres: they catch a derailed truck
    XSS=[TC[0]-40.75,TC[0]+40.75,TC[1]+40.75,TC[1]-39.875]          # the last one is printed 3 ft 3 7/8 (fig. 1763)
    st=ext(outline([(-1.6,24.6,1.4),(1.6,24.6,1.4),(1.6,36.6,.3),(-1.6,36.6,.3)]),.75,'y',holes=[(0,z,.8) for z in(26,30,33.2)]); S.add('side sill stop strap','paint_black',st,[P(x,58.4) for x in XSS],both=True,cut=False,tag='printed'); S.add('stop strap rivet','steel',rv(.75,1.35),[face(x,58.78,z,(0,1,0)) for x in XSS for z in(30,33.2)],both=True,cut=False)
def checker(lx,ly,t=.3,p=1.05):
    "rolled tread plate with raised lozenges, top of the plate at z=0"
    a=[]; 
    for i in range(int(lx/p)):
        for j in range(int(ly/p)): x,y=(i+.5-int(lx/p)/2)*p,(j+.5-int(ly/p)/2)*p; u,v=(.38,.13) if (i+j)%2 else (.13,.38); a.append([(x-u,y),(x,y-v),(x+u,y),(x,y+v)])
    return box(lx,ly,t,.03,at=(0,0,-t/2))+M.extrude(CS(a),.2).translate((0,0,-.1))
PRV=[k*y for k in sgn for y in(2.7,8.2,17.6,21.3,28.6,32.6,36.6,42.3)]          # rivets of the platforms, clear of the braces; the tread is smooth round them
def ends():
    for x0,x1,top,f,pk in((-325.,-311.,L.TENDER_PLATFORM-UP,1,[(46.6,53.6),(34.2,45.2),(28.2,33.0)]),(-650.,-662.,50.,-1,[(39.3,48.4),(28.2,37.6)])):
        xc=(x0+x1)/2; lx=abs(x1-x0); n='front' if f>0 else 'rear'; S.add(n+' end sill face plate','paint_black',box(.5,87.3,top-38.3,.04,at=(x1-f*.25,0,(top+37.8)/2))+(box(.5,27.6,3.6,.04,at=(x1-f*.25,0,36.75)) if f>0 else M())-(cyl(1.4,4,'x',c=0,at=(x1,24.,40.6))+cyl(1.4,4,'x',c=0,at=(x1,-24.,40.6)) if f>0 else M()),tag='printed')
        S.add(n+' end sill bottom plate','paint_black',box(lx-.5,87.3,.48,.04,at=(xc-f*.25,0,37.76))-(U([cyl(3.,3,c=0,at=(L.DRAWBAR_PIN['tender'][0]-L.TENDER_DX,0,38))]+[cyl(2.,3,c=0,at=(L.SAFETY_PIN_TENDER[0]-L.TENDER_DX,k*L.SAFETY_PIN_TENDER[1],38)) for k in sgn]+[M(),cyl(1.95,3,c=0,at=(-320.2,41.8,38))]) if f>0 else M())); S.add(n+' platform tread plate','paint_black',checker(lx+.2-(.55 if f<0 else 0),103.6,.25).translate((0 if f>0 else -.275,0,0))-U([cyl(1.8,.4,c=0,at=(x1-f*2.4-xc,y,.21)) for y in PRV])-(cyl(1.7,3,c=0,at=(-320.2-xc,41.8,0))+cyl(2.95,3,c=0,at=(L.DRAWBAR_PIN['tender'][0]-L.TENDER_DX-xc,0,0)) if f>0 else M()),P(xc,0,top),tag='scaled')
        for z,sv in((38.02,1),(top-.27,-1)): S.add('end sill angle','paint_black',ext(mv(ang(3.5,3.5,.5),x1-f*.52,z,-f,sv),87,'y')-(box(9,34.6,9,0,at=(x1,0,z)) if f>0 and sv>0 else M())); S.add('end sill rivet','steel',rv(.75,1.05),[face(x1,math.copysign(42. if abs(y)>40 else 14. if f<0 and abs(abs(y)-12)<.2 else abs(y),y),z+sv*2.2,(f,0,0)) for y in lin(-41,41,18) if not(abs(y)<10.5 and f<0) and not(abs(y)<(18.2 if f>0 else 9.5) and sv>0) and not(f>0 and abs(abs(y)-26)<1.6)],cut=False)
        S.add('platform rivet','steel',rvc(.6,.8),[P(x1-f*2.4,y,top) for y in PRV]); S.add('end sill brace','cast',ext([(x1-f*.6,top-.9),(x1-f*4.1,top-.9),(x0+f*.9,41.8),(x0+f*.9,38.1),(x1-f*4.1,38.1),(x1-f*4.1,41.6),(x1-f*.6,41.6)][::1 if f<0 else -1],.6,'y'),[P(0,y) for y in(-40,-25,*((-14.4,14.4) if f>0 else (-12,12)),25,40)])
        # step posts: one hollow casting each side, open outward, with a tread in every opening
        pc=box(lx,8.25,top-26.42,.3,at=(xc,47.9,(top+25.88)/2))-U([box(lx-1.7,14,b-a,.0,at=(xc,51.6,(a+b)/2)) for a,b in pk]); pc=pc-box(lx-3,6,1.2,0,at=(xc,47.9,26.2)); S.add(n+' step post','cast',pc-box(4.6,2.5,3.4,0,at=(-323.4,44.7,34.9)) if f>0 else pc,cut=False,tag='scaled'); S.add(n+' step post','cast',pc,np.diag([1.,-1,1,1]),cut=False,tag='scaled')
        for a,b in pk: S.add('step tread','paint_black',checker(lx-1.9,7.0,.3),P(xc,48.2,a+.3),both=True,cut=False); S.add('step post bolt','steel',head(.875)+shank(.875,1.5),[face(xc+j*3.2,44.62,(a+b)/2+(.6 if b-a>6 else .8),(0,1,0)) for j in sgn],both=True,cut=False)
        # its tread 12 in along the engine and 8.6 deep: the order of 13 March 1911 asks at least 8 by 12
        # hanging step below, thrown back or out as the print and the photograph show
        sh=.62; arc=[(52.6-6.1*math.sin(t),18.9+4.6*math.cos(t)) for t in np.linspace(.12,PI*.93,12)]
        strap=ext([(43.9,13.9),(54.3,13.9),(54.3,14.5)]+arc[::-1]+[(52,26.12),(43.9,26.12)],.65,'x'); leg=U([strap.translate((k*6.42,0,0)) for k in sgn]+[box(12.84,.6,12.2,.05,at=(0,44.2,20.02)),box(12.84,10.3,.6,.05,at=(0,49.1,14.2)),box(12.84,.45,1.6,.05,at=(0,44.8,15.2))]); leg=leg.transform([[1,0,sh,-26.2*sh],[0,1,0,0],[0,0,1,0]]).translate((xc,0,0)); S.add(n+' hanging step','cast',leg,both=True,cut=False,tag='scaled')
        S.add('hanging step tread','paint_black',checker(12.02,8.6,.23),P(xc+sh*(14.6-26.2),49.6,14.752),both=True,cut=False); S.add('hanging step bolt','steel',head(.75)+shank(.75,1.4),[face(xc+j*3.4+sh*-3,44.5,23.3,(0,1,0)) for j in sgn],both=True,cut=False)
        S.add('poling pocket','cast',U([ext(outline([(52.2,28.2),(57.9,28.2),(57.9,37.0),(52.2,37.0)],.8),.8,'x',c=.1).translate((x0+f*.9,0,0)),turn(rev([(1.2,0),(2.3,0),(2.6,1.7),(1.9,2.0),(1.3,.5),(0,.4),(0,0)]),'x' if f>0 else '-x').translate((x0+f*1.2,55.,32.6))]),both=True); S.add('poling pocket bolt','steel',head(.625)+shank(.625,1.9),[face(x0+f*1.3,y,z,(f,0,0)) for y in(53.1,57.) for z in(29.1,36.1)],both=True)
def draft():
    S.dx=-9.
    # rear coupler, M.C.B. contour after Janney; v = distance behind the horn, x = xh - v
    xh=-658.; z=35.; zc=lambda pol,h,z0=0: ext([(-v,y) for v,y in pol][::-1],h,'z').translate((xh,0,z+z0))
    body=outline([(-1.2,-2.6),(-.3,-5.8,.6),(1.4,-6.3,.6),(6.5,-7.7,1),(9.6,-7.3,.8),(9.1,-5.6,.8),(5.2,-3.9,1),(3.9,-2.0,1),(3.6,1.3,.8),(3.9,3.0,.4),(7.4,3.6,1.),(7.9,6.2,1.5),(5.6,7.6,1.5),(1.5,6.2,1),(-.3,5.8,.6),(-1.2,2.6)])
    b=zc(body,11.0)-zc(outline([(2.6,.6),(9.5,.6),(9.5,9),(3.6,9),(2.6,6.4)],.5),7.6)-zc(outline([(1.1,-2.6),(5,-2.6),(5,5.0),(1.1,5.0)],.5),8.6); b=U([b,box(17.,6.8,4.9,.25,at=(xh+7.6,0,z)),box(5.,5.4,3.86,.2,at=(xh+17.4,0,34.48)),box(1.4,8.2,9.2,.25,at=(xh+.4,0,z))]); pv=(5.2,5.3)
    b=b-cyl(1.70,20,c=0,at=(xh-pv[0],pv[1],z))-box(13,5.0,3.2,.1,at=(xh+9.5,0,z))-cyl(1.3,20,c=0,at=(xh-2.4,1.6,z+6)); S.add('coupler body','cast',b,cut=False,tag='assumed')
    kn=outline([(3.0,3.4,.6),(6.6,3.0,.8),(6.9,.9,.8),(6.7,-.9,.6),(8.4,-1.5,.8),(9.8,-.3,1.),(9.9,2.2,2),(8.7,5.6,2.5),(5.6,7.5,2.2),(3.1,6.4,1.2)]); S.add('coupler knuckle','cast',(zc(kn,7.5)+zc(outline([(6.7,-.9),(8.4,-1.4,.8),(9.8,-.3,1.),(9.9,2.2,2),(8.7,4.4,2),(7,2.8)],.6),9.6))-cyl(1.70,20,c=0,at=(xh-pv[0],pv[1],z))-zc([(6.5,-2.2),(12,-2.2),(12,1.6),(6.5,1.6)],1.5),P(0,0,-.03),cut=False); S.add('knuckle pin','turned',cyl(1.65,13.2,at=(0,0,-.3))+rev([(0,6.0),(1.5,6.0),(1.55,6.5),(1.1,7.0),(0,7.0)]),P(xh-pv[0],pv[1],z)); S.add('knuckle pin cotter','steel',cotter(.25,2.4),P(xh-pv[0],pv[1],z-6.3))
    S.add('knuckle lock','cast',box(2.4,2.8,7.4,.25)+cyl(1.15,5,at=(0,0,5)),P(xh-2.4,1.6,z-.2)); S.add('lock lifter eye','forged',tube(1.7,1.0,.36,'x')+box(.5,.9,1.6,.08,at=(0,0,-1.3)),P(xh-2.4,1.6,z+9.38))
    S.add('coupler wear block','turned',box(3.2,6.4,1.36,.05),P(-653.6,0,31.85)); S.add('coupler carry iron','cast',box(3,17.5,1.1,.15,at=(-653.6,0,30.6))+box(3,1.2,1.4,.1,at=(-653.6,4.2,31.6))+box(3,1.2,1.4,.1,at=(-653.6,-4.2,31.6)))
    sp=U([box(3.4,20,6.2,.4,at=(-654.7,0,43.2+UP)),box(3.4,3.2,9.8+UP,.3,at=(-654.7,8.4,36.1+UP/2)),box(3.4,3.2,9.8+UP,.3,at=(-654.7,-8.4,36.1+UP/2)),box(2.2,12.6,4.4,.5,at=(-656.6,0,42.6+UP))])-U([box(6,2.1,2.3,.1,at=(-654.7,k*7.9,33.3)) for k in sgn]); S.add('striking plate','cast',sp,cut=False,tag='scaled'); S.bolts('striking plate bolt',.875,[face(-656.4,y,zz,(-1,0,0)) for y,zz in((-8.6,45+UP),(8.6,45+UP),(0,46.+UP))],3.92,cut=False); S.bolts('striking plate bolt',.875,[face(-656.4,y,42.2,(-1,0,0)) for y in(-8.6,8.6)],4.43,cut=False); S.bolts('carry iron bolt',1.,[face(-653.6,k*7.8,30.05,(0,0,-1)) for k in sgn],2.0,cut=False)
    # yoke, followers and draft springs between the centre sills
    x0,x1=-641.5,-611.; S.add('coupler yoke','forged',ext(outline([(x0,31.5),(x1,31.5,1.6),(x1,37.45,1.6),(x0,37.45),(x0,36.45),(x1-1.3,36.45,.5),(x1-1.3,32.5,.5),(x0,32.5)]),5,'y',c=.1)); S.add('yoke rivet','steel',rv(1.1,5.95),[P(-640.2,k*1.4,37.45) for k in sgn])
    fo=box(1.5,17.5,3.9,.1); fx=(-634.6,-624.2,-613.9); S.add('draft gear follower','cast',fo,[P(a,0,34.48) for a in fx])
    for a in(-633.8,-623.4): S.add('draft spring','forged',coil(3.6,.95,6,8.66,14,'x'),[P(a-.066,k*4.9,34.48) for k in sgn]); S.add('draft spring, inner','forged',coil(1.75,.45,9,8.66,12,'x'),[P(a-.066,k*4.9,34.48) for k in sgn])
    S.add('draft lug','cast',box(31,1.4,8.2,.2,at=(-624.2,9.25,35.5))-box(24.0,1.2,4.6,.0,at=(-624.2,8.2,34.48)),both=True); S.add('draft lug rivet','steel',rv(.875,2.0),[face(-624.2+u,10.55,zz,(0,1,0)) for u in lin(-13.4,13.4,6) for zz in(32.45,38.55)],both=True); S.add('draft gear tie plate','paint_black',box(5,26.,.6,.08),[P(a,0,27.2+UP) for a in(-633,-615.5)]); S.bolts('tie plate bolt',.75,[face(a,k*12.2,26.9+UP,(0,0,-1)) for a in(-633,-615.5) for k in sgn],1.1)
    # uncoupling gear
    zu=51.72+UP; S.add('uncoupling rod','steel',pipe([(-655.2,-49.,38.5+UP),(-656.4,-49.,40.+UP),(-654.6,-49,zu),(-654.6,49,zu),(-656.4,49,40.+UP),(-655.2,49.,38.5+UP)],1.1,2.2,10),cut=False,tag='printed'); br=box(4.6,4,.7,.1,at=(1.6,0,-1.25))+cyl(2.2,2.,'y')+box(1.2,2,1.4,.1,at=(.2,0,-.9))-cyl(1.15,9,'y',c=0); S.add('uncoupling rod bearing','cast',br,[P(-654.6,y,zu) for y in(-45,-3,3+0,45)],cut=False); S.add('bearing bolt','steel',head(.625)+shank(.625,1.6),[P(-652.2,y+j*1.2,zu-.9) for y in(-45,-3,3,45) for j in sgn],cut=False)
    S.add('uncoupling arm','forged',ext(bar((0,0),(-5.4,1.0),1.1,.75),.7,'y',[(-5.4,1.0,.8)])-U([box(2.4,.4,3,0,at=(-5.6,k*.38,1.)) for k in sgn])+cyl(1.9,1.6,'y')-cyl(1.12,3,'y',c=0),P(-654.6,0,zu),cut=False); S.add('uncoupling chain link','steel',chainlink(1.5,.26),links((-660.,0.,zu+1.0),.4,(xh-2.4,1.6,z+9.38),.5,1.5,.26,.3,(0,1,0),(1,0,0)),cut=False)
    S.dz=UP
    S.add('end handhold','steel',pipe([(-653,28.,42.5),(-656.,28.,42.5),(-656.,28.,40.2),(-656.,45,40.2),(-656.,45,42.5),(-653,45,42.5)],.8,1.,8)+U([cyl(1.7,.4,'x',at=(-653.2,y,42.5)) for y in(28,45)]),both=True,cut=False)
    S.dz=0.
    S.dx=0.
def fx(p,d,up=(0,0,1)): "place with local x along d"; d=np.array(d,float); d/=np.linalg.norm(d); u=np.array(up,float); u=u if abs(d@u)<.98 else np.array((1.,0,0)); y=np.cross(u,d); y/=np.linalg.norm(y); T=np.eye(4); T[:3,0]=d; T[:3,1]=y; T[:3,2]=np.cross(d,y); T[:3,3]=p; return T
def sleeve(od,l): return tube(od*1.32+.12,od+.02,l,'x',c=.08)
def hexx(af,l,bore=0): h=turn(_hex(af,l),'x').translate((-l/2,0,0)); return h-cyl(bore,9,'x',c=0) if bore else h
def band(od,at,name='hose clamp'): "hose band with its ears and screw"; S.add(name,'steel',tube(od+.2,od-.02,.8,'x',c=.03)+U([box(.8,.16,.7,.02,at=(0,k*.2,od/2+.35)) for k in sgn]),at); S.add(name+' screw','steel',U([cyl(.28,1.1,'y',at=(0,0,od/2+.42)),turn(_hex(.55,.25),'y').translate((0,.45,od/2+.42))]),at)
def hose(name,pts,od,r,mat='rubber'):
    e=lambda p,q: tuple(np.array(p,float)+(np.array(p,float)-np.array(q,float))*.05); S.add(name,mat,pipe(pts,od,r,18)-pipe([e(pts[0],pts[1])]+list(pts[1:-1])+[e(pts[-1],pts[-2])],.68*od,r,14)); a,b,c,d=(np.array(q,float) for q in(pts[0],pts[1],pts[-2],pts[-1])); u=(b-a)/np.linalg.norm(b-a); v=(c-d)/np.linalg.norm(c-d); band(od,[fx(a+u*.8,u),fx(d+v*.8,v)]+([fx(a+u*1.75,u),fx(d+v*1.75,v)] if od>2.2 else []))
def drawgear():
    """drawbar, its rear pin and pocket, safety bars, and the buffer: a block on the tender, a sprung head on the ENGINE (Engineering, 4 August 1916, p. 98, fig. 2).  All x here are layout's own, not moved by TENDER_DX.
    Printed (Locomotive Dictionary 1916, p. 680, figs 1853 and 1854, p. 667, figs 1790 and 1791): bar 5 1/2 x 2, eyes 6 9/16 x 2 3/4, holes 3 1/4 x 2 13/16, 36 3/4 over their outer ends; pin 2 3/4 with a 4 1/8 x 1 head; safety bar 38 1/2 long, 1 5/8 round;
    block 28 x 11 3/4 x 4, radius 54, six bolts.  Scaled: heights of block and head (K4s figure), width of head and housing (fig. 1852).  Assumed: springs, thicknesses of head and housing, length of the rear pin, shape of pocket and safety brackets.
    Slack: pins 34 in apart when it pulls, 33 when it is pushed home; over that inch the springs rise from 8,450 to 17,850 lb (73,000 lb/sq in in the wire)"""
    ex,_,z0=L.DRAWBAR_PIN['engine']; tx=L.DRAWBAR_PIN['tender'][0]; sx,sy=L.SAFETY_PIN_TENDER; xb=L.X_BUFFER; F=-308.5; E=-294.25; stad=lambda r,k,h,at: M.batch_hull([cyl(2*r,h,c=.1,at=(at[0]+j*k,at[1],at[2])) for j in sgn])
    hc=16.75; bar=box(2*hc,5.5,2.,.15,at=(0,0,-.375))+U([stad(3.28,.595,2.75,(k*hc,0,0)) for k in sgn]); bar=bar-U([M.batch_hull([cyl(2.86,9,c=0,n=96,at=(k*hc+j*.219,0,0)) for j in sgn]) for k in sgn]); S.add('drawbar','forged',bar,P((ex+tx)/2,0,z0),tag='printed')
    top=L.TENDER_PLATFORM+.11; pin=rev([(0,23.),(.9,23.),(1.375,24.6),(1.375,top),(2.06,top),(2.06,top+.85),(1.9,top+1.),(0,top+1.)],n=96)-box(5,.34,1.8,0,at=(0,0,26.85)); S.add('drawbar pin','turned',pin,P(tx),tag='scaled'); S.add('drawbar pin key','steel',box(4.4,.3,1.7,.05),P(tx,0,26.88))
    pk=box(21,19.9,12.05,.25,at=(-319.5,0,34.43))-box(40,14,4.4,.2,at=(-309.,0,z0))-U([box(w,16,2.6,.1,at=(x,0,38.)) for x,w in((-325.4,7.5),(-314.7,7.))]); pk=(pk+cyl(5.4,5.2,c=.05,at=(tx,0,37.8))+cyl(7,.8,c=.1,at=(tx,0,28.2)))-cyl(2.85,40,c=0,at=(tx,0,33))
    S.add('drawbar pocket casting','cast',pk,tag='scaled'); S.add('pocket rivet','steel',rv(1.,3.55),[face(-327.5,10.55,z,(0,1,0)) for z in(33.02,)],both=True); S.add('pocket rivet','steel',rv(1.,2.55),[face(-327.5,10.55,38.,(0,1,0))],both=True); XR_=(-322.9,-316.4,-311.1)
    [S.add('pocket rivet','steel',rv(1.,g+1.05),[face(x,11.6,z,(0,1,0)) for x in XR_ if z<35 or x<-315],both=True) for z,g in((33.02,3.55),(38.,2.55))]     # none high in front: there the casting's front wall leaves no room for a head
    # safety bars: round eye on the engine's pin, long eye round the tender's
    a,b=np.array((ex,L.Y_SAFETY_BAR,z0)),np.array((sx,sy,z0)); d=b-a; t_=1.625
    sb=U([cyl(1.625,25,'x',at=(13.5,0,0)),stad(2.09,.41,t_,(0,0,0)),stad(1.8125,3.5625,t_,(30.625,0,0))])-cyl(2.06,5,c=0)-M.batch_hull([cyl(1.875,5,c=0,at=(x,0,0)) for x in(27.6875,33.5625)]); S.add('safety bar','forged',sb,fx(a,d),both=True,tag='printed')
    br=U([box(16.95,1.05,8.6,.1,at=(-317.55,11.075,35.55)),box(16.95,9.6,2.2,.1,at=(-317.55,15.4,35.2)),box(16.95,3.,.72,.1,at=(-317.55,12.05,31.59)),box(16.95,8.05,2.35,.1,at=(-317.55,17.075,30.775)),box(2.,6.6,4.4,.1,at=(-325.05,14.4,33.2)),cyl(4.2,.8,c=.1,at=(sx,sy,36.6)),cyl(4.2,.8,c=.1,at=(sx,sy,29.4))]); br=br-box(8,6,20,0,at=(-326.4,21.2,34))-cyl(1.9,40,c=0,at=(sx,sy,33))-U([cyl(2.5,4.2,'y',c=0,at=(x,13.7,33.02)) for x in XR_]); S.add('safety bar bracket','cast',br,both=True,tag='scaled')
    zt=L.TENDER_DECK+.02; S.add('safety pin','turned',rev([(0,27.8),(.7,27.8),(.875,28.1),(.875,zt),(1.6,zt),(1.6,zt+.58),(0,zt+.58)]),P(sx,sy,0),both=True); S.add('safety pin keeper','steel',box(6.2,1.3,.35,.05,at=(0,0,38.81))+box(1.2,1.3,.7,.05,at=(2.5,0,38.35))+box(1.2,1.3,.7,.05,at=(-2.5,0,38.35)),P(sx,sy,UP),both=True); S.add('pin keeper bolt','steel',head(.5)+shank(.5,1.2),[P(sx+k*2.5,sy,38.985+UP) for k in sgn],both=True)
    # the tender's block; two cast stops behind the face plate carry the push on to the sills
    zc=43.8; R=54.; ys=lin(-13.4,13.4,25); q=[(xb-y*y/2/R,y) for y in ys]+[(xb-14**2/2/R-.5,14.)]+[(F,14.),(F,-14.)]+[(xb-14**2/2/R-.5,-14.)]; bk=ext(q,11.75,'z',c=.15).translate((0,0,zc)); T1=[(7.,-306.6),(12.,-306.9)]; zu,zl=zc+4.375,zc-4.4
    bk=bk-U([cyl(2.2,4,'x',c=0,at=(x+2,k*y,zu)) for y,x in T1 for k in sgn]+[cyl(2.2,4,'x',c=0,at=(-304.6,k*7,zl)) for k in sgn]); S.add('tender chafing block','cast',bk,tag='printed')
    for y,x in T1: bolts('chafing block bolt',1.,[face(x,k*y,zu,(1,0,0)) for k in sgn],x+309.75)
    S.add('chafing block tap bolt','steel',head(1.)+shank(1.,4.2),[face(-306.6,k*7,zl,(1,0,0)) for k in sgn])
    st=U([box(.75,8.,20.4,.1,at=(-309.375,9.4,51.22)),box(8.,8.,.8,.1,at=(-313.,9.4,41.42)),ext(outline([(-309.2,41.1),(-316.9,41.1),(-316.9,43.5,1),(-312.,53.,5),(-310.2,61.2),(-309.2,61.2)][::-1]),.75,'y').translate((0,9.4,0))]); S.add('chafing block back stop','cast',st,both=True,tag='scaled')
    bolts('back stop bolt',.875,[face(F,y,z,(1,0,0)) for y in(7.,11.8) for z in(54.2,59.6)],1.25,both=True); bolts('back stop bolt',.875,[P(-315.,12.6,41.82)],1.78,both=True)
    # the engine's half: head, two pairs of springs, a housing open at the back, four tap bolts in the rear wall of the deck casting (frame)
    zh=40.75; X=lambda x0,x1,w,h,c=.0,y=0: box(x1-x0,w,h,c,at=((x0+x1)/2,y,zh)); hd=X(xb,-298.6,17.2,8.6,.3)+X(-299.4,-298.6,18.4,8.6,.1)-X(-303.,-298.,15.4,6.8); hd=hd+X(-303.2,-298.7,.8,7.0); S.add('engine chafing head','cast',hd,tag='scaled')
    hs=X(-295.3,E,25.5,10.1,.15)+X(-300.5,-295.,20.2,10.1,.15)+U([ext([(-295.2,k*10.),(-295.2,k*12.5),(-298.6,k*10.)][::k],.8,'z').translate((0,0,zh)) for k in sgn])-X(-299.75,E+1,18.7,8.9)-X(-302,-299,17.45,8.9); S.add('buffer housing','cast',hs,tag='scaled')
    S.add('buffer housing tap bolt','steel',head(1.125)+shank(1.125,2.55),[face(-295.3,k*11.45,zh+j*2.4,(-1,0,0)) for k in sgn for j in sgn])
    S.add('buffer spring seat','cast',X(E-.5,E,18.4,8.6,.05)+U([cyl(2.1,1.6,'x',at=(E-1.2,k*4.,zh)) for k in sgn])); SX=[P(-303.,k*4.,zh) for k in sgn]; S.add('buffer spring','forged',coil(5.15,1.06,5.5,8.25,18,'x'),SX); S.add('buffer spring, inner','forged',coil(3.2,.66,7.5,8.25,14,'x'),SX)
drawgear=engine(drawgear)
def middle():
    y,z=46.5,23.6; zr=24.0; at=P(XB,y,z); an=np.arange(8)*PI/4+.2
    # brake cylinder 12 x 12, its heads, push rod and bracket plates; left side, as on the piping print
    S.add('brake cylinder body','paint_black',rev([(6.,-8.),(7.9,-8.),(7.9,-7.1),(6.85,-6.6),(6.8,-2),(7.1,-1.7),(7.1,-1.1),(6.8,-.8),(6.8,5.8),(7.6,6.2),(7.6,7.),(6.,7.)],'x'),at,tag='printed'); S.add('pressure head','cast',(rev([(0,-10.6),(4.,-10.4),(5.6,-9.4),(7.9,-9.1),(7.9,-8.05),(5.9,-8.05),(5.6,-8.6),(0,-9.6)],'x')+box(3.4,3.6,2.2,.2,at=(-11.6,0,.4))+cyl(3.4,2.2,at=(-13.,0,.4))+cyl(1.7,1.6,'x',c=.1,at=(-9.6,-2.9,-4.3))+cyl(1.7,1.6,'x',c=.1,at=(-9.6,2.6,3.7)))-cyl(1.06,5,c=0,at=(-13.,0,0))-box(3.9,6,1.06,0,at=(-13.9,0,.4))-U([cyl(1.05,1.,'x',c=0,at=(-10.4,a_,b_))+cyl(.77,4,'x',c=0,at=(-8.5,a_,b_)) for a_,b_ in((-2.9,-4.3),(2.6,3.7))]),at)
    S.add('non-pressure head','cast',rev([(1.9,8.0),(2.6,10.4),(3.3,10.4),(3.5,8.6),(5.4,8.1),(7.6,8.0),(7.6,7.05),(1.9,7.05)],'x'),at); S.studs('cylinder head bolt',.625,[at@face(-9.1,7.3*math.cos(a),7.3*math.sin(a),(-1,0,0)) for a in an]+[at@face(8.0,7.1*math.cos(a),7.1*math.sin(a),(1,0,0)) for a in an])
    S.add('brake piston','cast',rev([(0,-6.9),(1.8,-6.9),(2.2,-6.4),(5.85,-6.3),(5.9,-4.9),(5.4,-4.56),(5.3,-5.6),(1.95,-5.7),(1.75,-1),(0,-1)],'x'),at); S.add('piston packing leather','leather',rev([(5.0,-4.55),(5.985,-4.55),(5.985,-2.9),(5.8,-2.9),(5.75,-4.3),(5.0,-4.35)],'x'),at); S.add('packing expander ring','steel',tube(11.5,10.9,.4,'x',at=(-3.9,0,0)),at); S.add('release spring','forged',coil(4.8,.4,6,11.86,12,'x'),at@P(-4.82,0,0)); S.add('piston rod sleeve','turned',tube(3.4,2.5,13.2,'x',at=(5.62,0,0)),at)
    S.add('push rod','forged',(cyl(1.8,17.6,'x',at=(7.85,0,0))+box(3.4,2.4,2.8,.2,at=(17.6,0,.3))+cyl(2.6,2.8,at=(18.4,0,.3)))-box(5,3.4,1.08,0,at=(18.6,0,zr-z))-cyl(1.05,9,c=0,at=(18.,0,0)),at)
    bk=(U([box(1.0,13.6,9.,.1,at=(k*4.9,0,4.0)) for k in sgn]+[box(13,3.2,.8,.1,at=(0,j*5.4,7.95)) for j in sgn])-cyl(13.75,40,'x',c=0))^box(40,40,16.7,0); S.add('cylinder bracket plate','cast',bk,at); S.add('cylinder bracket bolt','steel',head(.75)+shank(.75,1.6),[at@face(k*2.6,j*5.8,7.5,(0,0,-1)) for k in sgn for j in sgn])
    # the two cylinder levers, tie rod with slack adjuster, pull rods
    X1=lambda yy: XB+18+(46.5-yy)*.335; X2=lambda yy: XB-13-(46.5-yy)*.40
    def lev(X,ys,name,pins): p=[(X(a),a) for a in ys]; m=(X(33.8),33.8); s_=ext(bar(m,p[-1],1.9,1.35),1.0,'z')+ext(bar(m,p[0],1.9,1.3),1.0,'z'); S.add(name,'forged',(s_-U([cyl(1.06,4,c=0,at=(X(a),a,0)) for a in pins])).translate((0,0,zr)),cut=False); return {a:(X(a),a) for a in pins}
    L1=lev(X1,(52.,12.4),'live cylinder lever',(52.,46.5,33.8,12.4)); L2=lev(X2,(46.5,12.4),'dead cylinder lever',(46.5,33.8,12.4)); vp=[L1[46.5],L1[33.8],L1[12.4],L2[46.5],L2[33.8],L2[12.4]]; S.add('lever pin','turned',cyl(1.02,3.7)+cyl(1.6,.35,at=(0,0,1.85)),[P(a,b,zr) for a,b in vp]); S.add('lever pin cotter','steel',cotter(.15,1.5),[P(a,b,zr-1.65) for a,b in vp])
    jv=jaw(5.0,1.2,1.25,2.7).rotate((90,0,0)); jt=jaw(5.7,1.2,1.12,2.7).rotate((90,0,0)); a,b=np.array((*L2[33.8],zr)),np.array((*L1[33.8],zr)); d=b-a; l=np.linalg.norm(d); S.add('tie rod jaw','forged',jt,[fx(a,-d),fx(b,d)]); S.add('tie rod','forged',cyl(1.25,l-13.2,'x'),fx((a+b)/2,d))
    c=fx(a+d*.36,d); S.add('slack adjuster body','cast',((box(9.5,2.7,3.7,.25)-box(6.3,3,3.,.1))+cyl(2.5,1.6,'x',at=(5.2,0,0))+cyl(2.5,1.6,'x',at=(-5.2,0,0)))-cyl(1.24,20,'x',c=0),c); S.add('slack adjuster ratchet nut','steel',turn(M.extrude(CS([[((1.45 if i%2 else 1.2)*math.cos(i*PI/12),(1.45 if i%2 else 1.2)*math.sin(i*PI/12)) for i in range(24)]]),1.1),'x').translate((-.5,0,0))-cyl(1.24,9,'x',c=0),c); S.add('slack adjuster pawl','steel',ext(bar((1.25,-1.2),(1.52,-.35),.3,.15),.5,'x'),c@P(-.5)); S.add('slack adjuster lock nut','steel',hexx(2.3,.7)-cyl(1.24,9,'x',c=0),[c@P(6.4,0,0),c@P(-6.4,0,0)])
    f=TB[0]@np.array((-TP[0],TP[1],TP[2]-UP,1)); r=TB[1]@np.array((-TP[0],TP[1],TP[2]-UP,1))          # the truck's levers do not rise with the body
    for q,e in((L1[12.4],f[:3]),(L2[12.4],r[:3])):
        a=np.array((*q,zr)); d=e-a; l=np.linalg.norm(d); u=d/l; S.add('brake pull rod','forged',cyl(1.25,l-11.3,'x'),fx((a+e)/2+u*.25,d)); S.add('pull rod jaw','forged',jv,fx(a,-d)); E_=fx(e,d)@P(rx=-32 if d[0]>0 else 32); S.add('pull rod jaw','forged',jaw(4.5,1.3,1.1),E_); S.add('pull rod weld collar','forged',tube(1.9,1.24,1.6,'x'),[fx(a+u*7,d),fx(e-u*7,d)]); pinned(lambda n,m,s_,at,**k: S.add(n,m,s_,at),E_)
        if l>60: [S.add('pull rod hanger','steel',pipe([(0,-2.,g_-.15),(0,-2.,0),(0,0,-1.2),(0,2.,0),(0,2.,g_-.15)],.5,.7,8)+box(1.4,5.6,.4,.05,at=(0,0,g_-.2)),P(*q_)) for q_ in(a+u*k*l for k in(.36,.7)) for g_ in(ZB-q_[2],)]
    
    for a,b,zt in((X1(20.),20.,27.5),(-499.,24.,26.75)): S.add('lever carrier','steel',(box(2.9,2.9,.4,.05,at=(a,11.6,zt-.2))+pipe([(a,11.6,zt-.3),(a,13.6,zt-.3),(a,13.6,zr-.875),(a,b+3.4,zr-.875)],.75,.7,10))); S.bolts('lever carrier bolt',.5,[P(a+k*1.,11.75,zt-.4,180) for k in sgn],.9 if zt>27 else 1.65)
    
    # auxiliary reservoir 14 x 33 in two straps
    R=P(XB,24.4,22.4); prf=[(0,11.8),(3.,12.2),(5.2,13.2),(6.0,13.7),(6.4,14.4),(6.4,16.2),(6.7,16.2),(6.7,16.5),(7,16.5)]; prq=[(6.7,13.9),(6.3,13.5),(5.3,12.9),(3,11.9),(0,11.5)]; drum=rev([(r,-x) for r,x in prf]+prf[::-1]+prq[::-1]+[(r,-x) for r,x in prq],'x',40)+cyl(1.7,2.3,'x',c=.1,at=(-13.25,0,-3.))-cyl(1.05,.75,'x',c=0,at=(-14.075,0,-3.))-cyl(.77,3,'x',c=0,at=(-12.6,0,-3.))-cyl(.5,2,c=0,at=(0,0,-7.)); S.add('auxiliary reservoir','paint_black',drum,R,tag='printed'); S.add('reservoir rivet','steel',rv(.5,.6),[R@face(k*15.3,7*math.cos(a),7*math.sin(a),(0,math.cos(a),math.sin(a))) for k in sgn for a in np.arange(20)*PI/10])          # heads set in with the flange outward: driven from outside, held up in the open end
    S.add('reservoir strap','steel',sweep([(-1.1,-.12),(1.1,-.12),(1.1,.12),(-1.1,.12)],[(0,7.35,8.28),(0,7.35,2)]+[(0,7.32*math.cos(t),7.15*math.sin(t)) for t in np.linspace(0,-PI,17)]+[(0,-7.35,2),(0,-7.35,6.0)]),[R@P(k*7.0,0,0) for k in sgn]); SB=[R@P(k*7.0,j*7.35,6.2 if j<0 else 8.3) for k in sgn for j in sgn]; S.add('strap bolt','steel',stud(.75,2.,1.),SB); S.add('strap nut','steel',nut(.75),SB)
    S.add('reservoir saddle block','wood',ext([(-6.55,4.5),(-3,7.4),(3,7.4),(6.2,4.8),(6.2,9.25),(-1.2,8.1),(-6.2,5.2)],2.6,'x')-cyl(14.05,9,'x',c=0),[R@P(k*7.0,0,0) for k in sgn]); S.kit(plug_cock(.35,(.49,.4)),[R@P(0,0,-7.6,0,90,0)],'reservoir drain')
    # triple valve on its bracket, strainer tee in the train pipe, pipes between them
    V=P(XB-24.5,43.5,18.6); S.add('triple valve body','cast',U([cyl(4.4,6.2,'x',c=.3),cyl(5.6,.8,'x',at=(-3.4,0,0)),cyl(5.4,.8,'x',at=(3.2,0,0)),cyl(3.4,5.2,at=(1.0,0,-2.8)),cyl(1.9,2.0,'y',at=(0,2.6,0)),cyl(1.9,2.0,'y',at=(-.9,-2.2,.8)),box(2.6,2.6,3.5,.3,at=(-.6,0,2.6))])-cyl(3.5,6.9,'x',c=0,at=(-.6,0,0))-cyl(.77,4,'y',c=0,at=(0,2.,0))-cyl(1.05,1.,'y',c=0,at=(0,3.3,0))-cyl(.77,4,'y',c=0,at=(-.9,-2.,.8))-cyl(1.05,1.,'y',c=0,at=(-.9,-2.9,.8)),V); S.add('triple valve cap','cast',rev([(0,-5.4),(1.7,-5.4),(1.95,-5.2),(1.95,-4.35),(2.95,-4.35),(2.95,-3.82),(0,-3.82)],'x')+hexx(2.4,.9).translate((-5.6,0,0))-cyl(1.66,1.,'x',c=0,at=(-6.0,0,0))-cyl(1.38,5,'x',c=0,at=(-5.,0,0)),V); S.add('triple valve drain plug','brass',_hex(2.0,.8)+cyl(1.3,.7),V@P(1.,0,-6.21)); S.studs('triple valve cap bolt',.5,[V@face(-4.35,2.45*math.cos(a),2.45*math.sin(a),(-1,0,0)) for a in np.arange(6)*PI/3]); S.add('triple valve bracket','cast',box(5.2,3.4,.9,.12,at=(-.4,0,4.8))+box(.9,3.2,13.8,.1,at=(1.7,0,11.8))+box(5,3.4,.8,.1,at=(0,0,18.4)),V)
    xs=XB-37.; S.add('air strainer tee','cast',U([cyl(3.6,4.6,'x',c=.4),hexx(2.7,.9).translate((2.7,0,0)),hexx(2.7,.9).translate((-2.7,0,0)),cyl(2.4,2.6,at=(0,0,-1.9)),_hex(2.4,.9).translate((0,0,-3.6))])-cyl(1.68,9,'x',c=0)-cyl(1.68,1.5,c=0,at=(0,0,-3.75))-cyl(1.38,3,c=0,at=(0,0,-2.)),P(xs,-14,32.3))
    S.add('cross pipe to the triple valve','paint_black',tubing([(xs,-14,29.3),(xs,-14,26.6),(xs,43.5,26.6),(xs,43.5,18.6),(XB-30.05,43.5,18.6)],1.66,.14,2.4,12)); S.add('pipe union','steel',hexx(2.7,1.5,1.68),[fx((xs,18,26.6),(0,1,0)),fx((xs,33,26.6),(0,1,0)),P(XB-31.4,43.5,18.6)]); S.add('pipe from triple valve to reservoir','paint_black',tubing([(XB-25.4,41.05,19.4),(XB-25.4,24.4,19.4),(XB-13.8,24.4,19.4)],1.05,.14,3.,10)); S.add('pipe from triple valve to double check valve','paint_black',tubing([(XB-24.5,46.35,18.6),(XB-24.5,49.4,18.6),(XB-20.,49.4,18.6),(XB-15.5,46.5,13.7),(XB-6.5,46.5,13.7)],1.05,.14,1.5,10)); S.add('small pipe union','steel',hexx(1.8,1.1,1.07),[P(XB-17.6,24.4,19.4),P(XB-9.5,46.5,13.7),fx((XB-25.4,39.6,19.4),(0,1,0))])
    S.add('auxiliary release rod','steel',pipe([(XB+13.6,-59.2,25.2),(XB+13.6,-56,25.2),(XB+13.6,-50,25.9),(XB+13.6,-10,26.2),(XB+13.6,15.99,24.6)],.5,1.5,8)+ball(1.0).translate((XB+13.6,-59.2,25.2)),cut=False); S.add('release rod guide','steel',box(1.6,.3,2.7,.05,at=(0,0,.95))-cyl(.6,3,'y',c=0),[P(XB+13.6,-56.2,25.2)],cut=False); S.add('release valve','brass',cyl(1.5,1.4,'y')+cyl(1.1,1.8,'x',at=(1.0,0,0))+cyl(.8,1.8,at=(0,0,-.8)),P(XB+13.6,16.7,24.5))
def handbrake():
    # place: printed (figs 1763, 1767: 4 ft 4 1/2 ahead of the truck centre, 3 ft 0 1/2 from the middle); the photograph of 1737 shows the wheel edge-on there, x -335.7 +-1.5, z 121 +-1.2.  Heights here above the rail
    S.dz=0.; x,y=TC[0]+52.5,36.5; zt=108.3; S.add('hand brake shaft','forged',cyl(1.5,85.8,at=(x,y,76.1))+cyl(1.95,.4,at=(x,y,33.4))+box(.98,.98,2.4,.03,at=(x,y,120.2))+cyl(1.,2.,at=(x,y,121.7)),cut=False)
    xc=-325.51; S.add('hand brake shaft step','cast',(U([box(.7,2.1,5.4,.1,at=(xc-.4,34.85,36.1)),ext(CS.batch_hull([CS.circle(1.1,24).translate((x-.1,36.)),CS.square((.5,2.),True).translate((xc-.72,34.85))]),1.3,'z',c=.08).translate((0,0,36.9)),cyl(3.0,1.7,c=.1,at=(x,y,36.9))])-cyl(1.54,9,c=0,at=(x,y,37))),cut=False); S.add('shaft step bolt','steel',head(.625)+shank(.625,1.1),[face(xc-.75,34.85,z,(-1,0,0)) for z in(34.2,38.2)],cut=False); S.add('hand brake shaft collar','steel',tube(2.6,1.52,.9,at=(x,y,38.25)),cut=False); S.add('shaft collar pin','steel',cyl(.31,2.9,'y',at=(x,y,38.25)),cut=False)
    # upper bearing, ratchet and pawl on the top of the water leg, under the wheel, as fig. 1767 has them
    S.add('hand brake shaft guide','cast',(box(9.,6.4,.7,.1,at=(x,42.1,zt+.36))+cyl(3.4,1.8,c=.1,at=(x,y,zt+.9))+box(3.,4.,1.2,.1,at=(x,38.6,zt+.6)))-cyl(1.54,9,c=0,at=(x,y,zt)),cut=False); S.add('shaft guide bolt','steel',head(.5)+shank(.5,1.2),[P(x+a,b,zt+.72) for a in(-3.5,3.5) for b in(39.8,43.8)],cut=False)
    wh=rev([(8.1,-.45),(8.7,-.55),(9.1,0),(8.7,.55),(8.1,.45),(7.8,0)],n=48)+cyl(2.9,1.8,c=.2)+U([pipe([(1.,0,-.2),(4.6,0,.5),(8.2,0,0)],.95,4,8).rotate((0,0,a)) for a in range(18,378,72)])+cyl(.95,3.6,c=.2,at=(-8.45,0,2.)); S.add('hand brake wheel','paint_black',wh-box(1.0,1.0,5,0),P(x,y,120.5),cut=False); S.add('hand brake wheel nut','steel',castle(1.0),P(x,y,121.45),cut=False); S.add('hand brake wheel cotter','steel',cotter(.16,1.5),P(x,y,122.15),cut=False)
    n=16; pr=[(r*math.cos(2*PI*(i+o)/n),r*math.sin(2*PI*(i+o)/n)) for i in range(n) for r,o in((2.9,0),(2.25,.12))]; zr_=zt+1.85; S.add('hand brake ratchet','forged',M.extrude(CS([pr]),.9)-cyl(1.52,5,c=0),P(x,y,zr_),cut=False); S.add('hand brake pawl','forged',ext(bar((0,0),(-2.4,1.0),.8,.35),.8,'z',[(0,0,.7)]),P(x+.95,y+5.45,zr_+.45,rz=72),cut=False); S.add('pawl pin','turned',cyl(.68,3.3,at=(0,0,-.3))+cyl(1.1,.3,at=(0,0,1.2)),P(x+.95,y+5.45,zr_+.3),cut=False); S.add('pawl boss','cast',cyl(1.8,1.16,c=.05)-cyl(.7,3,c=0),P(x+.95,y+5.45,zt+1.29),cut=False)
    S.dz=UP; zc_=34.2-UP
    # chain from the shaft over the moving sheave to an eye on the side sill 37 1/2 in ahead of the truck centre (P); rod from the sheave to the live cylinder lever
    sh=np.array((-375.,50.2,29.15)); S.add('hand brake sheave','cast',rev([(.8,-.75),(3.5,-.75),(3.6,-.58),(2.9,-.42),(2.9,.42),(3.6,.58),(3.5,.75),(.8,.75)])-U([cyl(1.2,3,c=0,at=(1.85*math.cos(a),1.85*math.sin(a),0)) for a in np.arange(5)*2*PI/5]),P(*sh)); S.add('sheave fork','forged',U([ext(bar((0,0),(-5.6,0),1.2,.9),.4,'z').translate((0,0,k*1.05)) for k in sgn]+[cyl(1.8,2.4,'x',at=(-6.3,0,0)),box(1.0,1.8,2.5,.1,at=(-5.6,0,0))])-cyl(.95,5,c=0),P(*sh)); S.add('sheave pin','turned',cyl(.92,3.2)+cyl(1.5,.3,at=(0,0,1.45)),P(*sh)); S.add('sheave pin cotter','steel',cotter(.13,1.3),P(sh[0],sh[1],sh[2]-1.49))
    lk=chainlink(1.7,.32); e1=np.array((TC[0]+37.5,56.4,32.5)); rs=.75+.22; sa=np.array((x,y,zc_)); arc=lambda c,R,a0,a1,z0,z1,n=26: [(c[0]+R*math.cos(a),c[1]+R*math.sin(a),z0+(z1-z0)*k/(n-1)) for k,a in enumerate(np.linspace(a0,a1,n))]
    CL=wound([tuple(e1+(-.45,0,0))]+arc(sh,3.32,PI*.47,PI*1.40,sh[2],sh[2])+arc(sa,rs,-PI*.60,PI*.62,zc_,zc_+.6),1.7,.32)          # over the sheave, then round the shaft
    S.add('chain eye bolt','forged',tube(1.6,.9,.36).rotate((-45,0,0))+cyl(.7,2.6,'y',at=(0,1.6,0)),P(*e1)); S.add('chain eye nut','steel',nut(.7),face(e1[0],58.05,e1[2],(0,1,0)))
    a=np.array((XB+18+(46.5-52.)*.335,52.,24.0)); b=sh+(-7.5,0,0); c=a+(b-a)*.16; S.add('hand brake chain link','steel',lk,CL+links(a+(c-a)/np.linalg.norm(c-a)*5.05,.45,c,.45,1.7,.32,.3,(0,0,1),(0,1,0))); S.add('hand brake rod','forged',pipe([c,b],1.0,0,10)+tube(1.6,.9,.36,'y').translate(tuple(c)))
    for u in(.2,.42,.7): g=c+(b-c)*u; hh=ZS-g[2]; S.add('hand brake rod hanger','steel',U([box(1.4,.3,hh+1.,.04,at=(0,k*.9,(hh-1.)/2)) for k in sgn]+[box(1.4,2.1,.3,.04,at=(0,0,-.9)),box(1.4,5.1,.35,.04,at=(0,0,hh-.17))]),P(*g)); S.add('rod hanger bolt','steel',head(.5)+shank(.5,.8),[P(g[0],g[1]+j*1.95,ZS-.35,180) for j in sgn])
    S.add('hand brake lever pin','turned',cyl(1.02,3.2)+cyl(1.6,.3,at=(0,0,1.4)),P(*a)); S.add('hand brake lever clevis','forged',(jaw(3.6,1.16,1.02,2.5)-box(3.2,1.16,4,0,at=(0,0,0))+tube(1.6,.9,.36,'y',at=(-5.05,0,0))).rotate((90,0,0)),fx(a,a-c))
def gladhand(ho): "coupling head: the hose is pushed on its shank, the air leaves through the gasket's face"; return (U([cyl(2.6,1.5,'y',c=.2),box(3.4,1.3,1.7,.25,at=(-1.6,0,0)),cyl(.66*ho,2.2,'x',at=(-3.6,0,0)),box(1.6,.55,2.9,.15,at=(1.0,.5,.3)),box(1.2,1.1,.7,.1,at=(.4,-.2,-1.35)),tube(1.1,.6,.25,'x',at=(-1.6,0,1.3))])-cyl(1.51,1.,'y',c=0,at=(0,1.25,0))-cyl(.85,2.,'y',c=0,at=(0,.9,0))-cyl(.46*ho,5,'x',c=0,at=(-2.5,0,0)))
def pipes():
    S.dz=UP; f_=26.-UP; XC=dict(brake=(-310.,3.32),signal=(-304.5,2.1),steam=(-310.,3.6))          # cut-out cock of each line: middle, and half its length plus .2
    BP=[(-311.67,-14,f_),(-333,-14,f_),(-352,-14,32.3),(-645,-14,32.3),(-652,-14,33),(-662.,-14,33)]; SG=[(-305.56,-17,f_),(-335,-17,f_),(-355,-17,33.6),(-632.,-17,33.6),(-645,-17,30.6),(-662.,-17,30.6)]; SH=[(-311.24,14,f_),(-331,14,f_),(-336,14.25,f_+1.8),(-350,14.25,32.6),(-362,14,32.6),(-638,14,32.6),(-645,14,33),(-662.75,14,33)]          # 26 above the rail at the engine; the rest beside the sill, with the body
    for n,p,od,r_ in(('brake pipe',BP,1.66,7),('signal pipe',SG,1.05,6),('steam heat pipe',SH,2.375,7)):
        w=tubing(p,od,.14 if od<2 else .154,r_,14 if od>1.5 else 10); w=w-cyl(1.38,2,c=0,at=(XB-37.,-14,31.3)) if od==1.66 else w; S.add('tender '+n,'paint_black',w,tag='printed'); zz=p[-4][2]; yy=p[-1][1]; S.add(n+' coupling','steel',sleeve(od,2.6),[P(x,yy,zz) for x in(-404,-446,-522,-585)]); S.add(n+' union','steel',U([hexx(1.55*od+.3,1.2*od**.5),hexx(1.35*od+.2,.7).translate((1.2,0,0))])-cyl(od+.02,9,'x',c=0),[P(-421,yy,zz),P(-556,yy,zz)])
    # clamps on the centre sill webs
    c3=(box(1.3,8.6,6.6,.12,at=(0,-15.0,32.2))+box(4.,.5,6.6,.08,at=(0,-10.8,32.2)))-U([box(3,3.2,1.2,.1,at=(0,-12.6,35.2)),box(3,3.2,2.6,.1,at=(0,-18.8,29.9)),cyl(1.68,5,'x',c=0,at=(0,-14,32.3)),cyl(1.07,5,'x',c=0,at=(0,-17,33.6)),cyl(1.07,5,'x',c=0,at=(0,-14.6,30.35))])
    cl=(box(1.3,8.6,5.2,.12,at=(0,-15.0,32.9))+box(4.,.5,5.2,.08,at=(0,-10.8,32.9)))-U([box(3,3.2,1.2,.1,at=(0,-12.6,35.2)),box(3,3.2,1.2,.1,at=(0,-18.8,30.4)),cyl(1.68,5,'x',c=0,at=(0,-14,32.3)),cyl(1.07,5,'x',c=0,at=(0,-17,33.6))]); CX=[-411,-434,-449.6,-505,-545,-571,-627.85]; S.add('train pipe clamp, three pipes','cast',c3,[P(x,0,0) for x in CX[:3]]); S.add('train pipe clamp','cast',cl,[P(x,0,0) for x in CX[3:]]); S.add('pipe clamp bolt','steel',head(.5)+shank(.5,1.),[face(x+k*1.48,-11.05,z,(0,-1,0)) for x in CX for k in sgn for z in(31.2,34.8)])
    c2=(cyl(3.7,1.3,'x',c=.1,at=(0,14,32.6))+box(1.3,3.2,2.2,.1,at=(0,12.2,32.6))+box(4.,.5,4.6,.08,at=(0,10.8,32.6)))-cyl(2.39,5,'x',c=0,at=(0,14,32.6)); S.add('steam pipe clamp','cast',c2,[P(x,0,0) for x in CX]); S.add('pipe clamp bolt','steel',head(.5)+shank(.5,1.),[face(x+k*1.48,11.05,z,(0,1,0)) for x in CX for k in sgn for z in(30.9,34.3)])
    for x in(-329.6,): S.dz=0.; S.add('front pipe carrier','cast',(box(1.6,34.6,1.2,.12,at=(x,0,24.4))-box(.4,2.4,3,0,at=(x,-14.6,24.0))+U([box(1.6,2.6,3.6,.12,at=(x,y,25.6)) for y in(-15.5,14)]+[box(1.4,1.2,5.2,.1,at=(x,k*11.6,27.4)) for k in sgn]+[box(2.6,2.1,.6,.1,at=(x+1.2,k*11.75,30.18)) for k in sgn]))-U([cyl(d,5,'x',c=0,at=(x,y,26)) for y,d in((-14,1.7),(-17,1.1),(14,2.4))])); S.add('pipe carrier bolt','steel',head(.625)+shank(.625,1.5),[face(x+1.7,k*11.8,29.88,(0,0,-1)) for k in sgn])
    # rear end.  Heights here are above the rail (dz 0).  Every hose starts on a nipple screwed into its cock and ends on the shank of its coupling, which hangs from the sill by a chain
    S.dz=0.; dn=(0,0,-1)
    for od,xr,y,z,ho,pt,g,ey in((1.66,-664.,-14.,36.,1.9,[(-666.,-14,28.3),(-671.,-15.,21.),(-671.4,-16.8,15.1),(-666.61,-17.2,11.75)],P(-664.4,-17.2,10.2,ry=35),(-656.5,-20.4)),(1.05,-663.265,-17.,33.6,1.45,[(-664.53,-17,27.),(-670.5,-19.5,20.5),(-671.2,-23.4,16.1),(-666.41,-23.8,12.75)],P(-664.2,-23.8,11.2,ry=35),(-656.5,-23.7))):
        d=od/1.66; kit_into(S,angle_cock(od,-90),P(xr,y,z,rz=180),'angle cock',cut=False); m=np.array((xr-2*d,y,z-2.35*d)); S.add('hose nipple','steel',hose_nipple(ho,1.38*d,1.5*d),fx(m+(0,0,-1.6),dn,(1,0,0)),cut=False); hose('air hose',[tuple(m+(0,0,-1.85))]+pt,ho,ho*2.)
        S.add('hose coupling (gladhand)','cast',gladhand(ho),g,cut=False); S.add('coupling gasket','rubber',tube(1.5,.85,.35,'y'),g@P(0,.93,0),cut=False); HC.append(((g@np.array((-1.6,0,1.3,1.)))[:3],g[:3,0],ey))
    # steam heat end valve, open
    T=P(-665.4,14,36.); dv=np.array((-.5,0,-.866)); m=T[:3,3]+dv*3.77; S.add('steam heat end valve','brass',U([ball(3.6),cyl(3.2,3.4,'x',at=(1.2,0,0)),hexx(3.9,1.).translate((2.6,0,0)),cyl(2.5,3.2,at=(0,0,1.6)),_hex(2.8,.9).translate((0,0,2.6)),cyl(2.8,3.4,'x').rotate((0,-60,0)).translate((-1.0,0,-1.8))])-cyl(1.9,6,'x',c=0,at=(3.,0,0))-cyl(2.38,3,'x',c=0,at=(4.1,0,0))-cyl(1.7,6,'x',c=0,at=(-3.,0,0)).rotate((0,-60,0))-cyl(2.0,3,'x',c=0,at=(-3.7,0,0)).rotate((0,-60,0)),T,cut=False); S.add('end valve stem','turned',cyl(.7,2.72,at=(0,0,4.84)),T,cut=False); S.add('end valve handle','steel',box(4.6,.9,.45,.06,at=(0,0,6.0)),T,cut=False)
    S.add('hose nipple','steel',hose_nipple(2.6,1.98),fx(m+dv*1.6,dv),cut=False); hose('steam heat hose',[tuple(m+dv*1.85),(-670.2,14,27.6),(-673.5,13.2,20.),(-671.8,12.,14.7),(-665.98,11.9,10.66)],2.6,4.); g=P(-663.6,11.9,9.0,ry=35); S.add('steam hose coupler','cast',U([box(4.6,2.4,2.6,.3,at=(-.8,0,0)),cyl(3.2,1.8,'y',at=(1.2,.4,0)),box(1.2,.6,4.4,.15,at=(.6,1.2,.2)),cyl(1.71,2.6,'x',at=(-3.9,0,0)),tube(1.1,.6,.25,'x',at=(-1.,0,1.75))])-cyl(1.2,7,'x',c=0,at=(-2.3,0,0))-cyl(1.2,3,'y',c=0,at=(1.2,1.5,0)),g,cut=False); HC.append(((g@np.array((-1.,0,1.75,1.)))[:3],g[:3,0],(-656.5,18.6)))
    for p,ax,(ex,ey) in HC: S.add('hose support chain link','steel',chainlink(1.2,.2),links(p,.3,(ex,ey,39.75),.3,1.2,.2,.8,ax,(1,0,0)),cut=False); S.add('hose chain eye bolt','forged',tube(1.1,.6,.25,'x')+cyl(.4,1.9,at=(0,0,1.35)),P(ex,ey,39.75),cut=False); S.add('hose chain eye nut','steel',nut(.4),P(ex,ey,41.01),cut=False)
    # front: hoses hang in the gap and meet the engine's unions at x=-286
    for y,od,ho,sag,xe,nm in((-14,1.66,1.9,15.5,-286.636,'brake'),(-17,1.05,1.45,17.,-285.96,'signal'),(14,2.375,2.6,14.,-286.9,'steam')):          # xe: end face of the engine's union
        xe-=S.tx; xc,e=XC[nm]; kit_into(S,cut_out_cock(od,e),P(xc,y,26,rx=180 if nm=='signal' else 0),'cut-out cock',cut=False); xt=xc+e-.2+1.6
        ze=26. if nm=='signal' else 25.; S.add('hose nipple','steel',hose_nipple(ho),P(xe-1.6,y,ze,rz=180)); S.add('hose nipple','steel',hose_nipple(ho,od-.005),P(xt,y,26)); a,b=xe-1.85,xt+.25; m=(a+b)/2; hose('air hose' if od<2 else 'steam heat hose',[(a,y,ze),(a-2.6,y,ze-.3),(m+2.9,y+.3,sag+2.4),(m,y+.6,sag),(m-2.9,y+.3,sag+2.4),(b+2.6,y,25.7),(b,y,26)],ho,ho*1.5 if od<2 else 3.2)
HC=[]
def third():
    "third pipe, 3/4 in, 'for E.T. equipment' (Locomotive Dictionary 1916, figs 1765 and 1767, this road's own 7,000 gallon tender): from the engine's own brake valve to the brake cylinder, through a double check valve, so that the triple valve and the engine's valve do not blow through each other; high-speed reducing valve beside it (drawn there in dashes)"
    od=1.05; Z=13.7; fz=22.5-UP; xc_=XB+20; hd=3.
    S.add('third pipe of the tender','paint_black',tubing([(-309.4,-14.6,fz),(-333,-14.6,fz),(-352,-14.6,30.35),(-450.3,-14.6,30.35),(xc_,-14.6,26.),(xc_,8.8,26.),(xc_,8.8,Z),(xc_,46.5,Z),(XB+.95,46.5,Z)],od,.14,hd,12),tag='printed')
    S.add('third pipe coupling','steel',sleeve(od,2.6),[P(-309.25,-14.6,fz),P(-404,-14.6,30.35)]); S.add('third pipe union','steel',U([hexx(1.55*od+.3,1.2*od**.5),hexx(1.35*od+.2,.7).translate((1.2,0,0))])-cyl(od+.02,9,'x',c=0),[P(-430,-14.6,30.35),P(XB+8.5,46.5,Z)])
    xe=-285.96-S.tx; ho=1.45; xt=-306.2; S.add('hose nipple','steel',hose_nipple(ho),P(xe-1.6,-14.6,fz-.9,rz=180)); S.add('hose nipple','steel',hose_nipple(ho,od-.005),P(xt,-14.6,fz)); a,b=xe-1.85,xt+.25; m=(a+b)/2; hose('air hose',[(a,-14.6,fz-.9),(a-2.,-13.9,fz-1.2),(m+3.4,-11.,14.5),(m,-10.9,9.6),(m-3.4,-11.2,14.5),(b+2.,-14.2,fz-.3),(b,-14.6,fz)],ho,ho*1.5)
    S.dz=0.; S.add('third pipe clip','steel',pipe([(0,-.7,2.55),(0,-.7,-.7),(0,.7,-.7),(0,.7,2.55)],.34,.68,8),P(-329.6,-14.6,22.5)); S.add('third pipe clip nut','steel',nut(.34),[P(-329.6,-14.6+k*.7,25.0) for k in sgn]); S.add('third pipe clip distance piece','steel',box(1.2,1.0,.74,.03),P(-329.6,-14.6,23.41)); S.dz=UP
    # double check valve under the cylinder: a loose piston with a leather at each end; the side that has air pushes it over and opens the cylinder to itself
    D=P(XB-2.9,46.5,Z); S.add('double check valve body','cast',(cyl(2.9,5.4,'x',c=.15)+cyl(2.0,1.8,'y',c=.1,at=(0,-1.7,0))+turn(_hex(2.0,1.),'-x').translate((-2.7,0,0)))-cyl(1.9,4.5,'x',c=0,at=(.6,0,0))-cyl(.77,9,'x',c=0)-cyl(1.05,1.05,'x',c=0,at=(-3.25,0,0))-cyl(.77,3,'y',c=0,at=(0,-1.4,0))-cyl(1.05,.8,'y',c=0,at=(0,-2.3,0)),D)
    S.add('double check valve cap','cast',(turn(_hex(2.6,.8),'x').translate((2.71,0,0))+cyl(1.89,.75,'x',at=(2.3,0,0))+cyl(1.7,1.2,'x',at=(4.0,0,0)))-cyl(.77,9,'x',c=0)-cyl(1.05,.9,'x',c=0,at=(4.2,0,0)),D); S.add('double check valve piston','brass',cyl(1.88,1.7,'x',at=(-.65,0,0))-cyl(1.4,.6,'x',c=0,at=(.0,0,0))-U([cyl(1.5,.14,'x',c=0,at=(-.65+k*.8,0,0)) for k in sgn]),D); S.add('double check valve leather','leather',cyl(1.48,.13,'x',c=0),[D@P(-.65+k*.8) for k in sgn])
    S.add('double check valve pipe','paint_black',tubing([(XB-2.9,44.5,Z),(XB-2.9,42.7,Z),(XB-13.6,42.7,Z),(XB-13.6,43.6,19.3),(XB-9.95,43.6,19.3)],od,.14,1.3,10)); kc=P(XB+3.0,46.5,Z)
    S.kit(plug_cock(.35,(.49,.4)),[P(XB+6.2,46.5,Z-1.45,0,90,0)],'third pipe drain'); S.add('drain cock boss','cast',cyl(1.7,1.9,'x',c=.1)-cyl(od+.01,5,'x',c=0)-cyl(.5,2,c=0,at=(0,0,-1.)),P(XB+6.2,46.5,Z))
    # high-speed reducing valve: piston held up by a spring, a slide valve on its stem lets the cylinder down slowly to 60 lb after an emergency stop
    V=P(XB-38.6,49.5,27.3); A=lambda n,m_,s,**k:S.add('high-speed reducing valve '+n,m_,s,V,**k)
    A('body','cast',(cyl(4.2,3.2,c=.1,at=(0,0,.4))+cyl(5.2,.5,at=(0,0,1.9))+cyl(3.6,4.4,c=.1,at=(0,0,-3.2))+cyl(1.8,1.8,'x',c=.1,at=(2.6,0,.6))+box(2.6,1.6,3.6,.15,at=(0,2.2,.2))+cyl(1.4,1.2,'x',at=(-2.2,0,-2.4)))-cyl(3.4,2.3,c=0,at=(0,0,1.1))-cyl(1.6,2.2,c=0,at=(0,0,-1.))-cyl(2.6,4.,c=0,at=(0,0,-3.9))-cyl(1.05,1.,'x',c=0,at=(3.2,0,.6))-cyl(.77,2.5,'x',c=0,at=(2.2,0,.6))-cyl(.5,2.5,'x',c=0,at=(-2.,0,-2.4))-box(1.1,1.0,1.5,0,at=(-.6,0,-2.0)))
    A('cap','cast',cyl(5.2,.6,c=.05,at=(0,0,2.46))+cyl(3.38,.4,at=(0,0,2.0))); S.add('high-speed reducing valve cap bolt','steel',head(.375)+shank(.375,.95),[V@P(2.2*math.cos(q),2.2*math.sin(q),2.77) for q in np.arange(6)*PI/3+.5]); A('piston','brass',cyl(3.36,.6,at=(0,0,1.35))+cyl(.5,6.4,at=(0,0,-1.9))); A('piston ring','cast',tube(3.39,3.0,.2,c=0,at=(0,0,1.35))); A('slide valve','bronze',box(.5,.7,.8,.03,at=(-.6,0,-2.35)))
    A('spring','steel',coil(1.55,.26,6,2.34,12).translate((0,0,-5.1))); A('spring box','cast',(cyl(2.58,.9,at=(0,0,-5.55))+_hex(3.,.9).translate((0,0,-6.4))+cyl(1.7,1.9,c=.1,at=(0,0,-7.55)))-cyl(1.15,3.4,c=0,at=(0,0,-8.2))-cyl(.75,9,c=0,at=(0,0,-7.))); A('regulating nut','brass',cyl(1.12,1.3,at=(0,0,-7.05))+cyl(.72,1.1,at=(0,0,-5.9))+box(.5,.5,1.2,.03,at=(0,0,-8.25))); A('check nut','brass',_hex(2.0,.9).translate((0,0,-9.42))+cyl(1.13,.75,at=(0,0,-8.2))-cyl(.78,1.6,c=0,at=(0,0,-8.3)))
    A('bracket','cast',box(4.4,.5,6.6,.08,at=(0,7.72,4.6))+box(4.4,4.97,.6,.08,at=(0,5.485,1.6))+U([ext([(3.1,1.4),(7.7,1.4),(7.7,6.)],.5,'x').translate((k*1.9,0,0)) for k in sgn])+box(4.4,.5,3.4,.08,at=(0,3.26,.2))); S.add('high-speed reducing valve bracket bolt','steel',head(.625)+shank(.625,1.3),[V@face(k*x_,7.46,z,(0,-1,0)) for k in sgn for x_,z in((.82,4.),(1.35,6.8))]); S.add('high-speed reducing valve bolt','steel',head(.5)+shank(.5,1.2),[V@face(k*.0+k*.8,3.52,z,(0,1,0)) for k,z in((1,.45),(-1,-1.0))])
    S.add('reducing valve pipe','paint_black',tubing([(XB-10.0,49.1,27.3),(XB-16.,49.1,27.3),(XB-24.,49.5,27.9),(XB-35.4,49.5,27.9)],.84+.21,.14,2.,10)); S.add('small pipe union','steel',hexx(1.8,1.1,1.07),P(XB-32.8,49.5,27.9))
def feed():
    # tank valves: Dictionary 1916 p. 670 fig. 1818 (where they hang) and p. 671 fig. 1820 (their shape, printed 8 7/8, 7 3/4, 6, 4 1/2, 3 5/8, 3 and 4 + 4; the rest measured on it at 29.5 dots an inch).
    # The body hangs under the tank's well (tender.py). A tower with two windows stands up through the well's bottom, a cap with the same windows turns on it, the shaft turns the cap.
    # Six bolts, heads on the plate inside the well.  How the tower is held cannot be read: here it is screwed into the body.  Heights above the rail less 3 (UP)
    vx,vy=-356.5,47.; wb=35.75-UP; T=P(vx,vy,wb); PC=[(3.875*math.cos(a),3.875*math.sin(a)) for a in np.radians(np.arange(6)*60+30)]; hr_=lambda w,h,z:box(9,w,h,.0,at=(0,0,z))
    S.add('tank valve body','cast',(rev([(0,-7.4),(2.75,-7.4),(3.0,-6.9),(3.0,-.85),(3.05,-.65),(4.4375,-.65),(4.4375,0),(0,0)])+cyl(3.625,5.4,'x',at=(2.7,0,-5.))+cyl(4.5,1.,'x',at=(5.,0,-5.)))-rev([(0,-8),(2.3,-8),(2.3,-6.9),(2.72,-6.6),(2.72,-1.),(2.3,-.75),(2.3,.5),(0,.5)])-cyl(3.,6,'x',c=0,at=(4.2,0,-5.)),T,both=True,tag='printed')
    S.add('tank valve seat','brass',rev([(1.6,-1.5),(2.29,-1.5),(2.29,0),(2.85,0),(2.85,.36),(2.45,.36),(2.02,4.6),(0,4.6),(0,4.3),(1.68,4.3),(2.05,.8),(1.6,0)])-hr_(1.56,2.6,2.55),T,both=True,tag='printed')
    S.add('tank valve','brass',rev([(2.46,.38),(2.8,.38),(2.8,.75),(2.72,.8),(2.32,4.9),(1.85,5.3),(1.35,5.45),(1.35,7.2),(0,7.2),(0,4.64),(2.03,4.64)])-hr_(1.56,2.6,2.55)-box(1.28,1.28,3.2,0,at=(0,0,7.2)),T,both=True,tag='printed')
    S.add('tank valve strainer','copper',tube(3.6,3.5,6.1,c=0,at=(0,0,-4.56))-U([cyl(.28,5,'x',c=0).rotate((0,0,q+(15 if i%2 else 0))).translate((0,0,z)) for i,z in enumerate(np.arange(-7.2,-1.8,.45)) for q in range(0,180,30)]),T,both=True,tag='printed')
    S.add('tank valve drain cap','cast',rev([(0,-8.95),(1.9,-8.95),(2.25,-8.6),(2.7,-8.0),(2.7,-7.42),(2.29,-7.42),(2.29,-6.75),(1.85,-6.75),(1.85,-7.62),(1.7,-7.62),(1.7,-8.6),(0,-8.6)])+(box(8.,1.1,1.05,.12,at=(0,0,-8.42))-cyl(3.8,3,c=0,at=(0,0,-8.42))),T,both=True,tag='printed')
    S.add('tank valve bolt','steel',head(.75,square=True)+shank(.75,2.15),[T@P(x_,y_,.75) for x_,y_ in PC],both=True); S.add('tank valve nut','steel',nut(.75),[T@P(x_,y_,-.65,180) for x_,y_ in PC],both=True)
    # coupling nut on the body's thread; it draws the collar of the pipe against the brim of the hose strainer (fig. 1799, p. 668: a cone 5 1/2 in long, its point down the stream).
    # The pipe rises again to pass over the plate at the front end; its way there is assumed, fig. 1818 is a sketch
    q=T@P(5.5,0,-5.); co=rev([(1.315,0),(1.375,0),(.125,5.5),(0,5.5),(0,5.42),(.07,5.42)],'x'); S.add('tank hose strainer','copper',tube(3.75,2.7,.05,'x',c=0,at=(.025,0,0))+co-U([cyl(.2,4,c=0).rotate((q_,0,0)).translate((x_,0,0)) for i,x_ in enumerate(np.arange(.6,4.8,.42)) for q_ in((0,60,120) if i%2 else (30,90,150))]),q,both=True,tag='printed')
    S.add('suction pipe flange ring','steel',tube(4.2,3.5,.4,'x',c=0,at=(.26,0,0)),q,both=True); S.add('suction pipe coupling nut','cast',U([cyl(5.5,1.75,'x',c=.1,at=(.075,0,0))]+[box(1.1,1.2,.9,.12,at=(.1,0,k*3.0)) for k in sgn])-cyl(4.5,1.45,'x',c=0,at=(-.265,0,0))-cyl(3.54,3,'x',c=0),q,both=True)
    zp=wb-5.; pp=[(vx+5.56,vy,zp),(-344.4,vy,zp),(-332.4,38.4,33.4),(-329.,38.,33.9),(-321.,38,33.9),(-321.,38,27.3)]; S.add('tender suction pipe','paint_black',tubing(pp,3.5,.2,3.6,20),both=True)
    # the hose hangs down from the strainer and comes up behind the engine's feed pipe, which ends at (-303.8, 25.25, 26.9) facing back: slack for the curves
    ho=[(-321.,38,30.1),(-321.,38,20.4),(-315.3,25.25,23.9),(-307.27,25.25,23.9)]
    for k in sgn: hose('feed hose',[(x,k*y,z) for x,y,z in ho],4.3,5.5)
    fn=fx((-306.43,25.25,23.9),(-1,0,0)); S.add('feed hose nipple','brass',U([cyl(2.9,3.3,'x',at=(1.65,0,0)),cyl(3.7,.35,'x',at=(.175,0,0))])-cyl(2.2,12,'x',c=0),fn,both=True); S.add('feed hose union nut','brass',hexx(5.0,2.1).translate((-.25,0,0))-cyl(3.92,1.7,'x',c=0,at=(-.48,0,0))-cyl(2.95,5,'x',c=0),fn,both=True); S.add('hose spiral wire','steel',tube(4.55,4.28,.18,'x'),[fx(p_,d_) for p_,d_ in spaced(path(ho,5.5),1.35,3.6)],both=True)
def spaced(pts,step,skip=0):
    "places every step along a polyline: (point, direction)"
    A=np.array(pts,float); d=np.diff(A,axis=0); l=np.linalg.norm(d,axis=1); s=np.r_[0,np.cumsum(l)]; o=[]; t=skip
    while t<s[-1]-skip: i=min(int(np.searchsorted(s,t,'right'))-1,len(l)-1); o.append((A[i]+d[i]*(t-s[i])/l[i],d[i]/l[i])); t+=step
    return o
def chains():
    # safety chains: truck to body at every corner, and a pair between engine and tender under the drawbar
    lk=chainlink(2.1,.41); at=[]; hk=[]; ey=[]
    for c in TC:
        for k in sgn:
            for y in sgn: a=np.array((c+k*(46.2+DH),y*38.75,31.42)); b=np.array((c+k*(51.2+DH),y*(33.4),38.6)) ; at+=links(a,.6,b,.6,2.1,.41,3.4,(0,1,0),(1,0,0)); hk.append(P(a[0],a[1],a[2])); ey.append(P(b[0],b[1],b[2]))
    S.add('truck safety chain link','steel',lk,at); S.add('truck safety chain eye','forged',tube(2.0,1.2,.4,'y')+box(1.0,.9,1.6,.1,at=(0,.0,-1.45)),hk); S.add('body chain eye bolt','forged',tube(2.0,1.2,.4,'x')+rev([(0,.8),(.4,.8),(.4,1.53),(.85,1.53),(.85,1.9),(.4,1.9),(.4,2.12),(.66,2.39),(0,2.39)]),ey)    # riveted over in a countersink of the deck plate, flush, for the tank stands on it
def scoop():
    S.dx=-12.
    # water scoop, after the road's own scoop of figs 1842 to 1851 (forms scaled, places ours): fixed pipe through the deck, dipper on trunnions, drawn up
    def strip(pts,t,w): "bent plate of thickness t along a line of points, w wide"; A=np.array(pts,float); d=np.gradient(A,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]*t/2; return ext([tuple(v) for v in np.vstack([A+n,(A-n)[::-1]])],w,'y')
    up=ext([(-489.,37.5),(-489.,24.),(-488.4,21.4),(-474.4,22.9),(-475.,25.),(-475.,37.5)],13.6,'y')-ext([(-488.65,40.),(-488.65,24.),(-488.,19.4),(-474.,20.9),(-475.35,25.),(-475.35,40.)],12.9,'y'); S.add('scoop pipe, upper part','paint_black',up)
    S.add('scoop pipe flange','cast',U([ext(outline([(-494.4,-9.9),(-472.6,-9.9),(-472.6,9.9),(-494.4,9.9)],.6),.6,'z').translate((0,0,37.15))])-box(14.02,13.62,3,0,at=(-482,0,37.2))); S.add('scoop flange rivet','steel',rvc(.625,1.14),[P(-493.1,y,37.99) for y in(-8.2,-2.7,2.7,8.2)])
    Bz=lambda P_,n=12: [tuple(sum(math.comb(3,i)*(1-t)**(3-i)*t**i*np.array(p) for i,p in enumerate(P_))) for t in np.linspace(0,1,n)]
    lo=Bz([(-488.2,20.6),(-487.,10.),(-473.,7.0),(-453.5,5.2)]); hi=Bz([(-474.6,22.2),(-474.,15.4),(-466.,14.6),(-456.5,13.4)]); w=12.4
    side=ext(lo+hi[::-1],.34,'y'); dp=U([strip(lo,.34,w),strip(hi,.34,w)]+[side.translate((0,k*(w-.34)/2,0)) for k in sgn]); S.add('scoop dipper','steel',dp,tag='scaled'); lip=(box(1.8,w+.5,.5,.1).rotate((0,5,0)).translate((-454.,0,5.05))+U([box(1.5,.5,8.6,.1).rotate((0,-20,0)).translate((-455.2,k*(w/2+.1),9.3)) for k in sgn])+box(1.4,w+.5,.5,.1,at=(-457.,0,13.6)))-dp; S.add('dipper mouth lip','forged',lip)
    lm=np.array(lo); lt=np.gradient(lm,axis=0); lt/=np.linalg.norm(lt,axis=1)[:,None]; le=lm+np.c_[-lt[:,1],lt[:,0]]*.75       # middle line of the edge angles: .75 in square off the bottom sheet all along (assumed)
    rb=[]; rs=[]
    for k in sgn:
        rb+=[face(lo[i][0]+.45,k*(w/2+.345),lo[i][1]+.95,(0,k,0)) for i in range(4,11)]; rs+=[face(x,k*(w/2+.445),z-1.5,(0,k,0)) for x,z in((-471.6,13.84),(-468.,12.36),(-464.5,10.93))]
    S.add('dipper rivet','steel',rv(.45,.685),rb); S.add('dipper rivet','steel',rv(.45,.785),rs); S.add('dipper rivet','steel',rv(.45,1.2),[face(lo[i][0]+.45,k*7.055,lo[i][1]+.95,(0,k,0)) for i in(2,3) for k in sgn]); S.add('dipper edge angle','steel',U([strip(le,1.1,.35).translate((0,k*(w/2+.17),0)) for k in sgn])-lip); S.add('dipper side bar','steel',U([strip([hi[1],(-472,14.),(-461.,9.5)],1.6,.45).translate((0,k*(w/2+.22),-1.5)) for k in sgn]))
    # fulcrum brackets from the centre sills, trunnions
    T_=(-487.,20.6); br=ext(outline([(-496.,27.48),(-478.,27.48),(-481.,24.6,2),(-484.6,20.2,2.4),(-487.4,18.2,2.4),(-490.2,20.4,2),(-493.,24.6,2)]),1.1,'y',[(T_[0],T_[1],1.9)],c=.1)+box(18,4.2,.75,.08,at=(-487.,1.7,27.125)); S.add('scoop fulcrum bracket','cast',br,[P(0,8.4+.2,0),np.diag([1.,-1,1,1])@P(0,8.6,0)]); S.add('scoop trunnion','turned',cyl(1.86,3.1,'y')+cyl(2.9,.5,'y',at=(0,1.6,0)),[P(T_[0],7.9,T_[1]),P(T_[0],-7.9,T_[1],rz=180)]); S.add('trunnion plate','forged',ext(outline([(-2.6,-2.8),(2.8,-2.4),(6.5,-6.2),(5.,-7.),(-1.6,-4.6)],.6),.5,'y')-cyl(1.9,3,'y',c=0),[P(T_[0],k*6.8,T_[1]) for k in sgn]); S.bolts('fulcrum bracket bolt',.75,[face(x,k*11.65,26.75,(0,0,-1)) for x in(-494.4,-490,-484,-479.6) for k in sgn],1.25)
    # operating shaft under the cross-bearer, arms, links, balance springs
    sx,sz=-455.5,22.4; S.add('scoop operating shaft','forged',cyl(2.75,54.,'y',at=(sx,-14.6,sz)),tag='scaled'); sb=(ext([(-12.,31.45),(1.4,31.45),(1.4,30.7),(1.2,29.6),(2.2,22.4),(1.6,20.6),(0,20.),(-1.6,20.6),(-2.2,22.4),(-5.4,29.6),(-12.,30.7)],1.2,'y')+cyl(4.6,2.6,'y',at=(0,0,sz))+box(13.4,3.2,1.31,.08,at=(-5.3,0,31.335)))
    S.add('scoop shaft support','cast',sb-cyl(2.8,9,'y',c=0,at=(0,0,sz)),P(sx,-37.25,0),tag='printed'); s2=(ext([(-10.,26.95),(1.4,26.95),(1.8,24.4),(2.2,22.4),(1.6,20.6),(0,20.),(-1.6,20.6),(-2.2,22.4),(-4.4,25.2),(-10.,26.2)],1.2,'y')+cyl(4.6,2.6,'y',at=(0,0,sz))+box(11.4,4.6,.64,.08,at=(-4.3,0,26.67)))-cyl(2.8,9,'y',c=0,at=(0,0,sz)); S.add('scoop shaft support','cast',s2,[P(sx,y,0) for y in(-10.25,10.4)],tag='printed'); S.bolts('shaft support bolt',.75,[face(sx+u,-37.25+j*.9,30.68,(0,0,-1)) for u in(-10.6,-7.4) for j in sgn],1.81); S.bolts('shaft support bolt',.75,[face(sx+u,k*11.62,26.35,(0,0,-1)) for u in(-6.25,-3.1) for k in sgn],1.62)
    S.add('bearing cap grease cup','brass',cyl(.8,.9)+cyl(.5,.5,at=(0,0,.6)),[face(sx+2.3,-37.25,sz+1.0,(.9,0,.4))@P(0,0,.24)]); en=np.array((-463.,12.0)); a1=np.array((-464.4,20.4)); arm=ext(bar((sx,sz),tuple(a1),2.3,1.25),1.2,'y')-cyl(2.76,9,'y',c=0,at=(sx,0,sz))-cyl(1.05,9,'y',c=0,at=(a1[0],0,a1[1])); S.add('scoop crank arm','forged',arm,[P(0,k*8.1,0) for k in sgn]); S.add('arm key','steel',box(.6,1.6,.5,.04),[P(sx,k*8.1,sz+1.5) for k in sgn]); lk=ext(bar(tuple(a1),tuple(en),1.2,1.2),.8,'y')-U([cyl(1.05,9,'y',c=0,at=(p[0],0,p[1])) for p in(a1,en)]); S.add('dipper link','forged',lk,[P(0,k*7.05,0) for k in sgn]); S.add('dipper link pin','turned',cyl(1.0,3.,'y',at=(0,-.2,0))+cyl(1.6,.35,'y',at=(0,1.2,0)),[P(a1[0],k*7.8,a1[1],rz=0 if k>0 else 180) for k in sgn]+[P(en[0],k*7.0,en[1],rz=0 if k>0 else 180) for k in sgn]); S.add('dipper link cotter','steel',cotter(.14,1.4),[P(a1[0],k*6.42,a1[1],rz=90) for k in sgn])
    hs=[P(-468.5,k*11.4,0) for k in sgn]; S.add('dipper balance spring','forged',coil(2.6,.42,9,9.0,12),[h@P(0,0,14.4) for h in hs]); S.add('balance spring rod','steel',cyl(.85,14.3,at=(0,0,19.85)),hs); S.add('balance spring washer','steel',tube(3.2,.9,.35),[h@P(0,0,z) for h in hs for z in(14.2,23.6)]); S.add('balance spring nut','steel',nut(.85),[h@P(0,0,13.95,180) for h in hs]+[h@P(0,0,23.8) for h in hs]); S.add('balance spring lug','forged',box(2.6,6.05,.7,.12,at=(0,.375,0))-cyl(.9,3,c=0,at=(0,2.5,0)),[P(-468.5,8.9,12.7),P(-468.5,-8.9,12.7,rz=180)])
    # air cylinder on the near side, its arm and rod, two pipes. The whole scoop is made 12 in further forward than it stands
    cy=-31.; cz=28.6; C=P(-501.,cy,cz); cy_=rev([(0,-9.),(3.6,-9.),(5.2,-8.6),(5.2,-7.8),(4.45,-7.6),(4.3,-1),(4.3,6.8),(5.2,7.),(5.2,8.6),(2.6,8.8),(2.3,11.4),(.81,11.4),(.81,8.0),(3.9,8.0),(3.9,-8.2),(0,-8.2)],'x')+U([cyl(1.7,1.,c=.1,at=(q,0,4.6)) for q in(-6.6,5.8)])-U([cyl(.6,3,c=0,at=(q,0,4.6)) for q in(-6.6,5.8)]+[cyl(.84,1.,c=0,at=(q,0,5.)) for q in(-6.6,5.8)]); S.add('scoop air cylinder','paint_black',cy_^box(16.,30,30,0).translate((-.2,0,0)),C,tag='scaled'); S.add('scoop cylinder head, back','paint_black',cy_^box(9,30,30,0).translate((-8.204-4.5,0,0)),C,tag='scaled'); S.add('scoop cylinder head, front','paint_black',cy_^box(9,30,30,0).translate((7.804+4.5,0,0)),C,tag='scaled'); S.add('scoop air piston','cast',rev([(.8,-7.4),(3.88,-7.4),(3.88,-6.1),(.8,-6.1)],'x'),C); S.studs('scoop cylinder head bolt',.5,[C@face(-8.7,4.75*math.cos(a),4.75*math.sin(a),(-1,0,0)) for a in np.arange(8)*PI/4+.3]+[C@face(8.6,4.75*math.cos(a),4.75*math.sin(a),(1,0,0)) for a in np.arange(8)*PI/4+.3],both=False)
    S.add('scoop cylinder bracket','cast',U([box(1.0,9.6,9.,.1,at=(k*5.4,0,4.4)) for k in sgn]+[box(13,9.6,.6,.08,at=(0,0,8.6))])-cyl(8.8,40,'x',c=0),C); S.add('scoop cylinder bracket bolt','steel',head(.75)+shank(.75,1.2),[C@face(k*3.2,j*3.4,8.3,(0,0,-1)) for k in sgn for j in sgn]); a2=np.array((-459.3,28.6)); S.add('scoop piston rod','turned',cyl(1.6,43.6,'x',at=(-486.6,cy,cz))); S.add('piston rod jaw','forged',jaw(4.6,1.25,1.05,2.8),P(a2[0],cy,a2[1])); S.add('scoop rod pin','turned',cyl(1.0,3.6,'y')+cyl(1.6,.3,'y',at=(0,1.8,0)),P(a2[0],cy,a2[1])); S.add('scoop rod pin cotter','steel',cotter(.14,1.4),P(a2[0],cy-1.65,a2[1],rz=90)); S.add('long operating arm','forged',ext(bar((sx,sz),tuple(a2),2.4,1.2),1.15,'y')-cyl(2.76,9,'y',c=0,at=(sx,0,sz))-cyl(1.04,9,'y',c=0,at=(a2[0],0,a2[1])),P(0,cy,0)); S.add('arm key','steel',box(.6,1.6,.5,.04),P(sx,cy,sz+1.5))
    for i,(x0,x1) in enumerate(((-507.6,-512.6),(-495.2,-491.))): S.add('scoop air pipe','paint_black',tubing([(x0,cy,cz+4.51),(x0,cy,cz+6.6),(x1,cy,cz+6.6),(x1,-22.5,cz+6.6),(x1,-20.4,35.6),(-333.8,-20.4,35.6),(-333.8,36.1,35.6),(-333.8,36.1,41.4)] if i==0 else [(x0,cy,cz+4.51),(x0,cy,cz+6.),(x0,-24.,cz+6.4),(x0+2,-22.,35.8),(-330.8,-22.,35.6),(-330.8,36.1,35.6),(-330.8,36.1,41.4)],.84,.11,1.4,8)); S.add('scoop air pipe union','brass',hexx(1.5,1.1,.86),[P(-436.-3*i,-20.4-1.6*i,35.7),fx((-333.8+3*i,24.,35.6),(0,1,0)),fx((-333.8+3*i,36.1,41.5),(0,0,1),(1,0,0))]); S.add('pipe collar on the deck','cast',tube(2.4,.86,.4),P(-333.8+3*i,36.1,DZ+.2))
    S.dx=0.
def tools():
    # rerailing frogs on hooks under the far side sill, engine to tender safety chains
    fr=ext([(-13,0),(13,0),(13,.8),(9,1.6),(3,5.2),(-3,5.2),(-9,1.6),(-13,.8)],7.4,'y',c=.1)-box(9,1.6,9,0,at=(0,0,4.8))-ext([(-7,-1),(7,-1),(3,1.8),(-3,1.8)],5.4,'y')+U([box(1.2,7.0,.6,.06,at=(k*x,0,z)) for k in sgn for x,z in((10.6,1.4),(7.4,2.9),(5.0,4.3))]); F_=[P(-533.,k*51.1,22.495,rx=-k*78) for k in sgn]; S.add('rerailing frog','cast',fr,F_); S.add('frog hook','forged',pipe([(0,0,4.),(0,0,-6.35),(0,-5.3,-6.35),(0,-5.3,-4.95)],.8,1.0,8),[P(-533.+k*8,j*55.8,24.9,rz=0 if j>0 else 180) for j in sgn for k in sgn]); S.add('frog hook nut','steel',nut(.75),[P(-533.+k*8,j*55.8,28.05) for j in sgn for k in sgn])
    S.dz=0.; a=np.array((-297.2-S.tx,26.,43.)); b=np.array((-309.4,26.,40.6+UP)); eb=tube(2.5,1.5,.5,'y')
    S.add('engine safety chain link','steel',chainlink(2.6,.5),links(a,.75,b,.75,2.6,.5,4.4,(0,1,0),(0,1,0)),both=True); S.add('safety chain eye bolt','forged',U([eb,cyl(1.0,3.9,'x',at=(2.8,0,0))]),P(*a),both=True); S.add('safety chain eye bolt','forged',U([eb,cyl(1.0,3.8,'x',at=(-2.8,0,0))]),P(*b),both=True); S.add('safety chain eye nut','steel',nut(1.),face(-312.03,b[1],b[2],(-1,0,0)),both=True)
    S.dz=UP
    # screw jack stowed on the deck between the water legs, under the fireman's platform, held by two clamps and a chain, its bar in clips beside it (place assumed)
    J=P(-340.9,-8.5,38.); S.add('screw jack body','cast',rev([(0,0),(4.3,0),(4.4,.3),(4.3,.9),(3.3,1.5),(2.3,9.6),(2.5,10.),(2.5,11.2),(2.2,11.5),(1.215,11.5),(1.215,3),(0,3)],n=32)+U([ext([(2.6,.8),(4.0,.8),(2.6,4.4)],.5,'y').rotate((0,0,a)) for a in range(45,360,90)])+tube(1.6,.7,.25,'x',at=(0,3.8,10.6))+box(.25,.9,.6,0,at=(0,2.75,10.6)),J,cut=False)
    S.add('jack screw','turned',rev([(0,4.),(1.0,4.)]+[(r,z) for i in range(12) for r,z in((1.2,10.+.42*i),(1.0,10.21+.42*i))]+[(1.0,15.2),(0,15.2)],n=20),J,cut=False); S.add('jack head','forged',(rev([(0,15.),(1.7,15.),(1.85,15.3),(1.85,17.),(1.5,17.3),(1.3,17.35),(1.3,18.),(0,18.)],n=24)-cyl(.95,9,'x',c=0,at=(0,0,16.2))-cyl(.95,9,'y',c=0,at=(0,0,16.2))),J@P(rz=25),cut=False); S.add('jack swivel cap','cast',rev([(0,18.),(1.9,18.),(2.1,18.3),(2.1,18.9),(1.8,19.),(1.5,18.8),(0,18.8)],n=24),J,cut=False)
    S.add('jack clamp','forged',U([box(1.4,2.6,.4,.06,at=(0,5.4,1.12)),box(1.4,.5,1.1,.06,at=(0,6.4,.55))]),[J@P(rz=r) for r in(0,180)],cut=False); S.add('jack clamp bolt','steel',head(.625)+shank(.625,1.6),[J@P(rz=r)@P(0,5.6,1.3) for r in(0,180)],cut=False)
    S.add('jack bar','forged',pipe([(0,-13,0),(0,0,0),(0,13,0)],.85,0,10),P(-327.2,-11.,38.98),cut=False); S.add('jack bar clip','steel',box(1.6,.9,.5,.05,at=(0,0,-1.0))+pipe([(-.62,0,-.9),(-.62,0,.6),(.62,0,.6),(.62,0,-.9)],.3,.4,6),[P(-327.2,-11+k*9,39.26) for k in sgn],cut=False)
    S.add('jack chain link','steel',chainlink(1.2,.2),links((-340.82,-4.6,48.6),.3,(-343.6,-1.6,38.6),.3,1.2,.2,.5,(1,0,0),(1,0,0)),cut=False); S.add('jack chain eye','steel',tube(1.1,.6,.25,'x')+cyl(.3,1.,at=(0,0,-.8)),P(-343.6,-1.6,38.6),cut=False)

def roomy(S,A,others,r,z0,l):
    "leave out every rivet A below which one of the others leaves no room for the holder-up: a round space of radius r from z0 to l under its place"
    O=[(p,T) for p in S.p if any(fnmatch.fnmatchcase(p['name'],o) for o in others) for T in p['T']]; Z=[]
    for p,T in O: W=p['V']@T[:3,:3].T+T[:3,3]; Z.append((W.min(0),W.max(0)))
    for p in S.p:
        if p['name']!=A: continue
        keep=[]
        for T in p['T']:
            c=M.cylinder(l-z0,r,r,32).translate((float(T[0,3]),float(T[1,3]),float(T[2,3])-l)); b=c.bounding_box(); ok=True
            for (q,U_),(lo,hi) in zip(O,Z):
                if ok and (lo<b[3:]).all() and (hi>b[:3]).all(): V=q['V']@U_[:3,:3].T+U_[:3,3]; F=q['F'] if np.linalg.det(U_[:3,:3])>0 else q['F'][:,::-1]; ok=(M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=F.astype(np.uint32)))^c).volume()<.002
            keep.append(ok)
        print(f'{A}: {len(keep)-sum(keep)} of {len(keep)} left out, no room for the holder-up'); p['T']=p['T'][np.array(keep)]
def fit():
    "what is let into what (letin.py): plates and angles coped where they meet, keyways, straps and hoses that take the form of what they hold; then the seats of nuts and heads"
    drop(S,'deck rivet',['corner angle*','corner gusset','* diaphragm','diaphragm rivet','diagonal brace','gusset rivet'])
    roomy(S,'deck rivet',['corner angle*','corner gusset','* diaphragm','diaphragm rivet','diagonal brace','gusset rivet','stop strap rivet','safety bar bracket'],.985,1.,4.)
    give(S,[('deck plate','body chain eye bolt'),('diagonal brace','end channel'),('diagonal brace','side sill, 10 in channel'),('diagonal brace','gusset rivet'),('corner angle','side sill, 10 in channel'),('corner angle','end channel'),('* diaphragm','centre sill, 10 in channel'),('* diaphragm','side sill, 10 in channel'),('* diaphragm','scoop air pipe',.05),('* diaphragm','third pipe of the tender',.05),('end sill brace','end sill angle'),('end sill brace','*rivet',.03),('end sill angle','safety chain eye bolt',.02),('end sill angle','body chain eye bolt',.02),
      ('scoop crank arm','arm key'),('long operating arm','arm key'),('scoop operating shaft','arm key'),('scoop cylinder bracket','scoop air cylinder'),('scoop cylinder bracket','scoop air pipe',.06),('journal box','oily waste'),('dead cylinder lever','pressure head',.05),('hose clamp','hose coupling (gladhand)'),('scoop shaft support','cover plate rivet',.03),('dipper edge angle','scoop trunnion'),('dipper edge angle','dipper side bar'),('dipper side bar','dipper rivet'),('spring plank seat','spring plank'),('body bolster filling casting','body centre plate rivet',.02),
      ('brake beam','brake hanger pin',.03),('brake beam strut','brake beam truss rod'),('lifting staple','truck side frame'),('truck safety chain eye','truck side frame'),('journal box','spring yoke',.02),('hand brake sheave','hand brake chain link'),('hand brake shaft','hand brake chain link'),('hand brake rod','sheave fork'),('hand brake pawl','hand brake ratchet'),('slack adjuster pawl','slack adjuster ratchet nut'),
      ('auxiliary reservoir','reservoir drain cock body'),('rear step post','bearing bolt',.02),('jack clamp','screw jack body'),('jack bar clip','jack bar'),('deck plate','jack chain eye',.01),('end valve handle','end valve stem'),('steam heat end valve','end valve stem'),('uncoupling rod bearing','rear platform tread plate'),
      ('*hose','hose nipple'),('*hose','hose coupling (gladhand)'),('steam heat hose','steam hose coupler'),('*hose','hose spiral wire'),('hose clamp','*hose'),('truss rod nut','brake beam truss rod'),('frog hook nut','frog hook'),
      ('feed hose','tender suction pipe'),('suction pipe flange ring','tender suction pipe'),('truck side frame','liner rivet'),('tender steam heat pipe','cut-out cock key'),('hose nipple','cut-out cock key'),('hand brake lever clevis','live cylinder lever',.01),('hand brake lever clevis','hand brake lever pin'),('front pipe carrier','third pipe clip'),('front pipe carrier','tender steam heat pipe'),
      ('diagonal brace','scoop air pipe',.04),('scoop air pipe union','scoop air pipe'),('* diaphragm','* cover plate'),('safety bar bracket','centre sill, 10 in channel'),('lever carrier','centre sill, 10 in channel'),('lever carrier','scoop fulcrum bracket'),('scoop shaft support','bearing cap grease cup',.02),
      # links bear on eyes and on each other with worn flats
      ('truck safety chain eye','truck safety chain link'),('body chain eye bolt','truck safety chain link'),('chain eye bolt','hand brake chain link'),('hand brake lever clevis','hand brake chain link'),('hand brake rod','hand brake chain link'),('safety chain eye bolt','engine safety chain link'),('jack chain eye','jack chain link'),('uncoupling arm','uncoupling chain link'),('lock lifter eye','uncoupling chain link'),('knuckle lock','lock lifter eye'),
      ('truck safety chain link','truck safety chain link'),('hand brake chain link','hand brake chain link'),('engine safety chain link','engine safety chain link')],quiet=False)
    relieve(S,['rear step post'],['tender/back sheet rivet'],(1,0,0)); spot(S)
GROUPS=[sideframe,journalbox,bolster,wheels,truckbrakes,body(underframe),body(ends),draft,drawgear,body(middle),body(handbrake),pipes,body(third),body(feed),chains,body(scoop),body(tools)]
if __name__=='__main__':
    import sys
    for g in GROUPS:
        if len(sys.argv)<2 or g.__name__ in sys.argv[1:]: g()
    if len(sys.argv)>1: S.name='zz_tendertrucks_test'
    else: fit()
    S.save()
