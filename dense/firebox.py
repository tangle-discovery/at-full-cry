"""firebox: everything inside the boiler except throttle and dry pipe, and all that hangs under the firebox.
JOINTS   (x forward, y left, z up, inches; origin and lanes as in layout.py)
- Back head: flat outer face x=-261.9+.2567*(z-69), flanged edge of 4 in radius. Holes in it, agreed with backhead: door 19.2 x 18.8, corners 6, centre z 100.7; washouts 2.3 dia at (y,z) (-+39,75) (-+15,74) (-+34,143) (-+14,131); arch tubes 3.2 dia at (-+9 and -+26, 122); throttle rod 2.6 at (0,150); feed pipe 3.1 at (0,142). Plugs, stuffing box, door frame and double check valve are theirs. Their steam turret pipe, 2.96 od, comes through a 3.0 hole in my roof sheet at (-203,0) and ends open at z 158.1.
- Shakers: my post tails come down through the deck from their links at (-274.65, -+17 and -+24, 70.7) to rods at z 63. Dampers: my links pin into the .5 holes of their rods at (-264.16,-22,70.64) front and (-263.82,-25.6,72.0) back.
- Feed pipe inside the boiler, 3.0 od, 2.5 bore: from (-243.2,0,142) along y=0, 2.6 under the throttle rod's axis z=157+(x+56)*.0385, to boiler at (-80,0,152.6), square end; the union nut is theirs.
- Boiler: barrel ahead of x=-81.8 is theirs; the lower half of the dome course, x -117.5 to -4.5, is mine, in one piece with the throat sheet; boiler.lower_half() draws and drills its round part. Front tube sheet flange on the axis z=117.6875, 104 rivets through the front ring, outer heads on r 40.25 at x=149.7, first at angle 0. Side washout plugs are theirs, the two at x=-250, z=76 mine. Dry pipe centre z 146.69, bore of the ring in the front sheet 9.1. Their blow-off cocks: 1.9 openings along x in the outer throat sheet at (y,z) (-+37,64.5), the stay there left out. Their safety valve saddle stands on my roof over x -112 to -98.4, |y| 3.6: steam openings 3.4 dia at x -108.4 and -102.1, no stays there.
- Smokebox: superheater header x 149.9 to 166 inside the shell radius 39.25; two steam pipe faces 11.5 dia, bore 7, normal +x at (166,-+16,146.7). Elements stay behind x=168.4 and above z=105.
- Frame: pan ends at x=-134.2, clear of the front expansion pad; front hopper inside |y| 15.5; pan bottom raised over the cab brackets at x=-244. Through the rear expansion plate (x -260.6) go the shaker rods at y -+17, -+24, z 63 and the front damper rod at y=-29.2, z 57.
- Trailing truck: back hopper top x -234.2 to -213.2, foot x -231.4 to -215.4, behind the axle at x=-207; doors hang to about z 20 (back) and 17 (front) when open.
- Brakes: hopper hinge pins end at |y| 13.1; nothing of mine at |y| 15.8 to 17 below z 40.
- Jacket: wrapper outside is the Belpaire section of cad/src/boiler.py; stay heads and caps stand less than 1.6 proud, jacket is 1.75 out. Below z 89 and, in the cab, behind x=-230 the sheet is bare and black.
SIZES AND WHERE THEY COME FROM   (page notes are in LOOK.md; RAG = Railway Age Gazette, Mechanical Edition, July 1914, pp. 344-345; LD = Locomotive Dictionary 1916)
- Printed, RAG: box lengths, slopes, roof and crown radii (layout.J['boiler_K4s']); plates: wrapper and crown 3/8, side sheets 5/16, tube sheets 1/2; mud ring 5 wide; 237 tubes of 2 1/4 and 40 flues of 5 1/2, 19 ft; dry pipe height; brick arch on tubes ("Security").
- Measured on the printed front tube sheet, RAG p. 345, within .15: the centre of every tube.
- Scaled from drawings: crown stays 4 1/2 apart in 32 rows (RAG p. 344); side stays 4 to 4 1/4 apart, three rows of capped stays along the shoulder with two rivet rows between (LD, D244); mud ring rivets in two staggered rows (LD, D262).
- Printed, LD p. 264, figs. 228-230, this railroad's own stays, for no engine by name: common staybolt 1 in over the thread, 12 to the inch, body 57/64, that is the root of the thread; tell-tale hole 3/16, 1 1/4 deep; flexible staybolt 1 in over the thread, body 7/8; expansion stay 1 in, 12 threads, cap 2 15/16.
- Printed for the K4s, Engineering, 18 August 1916, p. 147: "7/8-in. iron screwed stays". So the thread is 7/8 here, and the body, at the root of 12 threads as on fig. 230, .77.
- Assumed, no source found: bar pitch and finger shape of the grate, linkage of shakers and dampers, hopper shape, doors, latches and slides, coring of the header, element clamps and supports, number and length of braces, course of the feed pipe, depth and colour of the fire, scale, soot and ash.
"""
from kit import *
import layout as L, random
from scipy.interpolate import CubicSpline,PchipInterpolator
S=Sub('firebox'); B=L.J['boiler_K4s']; rnd=random.Random(1737); nr=np.random.default_rng(1737)
BZ,SZ=121.,117.6875; XB,XF=-80.,148.; R0,R1=-238.75,-81.8125; K0,K1=-261.75,-125.375   # roof ends, mud ring ends
sl=-12/136.375; zt=lambda x: 69+sl*(x-K0)              # underside of the mud ring
bx=lambda z: -261.9+.2567*(z-69)                        # back head, outside
fxo=lambda z: -82.4+(z-111.8)/1.17; fzo=lambda x: 111.8+1.17*(x+82.4)      # outer throat plane
fxi=lambda z: -88.3+(z-116.)/1.18; fzi=lambda x: 116+1.18*(x+88.3)         # inner throat plane
U_=m3.OpType.Add
def uni(l): return M.batch_boolean(list(l),U_)
def mesh(V,F): return M(m3.Mesh(vert_properties=np.array(V,np.float32),tri_verts=np.array(F,np.uint32)))
# ------------------------------------------------------------------ sections of the two boxes, (y,z), from the left foot over the top to the right foot
# drawn in boiler.py, which needs it for lagging and jacket
from boiler import box_half as half
_XS=np.linspace(-290,-40,11); _TB={}
def table(k,d):
    q=(k,round(d,4))
    if q not in _TB: _TB[q]=np.array([np.vstack([h,(h*[-1,1])[-2::-1]]) for h in(half(k,x,d) for x in _XS)])
    return _TB[q]
def secv(k,x,d):
    "section points j at their own x[j] (straight between tabled sections)"
    T=table(k,d); t=np.clip((np.asarray(x,float)-_XS[0])/(_XS[1]-_XS[0]),0,len(_XS)-1.001); i=t.astype(int); f=(t-i)[:,None]; j=np.arange(T.shape[1]); return T[i,j]*(1-f)+T[i+1,j]*f
def sec(k,x,d): return secv(k,np.full(table(k,d).shape[1],float(x)),d)
def ys(k,x,z,d=0): "half width at height z"; h=half(k,x,d); return float(np.interp(z,h[:,1],h[:,0]))
def zr(k,x,y,d=0): "height of roof or crown at y"; h=half(k,x,d)[17:]; return float(np.interp(abs(y),h[::-1,0],h[::-1,1]))
N_=len(sec('o',-100,0))
def rings(R_):
    "closed skin through rings of N_ points each (list of (N,3)), ends closed by fans"
    n=len(R_); V=np.vstack(R_+[R_[0].mean(0)[None],R_[-1].mean(0)[None]]); F=[]
    for i in range(n-1):
        for j in range(N_): a,b=i*N_+j,i*N_+(j+1)%N_; F+=[(a,b,b+N_),(a,b+N_,a+N_)]
    for j in range(N_): F+=[(n*N_,(j+1)%N_,j),(n*N_+1,(n-1)*N_+j,(n-1)*N_+(j+1)%N_)]
    s=mesh(V,F); return s if s.volume()>0 else mesh(V,[f[::-1] for f in F])
def loft(k,d,x0=-275.,x1=-60.): return rings([np.c_[np.full(N_,x),sec(k,x,d)] for x in np.linspace(x0,x1,6)])
def body(k,xf,sg,flat,side,r,end):
    "the box of section k, closed by a flat flanged end sheet: xf(z) the sheet's face, sg +1 when the box lies ahead of it; flat: depth of this skin behind the face; side: offset of the skin at the sides; r: corner radius; carried on to x=end"
    def ring(ins,dep):
        x=np.full(N_,xf(100.)); 
        for _ in range(4): Q=secv(k,x,side-ins); x=np.array([xf(z) for z in Q[:,1]])+sg*dep
        return np.c_[x,Q]
    A=[ring(r*(1-math.sin(a)),flat+r*(1-math.cos(a))) for a in np.linspace(0,PI/2,6)]
    A[0]=ring(r,flat); e=np.c_[np.full(N_,end),sec(k,end,side)]; m=[A[-1]*(1-t)+e*t for t in(.33,.66)]
    for q in m: q[:,1:]=secv(k,q[:,0],side)
    return rings(A+m+[e])
def prism(p,y0=-70,y1=70): return ext(p,y1-y0,'y').translate((0,(y0+y1)/2,0))
ring_slab=lambda h: prism([(-280,zt(-280)),(-110,zt(-110)),(-110,zt(-110)+h),(-280,zt(-280)+h)])
above_ring=prism([(-280,zt(-280)+.02),(-60,zt(-60)+.02),(-60,200),(-280,200)])
def strip(xf,a,b,z0=30,z1=175): "slab between depths a and b from a sloping face"; return prism([(xf(z0)+a,z0),(xf(z1)+a,z1),(xf(z1)+b,z1),(xf(z0)+b,z0)])
def cylx(r,x0,x1,y,z,n=96): return cyl(2*r,x1-x0,'x',c=0,n=n).translate(((x0+x1)/2,y,z))
# ================================================================== the outer shell
RO,RI=4.,3.
# Thickness of the sheets, RAG July 1914 p. 344 (archive.org sim_railway-locomotives-and-cars_1914-07_88_7, leaf n5): printed 3/8 roof, crown, back head, door sheet; 5/16 inner side; 1/2 chamber floor and back tube sheet; 1 the dome course, whose lower
# half is one piece with the throat sheet (p. 345): its slope is drawn as wide as the course. The fire side stands where the print gives the inside, 126 by 80: back head, crown, door and chamber grow to the water, the throat's foot outward from the ring, its slope to the water
TB_,TD,TK,TT,TI=.375,.375,.375,1.,.5; HX=1.0325                          # back head, door, crown, throat, inner throat and chamber; HX: a skin square to the back head, measured along x
KO=K1+TT                                                                # 11 ft 4 3/8 of the print ends at the ring: the throat sheet stands ahead of it
Ao=body('o',bx,1,0,0,RO,-60.); Aoi=body('o',bx,1,TB_*HX,-.375,RO-TB_,-60.)
def front(k,xf,xv,flat,side,r,foot=None): return body(k,xf,-1,flat,side,r,-280.)+body(k,lambda z:xv,-1,flat if foot is None else foot,side,r,-280.)
# the front member of the mud ring dips 5 in in the middle (Engineering 1916, plate XIV, fig. 14, scaled): its underside flat to 12.9 in off the middle and up again at 23.6, its top 12.0 and 21.9; both sheets go down with it
def dipped(h,dz,a,b): return above_h(h)+M.hull_points(np.array([(x,y,zt(x)+h+z) for x in(-137.,-118.) for y,z in((-b,0),(-a,-dz),(a,-dz),(b,0),(-b,6),(b,6))]))
above_h=lambda h: prism([(-280,zt(-280)+h),(-60,zt(-60)+h),(-60,200),(-280,200)])
dip=lambda y,dz=4.75: -dz*min(1.,max(0.,(22.8-abs(y))/10.3))          # middle of the ring
Fo=front('o',fxo,KO,0,0,RO)
bh=(body('o',bx,1,0,-.385,RO,-60.)-body('o',bx,1,TB_*HX,-.385-TB_,RO-TB_,-60.))^strip(bx,-5,RO+3.6)^above_ring
wrap=(loft('o',0)-loft('o',-.375))^strip(bx,RO+.35,400)^above_ring^box(300,200,300,0,at=(R1-150,0,100))
tail=cylx(44.5,-117.5,R1,0,BZ)-cylx(43.5,-125,-70,0,BZ); below=prism([(fxo(20),20),(fxo(140),140),(20,140),(20,20)]); tail=tail^below
wrap=wrap^prism([(fxo(20)-RO*1.35,20),(fxo(180)-RO*1.35,180),(-300,180),(-300,20)])+(((loft('o',0)-loft('o',-.375))^prism([(fxo(113),113),(fxo(180),180),(-300,180),(-300,113)])^strip(bx,RO+.35,400))^box(300,200,300,0,at=(R1-150,0,100)))
thr=(front('o',fxo,KO,0,-.385,RO)-front('o',fxo,KO,TT*1.316,-.385-TT,RO-TT,TT))^dipped(.02,5.,12.9,23.6)
clipT=prism([(fxo(20)-RO*1.3-4.5,20),(fxo(150)-RO*1.3-4.5,150),(20,150),(20,20)]); thr=(thr^clipT^box(300,200,200,0,at=(R1-150,0,12.2)))-cylx(43.49,-118,-70,0,BZ); import boiler as BO
thr=thr+tail+(BO.lower_half()-(front('o',fxo,KO,TT*1.316,-.385-TT,RO-TT,TT)^box(20,200,10,0,at=(-95.9,0,108.))))          # one flanged piece: "the lower half of the dome course is flanged in one piece with the throat sheet" (RAG July 1914, p. 345)
# ------------------------------------------------------------------ the inner box
Fd=TB_+4.5625+TD                                                         # 126 in between the fire sides leave 4 9/16 for the ring at the back and in front; at the sides 5 in is printed
def zone(a,b,x0=-300.,x1=0.): return prism([(x0,a(x0)),(x1,a(x1)),(x1,b(x1)),(x0,b(x0))])
# Rows of side stays, fig. 13 (20.2 dots to the inch): the top one 11.6 above the axis at x -237, rising forward; 3.7 apart behind, 3.9 in front. They stand square to the sheets, so the inner end is lower (figs. 12 and 14)
LAP=[]
def rowz(k,x): return 132.6+.04*(x+237.)-k*(3.72+.0012*(x+237.))
def rowin(k,x):
    z=rowz(k,x); f=min(1.,max(0.,(x+237.)/151.))
    if k==1 and LAP: q=float(LAP[0](x)); return q-1.75 if x<-180 else q          # clear below the lap of the crown sheet behind, through the middle of the lap in front, never through its edge
    return z-(ys('o',x,z-1.5)-ys('o',x,z+1.5))/3*5.3-f*{0:1.7,1:.5}.get(k,0.)
