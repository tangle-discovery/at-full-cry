"""valvegear: Walschaerts gear of both sides, link brackets with their bearings, valve crossheads, reverse shaft with its bearings and counterbalance spring, reach rod with its rests and casing.

SOURCES AND SIZES (inches)
 printed    Railway Age Gazette, Mechanical Edition, April 1915 p. 164 fig. 16, the gear forgings of this class: eccentric rod 53 long; radius bar 88.875, lifted 14 ahead of the block; link foot on a radius of 18.25 round the trunnion, 4.86 behind it (from 6.5 behind the slot's arc)
           , slot 10.375 up and 11.5 down; combination lever 3.5 + 27; union link 14.03125; lifting link 13; taper gear pins with a 1.625 journal. Eccentric rod, link, radius bar, lifting link, combination lever and
            union link are the earlier solids drawn to that print (kit.old), kept as they were and opened for oil holes, keys and dowels.
 printed    Engineering, 1916, the K4s itself: 4 Aug p. 98 fig. 4 (planes of the gear, reverse shaft 50 ahead of the main axle and 73 above the rail); 15 Sept plate XXIV figs 143 to 150 (valve crosshead, its key, pin and guide);
            29 Sept plate XXVI figs 168 to 170 (link bracket as a box casting on the frame, both bearings of the reverse shaft of one form, counterbalance spring upright on the centre line under the deck); 4 Aug fig. 2 (one straight reach rod over the board, bent up behind the box at the cab).
 photograph Engineering, 15 Sept 1916 p. 256 fig. 166, a K4s from the side: lifting arm with a hub held by three bolts, guard strap round the rods, wells and pipes of the link bearings. Looked at for form only.
 input      travel 7 in full gear is the figure the railroad prints, and it sets how far the shaft turns: -.377 full forward. The check that does not depend on it: with the gear at .1 either way the middle of the valve crosshead's travel comes out 40.97 behind the middle of the cylinder (41.1 in full gear), and the guide printed for it on plate XXIV has its middle at 41.
 scaled     thicknesses of the link bracket, arms of the shaft, spring 5 1/2 over the coils, places of the rests of the reach rod.
 assumed    everything else: bolts, keys, cotters, oil cups, bushes, brasses, wall thicknesses inside the bracket, link block 4.6 long, place of the return crank's key, reach rod 2 in pipe (2.375 outside) with its couplings, all of the casing's plates and screws.
            Each piece carries its own tag.

JOINTS
 frame       link bracket's foot on top of the rail at z 59.27, x 30.7 to 48.3, cap screws at (32, 21), (36, 21), (46.9, 19.6), (46.9, 22.6); hole of 2 1/2 in through the deck at (46.4, 0) for the spring's rod, seat under the deck at z 57.9
 drivers     return crank sits on the end of the main pin, 5 3/4 dia, |y| 48 to 50.75, with their keyway; its clamp bolt lies half in a groove across the pin
 rods        union link runs on their sleeve on the wrist pin, middle |y| 52; the return crank is the collar of the main brass
 cylinders   the stuffing box head and the guide of the valve crosshead are theirs; valve spindle 2 in, taper end to x=-37.4 in the valve's own frame, key slot at -34.67; my crosshead takes it up with a key 5 3/4 long
 brakes      bay of 3.1 radius round (46.4, 0) from z 40 to 53.2 for the spring, 3.7 radius from z 32 to 39 for its follower
 frontend    casing and rear cover stand on the running board, z=89.08; notch in the right board for the reach arm, x 42.4 to 59, inner edge |y| 50.2; window |y| 46.2 to 51.6, z 92 to 102 in the front of the box at the cab
 boiler      the arm of the spring passes under the belly's jacket (z 75.2) with its highest point at 74.85
 backhead    the reach rod's rear eye 4.6 dia, 2.1 thick, on the pin of their nut (node reverse_nut), y -49, z 109.5

MOTION       nodes and formulas in MOTION.md; result of the check over a whole turn there too
"""
from kit import *
import layout as L
S=Sub('valvegear'); G=L.J['gear_K4s']; UN=lambda l: M.batch_boolean(l,m3.OpType.Add)
def Y(d,y0,y1,x=0,z=0,c=.05): return cyl(d,abs(y1-y0),'y',c,at=(x,(y0+y1)/2,z))
def X(d,x0,x1,y=0,z=0,c=.05): return cyl(d,abs(x1-x0),'x',c,at=((x0+x1)/2,y,z))
def Z(d,z0,z1,x=0,y=0,c=.05): return cyl(d,abs(z1-z0),'z',c,at=(x,y,(z0+z1)/2))
def B(x0,x1,y0,y1,z0,z1,c=.05): return box(x1-x0,y1-y0,z1-z0,c,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
def XZ(poly,y0,y1,holes=(),c=.06): return ext(poly,abs(y1-y0),'y',holes,c).translate((0,(y0+y1)/2,0))
def YZ(poly,x0,x1,holes=(),c=.06): return ext(poly,abs(x1-x0),'x',holes,c).translate(((x0+x1)/2,0,0))
def off(poly,d): return max(CS.non_zero([list(map(tuple,poly))]).offset(d,m3.JoinType.Miter).to_polygons(),key=len)
OUTB=(0,-1,0); INB=(0,1,0)
# The six forgings of the 1915 print were made at the planes of the older layout; they are read back in their own frames with the places they had then.
_OLDREST=dict(ecc_rod_R=(0.,-51.,47.,-.132214),link_R=(54.8959,-51.,58.11,.139961),radius_bar_R=(56.5359,-51.,49.5395,.23364),comb_lever_R=(144.5905,-49.75,67.,.472945),union_link_R=(142.9961,-51.25,41.,.140418),lift_link_R=(67.3729,-51.,65.4795,.21572))
def old(node,mat=None):
    import kit; k=L.NODES[node],L._N[node]['rest']; L.NODES[node]=L._N[node]['rest']=list(_OLDREST[node])
    try: return kit.old(node,mat)
    finally: L.NODES[node],L._N[node]['rest']=k
def one(node,mat): return max(old(node,mat),key=lambda q:q[2])[1]
def castle_(d,k=1.): s=castle(d); return s.scale((1,1,k)) if k!=1 else s
def gearpin(node,nm,x,z,w,D=1.875,J=1.625,gap=1.265,t=1.125,nutk=1.,hd=.28,key=0.,plug=True,crz=30,kl=.7):
    "the gear pin of the print: tapered in both cheeks, large end inboard, parallel journal between; washer, castle nut, cotter and a brass plug in its oil hole outboard"
    r=lambda h: D/2+h/24; F=face(x,-w,z,OUTB); a=.15+t*nutk+.3
    p=rev(([(0,-2*w-hd),(D/2+.22,-2*w-hd),(D/2+.27,-2*w-hd+.06),(D/2+.27,-2*w-.03)] if hd else [(0,-2*w+.02),(D/2-.01,-2*w+.02)])+[(D/2-.01,-2*w-(.03 if hd else -.02)),(r(0)-.09,-w-gap),(J/2,-w-gap),(J/2,-w+gap),(D/2-.16,-w+gap),(D/2-.21,-.01),(t/2,-.01),(t/2,a-.1),(t/2-.1,a),(0,a)])-cyl(.25,2*w+a,c=0).translate((0,0,a-w+0))-cyl(.2,J+.1,'x',0).translate((0,0,-w))
    S.pair(nm+' pin','ground',p,node,F,tag='printed'); S.pair(nm+' pin washer','steel',washer(t,.14),node,F); S.pair(nm+' pin castle nut','turned',castle_(t,nutk),node,F@P(0,0,.15)); S.pair(nm+' pin cotter','steel',cotter(.17,1.5*t+.45),node,F@P(0,0,.15+.88*t*nutk,rz=crz))
    if plug: S.pair(nm+' pin oil plug','brass',_plug(.3),node,F@P(0,0,a))
    if key: S.pair(nm+' pin key','steel',box(.4,kl,.25,.02),node,P(x,w-kl/2+.012,z)@_Rk(key)@P(D/2+.02))
def _Rk(a): return P(0,0,0,0,-a,0)
def _plug(d): return cyl(d,.25,c=0).translate((0,0,-.1))+M.extrude(CS([[(.62*d*math.cos(t),.62*d*math.sin(t)) for t in np.arange(6)*PI/3]]),.18)
def tbolt(nm,d,F,grip,nutk=1.,mat='turned',node=None,both=False,wash=True,cot=True,crz=0,**k):
    "fitted bolt with washer, castle nut and cotter; head on the plane z=0 of each place"
    F=[F] if isinstance(F,np.ndarray) else F; add=(lambda n,m_,s,at: S.pair(n,m_,s,node,at,**k)) if node else (lambda n,m_,s,at: S.add(n,m_,s,at,both=both,**k)); w=.12 if wash else 0
    add(nm,mat,head(d)+shank(d,grip+w+d*nutk+.28*d),F); N=[t@P(0,0,-grip,180) for t in F]
    if wash: add(nm+' washer','steel',washer(d,.12),N)
    add(nm+' nut',mat,castle_(d,nutk) if cot else nut(d),[t@P(0,0,w) for t in N])
    if cot: add(nm+' cotter','steel',cotter(max(.1,.14*d),1.5*d+.4),[t@P(0,0,w+.86*d*nutk,rz=crz) for t in N])
def _hexm(af,h): return M.extrude(CS([[(af/2/math.cos(PI/6)*math.cos(PI/3*(i+.5)),af/2/math.cos(PI/6)*math.sin(PI/3*(i+.5))) for i in range(6)]]),h)
def drill(so,F,d_,deep,spot=0,up=6.):
    "clearance holes for bolts standing at the places F (heads on local z=0), and a flat spot face of diameter spot round each"
    F=[F] if isinstance(F,np.ndarray) else F; c=cyl(d_+.03,deep+3,c=0).translate((0,0,1.5-deep/2)); c=c+cyl(spot,up,c=0).translate((0,0,up/2)) if spot else c
    return so-UN([c.transform(t[:3]) for t in F])
def split(rod,region):
    "one forging painted in two: the milled flute (darker, oily) and the ground rest"
    return rod-region, rod^region
# =============================================================== return (eccentric) crank, on the end of the main pin; node frame: main axle, y as on the engine
# Engineering, 29 Sept 1916, plate XXVII figs 181 to 183, K4s and L1s alike but for the length of the arm (the K4s one follows from the two circles, 28 and 15 in: 15.88). Printed: head 5 in radius and 2 3/4 thick, its foot 9 wide and 4 1/2 from the middle, seat 5 3/4, bolt 2 7/8 from the middle, slot to 7 1/2,
# arm 2 thick with a web of 1/2 between edges of 3/4, eye 3 1/2, pin 3 long. Scaled: bolt 1 3/8, arm's inner face 1/4 inside the head's. With the K4s planes the pin's middle comes out at 51.75, where the radius bar print has the gear. Place of the key assumed: on the outer end of the crank's radius.
cp,ep=np.array((14.,0)),np.array((0.,G['ecc'])); d=(ep-cp)/np.linalg.norm(ep-cp); n=np.array((-d[1],d[0])); q=lambda t,u,o=cp: tuple(o+d*t+n*u); ylo,yhi=-48.,-50.75; ye=-50.25; EL=float(np.linalg.norm(ep-cp)); yw=-49.25
CY=lambda dd,y0,y1: cyl(dd,abs(y1-y0),'y',c=0,n=96).translate((cp[0],(y0+y1)/2,cp[1]))
arm=CY(10.,ylo,yhi)+XZ(outline([q(1.2,4.5),q(4.5,4.5)+(.3,),q(4.5,-4.5)+(.3,),q(1.2,-4.5)]),ylo,yhi)+XZ(outline([q(4.3,4.45),q(5.,4.25)+(1.,),q(EL-.2,1.74),q(EL-.2,-1.74),q(5.,-4.25)+(1.,),q(4.3,-4.45)]),-48.25,ye)+Y(3.5,-48.25,ye,*ep)
pk=lambda g: XZ(outline([q(4.7+g,2.2-g)+(.4,),q(5.6,2.45-g)+(1.,),q(8.2,2.45-g)+(3.,),q(EL-2.1-g,1.22-g)+(.5,),q(EL-2.1-g,-1.22+g)+(.5,),q(8.2,-2.45+g)+(3.,),q(5.6,-2.45+g)+(1.,),q(4.7+g,-2.2+g)+(.4,)]),1,0)
def pock(y0,y1,g=0.): return pk(g).scale((1,abs(y1-y0),1)).translate((0,min(y0,y1),0))
an=math.degrees(math.atan2(n[1],n[0])); nv=(n[0],0,n[1]); cb=q(2.875,0); yb=(ylo+yhi)/2; ym=yw
arm=arm-CY(5.77,-46,-52)-pock(-48.,-49.)-pock(-49.5,-51.)-XZ([q(1,.16),q(7.5,.16),q(7.5,-.16),q(1,-.16)],-46,-52,c=0)-Y(.7,-46,-52,*q(7.5,0),c=0)-Y(2.62,-46,-52,*ep,c=0)-B(16.4,17.36,-52,-46,-.45,.45,0)
floor=pock(-49.505,-49.56,.03)-XZ([q(1,.17),q(7.5,.17),q(7.5,-.17),q(1,-.17)],-46,-52,c=0)-Y(.72,-46,-52,*q(7.5,0),c=0)
CBF=[face(cb[0]+n[0]*4.5,yb,cb[1]+n[1]*4.5,nv,60)]; arm=drill(drill(arm,CBF,1.375,9.2,2.75),[CBF[0]@P(0,0,-9.,180)],1.375,1.,2.75); S.pair('return crank','ground',arm-(Y(.4,-60,-40,ep[0]+d[0]*-1.32,ep[1]+d[1]*-1.32,c=0)^B(-20,20,ym-.86,-40,-30,30,0)),'ecc_crank',cut=False,tag='printed'); S.pair('return crank milled flute','forged',floor,'ecc_crank',cut=False)
S.pair('return crank key','steel',B(16.44,17.34,yhi+.05,ylo-.05,-.437,.437,.03),'ecc_crank',cut=False)
tbolt('return crank clamp bolt',1.375,CBF,9.+.12,node='ecc_crank',cut=False,wash=False,crz=90); S.pair('return crank clamp bolt washer','steel',tube(2.1,1.41,.115).translate((0,0,.0575)),'ecc_crank',CBF[0]@P(0,0,-9.0,180),cut=False)
DW=Y(.4,-60,-40,ep[0]+d[0]*-1.32,ep[1]+d[1]*-1.32,c=0)^B(-20,20,ym-.86,-40,-30,30,0); S.pair('eccentric pin','ground',rev([(0,1.97),(1.3,1.97),(1.3,.02),(1.17,.02),(1.17,-3.12),(.6875,-3.12),(.6875,-4.95),(.58,-5.05),(0,-5.05)],'y').translate((ep[0],ye,ep[1]))-DW-Y(.3,-51.75,-57,*ep,c=0)-Z(.25,ep[1]-1.5,ep[1]+1.5,ep[0],-51.75,c=0),'ecc_crank',cut=False,tag='printed')
E0=face(ep[0],ye-3.12,ep[1],OUTB)
S.pair('eccentric pin collar','turned',tube(3.6,1.42,.36,c=.08).translate((0,0,.2)),'ecc_crank',E0,cut=False); S.pair('eccentric pin castle nut','turned',castle(1.375),'ecc_crank',E0@P(0,0,.39),cut=False); S.pair('eccentric pin cotter','steel',cotter(.2,2.5),'ecc_crank',E0@P(0,0,1.595,rz=30),cut=False); S.pair('eccentric pin oil plug','brass',_plug(.36),'ecc_crank',E0@P(0,0,1.99),cut=False)
S.pair('eccentric pin dowel','steel',taperpin(.375,1.7),'ecc_crank',P(ep[0]+d[0]*-1.32,ym,ep[1]+d[1]*-1.32,90),cut=False)
# =============================================================== eccentric rod; frame: eccentric pin, x along the rod
rod=one('ecc_rod_R','steel'); RL=G['eccRod']; reg=B(3.4,RL-5.2,-.6,.6,-.88,.88,0)
hi,lo=split(rod,reg); S.pair('eccentric rod','ground',hi+(Y(3.7,-1.5,-1.37,c=0)-Y(3.25,-3,3,c=0))-Z(.22,1,5,c=0)-Z(2.05,4.44,7,c=0)-Z(.53,-2.25,-1.2,c=0)-Z(1.2,-4,-2.23,c=0),'ecc_rod',cut=False,tag='printed'); S.pair('eccentric rod fluted web','forged',lo,'ecc_rod',cut=False,tag='printed')
# the earlier solid had a collar at both ends of the bush: it could not have been pressed in, the outer collar is gone
for m_,s_,v_ in old('ecc_rod_R','bush'): S.pair('eccentric rod big end bushing','bronze',(s_-(Y(5,-1.6,-1.37,c=0)-Y(3.25,-3,3,c=0)))-Z(.22,1,3,c=0)-B(-.14,.14,-.9,.9,1.1,1.28,0),'ecc_rod',cut=False,tag='printed')
S.pair('big end oil cup','brass',rev([(0,0),(1.0,0),(1.0,.35),(1.18,.5),(1.18,1.2),(.95,1.2),(.95,.6),(.12,.5),(0,.5)])-cyl(.2,3,c=0),'ecc_rod',P(0,0,4.45),cut=False); S.pair('big end oil cup lid','brass',rev([(0,0),(1.28,0),(1.28,.2),(.9,.36),(.3,.42),(.3,.75),(0,.8)]),'ecc_rod',P(0,0,5.66),cut=False)
S.pair('big end bushing set screw','steel',head(.5,True)+shank(.5,.75),'ecc_rod',face(0,0,-2.24,(0,0,-1)),cut=False); S.pair('oil cup wick tube','copper',tube(.2,.11,3.0,n=10).translate((0,0,3.2)),'ecc_rod',cut=False)
gearpin('ecc_rod','link foot',RL,0,2.5,t=1.0,key=180.01)
# =============================================================== link; frame: trunnion, arc centre toward +x
lk=one('link_R','steel'); f0=(-4.86,-math.sqrt(18.25**2-4.86**2)); up,dn=G['slotUp'],G['slotDn']; R=G['bar']; arc=lambda z,o=0: R-math.sqrt((R+o)**2-z*z)
S.pair('link body','ground',lk-Z(.2,f0[1]+.5,f0[1]+5,f0[0],c=0),'link',tag='printed')
for m_,s_,v_ in old('link_R','bush'): S.pair('link foot bushing','bronze',s_-Z(.2,f0[1]+.5,f0[1]+2,f0[0],c=0),'link',tag='printed')
S.pair('link foot oil plug','brass',_plug(.36),'link',face(f0[0]+2.0,-1.25,f0[1]+1.8,OUTB))
LB=[(-3.05,3.25),(-3.05,-3.25),(-4.5,0)]
cheek=outline([(-3.0,4.5,1),(-1.9,4.5,1),(-1.6,2.6,.8),(1.0,2.0,1.2),(2.1,.8,.9),(2.1,-.8,.9),(1.0,-2.0,1.2),(-1.6,-2.6,.8),(-1.9,-4.5,1),(-3.0,-4.5,1),(-5.5,-1.3,1.2),(-5.5,1.3,1.2)])
for sg,nm in ((-1,'outer'),(1,'inner')):
    y=lambda a: sg*a
    c=XZ(cheek,y(2.75),y(3.5),c=.08)+turn(rev([(0,3.3),(2.0,3.3),(2.0,3.55),(1.62,4.35),(1.25,4.45),(1.25,6.72),(1.15,6.82),(0,6.82)]),'y' if sg>0 else '-y'); c=c-(Y(.64,-9,-4.7,c=0) if sg<0 else Y(.1,20,21))-UN([Y(1.02,2,9,*b,c=0) if sg>0 else Y(1.02,-9,-2,*b,c=0) for b in LB])-Y(.4,y(3),y(8),c=0)-Z(.22,-3,3,0,y(5.74),c=0)
    S.pair(f'link {nm} side plate with trunnion','ground',c,'link'); (S.pair(f'{nm} trunnion oil plug','brass',_plug(.45),'link',face(0,y(6.82),0,(0,sg,0))) if sg>0 else None)
    for k,(poly,b) in enumerate([([(-5.0,1.35),(-3.9,1.35),(-2.0,2.5),(-2.0,4.3),(-3.0,4.3)],LB[0]),([(-5.0,-1.35),(-3.0,-4.3),(-2.0,-4.3),(-2.0,-2.5),(-3.9,-1.35)],LB[1])]):
        S.pair(f'link {nm} spacer block','forged',XZ(outline(poly,.35),y(1.25),y(2.75),[(b[0],b[1],1.02)],c=.05),'link')
    S.pair(f'link {nm} spacer ferrule','forged',tube(1.9,1.02,1.5,'y',at=(LB[2][0],y(2.0),0)),'link')
S.pair('link through bolt','turned',head(1.)+shank(1.,8.0),'link',[face(b[0],3.5,b[1],INB) for b in LB]); S.pair('link through bolt castle nut','turned',castle_(1.,.72),'link',[face(b[0],-3.5,b[1],OUTB) for b in LB]); S.pair('link through bolt cotter','steel',cotter(.14,1.8),'link',[face(b[0],-3.5,b[1],OUTB)@P(0,0,.62,rz=20+40*i) for i,b in enumerate(LB)])
# =============================================================== link block (die); frame: die pin
h=G['dieHalf']; zs=np.linspace(-h,h,7); cur=lambda o: [(arc(z,-o),z) for z in zs]; wr=.24     # curved faces: hardened wear plates on a steel body
body=ext(outline([*cur(1.225-wr),*cur(-1.225+wr)[::-1]],0),2.48,'y',[(0,0,2.0)],.05)-Z(.25,.9,3,c=0)-Z(.25,-3,-.9,c=0)-UN([X(.12,-2,2,s*.6,z,c=0) for s in(-1,1) for z in(-1.2,1.2)])
S.pair('link block','steel',body,'die')
for s,nm in((1,'front'),(-1,'back')):
    pl=ext([*cur(s*1.225),*cur(s*(1.225-wr))[::-1]],2.48,'y',c=.03); sc=[face(arc(z,-s*1.225)+s*.0,y_,z,(s,0,0)) for z in(-1.75,1.75) for y_ in(-.75,.75)]
    pl=pl-UN([cone(.3,.62,.26).translate((0,0,-.1)).transform(t[:3]) for t in sc])-UN([X(.18,s*.5,s*2,0,z,c=0) for z in(-1.2,0,1.2)]); S.pair(f'link block {nm} wear plate','turned',pl,'die'); S.pair(f'{nm} wear plate countersunk screw','steel',cone(.28,.58,.2).translate((0,0,-.13))+cyl(.27,.7).translate((0,0,-.5))-box(.7,.07,.12,0),'die',sc)
S.pair('link block bushing','bronze',tube(2.0,1.67,2.48,'y')-Z(.22,.7,1.2,c=0)-Z(.22,-1.2,-.7,c=0)-UN([B(-.12,.12,-.85,.85,s*.8-.06,s*.8+.06,0) for s in(1,-1)]),'die'); S.pair('link block oil way wick','leather',cyl(.2,1.1),'die',[P(0,0,1.6),P(0,0,-1.6)])
# =============================================================== radius bar; frame: die pin, x along the bar
bar_=one('radius_bar_R','steel'); BL=G['bar']; la=G['liftAt']; S.pair('radius bar','ground',bar_-Z(.2,1.0,3,BL,1.25,c=0)-Y(.66,-4,4,8.5,0,c=0)-UN([Z(.31,-3,3,0,y,c=0) for y in(-1.9,1.9)]),'radius_bar',tag='printed')
for m_,s_,v_ in old('radius_bar_R','bush'): S.pair('radius bar front bushing','bronze',s_-Z(.2,.6,1.2,BL,1.25,c=0),'radius_bar',tag='printed')
S.pair('die pin','ground',rev([(0,-2.55),(.722,-2.55),(.776,-1.28),(.806,-1.26),(.806,1.26),(.88,1.28),(.93,2.5),(.9,2.56),(0,2.56)],'y')-UN([Z(.31,-3,3,0,y,c=0) for y in(-1.9,1.9)])-Y(.25,-3,2,c=0)-Z(.2,-2,2,c=0),'radius_bar',tag='printed'); S.pair('die pin keeper taper pin','steel',taperpin(.3,3.05),'radius_bar',[P(0,-1.9,0),P(0,1.9,0)]); S.pair('die pin oil plug','brass',M.extrude(CS([[(.24*math.cos(t),.24*math.sin(t)) for t in np.arange(6)*PI/3]]),.12),'radius_bar',face(0,-2.55,0,OUTB))
gearpin('radius_bar','lifting',la,0,2.5,t=1.125,key=.01); tbolt('radius bar fork distance bolt',.625,face(8.5,2.5,0,INB),5.0,node='radius_bar',wash=True); S.pair('radius bar fork distance tube','steel',tube(.95,.67,2.5,'y',at=(8.5,0,0)),'radius_bar')
S.pair('front eye oil cup','brass',rev([(0,0),(.42,0),(.52,.25),(.52,.55),(.36,.55),(.36,.2),(0,.2)]),'radius_bar',P(BL,1.25,2.3)); S.pair('front eye oil cup lid','brass',rev([(0,0),(.58,0),(.58,.1),(.2,.2),(.14,.36),(0,.38)]),'radius_bar',P(BL,1.25,2.86))
# =============================================================== lifting link; frame: lifting-arm pin, hangs along -z
LL=G['liftLink']; S.pair('lifting link','ground',one('lift_link_R','steel'),'lift_link',tag='printed')
for m_,s_,v_ in old('lift_link_R','bush'): S.pair('lifting link lower bushing','bronze',s_,'lift_link',tag='printed')
gearpin('lift_link','lifting arm',0,0,2.5,t=1.125,key=-90.01)
# =============================================================== combination lever; frame: valve crosshead pin
la3,va=G['lapArm'],G['valveArm']; _w=1.75; _lv=one('comb_lever_R','steel'); _lv=_lv+UN([Y(2.3,a*.766,a*_w,0,la3,c=0) for a in(1,-1)])
_pc=rev([(0,-2*_w-.5),(.95,-2*_w-.5),(.95,-2*_w-.03),(.87,-_w-.765),(.91,-_w-.7),(.91,-_w+.7),(.8,-_w+.765),(.75,0),(.75,.5),(0,.5)],n=96).transform(face(0,-_w,la3,OUTB)[:3])
_lv=_lv^YZ([(-1.5,-3.7),(-9,-3.7),(-9,-40),(-.4,-40),(-.4,-5.2),(.2,-2.3),(1.5,-1.5),(1.5,9),(-1.5,9),(-1.5,-3.7)][::-1],-5,5,c=0)          # PRINTED (Railway Age Gazette, Mech. Ed., April 1915, p. 164, fig. 16, No. 7): 3 1/2 over the fork, jaws 1 with 1 1/2 between, 3 thick at the valve crosshead's pin. Do not narrow it to win room. The full thickness ends 1 1/2 below the pin (print). Below, the inner face stands .4 outside the valve's plane
_lv=_lv+UN([Y(3.0,a*1.45,a*_w,0,la3,c=.03) for a in(1,-1)])          # the round bosses of the fork, 3 1/2 over
_lv=_lv-_pc-B(-.42,.42,.6,1.6,la3+.7,la3+1.2,0); S.pair('combination lever','ground',_lv-X(.43,-4,4,c=0),'comb_lever',tag='printed')
for m_,s_,v_ in old('comb_lever_R','bush'): S.pair('combination lever foot bushing','bronze',s_,'comb_lever',tag='printed')
gearpin('comb_lever','radius bar front',0,la3,_w,kl=.55,gap=.765,t=.875,nutk=.66,hd=0,key=90.01,plug=False,crz=90)
S.pair('valve crosshead pin','ground',rev([(0,-3.4),(.7,-3.4),(.745,-3.35),(.745,3.35),(.7,3.4),(0,3.4)],'y')-Y(.22,-5,2,c=0)-X(.43,-4,4,c=0),'comb_lever',tag='printed'); S.pair('valve crosshead pin set taper pin','steel',taperpin(.42,4.3),'comb_lever',P(0,0,0,0,90)) 
S.pair('lever foot oil plug','brass',_plug(.34),'comb_lever',face(0,-2.25,-va+2.6,OUTB))
# =============================================================== union link; frame: wrist-pin extension
UL=G['union']; S.pair('union link','ground',one('union_link_R','steel'),'union_link',tag='printed')
for m_,s_,v_ in old('union_link_R','bush'): S.pair('union link eye bushing','bronze',s_,'union_link',tag='printed')
S.pair('union link pin','ground',rev([(0,-2.9),(.42,-2.9),(.5,-2.8),(.5,-1.44),(.57,-1.42),(.6,-.78),(.62,-.77),(.62,.77),(.64,.78),(.6875,1.5),(.65,1.54),(0,1.54)],'y').translate((UL,0,0))-Y(.18,-4,1,UL,c=0),'union_link',tag='printed'); U0=face(UL,-1.5,0,OUTB); S.pair('union link pin washer','steel',washer(1.,.125),'union_link',U0); S.pair('union link pin castle nut','turned',castle(1.),'union_link',U0@P(0,0,.13)); S.pair('union link pin cotter','steel',cotter(.17,1.9),'union_link',U0@P(0,0,1.02,rz=25)); S.pair('union link oil plug','brass',_plug(.34),'union_link',P(0,0,2.15)); S.pair('union link pin key','steel',box(.32,.38,.24,.02),'union_link',P(UL-.72,1.3,0))

# =============================================================== valve crosshead, in the valve's own frame (origin at the spool centre; the lever pin at xp)
xp=L.NODES['comb_lever_R'][0]-L.NODES['valve_R'][0]; V='valve'          # -40.84; printed 41
# Engineering, 15 Sept 1916, plate XXIV figs 143 to 146: two arms 3 in apart, each 2 wide and 2 5/16 high, bored out 1 5/8 at both ends, a neck, and a barrel 3 in across that takes the taper of the stem and its key. Marked L1s there; the same guide and stem serve both classes.
xh=UN([B(xp-4.5,xp+5.5,*sorted((a*1.53,a*3.485)),-1.155,1.155,.06) for a in(1,-1)]+[B(xp+2.95,xp+5.3,-3.3,3.3,-.9,.9,.1),X(3.,xp+2.94,xp+8.25)])
_st=rev([(0,-37.45),(.79,-37.45),(.8225,-37.35),(.94,-32.55),(.94,-30),(0,-30)],'x',96)
xh=xh-_st-X(.5,xp+2,xp+4,c=0)-B(xp+5.345,xp+6.995,-.2,.2,-5,5,0)-UN([Y(1.77,a*1.4,a*4,xp,0,c=0) for a in(1,-1)])-UN([X(1.625,xp-5,xp-1.75,a*2.51,0,c=0)+X(1.625,xp+2.75,xp+6,a*2.51,0,c=0)+Z(.25,.7,2,xp,a*2.5,c=0) for a in(1,-1)])
S.pair('valve crosshead','ground',xh,V,tag='printed'); S.pair('valve crosshead bushing','bronze',tube(1.745,1.52,1.93,'y',n=48)-Z(.25,.5,2,c=0),V,[P(xp,a*2.5,0) for a in(1,-1)],tag='printed')
S.pair('valve spindle cotter key','steel',box(1.62,.37,5.25,.04)-Y(.17,-1,1,0,-2.06,c=0),V,P(xp+6.17,0,0),tag='printed'); S.pair('valve spindle cotter key split pin','steel',cotter(.14,.9),V,[P(xp+6.17,0,-2.06,90)@P(0,0,.24)])
# =============================================================== link bracket: a box beam over the frame and rods, head plate, bolted-on link bearings, guard strap (form after the E6s print; sizes assumed)
tx,tz,yg=G['trX'],40+G['trZ'],-L.Y_GEAR; bx0,bx1=38.5,44.5; BRK='paint_black'; SDY=1.85; GH=[(39.9,61.95),(39.9,65.5),(41.25,63.75)]
# Engineering, 29 Sept 1916, plate XXVI figs 168 to 170: a box casting on the top rail with its middle 41 1/2 ahead of the main axle, between the two drivers; deep over the frame, shallow over the rods, a block at the outer end 58 1/2 out.
O=[(-17.7,69.2,.5),(-58.5,69.2,.8),(-58.5,60.2,.8),(-44.4,60.2,1.2),(-43.6,62.4,1.5),(-36.4,62.4,3),(-34.5,59.27,1.2),(-17.7,59.27,.2)]
Oo=outline(O); Oi=off(Oo,-.85); beam=YZ(Oo,bx0,bx1)-YZ(Oi,bx0-1,bx1-.95,c=0)
ribs=[(-25.4,.7),(-33.8,.7),(-44.6,.8),(-46.6,.7),(-52.0,.7)]; beam=beam+(UN([B(bx0+.5,bx1-.5,y-w/2,y+w/2,50,70,0) for y,w in ribs])^YZ(Oo,bx0,bx1,c=0))
bosses=[(-21.6,64.,3.6),(-29.6,64.,3.8),(-39.6,65.6,1.9)]; beam=beam+UN([X(d_+1.4,bx1-1.3,bx1+.25,y,z)-X(d_,30,50,y,z,c=0) for y,z,d_ in bosses])-UN([X(d_,30,50,y,z,c=0) for y,z,d_ in bosses])
foot=UN([B(30.7,38.7,-24.3,-18.0,59.27,60.4),B(44.3,48.3,-24.3,-18.0,59.27,60.4)]+[XZ([(38.6,60.3),(38.6,62.6),(37.4,60.3)] if a>0 else [(44.4,60.3),(45.4,60.3),(44.4,62.0)],y-.3,y+.3,c=0) for a in(1,-1) for y in(-18.4,-23.9)])
VB=[(32.,-21.),(36.,-21.),(46.9,-19.6),(46.9,-22.6)]; VF=[face(x,y,60.4) for x,y in VB]
HB=[(y,z) for y in(-49.1,-54.9) for z in(62.0,65.75)]; SB=[(x,y) for x in(40.0,41.9) for y in(-19.6,-22.4,-44.9,-47.6)]
beam=beam+foot-UN([X(.92,30,50,y,z,c=0)+X(1.94,41.1,43.56,y,z,c=0) for y,z in HB]); beam=drill(beam,VF,1.,3,1.85,2.5)-UN([Y(.8,-63,-56,x,z,c=0) for x,z in GH])-UN([Z(.4,67.5,70,40.7,y,c=0) for y in(-56.4,-52.0)])-UN([Z(.78,66,70,x,y,c=0) for x,y in SB])
lug=ext(outline([(39.0,-60.3),(28.9,-60.3,.3),(28.9,-58.6,.5),(31.4,-58.6,1.0),(33.0,-57.0,1.0),(39.0,-55.4)]),2.2,'z',c=.08).translate((-.6,0,66.1)); beam=beam+((lug-Y(.9,-63,-55,29.4,66.1,c=0)).translate((0,SDY,0))^B(20,38.9,-70,-40,50,80,0)); beam=beam-UN([Z(.45,59,60.5,x,-32.6,c=0) for x in(40.2,42.4)]); S.add('link bracket casting',BRK,beam,both=True)          # two holes in the bottom flange for the clip of the sand pipe (mountings)
S.bolts('bracket foot cap screw',1.,VF,2.6,mat='turned',nuts=False,both=True)
S.add('bracket machined boss ring','turned',tube(3.0,2.2,.06,'x').translate((bx1+.27,0,0)) if 0 else tube(3.5,2.62,.05,'x').translate((bx1+.03,0,0)),[P(0,-35.3,63.3)],both=True)
def bearing(y0,y1,fy0,fy1,nm,sg,up):
    "gooseneck arm bolted to the front of the beam: it arches forward and falls to the link's trunnion (photograph of 1737); thick lips round a sunk web; the bearing cap hangs below on two studs. sg: side the trunnion comes from; up: how high the back arches"
    ym=(y0+y1)/2; w=y1-y0; arch=[(45.8,67.1+.15*up),(48.0,67.2+up,3),(51.0,65.8+up,5),(54.7,62.4+.7*up,4),(58.4,61.04,.8),(58.4,tz+.01),(51.5,tz+.01,.3),(50.6,59.84,2.5),(48.4,61.34,3),(45.8,61.54)]; prof=outline(arch,0,9)
    web=[(46.3,66.1+.2*up),(47.9,66.0+up,3),(50.4,64.8+up,4.5),(53.0,62.5+.7*up,2),(51.7,61.34,.8),(50.9,61.14,1.5),(48.6,62.64,3),(46.3,62.74)]
    a=XZ(prof,y0,y1,c=.14)-UN([XZ(outline(web,.4,9),*((y0-1,y0+.6) if k else (y1-.6,y1+1)),c=0) for k in(0,1)])+B(44.52,46.0,fy0,fy1,60.6,67.1+.15*up)+UN([XZ([(45.9,60.7 if t<0 else 65.),(45.9,62.0 if t<0 else 66.9),(47.6,62.0 if t<0 else 65.)],ym-.35,ym+.35) for t in(-1,1)])+Z(1.3,61.1,zt_[nm],tx,ym)
    hs=[(y,z) for y,z in HB if fy0<y<fy1]; a=drill(a-Y(3.1,y0-1,y1+1,tx,tz,c=0),[face(46.0,y,z,(1,0,0)) for y,z in hs],.875,3,1.75,1.7)-UN([Z(.78,57,60.3,tx+s*2.55,ym,c=0) for s in(1,-1)])-Z(.4,58,64,tx,ym,c=0); S.add(f'link bearing arm, {nm}','cast',a,both=True)
    cp_=XZ(outline([(51.7,tz-.03),(58.4,tz-.03),(58.4,57.04,.4),(57.4,56.74,.3),(56.7,55.74,1.5),(tx,55.14,1.5),(53.3,55.74,1.5),(52.7,56.74,.3),(51.7,57.04,.4)]),y0,y1)-Y(3.1,y0-1,y1+1,tx,tz,c=0)-UN([Z(.8,53,59,tx+s*2.55,ym,c=0)+Z(1.62,53,56.81,tx+s*2.55,ym,c=0) for s in(1,-1)]); S.add(f'link bearing cap, {nm}','cast',cp_,both=True)
    br=tube(3.1,2.56,w-.02,'y',at=(tx,ym,tz)); br=br+(tube(3.6,2.56,.14,'y',at=(tx,(y0-.08) if sg<0 else (y1+.08),tz)))-B(tx-3,tx+3,y0-1,y1+1,tz-.02,tz+.02,0)-Z(.3,59,63,tx,ym,c=0)-B(tx-.15,tx+.15,y0+.3,y1-.3,tz+1.2,tz+1.34,0)
    S.add(f'link bearing top brass, {nm}','brass',br^B(tx-3,tx+3,y0-1,y1+1,tz,tz+4,0),both=True); S.add(f'link bearing bottom brass, {nm}','brass',br^B(tx-3,tx+3,y0-1,y1+1,tz-4,tz,0),both=True)
    ss=[face(tx+s*2.55,ym,56.80,(0,0,-1)) for s in(1,-1)]; S.add('link bearing cap stud','steel',cyl(.75,4.3,c=.05).translate((0,0,-.9)),ss,both=True); S.add('link bearing cap nut','steel',nut(.75),ss,both=True); S.add('link bearing cap nut cotter','steel',cotter(.12,1.35),[t@P(0,0,.93,rz=20) for t in ss],both=True)
    tbolt('link bearing foot bolt',.875,[face(46.0,y,z,(1,0,0)) for y,z in hs],2.44,both=True)
zt_=dict(outer=63.44,inner=62.84); bearing(yg-6.75,yg-4.72,-58.5,-54.0,'outer',1,.8); bearing(yg+4.72,yg+6.75,-50.0,-44.9,'inner',-1,0.)
S.add('trunnion end cover','brass',rev([(0,0),(1.75,0),(1.75,.16),(1.2,.3),(0,.34)]),[face(tx,-58.2,tz,OUTB)],both=True) if 0 else S.pair('trunnion end washer','turned',tube(3.3,.66,.25,'y',at=(0,-6.95,0)),'link'); S.pair('trunnion end washer cap screw','steel',head(.625)+shank(.625,1.84),'link',face(0,-7.08,0,OUTB))          # they rock with the link
# guard strap outside the rods
# form from the 1914 photograph of 1737: a tapering forging, a flat arm back from its top to a second fixing, a shelf about 9 by 2 in at its foot reaching in under the main rod (thickness, taper and reach assumed)
SA=(29.4,66.1)
gs=XZ(outline([(42.95,68.6,.5),(37.6,68.6,.3),(36.6,67.2,.8),(28.3,67.2,1.05),(28.3,65.0,1.05),(37.3,65.0,1.6),(38.95,62.4,1.2),(39.05,25.35),(42.75,25.35)]),-60.95,-60.35,c=.1)
FF=[face(x,-61.55,z,OUTB) for x,z in((40.0,26.3),(41.8,26.3),(40.9,27.6))]; ft=XZ(outline([(38.7,24.7,.3),(50.9,24.7,.4),(50.9,25.7,.5),(47.0,26.9,3),(43.4,27.0,.8),(42.9,28.4,.6),(38.9,28.4,.6),(38.7,27.0)]),-61.55,-60.97,c=.12)+B(38.75,50.6,-61.5,-46.5,24.7,25.32,.1)+B(38.75,50.6,-47.1,-46.5,24.7,26.0,.1)+UN([YZ(outline([(-61.0,25.0),(-61.0,26.6),(-60.3,26.6,.3),(-59.2,25.8,1.0),(-55.5,25.0)]),x-.3,x+.3) for x in(44.6,48.6)])
gs=drill(gs-UN([Y(.8,-63,-58,x,z,c=0) for x,z in GH]),[face(SA[0],-60.95,SA[1],OUTB)],.875,3)-UN([Y(.66,-63,-58,x,z,c=0) for x,z in((40.0,26.3),(41.8,26.3),(40.9,27.6))]); ft=drill(ft,FF,.625,3); GD=P(0,SDY); S.add('rod guard strap',BRK,gs,[GD],both=True); S.add('rod guard foot','cast',ft,[GD],both=True); S.bolts('guard foot bolt',.625,[GD@f for f in FF],1.2,both=True); S.bolts('guard strap bolt',.75,[GD@face(x,-60.95,z,OUTB) for x,z in GH],1.5,both=True); tbolt('guard strap arm bolt',.875,GD@face(SA[0],-60.95,SA[1],OUTB),2.35,both=True)
# =============================================================== reverse shaft: node frame x along the lifting arms, origin on the shaft at y=0
sx,sz=G['trX']-G['shaftBack'],40+G['shaftZ']; RS='reverse_shaft'; two=[np.eye(4),mir(np.eye(4))]; LA=G['liftArm']; YB=(21.,46.25); YA=-L.Y_GEAR      # bearings 21 (printed) and 46 1/4 (scaled) from the middle; the arm stands in the plane of the gear (figs 169, 170)
def rs(nm,mat,so,at=None,**k): at=[np.eye(4)] if at is None else at; S.add(nm,mat,so,list(at)+[mir(t) for t in at],node=RS,**k)
shaft_=(rev([(0,-56.1),(1.0,-56.1),(1.1,-56.0),(1.125,-53.4),(1.5,-53.3),(1.5,-48.9),(1.85,-48.7),(1.85,48.7),(1.5,48.9),(1.5,53.3),(1.125,53.4),(1.1,56.0),(1.0,56.1),(0,56.1)],'y')-UN([B(-.3,.3,*sorted((a*48.9,a*53.6)),1.2,2,0) for a in(1,-1)])-UN([tube(3.8,3.585,5.42,'y',c=0,at=(0,s_*YB[0],0)) for s_ in(1,-1)])-UN([tube(3.8,3.585,4.32,'y',c=0,at=(0,s_*YB[1],0)) for s_ in(1,-1)]))
F0=face(0,-53.02,0,OUTB); shaft_=shaft_-UN([cyl(.44,8,c=0).transform((t@F0@P(0,0,1.75,rz=15)@P(0,0,0,90))[:3]) for t in two[:1]])-cyl(.44,8,c=0).transform((mir(F0)@P(0,0,1.75,rz=15)@P(0,0,0,90))[:3]); SPB=(-3.64,-1.4); shaft_=shaft_+(XZ(bar((0,0),SPB,1.84,1.5),-.75,.75)-Y(1.55,-5,5,*SPB,c=0)); S.add('reverse shaft','forged',shaft_,[np.eye(4)],node=RS)
rs('shaft journal','ground',tube(3.70,3.605,5.4,'y'),[P(0,-YB[0],0)]); rs('shaft journal','ground',tube(3.70,3.605,4.3,'y'),[P(0,-YB[1],0)])
rs('shaft collar','turned',tube(5.0,3.72,.9,'y',c=.08)-Z(.5,1,4,c=0),[P(0,-17.75,0),P(0,-24.3,0,0,70)]); rs('shaft collar set screw','steel',_hexm(.6,.5).translate((0,0,2.45))+cyl(.5,.6,c=0).translate((0,0,2.17)),[P(0,-17.75,0),P(0,-24.3,0,0,70)])
# lifting arm in the plane of the gear, arched over the head of the link (fig. 168); on the right side the reach arm is forged in one with it and bends inward above the shaft (fig. 170)
t_=np.linspace(0,1,15); cx_=LA*t_; cz_=3.7*np.sin(PI*t_**.8); hw_=np.interp(t_,[0,.12,.3,.55,.85,1],[2.6,2.5,2.3,2.0,1.6,1.45]); dx,dz=np.gradient(cx_),np.gradient(cz_); L_=np.hypot(dx,dz); upc=[(x-w*b/l,z+w*a/l) for x,z,a,b,l,w in zip(cx_,cz_,dx,dz,L_,hw_)]; lw_=np.interp(t_,[0,.12,.3,.55,.85,1],[2.0,1.9,1.8,1.7,1.55,1.45]); loc=[(x+w*b/l,z-w*a/l) for x,z,a,b,l,w in zip(cx_,cz_,dx,dz,L_,lw_)]
prof=upc+loc[::-1]; plan=outline([(-3.4,-53.0),(12.,-53.0,4),(15.2,YA-1.24,3),(21.5,YA-1.24),(21.5,YA+1.24),(14.6,YA+1.24,3),(11.4,-50.5,4),(-3.4,-50.5)],0,8)
arm=(XZ(prof,-54,-49)^ext(plan,24,'z',c=0).translate((0,0,2)))+Y(3.8,YA-1.24,YA+1.24,LA,0)+Y(5.7,-53.0,-50.45,0,0)
RAL=G['reachArm']; YR=-48.625; up_=XZ(outline([(-2.3,1.0),(-2.1,6.,3),(-1.35,RAL-1.0),(1.35,RAL-1.0),(2.1,6.,3),(2.3,1.0)],0),-54,-46)^YZ(outline([(-52.75,.5),(-52.75,6.2,2),(YR-.78,11.,3),(YR-.78,RAL+3),(YR+.78,RAL+3),(YR+.78,10.2,3),(-50.6,5.0,2),(-50.6,.5)],0,8),-4,4,c=0)
LR3=[(2.3,3.1),(4.2,1.9),(5.7,4.1)]; HP=Y(5.7,-51.24,-48.95)+(XZ(prof,-51.24,-50.0)^B(-1.6,7.2,-60,-40,-1,9,0)); HP=HP-cyl(3.02,15,'y',c=0,n=96,at=(0,-52.5,0))-B(-.31,.31,-60,-45,1.2,1.85,0)-UN([Y(.9,-60,-45,x,z,c=0) for x,z in LR3]); rs('hub of the lifting arm','forged',HP); nb_=[face(x,-53.0,z,OUTB) for x,z in LR3]; ofs=B(-3.6,8.6,-51.25,-40,-6,4.9,0)+B(2.35,8.6,-51.25,-40,4.8,9,0)
hole=lambda a: (a-ofs-UN([Y(.9,-60,-45,x,z,c=0) for x,z in LR3]))-cyl(3.02,11,'y',c=0,n=96,at=(0,-54.5,0))-Z(.4,1.0,3,LA,YA,c=0)-Y(2.0,-54,-48,LA,0,c=0)-B(-.31,.31,-60,-49,1.2,1.85,0)
S.add('lifting arm','ground',hole(arm),[mir(np.eye(4))],node=RS); S.add('reverse shaft arm, lifting and reach arm in one','ground',hole(arm+up_+Y(3.4,YR-.78,YR+.78,0,RAL))-Y(1.95,-51,-46,0,RAL,c=0),[np.eye(4)],node=RS); S.add('reach arm bushing','bronze',tube(1.95,1.60,1.56,'y',at=(0,YR,RAL)),[np.eye(4)],node=RS)
rs('lifting arm bolt','turned',head(.875)+shank(.875,3.0+.86),nb_); rs('lifting arm bolt nut','steel',nut(.875),[t@P(0,0,-3.0,180) for t in nb_])
rs('lifting arm key','steel',B(-.3,.3,-53.0,-49.0,1.2,1.84,.02)); rs('lifting arm end bushing','bronze',tube(2.0,1.68,2.44,'y',at=(LA,YA,0)))
rs('reverse shaft end washer','turned',tube(4.6,3.04,.3,c=.06).translate((0,0,.17)),[F0]); rs('reverse shaft end nut','turned',castle_(2.25,.72),[F0@P(0,0,.33)]); rs('reverse shaft end cotter','steel',cotter(.22,3.7),[F0@P(0,0,1.75,rz=15)]); rs('lifting arm oil plug','brass',_plug(.36),[face(LA,YA,1.88)])
# the spring arm in the middle is forged on the shaft (fig. 170 shows it no thicker than the shaft): the jacket of the boiler lies 2 1/4 in over the shaft's axis. Its pin stands 3.6 behind the shaft (fig. 169: the spring about 46 1/4 ahead of the main axle) and 1.4 below it, so that the arm stays clear of the jacket in full gear
# --------------------------------------------------------------- shaft bearings (fixed): one form for all four, on top of the bracket, split upright, cap in front with a bolt above and one below (figs 168, 170)
OBH=[sz+2.75,sz-2.75]
for yb,w_,nm in((-YB[0],2.6,'inner'),(-YB[1],2.1,'outer')):
    OBF=[face(51.45,yb,z,(1,0,0)) for z in OBH]; a_,b_=yb-w_,yb+w_
    ob=XZ(outline([(38.5,69.22),(44.5,69.22),(46.8,69.35,1),(sx-.03,69.65),(sx-.03,76.35),(46.8,76.35,1.5),(45.2,73.8,2),(43.4,70.4,1.),(38.5,70.4,.3)]),a_,b_)-Y(4.6,a_-1,b_+1,sx,sz,c=0)-UN([X(.9,40,60,yb,z,c=0)+B(43.6,46.96,yb-1.05,yb+1.05,z-.98,z+1.14,0) for z in OBH])-UN([Z(.78,64,72,x,y,c=0) for x,y in SB if a_<y<b_])
    S.add(f'reverse shaft bearing, {nm}',BRK,ob,both=True); oc=XZ(outline([(sx+.03,69.65),(51.4,69.65,.4),(51.8,71.05,.4),(53.2,71.75,1.5),(53.6,sz,1),(53.2,74.35,1.5),(51.8,74.95,.4),(51.4,76.35,.4),(sx+.03,76.35)]),a_,b_)-Y(4.6,a_-1,b_+1,sx,sz,c=0)-Z(.4,74,78,48.6+3.2,yb,c=0); oc=drill(oc,OBF,.875,3,1.75); S.add(f'reverse shaft bearing cap, {nm}',BRK,oc,both=True)
    l2=tube(4.6,3.74,2*w_+.1,'y',at=(sx,yb,sz)); S.add('reverse shaft bearing liner','brass',l2^B(40,sx-.02,-60,-10,60,80,0),both=True); S.add('reverse shaft bearing liner','brass',l2^B(sx+.02,60,-60,-10,60,80,0),both=True)
    tbolt('reverse shaft bearing bolt',.875,OBF,4.48,both=True,crz=60); S.bolts('shaft bearing cap screw',.75,[face(x,y,70.41) for x,y in SB if a_<y<b_],2.0,mat='turned',nuts=False,both=True)
    for k,(m_,q_) in oilcup(.7).items(): S.add('shaft bearing oil '+k,m_,q_,[P(48.6,yb,76.3)],both=True)
# --------------------------------------------------------------- counterbalance spring (one), on the centre line: Engineering, 29 Sept 1916, plate XXVI figs 168 to 170. It hangs upright under the deck between the frames; a rod from the spring arm goes down through a hole in the deck and through the coils to a follower below, so the spring pulls the arm down behind the shaft and holds the lifting arms up. Place, 5 1/2 in coil and 7 in follower are scaled from the figures; wire, coils and nuts are assumed.
XS=sx-3.6; ZD=58.1; RL_=34.5          # line of the spring; underside of the deck; arm pin to the top of the follower
def sr(nm,m_,so,at=np.eye(4)): S.add(nm,m_,so,at if isinstance(at,list) else [at],node='spring_rod')          # what moves with the rod: origin on the arm's pin, upright
sr('spring rod','turned',Z(1.25,-RL_-3.1,-3.7)); sr('spring rod jaw','forged',B(-1.35,1.35,-1.75,1.75,-3.6,1.35,.12)+Z(2.4,-5.0,-3.4)-B(-3,3,-.79,.79,-2.95,3,0)-Y(1.26,-5,5,c=0)-Z(1.25,-6,-2.8,c=0)); sr('spring rod jaw jam nut','steel',(_hexm(2.0,.8)-Z(1.26,-1,2,c=0)).translate((0,0,-5.85)))
sr('spring arm pin','ground',rev([(0,2.05),(.95,2.05),(.95,1.78),(.62,1.78),(.62,-2.4),(.55,-2.5),(0,-2.5)],'y')); sr('spring arm pin washer','steel',tube(2.0,1.27,.15,'y',at=(0,-1.85,0))); sr('spring arm pin cotter','steel',cotter(.2,1.5),P(0,-2.15,0))
sr('spring follower','cast',rev([(.66,-1.1),(1.7,-1.1),(3.4,-.7),(3.45,-.1),(3.4,0),(.66,0)],'z').translate((0,0,-RL_))+tube(1.7,1.33,.5).translate((0,0,-RL_+.24))); sr('spring rod adjusting nut','turned',_hexm(2.0,1.1)-Z(1.26,-1,2,c=0),P(0,0,-RL_-2.21)); sr('spring rod adjusting jam nut','turned',_hexm(2.0,.7)-Z(1.26,-1,2,c=0),P(0,0,-RL_-2.92,rz=25))
S.add('spring seat under the deck','cast',tube(6.4,2.2,.68,n=72).translate((XS,0,ZD-.35))+tube(3.3,2.2,.5).translate((XS,0,ZD-.92)))
def sc_(nm,m_,so): S.add(nm,m_,so,[np.eye(4)],node='counter_spring')      # the coils: origin on the seat, x downward; the node shortens and lengthens them with their follower (MOTION.md)
sc_('counterbalance spring','steel',coil(4.6,.875,13,18.92,16,'x'))
# =============================================================== reach rod, right side: one rod from the reach arm to the pin of the reversing screw's nut in the cab. Engineering, 4 Aug 1916 p. 98 fig. 4: its line at the reach arm is 4 ft 0 5/8 in from the middle; the screw is backhead's (nut pin at y -49, z 109.5). Pipe, joints and the bend at the cab front are assumed.
# node frame: the pin in the reach arm, as the rod lies with the arm upright
RD='reach_rod'; yr,EX,EZ=-49.,-282.383,14.5; dy_=yr+48.625; dz_=-.9; zr=95+dz_-.45
def rr(nm,m_,so,at=None): S.add(nm,m_,so,at if at is not None else [np.eye(4)],node=RD)
R1=lambda x: P(x,dy_,dz_)
off_=pipe([(-2.8,0,0),(-6.0,-.02,-.1),(-13.0,dy_,dz_),(-19.6,dy_,dz_)],1.99,r=8,n=18)
jw=XZ(outline([(1.8,-1.5,1.4),(1.8,1.5,1.4),(-2.6,1.4,.8),(-4.6,1.0,.4),(-4.6,-1.0,.4),(-2.6,-1.4,.8)]),-1.92,1.92)-B(-2.3,3,-.84,.84,-3,3,0)-Y(1.01,-4,4,c=0)
rr('reach rod front jaw, forged with its offset','forged',jw+off_)
h_=1.92; 
rr('reach arm pin','ground',rev([(0,-h_-.26),(.9,-h_-.26),(.9,-h_-.02),(.495,-h_-.02),(.495,h_+1.35),(.42,h_+1.45),(0,h_+1.45)],'-y')); rr('reach arm pin sleeve','turned',tube(1.525,1.01,1.66,'y')); F_=face(0,-h_,0,OUTB); rr('reach arm pin washer','steel',washer(1.,.13),[F_]); rr('reach arm pin castle nut','turned',castle(1.),[F_@P(0,0,.14)]); rr('reach arm pin cotter','steel',cotter(.16,1.9),[F_@P(0,0,1.02,rz=40)])
rr('reach rod pipe socket','forged',_hexm(3.0,1.1).rotate((0,90,0)).translate((-1.4,0,0))+X(2.75,-1.4,1.4)-X(2.39,.1,3,c=0)-X(2.05,-3,.2,c=0),[R1(-19.7)@P(rz=180),R1(-250.)])
pipef=lambda a,b: X(2.375,0,abs(b-a),c=0)-X(1.94,.8,abs(b-a)-.8,c=0)
rr('reach rod pipe, front length','steel',pipef(-94.,-19.85),R1(-94.)); rr('reach rod pipe, middle length','steel',pipef(-176.,-105.),R1(-176.)); rr('reach rod pipe, cab length','steel',pipef(-249.85,-176.4),R1(-249.85))
tk=X(3.0,-5.0,5.0)-X(2.36,-9,9,c=0)-B(-2.0,2.0,-4,4,-.95,.95,.0); rr('reach rod turnbuckle','forged',tk,R1(-99.5)); rr('turnbuckle jam nut','turned',_hexm(2.9,.8).rotate((0,90,0))-X(2.38,-1,2,c=0),[R1(-94.45),R1(-105.35)])
rr('reach rod pipe coupling','cast',tube(2.78,2.4,3.6,'x')+UN([tube(2.88,2.4,.45,'x',at=(t*1.55,0,0)) for t in(1,-1)]),[R1(-176.2)])
ez_=EZ-dz_; ey_=yr+48.625; end=pipe([(-250.6,ey_,dz_),(EX+17.5,ey_-.32,dz_),(EX+3.4,ey_-.05,EZ-1.2),(EX+.6,ey_,EZ-.1)],1.99,r=5,n=18)+Y(4.6,-1.05,1.05,c=.1).translate((EX,ey_,EZ))-Y(2.15,-4,4,EX,EZ,c=0)-Z(.36,EZ+2.0,EZ+2.6,EX,ey_,c=0)
rr('reach rod rear end, bent up to the screw','forged',end); rr('reach rod rear bushing','bronze',tube(2.14,1.84,2.1,'y',n=48),[P(EX,ey_,EZ)]); rr('reach rod rear oil plug','brass',_plug(.34),[P(EX,ey_,EZ+2.32)])
# rests on the board: they catch the rod if it sags, .08 clear of its lowest path
for xm in(-83.,-150.,-187.):          # the last one stands ahead of the rear socket, which comes to x -190.5 in full forward gear
    zb=95+dz_-1.55*(xm-(50+EX))/-EX-1.19; RSF=[face(xm+a_,y,89.3) for a_ in(-1.6,1.6) for y in(-52.0,-48.4)]; rs_=B(xm-2.1,xm+2.1,-52.45,-47.95,89.08,89.3)+B(xm-1.0,xm+1.0,-50.9,-47.95,89.1,zb-.1,.03)+YZ(outline([(-51.1,89.2),(-50.35,89.2),(-50.35,95.6,.2),(-50.75,95.6,.2)]),xm-.6,xm+.6)-X(2.75,xm-3,xm+3,yr,zb+1.19,c=0)-B(xm-2.2,xm+2.2,-50.86,-50.14,89.,89.15,0); S.add('reach rod rest','cast',drill(rs_,RSF,.375,1,.8,.5)); S.bolts('reach rod rest screw',.375,RSF,.8)
    S.add('reach rod rest pad','bronze',(tube(2.74,2.54,1.8,'x',at=(xm,yr,zb+1.19))^B(xm-2,xm+2,-49.9,-48.1,80,zb+.6,0)))
# --------------------------------------------------------------- the sheet casing on the running board (photograph): high from x -73 to 56 over the rod, low from there to 110
CX=[(-70.0,-30.),(-30.,13.),(13.,56.)]; yo,yi=-52.4,-45.95; zc0,zc1,zc2=89.08,95.8,93.2; TH=.14
NB=[-88.,-57.,-12.,20.,76.,106.]; notch=UN([B(x-2.1,x+2.1,-54,-45,88,89.55,0) for x in NB]); yl=-47.5; RVX=Z(1.1,88.,90.,110.05,-48.6)      # RVX: a rivet head of the board's front edge. NB: the board's brackets, whose bolt heads stand up here
def side(x0,x1,y,zt): return B(x0,x1,y-TH/2,y+TH/2,zc0,zt,0)-notch
def lidx(l,zt,dep=.95,yi=yi): return ext([(yo-.22,zt-dep),(yo-.08,zt-dep),(yo-.08,zt),(yi+.08,zt),(yi+.08,zt-dep),(yi+.22,zt-dep),(yi+.22,zt+.14),(yo-.22,zt+.14)],l,'x')
for k,(a_,b_) in enumerate(CX):
    ib=b_ if k<2 else 24.; S.add('reach rod casing side sheet, outer','paint_black',side(a_,b_,yo,zc1)); S.add('reach rod casing side sheet, inner','paint_black',side(a_,ib,yi,zc1)); lid=lidx(b_-a_-.06,zc1).translate(((a_+b_)/2,0,0))
    if k==2: lid=lid-B(39.,62.,-52.2,-40,88,97,0)
    S.add('reach rod casing lid','paint_black',lid); n_=11; S.add('casing lid rivet','paint_black',rivet(.32),[face(x,yo-.22,zc1-.5,OUTB) for x in np.linspace(a_+1.6,b_-1.6,n_)]+[face(x,yi+.22,zc1-.5,INB) for x in np.linspace(a_+1.6,ib-1.6,n_ if k<2 else 6)])
S.add('low casing side sheet','paint_black',side(56.,110.,yo,zc2)); S.add('low casing side sheet','paint_black',side(56.,110.,yl,zc2)-B(55.,61.8,-52.15,-40,88.,97,0)); S.add('low casing lid','paint_black',lidx(54.2,zc2,.8,yl).translate((83.2,0,0))-B(55.,61.8,-52.15,-40,91.,97,0)); S.add('casing lid rivet','paint_black',rivet(.32),[face(x,y,zc2-.42,n_) for x in np.linspace(57.6,108.6,13) for y,n_ in((yo-.22,OUTB),(yl+.22,INB)) if n_ is OUTB or x>62.3])
JW=B(55.,61.8,-52.15,-40,91.,97,0); S.add('casing step plate','paint_black',B(56.0,56.14,yo-.22,-48.9,zc2+.14,zc1-.95,0)+B(56.0,56.14,yo-.07,-48.9,zc1-.95,zc1,0)-JW); S.add('casing end plate','paint_black',B(110.,110.14,yo-.07,yl+.07,zc0,zc2,0)-RVX); S.add('casing end plate','paint_black',B(-70.14,-70.0,yo-.07,yi+.07,zc0,zc1,0)-B(-80,-65,yr-2.0,yr+2.0,zr-1.95,zr+1.9,0)); S.add('casing end frame','paint_black',B(-70.3,-70.14,yr-2.75,yr+2.75,zr-2.2,zr+2.3,.03)-B(-80,-65,yr-2.0,yr+2.0,zr-1.95,zr+1.9,0)); S.add('casing end frame rivet','paint_black',rivet(.25),[face(-70.3,yr+y,zr+.05+z,(-1,0,0)) for y in(-2.4,2.4) for z in(-1.65,-.55,.55,1.5)])          # down the two sides: above the opening the plate has 1/4 in only
# foot angles riveted to the sheets and screwed to the board
def footx(x0,x1,y,s): q=ext([(y,zc0),(y+s*1.25,zc0),(y+s*1.25,zc0+.16),(y+s*.16,zc0+.16),(y+s*.16,zc0+1.25),(y,zc0+1.25)],x1-x0,'x').translate(((x0+x1)/2,0,0))-notch; return q-UN([B(x-2.6,x+2.6,-51.8,-46.02,88,89.45,0) for x in(-53.8,-57.6,-61.5)]+[B(x-.62,x+.62,-49.9,-48.5,88,89.55,0) for x in(68.,88.)])
for a_,b_ in((-70.0,-30.1),(-29.9,12.9),(13.1,55.9),(56.1,110.)):
    yy=yl if a_>56 else yi; ib=b_ if b_!=55.9 else 24.; S.add('casing foot angle','paint_black',footx(a_,b_,yo-TH/2,-1)); S.add('casing foot angle, inner','paint_black',footx(61.0 if a_>56 else a_,ib,yy-TH/2,-1)-RVX); nn=9; clear=lambda xs,m: [x for x in xs if min(abs(x-b) for b in NB)>m]
    S.add('casing foot rivet','paint_black',rivet(.32),[face(x,yo-TH/2-.16,zc0+.8,OUTB) for x in np.linspace(a_+2,b_-2,nn)]+[face(x,yy+TH/2,zc0+.8,INB) for x in np.linspace((61.0 if a_>56 else a_)+2,ib-2,nn if ib==b_ else 5)]); S.bolts('casing foot screw',.375,[face(x,yo-TH/2-.78,zc0+.16) for x in [x for x in clear(np.linspace(a_+3,b_-3,7),3.6) if min(abs(x+56),abs(x-28))>2.4 and min(abs(x+48),abs(x+67))>2.7]],.62,mat='paint_black')
S.add('casing band','paint_black',ext([(yo-.42,zc0+1.3),(yo-.24,zc0+1.3),(yo-.24,zc1+.16),(yi+.24,zc1+.16),(yi+.24,zc0+1.3),(yi+.42,zc0+1.3),(yi+.42,zc1+.32),(yo-.42,zc1+.32)],1.5,'x'),[P(x) for x in(-67,-48,-30,-6.5,13)]); S.add('casing band bolt','paint_black',head(.375,True)+shank(.375,.62),[face(x+.45,y,zc0+1.75,n_) for x in(-67,-48,-30,-6.5,13) for y,n_ in((yo-.42,OUTB),(yi+.42,INB))])
# the low cover of the rear length, from the casing's end back to the upright box and on to the cab front (photograph: a low dark band along the board); its inner side is the firebox jacket
yq,zq,TQ,yk=-52.75,96.4,.12,-47.87; NQ=[-213.,-170.,-115.85,-88.]; nq=UN([B(x-2.1,x+2.1,-55,-45,89,89.6,0) for x in NQ]); fr=lambda x0,x1: ext([(yq-TQ/2,zc0),(yq-TQ/2-1.25,zc0),(yq-TQ/2-1.25,zc0+.16),(yq-TQ/2-.16,zc0+.16),(yq-TQ/2-.16,zc0+1.25),(yq-TQ/2,zc0+1.25)],x1-x0,'x').translate(((x0+x1)/2,0,0))-nq
hood=[(-200.,zq),(-212.3,103.)]
for k,(a_,b_) in enumerate([(-116.,-70.4),(-162.,-116.),(-212.3,-162.)]):
    sd=XZ([(a_+.02,zc0),(b_-.02,zc0),(b_-.02,zq),(a_+.02,zq)] if k<2 else [(a_,zc0),(b_-.02,zc0),(b_-.02,zq),*hood],yq-TQ/2,yq+TQ/2,c=0)-nq; S.add('rear cover side sheet','paint_black',sd); la_=a_ if k<2 else -199.9
    S.add('rear cover lid','paint_black',ext([(yq-.2,zq-.9),(yq-.07,zq-.9),(yq-.07,zq),(yk,zq),(yk,zq+.13),(yq-.2,zq+.13)],b_-la_-.06,'x').translate(((la_+b_)/2,0,0)))
    S.add('rear cover foot angle','paint_black',fr(max(a_+.1,-212.2),b_-.1)); xs_=[x for x in np.arange(a_+3,b_-2,5.2) if min(abs(x-t) for t in NQ)>2.6]; S.add('rear cover foot rivet','paint_black',rivet(.32),[face(x,yq-TQ/2-.16,zc0+.8,OUTB) for x in xs_]); S.bolts('rear cover foot screw',.375,[face(x+2.3,yq-TQ/2-.8,zc0+.16) for x in xs_ if min(abs(x+2.3-t) for t in NQ+[-140.,-73.,-95.4])>2.8],.62,mat='paint_black')
    S.add('rear cover lid screw','paint_black',head(.312)+shank(.312,.4),[face(x,yq-.2,zq-.45,OUTB) for x in [q+1.4*any(abs(q-t)<.9 for t in(-100.,-124.,-154.,-176.)) for q in np.arange(la_+3,b_-1,6.5)]])
S.add('rear cover hood plate','paint_black',XZ([(-199.94,zq+.02),(-212.3,103.02),(-212.3,103.17),(-199.94,zq+.17)],yq-.2,yk,c=0))
# bent flat stays inside the cover, foot screwed to the board, carrying the lid's inner edge
ST_=[-100.,-124.,-154.,-176.]; S.add('rear cover brace','steel',YZ([(yq+.07,zc0+.02),(-51.4,zc0+.02),(-51.4,zc0+.27),(yq+.32,zc0+.27),(yq+.32,zq-.27),(yk,zq-.27),(yk,zq-.02),(yq+.07,zq-.02)],-.6,.6,c=.02)-Z(.42,88,90,0,-51.85,c=0),[P(x) for x in ST_]); S.bolts('rear cover stay screw',.375,[face(x,-51.85,zc0+.27) for x in ST_],.7); S.add('rear cover stay rivet','paint_black',rivet(.3),[face(x,yq-TQ/2,z,OUTB) for x in ST_ for z in(91.3,94.6)]+[P(x,y,zq+.13) for x in ST_ for y in(-51.,-49.)])
S.add('rear cover joint band','paint_black',ext([(yq-.4,zc0+1.3),(yq-.22,zc0+1.3),(yq-.22,zq+.15),(yk,zq+.15),(yk,zq+.3),(yq-.4,zq+.3)],1.5,'x'),[P(x) for x in(-116.,-162.)]); S.add('rear cover band bolt','paint_black',head(.375,True)+shank(.375,.62),[face(x+.45,yq-.4,z,OUTB) for x in(-116.,-162.) for z in(zc0+1.75,zq-.6)])
# =============================================================== oil box on the bracket with its copper feeds to the link bearings
oz=69.2; OX=P(1.5); S.add('oil box','paint_black',B(36.9,41.5,-57.4,-51.0,oz,oz+2.7,.12)-B(37.2,41.2,-57.1,-51.3,oz+.3,oz+4,0)-UN([Z(.42,oz-1,oz+1,39.2,y,c=0) for y in(-56.4,-52.0)]),[OX],both=True); S.add('oil box lid','paint_black',B(36.75,41.65,-57.55,-50.85,oz+2.72,oz+2.92,.05)+B(41.6,42.0,-54.6,-53.8,oz+2.6,oz+2.9,.05)+Y(.52,-56.8,-51.6,36.61,oz+2.72)-Y(.31,-58,-50,36.61,oz+2.72,c=0),[OX],both=True); S.add('oil box hinge pin','steel',Y(.3,-56.9,-51.5,36.61,oz+2.72),[OX],both=True); S.add('oil box partition','paint_black',B(37.2,41.2,-.05,.05,oz+.3,oz+2.3,0),[P(1.5,y) for y in(-52.8,-54.2,-55.6)],both=True); S.bolts('oil box screw',.375,[face(40.7,y,oz+.32) for y in(-56.4,-52.0)],.9,nuts=False,both=True)
_yo,_yi=yg-5.735,yg+5.735
FP=[('outer link bearing',[(43.1,-56.6,oz+.8),(45.2,-56.6,oz+.8),(48.0,_yo,69.6),(51.4,_yo,68.0),(54.0,_yo,65.6),(tx,_yo,65.4),(tx,_yo,64.05)]),('inner link bearing',[(43.1,-51.6,oz+.8),(45.3,-51.6,oz+.8),(48.0,-49.2,68.6),(51.6,-49.0,66.6),(54.2,-48.0,65.3),(tx,_yi,65.0),(tx,_yi,63.45)])]
for nm,pp in FP:
    S.add(f'{nm} oil feed pipe','copper',pipe(pp,.375,1.0,8),both=True)
    for t in(face(43.0,pp[0][1],pp[0][2],(1,0,0))@P(0,0,.5),face(pp[-1][0],pp[-1][1],zt_[nm[:5]])@P(0,0,.55)): S.kit(union(.375),[t],both=True,prefix='oil feed')
if __name__=='__main__':
    from riveting import whole; whole(S,keep=())          # the casings' rivets are set by their outer heads; here they get shank and second head
    S.save()