_zl=[(x,min((rowin(0,x)+rowin(1,x))/2,sec('i',x,0)[16,1]-.3)) for x in np.linspace(-250,-60,12)]
ZL=lambda x: np.interp(x,*zip(*_zl)); LAP.append(ZL)          # where the crown sheet laps over the side sheets, below the turn of the corner: between the two upper rows of stays (fig. 12)
_zx=np.linspace(-250,-60,24); zonec=lambda a,b: prism([(-300.,a(-300.)),*[(x,a(x)) for x in _zx],(0.,a(0.)),(0.,b(0.)),*[(x,b(x)) for x in _zx[::-1]],(-300.,b(-300.))])          # a band that follows the curve of the lap
def boxed(q): q=q^strip(bx,Fd+RI+.1,400)^box(300,200,300,0,at=(XB+.2-150,0,100)); return (q^above_ring^prism([(fxi(20)-RI*1.3,20),(fxi(180)-RI*1.3,180),(-300,180),(-300,20)]))+(q^prism([(fxi(121),121),(fxi(180),180),(-300,180),(-300,121)]))
sk=lambda a,b: loft('i',b)-loft('i',a)
crown=boxed((sk(0,TK)^zonec(lambda x: ZL(x)+.9,lambda x: 300.))+(sk(.32,.32+TK)^zonec(lambda x: ZL(x)-1.1,lambda x: ZL(x)+1.25))); side=boxed(sk(0,.3125)^zonec(lambda x: -50.,lambda x: ZL(x)+.88))
door=(body('i',bx,1,Fd-TD*HX,-.01,RI,-60.)-body('i',bx,1,Fd,-.01-TD,RI-TD,-60.))^strip(bx,0,Fd+RI+3.)^above_ring
def C(d,x0=-121.,x1=XB): return cylx(39+d,x0,x1,0,120)^box(200,100,100,0,at=(-100,0,85.25-d+50))
xvi=K1-4.5625-TI
Fi=front('i',fxi,xvi,0,0,RI)
thi=(front('i',fxi,xvi,-TI*1.311,-.01,RI,-TI)-front('i',fxi,xvi,0,-.01-TI,RI-.0))^dipped(.02,5.,12.9,23.6)^prism([(fxi(20)-RI*1.3-3.4,20),(fxi(150)-RI*1.3-3.4,150),(20,150),(20,20)])
thi=(thi^box(300,200,200,0,at=(XB-150,0,24.)))-C(.0,-125,-70)
cc=(C(TI,-119)-C(0,-130,-60))^prism([(fxi(20)-.2,20),(fxi(121)-.2,121),(20,121),(20,20)])
Ch=lambda d:(loft('i',d)^prism([(fxi(121)-60,121.),(20,121.),(20,180),(fxi(121)-60,180)]))+(C(d,-121,-60)^box(200,200,100,0,at=(-100,0,121.5-50)))
# back tube sheet: flanged back into the box under the crown
T2=[(y,z) for y,z in B['tubes_half']]if isinstance(B['tubes_half'],list) else [(y,z) for y,z in B['tubes_half']['v']]
val=lambda v: v['v'] if isinstance(v,dict) else v
FC,FR=val(B['flue_cols']),val(B['flue_rows']); TUB=[(y,SZ+q) for y,q in T2]+[(-y,SZ+q) for y,q in T2 if y>0]; FLU=[(g*c,SZ+r) for r in FR for c in FC for g in(1,-1)]
def holes(x,rt,rf,l=3): return uni([cylx(rt,x-l/2,x+l/2,y,z,16) for y,z in TUB]+[cylx(rf,x-l/2,x+l/2,y,z,24) for y,z in FLU])
bts=((Ch(-.01)-Ch(-.5))^box(3.75,120,120,0,at=(XB-.25-1.7+.0,0,120)))+(Ch(-.01)^box(.5,120,120,0,at=(XB,0,120))); bts=bts-holes(XB,1.125,2.365)
ZF=117.6875; RF=39.245; fts=(cylx(RF,XF-.25,XF+3.5,0,ZF,360)-cylx(RF-.5,XF+.25,XF+9,0,ZF,360))-holes(XF,1.135,2.76)-cylx(4.75,XF-2,XF+2,0,146.69)
# ------------------------------------------------------------------ mud ring
mr=(body('o',bx,1,TB_*HX+.01,-.395,RO-TB_,-60.)^front('o',fxo,KO,TT*1.316+.01,-.395,RO-TT,TT+.01)^((ring_slab(3.5)^box(200,200,200,0,at=(-237.,0,0)))+((dipped(0.,5.,12.9,23.6)-dipped(3.5,4.5,12.,21.9))^box(40,200,200,0,at=(-117.,0,60.)))))-(body('i',bx,1,Fd-TD*HX-.01,.3225,RI,-60.)^front('i',fxi,xvi,-TI*1.311-.01,.3225,RI,-TI-.01))
# door opening: axis square to the back head
al=math.atan2(23,90.25); nb=np.array((-math.cos(al),0,math.sin(al))); ub=np.array((math.sin(al),0,math.cos(al)))
def onback(y,z,off=0,n=1): "place on the outer face of the back head (or of a sheet off inches ahead of it)"; return face(bx(z)-nb[0]*0+off,y,z,n*nb)
DZ=98.875; DW,DH,DR=20.,13.,6.; Dm=onback(0,DZ); dh=lambda r,a,c: cyl(2*r,c-a,c=0,n=56).translate((0,0,(a+c)/2)).transform(Dm[:3,:4])
# liner inside the back head over the crown, 3/8 in: "the back plate is 3/8 in thick with a liner of the same thickness at the upper part" (Engineering 1916, p. 147); lower edge z 126.1 to 126.6 on both prints, its width across is not shown and assumed
FEED=((22.9,140.),(-22.9,140.)); GAUGE=(139.7,155.3);          # water gauge: heights from fig. 75 of 1 September 1916, thread assumed (backhead)
WBH=((39,75),(-39,75),(15,74),(-15,74),(29,146),(-29,146))
bhl=(strip(bx,TB_*HX+.005,(TB_+.375)*HX)^loft('o',-3.7)^box(60,72.6,29.8,0,at=(-245,0,141.5)))-uni([cylx(1.3,-262,-230,y,z,20) for y,z in WBH if z>120])-uni([cylx(1.6,-262,-230,y,z,24) for y,z in FEED])-cylx(1.35,-262,-230,0,145,20)-uni([cyl(1.35,12,c=0,n=20).transform(onback(-7.8,z)[:3,:4]) for z in GAUGE])
tryc=uni([cyl(1.3,8.,c=0,n=20).transform(face(x,y,z,(-.5,-.8660254,0))[:3,:4]) for x,y,z in((-239.,-33.98,145.8),(-238.86,-33.73,149.4),(-238.46,-33.04,152.9))]+[cyl(.62,8.,c=0,n=14).transform(onback(-10.,154.3)[:3,:4])]); bh,bhl=bh-tryc,bhl-tryc          # three gauge cocks through the bend on the right, and the nipple of the steam gauge: places from backhead
BL=(TB_+.375)*HX+.01                                                       # its inner face, behind the outside of the back head
bh=bh-uni([cyl(3.1,6,'x',c=0,n=24).translate((-243.2,y,z)) for y,z in FEED])-cyl(2.6,8,c=0,n=20).transform(onback(0,145)[:3,:4])-uni([cyl(1.35,8,c=0,n=20).transform(onback(-7.8,z)[:3,:4]) for z in GAUGE])
bh=bh-ext(outline([(-DW/2,-DH/2),(DW/2,-DH/2),(DW/2,DH/2),(-DW/2,DH/2)],DR,6),12).transform(Dm[:3,:4]); door=door-ext(outline([(-DW/2,-DH/2),(DW/2,-DH/2),(DW/2,DH/2),(-DW/2,DH/2)],DR,6),16).transform(Dm[:3,:4])
# ------------------------------------------------------------------ holes for arch tubes, plugs, washouts
# four tubes, 3 in outside, .18 thick: spaces printed on the plan, Engineering 1916, p. 149, fig. 40 (seen from above, so the three stand to the left): 21, 10 1/2, 0 and -21 behind, 14 in apart in front; heights scaled from figs. 12 and 39
AY=(21.,7.,-7.,-21.); AYB=(21.,10.5,0.,-21.); AZ=130.1; TC=Fd*math.cos(al)
nt=np.array((1.17,0,-1.))/math.hypot(1.17,1); zf_=73.5; pt=np.array((fxi(zf_),0,zf_)); a0=(pt-nt*3.)[[0,2]]; a1=np.array((-190.5,110.7)); ad=a1-a0; AL=np.hypot(*ad); ad/=AL; an=np.array((-ad[1],ad[0])); an=an if an[1]>0 else -an
door=door-uni([cyl(3.,4,c=0,n=28).transform((onback(y,AZ)@P(0,0,-TC))[:3,:4]) for y in AYB]); bh=bh-uni([cyl(3.2,6,c=0,n=28).transform(onback(y,AZ)[:3,:4]) for y in AYB]); bhl=bhl-uni([cyl(3.2,6,c=0,n=28).transform(onback(y,AZ)[:3,:4]) for y in AYB])
thr_at=lambda p,y: face(p[0],y,p[2],nt); dgap=abs((fzo(pt[0])-pt[2]))/math.hypot(1.17,1); po=pt+nt*dgap
thc=lambda r,p,l: uni([cyl(2*r,l,c=0,n=20).transform(thr_at(p,y)[:3,:4]) for y in AY]); thi=thi-thc(1.52,pt,3); thr=thr-thc(1.6,po,3)-uni([cylx(.95,-127.,-117.,g*37.,64.5) for g in(1,-1)])      # and the openings of the two blow-off cocks
WO=[]                                                                    # washout openings: (place on the outer surface)
for x,z in((-246,76),(-138,66)):          # fig. 13 shows one at each lower corner of the side; ours stand 5 to 10 in further in
    for g in(1,-1): WO.append(face(x,g*ys('o',x,z),z,(0,g,(ys('o',x,z-1)-ys('o',x,z+1))/2 if z>120 else 0)))
wh=uni([cyl(2.9,3,c=0,n=20).transform(T[:3,:4]) for T in WO]); wrap=wrap-wh-uni([cyl(1.95,8,c=0,n=28).transform(T[:3,:4]) for T in BO.CRN()]); bh=bh-uni([cyl(2.3,3,c=0,n=20).transform(onback(y,z)[:3,:4]) for y,z in WBH])
S.kit(BO.washout(),[face(x,g*(ys('o',x,z)+.345),z,(0,g,0)) for x,z in((-246,76),) for g in(1,-1)],mats={'washout sleeve':'paint_black','washout plug':'paint_black'})      # painted over with the sheet, as everything that shows below the jacket
for m_,on in(('paint_black',True),): S.add('washout seat bushing'+(', painted' if on else ''),m_,tube(3.5,2.0,.34,n=20).translate((0,0,.17))+tube(2.88,2.0,.7,n=20).translate((0,0,-.3)),[T for T in WO if (T[2,3]<89.5)==on])
# ------------------------------------------------------------------ the sheets
mr=mr-thr-bh-thi-side-crown-door-cc; mr=mr-uni([bh.translate((-s_,0,-.04*s_)) for s_ in(.05,.15,.35,.7,1.2,2.,3.)]); crown=crown-door-thi; side=side-door-thi; cc=max((cc-thi).decompose(),key=lambda q:q.volume()); bts=bts-crown-side
for nm,mt,s,t in (('back head sheet','paint_black',bh,'printed'),('throat sheet','paint_black',thr,'printed'),('door sheet','tube',door,'printed'),('inner throat sheet','tube',thi,'scaled'),('combustion chamber sheet','tube',cc,'printed'),('back tube sheet','tube',bts,'printed'),('front tube sheet','tube',fts,'printed'),('mud ring','paint_black',mr,'printed')): S.add(nm,mt,s,tag=t)
S.add('back head liner sheet','forged',bhl,tag='scaled')
ZC1=lambda x: 130.3+.03784*(x+229.5)          # where the lower row of radial stays meets the side sheet
ZR=(lambda x: 139.16+.0422*(x+229.5),lambda x: 147.23+.0401*(x+229.5))      # the two rows of cross stays, from the 33 and 32 dots of the longitudinal section, p. 344; they scatter .3 and .1 in about these lines
zs_=lambda x: (ZR[0](x)+ZR[1](x))/2          # the seam of roof and side sheets, assumed midway between them: the print shows the plate inside it, not the seam
SVO=((-103.,10.),(-103.,-10.)); XTU=-218.6          # valves side by side: Engineering 1916, plate XIV, fig. 11; turret: cab drawing of 1 September 1916, fig. 75
wrap=wrap-uni([cyl(3.4,8,c=0,n=24).translate((x,y,zr('o',x,y))) for x,y in SVO]+[cyl(3.0,8,c=0,n=24).translate((XTU,0,zr('o',XTU,0)))])      # steam openings of the two safety valves and of the cab's steam turret
S.add('roof sheet','forged',wrap^zone(zs_,lambda x: 300.),tag='printed'); zy=zone(lambda x: -50.,lambda x: zs_(x)-.02)
for g,n in((1,'left'),(-1,'right')): S.add(n+' side sheet','forged',wrap^zy^box(400,100,300,0,at=(-150,g*50,100)),tag='printed')
zm=lambda d0,d1: zone(lambda x: zs_(x)+d0,lambda x: zs_(x)+d1,-234.5,-82.5)
[S.add('side seam inside strap','forged',q,tag='printed') for q in ((loft('o',-.385)-loft('o',-.76))^zm(-6.875,6.875)^box(300,200,300,0,at=(-86.05-150,0,100))).decompose()]; [S.add('side seam outside strap','forged',q,tag='printed') for q in ((loft('o',.375)-loft('o',.005))^zm(-2.3125,2.3125)).decompose()]      # "3/8 in welts", 1 ft 1 3/4 in and 4 5/8 in wide: fig. 12
rsl=(loft('o',-.38)-loft('o',-.755))^box(13.7,33.4,40,0,at=(-103.,0,165)); rsl=rsl-uni([cyl(3.4,8,c=0,n=24).translate((x,y,zr('o',x,y))) for x,y in SVO]); S.add('safety valve liner sheet','forged',rsl,tag='scaled')      # under the roof: 13.7 by 33.4 in on fig. 11, 13.3 long and 3/8 thick on p. 344 of July 1914
S.add('turret liner sheet','forged',(((loft('o',-.38)-loft('o',-.755))^box(15,15,40,0).rotate((0,0,45)).translate((XTU,0,165)))-cyl(3.0,40,c=0,n=24).translate((XTU,0,160))),tag='scaled')      # a square set on its corner, 21 in across the corners
S.add('crown sheet','tube',crown,tag='printed')
for g,n in((1,'left'),(-1,'right')): S.add(n+' inner side sheet','tube',side^box(400,100,300,0,at=(-150,g*50,100)),tag='printed')
# ================================================================== fastenings through the sheets
D_=lambda l,l0: np.diag([1.,1.,l/l0,1.])
def riv(d,g,n=8): a=d/2; return rev([(0,-g-.55*d),(.5*d,-g-.44*d),(.8*d,-g),(a,-g),(a,0),(.8*d,0),(.74*d,.26*d),(.42*d,.54*d),(0,.6*d)],n=n)
def staybolt(d,b,l,n=8,tell=True,h=.875):          # d over the thread, b the body; h: size of the hammered head, ours
    t=[(0,-1.2),(.094,-1.2),(.094,.3)] if tell else [(0,.36)]
    return rev(t+[(.4*h,.32),(.72*h,.14),(.74*h,0),(d/2,0),(d/2,-1.45),(b/2,-1.6),(b/2,-l+1.3),(d/2,-l+1.15),(d/2,-l),(.8*h,-l),(.68*h,-l-.17),(.34*h,-l-.28),(0,-l-.3)],n=n)
def between(p,q): "place at p (outside), local +z pointing from q to p; and the length"; p,q=np.array(p,float),np.array(q,float); v=p-q; l=np.linalg.norm(v); return face(*p,v/l),l
oo_=lambda w,h,r: outline([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],r,4)
L0=6.; LR=10.; RIG=[]; FLX=[]; COR=[]
def stay(p,q,flex=False):
    T,l=between(p,q)
    if flex: FLX.append((T,l))
    else: RIG.append(T@D_(l,L0))
# side sheets: 7/8 in iron, about 4 in apart; one row of its own along the back edge
for k in range(20):
    for i_,x in enumerate([None]+list(np.arange(-251.1,-86.,4.))):
        if x is None:
            x=-251.
            for _ in range(6): x=bx(rowin(k,x))+Fd+RI+2.4
            xe_=x
        elif x<xe_+2.9: continue
        if k==1 and abs(x+131.1)<.5: x=-133.1          # beside the socket of a hand rail post
        z,zi_=rowz(k,x),rowin(k,x)
        if any(math.hypot(x-T[0,3],z-T[2,3])<3.0 for T in WO): continue          # a washout plug stands in the place of a stay
        if fzi(x)+3.2<=z<fzi(x)+3.9: z=fzi(x)+3.9; zi_=z-.1          # clear of the edge of the throat sheet's flange
        if zi_<zt(x)+5.2 or z<fzi(x)+3.2 or (x>xvi-2.4 and z<66): continue
        for g in(1,-1): stay((x,g*ys('o',x,z),z),(x,g*ys('i',x,zi_),zi_),k==0 or i_==0 or k==1 and i_<4 or k==2 and i_<3 or z<fzi(x)+8)          # drawn black on fig. 13: the top row, the back edge and the corner
XC=np.r_[np.linspace(-229.5,-95.9,31),-91.4,-87.4]          # 33 columns, counted on fig. 11 (twice, by two readers) and on the skyline of fig. 9. The two in front, expansion stays, scaled on fig. 11 (plan) of plate XIV, 5.6 and 9.6 in behind the edge of the wrapper; fig. 9 (photograph) shows both. Fig. 10 leaves the front one out
# back head to door sheet
HOL=[(y,z,2.3) for y,z in WBH]+[(y,AZ,3.1) for y in AYB]+[(y,z,3.) for y,z in FEED]
def clear(y,z): return all(math.hypot(y-a,z-b)>c for a,b,c in HOL)
for z in 77.3+3.28*np.arange(16):          # rows as fig. 12 has them, 16 up to the arch tubes; 4 in apart across, and one along the edge
    e_=ys('i',bx(z)+8,z)-4.95; Y=[4.*k for k in range(10) if 4.*k<e_-2.7]
    for y in sorted({g*y for y in Y+[e_] for g in(1,-1)}):
        if (abs(y)<12.6 and abs(z-DZ)<9.6) or not clear(y,z): continue
        T=onback(y,z)
        if abs(y)==e_: FLX.append((T,TC))
        else: RIG.append(T@D_(TC,L0))
# throat, and round the combustion chamber
nto=np.array((1.17,0,-1.))/math.hypot(1.17,1)
for y in np.arange(-36.,37.,4.):
    for s in np.arange(2.8,60,4.):
        zo_=62.5+s*.76; xo=fxo(zo_); r=math.hypot(y,zo_-BZ)
        if r<44.5+5.2 or abs(y)>ys('o',xo,zo_)-RO-1.8: continue
        l=(fzi(xo)-zo_)/math.hypot(1.18,1); q=np.array((xo,y,zo_))-nto*l
        if q[2]<zt(q[0])+4.5 or abs(y)>ys('i',q[0],q[2])-1.5 or (math.hypot(y,q[2]-120)<41.5 and q[2]>83): continue
        if min(math.hypot(y-a,(zo_-po[2])*1.3) for a in AY)<3 or math.hypot(abs(y)-37,zo_-64.5)<1.8: continue
        stay((xo,y,zo_),q)
for x in np.arange(-112.5,-84.,4.):
    for k in range(-12,13):
        a=math.radians(-90+6*k); y=4.*k; cy,cz=math.cos(a),math.sin(a)
        if abs(k)<=4: o=(x,y,BZ-math.sqrt(44.5**2-y*y)); q=(x,y,85.25)
        elif abs(k)==5 and 39*cz+120<85.4: continue
        else: o=(x,44.5*cy,BZ+44.5*cz); q=(x,39*cy,120+39*cz)
        if o[2]>fzo(x)-6.5 or q[2]>fzi(x)-3.0: continue
        stay(o,q)
# Where the rows above leave the sheet more than 3.3 in from any stay or seam (throat to chamber, foot of the throat, over the arch tubes, beside the fire door): outer end, inner end.
# Fig. 13 of plate XIV has stays in this bend, fig. 12 a row over the arch tubes; the places here are ours, each line tried against every piece and stay near it (24 December 2026)
for o,q in [((-107.04,0,76.49),(-115.24,0,83.43)),((-110.36,-12.41,78.27),(-114.12,-12.05,84.76)),((-110.08,12.05,78.16),(-114.12,12.05,84.76)),((-104.88,33.83,85.48),(-105.76,28.13,92.28)),
 ((-105.76,-34.18,84.45),(-105.76,-28.13,92.28)),((-109.92,23.29,79.59),(-109.92,19.79,85.82)),((-109.92,-23.3,79.59),(-109.92,-19.79,85.82)),((-99.45,-39.5,91.84),(-99.45,-32.14,97.08)),
 ((-99.45,39.51,91.84),(-99.45,32.14,97.08)),((-92.15,42.1,100.68),(-92.15,35.87,103.52)),((-92.15,-42.08,100.67),(-92.15,-35.87,103.52)),((-112.07,8.72,77.05),(-117.68,8.05,80.56)),
 ((-112.69,-8.05,76.33),(-117.68,-8.05,80.56)),((-110.81,4.12,76.69),(-110.81,4.12,84.75)),((-110.81,-4.12,76.69),(-110.81,-4.12,84.75)),((-245.64,-11.84,132.42),(-241.02,-11.84,131.16)),
 ((-103.15,26.71,85.4),(-103.15,24.14,88.74)),((-103.15,-26.75,85.43),(-103.15,-24.14,88.74)),((-106.93,-26.4,83.07),(-110.26,-24.19,89.31)),((-106.95,26.8,83.05),(-110.26,24.19,89.31)),
 ((-124.36,0,62.58),(-129.94,0,62.58)),((-100.86,-36.06,90.17),(-104.98,-31.75,95.92)),((-100.33,34.67,90.8),(-104.98,31.75,95.92)),((-109.79,20.27,79.73),(-114.82,20.05,84.31)),
 ((-109.99,-20.55,79.49),(-114.82,-20.05,84.31)),((-113.69,0.34,75.16),(-119.2,0,78.77)),((-111.23,16.64,78.03),(-116.4,15.78,82.57)),((-111.16,-15.78,78.13),(-116.4,-15.78,82.57)),
 ((-106.82,-16.2,79.55),(-106.82,-16.2,84.75)),((-106.82,16.2,79.55),(-106.82,16.2,84.75)),((-100.58,31.32,89.36),(-100.58,28.22,92.38)),((-100.58,-31.3,89.35),(-100.58,-28.22,92.38)),
 ((-96.77,-36.81,94.95),(-102.94,-35.94,97.95)),((-97.06,37.92,94.61),(-102.94,35.94,97.95)),((-107.59,-11.92,78.12),(-109.49,-11.92,84.75)),((-107.59,11.92,78.12),(-109.49,11.92,84.75)),
 ((-94.85,35.64,94.35),(-94.85,32.04,96.93)),((-94.23,-35.62,94.31),(-94.85,-32.04,96.93)),((-102.25,-37.33,88.55),(-106.51,-36.12,93.74)),((-101.45,36.99,89.48),(-106.51,36.12,93.74)),
 ((-95.52,-42.84,97.17),(-97.72,-35.78,103.32)),((-95.49,42.94,97.26),(-97.72,35.78,103.32)),((-108.87,-26.16,80.8),(-113.44,-24.14,85.56)),((-108.63,24.91,81.08),(-113.44,24.14,85.56)),
 ((-109.33,9.38,77.5),(-114.95,7.77,84.24)),((-109.86,-9.38,77.5),(-114.95,-7.77,84.24)),((-102.6,33.14,88.13),(-108.17,31.76,92.13)),((-102.96,-31.76,87.71),(-108.17,-31.76,92.13)),
 ((-105.33,-22.22,82.42),(-105.33,-20.09,86.0)),((-105.33,22.19,82.41),(-105.33,20.09,86.0)),((-110.0,-6.4,76.97),(-116.24,-4.06,82.25)),((-109.5,1.52,76.54),(-116.24,4.06,82.25)),
 ((-111.88,13.95,77.29),(-111.88,16.08,84.75)),((-111.88,-18.22,77.29),(-111.88,-16.08,84.75)),((-113.39,12.22,75.51),(-118.38,12.22,79.73)),((-113.39,-12.22,75.51),(-118.38,-12.22,79.73)),
 ((-107.0,-2.58,76.57),(-109.57,0,84.75)),((-124.0,-9.16,63.1),(-129.94,-7.89,65.46)),((-124.13,5.99,62.95),(-129.94,7.89,65.46)),((-245.3,-7.83,133.76),(-240.74,-7.81,132.26)),
 ((-105.96,28.75,84.2),(-111.41,28.09,87.96)),((-106.44,-29.19,83.64),(-111.41,-28.09,87.96)),((-244.53,4.27,136.74),(-240.03,4.23,133.86)),((-244.46,-4.28,137.03),(-240.03,-4.23,133.86)),
 ((-114.65,-3.95,74.04),(-119.76,-4.03,78.11)),((-114.78,4.03,73.89),(-119.76,4.03,78.11)),((-124.36,3.9,61.78),(-129.94,3.9,61.78)),((-107.41,-8.06,77.23),(-110.75,-8.06,84.75)),
 ((-109.18,6.48,76.97),(-110.75,8.06,84.75)),((-256.63,39.62,88.92),(-251.9,36.16,86.57)),((-256.22,-40.41,89.08),(-251.9,-36.16,86.57)),((-88.27,-40.26,102.05),(-88.27,-36.06,103.92)),
 ((-88.27,40.27,102.05),(-88.27,36.06,103.92)),((-248.95,-30.4,119.5),(-244.02,-27.98,117.65)),((-248.81,33.2,119.58),(-244.02,27.98,117.65)),((-245.36,15.95,133.52),(-240.52,15.85,132.65)),
 ((-94.83,-37.31,96.76),(-100.52,-35.89,100.8)),((-92.59,36.94,96.18),(-100.52,35.89,100.8)),((-111.69,-21.19,77.5),(-117.04,-19.93,81.31)),((-112.05,19.93,77.08),(-117.04,19.93,81.31)),
 ((-124.14,10.68,62.94),(-129.94,11.98,66.06)),((-123.85,-13.31,63.27),(-129.94,-11.98,66.06)),((-253.39,34.73,102.21),(-248.5,32.13,100.27)),((-253.55,-35.59,101.59),(-248.5,-32.13,100.27)),
 ((-246.26,-7.97,130.0),(-241.62,-7.97,128.81)),((-244.37,7.88,137.35),(-239.86,7.77,134.0)),((-124.2,20.31,62.87),(-129.84,20.17,66.21)),((-124.27,-21.47,62.79),(-129.84,-20.17,66.21)),
 ((-124.15,-28.79,62.93),(-129.84,-28.14,66.21)),((-124.17,26.84,62.9),(-129.84,28.14,66.21)),((-124.27,15.07,62.79),(-130.01,16.17,66.33)),((-123.8,-18.01,63.34),(-130.01,-16.17,66.33)),
 ((-124.25,-4.68,62.81),(-129.82,-3.78,66.24)),((-105.56,25.57,84.58),(-106.87,24.08,88.69)),((-249.86,-29.97,115.96),(-245.19,-28.12,114.33)),((-249.91,28.54,115.8),(-245.19,28.12,114.33)),
 ((-99.77,-26.84,85.49),(-99.77,-24.21,88.8)),((-99.77,26.78,85.45),(-99.77,24.21,88.8)),((-104.38,-28.9,86.06),(-109.25,-28.01,90.51)),((-104.22,28.93,86.25),(-109.25,28.01,90.51)),
 ((-123.36,-26.03,63.85),(-129.82,-24.05,66.23)),((-124.26,23.9,62.8),(-129.82,24.05,66.23)),((-124.36,-2.54,59.83),(-129.69,0,66.39)),((-90.18,44.63,107.45),(-90.18,38.01,109.29)),
 ((-90.18,-44.64,107.38),(-90.18,-38.01,109.29)),((-123.33,40.9,63.89),(-128.77,36.99,67.48)),((-123.68,-41.23,63.47),(-128.77,-36.99,67.48)),((-92.02,44.31,103.34),(-94.41,37.35,107.16)),
 ((-92.95,-44.59,103.72),(-94.41,-37.35,107.16)),((-89.91,-38.07,97.97),(-89.91,-34.19,100.23)),((-89.91,38.09,97.99),(-89.91,34.19,100.23)),((-94.96,-40.17,97.1),(-94.96,-34.33,100.47)),
 ((-94.24,38.77,97.94),(-94.96,34.33,100.47)),((-86.68,-44.65,112.18),(-88.35,-38.88,113.14)),((-86.68,44.64,112.18),(-88.35,38.88,113.14)),((-96.81,32.68,90.8),(-96.81,29.47,93.72)),
 ((-96.81,-32.7,90.82),(-96.81,-29.47,93.72)),((-255.65,-38.31,93.01),(-250.82,-34.86,90.83)),((-255.72,37.99,92.94),(-250.82,34.86,90.83)),((-251.9,-32.57,108.05),(-246.88,-30.88,106.14)),
 ((-251.81,32.09,108.37),(-246.88,30.88,106.14)),((-246.25,-14.87,130.04),(-241.61,-14.87,128.85)),((-115.31,-9.43,73.27),(-120.28,-9.43,77.49)),((-115.31,9.43,73.27),(-120.28,9.43,77.49)),
 ((-254.53,34.24,97.79),(-249.68,33.39,95.62)),((-247.74,-27.56,124.25),(-242.76,-27.03,122.22)),((-246.33,33.36,126.43),(-242.76,27.03,122.22)),((-250.7,31.84,112.72),(-245.85,29.37,110.9)),
 ((-250.7,-31.85,112.72),(-245.85,-29.37,110.9)),((-107.4,-23.67,82.53),(-107.4,-22.65,87.66)),((-106.55,5.9,76.88),(-107.66,5.9,84.75)),((-106.87,-5.1,76.79),(-107.66,-5.9,84.75)),
 ((-258.26,-41.72,81.38),(-253.73,-37.16,79.88)),((-258.63,40.3,81.57),(-253.73,37.16,79.88)),((-86.85,-42.57,105.93),(-86.85,-37.48,107.55)),((-124.28,32.93,62.76),(-129.69,33.57,66.39)),
 ((-111.99,-10.56,77.15),(-116.2,-10.68,82.31)),((-243.79,-15.31,139.61),(-239.75,-13.62,133.89)),((-259.57,40.51,78.03),(-254.64,37.62,76.37)),((-110.55,-1.71,76.54),(-114.12,-2.97,84.76)),
 ((-246.82,28.17,127.8),(-241.66,25.82,126.73)),((-244.74,27.69,135.9),(-239.79,24.76,132.07)),((-244.27,0.01,137.75),(-239.79,0,134.21)),((-251.12,23.17,111.09),(-246.48,23.17,109.9)),
 ((-251.12,-23.17,111.09),(-246.48,-23.17,109.9)),((-120.69,-41.1,66.97),(-127.09,-38.53,69.99)),((-121.73,41.58,65.8),(-127.09,38.53,69.99)),((-101.84,-34.13,89.04),(-101.84,-30.31,94.7)),
 ((-99.82,37.14,91.39),(-102.59,32.62,98.37)),((-99.54,-34.3,91.72),(-102.59,-32.62,98.37)),((-103.64,17.86,80.24),(-103.64,17.47,84.75)),((-103.64,-17.67,80.16),(-103.64,-17.47,84.75)),
 ((-87.39,-44.73,115.79),(-87.39,-39.31,116.32)),((-87.39,44.81,115.84),(-87.39,39.31,116.32)),((-259.4,-30.87,78.8),(-254.76,-30.87,77.61)),((-259.4,30.87,78.8),(-254.76,30.87,77.61))]: stay(o,q)
# the length of every stay is taken from the finished inner sheets at its own place, not from the formula that placed it: eight lines beside the shank, parallel to its axis. The head begins at the middle
# of what they meet, and stands at least .12 in proud where the sheet slopes most. Until 24 December 2026, 113 stays, 104 of them flexible, ended in the sheet or short of it
def _tri(m): g=m.to_mesh(); return np.array(g.vert_properties[:,:3],float)[np.array(g.tri_verts,np.int64)]
_TR=np.concatenate([_tri(m) for m in(thi,side,crown,door,cc,bts)]); _T0,_T1=_TR.min(1),_TR.max(1); _ST=[0,0,0.]
def reach(T,l):
    a=T[:3,2]/np.linalg.norm(T[:3,2]); c=T[:3,3]; q=c-a*l; X=_TR[((_T0<q+2.2)&(_T1>q-2.2)).all(1)]; u=np.cross(a,(0,0,1.) if abs(a[2])<.9 else (1.,0,0)); u/=np.linalg.norm(u); w=np.cross(a,u); o=[]
    if not len(X): _ST[1]+=1; return l
    e1,e2=X[:,1]-X[:,0],X[:,2]-X[:,0]; h=np.cross(a,e2); d=(e1*h).sum(1); ok=abs(d)>1e-9; d=np.where(ok,d,1)
    for k in range(8):
        s=c+.56*(u*math.cos(k*PI/4+.2)+w*math.sin(k*PI/4+.2))-X[:,0]; g=(s*h).sum(1)/d; z=np.cross(s,e1); v=(z@a)/d; x=((e2*z).sum(1)/d)[ok&(g>=-1e-6)&(v>=-1e-6)&(g+v<=1+1e-6)]; x=x[abs(x+l)<1.6]
        if len(x): o.append(x.min())
    if len(o)<5: _ST[1]+=1; return l
    n=max(-float(np.median(o)),-min(o)-.18); _ST[0]+=abs(n-l)>.05; _ST[2]=max(_ST[2],abs(n-l)); return n
for i,T in enumerate(RIG): l=float(np.linalg.norm(T[:3,2])*L0); RIG[i]=T@D_(reach(T,l),l)
FLX[:]=[(T,reach(T,l)) for T,l in FLX]
print(f'  .. firebox: {_ST[0]} stays made longer or shorter by more than .05 in to reach the sheet, most {_ST[2]:.2f} in; {_ST[1]} find no sheet')
def apart(t,T,l):          # least distance of the axes: a rivet, head to head, and the inner end of a stay
    p=t[:3,3]+np.linspace(-1.3,.4,18)[:,None]*t[:3,2]; q=T[:3,3]-np.linspace(l-1.5,l+.3,19)[:,None]*T[:3,2]; return float(np.linalg.norm(p[:,None]-q[None],axis=2).min())
low=lambda l,on=True:[T for T in l if (T[2,3]<89.5 or T[0,3]<-229.8 and abs(T[1,3])>30)==on]      # below the jacket the side is bare and painted black, stay heads and all
S.add('staybolt','steel',staybolt(.875,.767,L0),low(RIG,False),tag='printed'); S.add('staybolt, painted head','paint_black',staybolt(.875,.767,L0),low(RIG),tag='printed')
skin=((loft('o',.03)-loft('o',0))^strip(bx,RO+.35,400)^above_ring^(box(400,200,100,0,at=(-150,0,39.5))+box(100,200,200,0,at=(-280.2,0,100)))^prism([(fxo(20)-RO*1.35,20),(fxo(180)-RO*1.35,180),(-300,180),(-300,20)]))-uni([cyl(3.56,3,c=0,n=20).transform(T[:3,:4]) for T in WO])
for g,n in((1,'left'),(-1,'right')): S.add('paint on the '+n+' side sheet','paint_black',skin^box(400,100,300,0,at=(-150,g*50,100)),tag='assumed')
fb=lambda l: rev([(0,1.02),(.6,1.0),(.69,.85),(.62,.62),(.4375,.48),(.4375,-l+1.5),(.5,-l+1.3),(.5,-l),(.7,-l),(.6,-l-.17),(.3,-l-.28),(0,-l-.3)],n=16)
S.add('flexible stay body','steel',fb(L0),[T@D_(l,L0) for T,l in FLX],tag='scaled'); FT=[T for T,l in FLX]
for m_,F_ in(('steel',low(FT,False)),('paint_black',low(FT))): S.add('flexible stay sleeve'+(', painted' if m_!='steel' else ''),m_,rev([(.5,-.55),(.85,-.55),(.85,0),(1.0,.05),(1.0,.55),(.82,.55),(.82,1.0),(.73,1.0),(.5,.42)],n=24),F_,tag='scaled')
for m_,F_ in(('forged',low(FT,False)),('paint_black',low(FT))): S.add('flexible stay cap'+(', painted' if m_!='forged' else ''),m_,rev([(.84,.62),(1.13,.62),(1.13,1.02),(.98,1.4),(.6,1.56),(0,1.58),(0,1.36),(.62,1.3),(.84,1.06)],n=24),F_,tag='scaled')
for m_,F_ in(('copper',low(FT,False)),('paint_black',low(FT))): S.add('flexible stay washer'+(', painted' if m_!='copper' else ''),m_,tube(2.24,1.66,.07,c=0,n=24).translate((0,0,.585)),F_,tag='scaled')
# crown stays
# seven rows a side, fanned out forward and leaning outward: feet on the roof and in the crown measured on figs. 11, 12 and 14 (4 1/2 in apart at the middle behind, printed)
FT_=[(2.25,2.55),(6.35,7.6),(10.4,12.6),(14.5,18.2),(18.5,23.2),(22.4,28.1),(26.3,33.1)]; FB_=[(2.2,2.5),(5.5,7.),(9.1,11.),(12.6,15.),(16.1,20.),(19.7,24.6),(23.5,29.4)]; LC=24.; CS_=[]; CE=[]; f_=lambda x: (x-XC[0])/(XC[-1]-XC[0])
def cst(k,x,z):
    "y of crown stay row k at x and height z"
    a,b=FT_[k][0]+(FT_[k][1]-FT_[k][0])*f_(x),FB_[k][0]+(FB_[k][1]-FB_[k][0])*f_(x); za,zb=zr('o',x,a),zr('i',x,b); return b+(a-b)*(z-zb)/(za-zb)
def gapy(k,x,z): return (cst(k,x,z)+cst(k+1,x,z))/2
for i,x in enumerate(XC):
    for k in range(7):
        a,b=FT_[k][0]+(FT_[k][1]-FT_[k][0])*f_(x),FB_[k][0]+(FB_[k][1]-FB_[k][0])*f_(x)
        if min(math.hypot(x-u,a-abs(v)) for u,v in SVO)<5.75 or math.hypot(x-XTU,a)<4.3: continue          # under the flanges of the safety valves none: the print rules them through there without a stay marked
        for g in(1,-1): T,l=between((x,g*a,zr('o',x,a)),(x,g*b,zr('i',x,b))); (CE if i>=len(XC)-2 or i==0 and k>4 or i==1 and k==6 else CS_).append((T@D_(l,LC),T))
# outside each has a large head, about 2 in over by the photograph, fig. 9 of plate XIV, where the staybolts of the sides show only small hammered ends; head or nut cannot be told there: a head forged on the stay is assumed.
from kit import _hex
# With it the stay is screwed in from outside through roof and crown and hammered over in the firebox
CSH=rev([(0,.95),(.8,.95),(.95,.85),(1.2,.6),(1.2,.25),(.85,.13),(.5625,.0),(.5625,-1.45),(.5,-1.6),(.5,-LC+1.3),(.5625,-LC+1.15),(.5625,-LC),(.79,-LC),(.67,-LC-.17),(.34,-LC-.28),(0,-LC-.3)],n=24)^(_hex(1.75,1.2,False).translate((0,0,-.05))+cyl(2.2,LC+3,c=0,n=16).translate((0,0,-LC/2-1.4)))
S.add('crown stay','steel',CSH,[c[0] for c in CS_],tag='scaled')
S.add('expansion crown stay','steel',rev([(0,1.2),(.5,1.2),(.56,1.1),(.56,-1.8),(.5,-2),(.5,-LC+1.6),(.56,-LC+1.4),(.56,-LC),(.8,-LC),(.6,-LC-.26),(0,-LC-.3)],n=24),[c[0] for c in CE],tag='scaled')
FE=[c[1] for c in CE]
S.add('expansion stay nut','steel',_hex(1.75,.75)-cyl(1.12,3,c=0,n=24),[t@P(0,0,.42) for t in FE],tag='scaled')
bigs=_hex(2.75,.42,False)+cyl(1.75,.6,c=0,n=24).translate((0,0,-.28)); bigs=(bigs+tube(2.36,2.04,.5,n=24).translate((0,0,.6)))-cyl(1.14,4,c=0,n=24)
# Locomotive Dictionary 1916, p. 264 (leaf n271), figs. 228 and 229, Pennsylvania Railroad: the seat plug, 1 3/4 in at the thread and 2 3/4 over the body, stands on the stay's own axis, the cap is 2 15/16; there it is 2.4 in high over all, here lower, to pass under the jacket
S.add('expansion stay sleeve','steel',bigs,FE,tag='scaled'); S.add('expansion stay cap','forged',rev([(1.19,.43),(1.469,.43),(1.469,.89),(1.3,.99),(1.24,1.3),(.95,1.55),(0,1.62),(0,1.45),(.9,1.4),(1.1,1.2),(1.19,.9)],n=24),FE,tag='scaled')
S.add('fusible plug','brass',_hex(1.7,.6)+cyl(1.25,1.4,n=24).translate((0,0,-.5)),[P(x,0,zr('i',x,0,TK)) for x in(-212.,-101.)],tag='assumed')
# cross stays over the crown, two rows between every two rows of crown stays as on p. 344, clear of the throttle rod
rz=lambda x: 157+(x+56)*.0385
XM=(XC[1:]+XC[:-1])/2; XM[-1]=-89.1; CR=[]
for k,z_ in enumerate(ZR):
    for x in ([XM[0]-4.629] if k==0 else [])+list(XM): CR.append((x,z_(x),ys('o',x,z_(x))))
skin_o,skin_i=loft('o',.004),loft('o',-.764)          # the washers are wedges, filed to the lean of the sheet: trimmed here by its two faces
NO,NI=[],[]
for x,z,y in CR:
    so,si=ys('o',x,z-1.3)+.08,ys('o',x,z+1.3,-.764)-.08; e=so+1.2; S.add('cross stay','steel',rev([(0,-e),(.5,-e),(.62,-e+.15),(.62,-si+1.5),(.5625,-si+1.8),(.5625,si-1.8),(.62,si-1.5),(.62,e-.15),(.5,e),(0,e)],'y',n=24),P(x,0,z),tag='printed')
    ring_=lambda a,b: (cyl(2.6,b-a,'y',c=0,n=16)-cyl(1.28,9,'y',c=0,n=24)).translate((x,(a+b)/2,z)); S.add('cross stay washer','steel',ring_(y-.9,so)-skin_o,both=True); S.add('cross stay washer','steel',ring_(si,y+.6)^skin_i,both=True)
    NO+=[face(x,g*so,z,(0,g,0)) for g in(1,-1)]; NI+=[face(x,g*si,z,(0,-g,0)) for g in(1,-1)]
S.add('cross stay nut','steel',_hex(AF(1.25),1.12)-cyl(1.255,4,c=0,n=48),NO+NI)
# ------------------------------------------------------------------ two feed pipes inside the boiler, one for each injector (Engineering 1916, plate XIV, figs. 10 and 11), 2 1/2 in outside, between the two outer rows of crown stays and between the two rows of cross stays
fz_=lambda x: ZR[0](x)+2.02
XF_=[-231.8,-210,-190,-170,-150,-130,-110,-89.5]; FP_=[(-242.28,22.9,140.),(-239.2,22.9,140.)]+[(x,gapy(5,x,fz_(x)),fz_(x)) for x in XF_]+[(-83.5,BO.YFP,147.3),(-79.9,BO.YFP,147.3)]; FLP=(1,-1)
for g in FLP:
    q_=[(x,g*y,z) for x,y,z in FP_]; S.add('feed pipe inside','copper',pipe(q_,2.5,6,16)-pipe([(-243.2,g*22.9,140.)]+q_[1:-1]+[(-79,g*BO.YFP,147.3)],2.07,6,14),tag='scaled')
    S.add('feed pipe flange in the back head','brass',(cyl(4.9,.7,n=28).translate((0,0,-1.12)).transform(onback(g*22.9,140.)[:3,:4])+cyl(3.3,2.0,'x',n=24).translate((-241.6,g*22.9,140.)))-cyl(2.52,9,'x',c=0,n=24).translate((-242,g*22.9,140.)))
    S.add('feed pipe flange stud','steel',cyl(.5,1.95,n=8)+_hex(.87,.5).translate((0,0,.36)),[onback(g*22.9,140.)@P(2.05*math.cos(a),2.05*math.sin(a),-1.11,180) for a in np.radians((0,60,120,180,240,300))])
    for i in(12,20,28):          # hung from the roof between two crown stays
        x=XC[i]; z=fz_(x); y=float(np.interp(x,[q[0] for q in FP_],[q[1] for q in FP_])); yt=gapy(5,x,160.); zt_=zr('o',x,yt,-.385); u=np.array((yt-y,zt_-z)); lh=np.hypot(*u); an_=math.atan2(-u[0],u[1])
        S.add('feed pipe hanger, roof','forged',(cyl(2.92,1.5,'x',c=0,n=28)+box(1.5,.3,lh-1.45,0,(0,0,(lh+1.35)/2))+box(1.5,1.5,.3,0,(0,.6,lh-.33)))^box(4,9,60,0,at=(0,0,lh-30))-cyl(2.54,4,'x',c=0,n=28),(P(x,y,z)@P(rx=math.degrees(an_))) if g>0 else np.diag([1.,-1,1,1])@(P(x,y,z)@P(rx=math.degrees(an_)))@np.diag([1.,-1,1,1]) if 0 else P(x,g*y,z)@P(rx=g*math.degrees(an_)),tag='assumed')
    S.add('feed pipe union nut','brass',turn(_hex(4.0,1.9),'x')-cyl(2.52,6,'x',c=0,n=20)-cyl(3.87,3,'x',c=0,n=24).translate((2.,0,0)),P(-81.3,g*BO.YFP,147.3))
# ------------------------------------------------------------------ braces: crowfoot, pin, rod, palm. Rods 1 1/2 in thick as in the boiler of class E6, Locomotive Dictionary 1916, p. 261 (leaf n268), fig. 218
def brace(A,nA,Bp,nB,ax=(0,1,0),tag='assumed',plate=.375,sheet=.5):          # plate: thickness of the sheet the palm is riveted to
    A,nA,Bp,nB,ax=[np.array(v,float) for v in(A,nA,Bp,nB,ax)]; nA/=np.linalg.norm(nA); nB/=np.linalg.norm(nB)
    F=np.eye(4); u=ax-(ax@nA)*nA; u/=np.linalg.norm(u); F[:3,2]=nA; F[:3,1]=u; F[:3,0]=np.cross(u,nA); F[:3,3]=A
    foot=box(5.0,2.2,.62,.1,(0,0,.31))+(ext(bar((0,0),(0,2.6),1.35,1.1),2.0,'y')-ext([(-3,1.4),(3,1.4),(3,5),(-3,5)],.95,'y')); foot=(foot-cyl(1.06,4,'y',c=0,n=12).translate((0,0,2.6)))^box(9,9,9,0,(0,0,4.5))
    S.add('brace crowfoot','forged',foot,F,tag=tag); S.add('brace crowfoot rivet','steel',riv(.8125,.62+sheet),[F@P(x,0,.62) for x in(-1.8,1.8)],tag=tag)
    c=A+nA*2.6; S.add('brace pin','turned',cyl(1.0,2.9,'y',n=12)+cyl(1.5,.25,'y',n=12).translate((0,1.3,0)),F@P(0,0,2.6),tag=tag); S.add('brace pin cotter','steel',cotter(.14,1.3),F@P(0,-1.25,2.6)@P(rz=90),tag=tag)
    d=(Bp+nB*.9)-c; l=np.linalg.norm(d); d/=l; R=np.eye(4); u2=u-(u@d)*d; u2/=np.linalg.norm(u2); R[:3,0]=d; R[:3,1]=u2; R[:3,2]=np.cross(d,u2); R[:3,3]=c
    k=l-5; g=d-(d@nB)*nB; g/=np.linalg.norm(g); Q=np.eye(4); Q[:3,0]=g; Q[:3,2]=nB; Q[:3,1]=np.cross(nB,g); Q[:3,3]=Bp; loc=np.linalg.inv(R)@Q
    rod=(ext(bar((0,0),(2.4,0),1.05,.6),.85,'y')-cyl(1.04,3,'y',c=0,n=12))+cyl(1.5,k-1.6,'x',n=12).translate(((k+1.6)/2,0,0)); pl=box(7.5,2.3,.6,.08,(2.2,0,.31)).transform(loc[:3,:4])
    rod=rod+pl+M.batch_hull([cyl(1.5,.2,'x',c=0,n=12).translate((k-.2,0,0)),box(1.2,2.2,.55,0,(-.9,0,.32)).transform(loc[:3,:4])])
    S.add('brace rod','forged',rod,R,tag=tag); S.add('brace palm rivet','steel',riv(.8125,.62+plate),[Q@P(x,0,.62) for x in(1.,4.6)],tag=tag)
inn=-nb
def crowfoot(A,nA,u,sheet,w=2.2,off=0.,h=5.):
    F=np.eye(4); u=np.array(u,float); u-=(u@nA)*nA; u/=np.linalg.norm(u); F[:3,2]=nA; F[:3,1]=u; F[:3,0]=np.cross(u,nA); F[:3,3]=A
    foot=box(h,w,.62,.1,(0,0,.31))+(ext(bar((0,0),(0,2.6),1.35,1.1),2.0,'y')-ext([(-3,1.4),(3,1.4),(3,5),(-3,5)],.95,'y')).translate((0,off,0)); return F,(foot-cyl(1.06,9,'y',c=0,n=12).translate((0,0,2.6)))^box(9,9,9,0,(0,0,4.5))
# long stays from the back head over the whole box to the gussets in the dome course (figs. 10 and 14): straight, between the rows of crown stays
for b,xp,zp,rho in BO.LPIN:
    up=zp in(158.,155.5); z0=150.5 if up else 140.65; k={82.:0,65.9:2,50.2:4}[b]; cb,sb=math.cos(math.radians(b)),math.sin(math.radians(b))
    for g in(1,-1):
        y0=g*gapy(k,XC[0],z0); A=np.array((bx(z0)+BL,y0,z0)); F,foot=crowfoot(A,inn,(0,1,0),.76); e=np.array((xp,g*rho*cb,zp)); c=A+inn*2.6; pn=np.array((0,sb,-g*cb))
        S.add('long stay crowfoot','forged',foot,F,tag='scaled'); S.add('long stay crowfoot rivet','steel',riv(.8125,.62+.76),[F@P(x,0,.62) for x in(-1.8,1.8)],tag='assumed'); S.add('long stay pin','turned',cyl(1.0,2.9,'y',n=12)+cyl(1.5,.25,'y',n=12).translate((0,1.3,0)),F@P(0,0,2.6),tag='scaled'); S.add('brace pin cotter','steel',cotter(.14,1.3),F@P(0,-1.25,2.6)@P(rz=90),tag='assumed')
        d=e-c; l=np.linalg.norm(d); d/=l
        def fr(v,o): v=np.array(v,float); v-=(v@d)*d; v/=np.linalg.norm(v); R=np.eye(4); R[:3,0]=d; R[:3,1]=v; R[:3,2]=np.cross(d,v); R[:3,3]=o; return R
        Ra,Rb=fr((0,1,0),c),fr(pn,e); loc=np.linalg.inv(Ra)@Rb
        jaw=(M.batch_hull([cyl(2.3,1.7,'y',n=20),box(.6,1.7,1.7,0,(-3.5,0,0)),cyl(1.5,.2,'x',c=0,n=16).translate((-4.4,0,0))])-box(5.5,.6,4,0,(-.25,0,0)))-cyl(1.28,4,'y',c=0,n=16)
        S.add('long stay','forged',(ext(bar((0,0),(2.4,0),1.05,.6),.85,'y')-cyl(1.04,3,'y',c=0,n=12))+cyl(1.5,l-1.6-4.3,'x',n=16).translate(((l-4.3+1.6)/2,0,0))+jaw.transform(loc[:3,:4]),Ra,tag='scaled')
        S.add('long stay gusset pin','turned',cyl(1.25,2.5,'y',n=16)+cyl(1.8,.25,'y',n=16).translate((0,1.0,0)),Rb,tag='assumed'); S.add('long stay gusset pin cotter','steel',cotter(.14,1.5),Rb@P(0,-1.08,0)@P(rz=90),tag='assumed')
# five braces a side from the back head to the side sheet (fig. 13), each between two rows of side stays; rods 1 in, assumed
for k,xe in((0,-193.8),(2,-197.7),(4,-201.6),(6,-205.6),(9,-209.4)):
    zq=lambda x: (rowz(k,x)+rowz(k+1,x))/2
    for g in(1,-1):
        z0=zq(-245.); LN=.38 if z0>125.5 else 0.; xa_=bx(z0)+(TB_+LN)*HX+.01; y0=ys('o',bx(z0)+5,z0)-4.95; F,foot=crowfoot(np.array((xa_,g*y0,z0)),inn,(0,1,0),.385,1.7,g*.62,4.6); c=(F@np.array((0,g*.62,2.6,1.)))[:3]
        S.add('side brace crowfoot','forged',foot,F,tag='scaled'); S.add('side brace crowfoot rivet','steel',riv(.75,.62+.385+LN),[F@P(x,-g*.0,.62) for x in(-1.7,1.7)],tag='assumed'); S.add('side brace pin','turned',cyl(1.0,2.6,'y',n=12)+cyl(1.4,.2,'y',n=12).translate((0,1.2,0)),F@P(0,g*.62,2.6),tag='assumed')
        ze=zq(xe); yw=ys('o',xe,ze,-.38); sl_=(ys('o',xe,ze+2,-.38)-ys('o',xe,ze-2,-.38))/4; nB=np.array((0,-g,g*sl_*g)); nB/=np.linalg.norm(nB); Bp=np.array((xe-2.8,g*yw,ze)); d=Bp+nB*.75-c; l=np.linalg.norm(d); d/=l
        v=np.array((0,1.,0)); v-=(v@d)*d; v/=np.linalg.norm(v); R=np.eye(4); R[:3,0]=d; R[:3,1]=v; R[:3,2]=np.cross(d,v); R[:3,3]=c; tb=np.array((1,0,.045)); tb-=(tb@nB)*nB; tb/=np.linalg.norm(tb); Q=np.eye(4); Q[:3,0]=tb; Q[:3,2]=nB; Q[:3,1]=np.cross(nB,tb); Q[:3,3]=Bp; loc=np.linalg.inv(R)@Q
        S.add('side brace','forged',(ext(bar((0,0),(2.4,0),1.05,.5),.85,'y')-cyl(1.04,3,'y',c=0,n=12))+cyl(1.0,l-2.6,'x',n=12).translate(((l-1.+1.6)/2,0,0))+box(7.5,2.0,.55,.08,(2.8,0,.285)).transform(loc[:3,:4])+M.batch_hull([cyl(1.0,.2,'x',c=0,n=12).translate((l-4.,0,0)),box(1.2,1.9,.5,0,(-.3,0,.29)).transform(loc[:3,:4])]),R,tag='scaled')
        S.add('side brace palm rivet','steel',riv(.75,.565+.385),[Q@P(x,0,.565) for x in(1.,4.8)],tag='printed')
# braces of the front tube sheet, eight (fig. 11): feet on the shell scaled
def onshell(x,y):
    'point under the sheet of the barrel at x and y, and the way straight out of the sheet; the courses taper'
    q=lambda x_,y_: float(BO.jc(x_))+math.sqrt((float(BO.rout(x_))-.9375)**2-y_*y_); zz=q(x,y); n=np.array((-(q(x+.5,y)-q(x-.5,y)),-(q(x,y+.05)-q(x,y-.05))/.1,1.)); return np.array((x,y,zz)),n/np.linalg.norm(n)
for y,z0,xe in((13.,150.8,96.),(13.,145.4,50.),(18.,145.6,83.),(22.4,142.2,83.)):
    for g in(1,-1):
        q0,n0=onshell(xe,g*y); brace((147.75,g*y,z0),(-1,0,0),q0-n0*.02,-n0,plate=.9575,tag='scaled')
# angles under the roof beside the safety valves, 25 in long, 3 in deep on fig. 10
LA=lambda l: ext([(0,0),(2.6,0),(2.6,.4),(.4,.4),(.4,2.9),(0,2.9)],l,'x')
for g in(1,-1):
    y=gapy(3,-100.5,164.); up=np.array((0,-g*y/192.,-1.)); up/=np.linalg.norm(up); T=np.eye(4); T[:3,0]=(1,0,.0398); T[:3,0]/=np.linalg.norm(T[:3,0]); T[:3,2]=up-(up@T[:3,0])*T[:3,0]; T[:3,2]/=np.linalg.norm(T[:3,2]); T[:3,1]=np.cross(T[:3,2],T[:3,0]); T[:3,3]=(-100.5,g*y,zr('o',-100.5,y,-.39))
    s=LA(25.); s=s.translate((0,-1.3,0)); S.add('roof angle beside the safety valves','steel',s,T,tag='scaled'); S.add('roof angle rivet','steel',riv(.75,.39+.41),[T@P(x,.35,.41) for x in np.linspace(-11.2,11.2,6)],tag='assumed')
S.add('back head liner rivet','paint_black',riv(.75,.77,8),[onback(y,z) for y,z in [(g*(4*k+2),127.7) for k in range(7) for g in(1,-1)]+[(g*y,154.4) for y in(14.,19.5,25.) for g in(1,-1)]+[(g*29.4,z) for z in(136.2,151.) for g in(1,-1)] if clear(y,z)],tag='assumed')
# ------------------------------------------------------------------ rivets of the seams
def walk(P_,step,off=0):
    "places at equal steps along rows of (point, normal)"
    P_=np.array(P_); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_[:,:3],axis=0),axis=1))]; n=int(s[-1]/step); t=(np.arange(n)+.5+off)*s[-1]/n; t=t[t<s[-1]]; return [face(*[np.interp(q,s,P_[:,j]) for j in range(3)],[np.interp(q,s,P_[:,j]) for j in range(3,6)]) for q in t]
def seam(k,xf,sg,dep,d,zmin=0,zmax=999,both=False):
    x=np.full(N_,float(xf(100.)))
    for _ in range(4): Q=secv(k,x,d); x=np.array([xf(z) for z in Q[:,1]])+sg*dep
    tn=np.gradient(Q,axis=0); nn=np.c_[tn[:,1],-tn[:,0]]; nn/=np.linalg.norm(nn,axis=1)[:,None]; f=[(x[j],Q[j,0],Q[j,1],0,nn[j,0],nn[j,1]) for j in range(N_)]; E=[]
    for a,b in zip(f,f[1:]): E+=[tuple(np.array(a)+(np.array(b)-np.array(a))*t) for t in np.linspace(0,1,8,endpoint=False)]
    E.append(f[-1]); E=[e for e in E if zmin<e[2]<zmax and e[2]>zt(e[0])+4.6]; return ([e for e in E if e[1]>0],[e for e in E if e[1]<0]) if both else (E,)
S.add('back head flange rivet','paint_black',riv(.875,.385+TB_),[t for e in seam('o',bx,1,RO+2.1,0) for t in walk(e,2.3)])
PART=((TK,lambda x,z: z>ZL(x)+1.9),(.32+TK,lambda x,z: ZL(x)-1.7<z<=ZL(x)+1.9),(.3125,lambda x,z: z<=ZL(x)-1.7))      # thickness of plate at the edge of the box: crown, lap, side
def flanged(nm,g,xf,sg,dep,step,ok=lambda t: True,**k):
    for d,on in PART:
        q=[t for e in seam('i',xf,sg,dep,d,**k) for t in walk(e,step) if on(t[0,3],t[2,3]) and ok(t)]
        if q: S.add(nm,'steel',riv(.75,d+.01+g),q)
flanged('door sheet flange rivet',TD,bx,1,Fd+RI+1.7,2.3,lambda t: all(apart(t,T,l)>1.09 for T,l in FLX if abs(T[1,2])>.7))          # where a flexible stay goes through the seam it holds the sheets itself
S.add('crown seam rivet','steel',riv(.75,.32+TK),[face(x,g*ys('i',x,ZL(x),.32+TK),ZL(x),(0,g,0)) for x in [*np.arange(-232.1,-181.,2.),*np.arange(-177.1,-84.,4.)] if abs(x+133.1)>.1 for g in(1,-1)],tag='assumed')      # one row; behind, where the stays pass below the lap, 2 in apart; in front one between every two stays, which hold the lap too, pitch assumed; none at x -180.1 and -133.1, where a stay goes through the lap itself
TR=[]
for dep,of in((RO*1.3+1.4,0),(RO*1.3+3.6,.5)): TR+=[t for e in seam('o',fxo,-1,dep,0,0,113,True) for t in walk(e,2.6,of)]
S.add('throat flange rivet','paint_black',riv(.875,.385+TT),TR); flanged('inner throat flange rivet',TI,fxi,-1,RI*1.3+1.9,2.4,lambda t: all(math.hypot(t[0,3]-(T[0,3]-l*T[0,2]),t[2,3]-(T[2,3]-l*T[2,2]))> 1.1 or t[1,3]*T[1,3]<0 for T,l in FLX if abs(T[0,2])<.3) and all(np.linalg.norm(np.cross(T[:3,2]/np.linalg.norm(T[:3,2]),t[:3,3]-T[:3,3]))>1.15 or np.linalg.norm(t[:3,3]-T[:3,3])>12 for T in RIG),zmax=122,both=True)          # where a flexible stay goes through the seam it holds the sheets itself
RL,RW=[],[]
for dz,of in((-1.25,0),(1.25,0)):          # through both straps and the sheet, two rows 2 1/2 in apart, pitch 2.2 (fig. 13, scaled)
    for x in np.arange(-231.5,-86.4,2.2): z=zs_(x)+dz; RL+=[face(x,g*ys('o',x,z,.375),z,(0,g,.04)) for g in(1,-1)]
for x in XC:          # along both edges of the inside strap, one between every two cross stays
    for dz in(6.05,-6.05): z=zs_(x)+dz; RW+=[face(x,g*ys('o',x,z),z,(0,g,.04 if dz>0 else (ys('o',x,z-1)-ys('o',x,z+1))/2)) for g in(1,-1)]
HRV=[T for T in BO.HIPR() if abs(T[2,3]-zs_(T[0,3]))>2.95 and all(np.linalg.norm(T[:3,3]-U[:3,3])>2.15 for U,l in FLX+[(T,0) for T in FE])]; S.add('hip seam rivet','forged',riv(.75,1.395),HRV,tag='scaled')      # two rows, seen on figs. 9 and 13; pitch assumed
S.add('roof seam rivet','forged',riv(.75,1.14),RL,tag='printed'); S.add('roof seam strap edge rivet','forged',riv(.75,.765),RW,tag='printed')
top=[(39*math.cos(a),120+39*math.sin(a)) for a in np.radians(np.linspace(-62,0,12))]+[p for p in sec('i',-82.2,.0) if p[1]>120 and p[0]>=0]; e=[]
for i,p in enumerate(top): t=np.array(top[min(i+1,len(top)-1)])-np.array(top[max(i-1,0)]); t/=np.linalg.norm(t); e.append((-82.2,p[0],p[1],0,t[1],-t[0]))
w=walk(e,2.3)
for q in w:          # the two beside the lower edge of the crown go .6 further down the edge, clear of it
    if q[1,3]>30 and abs(q[2,3]-132.27)<.4: q[1,3]+=.17; q[2,3]-=.6
    if abs(q[1,3]-35.92)<.6 and abs(q[2,3]-134.33)<.6: q[:3,3]+=.07*q[:3,2]          # in the round of the corner the flat head stands out by so much
w+=[mir(q) for q in w]
for d,on in ((TI,lambda x,z: z<=121),)+tuple((d,lambda x,z,on=on: z>121 and on(x,z)) for d,on in PART):
    q=[q@P(0,0,d) for q in w if on(-82.2,q[2,3])]+([face(-82.2,y,85.25-TI,(0,0,-1)) for y in np.arange(-16,17,2.9)] if d==TI else [])
    if q: S.add('tube sheet flange rivet','steel',riv(.75,d+.01+.5),q)
S.add('front tube sheet rivet','forged',riv(.875,1.52),ring_x(149.7,0,ZF,40.25,0,360*(1-1/104),104))
# mud ring rivets, double row, staggered
MRV=[]
# studs that stand up into the ring from below reach past the lower row: x of each where it passes the rivets, and its size. A rivet keeps .14 in of metal to them and is moved along by what it needs
UPS=[(-215.84, 0.875), (-213.54, 0.875), (-174.0, 0.875), (-171.71, 0.875), (-229.22, 0.625), (-208.67, 0.625), (-195.78, 0.625), (-177.79, 0.625), (-157.25, 0.625), (-202.14, 0.625), (-199.95, 0.625)]
def offstud(x):
    c=[x]+[s+g*(.8125/2+d/2+.145) for s,d in UPS for g in(1,-1)]; return min((q for q in c if all(abs(q-s)>=.8125/2+d/2+.14 for s,d in UPS)),key=lambda q:abs(q-x))
for h,of in((.95,0),(2.6,1.35)):
    for x in np.arange(-250.6+of,-131.5,2.7):
        x=offstud(x) if of==0 else x
        z=zt(x)+h; yo_=ys('o',x,z); MRV+=[face(x,g*yo_,z,(0,g,0))@D_(yo_-ys('i',x,z),5.7) for g in(1,-1)]
    for y in np.arange(-36.4+of,37,2.7): MRV+=[onback(y,zt(-261)+h)@D_(Fd*math.cos(al),5.7),face(KO,y,57+h+.12+dip(y),(1,0,0))@D_(TT+4.5625+TI,5.7)]
S.add('mud ring rivet','paint_black',riv(.8125,5.7),MRV,tag='scaled')
# fire door ring between the sheets
def oo(w,h,r): return outline([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],r,6)
tk=Fd*math.cos(al)-TB_-TD-.01; S.add('fire door ring','forged',(ext(oo(DW+4.6,DH+4.6,DR+2.3),tk)-ext(oo(DW,DH,DR),20)).translate((0,0,-TB_-.005-tk/2)),Dm)
rr=np.array(oo(DW+2.3,DH+2.3,DR+1.15)+oo(DW+2.3,DH+2.3,DR+1.15)[:1]); S.add('fire door ring rivet','steel',riv(.8125,Fd*math.cos(al)),[Dm@t for t in walk([(a,b,0,0,0,1) for a,b in rr],2.9)])
# ================================================================== tubes, flues, ferrules
# Engineering 1916, p. 148, figs. 21 to 33: at the firebox both kinds are necked down to pass through copper ferrules .075 thick; the holes there have the size of the small tube, 2 1/4 in, so its neck is 2.10 outside. The flue's neck is not written: 4.58 outside by the scale of fig. 30, straight for 2 in, then widening in 4 1/4
def tubeb(r,w,rn,ln,lt,L_,b,n,bead=True):
    "fire tube along x from the back sheet (x=0) to the front (x=228): necked, set in the ferrule and beaded over behind; expanded and beaded in front"
    i=r-w; m=rn-w; return rev([(m,-.36),(rn-.02,-.42),(rn+b,-.40),(rn+b+.03,-.30),(rn+.02,-.255),(rn,-.2),(rn,ln),(r,ln+lt),(r,L_+.26),*([(r+.17,L_+.3),(r+.13,L_+.42)] if bead else [(r,L_+.5)]),(i,L_+(.4 if bead else .5)),(i,ln+lt),(m,ln)],'x',n=n)
S.add('fire tube','tube',tubeb(1.125,.125,1.05,1.1,.8,228,.24,16),[P(XB,y,z) for y,z in TUB if z>SZ-16.5],tag='borrowed'); S.add('fire tube','tube',tubeb(1.125,.125,1.05,1.1,.8,228,.24,16,False),[P(XB,y,z) for y,z in TUB if z<=SZ-16.5],tag='borrowed')          # outside printed; walls .125 and .148 borrowed from the E6s (Railway Age Gazette, Mechanical Edition, February 1914, p. 69)
S.add('superheater flue','tube',tubeb(2.75,.148,2.29,2.,4.25,228,.26,24),[P(XB,y,z) for y,z in FLU],tag='borrowed')
S.add('tube ferrule','copper',tube(2.245,2.105,.53,'x',c=0,n=16).translate((.015,0,0)),[P(XB,y,z) for y,z in TUB],tag='printed'); S.add('flue ferrule','copper',tube(4.725,4.585,.53,'x',c=0,n=24).translate((.015,0,0)),[P(XB,y,z) for y,z in FLU],tag='printed')
# ================================================================== superheater
o=1.05; EL=[P(0,y,z) for y,z in FLU]; xb_,xf_=-57.7,149.4          # the elements reach 17 ft 4 1/2 in back from the front tube sheet (plate XVII, fig. 55)
S.add('element pipe','tube',tube(1.5,1.2,xf_-xb_,'x',c=0,n=10).translate(((xf_+xb_)/2,0,0)),[t@P(0,a,b) for t in EL for a in(-o,o) for b in(-o,o)],tag='scaled')
def ubend(x,dx):
    "return bend from pass to pass, sockets over the pipe ends"
    pts=[(x,0,o),(x+dx,0,o),(x+dx,0,-o),(x,0,-o)]; s=pipe(pts,1.62,.95,8)-pipe([(x-dx*.1,0,o)]+pts[1:3]+[(x-dx*.1,0,-o)],1.18,.95,6); t=math.copysign(1.,dx)
    for g in(1,-1): s=s+tube(2.1,1.54,1.5,'x',n=20).translate((x-t*.3,0,g*o))
    return s
S.add('element return bend, firebox end','forged',ubend(xb_,-2.0),[t@P(0,a,0) for t in EL for a in(-o,o)],tag='scaled')
S.add('element return bend, front end','forged',ubend(xf_,1.9),[t@P(0,0,-o,90) for t in EL],tag='scaled')
xk=lambda k:152.9+3.02*k; F8=[P(0,c*g,0) for c in FC for g in(1,-1)]
for k,r in enumerate(sorted(FR,reverse=True)):
    zc=SZ+r; pts=[(xf_,o,zc+o),(xk(k),o,zc+o),(xk(k),1.62,min(zc+o+4.6,138)),(xk(k),1.62,139.7)]; rise=pipe(pts,1.5,2.2,10)-pipe([(xf_-1,o,zc+o)]+pts[1:3]+[(xk(k),1.62,140.5)],1.2,2.2,8)+rev([(.6,139.06),(1.0,139.06),(1.12,139.4),(1.12,139.6),(.95,139.995),(.645,140.2085),(.6,140.2085)],n=20).translate((xk(k),1.62,0))
    S.add(f'element return pipe, row {k+1}','tube',rise,F8,tag='scaled'); S.add(f'element steam pipe, row {k+1}','tube',rise.mirror((0,1,0)),F8,tag='scaled')          # steam goes down on the right of each pair, from the saturated fingers, and comes back hot on the left
CL=[P(xk(k),c*g,139.0) for k in range(5) for c in FC for g in(1,-1)]
S.add('element clamp','forged',ext(outline([(-1.05,-2.9),(1.3,-2.9),(1.3,2.9),(-1.05,2.9)],.9,3),.7).translate((0,0,-.3))-uni([cyl(1.56,3,c=0,n=24).translate((0,s*1.62,0))+box(3,1.56,3,0,(-1.5,s*1.62,0)) for s in(1,-1)])-cyl(.8,3,c=0,n=8),CL)
S.add('element clamp stud','steel',cyl(.75,4.2,n=8).translate((0,0,.4)),CL); S.add('element clamp nut','steel',nut(.75),[t@P(0,0,-.65,180) for t in CL])
sp=M.extrude(CS.batch_hull([CS.circle(1.0,10).translate((a,b)) for a in(-o,o) for b in(-o,o)])-CS.batch_boolean([CS.circle(.835,8).translate((a,b)) for a in(-o,o) for b in(-o,o)]+[CS.circle(.35,6)],U_),.6)+uni([box(.4,.5,1.2,0,(a*1.66,b*1.48,.6)) for a in(-1,1) for b in(-1,1)])
S.add('element support','cast',turn(sp,'x'),[t@P(x) for t in EL for x in(-49.,8.,72.,132.)])
# header: saturated chamber behind, superheated in front, fingers cored alternately under both
hb=ext(outline([(149.95,141.2),(151.2,140),(164.8,140),(165.6,141),(165.6,152.4),(164.4,153.4),(151.2,153.4),(149.95,152.2)],.8,4),59,'y',c=.15); ch=[box(5.7,57,8.2,.5,(153.7,0,148.3)),box(6.9,57,8.2,.5,(161.2,0,148.3))]
for c in FC:
    for g in(1,-1): ch+=[box(13.1,2.1,2.9,.3,(158.25,g*c-1.62,142.35)),box(4.8,2.1,3,0,(154.1,g*c-1.62,143.8)),box(13.1,2.1,2.9,.3,(158.25,g*c+1.62,142.35)),box(6.4,2.1,3,0,(161.2,g*c+1.62,143.8))]
ho=[(cyl(1.3,3,c=0,n=20)+rev([(0,-.8),(.955,-.8),(.955,-.5),(.65,-.2865),(0,-.2865)],n=20)).translate((xk(k),g*c+s*1.62,140.5)) for k in range(5) for c in FC for g in(1,-1) for s in(1,-1)]
bos=uni([cyl(12.4,1.6,'x',c=.1,n=36).translate((165.2,g*16,146.7)) for g in(1,-1)]+[cyl(13.6,.9,'x',c=.1,n=36).translate((151.2,0,146.69))]+[box(9,2.4,2.2,.3,(157.8,g*30.4,151.5)) for g in(1,-1)]+[box(1.1,.8,11.6,.2,(165.4,y,146.7)) for y in(-27,-23.4,-8.4,-4.2,0,4.2,8.4,23.4,27)]+[box(14,.9,.7,.2,(157.8,y,153.6)) for y in(-24,-16,-8,0,8,16,24)])
shc=lambda q: cylx(q,140,175,0,SZ); RP=[(x,g*a) for x in(154.6,161.2) for a in(24.,54.) for g in(1,-1)]; radp=lambda x,a,q: face(x,q*math.sin(math.radians(a)),SZ+q*math.cos(math.radians(a)),(0,math.sin(math.radians(a)),math.cos(math.radians(a))))
hd=(((hb+bos)^shc(38.45))+(uni([cyl(3.0,3.2,n=20).translate((0,0,-1.45)).transform(radp(x,a,39.1)[:3,:4]) for x,a in RP])^shc(39.2)))-uni([uni(ch)^shc(37.5)]+ho+[cyl(7,8,'x',c=0,n=36).translate((165,g*16,146.7)) for g in(1,-1)]+[cyl(8.5,3,'x',c=0,n=36).translate((149.5,0,146.69))]); hd=hd-(cylx(45,160.2,163.35,0,SZ)-cylx(38.7,160,164,0,SZ)); hd=hd-uni([cyl(2.7,1.6,'x',c=0,n=20).translate((166.4,g*c+t_*1.62,142.35)) for c in FC if c!=FC[2] for g in(1,-1) for t_ in(1,-1)]); S.add('superheater header','cast',hd,tag='scaled')          # grooved over the heads of the seam rivets
S.add('header hanger stud','steel',cyl(.875,4.6,n=8),[radp(x,a,40.6) for x,a in RP]); S.add('header hanger washer','steel',tube(2.1,.95,.3,n=14),[radp(x,a,41.13) for x,a in RP]); S.add('header hanger nut','steel',nut(.875),[radp(x,a,41.28) for x,a in RP])          # outside the shell, 41 in from its axis, on a washer hollowed to it
S.add('header finger plug','steel',_hex(1.4,.7,k=4).translate((0,0,.2))+cyl(2.6,.25,c=.03,n=20).translate((0,0,.125))+cyl(1.9,.85,c=.03,n=16).translate((0,0,-.4)),[face(165.6,g*c+t*1.62,142.35,(1,0,0)) for c in FC if c!=FC[2] for g in(1,-1) for t in(1,-1)])
S.add('dry pipe joint ring','cast',(cyl(14,1.7,'x',c=.05,n=40)-cyl(9.106,4,'x',c=0,n=40)-(cyl(20,1.1,'x',c=0,n=40)-cyl(9.98,2,'x',c=0,n=40)).translate((.85,0,0))).translate((149.1,0,146.69)))          # outer step .55 lower: the heads of the boiler builder's ten tap bolts sit on it
# ================================================================== arch tubes and brick arch
# after the American Arch Company, Locomotive Dictionary 1916, figs. 275 to 278 (p. 278, leaf n285) and p. 934 (leaf n941): tubes at most 18 in apart and at least 3 in outside, standing 3/8 to 1/2 in into the water,
# bricks from tube to tube, the side bricks from the outer tube up to the side sheet, about 60 degrees to it, their outer end shaped like a sled runner
YA=((-238,-215.4,-204,-196,-183),(21.,17.5,20.3,21.,21.)),((-238,-216.5,-209,-201.5,-189),(10.5,12.3,10.5,7.5,7.)),((-238,-216.5,-209,-199.5,-189),(0.,-6.1,-7.8,-7.2,-7.)),((-238,-213.8,-201.5,-189,-180),(-21.,-16.4,-19.5,-21.,-21.))          # each tube's way sideways, measured on fig. 40
EB=lambda d: (onback(0,AZ)@np.array((0,0,-d,1.)))[[0,2]]
def arch_tube(i,od=3.,e=0.):
    q=pt+nt*.96; E,E2=EB(TC-.88),EB(TC+4.); X,Y=YA[i]; f=PchipInterpolator(X,Y); xs=np.linspace(-233.5,-196.5,8); m=(a1[1]-E2[1])/(a1[0]-E2[0])
    w=[(q[0]+e*nt[0],Y[-1],q[2]+e*nt[2]),(a0[0],Y[-1],a0[1]),(a1[0],float(f(a1[0])),a1[1])]+[(x,float(f(x)),a1[1]+m*(x-a1[0])) for x in xs[::-1]]+[(E2[0],Y[0],E2[1]),(E[0]-e*inn[0],Y[0],E[1]-e*inn[2])]; return pipe(w,od,9 if od>2.9 else 9,14 if od>2.9 else 12)
for i in range(4): S.add('arch tube','tube',arch_tube(i)-arch_tube(i,2.64,1.),tag='scaled')
co_=uni([arch_tube(i,3.01) for i in range(4)])          # the lips rolled over at the tube's ends lie on the sheets
for y in AY: S.add('arch tube bead','steel',(cyl(3.8,.24,c=.06,n=20).transform(thr_at(pt+nt*.605,y)[:3,:4]))-co_,tag='assumed')
for y in AYB: S.add('arch tube bead','steel',(cyl(3.8,.24,c=.06,n=20).transform((onback(y,AZ)@P(0,0,-TC+.5))[:3,:4]))-co_,tag='assumed')
S.add('arch tube plug, throat','paint_black',_hex(2.4,.9,k=4).translate((0,0,.55))+cyl(3.18,1.3,n=20).translate((0,0,-.1)),[thr_at(po,y) for y in AY])
AA=np.eye(4); AA[:3,0]=(ad[0],0,ad[1]); AA[:3,2]=(an[0],0,an[1]); AA[:3,1]=np.cross(AA[:3,2],AA[:3,0]); AA[:3,3]=(a0[0],0,a0[1]); NR=7; blen=71./NR; b0=AL-2.75-71.          # seven rows of bricks, 71 in together, beginning 2 3/4 in ahead of the bend (figs. 39 and 40, scaled)
for ci,(yc,w) in enumerate(((0,14.),(14.,14.))):
    b=box(blen-.12,w-.14,4.4,.22,(0,0,1.75))-cyl(3.1,20,'x',c=0,n=18).translate((0,-w/2,0)); b=b-(cyl(3.1,20,'x',c=0,n=18).translate((0,w/2,0)) if ci<2 else M()); b=b-uni([box(2.4,1.3,9,.3,(x,y,0)) for x in(-2.2,2.2) for y in(-w*.2,w*.2)])
    for g in((1,-1) if yc else(1,)): S.add(['arch brick, middle','arch brick, intermediate','arch brick, side'][ci],'firebrick',b if (g>0)==(AA[1,1]>0) else b.mirror((0,1,0)),[P(0,g*yc,0)@AA@P(b0+(i+.5)*blen,0,0) for i in range(NR)],tag='assumed')
ca,sa=math.cos(math.radians(30)),math.sin(math.radians(30)); up_=1. if AA[2,2]>0 else -1.
for i in range(NR):          # side bricks: 30 degrees up from the outer tube, that is 60 to the sheet
    c=(AA@np.array((b0+(i+.5)*blen,0,0,1.)))[:3]; wall=min(ys('i',c[0]+dx,c[2]+dz) for dx in(-4.5,0,4.5) for dz in(6.,9.,12.))-21-.34; bot,top=-.45,3.95; Y=lambda s_,h: (s_*ca-h*sa,s_*sa+h*ca); L_=(wall+top*sa)/ca          # wall: free width from the tube's centre to the stay heads
    sec_=[Y(.3,bot),Y(L_-7.2,bot),Y(L_-5.2,bot+.25),Y(L_-3.6,bot+1.1),Y(L_-2.6,bot+2.3),(wall,Y(L_,top)[1]-2.),Y(L_,top),Y(2.6,top)]; q=CS([sec_])+CS([[Y(.3,bot),Y(2.6,top),(.07,Y(2.6,top)[1]),(.07,Y(.3,bot)[1])]]); q=q^CS([[(.07,-9),(40,-9),(40,40),(.07,40)]])
    b=M.extrude(q,blen-.12).translate((0,0,-(blen-.12)/2)).transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])-cyl(3.1,20,'x',c=0,n=18); hol=M.batch_boolean([box(2.4,1.3,9,.3,(x,y,-1.6)) for x in(-2.2,2.2) for y in(4.2,7.4)],U_).transform([[1,0,0,0],[0,ca,-sa,0],[0,sa,ca,0]]); b=b-hol
    for g in(1,-1): F_=P(0,g*21.,0)@AA@P(b0+(i+.5)*blen,0,0); m=np.array([[1.,0,0,0],[0,g*(1. if AA[1,1]>0 else -1.),0,0],[0,0,1.,0]]); S.add('arch brick, side','firebrick',b if m[1,1]>0 else b.mirror((0,1,0)),F_,tag='assumed')
# ================================================================== grate
# Engineering (London), 18 Aug 1916, plate XVI, figs. 47 to 50, and p. 149. Printed: 10 ft 6 in long, seventeen places a side at 7 in, the first and last 7 in from the sheets; centre bearer 5 in wide; drop grate 13 1/4 in wide. All else measured on figs. 47 to 50 (12.7 and 23.6 dots to the inch).
# Places 1 to 8 and 12 to 17 rock, in two sections a side: the two connecting bars have eight and six holes. Place 9 is one casting with the small fixed grate; the drop grate hinges in place 11
th=math.atan(-sl); GX=-255.9; GZ=zt(GX)+7./math.cos(th); Gm=P(GX,0,GZ,0,math.degrees(th)); LP=-7.7          # local frame: along the grate from the back sheet, across, square to it; zero is the line of the journals, 7 in above the ring's underside
U_1=[7.*i for i in range(18)]; ROCK=[1,2,3,4,5,6,7,8,12,13,14,15,16,17]; WL=lambda u,y,n: (Gm@np.array((u,y,n,1.)))[:3]
YA_,YB_=[4.+3.37*k for k in range(10)],[5.685+3.37*k for k in range(10)]
def fingers(s,ys_): return uni([M.batch_hull([box(.2,1.1,.4,0,(s*.9,y,.9)),box(.2,.7,.3,0,(s*.9,y,-.85)),box(.2,1.1,.4,0,(s*4.8,y,.9)),box(.2,.8,.3,0,(s*4.8,y,-.2))]) for y in ys_])
hubs=uni([cyl(2.2,.5,'y',n=20).translate((0,y,0)) for y in(3.0,36.55)]+[cyl(1.15,1.5,'y',n=16).translate((0,y,0)) for y in(2.45,37.5)])
gbody=box(2.1,33.2,1.9,.06,(0,19.78,.15))+M.batch_hull([box(1.9,33.0,.1,0,(0,19.78,-.8)),box(1.2,6.,.1,0,(0,19.78,-3.2))])+hubs
rockb=gbody+ext(bar((0,-.6),(0,LP),.9,.75),.9,'y',holes=[(0,LP,.82)]).translate((0,7.15,0))
for nm,I_,f in(('rocking grate bar',[2,3,4,5,6,7,8,13,14,15,16],fingers(-1,YA_)+fingers(1,YB_)),('rocking grate bar, first of a section',[1,12],fingers(-1,YA_+YB_)+fingers(1,YB_)),('rocking grate bar, front',[17],fingers(-1,YA_)+fingers(1,YA_+YB_))):
    S.add(nm,'cast',rockb+f,[Gm@P(U_1[i],0,0) for i in I_],both=True,tag='scaled')
S.add('grate lever pin','turned',cyl(.8,2.1,'y',n=10).translate((0,.05,0))+cyl(1.25,.22,'y',n=10).translate((0,-.95,0)),[Gm@P(U_1[i],7.5,LP) for i in ROCK],both=True); S.add('grate lever cotter','steel',cotter(.13,1.05),[Gm@P(U_1[i],8.42,LP,rz=90) for i in ROCK],both=True)
# connecting bars, each with a tail that takes the shaker rod below the cross bars
q1,q2=(23.8,-14.85),(99.5,-21.6)
for nm,I_,(uq,nq) in(('grate connecting bar, back',range(1,9),q1),('grate connecting bar, front',range(12,18),q2)):
    a,b=U_1[I_[0]],U_1[I_[-1]]; S.add(nm,'forged',ext(outline([(a-1.4,LP-1.3),(b+1.4,LP-1.3),(b+1.4,LP+1.3),(a-1.4,LP+1.3)],1.25,5),.55,'y',holes=[(U_1[i],LP,.82) for i in I_])+ext([(uq-1.9,LP-1.1),(uq+1.9,LP-1.1),(uq+.85,nq),(uq-.85,nq)],.55,'y')+cyl(1.7,.55,'y',n=16).translate((uq,0,nq))-cyl(.9,3,'y',c=0,n=12).translate((uq,0,nq)),Gm@P(0,7.92,0),both=True,tag='scaled')
# centre bearer in three lengths, four ribs with air slots between them; each length rests on the step of the next behind or before it, and with its feet on a cross bar
UC1,UC2=41.9,83.9
def cbear(a,b,foot,caps=()):
    s=box(b-a,5.,7.25,.06,((a+b)/2,0,-2.475)); I_=[i for i in range(1,18) if a<U_1[i]<b]
    ed=[a+.9]+[U_1[i]+d*(2.75 if i in caps else 1.35) for i in I_ for d in(-1,1)]+[b-.9]
    s=s-uni([box(e-d,.55,9,0,((d+e)/2,y,-2.4)) for d,e in zip(ed[::2],ed[1::2]) if e-d>1.2 for y in(-1.4,0,1.4)])-uni([box(1.35,1.4,1.9,0,(U_1[i],g*2.35,.95))+cyl(1.35,1.4,'y',c=0,n=16).translate((U_1[i],g*2.35,0)) for i in I_ for g in(1,-1)])
    if foot: s=s+uni([M.batch_hull([box(4.4,1.1,.2,0,(foot,g*1.75,-6.)),box(3.6,1.1,.2,0,(foot,g*1.75,-10.89))]) for g in(1,-1)])
    return s
step=lambda u0,u1: box(u1-u0,7,3.3,0,((u0+u1)/2,0,-5.75))
S.add('grate centre bearer, back','cast',cbear(1.95,47.2,UC1)-box(9,7,5.32,0,(45.2+4.5,0,-1.36))-box(4,7,5,0,(1.8,0,-5.82)),Gm,tag='scaled')
S.add('grate centre bearer, middle','cast',cbear(45.23,79.6,None,(9,11))-box(4,7,9,0,(45.23,0,-8.51))-box(5.,7,9,0,(79.6,0,-8.51)),Gm,tag='scaled')
S.add('grate centre bearer, front','cast',cbear(77.13,124.2,UC2)-box(5.,7,5.32,0,(79.63-2.5,0,-1.36))-box(4,7,5,0,(124.35,0,-5.82)),Gm,tag='scaled')
S.add('grate journal cap','cast',ext(outline([(-2.55,-1.1),(2.55,-1.1),(2.55,1.1),(-2.55,1.1)],1.05,6),.5,'z'),[Gm@P(U_1[i],1.36,1.41) for i in(9,11)],both=True,tag='scaled'); S.add('grate cap tap bolt','steel',head(.5)+shank(.5,1.9),[Gm@P(U_1[i]+d,1.36,1.665) for i in(9,11) for d in(-1.95,1.95)],both=True)
# side bearers with an oval hole for every journal: a bar is lifted out of the centre bearer first and then drawn out of its hole. Behind them the carriers, held to the ring by studs
UST=[6.69,27.31,47.94,60.88,78.94,99.56,120.19]          # seven stations a side: figures on fig. 53
sb=box(119.6,1.6,4.6,.06,(63.0,37.9,-1.0))+uni([cyl(3.3,1.6,'y',c=.05,n=28).translate((U_1[i],37.9,.75)) for i in range(1,18)])-uni([M.batch_hull([cyl(1.35,4,'y',c=0,n=16).translate((U_1[i],37.9,z)) for z in(0,.8)]) for i in range(1,18)])
S.add('grate side bearer','cast',sb,Gm,both=True,tag='scaled')
fire_=loft('i',-.012)
def inbox(s): return s.transform(Gm[:3,:4])^fire_
cr_=box(119.4,3.,7.7,0,(62.9,38.73+1.5,-3.13)); led=uni([ext([(38.9,-3.33),(37.1,-3.33),(37.1,-3.8),(38.9,-5.6)],3.,'x').translate((u,0,0)) for u in(17.,37.6,54.4,69.9,89.2,109.9)])
cs_=inbox(cr_+led); S.add('grate carrier, side','cast',cs_,both=True,tag='scaled')
S.add('grate carrier stud','steel',head(.75)+shank(.75,3.2),[Gm@face(u,38.7,-5.2+d,(0,-1,0)) for u,d in zip(UST,(-.2,.45,-.5,-.2,.5,-.5,.05))],both=True,tag='assumed')          # stations from fig. 53; up or down by half an inch so that each hole keeps .25 in and more of metal to the rivets of the ring
z1,z2=zt(-255)+5.6,zt(-256)-1.3; fx_=lambda z: bx(z)+Fd+.015; lipx=WL(5.6,0,0)[0]
led_=lambda u0,u1,um: box(u1-u0,5.,.8,.05,((u0+u1)/2,0,-3.73))+box(.9,5.,3.0,.05,(um,0,-5.4))
S.add('grate carrier, back','cast',ext([(fx_(z2),z2),(fx_(z1),z1),(fx_(z1)+1.,z1),(fx_(z2)+1.15,z2+.35),(fx_(z2)+.6,z2-.45)],66.,'y')+ext([(fx_(z2)+.02,z2),(fx_(z2)+1.15,z2+.35),(lipx,64.75),(lipx-.1,64.2),(fx_(z2)+.6,z2-.45)],78.8,'y')+led_(1.1,3.7,1.5).transform(Gm[:3,:4]),tag='scaled')
xv=xvi-.02; z3,z4=zt(-131)+7.,zt(-131)+.2; lipf=WL(120.4,0,0)[0]
S.add('grate carrier, front','cast',ext([(xv,z4),(xv,z3),(xv-1.,z3),(xv-1.15,z4)],66.,'y')+uni([ext([(xv,57.75),(xv,58.43),(-136.95,58.75),(-136.95,58.07)],26.9,'y').translate((0,g*25.95,0)) for g in(1,-1)])+led_(122.5,125.,124.7).transform(Gm[:3,:4]),tag='scaled')          # it reaches down in front of the ring and takes the flange of the pan on its lip; in the print the ring itself is 5 in deeper there
S.add('grate carrier stud','steel',head(.75)+shank(.75,3.0),[face(xv-1.02,y,zt(-131)+1.9,(-1,0,0)) for y in(-31.0,-25.6,25.7,31.1)],tag='assumed')
S.add('grate carrier stud','steel',head(.75)+shank(.75,3.0),[face(fx_(69.73)+1.03,y,69.73,(1,0,-.2567)) for y in(-28.3,-14.8,12.2,25.7)],tag='assumed')
# cross bars: under both bearers, cranked up to the ring and bolted to it, 3 7/8 by 2 1/8 with a web under each end
cbar=ext([(-18.4,-13.1),(18.4,-13.1),(29.9,-9.12),(44.6,-9.12),(44.6,-7.02),(29.9,-7.02),(18.4,-11.),(-18.4,-11.),(-29.9,-7.02),(-44.6,-7.02),(-44.6,-9.12),(-29.9,-9.12)],3.9,'x')+uni([ext([(g*17.9,-12.9),(g*18.6,-13.1),(g*39.8,-10.6),(g*39.8,-9.),(g*29.9,-9.)],.9,'x') for g in(1,-1)])
S.add('grate cross bar','forged',cbar,[Gm@P(u,0,0) for u in(UC1,UC2)],tag='scaled'); CBS=[(UC1,-9.12),(UC2,-9.63)]
S.add('grate cross bar stud','steel',head(.875)+shank(.875,3.9),[Gm@P(u+d,g*42.8,n,180) for u,n in CBS for d in(-1.15,1.15) for g in(1,-1)],tag='scaled')
# the small fixed grate with the fingers of place 9, and the drop grate cut away beside it
def slots(L): return uni([M.batch_hull([cyl(.6,5,c=0,n=10).translate((u,y,0)) for u in(a+.3,b-.3)]) for a,b,y in L])
yd=lambda u: 23.2+(u+13.2)/14.-0 if 0 else 23.2+(u-.95)*13.3/8.2          # the slanting edge, seen from place 9
pf=ext([(.6,3.35),(1.2,3.35),(1.2,23.2),(9.33,36.4),(.6,36.4)],1.9,'z').translate((0,0,.15)); L_=[(1.75,min(8.6,.95+(y-1.0-23.2)*8.2/13.3),y) for y in np.arange(26.2,35.4,1.13)]
S.add('fixed grate with the fingers of place 9','cast',gbody+fingers(-1,YA_)+pf-slots([q for q in L_ if q[1]-q[0]>.8])+cyl(2.2,.5,'y',n=20).translate((7,36.55,0))+cyl(1.15,1.5,'y',n=16).translate((7,37.5,0)),Gm@P(U_1[9],0,0),both=True,tag='scaled')
pd=ext([(-12.4,3.2),(1.1,3.2),(1.1,36.4),(-4.17,36.4),(-12.4,23.05)],1.9,'z').translate((0,0,.15)); ue=lambda y: -12.4 if y<23.05 else -12.4+(y-23.05)*8.05/13.05
SL_=[(ue(y+.35)+1.1,-6.75,y) for y in np.arange(4.7,33.,1.13) if not 9.7<y<13.7]+[(max(-5.85,ue(y+.35)+1.1),-1.45,y) for y in np.arange(4.7,35.4,1.13)]
drop=pd-slots([q for q in SL_ if q[1]-q[0]>.75])+hubs+box(1.6,32.6,1.6,0,(0,19.78,-1.2))+uni([M.batch_hull([box(.2,.7,.4,0,(-11.6,y,-.9)),box(.2,.7,.4,0,(.6,y,-.9)),box(6.,.7,.3,0,(-4.4,y,-2.5))]) for y in(5.,20.4)])+uni([ext(bar((-8.7,-.5),(-8.7,-2.6),.95,.85),.6,'y',holes=[(-8.7,-2.6,.9)]).translate((0,y,0)) for y in(10.9,12.5)])
S.add('drop grate','cast',drop,Gm@P(U_1[11],0,0),both=True,tag='scaled')
# its shaft lies across the engine under the wings of the pan, one arm for each drop grate, one hand lever outside on the left
SH=(83.65,-18.15); AP=(77.9,-13.2); DL=(U_1[11]-8.7,-2.6); d_=np.array(AP)-DL; Ld=np.hypot(*d_)
S.add('drop grate shaft','forged',cyl(1.75,65.,'y',n=20).translate((0,20.6,0)),Gm@P(SH[0],0,SH[1]),tag='scaled')
S.add('drop grate arm','forged',ext(bar((0,0),(AP[0]-SH[0],AP[1]-SH[1]),1.4,.85),.8,'y',holes=[(0,0,1.76),(AP[0]-SH[0],AP[1]-SH[1],.9)])+tube(3.0,1.76,1.3,'y').translate((0,-.2,0)),Gm@P(SH[0],10.7,SH[1]),both=True,tag='scaled')
S.add('drop grate arm taper pin','turned',taperpin(.375,3.3) if 'taperpin' in globals() else cyl(.375,3.3,n=10),[Gm@P(SH[0],g*10.1,SH[1],0,40) for g in(1,-1)],tag='assumed')
S.add('drop grate link','forged',ext(bar(DL,AP,.85,.85),.75,'y',holes=[(*DL,.9),(*AP,.9)]),Gm@P(0,11.7,0),both=True,tag='scaled')
S.add('drop grate pin','turned',cyl(.875,2.9,'y',n=12)+cyl(1.35,.25,'y',n=12).translate((0,1.35,0)),[Gm@P(DL[0],11.75,DL[1])],both=True); S.add('drop grate pin','turned',cyl(.875,2.6,'y',n=12)+cyl(1.35,.25,'y',n=12).translate((0,1.2,0)),[Gm@P(AP[0],11.1,AP[1])],both=True); S.add('drop grate cotter','steel',cotter(.13,1.2),[Gm@P(DL[0],10.42,DL[1],rz=90),Gm@P(AP[0],9.95,AP[1],rz=90)],both=True)
S.add('drop grate shaft hanger, inner','forged',box(3.6,2.9,.5,.05,(0,8.2,-13.37))+box(2.6,.5,6.9,.05,(0,9.4,-16.6))-cyl(1.8,5,'y',c=0,n=20).translate((-.25,9.,SH[1])),Gm@P(UC2,0,0),both=True,tag='scaled'); S.add('drop grate hanger bolt','steel',head(.625)+shank(.625,1.9),[Gm@P(UC2+d,7.75,-13.63,180) for d in(-1.1,1.1)],both=True)
S.add('drop grate shaft hanger, outer','forged',box(3.9,3.9,.5,.05,(0,42.55,-9.38))+box(2.6,.5,10.4,.05,(0,40.85,-14.3))-cyl(1.8,5,'y',c=0,n=20).translate((-.25,41.,SH[1])),Gm@P(UC2,0,0),tag='scaled')
S.add('drop grate shaft collar','steel',tube(2.6,1.76,.6,'y'),[Gm@P(SH[0],y,SH[1]) for y in(40.25,-11.65)],tag='scaled'); HL=np.array((56.6-SH[0],-6.2-SH[1]))
S.add('drop grate hand lever','forged',ext(bar((0,0),tuple(HL*34.6/np.hypot(*HL)),1.2,.7),.7,'y')+cyl(2.9,.7,'y',n=20)-cyl(1.76,3,'y',c=0,n=20),Gm@P(SH[0],52.55,SH[1]),tag='scaled')
uh=SH[0]+HL[0]; S.add('drop grate lever catch','forged',box(3.6,3.6,.45,.05,(0,42.6,-7.25))+M.batch_hull([box(3.6,.2,.45,0,(0,44.3,-7.25)),box(1.8,.2,.45,0,(0,54.3,-7.25))])+box(1.8,.45,2.8,.05,(0,54.2,-6.0))+box(1.8,.45,2.8,.05,(0,51.9,-6.0))-cyl(.52,4,'y',c=0,n=10).translate((0,53.,-4.95)),Gm@P(uh-1.,0,0),tag='scaled')
S.add('drop grate catch pin','turned',cyl(.5,3.2,'y',n=10)+cyl(.95,.25,'y',n=10).translate((0,1.65,0)),Gm@P(uh-1.,53.,-4.95),tag='assumed'); S.add('drop grate catch stud','steel',head(.625)+shank(.625,2.4),[Gm@P(uh-1.+d,42.8,-7.49,180) for d in(-1.1,1.1)],tag='scaled')
# shaker rods, straight, as fig. 48: back section |y| 7.9, front section 5.5, out through the slope of the pan to levers on one stand 10 5/8 in behind the ring; levers, stand and their pins are the crew's side (backhead)
fork=lambda t_: box(3.4,t_+1.1,1.9,.1,(1.0,0,0))-box(4.3,t_,3,0,(-.7,0,0))
def along(p,d): Fk=np.eye(4); Fk[:3,0]=d; Fk[:3,1]=(0,1,0); Fk[:3,2]=np.cross(d,(0,1,0)); Fk[:3,3]=p; return Fk[:3,:4]
for (uq,nq),yr in((q1,7.92),(q2,5.5)):
    p0=WL(uq,7.92,nq); e=np.array((-272.4,yr if yr<6 else 7.9,60.)); s0=p0+np.array((0,yr-7.92,0)); d=e-s0; l=np.linalg.norm(d); d/=l; m0=s0 if yr>6 else s0+d*9.
    w=[p0+d*2.6,e-d*2.6] if yr>6 else [p0+d*2.6,p0+d*5.,m0,e-d*2.6]          # the front bar hangs at |y| 7.9: a crooked end brings its rod inside, clear of the levers behind
    q=pipe(w,1.25,3.,10)+fork(.62).transform(along(p0,d))-cyl(.9,4,'y',c=0,n=12).translate(tuple(p0))+fork(.82).transform(along(e,-d))-cyl(.8,4,'y',c=0,n=12).translate(tuple(e)); S.add('shaker rod' if yr>6 else 'shaker rod, front section','forged',q,both=True,tag='scaled')
    S.add('shaker rod pin','turned',cyl(.875,2.5,'y',n=12)+cyl(1.35,.25,'y',n=12).translate((0,1.2,0)),P(p0[0],7.92,p0[2]),both=True); S.add('shaker rod cotter','steel',cotter(.13,1.15),P(p0[0],6.78,p0[2],rz=90),both=True)
# ================================================================== ash pan
# the self-clearing pan of Engineering 1916, plate XVI, figs. 51 to 54: one trough between the frames with a bottom like a W, its middle line 3 ft 5 1/2 + 2 1/2 in ahead of the trailing axle of the K4s (x -209), so x -165. Printed: front plate 2 ft 4 ahead of it, corner 2 ft 8 behind, low points 1 ft 8 each way and 1 ft 7 down, inside 11 1/2 each way, angles, shaft 2 ft 6 1/2 ahead and the next 2 1/2 further, seven stations along the ring. Heights and the wings are scaled (14.6 and 18.5 dots to the inch). Plates 1/4 in: assumed, no thickness is printed
def plate4(p,t):
    p=[np.array(q,float) for q in p]; n=np.cross(p[1]-p[0],p[2]-p[0]); n/=np.linalg.norm(n); return M.hull_points(np.array([q+n*t/2 for q in p]+[q-n*t/2 for q in p]))
def ang(p,q,u,v,leg=2.0,t=.28,leg2=None):
    "angle iron along p-q, legs along u and v"
    p,q,u,v=[np.array(w,float) for w in(p,q,u,v)]; d=q-p; l=np.linalg.norm(d); d/=l; u=u-(u@d)*d; u/=np.linalg.norm(u); v=v-(v@d)*d-(v@u)*u; v/=np.linalg.norm(v); A=lambda e,f: M.hull_points(np.array([p+a+b for a in(0*e,e) for b in(0*f,f)]+[q+a+b for a in(0*e,e) for b in(0*f,f)])); return A(u*leg,v*t)+A(u*t,v*(leg2 or leg))
def rowr(p,q,n,step=3.6): p,q=np.array(p,float),np.array(q,float); l=np.linalg.norm(q-p); k=max(2,int(l/step)); return [face(*(p+(q-p)*(i+.5)/k),n) for i in range(k)]
ar_=[]; PL='smokebox'; YB=11.625; zS=lambda x: 64.9-.568*(x+253.); wz=lambda x,y: zt(x)-10.+(abs(y)-13.3)*.1378; KS=.118; ysd=lambda z: YB+KS*max(0.,z-33.8); XFP=-137.05
def corner(x):          # where the side of the box meets the wing
    y=13.3
    for _ in range(6): y=ysd(wz(x,y))
    return y,wz(x,y)
xR=-239.
for _ in range(20): yR,zR_=corner(xR); xR=-253.+(64.9-zR_)/.568
xO=-249.
for _ in range(20): xO=-253.+(64.9-wz(xO,47.4))/.568
yF,zF_=corner(XFP); XE_=XFP-.13; yE,zE_=corner(XE_); s_=1/math.hypot(1,.568); nS=np.array((.568,0,1.))*s_; nSd=lambda g: np.array((0,g,-KS))/math.hypot(1,KS)
RHX=(-247.,-232.6)          # openings for the shaker rods, 4 1/2 in wide from 4 1/4 in off the middle (figs. 52 and 54)
yW=43.6; xW=xO+(47.4-yW)/(47.4-yR)*(xR-xO); xB=-236.          # behind x -242 the pan keeps inside |y| 44.2: brackets of the cab and pipes stand there
sp=plate4([(-254.3,-yW,zS(-254.3)),(-254.3,yW,zS(-254.3)),(xW,yW,zS(xW)),(xW,-yW,zS(xW))],.25)+M.hull_points(np.array([np.array((x,y,zS(x)))+nS*h for x,y in((xW,yW),(xW,-yW),(xR,yR-.14),(xR,-yR+.14)) for h in(-.125,.125)]))+plate4([(xR,-yR+.14,zS(xR)),(xR,yR-.14,zS(xR)),(-197.,YB-.14,zS(-197.)),(-197.,-YB+.14,zS(-197.))],.25)
rh=uni([box(RHX[1]-RHX[0],4.6,14,0,(sum(RHX)/2,g*6.5,zS(-239.8))) for g in(1,-1)]); S.add('ash pan slope plate',PL,sp-rh,tag='scaled')
fr_o=([M.hull_points(np.array([np.array((x,g*6.5+dy,zS(x)))+nS*h for x in(RHX[0]-1.1,RHX[1]+1.1) for dy in(-3.5,3.5) for h in(.13,.38)]))-rh for g in(1,-1)]); [S.add('ash pan rod hole frame',PL,q,tag='printed') for q in fr_o]; ar_+=[face(*(np.array((x,g*6.5+dy,zS(x)))+nS*.38),nS) for g in(1,-1) for x in(RHX[0]-.55,RHX[1]+.55) for dy in(-2.9,0,2.9)]
# wings under the ring to both sides, turned up at the edge: the air goes in along the whole length between the edge and the ring
cz=[(47.4,0),(49.5,.5),(51.,1.65),(51.7,3.1),(51.8,4.5)]; wg=M.hull_points(np.array([(x,y,z+h) for x,y,z in((xR,yR+.13,zR_),(XE_,yE+.13,zE_),(XE_,yW,wz(XE_,yW)),(xW,yW,wz(xW,yW))) for h in(-.126,.126)]))+plate4([(xB,yW-.02,wz(xB,yW)),(XE_,yW-.02,wz(XE_,yW)),(XE_,47.4,wz(XE_,47.4)),(xB,47.4,wz(xB,47.4))],.25)
for (a,e),(b,f) in zip(cz,cz[1:]): wg=wg+plate4([(xB,a,wz(xB,47.4)+e),(XE_,a,wz(XE_,47.4)+e),(XE_,b,wz(XE_,47.4)+f),(xB,b,wz(xB,47.4)+f)],.25)
S.add('ash pan wing',PL,wg,both=True,tag='scaled')
S.add('ash pan side plate, upper',PL,M.hull_points(np.array([np.array((x,y,z))+nSd(1)*h for x,y,z in((xR+.02,yR,zR_+.14),(XE_,yE,zE_+.12),(XE_,YB,33.8),(-197.,YB,33.8)) for h in(-.12,.12)])),both=True,tag='scaled')
SPX=[(-197.1,33.79),(-192.45,23.8),(-185.,13.9),(-170.1,27.95),(-165.,33.0),(-159.9,27.95),(-145.,13.9),(-137.19,22.5),(-137.19,33.79)]
S.add('ash pan side plate, hopper',PL,ext(SPX,.24,'y'),[P(0,g*YB,0) for g in(1,-1)],tag='scaled')
def cross(a,b,w=2*YB-.26,t=.25): a,b=np.array(a,float),np.array(b,float); return plate4([(a[0],-w/2,a[1]),(b[0],-w/2,b[1]),(b[0],w/2,b[1]),(a[0],w/2,a[1])],t)
S.add('ash pan hopper plate, back',PL,cross((-196.9,33.65),(-192.3,23.8))+cross((-192.3,23.8),(-185.1,14.15)),tag='scaled'); S.add('ash pan ridge plate',PL,cross((-169.95,28.2),(-165.,33.1))+cross((-165.,33.1),(-160.05,28.2)),tag='scaled'); S.add('ash pan hopper plate, front',PL,cross((-144.9,14.15),(-137.2,22.65)),tag='scaled')
fpz=57.95; zfl=lambda x: zt(x)-5.01; pf_=[(-yF+.14,zF_+.13),(-YB+.14,33.8),(-YB+.14,22.7),(YB-.14,22.7),(YB-.14,33.8),(yF-.14,zF_+.13),(47.3,wz(XFP,47.3)+.15),(47.3,fpz),(12.65,fpz),(12.65,zfl(XFP)-.26),(-12.65,zfl(XFP)-.26),(-12.65,fpz),(-47.3,fpz),(-47.3,wz(XFP,47.3)+.15)]; S.add('ash pan front plate',PL,ext(pf_,.25,'x').translate((XFP,0,0)),tag='scaled')
# angles, 2 x 2 x 1/4 inside, 2 x 2 1/2 x 3/8 below the wings (printed), with their rivets
XI=XFP-.135
for g in(1,-1):
    a,b=(XI,g*(yF-.16),zF_-.3),(XI,g*(YB-.16),34.2); S.add('ash pan corner angle, front',PL,ang(a,b,(-1,0,0),(0,-g,0),2,.25)+ang((XI,g*(YB-.16),34.6),(XI,g*(YB-.16),24.6),(-1,0,0),(0,-g,0),2,.25),tag='printed'); ar_+=rowr((XI-1.3,g*(yF+.13),zF_-2.5),(XI-1.3,g*(YB+.15),35),(0,g,-KS))+rowr((XI-1.3,g*(YB+.12),33),(XI-1.3,g*(YB+.12),25.4),(0,g,0))+[face(XFP+.125,g*(ysd(z)-1.5),z,(1,0,0)) for z in np.arange(26,46,3.8)]
    p0=np.array((-236.,g*(ysd(zS(-236.))-.16),zS(-236.)))+nS*.135; p1=np.array((-198.2,g*(YB+KS*(zS(-198.2)-33.8)-.16),zS(-198.2)))+nS*.135; S.add('ash pan corner angle, slope',PL,ang(p0,p1,nS,(0,-g,0),2,.25),tag='printed'); dd=(p1-p0)/np.linalg.norm(p1-p0)
    ar_+=rowr(p0+nS*1.3+np.array((0,g*.3,0)),p1+nS*1.3+np.array((0,g*.3,0)),(0,g,-KS))+rowr(p0-nS*.26+np.array((0,-g*1.4,0)),p1-nS*.26+np.array((0,-g*1.4,0)),-nS)
    q0,q1_=(xR+3.,g*(corner(xR+3.)[0]+.135),corner(xR+3.)[1]-.15),(XE_-.3,g*(yE+.135),zE_-.15); S.add('ash pan wing angle',PL,ang(q0,q1_,(0,g*KS*0,-1),(0,g,.1378),2.,.375,2.5),tag='printed'); q0,q1_=np.array(q0),np.array(q1_)
    ar_+=rowr(q0+(0,g*.24,-1.25),q1_+(0,g*.24,-1.25),(0,g,-KS))+rowr(q0+(0,g*1.6,.50),q1_+(0,g*1.6,.50),(0,-g*.1378,1))
S.add('ash pan front flange',PL,ext([(XFP-.12,zfl(XFP-.12)-.25),(-127.,zfl(-127.)-.25),(-127.,zfl(-127.)),(XFP-.12,zfl(XFP-.12))],25.4,'y')+uni([ext([(XFP+.14,zfl(XFP+.14)-.05),(-131.62,zfl(-131.62)-.05),(-131.62,fpz),(XFP+.14,fpz)],.25,'y').translate((0,g*12.575,0)) for g in(1,-1)]),tag='scaled')
S.add('ash pan front angle',PL,ang((XFP+.13,-12.,zfl(XFP)-.285),(XFP+.13,12.,zfl(XFP)-.285),(.99615,0,-.0877),(0,0,-1),2,.25),tag='assumed'); ar_+=rowr((XFP-.13,-11.6,51.2),(XFP-.13,11.6,51.2),(-1,0,0))+rowr((XFP+1.4,-11.6,zfl(XFP+1.4)),(XFP+1.4,11.6,zfl(XFP+1.4)),(.0877,0,.99615)); S.add('ash pan lip tap bolt','steel',head(.5)+shank(.5,1.25),[P(-129.4,y,zfl(-129.4)-.26,180) for y in(-10.75,-2.65,2.75,10.85)],tag='assumed')
# held by hooks from the ring at the seven stations, and behind by bolts through the lip of the grate's carrier
nw=lambda y: (-10.+(y-13.3)*.1378)*math.cos(th)-7.+.15
hk=ext([(40.6,-7.42),(44.,-7.42),(44.,-7.02),(40.6,-7.02)],2.4,'x')+ext([(40.6,-7.1),(41.,-7.1),(41.,nw(41.)+.1),(40.6,nw(40.6)+.1)],2.4,'x')+ext([(40.6,nw(40.6)),(44.,nw(44.)),(44.,nw(44.)+.4),(40.6,nw(40.6)+.4)],2.4,'x')
S.add('ash pan hook','forged',hk,[Gm@P(u,0,0) for u in UST[1:6]],both=True,tag='scaled'); S.add('ash pan hook stud','steel',head(.625)+shank(.625,2.3),[Gm@P(u,42.7,-7.43,180) for u in UST[1:6]],both=True,tag='assumed'); S.bolts('ash pan wing bolt',.5,[Gm@face(u,42.7,nw(42.7)+.4,(0,-.1378,1)) for u in UST[1:6]],grip=.67,both=True)
S.bolts('ash pan lip bolt',.5,[face(-252.2,y,64.95,nS) for y in(-36,-24,-12,12,24,36)],grip=1.0)
# --- the two swinging doors under the hoppers, each on two arms outside the box
PV=(-156.4,31.9); LF=(-150.4,15.7); Tp,Qp=np.array((-145.35,13.55)),np.array((-160.25,27.6)); LD=np.hypot(*(Qp-Tp)); ed_=(Qp-Tp)/LD; md_=np.array((-ed_[1],ed_[0])); md_=md_ if md_[1]>0 else -md_
on_=lambda s,n: Tp+ed_*s+md_*n
def poly(L,w): return ext([tuple(q) for q in L],w,'y')
door_=poly([on_(0,0),on_(LD,0),on_(LD,-.5),on_(0,-.5)],23.9)+uni([poly([on_(a,-.4),on_(b,-.4),on_(b,-1.4),on_(a,-1.4)],23.9) for a,b in((0,.8),(LD-.8,LD))])+uni([poly([on_(0,-.4),on_(LD,-.4),on_(LD,-1.4),on_(0,-1.4)],.8).translate((0,g*11.55,0)) for g in(1,-1)])
for g in(1,-1):          # the two slanting ribs of fig. 52
    a3,b3=on_(1.,-.9),on_(LD-1.,-.9); door_=door_+M.batch_hull([poly([on_(1.,-.4),on_(1.6,-.4),on_(1.6,-1.4),on_(1.,-1.4)],.7).translate((0,g*10.9,0)),poly([on_(LD/2,-.4),on_(LD/2+.6,-.4),on_(LD/2+.6,-1.4),on_(LD/2,-1.4)],.7).translate((0,g*.6,0))])+M.batch_hull([poly([on_(LD-1.6,-.4),on_(LD-1.,-.4),on_(LD-1.,-1.4),on_(LD-1.6,-1.4)],.7).translate((0,g*10.9,0)),poly([on_(LD/2,-.4),on_(LD/2+.6,-.4),on_(LD/2+.6,-1.4),on_(LD/2,-1.4)],.7).translate((0,g*.6,0))])
MX=np.diag([-1.,1,1,1]); MX[0,3]=-330.          # the back door is the front one seen in a mirror at x -165
arm_=M.batch_hull([cyl(2.3,.4,'y',n=24).translate((PV[0],0,PV[1])),poly([on_(1.5,.1),on_(1.9,.1),on_(1.9,-1.4),on_(1.5,-1.4)],.4),poly([on_(LD-1.2,.1),on_(LD-.6,.1),on_(LD-.6,-1.4),on_(LD-1.2,-1.4)],.4)])+M.batch_hull([cyl(1.7,.4,'y',n=20).translate((LF[0],0,LF[1])),poly([on_(3.,.1),on_(7.,.1),on_(7.,-1.),on_(3.,-1.)],.4)])-cyl(1.27,2,'y',c=0,n=20).translate((PV[0],0,PV[1]))-cyl(.78,2,'y',c=0,n=16).translate((LF[0],0,LF[1]))
mir_=lambda s: s.mirror((1,0,0)).translate((-330.,0,0)); DB=[on_(s,-.75) for s in(2.6,8.6,12.6,LD-2.)]
for nm,f in(('front',lambda s:s),('back',mir_)):
    fx=(lambda x: x) if nm=='front' else (lambda x: -330.-x)
    S.add(f'ash pan door, {nm}','cast',f(door_),tag='scaled'); S.add(f'ash pan door arm, {nm}','forged',f(arm_),[P(0,g*12.2,0) for g in(1,-1)],tag='scaled')
    S.add('ash pan door arm bolt','steel',head(.5)+shank(.5,1.2),[face(fx(q[0]),g*12.41,q[1],(0,g,0)) for q in DB for g in(1,-1)],tag='assumed')
    S.add('ash pan door pivot stud','turned',cyl(1.25,1.4,'y',n=20).translate((0,12.35,0))+cyl(2.2,.2,'y',n=20).translate((0,11.85,0))+cyl(.75,1.3,'y',n=12).translate((0,11.3,0))+cyl(1.9,.25,'y',n=20).translate((0,13.0-.12,0)) if 0 else cyl(1.25,1.0,'y',n=20).translate((0,12.26,0))+cyl(.75,1.9,'y',n=12).translate((0,11.8,0))+cyl(1.9,.25,'y',n=20).translate((0,12.6,0)),P(fx(PV[0]),0,PV[1]),both=True,tag='assumed'); S.add('ash pan door pivot nut','steel',nut(.75),[face(fx(PV[0]),g*11.49,PV[1],(0,-g,0)) for g in(1,-1)],tag='assumed')
# --- the shafts hang under the frame bar, whose underside is printed at z 29.4 (1 September 1916, fig. 97); by the scale of plate XVI they would lie at 31.9, and there they stand 1.1 under the bar as here. Bolts in the four tapped holes of fig. 97
# --- links and shafts: one shaft for each door, worked by hand levers outside the frame on the left. Pushed back the first opens the front door; drawn forward the second opens the back one by the long link and the hanging lever
S1,S2,F1,F2,R0_,R1_,LR=(-134.5,28.3),(-132.,28.3),(-135.4,15.7),(-133.1,20.9),(-192.3,32.8),(-194.9,18.5),(-330.-LF[0],LF[1])
def flat_(a,b,w,t,y,ha=.78,hb=.78): return ext(bar(a,b,w/2,w/2),t,'y',holes=[(*a,ha),(*b,hb)]).translate((0,y,0))
S.add('ash pan door link, front','forged',flat_(LF,F1,1.5,.4,13.05),both=True,tag='scaled'); S.add('ash pan door link, long','forged',flat_(F2,R1_,1.5,.4,13.05),both=True,tag='scaled'); S.add('ash pan door link, back','forged',flat_(R1_,LR,1.5,.4,14.15),both=True,tag='scaled')
S.add('ash pan door lever, hanging','forged',ext(bar(R0_,R1_,.95,.85),.5,'y',holes=[(*R0_,1.27),(*R1_,.78)]).translate((0,13.6,0)),both=True,tag='scaled'); S.add('ash pan lever stud','turned',cyl(1.25,1.65,'y',n=20).translate((0,13.0,0))+cyl(1.9,1.1,'y',n=20).translate((0,12.62-.25+.4,0))+cyl(.75,2.5,'y',n=12).translate((0,12.1,0)),P(R0_[0],0,R0_[1]),both=True,tag='assumed'); S.add('ash pan door pivot nut','steel',nut(.75),[face(R0_[0],g*11.49,R0_[1],(0,-g,0)) for g in(1,-1)],tag='assumed'); S.add('ash pan lever washer','steel',tube(1.9,.78,.15,'y'),[P(R0_[0],g*13.93,R0_[1]) for g in(1,-1)])
S.add('ash pan door shaft arm','forged',ext(bar(S1,F1,1.2,.85),.5,'y',holes=[(*S1,1.51),(*F1,.78)]).translate((0,13.6,0)),both=True,tag='scaled'); S.add('ash pan door shaft arm','forged',ext(bar(S2,F2,1.2,.85),.5,'y',holes=[(*S2,1.51),(*F2,.78)]).translate((0,13.6,0)),both=True,tag='scaled')
pin=lambda a,b: cyl(.75,b-a,'y',n=12).translate((0,(a+b)/2,0))+cyl(1.2,.22,'y',n=12).translate((0,b+.1,0))
S.add('ash pan link pin','turned',pin(12.75,13.95),[P(q[0],0,q[1]) for q in(F1,F2)],both=True); S.add('ash pan link pin, long','turned',pin(12.72,14.5),P(R1_[0],0,R1_[1]),both=True); S.add('ash pan door pin','turned',pin(11.95,13.35),P(LF[0],0,LF[1]),both=True); S.add('ash pan door pin, back','turned',pin(11.95,14.5)+tube(1.4,.74,1.5,'y',n=12).translate((0,13.17,0)),P(LR[0],0,LR[1]),both=True)
S.add('ash pan pin cotter','steel',cotter(.12,1.),[P(q[0],y,q[1],rz=90) for q,y in((F1,12.8),(F2,12.8),(R1_,12.78))],both=True)
S.add('ash pan door shaft','forged',cyl(1.5,54.,'y',n=20),[P(*[S1[0],0,S1[1]]),P(S2[0],0,S2[1])],tag='printed')
S.add('ash pan shaft arm taper pin','turned',cyl(.31,2.1,n=8),[P(q[0],g*13.6,q[1],0,90) for q in(S1,) for g in(1,-1)][:0]+[P(q[0],g*13.6,q[1],0,0) for q in(S1,S2) for g in(1,-1)],tag='assumed')
S.add('ash pan shaft bracket','forged',box(6.6,.5,9.6,.1,(-133.4,24.02,31.6))-uni([cyl(1.54,3,'y',c=0,n=20).translate((q[0],24,q[1])) for q in(S1,S2)]),both=True,tag='scaled'); S.add('ash pan shaft bracket bolt','steel',head(.625)+shank(.625,1.9),[face(x,g*24.28,z,(0,g,0)) for x,z in((-135.4,34.5),(-132.2,34.5),(-135.4,32.1),(-132.2,32.1)) for g in(1,-1)],tag='assumed')
S.add('ash pan shaft collar','steel',tube(2.3,1.51,.5,'y'),[P(q[0],-24.6,q[1]) for q in(S1,S2)],tag='assumed')
for q,y in((S1,25.05),(S2,26.25)): S.add('ash pan door hand lever','forged',tube(2.4,1.51,.9,'y',n=20).translate((q[0],y,q[1]))+pipe([(q[0],y,q[1]+1.),(q[0],y,37.2),(q[0],y+1.6,39.),(q[0],y+6.6,39.4)],.95,1.6,10),tag='scaled')
S.add('ash pan lever lock pin','turned',cyl(.44,3.25,'y',n=8).translate((0,25.475,0))+tube(1.4,1.,.2).translate((0,27.4,0)),[P(q[0]+.72+(.35 if q is S2 else 0),0,35.6) for q in(S1,S2)],tag='assumed')
keep=[]
for T in ar_:          # where two rows meet at a corner one rivet is enough
    if all(np.linalg.norm(T[:3,3]-q[:3,3])>1.1 for q in keep): keep.append(T)
ar_=keep; S.add('ash pan rivet',PL,riv(.5,.52,8),ar_)
# ================================================================== fire
def lump(r,n=13,q=.72): v=nr.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]; v*=nr.uniform(.78,1.08,(n,1))*r; v*=[1,nr.uniform(.8,1),q]; return M.hull_points(v)
LV=[lump(1.75,14,.86) for _ in range(5)]; PLc={(m,i):[] for m in('fire','brick','coal','soot') for i in range(5)}; pitc=3.05; G_={}
def near_(x,y): i,j=int(x//4),int(y//4); return [q for a in(-1,0,1) for b in(-1,0,1) for q in G_.get((i+a,j+b),())]
for ly in range(5):
    for i,x in enumerate(np.arange(-250.5,-131.,pitc*.9)):
        for y in np.arange(-36.4+(i%2)*pitc/2,36.6,pitc):
            x_=x+rnd.uniform(-.45,.45); y_=y+rnd.uniform(-.45,.45)*(abs(y)<36); z0=GZ+1.2+sl*(x_-GX); s=rnd.uniform(.82,1.12); e=max(abs(y_)/37.5,abs((x_+190)/60.)); R=1.75*(.62 if e<.62 else .70)*s
            if x_<bx(z0+5)+Fd+2.2: continue
            t=e+rnd.gauss(0,.085)+(.05 if ly>2 else 0); m='fire' if t<.60 else 'brick' if t<.80 else 'coal' if rnd.random()<.75 else 'soot'
            if ly==0 and rnd.random()<.5: m='soot'
            z=max([z0+.05+R]+[c+math.sqrt(max(0,(R+q)**2-(a-x_)**2-(b-y_)**2)) if (a-x_)**2+(b-y_)**2<(R+q)**2 else 0 for a,b,c,q in near_(x_,y_)]); G_.setdefault((int(x_//4),int(y_//4)),[]).append((x_,y_,z,R))
            if z>z0+R+3.3+2.9*max(0,e-.6)/.4+2.4*max(0,(-205-x_)/45.): G_[(int(x_//4),int(y_//4))].pop(); continue
            PLc[(m,rnd.randrange(5))].append(P(x_,y_,z,rnd.uniform(0,360),rnd.uniform(0,360),rnd.uniform(0,360))@np.diag([s,s,s,1.]))
ASH=[[] for _ in range(5)]
def ashheap(cx,cy,z0,rx,ry,h,n,sc=.55):
    for _ in range(n):
        a,q=rnd.uniform(0,2*PI),math.sqrt(rnd.random()); x,y=cx+rx*q*math.cos(a),cy+ry*q*math.sin(a); s_=sc*rnd.uniform(.6,1.5); ASH[rnd.randrange(5)].append(P(x,y,z0+h*(1-q)*rnd.uniform(.97,1)+s_*.9,rnd.uniform(0,360),rnd.uniform(0,360),0)@np.diag([s_,s_,s_*.8,1.]))
for c_ in(1,-1):          # what lies in the two hoppers
    f_=lambda x: -165.+c_*x; S.add('ash in the hopper','soot',M.batch_hull([box(1.2,22.4,.3,.1,(f_(20.),0,14.9)),box(12.5,22.6,.3,.1,(f_(18.6),0,21.6)),box(7.,12.,.4,.1,(f_(18.6),0,23.6))])); ashheap(f_(18.6),0,22.4,5.2,9.6,3.,120)
for k_ in range(110): s_=rnd.uniform(.3,.7); ASH[rnd.randrange(5)].append(AA@P(rnd.uniform(3,AL-8),rnd.uniform(-36,36),3.95+.82*s_,rz=rnd.uniform(0,360))@np.diag([s_,s_,s_*.6,1.]))      # soot and ash lying on the arch
for i in range(5): S.add('ash','lime' if i%2 else 'soot',LV[i],ASH[i])
mud=((body('o',bx,1,TB_*HX+.02,-.40,RO-TB_,-60.)^front('o',fxo,KO,TT*1.316+.02,-.40,RO-TT,TT+.02))-(body('i',bx,1,Fd-TD*HX-.03,.34,RI,-60.)^front('i',fxi,xvi,-TI*1.311-.03,.34,RI,-TI-.03)))
wx=np.arange(-275,-112,3.); mf=box(40,200,200,0,at=(-111.6,0,60.)); mud=((mud^prism([(x,zt(x)+3.52) for x in wx]+[(x,zt(x)+4.3+rnd.uniform(-.35,.7)) for x in wx[::-1]]))-mf)+(mud^mf^(dipped(3.52,4.5,12.,21.9)-dipped(4.4,4.4,11.8,21.6))); S.add('mud and scale on the ring','lime',mud-thr)
for (m,i),at in PLc.items():
    if at: S.add({'fire':'glowing coal','brick':'coal, dull red','coal':'coal, dark','soot':'clinker'}[m],m,LV[i],at)
from letin import give,_solid
def pierce(sheets,cuts):
    "holes in finished sheets, so that no disc of plate is left in the bore of a sleeve"
    for p in S.p:
        if p['name'] in sheets: g=(_solid(p['V'],p['F'])-uni(cuts)).to_mesh(); p['V'],p['F']=np.array(g.vert_properties[:,:3],np.float32),np.array(g.tri_verts,np.int32)
hole=lambda d,l: [cyl(d,3.,c=0,n=10).transform(T[:3,:4]) for T in l]
OUTER=('roof sheet','left side sheet','right side sheet','side seam inside strap','throat sheet','back head sheet','back head liner sheet','safety valve liner sheet','turret liner sheet','side seam outside strap'); pierce(OUTER,hole(1.71,FT)); pierce(OUTER,[cyl(1.76,3.,c=0,n=12).transform(T[:3,:4]) for T in FE])
pierce(('throat sheet',),[cyl(1.,40.,c=0,n=12).transform(T[:3,:4]) for T in BO.PST()])          # studs of the air pump bracket, level, tapped through the shell
give(S,[('grate side bearer','flexible stay body'),('ash pan front flange','ash pan front plate'),('side brace','flexible stay sleeve'),('drop grate hand lever','drop grate lever catch'),('inner throat sheet','staybolt*'),('inner throat sheet','flexible stay body'),('* inner side sheet','tube sheet flange rivet'),('back tube sheet','tube sheet flange rivet'),('* side sheet','throat flange rivet'),('ash pan front flange','ash pan lip tap bolt'),('mud ring','ash pan lip tap bolt'),('grate carrier, side','* inner side sheet'),('grate carrier, front','inner throat sheet'),('grate carrier, front','mud ring'),('grate carrier, front','grate carrier, side'),('ash pan front flange','grate carrier, front'),('* side sheet','washout seat bushing, painted'),('back head sheet','mud ring rivet'),('drop grate arm','drop grate shaft'),('ash pan door shaft arm','ash pan door shaft'),('ash pan slope plate','ash pan wing'),('grate side bearer','door sheet'),('ash pan link pin*','ash pan pin cotter'),('drop grate hand lever','drop grate catch pin'),('drop grate shaft hanger, outer','grate cross bar'),('side brace','side brace crowfoot'),('back head sheet','side brace crowfoot') if 0 else ('side brace crowfoot','back head *sheet'),('crown sheet','door sheet flange rivet'),('throat sheet','* side sheet'),('back head liner sheet','back head sheet'),('side seam inside strap','back head sheet'),('side brace','* side sheet'),('back head sheet','* side sheet'),('cross stay washer','* side sheet'),('flexible stay cap*','flexible stay body'),('long stay crowfoot','back head *sheet'),('ash pan wing angle','drop grate shaft'),('grate carrier, side','door sheet'),('grate carrier, side','inner throat sheet'),('grate side bearer','door sheet flange rivet'),('grate carrier, side','* flange rivet'),('ash pan *','ash pan rivet'),('ash pan *','ash pan lip bolt'),('ash pan *','ash pan wing bolt'),('ash pan *','ash pan hook stud'),('ash pan wing','drop grate shaft hanger, outer'),('ash pan side plate*','drop grate shaft'),('ash pan side plate*','ash pan door pivot stud'),('ash pan side plate*','ash pan lever stud'),('ash pan door, *','ash pan door arm bolt'),('ash pan door arm, *','ash pan door arm bolt'),('ash pan door shaft*','ash pan shaft arm taper pin'),('ash pan shaft bracket','ash pan shaft bracket bolt'),('ash pan shaft bracket','ash pan lever lock pin'),('ash pan door hand lever','ash pan lever lock pin'),('drop grate shaft','drop grate arm taper pin'),('drop grate arm','drop grate arm taper pin'),('grate carrier, *','grate carrier stud'),('grate carrier, *','mud ring rivet'),('grate carrier, *','staybolt*'),('grate carrier, *','flexible stay *'),('grate carrier, *','* rivet'),('grate carrier, *','ash pan lip bolt'),('* inner side sheet','grate carrier stud'),('door sheet','grate carrier stud'),('inner throat sheet','grate carrier stud'),('mud ring','* stud'),('grate centre bearer, *','grate cap tap bolt'),('grate journal cap','grate cap tap bolt'),('grate cross bar','grate cross bar stud'),('grate cross bar','drop grate hanger bolt'),('drop grate shaft hanger, *','grate cross bar stud'),('drop grate shaft hanger, *','drop grate hanger bolt'),('drop grate lever catch','drop grate catch stud'),('ash pan slope plate','shaker rod*'),('ash pan front angle','ash pan front plate'),('back head liner sheet','staybolt'),('back head liner sheet','flexible stay *'),('back head liner sheet','feed pipe *'),('back head liner sheet','back head liner rivet'),('back head sheet','back head liner rivet'),('turret liner sheet','crown stay'),('safety valve liner sheet','roof angle *'),('roof sheet','roof angle rivet'),('roof angle beside the safety valves','roof angle rivet'),('roof sheet','roof seam strap edge rivet'),('* side sheet','roof seam strap edge rivet'),('* side sheet','roof seam rivet'),('side seam * strap','roof seam *rivet'),('* side sheet','side brace palm rivet'),('side brace','side brace palm rivet'),('* crowfoot','* crowfoot rivet'),('back head sheet','* crowfoot rivet'),('back head liner sheet','* crowfoot rivet'),('safety valve liner sheet','crown stay'),('mud and scale on the ring','* sheet'),('fire door ring','door sheet'),('fire door ring','back head sheet'),('inner throat sheet','arch tube'),('arch tube bead','door sheet'),('arch tube bead','inner throat sheet'),
 ('brace rod','roof sheet'),('brace crowfoot','back head sheet'),('feed pipe flange in the back head','feed pipe inside'),('feed pipe flange in the back head','back head sheet'),
 
 
 
 
 ('cross stay washer','side seam inside strap'),('door sheet','mud ring rivet'),('throat sheet','mud ring rivet'),('* side sheet','expansion stay sleeve'),('* side sheet','expansion stay cap'),('roof sheet','expansion stay sleeve'),('* side sheet','flexible stay sleeve*'),('* inner side sheet','flexible stay body'),('back tube sheet','fire tube'),
 ('inner throat flange rivet','flexible stay body'),('feed pipe inside','feed pipe flange stud'),('* inner side sheet','mud ring rivet'),
 ('inner throat sheet','staybolt'),('washout sleeve','washout plug'),('mud ring','mud ring rivet'),('inner throat sheet','mud ring rivet'),('feed pipe flange in the back head','feed pipe flange stud'),('combustion chamber sheet','tube sheet flange rivet'),('back head sheet','back head flange rivet'),
 ('roof sheet','brace palm rivet'),('roof sheet','roof seam rivet'),('superheater header','header finger plug'),('superheater header','front tube sheet rivet'),('brace crowfoot','brace crowfoot rivet')])
from heap import settle
settle(S,['glowing coal','coal, *','clinker'],['rocking grate*','fixed grate*','drop grate*','grate *','*sheet','mud ring','fire door ring','arch tube*','arch brick*'])
settle(S,['ash'],['ash in the hopper','* hopper *','staybolt*','ash pan *','arch *','*sheet'],lift=9.)
BO.clearcut(S,{'damper link':['backhead/ash pan damper rod','backhead/damper rod floor plate']},.02); S.save()
