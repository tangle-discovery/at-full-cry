"""The tender above its deck: tank, coal, scoop pipe, fittings. x -314 to -654, |y| to 62, z 41 (deck top, layout.TENDER_DECK) up.
NUMBERS here are where the tender stood until 24 Dec 2026; save() adds layout.TENDER_DX (2.5 in since the printed axle places of 1916 were taken) to every x.
SOURCE  Tank after the road's own drawing of its 7,000 gallon tender tank (Locomotive Dictionary 1916 pp. 653 to 671, figs 1753, 1754, 1792 to 1820; what was read on which leaf is in making/print1916-fitter.tsv): 24 ft 4 1/2 in between the corner bend and the front seam, 57 7/8 in deep inside, coping 15 in
        above the tank top, foot of the coal space 15 in above the bottom, water legs 22 3/8 in wide and 19 1/2 in long, coal back 26 in high (its place, x -472.5 in this file's numbers and -468 on the engine, follows the 1914 photograph only roughly: refitted, that has it at about -473 on the engine, 5 in nearer the rear, where it would stand on the scoop bonnet), manhole 18 1/2 by 76, cross frames, ties, valves, latches, slides, ladder.
        Lengthwise it hangs on the rear truck: fig 1753 has the truck centre 4 ft 1 in from the tank's back and the scoop pipe 13 ft 0 in from it. The print is for the E6s; the K4s of 1914 had the same capacity.
        Sheets lie on layout's TENDER_DECK, X0 follows layout's TENDER_TRUCK_CENTRES.
JOINTS  tendertrucks (agreed): tank floor lies on the deck plate at TENDER_DECK, x -650 to -325 (nothing of mine is lower, but for the hold-down bolts' ends); its front platform (tread plate x -322.6 to -308.4 on the engine, top z 66, layout.TENDER_PLATFORM) ends just ahead of
        my shovelling plate, which is flush with it; its rear sill box (x -662 to -650, top 12 in above the deck) stands behind the tank; the ladder hangs on the tank's back (fig 1793); its hand brake shaft stands at (-319.4,+41.8), the guide bolted to the front of the left water leg at z=101;
        scoop pipe foot at x -494, y 0, 13 by 15 outside; tank valve wells at (-354,+-47) and wash-out wells at (-371.9,+-47) on the engine, 11 1/4 in outside, let through the deck plate (figs 1798, 1818; the print has y 49, ours is 2 in nearer the middle for the side sills); the tank valve hangs under its well by six bolts put in from inside; the square foot of my valve shaft ends at z 41.4 in its cap.
        cab: the apron lies on the trucks builder's front platform, not on mine. Shovelling plate, top z 66 (figure, elevation of No. 1737, Engineering, 4 Aug 1916, fig. 2), x -322.7 to -377.3 on the engine, |y| to 36.7.
        front of the right water leg: gauge cocks z 72 to 102, tank cock z 80 with 11 in under its spout for a pail (heights assumed); the drip pipe goes down between tank and platform.
"""
import sys; from kit import *; import layout as L; from letin import give,drop
S=Sub('tender'); rng=np.random.default_rng(1737); FAST='fast' in sys.argv
X0=L.TENDER_TRUCK_CENTRES[1]-L.TENDER_DX-49.; X1=X0+323.1; XF=X0+303.6; W=60.; ZB=L.TENDER_DECK; ZF=ZB+15; ZT=ZB+58.4; ZS=ZB+64.; ZC=ZB+73.4; ZL=ZB+67.3; YL=37.6; XB=-472.5; ZPL=L.TENDER_PLATFORM; XPL=-325.2; T1=.3125; ZBACK=ZT+26
XS0,XS1=-467.6,-395.5   # slope sheet, top and foot: fig 1753, scaled (7.28 px to the inch on the leaf at 4037 px): 182.5 and 254.5 in from the back
def zs(x): return float(np.interp(x,[XS0,XS1],[ZT,ZF]))
U=lambda u:X0+u
STN=[U(48.9),U(87.6),U(127.),U(171.),U(218.2)]
# ------------------------------------------------------------------ small tools
def rv(d=.625,n=11): r=.83*d; return rev([(0,0),(r,0),(.72*r,.48*d),(0,.66*d)],n=n)
def rvc(d=.625): r=.8*d; return rev([(0,0),(r,0),(r*.96,.008),(0,.01)],n=12)
RV=rv(.625); RVS=rv(.5,10); RVC=rvc(); RVC5=rvc(.5); RVF=rev([(0,0),(.52,0),(.4,.14),(0,.2)],n=11); RVP=rv(.6,8)
def run(p,q,pitch,nrm): L_=math.dist(p,q); return row(p,q,max(2,int(round(L_/pitch))+1),nrm)
def ang(a,b,t,l,axis='x'): "rolled angle, corner on the origin, legs along +u and +v, length l centred. axis x: u=y v=z; y: u=x v=z; z: u=x v=y"; return ext([(0,0),(a,0),(a,t),(t,t),(t,b),(0,b)],l,axis,c=.02)
def ribbon(pts,t,w,r=0,side=1):
    "a bent plate: line of points (x,z), thickness t to one side, width w along y"
    p=[np.array(q)[[0,2]] for q in path([(a,0,b) for a,b in pts],r,6)]; d=np.diff(p,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]*side; m=np.vstack([n[:1],n[:-1]+n[1:],n[-1:]]); m/=np.maximum(1e-6,np.einsum('ij,ij->i',m,np.vstack([n[:1],n[1:],n[-1:]])))[:,None]; q=[a+b*t for a,b in zip(p,m)]
    return ext([tuple(a) for a in p]+[tuple(a) for a in q[::-1]],w,'y')
def bx(x0,x1,y0,y1,z0,z1,c=0): return box(x1-x0,y1-y0,z1-z0,c,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
def upz(poly,z0,z1,off=0): s=CS.non_zero([list(map(tuple,poly))]) if not isinstance(poly,CS) else poly; s=s.offset(off,m3.JoinType.Round,quality=48) if off else s; return M.extrude(s,z1-z0).translate((0,0,z0))
def bend(p,q,r): return path([p,q],r)
def flat(p,q,w,t,nrm):
    "flat bar from p to q, width w, thickness t standing off along nrm"
    p,q,n=(np.array(v,float) for v in(p,q,nrm)); d=q-p; l=np.linalg.norm(d); d/=l; n=n-(n@d)*d; n/=np.linalg.norm(n); u=np.cross(n,d); T=np.eye(4); T[:3,0]=d; T[:3,1]=u; T[:3,2]=n; T[:3,3]=(p+q)/2+n*t/2; return box(l,w,t,.04).transform(T[:3].tolist())
def barT(p,q,nrm): "matrix that lays local x from p to q with z along nrm, at p"; p,q,n=(np.array(v,float) for v in(p,q,nrm)); d=(q-p)/np.linalg.norm(q-p); n=n-(n@d)*d; n/=np.linalg.norm(n); T=np.eye(4); T[:3,0]=d; T[:3,1]=np.cross(n,d); T[:3,2]=n; T[:3,3]=p; return T
def bent(c,u,v,nu,nv,t,z0,z1):
    "corner angle bent to any corner: legs along u and v (with their lengths) from the corner c, thick t towards nu and nv, upright from z0 to z1"
    c,u,v,nu,nv=(np.array(q,float) for q in(c,u,v,nu,nv)); d=np.linalg.solve(np.array([nu,nv]),[t,t]); p=[c+u,c,c+v,c+v+nv*t,c+d,c+u+nu*t]; a=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(6)); return upz(p if a>0 else p[::-1],z0,z1)
def sunk(rows): "rivets whose outer head is sunk flush in the underside of the bottom, which lies on the deck plate"; return [P(x,y,ZB,rx=180) for x,y in rows]
def off(rows,keep): return [t for t in rows if keep(*t[:3,3])]
# ------------------------------------------------------------------ plan of the tank
PLAN=outline([(X0,-W,8.3),(X1,-W,7),(X1,-YL,7),(XF,-YL,1.2),(XF,YL,1.2),(X1,YL,7),(X1,W,7),(X0,W,8.3)],0,9); PL=CS.non_zero([PLAN]); RING=PL-PL.offset(-T1,m3.JoinType.Round,quality=48); RIN=PL.offset(-T1-.02,m3.JoinType.Round,quality=48)-PL.offset(-2*T1-.02,m3.JoinType.Round,quality=48); ROUT=PL.offset(.27,m3.JoinType.Round,quality=48)-PL
INNER=PL.offset(-T1-.03,m3.JoinType.Round,quality=48)
LEG=outline([(X1,-W,7),(X1,-YL,7),(-357.8,-YL,1),(-371.8,-W,1)],0,9)       # plan of a water leg above the foot sheet
HARD=[]
def sheets():
    G='paint_green'; big=lambda x0,x1,z0,z1,y0=-70,y1=70: bx(x0,x1,y0,y1,z0,z1)
    # bottom, three plates with butt straps inside
    for n,a,b in (('rear',X0-1,-552.9),('middle',-552.8,-439.9),('front',-439.8,X1+1)):
        s=upz(PL,ZB,ZB+.5,-.35)^big(a,b,ZB-1,ZB+1)
        if n=='middle': s=s-bx(-501.5,-486.3,-7,7,ZB-1,ZB+1)
        if n=='front': s=s-M.batch_boolean([cyl(d,3).translate((x,y,ZB)) for x,d,y in [(x,11.,y) for x in(-356.5,-374.5) for y in(47,-47)]+[(-345.8,2.5,36.1),(-342.8,2.5,36.1)]],m3.OpType.Add)
        S.add(f'tank bottom sheet, {n}','rail_dirty',s,tag='printed')
    for x in(-552.9,-439.9): S.add('bottom butt strap','rail_dirty',bx(x-4,x+4,-56,56,ZB+.52,ZB+.77,.03)); S.add('bottom strap rivet','rail_dirty',RVC5,sunk([(x+d,y) for d in(-2.6,-1,1,2.6) for y in np.linspace(-54,54,19)]))
    # sides, two sheets a side, back sheet round both rear corners, leg sheets
    back=upz(RING,ZB+.5,ZS)^big(X0-1,-633.9,ZB,ZS+1); S.add('tank back sheet with its rounded corners',G,back,tag='scaled')
    for y0,y1 in((-70,0),(0,70)):
        S.add('tank side sheet, rear',G,upz(RING,ZB+.5,ZS)^big(-633.85,-489.9,ZB,ZS+1,y0,y1),tag='scaled'); S.add('tank side sheet, front',G,upz(RING,ZB+.5,ZS)^big(-489.85,-354.8,ZB,ZS+1,y0,y1),tag='scaled')
        hole=big(-334.,-317,ZF+6.,ZF+45.,*((-51,-37) if y0<0 else(37,51))); s=(upz(RING,ZB+.5,ZL)^big(-354.75,X1+1,ZB,ZL+1,y0,y1)^(big(-354.75,X1+1,ZB,ZL+1,-70,-36) if y0<0 else big(-354.75,X1+1,ZB,ZL+1,36,70)))-(hole if y0==0 else M())-bx(-349,-341.,-37.95,37.95,ZF+.4,ZL+1)-(bx(-346.58,-344.,35.05,37.25,ZB+2.7,ZB+4.3) if y0==0 else M()); S.add('water leg sheet round the front corner',G,s,tag='printed')
        # coping above the tank top: laps inside the side sheet, drops in a reverse curve to the leg
        prof=[(X0-2,ZT+.4),(-351.7,ZT+.4),(-351.7,ZL-.35),(-354.8,ZL-.35),(-354.8,ZL)]+[(-354.8-10*t,ZL+(ZC-ZL)*(.5-.5*math.cos(PI*t))) for t in np.linspace(0,1,12)]+[(X0-2,ZC)]
        cop=(upz(RIN,ZT,ZC+1)^ext(prof,300,'y'))^big(X0-1,-351.,ZT,ZC+1,y0,y1); S.add('coping sheet',G,cop,tag='printed'); edge=cop+s+upz(LEG,ZL-.31,ZL-.01,-.34).scale((1,-1 if y0==0 else 1,1))
        sg=-1 if y0<0 else 1
        # half round beading: along the coping, down the reverse curve and round the leg
        hr=[(-.52,0),(-.4,.33),(0,.52),(.4,.33),(.52,0)]; yb=sg*(W-T1); pts=[(-611.9,yb,ZC)]+[(-364.8,yb,ZC)]+[(-354.8-10*t,yb,ZL+(ZC-ZL)*(.5-.5*math.cos(PI*t))+.0) for t in np.linspace(1,0,9)][1:]+[(-343.8,yb,ZL)]
        k=[(.55*math.cos(a),.55*math.sin(a)) for a in np.linspace(0,2*PI,10,endpoint=False)]; S.add('top beading, side','paint_green',sweep(k,pts)-edge)
        q=[(x,y) for x,y in LEG if x>-349.8 and abs(y)<W+1]; q=sorted(q,key=lambda p:0); leg=[(-343.8,yb,ZL)]+[(x-(.15 if x>-327.8 else 0),y*sg*-1*.998,ZL) for x,y in LEG if x>-338.8]+[(-349.8,sg*(YL+T1),ZL)]; S.add('top beading, water leg','paint_green',sweep(k,leg)-edge) if sg<0 else [S.add('top beading, water leg','paint_green',q) for q in (sweep(k,leg)-edge-bx(-341.5,-331.5,34,42,ZL-2,ZL+2)).decompose() if q.volume()>.05]
        S.add('water leg top sheet',G,upz(LEG,ZL-.3,ZL-.02,-.34).scale((1,-sg,1))-cyl(6.,4).translate((-356.5,sg*47,ZL)),tag='printed')
        # slant sheet and inner wall of the leg against the coal
        sl=[(-357.8,YL),(-371.8,W-.4)]; d=np.array(sl[1])-np.array(sl[0]); d/=np.linalg.norm(d); n=np.array([-d[1],d[0]])*-1; pl=[sl[0],sl[1],tuple(np.array(sl[1])+n*.3),tuple(np.array(sl[0])+n*.3)]; pl=[(a,b*sg) for a,b in pl]
        sl_=upz(pl if sg>0 else pl[::-1],ZF+.4,ZL-.3); HARD.append(sl_); S.add('leg slant sheet','steel',sl_); S.add('leg inner sheet','steel',bx(-357.5,-341.03,min(sg*YL,sg*(YL+.3)),max(sg*YL,sg*(YL+.3)),ZF+.4,ZL-.3))
        if sg>0: S.add('closet floor','paint_black',upz(LEG,ZF+5.1,ZF+5.4,-.37).scale((1,-sg,1))-cyl(3.4,4).translate((-356.5,sg*47,ZF+5.2))); S.add('closet shelf','wood',(upz(LEG,ZF+25,ZF+25.8,-.37).scale((1,-sg,1))^bx(-344.8,-310,-70,70,0,200)))
        # inside the leg: a corner angle bent to each of the two corners of the slant sheet, a strap behind the seam of the inner sheet, an angle under the leg's top and one round the foot
        fl=lambda p:(p[0],p[1]*sg); d0=np.array((-14.,22.))/math.hypot(14,22); n0=np.array((d0[1],-d0[0])); s0=np.array((-357.8,YL))+n0*.32; c1=s0+d0*((37.92-s0[1])/d0[1]); c2=s0+d0*((W-T1-.02-s0[1])/d0[1]); z0,z1=ZF+.5,ZT+.1
        [S.add('leg corner angle','rail_dirty',q) for q in (bent(fl(c1),fl(d0*2.7),(2.7,0),fl(n0),(0,sg),.3,z0,ZL-.6),bent(fl(c2),fl(-d0*2.9),(2.9,0),fl(n0),(0,-sg),.3,z0,z1))]
        S.add('leg seam strap','rail_dirty',bx(-344.2,-337.8,min(sg*37.93,sg*38.2),max(sg*37.93,sg*38.2),ZF+.5,ZL-2.9))
        nn=(-n0[0],-n0[1]*sg,0); zz=np.arange(ZF+2.,ZL-1.,3.4); zz[1]=ZF+(6.55 if sg>0 else 5.4); zo=[z for z in zz if z<ZT-.6]; c3=np.array((-357.8,YL))
        S.add('leg slant sheet rivet','steel',RVS,[face(*fl(c3+d0*1.9),z,nn) for z in zz]+[face(*fl(c3+d0*(float((c2-c3)@d0)-1.75)),z,nn) for z in zo])
        S.add('leg inner sheet rivet','steel',RVS,[face(c1[0]+1.7,sg*YL,z,(0,-sg,0)) for z in zz]+[face(x,sg*YL,z,(0,-sg,0)) for x in(-342.6,-339.4) for z in zz if min(abs(z-q) for q in(ZF+38,ZF+21,ZF+2.2,ZF+25.4))>1.1 and z<ZF+43.3])
        ring=lambda a,b: PL.offset(-a,m3.JoinType.Round,quality=48)-PL.offset(-b,m3.JoinType.Round,quality=48); y0,y1=(-70,-36) if sg<0 else(36,70); a_=T1+.03
        S.add('leg top angle','rail_dirty',(upz(ring(a_,a_+.3),ZL-2.81,ZL-.31)+upz(ring(a_,a_+2.5),ZL-.61,ZL-.31))^big(-345.1,X1+1,0,200,y0,y1))
        S.add('leg foot angle','rail_dirty',(upz(ring(a_,a_+.375),ZB+.52,ZB+3.52)+upz(ring(a_,a_+3),ZB+.52,ZB+.9))^(big(-334.6,X1+1,0,200,y0,y1)+big(-341.,X1+1,0,200,*((-42,-36) if sg<0 else(36,42)))))
        if sg>0: S.add('closet floor angle','rail_dirty',(upz(ring(a_,a_+.25),ZF+3.05,ZF+5.08)+upz(ring(a_,a_+2),ZF+4.83,ZF+5.08))^big(-349.,X1+1,0,200,45.,70))
    # beading round the back
    kk=[(.55*math.cos(a),.55*math.sin(a)) for a in np.linspace(0,2*PI,10,endpoint=False)]; o=PL.offset(-T1,m3.JoinType.Round,quality=48).to_polygons()[0]; o=[tuple(p) for p in o if p[0]<-631.9]; o.sort(key=lambda p:math.atan2(p[1],-(p[0]+611.9))); S.add('top beading, back','paint_green',sweep(kk,[(-611.9,-W+T1,ZC)]+[(x,y,ZC) for x,y in o]+[(-611.9,W-T1,ZC)])-upz(RIN,ZT,ZC))
    # top sheets: rear deck, coal floor plates; openings for manhole and scoop bonnet
    slope=ribbon([(XS0-15.3,ZT+.03)]+[(a,c) for a,b,c in path([((XS0+XS1)/2,0,(ZT+.03+ZF)/2),(XS0,0,ZT+.03),(XS0-9,0,ZT+.03)],8,6)[1:-1][::-1]]+[(a,c) for a,b,c in path([((XS0+XS1)/2,0,(ZT+.03+ZF)/2),(XS1,0,ZF),(-384.8,0,ZF)],24,8)[1:-1]]+[(-384.8,ZF)],.375,119.2,0,1)-bx(-372.8,-300,-100,100,0,200)-bx(-490,-475.7,-11.9,11.9,0,200); HARD.append(slope)
    S.add('tank top sheet, rear',G,(upz(INNER,ZT-.25,ZT)^big(X0,-563.9,0,200))-upz(MH,ZT-9,ZT+9,.02)-M.batch_boolean([cyl(1.96,4).translate((U(u),y,ZT)) for u in(29,37.5) for y in(-44.2,44.2)],m3.OpType.Add),tag='printed'); S.add('tank top sheet, middle',G,(upz(INNER,ZT-.25,ZT)^big(-563.85,XS0,0,200))-slope-bx(-517.4,-478.4,-8.6,8.6,ZT-3,ZT+3),tag='printed')
    # slope, foot and front
    S.add('slope sheet','steel',slope,tag='printed')
    ft=upz(PL,ZF-.52,ZF-.02,-.36)^big(-407.9,X1+1,0,200); S.add('foot sheet over the water bottom','steel',ft-M.batch_boolean([cyl(9,9).translate((-356.5,y,ZF)) for y in(47,-47)],m3.OpType.Add),tag='printed'); S.add('water bottom front sheet',G,bx(XF-T1,XF,-YL+1.3,YL-1.3,ZB+.5,ZF-.55)-cyl(2.6,2.4).translate((-345.8,36.1,ZB+3.5)),tag='printed')
MH=outline([(U(22.25),-38.25,3),(U(40.75),-38.25,3),(U(40.75),38.25,3),(U(22.25),38.25,3)],0,7)
SLR=[]
def tie(S,D,x,z,yl):
    "fig 1792: 9 ft 10 in over all, 9 ft 8 in between the holes of its two ends, bar 3 by 3/8 on edge, ends 4 1/2 wide in two leaves of 3/8 with 3/8 between them"
    e=lambda s:[bx(-2.25,2.25,min(s*(yl-2.6),s*yl),max(s*(yl-2.6),s*yl),b,b+.36) for b in(.19,-.55)]+[bx(-1.5,1.5,min(s*(yl-3.4),s*(yl-2.5)),max(s*(yl-3.4),s*(yl-2.5)),-.55,.55),
        M.hull(M.batch_boolean([bx(-1.5,1.5,min(s*(yl-3.5),s*(yl-3.3)),max(s*(yl-3.5),s*(yl-3.3)),-.19,.19),bx(-.9,.9,min(s*(yl-5.4),s*(yl-5.2)),max(s*(yl-5.4),s*(yl-5.2)),-.19,.19)],m3.OpType.Add)),M.hull(M.batch_boolean([bx(-.9,.9,min(s*(yl-5.4),s*(yl-5.2)),max(s*(yl-5.4),s*(yl-5.2)),-.19,.19),bx(-.19,.19,min(s*(yl-7.4),s*(yl-7.2)),max(s*(yl-7.4),s*(yl-7.2)),-1.5,1.5)],m3.OpType.Add))]
    S.add('cross tie',D,M.batch_boolean([bx(-.19,.19,-yl+7.2,yl-7.2,-1.5,1.5)]+e(1)+e(-1),m3.OpType.Add),P(x,0,z),tag='printed'); S.bolts('cross tie bolt',.625,[P(x+a,s*(yl-1.),z+.55) for s in(-1,1) for a in(-1.3,1.3)],1.1,D)
def framing():
    D='rail_dirty'
    # corner angles: bottom to sides, sides to top, coping top, slope to sides
    for sg in(-1,1):
        T=lambda x0,x1,z,flip=False: P((x0+x1)/2,sg*(W-T1-.03),z,rx=(180 if flip else 0)) if sg<0 else P((x0+x1)/2,sg*(W-T1-.03),z,rx=(0 if flip else 180),rz=180)@P(rx=180)
        for x0,x1 in((-639.9,-553.2),(-552.6,-440.2),(-439.6,-334.8)): S.add('bottom corner angle',D,ang(3,3,.375,x1-x0) if sg<0 else ang(3,3,.375,x1-x0).mirror((0,1,0)),P((x0+x1)/2,sg*(W-T1-.03),ZB+.52))
        S.add('coping angle inside','steel',(ang(2.5,2.5,.3,268.) if sg<0 else ang(2.5,2.5,.3,268.).mirror((0,1,0))).mirror((0,0,1)),P(-501.8,sg*(W-2*T1-.06),ZC-.55))
        S.add('coping foot angle','steel',ang(2.5,2.5,.3,93.) if sg<0 else ang(2.5,2.5,.3,93.).mirror((0,1,0)),P(-530.,sg*(W-2*T1-.06),ZT+.02)); S.add('coping foot angle, rear deck','paint_green',ang(2.5,2.5,.3,56) if sg<0 else ang(2.5,2.5,.3,56).mirror((0,1,0)),P(-608.9,sg*(W-2*T1-.06),ZT+.02))
        S.add('top corner angle under the top sheet',D,(ang(2.5,2.5,.3,168) if sg<0 else ang(2.5,2.5,.3,168).mirror((0,1,0))).mirror((0,0,1)),P(-555.9,sg*(W-T1-.03),ZT-.27))
        a=math.degrees(math.atan2(ZT-ZF,XS1-XS0)); l=math.hypot(ZT-ZF,XS1-XS0)-19; sa,Ta=(ang(2.5,2.5,.3,l) if sg<0 else ang(2.5,2.5,.3,l).mirror((0,1,0))),P((XS0+XS1)/2+.41*math.sin(math.radians(a)),sg*(W-T1-.05),(ZT+ZF)/2+.41*math.cos(math.radians(a)),ry=a); HARD.append(sa.transform(Ta[:3].tolist())); S.add('slope sheet angle','steel',sa,Ta)
        ss=np.linspace(-l/2+1.4,l/2-1.4,21); S.add('slope angle rivet','steel',RVS,[Ta@P(s_,sg*-1.6,.3) for s_ in ss]); SLR[:]=[(Ta@P(s_,0,1.5))[:3,3] for s_ in ss]
        S.add('foot sheet side angle',D,(ang(2.5,2.5,.3,50.) if sg<0 else ang(2.5,2.5,.3,50.).mirror((0,1,0))).mirror((0,0,1)),P(-361.,sg*(W-T1-.03),ZF-.55))
    # across the back and round its corners
    S.add('bottom corner angle, back',D,ang(3,3,.375,103,'y'),P(X0+T1+.03,0,ZB+.52)); S.add('top corner angle, back',D,ang(2.5,2.5,.3,103,'y').mirror((0,0,1)),P(X0+T1+.03,0,ZT-.27)); S.add('coping angle inside, back','steel',ang(2.5,2.5,.3,95,'y').mirror((0,0,1)),P(X0+2*T1+.06,0,ZC-.55))
    ring=lambda a,b: PL.offset(-a,m3.JoinType.Round,quality=48)-PL.offset(-b,m3.JoinType.Round,quality=48); a_=T1+.03
    for y0,y1 in((-70,-51.7),(51.7,70)):
        w=bx(X0-1,-640.1,y0,y1,0,200); S.add('bottom corner angle, round',D,(upz(ring(a_,a_+.375),ZB+.52,ZB+3.52)+upz(ring(a_,a_+3),ZB+.52,ZB+.9))^w); S.add('top corner angle, round',D,(upz(ring(a_,a_+.3),ZT-2.77,ZT-.27)+upz(ring(a_,a_+2.5),ZT-.57,ZT-.27))^w)
    # behind the front sheet of the water bottom
    S.add('water bottom front angle',D,ang(3,3,.375,70,'y').mirror((1,0,0)),P(XF-T1-.03,0,ZB+.52)); S.add('water bottom front angle',D,ang(3,3,.375,70,'y').mirror((1,0,0)).mirror((0,0,1)),P(XF-T1-.03,0,ZF-.55))
    # stringers along the sides and back, two heights
    for z in ZSTR:
        for sg in(-1,1): l=193.4 if z>70 else 218.; S.add('side stiffening angle',D,(ang(2.5,2.5,.3,l) if sg<0 else ang(2.5,2.5,.3,l).mirror((0,1,0))),P(-631.2+l/2,sg*(W-T1-.03),z-1.55),tag='printed')
        S.add('back stiffening angle',D,ang(2.5,2.5,.3,96,'y'),P(X0+T1+.03,0,z-1.55),tag='printed')
    # cross frames: angles round the section, crossed braces with corner plates, two of them carry swash plates
    for i,x in enumerate(STN):
        zt=(ZT-.27) if x<XS0 else zs(x+3.2)-.75; H=zt-ZB-.5; zb=ZB+.52
        S.add('frame foot angle',D,ang(3,3,.375,112,'y'),P(x,0,zb)); S.add('frame top angle',D,ang(3,3,.375,113,'y').mirror((0,0,1)),P(x,0,zt))
        S.add('frame foot rivet',D,RVC5,sunk([(x+1.8,y) for y in np.linspace(-54,54,19)]))
        for sg in(-1,1):
            S.add('frame side angle',D,(ang(3,3,.375,H-7,'z')-M.batch_boolean([bx(-1,4,-.1,.36,q-1.62-(zb+H/2-.3),q+1.05-(zb+H/2-.3)) for q in ZSTR],m3.OpType.Add)).mirror((0,0 if sg<0 else 1,0)) if sg>0 else ang(3,3,.375,H-7,'z')-M.batch_boolean([bx(-1,4,-.1,.36,q-1.62-(zb+H/2-.3),q+1.05-(zb+H/2-.3)) for q in ZSTR],m3.OpType.Add),P(x,sg*(W-T1-.05),zb+H/2-.3)); X=x-.02; N=(-1,0,0)
            g=lambda name,pts,rs,nb: (S.add(name,D,ext(pts,.3125,'x'),[P(X-.17,0,0)] ,tag='assumed'),S.add('gusset rivet',D,RVS,[face(X-.33 if (k_ if sg>0 else len(rs)-1-k_)<nb else x-.735,a,b,N) for k_,(a,b) in enumerate(rs)]))
            c=lambda pts:[(sg*a,b) for a,b in pts][::sg]
            hh=zt-zb-10; al=lambda p,dy,dz,ss:[(p[0]+dy/math.hypot(dy,dz)*s_,p[1]+dz/math.hypot(dy,dz)*s_) for s_ in ss]     # rivets on the middle line of a brace, from its end
            g('corner brace plate, foot',c([(41,zb+.45),(58.4,zb+.45),(58.4,zb+13),(50,zb+13)]),c([(45,zb+1.9),(49,zb+1.9),(53,zb+1.9),(57.6,zb+6),(57.6,zb+10.5)]+al((53,zb+5),-28,hh,(1.,3.4))),5); g('corner brace plate, top',c([(42,zt-.45),(58.4,zt-.45),(58.4,zt-13),(50,zt-13)]),c([(46,zt-1.9),(50,zt-1.9),(54,zt-1.9),(57.6,zt-6),(57.6,zt-10.5)]+al((53,zt-5),-35,-hh,(1.,3.4))),7)
            g('vertical brace plate, foot',c([(9,zb+.45),(27,zb+.45),(24,zb+9.5),(12,zb+9.5)]),c([(11,zb+1.9),(15,zb+1.9),(19,zb+1.9),(24,zb+1.9)]+al((18,zb+5),35,hh,(1.,3.2))+al((14,zb+5),7,hh,(1.,3.2))),6); g('vertical brace plate, top',c([(15,zt-.45),(35,zt-.45),(31,zt-9.5),(18,zt-9.5)]),c([(17,zt-1.9),(21,zt-1.9),(25,zt-1.9),(29,zt-1.9),(33,zt-1.9)]+al((21,zt-5),-7,-hh,(1.,3.2))+al((25,zt-5),28,-hh,(1.,3.2))),5)
            S.add('diagonal brace',D,flat((x+.02,sg*53,zt-5),(x+.02,sg*18,zb+5),2.5,.375,(1,0,0)),tag='printed'); S.add('diagonal brace, crossing',D,flat((x-.36,sg*53,zb+5),(x-.36,sg*25,zt-5),2.5,.375,(-1,0,0)),tag='printed'); S.add('vertical brace',D,flat((x-.36,sg*21,zt-5),(x-.36,sg*14,zb+5),2.5,.375,(-1,0,0)),tag='printed')
            # rivet where the diagonals cross
            y0=lambda z:53-(zt-5-z)*35/(zt-zb-10); f=lambda z:53-(z-zb-5)*28/(zt-zb-10); zz=min(np.linspace(zb+5,zt-5,200),key=lambda z:abs(y0(z)-f(z))); S.add('crossing rivet',D,cyl(.62,1.2,'x').translate((x-.225,sg*y0(zz),zz))+rev([(0,0),(.56,0),(.56,.01),(.31,.22),(0,.22)]).rotate((0,-90,0)).translate((x+.385,sg*y0(zz),zz))+cyl(1.1,.35,'x').translate((x-.9,sg*y0(zz),zz)))
        if i in(1,3):
            hs=[(y,z,11.) for y in(-47.5,-31,-16,16,31,47.5) for z in((ZB+25.8,ZB+43) if abs(y)==16 else (ZB+18,ZB+42))]; sw=ext([(-58.6,ZB+9),(-10,ZB+9),(-7,ZB+14),(7,ZB+14),(10,ZB+9),(58.6,ZB+9),(58.6,ZT-9),(-58.6,ZT-9)],.1875,'x',hs); S.add('swash plate',D,sw,P(x+.49,0,0)); S.add('swash plate hole ring',D,tube(12.7,11,.25,'x',n=26),[P(x+.712,a,b) for a,b,_ in hs]); S.add('swash ring rivet',D,rv(.3125,8),[face(x+.837,a+5.925*math.cos(q),b+5.925*math.sin(q),(1,0,0)) for a,b,_ in hs for q in np.arange(6)*PI/3+PI/6]); S.add('swash plate rivet',D,RVS,[face(x+.84,s*(y+1.2),z,(1,0,0)) for s in(-1,1) for y in(7.2,22.4,39) for z in np.linspace(ZB+(15.4 if y<10 else 11),ZT-10.6,9) if not(y==39 and 73<z<77 or y==22.4 and 51.4<z<57.3)]+[face(x+.585,s*57.6,z,(1,0,0)) for s in(-1,1) for z in(ZB+12.6,ZB+20,ZB+24,ZB+28,ZB+32,ZB+40,ZT-13.8)]); S.add('swash plate upright',D,ang(2,2,.25,H-19,'z'),[P(x+.59,y,ZB+29.3) for y in(7.2,22.4,39)],both=True)
    # lengthwise swash plates, seen broadside in the cut
    for sg in(-1,1):
        for a,b in((1,2),(3,4)):
            x0,x1=STN[a]+.6,STN[b]-.3; y=sg*38.89; hs=[(U(u),z,9.) for u in((96.6,108.8) if a==1 else (181.,193.9)) for z in(ZB+15.2,ZB+35.)]; zt=ZT-9 if b<4 else ZT-23; hs=[h for h in hs if h[1]<(zt-6 if b<4 else np.interp(h[0]+5,[x0,x1],[ZT-9,zt])-5.6)]; S.add('lengthwise swash plate',D,ext([(x0,ZB+8),(x1,ZB+8),(x1,zt),(x0,zt if b<4 else ZT-9)],.1875,'y',hs),P(0,y,0)); S.add('swash plate hole ring',D,tube(10.95,9,.25,'y',n=24),[P(x,y+s*.22,z) for x,z,_ in hs for s in(-1,1)]); S.add('swash ring rivet',D,rv(.3125,8),[face(x+4.975*math.cos(q),y+.345,z+4.975*math.sin(q),(0,1,0)) for x,z,_ in hs for q in np.arange(6)*PI/3+PI/6])
            # one end is riveted to the upright of the cross swash plate, the other to a post between the foot and the top angle of the next frame
            zq=(ZT-.27) if STN[b]<XS0 else zs(STN[b]+3.2)-.75; zl=[z for z in np.linspace(ZB+11,(zt if b<4 else ZT-9)-1.6,8)]; S.add('lengthwise swash post',D,ang(2.3,2,.25,zq-ZB-.6,'z').mirror((1,0,0)) if sg>0 else ang(2.3,2,.25,zq-ZB-.6,'z').mirror((1,0,0)).mirror((0,1,0)),P(STN[b]-.02,sg*(38.89+.11),(zq+ZB+.52)/2))
            top=zt if b<4 else float(np.interp(x1-1.3,[x0,x1],[ZT-9,zt])); S.add('lengthwise swash rivet',D,RVS,[face(x0+1.3,sg*(38.89-.094),z,(0,-sg,0)) for z in zl if min(abs(z-q) for q in ZSTR)>0]+[face(STN[b]-1.4,sg*(38.89-.094),z,(0,-sg,0)) for z in np.linspace(ZB+9.5,top-1.4,8 if b<4 else 6) if not 73.6<z<77.2]+[face(STN[b]-.27,sg*(39+1.2),z,(-1,0,0)) for z in(ZB+.52+1.9,zq-1.9)])
    # ties across the tank, flat bars twisted at the ends and pinned to lugs
    for u in(24.9,69.8,108.8,154.9,193.9):
        for z in ZSTR:
            x=U(u)
            if x>XS0-4 and z>zs(x)-4: continue
            if u>150 and z<70: x+=-10.5 if u<160 else 0
            tie(S,D,x,z-1.4,59.)
    # lengthwise ties with back brace plate and upright brace plate
    for sg in(-1,1):
        zl_=ZB+25.8; xa,xb=U(194.2),U(212.2); y=sg*19; S.add('lengthwise tie',D,box(xa+6.5-U(8.),.5,2.5,.05).translate(((xa+6.5+U(8.))/2,y,zl_)),tag='printed')
        S.add('back brace plate',D,ext([(X0+T1+.03,zl_-9),(X0+T1+.03,zl_+9),(X0+T1+12.03,zl_+1.5),(X0+T1+12.03,zl_-1.5)],.3125,'y').translate((0,y+sg*.42,0))+bx(X0+T1+.03,X0+T1+.34,min(y+sg*.27,y+sg*4.27),max(y+sg*.27,y+sg*4.27),zl_-9,zl_+9),tag='printed')
        S.add('back brace rivet',D,RVS,[face(X0+a,y+sg*.58,zl_,(0,sg,0)) for a in(8.9,11.)])
        fa=ang(2.5,2.5,.3,11.) if sg>0 else ang(2.5,2.5,.3,11.).mirror((0,1,0)); sa=math.degrees(math.atan2(ZT-ZF,XS1-XS0)); zu=lambda x:zs(x)-.62       # fig 1795: 18 in wide, 5/16 thick, from the bottom to the slope sheet; the sheet of fig 1753 is not as steep as this figure's edge, the plate follows the sheet
        S.add('upright brace plate',D,ext([(xa,ZB+.82),(xb,ZB+.82),(xb,zu(xb)),(xa,zu(xa))],.3125,'y'),P(0,y+sg*.42,0),tag='printed'); S.add('upright brace angle',D,fa,P(xa+5.7,y+sg*.6,ZB+.52))
        S.add('upright brace rivet',D,RVS,[face(xa+d,y+sg*.58,zl_,(0,sg,0)) for d in(1.6,4.6)]+[face(xa+d,y+sg*.9,ZB+2.,(0,sg,0)) for d in(1.5,5.5,9.5)]); S.add('upright brace rivet, bottom',D,RVC5,sunk([(xa+d,y+sg*2.1) for d in(3.5,7.5)]))
    # front truck screen under the foot sheet
    x=-389.; zt=ZF-.55
    for a,b in((-59,-30.05),(-29.95,29.95),(30.05,59)): S.add('tank screen','rail_dirty',M.extrude(CS([[(a,ZB+1.7),(b,ZB+1.7),(b,zt-.2),(a,zt-.2)]])-CS.batch_boolean([CS.circle(.55,7).translate((y,ZB+3.4+r_*2.2)) for r_ in range(5) for y in np.arange(-56.4,56.5,2.4)+(1.2 if r_%2 else 0) if a+.9<y<b-.9],m3.OpType.Add),.25).transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]]).translate((x-.125,0,0)),tag='assumed')       # the road's holes are 5/16 on 1/2 in: drawn larger and fewer
    S.add('tank screen angle','rail_dirty',ang(2.5,2.5,.3,113,'y'),[P(x+.13,0,ZB+.52)]); S.add('tank screen angle rivet','rail_dirty',RVC5,sunk([(x+1.7,y) for y in np.linspace(-54,54,19)])); S.add('tank screen angle, top','rail_dirty',ang(2.5,2.5,.3,113,'y').mirror((0,0,1)),[P(x+.13,0,zt)]); S.add('tank screen key','steel',box(.5,1,3.2),[P(x-.385,y,ZB+7.5) for y in(-55,-28,0,28,55)])
ZSTR=(ZB+15.4,ZB+36.4)      # fig 1753, view of the back: 13 1/8 in above the line of the foot rivets, and 21 in above that
def lin(x,z):
    'on or near the gold lining'
    for x0,x1 in LIN:
        ox,oz=max(x0-x,x-x1),max(LZ[0]-z,z-LZ[1])
        if ox<.7 and oz<.7 and (ox>-2.6 or oz>-2.6): return True
    return False
LIN=((-641.5,-352.),(-344.6,-331.8)); LZ=(ZB+13.3,ZB+58.1)    # photograph of 1914 (validation/photo/photo.png), measured between the tank's back edge (px 90) and front edge (px 932.5) = 323.1 in: 2.608 px to the inch, corrected up to 2.8 in because the front stands 3.5 per cent nearer. The view is slanting, so heights have a scale of their own: 2.96 from the coping to the foot of the tank, 2.87 from the coping to the rail; the mean, 2.92, is taken. The rear end lies at -643.5 there, but the flat of our side begins at -641.7
def rivets():
    G='paint_green'; lt=lambda x,y,z:(-573<x<-409 and ZB+30.6<z<ZB+42.8) or lin(x,z); inp=lambda x,y,z: any(a<x<b for a,b in LIN) and LZ[0]<z<LZ[1]     # behind the lettering the rivets are countersunk
    done=[]; J=(X0+16.13,-489.875,-354.775)          # the three seams of a side
    st=lambda z: any(q-2.35<z<q+1.7 for q in ZSTR)       # where a stiffening angle runs, only its own rivets
    def side(rows,name,mat=G):
        rows=[T for T in rows if not(abs(T[1,3])>W-.1 and min(abs(T[0,3]-j) for j in J+((-552.9,-439.9) if T[2,3]<ZB+4 else ()))<.8)]; k=[]
        for T in rows:
            if abs(T[2,3]-ZB-8)<1.6 and min(abs(T[0,3]-U(13.)),abs(T[0,3]-U(31.)))<3.1: continue      # the feet of the step's hand iron
            if all(np.linalg.norm(T[:3,3]-q)>1.3 for q in done): done.append(T[:3,3].copy()); k.append(T)
        rows=k
        a=off(rows,lambda *p:not lt(*p)); b=off(rows,lt)
        lo=off(a,inp); a=off(a,lambda *p:not inp(*p))
        if a: S.add(name,mat,RV,a,both=True)
        if lo: S.add(name+', low head',mat,RVF,lo,both=True)
        if b: S.add(name+', countersunk',mat,RVC,b,both=True)
    n=(0,-1,0); y=-W; r=lambda x0,x1,z,p: run((x0,y,z),(x1,y,z),p,n); v=lambda x,z0,z1,p: [T for T in run((x,y,z0),(x,y,z1),p,n) if not st(T[2,3]) and not ZF-4.<T[2,3]<ZF+1.2 or x<-400 and not st(T[2,3])]
    side(r(-638.9,-335.9,ZB+2.2,2.75),'side sheet rivet, foot'); side(r(-638.9,-473.4,ZT-1.6,3.4),'side sheet rivet, top sheet angle'); side(off(r(-638.9,-354.8,ZS-1.2,3.4),lambda a,b,c:not -373.5<a<-370),'side sheet rivet, coping lap')
    for z in ZSTR: side(off(r(-629.9,-414.6 if z<70 else -439.2,z-.25,5.5),lambda a,b,c:not -494.6<a<-485.2 and min(abs(a-U(q)) for q in(24.9,69.8,108.8,154.9-(10.5 if z<70 else 0),193.9))>1.35)+[face(a,y,z-.25,n) for a in(-492.9,-486.9)],'side sheet rivet, stiffening angle')
    for x in STN: side(v(x+1.6,ZB+6,(ZT-5) if x<XS0 else zs(x+3.2)-5.6,3.6),'side sheet rivet, cross frame')
    for b in(-1,1):
        for a,c in((1.2,0),(3.,1)): side([t for k,t in enumerate(v(-489.9+a*b,ZB+5,ZT-4.,2.9)) if k%2==c]+[face(-489.9+a*b,y,ZT+1.4,n)]*(c==1),'side seam rivet')
    for x_ in(-635.5,-632.3): side(run((x_,y,ZB+5),(x_,y,ZT-4.),3.4,n)+[face(x_,y,ZT+1.4,n)],'side seam rivet')
    side(v(-356.4,ZB+5,ZT-1.,3.4)+[face(-356.4,y,ZT+1.4,n)],'side seam rivet'); side(v(-353.2,ZB+5,ZT-1.,3.4)+[face(-353.2,y,ZT+a,n) for a in(1.4,4.4,6.2)],'side seam rivet')
    side([face(q[0],y,q[2],n) for q in SLR],'side sheet rivet, slope sheet'); side(r(-385.,-337.3,ZF-2.1,3.4)+[face(-369.77,y,z,n) for z in np.arange(ZF+2.6,ZT-1,3.4)],'side sheet rivet, foot sheet and leg'); S.add('coping rivet',G,RV,[t@P(0,0,-T1-.02) for t in r(-611.9,-370.8,ZC-1.9,6.8)],both=True)
    s=[face(-354.8-10*t+1.,-W+T1,ZL+(ZC-ZL)*(.5-.5*math.cos(PI*t))-1.8,n) for t in(.25,.5,.75)]
    # strap inside each seam
    # straps inside the seams
    [S.add('side butt strap','rail_dirty',q,both=True) for q in (bx(-493.9,-485.9,-W+T1+.03,-W+T1+.29,ZB+4,ZT-3.1,.03)-M.batch_boolean([bx(-501.9,-481.9,-61,-50,q-1.6,q+1.) for q in ZSTR],m3.OpType.Add)).decompose()]
    S.add('side butt strap, rear','rail_dirty',bx(-636.8,-631.3,-W+T1+.03,-W+T1+.29,ZB+4,ZT-3.1,.03),both=True); [S.add('side butt strap, front','rail_dirty',q,both=True) for q in (bx(-357.7,-351.9,-W+T1+.03,-W+T1+.29,ZB+4,ZT+.3,.03)-bx(-380,-340,-61,-50,ZF-3.1,ZF+.05)).decompose()]
    # back sheet
    n=(-1,0,0); x=X0; r=lambda y0,y1,z,p: run((x,y0,z),(x,y1,z),p,n)
    BH=((-12.1,97.8),(-2.7,59.5),(24.6,55.6),(6.2,55.6),(-46.,56.4),(-46.,77.4),(-46.,59.6))      # lamp bracket, builder's plate, ladder bracket and step stand here
    S.add('back sheet rivet',G,RV,off(off(r(-50,50,ZB+2.2,2.75),lambda a,b,c:min(abs(b+32),abs(b-17.5))>4.9)+r(-50,50,ZT-1.6,3.4)+r(-50,50,ZS-1.2,3.4)+[t for z in ZSTR for t in r(-46,46,z,5.4) if not 18.<abs(t[1,3])<20.6 and not(z==ZSTR[0] and 5<t[1,3]<9)]+[t for t in r(4.2,5.2,ZSTR[0],9.)[:1]],lambda a,b,c:all(math.hypot(b-p,c-q)>1.6 for p,q in BH))); S.add('back brace rivet, outside',G,RV,[face(x,s*(19+q),ZB+z,n) for s in(-1,1) for q in(2.3,) for z in(18.4,23.3,28.3,33.3)]); S.add('coping rivet, back',G,RV,[face(X0+T1+.02,y,ZC-1.9,n) for y in np.linspace(-46,46,14) if min(abs(y-24.6),abs(y-6.2))>1.3])
    # corners: rivets follow the round
    for z,p in((ZB+2.2,4),(ZT-1.6,4),(ZS-1.2,4)): S.add('corner rivet',G,RV,[face(X0+8.3-8.3*math.cos(a),-W+8.3-8.3*math.sin(a),z,(-math.cos(a),-math.sin(a),0)) for a in np.radians((16,38,60,82))],both=True)
    c=[face(X1-7+7*math.sin(a),-W+7-7*math.cos(a),z,(math.sin(a),-math.cos(a),0)) for a in np.radians((12,37,62,87)) for z in(ZB+2.2,ZL-1.8)]+[face(X1-7+7*math.cos(a),-YL-7+7*math.sin(a),z,(math.cos(a),math.sin(a),0)) for a in np.radians((10,37,64,88)) for z in(ZB+2.2,ZL-1.8)]+run((X1,-W+9,ZB+2.2),(X1,-YL-9,ZB+2.2),2.7,(1,0,0))+run((X1,-W+9,ZL-1.8),(X1,-YL-9,ZL-1.8),2.7,(1,0,0))+run((-334.8,-YL,ZB+2.2),(-339.8,-YL,ZB+2.2),2.7,(0,1,0))+run((-335.2,-YL,ZL-1.8),(-338.4,-YL,ZL-1.8),3.,(0,1,0))+run((-335.2,-W,ZL-1.8),(-344.2,-W,ZL-1.8),3.,(0,-1,0))
    S.add('water leg rivet',G,RV,c,both=True); S.add('water leg rivet, level of the closet floor',G,RV,[mir(t) for t in r2(-347.8,-335.8,ZF+3.9)+run((X1,-W+9,ZF+3.9),(X1,-YL-9.4,ZF+3.9),2.7,(1,0,0))])
    # deck and coal space
    S.add('top butt strap',G,bx(-567.9,-559.9,-56.6,56.6,ZT+.01,ZT+.26,.03))
    S.add('top sheet rivet',G,RVS,[t for s in(-1,1) for x0,x1 in((-634.9,-582.9),(-574.5,-485.5)) for t in run((x0,s*57.95,ZT+.32),(x1,s*57.95,ZT+.32),3.4,(0,0,1)) if abs(t[0,3]+563.87)>.8]+run((U(1.9),-50,ZT),(U(1.9),50,ZT),3.4,(0,0,1))+[t for x,h in((STN[0]+1.6,0),(-566.4,.26),(-561.,.26),(STN[2]+1.6,0)) for t in run((x,-55,ZT+h),(x,55,ZT+h),3.5,(0,0,1)) if x!=STN[0]+1.6 or min(abs(abs(t[1,3])-q) for q in(30,50))>1.5])
    S.add('tank bottom rivet','rail_dirty',RVC5,sunk([(x,s*57.76) for s in(-1,1) for x in np.arange(-638.6,-336,2.9) if min(abs(x+552.9),abs(x+439.9))>.8 and min(abs(x-q+.2) for q in STN)>.75]+[(X0+2.3,y) for y in np.linspace(-50,50,35)]+[(XF-T1-1.95,y) for y in np.linspace(-33.6,33.6,24)]+[(X1-2.2,s*y) for s in(-1,1) for y in np.linspace(45.5,52,3)]))
    S.add('slope sheet lap rivet','steel',RVS,[t for x,z in((-481.2,ZT+.405),(-477.6,ZT+.405)) for t in run((x,-55,z),(x,55,z),3.6,(0,0,1)) if abs(t[1,3])>12.9]); S.add('foot sheet rivet','steel',RVS,[t for t in run((-387.6,-55,ZF+.375),(-387.6,55,ZF+.375),3.6,(0,0,1))]); S.add('water bottom front rivet',G,RV,[t for z in(ZB+2.2,ZF-2.3) for t in run((XF,-34,z),(XF,34,z),2.9,(1,0,0))])
def r2(x0,x1,z): return run((x0,-W,z),(x1,-W,z),3.4,(0,-1,0))
def coalback():
    G='paint_green'; x=XB; bz=ZBACK; prof=[(-W+.9,ZT+.42),(W-.9,ZT+.42),(W-.9,ZC-.2),(24,bz),(-24,bz),(-W+.9,ZC-.2)]
    S.add('coal back plate',G,ext(prof,.25,'x',c=.03),P(x,0,0),tag='printed'); S.add('coal back foot angle',G,ang(3,3,.375,114,'y').mirror((1,0,0))-M.batch_boolean([bx(-9,9,y-.05,y+2.6,.38,9) for y in(-44.4,-24.4,22.,42.)],m3.OpType.Add),P(x-.14,0,ZT+.42),tag='printed')
    top=[(-W+1.1,ZC-.1),(-24,bz),(24,bz),(W-1.1,ZC-.1)]; S.add('coal back beading',G,sweep([(.6*math.cos(a),.6*math.sin(a)) for a in np.linspace(0,2*PI,10,endpoint=False)],[(x,a,b) for a,b in top])-ext(prof,.26,'x').translate((x,0,0)))
    S.add('coal back stiffener',G,ang(2.5,2.5,.3,24.,'z').mirror((1,0,0)),[P(x-.14,y,ZT+12.86) for y in(-24.4,22.)],tag='printed'); S.add('coal back stiffener',G,ang(2.5,2.5,.3,16.2,'z').mirror((1,0,0)),[P(x-.14,y,ZT+9.3) for y in(-44.4,42.)])
    S.add('coal back stay',G,flat((x-2.8,0,ZT+17),(x-15,0,ZT+.44),2.5,.5,(-1,0,.75)),[P(0,y,0) for y in(-23.8,22.6)]); S.add('coal back stay foot',G,box(4,3,.5,.06),[P(x-15.5,y,ZT+.26) for y in(-23.8,22.6)]); S.bolts('coal back stay bolt',.625,[P(x-16.4+dx,y+0,ZT+.51) for y in(-23.8,22.6) for dx in(0,)],.75,nuts=False)
    n=(-1,0,0); S.add('coal back rivet',G,RVS,[t for t in run((x-.515,-55.6,ZT+2.2),(x-.515,55.6,ZT+2.2),3.2,n) if min(abs(t[1,3]-q-1.25) for q in(-44.4,-24.4,22.,42.))>2.]+[face(x-.44,y+1.5,z,n) for y in(-24.4,22.) for z in np.linspace(ZT+4,ZT+23,7)]+[face(x-.44,y+1.5,z,n) for y in(-44.4,42.) for z in np.linspace(ZT+4,ZT+15,4)])
    S.add('coal back step','cast',ext([(0,0),(3.9,0),(3.9,.5),(1.1,.5),(.8,6.4),(.2,6.4)],8,'y',c=.05).mirror((1,0,0)),[P(x-.16,y,ZT+z) for y,z in((-36,3.6),(-36,11.),(36,3.6),(36,11.))],tag='printed'); S.bolts('coal back step bolt',.625,[face(x-.95,yy+d,ZT+z+3.6,(-1,0,0)) for yy,z in((-36,3.6),(-36,11.),(36,3.6),(36,11.)) for d in(-3,3)],1.1)
def manhole():
    G='paint_green'; o=CS.non_zero([MH]); ring=o-o.offset(-.25,m3.JoinType.Round); S.add('manhole curb',G,upz(ring,ZT-5.5,ZT+4.75),tag='printed'); xm=U(31.5)
    r2_=o.offset(.3,m3.JoinType.Round)-o; S.add('manhole curb angle, upright leg',G,upz(o.offset(.32,m3.JoinType.Round)-o.offset(.01,m3.JoinType.Round),ZT+.02,ZT+2.7)+upz(o.offset(2.5,m3.JoinType.Round)-o.offset(.02,m3.JoinType.Round),ZT+.02,ZT+.34)); q=[p for p in np.array(o.offset(1.6,m3.JoinType.Round).to_polygons()[0])]; q=np.array(q+[q[0]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; t=np.linspace(0,d[-1],56,endpoint=False); CR=[P(np.interp(a,d,q[:,0]),np.interp(a,d,q[:,1]),ZT+.34) for a in t]; S.add('manhole curb rivet',G,RVS,[p for p in CR if not(p[0,3]>U(40.9) and min(abs(p[1,3]-y-s*1.3) for y in(-33.375,-21,-10,10,21,33.375) for s in(-1,1))<1.1)])
    q=np.array(o.offset(.34,m3.JoinType.Round).to_polygons()[0]); q=np.vstack([q,q[:1]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; T=[]
    for a in np.linspace(0,d[-1],48,endpoint=False): i=np.searchsorted(d,a,side='right')-1; e=q[i+1]-q[i]; e/=np.linalg.norm(e); T.append(face(np.interp(a,d,q[:,0]),np.interp(a,d,q[:,1]),ZT+1.7,(e[1],-e[0],0)))
    T=[t for t in T if not(abs(abs(t[0,3]-xm)-8.9)<1.2 and min(abs(t[1,3]-q) for q in(-25.4,1.95,29.3))<1.15)]      # the strainer's hangers lie here
    ly=[y+s*1.3 for y in(-33.375,-21,-10,10,21,33.375) for s in(-1,1)]; S.add('manhole curb rivet',G,RVS,[t for t in T if not(t[0,3]>U(40.9) and min(abs(t[1,3]-q) for q in ly)<1.1)])
    # three lids: the middle one laps over the two at the sides; the left one stands open
    lid=o.offset(.7,m3.JoinType.Round); zl=ZT+4.8; cut=lambda y0,y1,off,h0,h1: upz(lid.offset(off),h0,h1)^bx(X0-5,-571.9,y0,y1,0,200)
    lugs=M.batch_boolean([box(1.8,1.1,5.4,0).translate((U(40.75)+1.2,y+s_*1.3,ZT+3.0)) for y in(-33.375,-21,-10,10,21,33.375) for s_ in(-1,1)],m3.OpType.Add)
    def lidp(y0,y1,dz=0): return (cut(y0,y1,0,zl+dz,zl+.25+dz)+((upz(lid-lid.offset(-.2,m3.JoinType.Round),zl-1.0,zl+.1)^bx(X0-5,-571.9,y0,y1,0,200))))
    S.add('manhole lid, side',G,lidp(-60,-13)-lugs); S.add('manhole lid, middle',G,lidp(-13.1,13.1,.27)+0*0 if False else (cut(-14,14,0,zl+.27,zl+.52)-lugs)+(upz(lid-lid.offset(-.2,m3.JoinType.Round),zl-1.0,zl+.3)^bx(X0-5,-571.9,-12.9,12.9,0,200))-lugs)
    H=P(U(40.75)+1.9,0,ZT+5.); A=H@P(ry=111)@np.linalg.inv(H); S.add('manhole lid, side, thrown open',G,lidp(13,60)-lugs,A)
    for ys,Tq,dz in(((-33.375,-21),np.eye(4),0),((-10,10),np.eye(4),.27),((21,33.375),A,0)):
        for y in ys: 
            S.add('lid hinge strap',G,ext([(-3.4,0),(1.9,0),(1.9,.3),(-3.4,.3)],1.5,'y',c=.04)+cyl(1.3,1.5,'y',c=.04).translate((1.9,0,-.06-dz))-cyl(.77,3,'y',c=0).translate((1.9,0,-.06-dz)),[Tq@P(U(40.75),y,zl+.26+dz)],tag='printed'); S.add('lid hinge strap rivet',G,RVS,[Tq@P(U(40.75)-a,y,zl+.56+dz) for a in(.9,2.6)]); S.add('lid hinge lug',G,box(1.7,1,5.2,.1)-cyl(.77,3,'y',c=0).translate((.7,0,2.0)),[P(U(40.75)+1.2,y+s*1.3,ZT+3.0) for s in(-1,1)],tag='printed'); S.add('lid hinge pin','steel',cyl(.75,4.6,'y').translate((0,.15,0))+cyl(1.1,.3,'y').translate((0,-1.97,0)),P(U(40.75)+1.9,y,ZT+5.0)); S.add('lid hinge pin cotter','steel',cotter(.16,1.1).rotate((90,0,0)),P(U(40.75)+1.9,y+2.15,ZT+5.0)); S.add('lid hinge lug rivet',G,RVS,[face(U(40.75)+2.06,y+s*1.3,ZT+z,(1,0,0)) for s in(-1,1) for z in(1.,1.95)])
    for y,Tq,dz in((-25,np.eye(4),0),(0,np.eye(4),.27),(25,A,0)): S.add('lid handle','steel',pipe([(0,-2.9,-.27),(0,-2.9,2.6),(0,2.9,2.6),(0,2.9,-.27)],.625,.9,8)+M.batch_boolean([cyl(1.1,.2).translate((0,s*2.9,.1))+rev([(0,-.27),(.5,-.27),(.42,-.48),(.2,-.58),(0,-.58)],n=12).translate((0,s*2.9,0)) for s in(-1,1)],m3.OpType.Add),[Tq@P(U(23.8),y,zl+.25+dz)],tag='printed')
    S.add('lid stiffening angle',G,ang(1.25,1.25,.19,15,'x').mirror((0,0,1)),[P(xm,y,zl-.02) for y in(-29.9,-17.)]+[P(xm,-1,zl+.24)]+[A@P(xm,y,zl-.02) for y in(20.4,29.)],tag='printed'); S.add('lid prop','steel',pipe([(0,0,0),(0,0,7)],.6,0,8),A@P(U(24),36,zl-7.005))
    # strainer basket hanging inside the curb
    h=[(y,z) for y in np.arange(-33,33.1,2.2) for z in(-3.,-5.,-7.,-9.,-11.)]; pl=lambda L_: M.extrude(CS([[(-L_/2,-12),(L_/2,-12),(L_/2,-1),(-L_/2,-1)]])-CS.batch_boolean([CS.circle(.5,6).translate((a,b)) for a,b in h if abs(a)<L_/2-1],m3.OpType.Add),.1).transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])
    S.add('filling strainer, side','copper',pl(70),[P(xm-7.4,0,ZT-.4),P(xm+7.4,0,ZT-.4)]); S.add('filling strainer, end','copper',pl(14.4),[P(xm,s*35.1,ZT-.4,rz=90) for s in(-1,1)]); g=[(x,y) for x in np.arange(-6,6.1,2.) for y in np.arange(-33,33.1,2.2)]; S.add('filling strainer, bottom','copper',M.extrude(CS([[(-7.3,-35),(7.3,-35),(7.3,35),(-7.3,35)]])-CS.batch_boolean([CS.circle(.5,6).translate(p) for p in g],m3.OpType.Add),.1),P(xm,0,ZT-12.5)); S.add('strainer rim','steel',upz(outline([(-8.9,-37.6,5.6),(8.9,-37.6,5.6),(8.9,37.6,5.6),(-8.9,37.6,5.6)],0,7),0,.4)-bx(-7.3,7.3,-35,35,-1,1),P(xm,0,ZT-1.5)); S.add('strainer hanger','steel',box(.3,1.4,3.5,.03),[P(xm+s*8.845,y,ZT-.2) for s in(-1,1) for y in(-25.4,1.95,29.3)]); S.add('strainer hanger rivet','steel',RVS,[face(xm+s*8.695,y,ZT+.7,(-s,0,0)) for s in(-1,1) for y in(-25.4,1.95,29.3)])
def scoop():
    D='rail_dirty'; w,d=12.5,14.5; oc=lambda a,b,c:[(-a/2+c,-b/2),(a/2-c,-b/2),(a/2,-b/2+c),(a/2,b/2-c),(a/2-c,b/2),(-a/2+c,b/2),(-a/2,b/2-c),(-a/2,-b/2+c)]
    pts=path([(-493.8,0,ZB-1.),(-495.9,0,ZB+12),(-507.9,0,ZB+42),(-508.9,0,ZT+.6)],34,5); out=sweep(oc(w,d,2.6),pts); q=[np.array(p) for p in pts]; q[0]=q[0]-np.array((0,0,1)); q[-1]=q[-1]+np.array((0,0,1)); inn=sweep(oc(w-.6,d-.6,2.4),q); S.add('scoop pipe inside the tank','cast',(out-inn)-bx(-531.9,-461.9,-20,20,ZB-9,ZB+.03),tag='printed')
    S.add('scoop pipe foot flange','cast',(box(21,20,.9,.1).translate((-493.9,0,ZB+.98))-M.hull(out))); S.studs('scoop pipe foot',.75,[P(-493.9+a,b,ZB+1.43) for a in(-9.4,-3.2,3.2,9.4) for b in(-8.9,8.9)]+[P(-493.9+a,b,ZB+1.43) for a in(-9.4,9.4) for b in(-3.,3.)],D)
    k=len(pts); 
    for f in(.3,.62): i=int(f*(k-1)); p,t=np.array(pts[i]),np.array(pts[i+1])-np.array(pts[i-1]); Tb=face(*p,t,spin=0)@P(rz=0 if abs(face(*p,t)[1,1])>.5 else 90); e=w/2+.65; hb=(ext(CS([oc(w+.9,d+.9,2.7)])-CS([oc(w+.12,d+.12,2.6)]),1.75,'z')+M.batch_boolean([box(1.4,.8,1.75,.05).translate((g*(e+.35),.4,0)) for g in(-1,1)],m3.OpType.Add)-ext(CS([oc(w+.12,d+.12,2.6)]),3,'z'))^M.cube((40,20,9)).translate((-20,.05,-4.5)); S.add('scoop pipe band, half',D,hb,[Tb,Tb@P(rz=180)]); S.bolts('scoop pipe band bolt',.5,[Tb@face(g*(e+.55),.8,0,(0,1,0)) for g in(-1,1)],1.6,D)
    # stays from the bands to the cross frames
    for z in(ZB+24.,ZB+41.): S.add('scoop pipe stay',D,flat((-502.9 if z<ZB+30 else -508.9,s*7.2,z),(STN[2]+3.6,s*13.5,z),2,.375,(0,s,0)) if False else flat((-498.4-(z-ZB-20)*.38,7.2,z),(STN[2]+3.4,14.,z),2,.375,(0,1,0)),both=True)
    # the bonnet that turns the water down into the tank
    x0,x1=-516.9,-478.9; xc=(x0+x1)/2; pr=[(x0,ZT+.4)]+[(xc-19*math.cos(a),ZT+.4+8.2*math.sin(a)) for a in np.linspace(.05,PI-.05,17)]+[(x1,ZT+.4)]; HARD.append(M.hull(ribbon(pr,.3,17.4,0,1))); HARD.append(bx(x0-3.1,x1+3.1,-11.7,11.7,ZT,ZT+.8)); S.add('scoop bonnet','steel',ribbon(pr,.25,17.4,0,1),tag='printed'); cs=CS.non_zero([pr]); S.add('scoop bonnet cheek','steel',ext([tuple(p) for p in cs.offset(-.004,m3.JoinType.Miter).to_polygons()[0]],.25,'y'),[P(0,s*8.2,0) for s in(-1,1)]); S.add('scoop bonnet flange','steel',bx(x0-3,x1+3,-11.6,11.6,ZT+.02,ZT+.38,.04)-bx(x0+.3,x1-.3,-8.2,8.2,ZT-1,ZT+1),tag='printed'); S.add('scoop bonnet rivet','steel',RVS,[t for s in(-1,1) for t in run((x0-1.6,s*10.2,ZT+.38),(x1+1.6,s*10.2,ZT+.38),3.1,(0,0,1))]+[t for x in(x0-1.6,x1+1.6) for t in run((x,-6.5,ZT+.38),(x,6.5,ZT+.38),3.1,(0,0,1))]); S.add('scoop bonnet band','steel',ribbon([(a,b+.27) for a,b in pr[5:13]],.3,17.6,0,1)^bx(xc-1.2,xc+1.2,-20,20,0,200)) 
def vents():
    y=-44.2; a,b=U(29),U(37.5); T=[P(0,0,0)]; S.add('tank vent pipe','paint_black',pipe([(a,y,ZT-3),(a,y,ZC+14),(b,y,ZC+14),(b,y,ZT-3)],1.9,3.6,14),both=True,tag='scaled'); S.add('tank vent flange','paint_black',flange(5,1.9,.5,4,3.7,.5),[P(x,y,ZT+.02) for x in(a,b)],both=True); S.studs('tank vent flange',.5,[P(x+1.85*math.cos(t),y+1.85*math.sin(t),ZT+.52) for x in(a,b) for t in np.radians((45,135,225,315))],both=True); S.add('tank vent clip','steel',box(b-a+2.6,.4,1.6,.05)-cyl(1.94,9).translate((-4.25,0,0))-cyl(1.94,9).translate((4.25,0,0)),P((a+b)/2,y,ZC+2),both=True) if False else S.add('tank vent brace','steel',box(b-a-1.9,.4,1.5,.05),[P((a+b)/2,y,z) for z in(ZC+1,ZT+6)],both=True)
def gates():
    "coal boards in their slides across the mouth of the coal space, with an opening at the shovelling plate"
    x=-349.8; y1=YL-.05; zt=ZL-1; zo=ZPL+15.5; z0=ZPL+.005
    zsec=ext([(0,0),(2,0),(2,.3125),(.3125,.3125),(.3125,2),(0,2)],zt-z0-.3,'z',c=.02)
    for s in(-1,1):
        m=(lambda q:q) if s<0 else (lambda q:q.mirror((0,1,0)))
        S.add('coal board slide','steel',m(zsec),P(x+.92,s*y1,(zt+z0)/2),tag='printed'); S.add('coal board slide, inner','steel',m(zsec.mirror((1,0,0))),P(x-.92,s*y1,(zt+z0)/2),tag='printed'); S.add('coal board slide rivet','steel',RVS,[face(x+d,s*(y1-.3),z,(0,-s,0)) for d in(2.3,-2.3) for z in np.arange(z0+3,zt-1,5.4)])
    n=3; h=(zt-zo)/n
    def plank(l,hh,t=1.7): return (box(t,l,hh-.012,.12)-M.batch_boolean([box(.1,l+1,.1,0).translate((s*t/2,0,z)) for s in(-1,1) for z in np.linspace(-hh/2+1.3,hh/2-1.3,3)],m3.OpType.Add))
    pk=plank(2*y1-1.2,h)
    for i in range(n): S.add('coal board','wood',pk,P(x,0,zo+h*(i+.5)))
    S.add('coal board end strap','steel',box(.25,2,h-.6,.04),[P(x+s*.98,s2*31.5,zo+h*(i+.5)) for i in range(n) for s in(1,) for s2 in(-1,1)]); S.bolts('coal board bolt',.5,[face(x+1.1,s2*31.5,zo+h*(i+.5)+d,(1,0,0)) for i in range(n) for s2 in(-1,1) for d in(-2.4,2.4)],2.05)
    S.add('coal board handle','steel',pipe([(0,-3,0),(1.9,-3,0),(1.9,3,0),(0,3,0)],.6,.8,8),[P(x+.86,y,zo+h*(i+.5)) for i in range(n) for y in(-22,22)]); S.add('coal board handle foot','steel',box(.2,1.8,1.6,.04),[P(x+.95,y+s*3,zo+h*(i+.5)) for i in range(n) for y in(-22,22) for s in(-1,1)])
    # lower wings each side of the shovelling opening, with their posts
    hh=(zo-z0)/2; wl=y1-13.6; pw=plank(wl-.7,hh)
    S.add('coal gate wing board','wood',pw,[P(x,s*(13.6+wl/2),z0+hh*(i+.5)) for i in range(2) for s in(-1,1)]); S.add('coal gate post','steel',ang(2.5,2,.3125,zt-z0,'z').mirror((0,1,0)),[P(x+1.0,-12.9,(zt+z0)/2)]); S.add('coal gate post','steel',ang(2.5,2,.3125,zt-z0,'z'),[P(x+1.0,12.9,(zt+z0)/2)]); S.bolts('coal gate post bolt',.5,[face(x+1.32,s*14.6,z0+hh*(i+.5)+d,(1,0,0)) for s in(-1,1) for i in range(2) for d in(-2,2)],2.3); S.bolts('coal gate wing bolt',.5,[face(x+.86,s*33,z0+hh*(i+.5)+d,(1,0,0)) for s in(-1,1) for i in range(2) for d in(-2,2)],1.75,wash=False); S.add('coal gate wing strap','steel',box(.25,2,2*hh-.5,.04),[P(x-.99,s*33,z0+hh) for s in(-1,1)])
    # the lifting door over the opening, held up on a chain
    S.add('shovelling door','steel',box(.25,24.4,14,.05),P(x+.99,0,zo+8.3)); S.add('shovelling door angle','steel',ang(1.5,1.5,.2,24.3,'y'),P(x+1.13,0,zo+1.4)); S.add('shovelling door rivet','steel',RVS,[face(x+1.33,y,zo+2.3,(1,0,0)) for y in np.linspace(-11,11,8)]); S.add('shovelling door chain','steel',chainlink(1.5,.22),chain((x+2.1,0,zo+14.7),(x+1.95,0,zt+.6),1.5,.22,.05)); S.add('shovelling door eye','steel',tube(1.4,.7,.35,'y',n=12)+box(.7,.9,.3).translate((-.45,0,0)),[P(x+1.93,0,zo+14.2),P(x+1.67,0,zt-.4)])
    S.add('coal board brace','steel',ribbon([(x-1.9,ZF+44),(x-1.9,ZF+38),(x-27.9,ZF+38)],.75,2.5,1.2,1),[P(0,s*(YL-9),0) for s in ()] or [P(0,-30,0),P(0,30,0)]) if False else None
    # shovelling plate on its bearers, flush with the platform in front
    sp=ribbon([(XPL,ZPL),(-379.8,ZPL),(-393.5,ZF+1.1)],.5,2*YL-1.8,3,1)-bx(-347.2,-341.4,35.,40,ZPL-9,ZPL+9)-bx(-337.6,-335.4,35.4,40,ZPL-9,ZPL+9); HARD.append(sp); S.add('shovelling plate','steel',sp); [S.add('shovelling plate bearer','wood',bx(-378.4,x_,-2,2,ZPL-6.4,ZPL-.52,.1),[P(0,y,0) for y in y_]) for x_,y_ in((XPL-.1,(-33.2,-17,0,17,33.2)),)]; S.add('platform cross sill','wood',box(6,2*YL-2.4,ZPL-6.42-ZF-.02,.12),[P(x_,0,(ZPL-6.42+ZF)/2) for x_ in(-352.3,-372.8)]); S.add('shovelling plate screw','steel',rev([(0,0),(.62,0),(.5,.09),(0,.1)],n=12)-box(1.4,.12,.1,0).translate((0,0,.1)),[P(xx,y,ZPL,rz=rng.uniform(0,180)) for xx in(-327.2,-333,-346,-361,-376.8) for y in(-33.2,-17,0,17,33.2)])
    hp=ZPL-6.42-ZB; S.add('platform post','cast',cyl(3.6,hp-1.2).translate((0,0,hp/2))+cyl(8,.7).translate((0,0,.36))+cyl(6.5,.6).translate((0,0,hp-.31))+M.batch_boolean([ext([(1.7,.6),(3.8,.6),(1.7,5)],.6,'y').rotate((0,0,90*i+45)) for i in range(4)],m3.OpType.Add)+M.batch_boolean([ext([(1.7,hp-.5),(3.1,hp-.5),(1.7,hp-4)][::-1],.6,'y').rotate((0,0,90*i+45)) for i in range(4)],m3.OpType.Add),[P(-333.,y,ZB+.01) for y in(-33.2,-17,0,17,33.2)]); S.add('platform post bolt','steel',head(.625),[P(-333.+a,y+b,ZB+.74) for y in(-33.2,-17,0,17,33.2) for a,b in((3.1,0),(-3.1,0),(0,3.1),(0,-3.1)) if abs(y+b)<36.5]); [S.add('platform bridging','wood',box(1.8,w_,4.6,.08),[P(x_,sg_*y,ZPL-3.4) for x_ in(-341.8,-362.8) for sg_ in(-1,1)]) for w_,y in((12.95,8.5),(12.15,25.1))]
    S.add('water bottom front ledge angle','steel',ang(2.5,2.5,.3,2*YL-1,'y').mirror((0,0,1)),P(XF+.02,0,ZF-.03)) if False else None
def closets():
    "curved closet doors at the inner front corner of the left water leg, with hinges and the road's latch"
    def add(name,mat,solid,at=None,both=True,**k):    # drawn on the right, built on the left (the fireman's side)
        at=[P()] if at is None else at if isinstance(at,list) else [at]; S.add(name,mat,solid,[mir(t) for t in at],**k)
    z0,z1=ZF+4.8,ZF+46.2; s=ROUT^CS([[(-335.2,-52.4),(-300,-52.4),(-300,-36),(-335.2,-36)]]); 
    add('curved closet door','paint_green',upz(s,z0,z1),tag='printed'); zc=(z0+z1)/2; x=X1+.27
    add('closet door hinge','paint_black',box(.22,5.2,1.8,.04)+cyl(.75,2.6).translate((.2,-2.9,0)),[P(x+.12,-49.4,z) for z in(z0+5,zc,z1-5)],both=True); add('closet hinge pin','steel',cyl(.4,3.4)+ball(.62,8).translate((0,0,1.8)),[P(x+.32,-52.3,z) for z in(z0+5,zc,z1-5)],both=True); add('closet hinge rivet','paint_black',RVS,[face(x+.23,-49.6+a,z+b,(1,0,0)) for z in(z0+5,zc,z1-5) for a,b in((0,0),(1.7,0))]+[],both=True)
    # latch (fig 1794)
    q=P(X1+.27,-47.3,zc+7.4,ry=90)@P(rz=90); add('door latch guide','cast',flange(3.75,.77,.4,4,2.75,.38)+cyl(1.375,1.06).translate((0,0,.6))-cyl(.77,9),q,both=True,tag='printed'); add('door latch stem','turned',cyl(.75,3.2).translate((0,0,1.)),q,both=True); add('door latch handle','steel',ext(bar((0,0),(0,-4.6),.9,.45),.5).translate((0,0,1.45))-cyl(.77,9),q,both=True); add('door latch nut','steel',nut(.75),q@P(0,0,1.71),both=True); add('door latch screw','steel',rivet(.36),[q@P(1.375*math.cos(t),1.375*math.sin(t),.4) for t in np.radians((45,135,225,315))],both=True)
    add('door bead','paint_green',upz(ROUT.offset(0)^CS([[(-343.8,-52.4),(-300,-52.4),(-300,-36),(-343.8,-36)]]),z0-.01,z0+.0) if False else box(.3,6,.6,.05),[P(x+.15,-45.5,z) for z in(z0+1.,z1-1.)],both=True)
    # what stands in the closets
    add('oil can','copper',rev([(0,0),(3.2,0),(3.2,6),(1.0,8.6),(.7,9.4),(0,9.4)])+pipe([(2.4,0,5.5),(5,0,9),(6.6,0,10)],.7,3,8),[P(-339.8,-51,ZF+5.41),P(-340.8,-44,ZF+5.41,rz=200),P(-337.8,-44,ZF+25.81,rz=-30)]); add('waste box','paint_black',box(9,9,7,.2),[P(-337.8,-52.,ZF+29.32)])
def valves():
    "tank valves: handle and stuffing box on the leg top, shaft in its casing, strainer and seat ring on the floor; gauge cocks; scoop operating valve"
    x,y=-356.5,-47.; z=ZL
    # wells under the floor, figs 1753, 1798, 1818: pressed of 3/8 plate, flange 14 5/8 riveted to the underside of the floor through its 11 in hole, 11 1/4 outside, 5 1/4 deep; the bored plate of fig 1797, 9 1/4 in, lies on the well's bottom inside. The trucks builder's valve is bolted under the front one
    for X_,k in((-356.5,'tank valve well'),(-374.5,'wash-out well')):
        S.add(k,'rail_dirty',rev([(2.9375 if X_>-370 else 3.0625,-5.25),(4.9,-5.25),(5.44,-5.03),(5.625,-4.55),(5.625,-.64),(5.69,-.45),(5.86,-.375),(7.3125,-.375),(7.3125,-.0),(5.75,0),(5.45,-.1),(5.25,-.42),(5.25,-4.5),(5.1,-4.8),(4.8,-4.875),(2.9375 if X_>-370 else 3.0625,-4.875)],n=40),P(X_,y,ZB),both=True,tag='printed')
        S.add(k+' plate','cast',rev([(3.0625,0),(4.625,0),(4.625,.375),(3.0625,.375)],n=32),P(X_,y,ZB-4.875),both=True,tag='printed')
        S.add('tank well rivet','rail_dirty',RVC5,[P(X_+6.6*math.cos(t),y+6.6*math.sin(t),ZB+.5) for t in np.radians(np.arange(0,360,12.)) if X_<-370 or round(math.degrees(t))%60],both=True)
    S.add('wash-out plate rivet','rail_dirty',RVS,[P(-374.5+3.85*math.cos(t),y+3.85*math.sin(t),ZB-4.5) for t in np.radians((30,90,150,210,270,330))],both=True)
    S.add('wash-out plug','brass',rev([(0,-5.5),(3.45,-5.5),(3.45,-5.25),(3.05,-5.25),(3.05,-4.4),(2.6,-4.4),(2.6,-5.1),(0,-5.1)],n=32)+M.hull(M.batch_boolean([bx(-4.62,4.62,-1.25,1.25,-6.7,-6.0,.1)],m3.OpType.Add))+bx(-2.2,2.2,-1.25,1.25,-6.1,-5.45),P(-374.5,y,ZB),both=True,tag='printed')
    # stuffing box on the leg top, figs 1807 and 1819: a cup that holds the casing pipe, the valve plate with its cone in it, gland, handle with a square eye, two stop pins
    S.add('tank valve stuffing box','cast',rev([(1.16,-3.27),(1.7,-3.27),(2.8,-.02),(4.5,-.02),(4.5,.6),(2.6,.6),(2.15,-.35),(1.5,-2.35),(1.16,-2.35)]),P(x,y,z),both=True,tag='printed'); S.add('tank valve plate','cast',rev([(1.2,-1.6),(1.42,-1.6),(1.98,-.0),(2.375,.35),(2.375,.66),(4.5,.66),(4.5,1.285),(2.875,1.285),(2.875,1.66),(1.2,1.66)]),P(x,y,z),both=True,tag='printed')
    S.add('tank valve plate gasket','rubber',tube(9.,5.4,.06),P(x,y,z+.63),both=True) if False else None
    S.bolts('tank valve plate bolt',.5,[P(x+3.7*math.cos(t),y+3.7*math.sin(t),z+1.285) for t in np.radians((105,165,255,315))],1.6,both=True)
    S.add('tank valve shaft gland','brass',rev([(.7,.2),(1.18,.2),(1.18,1.67),(1.45,1.67),(1.45,2.15),(.7,2.15)]),P(x,y,z),both=True); L_=z-ZB
    S.add('tank valve shaft','turned',cyl(1.375,4.3).translate((0,0,L_+1.05))-bx(-3,3,.53,3,L_+2.2,L_+9)-bx(-3,3,-3,-.53,L_+2.2,L_+9)+cyl(2.2,.4).translate((0,0,L_-.05))+cyl(1.,L_-2.8).translate((0,0,L_/2+.4))+box(1.25,1.25,1.75,.04).translate((0,0,1.275))+cyl(.72,1.3).translate((0,0,L_+3.8)),P(x,y,ZB),both=True,tag='printed')
    S.add('tank valve shaft casing','rail_dirty',tube(2.3,1.9,L_-14.6).translate((0,0,(L_+14.6)/2-2.5)),P(x,y,ZB),both=True,tag='printed')
    S.add('tank valve shaft guide','rail_dirty',tube(1.88,1.02,.8),[P(x,y,ZB+k) for k in(14.,30.,46.)],both=True)
    S.add('tank valve handle','steel',cyl(2.125,1.25).translate((0,0,2.82))-(cyl(1.4,3).translate((0,0,2.8))-bx(-3,3,.55,3,0,9)-bx(-3,3,-3,-.55,0,9))+(ext(bar((0,0),(6,0),1.05,.55),.85,c=.06)-cyl(1.38,3)).translate((0,0,2.65))+pipe([(5.9,0,2.7),(6,0,5.65)],.875,0,10)+ball(.875,10).translate((6,0,5.65)),P(x,y,z,rz=25),both=True,tag='printed'); S.add('tank valve handle nut','steel',nut(.72),P(x,y,z+3.45),both=True)
    S.add('tank valve handle stop','steel',cyl(.8,1.9).translate((0,0,.955)),[P(x+3.5*math.cos(t),y+3.5*math.sin(t),z+1.285) for t in np.radians((-3.,53.))],both=True)
    # strainer, fig 1806: a cone in two halves round the shaft, foot 14 1/4, 11 3/4 inside, 4 3/4 at the top, 11 high; it stands on the floor round the well (drawn as one cone, its holes larger and fewer than a real sheet's)
    hs=[(5.875-.3182*(1.6+k*1.55),1.6+k*1.55,a) for k in range(6) for a in np.linspace(0,2*PI,14,endpoint=False)+(.22 if k%2 else 0)]; st=rev([(7.125,0),(7.125,.06),(5.875,.06),(2.435,11.),(2.375,11.),(5.815,0)],n=28)-M.batch_boolean([cyl(.8,2.,'x',0,6).rotate((0,0,math.degrees(a))).translate((r*math.cos(a),r*math.sin(a),h)) for r,h,a in hs],m3.OpType.Add); S.add('tank valve strainer','copper',st,P(x,y,ZB+.5),both=True,tag='printed')
    S.bolts('tank valve strainer bolt',.375,[P(x+6.4*math.cos(t),y+6.4*math.sin(t),ZB+.56) for t in np.radians(np.arange(0,360,60))],.94,both=True)
    # the right leg is full of water to its top: four gauge cocks one above the other, the water plate beside them, and the tank cock (fig 1803) that fills a bucket
    X=X1; cy=-46.
    for i,zz in enumerate((ZB+31.,ZB+41.,ZB+51.,ZB+61.)):
        q=P(X+.02,cy+2.2,zz); S.add('gauge cock pad','cast',cyl(3,.65,'x').translate((.315,0,0)),q); S.kit(cock(.6),q@P(1.66,0,0),'gauge',mats={'cock handle':'brass'}); S.add('gauge cock spout','brass',pipe([(2.6,0,0),(4.3,0,0),(4.3,0,-2.2)],.8,.7,8),q)
    S.add('drip cup','copper',rev([(0,0),(.55,0),(2.2,2.),(2.05,2.),(.5,.15),(0,.15)]),P(X+4.4,cy+2.2,ZB+27.2)); S.add('drip pipe','copper',pipe([(0,0,.05),(0,0,-1.05),(-3.5,0,-1.05),(-3.5,0,-7.5)],.75,.6,8),P(X+4.4,cy+2.2,ZB+27.2)); S.add('drip cup bracket','steel',box(3.635,.9,.25,.03),P(X+1.782,cy+2.2,ZB+27.6)); 
    S.add('water gauge plate','brass',box(.12,2.6,33,.03),P(X+.07,cy-2.4,ZB+46)); S.add('water gauge numeral','paint_black',M.batch_boolean([text(str(n),1.5,.05,plane='front').translate((0,0,(n-4)*4.6)) for n in range(1,8)],m3.OpType.Add),P(X+.156,cy-2.4,ZB+46)); S.add('water gauge plate screw','brass',rivet(.3),[face(X+.13,cy-2.4+a,ZB+46+b,(1,0,0)) for a in(-1.,1.) for b in(-16,0,16)])
    q=P(X+.02,-51.6,ZB+39.5); S.add('tank cock flange','brass',flange(4.4,1.4,.55,4,3.3,.5).rotate((0,90,0)),q); S.studs('tank cock flange',.5,[q@face(.55,1.65*math.cos(t),1.65*math.sin(t),(1,0,0)) for t in np.radians((45,135,225,315))]); S.kit(cock(.9),q@P(2.5,0,0),'tank'); S.add('tank cock spout','brass',pipe([(4.,0,0),(6.4,0,0),(6.4,0,-3)],1.3,1.2,10),q)
    # scoop operating valve with its lock, on the inner wall of the left leg
    q=P(-344.3,YL-.02,ZF+47.2,rx=90); S.add('scoop valve bracket','cast',box(6.15,5.4,.6,.15).translate((.55,0,.3)),q); S.add('scoop valve body','cast',cyl(5.,2.6).translate((0,0,1.9))+M.batch_boolean([cyl(1.7,2.4,'y').translate((a,-3.1,1.48)) for a in(-1.5,1.5)],m3.OpType.Add),q,tag='printed'); S.add('scoop valve cover','brass',cyl(4.8,.6).translate((0,0,3.5))+cyl(1.8,1.0).translate((0,0,4.2)),q); S.add('scoop valve cover bolt','steel',head(.4),[q@P(1.9*math.cos(t),1.9*math.sin(t),3.8) for t in np.radians((0,60,120,180,240,300))]); S.add('scoop valve handle','steel',ext(bar((0,0),(0,8.5),.7,.4),.5).translate((0,0,4.95))+ball(1.5,12).translate((0,8.7,4.95)),q@P(rz=30)); S.add('scoop valve bracket bolt','steel',head(.5),[q@P(a,b,.6) for a in(-2.05,3.05) for b in(-2.25,2.25)])
    # the two air pipes come down in front of the leg, through a notch in the platform, into the trucks builder's unions 4 in above the deck
    yp=36.1; S.add('scoop valve air pipe','copper',cyl(.84,ZF+43.-ZB-4.02).translate((0,0,(ZF+43.-ZB-4.02)/2)),[P(x_,yp,ZB+4.02) for x_ in(-345.8,-342.8)]); zc=(ZF+38,ZF+21,ZF+2.2); S.add('scoop pipe packing','wood',bx(-346.85,-340.9,yp+.44,YL-.02,-.6,.6,.06),[P(0,0,z_) for z_ in zc]); CL=clip(.84); CL.pop('strap bolts'); CT=[face(x_,yp+.42,z_,(0,-1,0),90) for x_ in(-345.8,-342.8) for z_ in zc]; S.kit(CL,CT,'scoop pipe'); S.add('scoop pipe strap bolt','steel',head(.375)+shank(.375,.6),[T@P(0,e,.16) for T in CT for e in(-.97,.97)])
    for x_,z_ in((-345.8,ZF+31),(-342.8,ZF+27.5)): S.kit({a:(m_,q_-cyl(.86,9)) for a,(m_,q_) in union(.84).items()},P(x_,yp,z_),'scoop pipe')
def irons():
    "hand rails, grab irons, steps, ladder, brackets"
    def grab(p,q,n,od=1.,stand=2.6,name='grab iron'):
        p,q,n=(np.array(v,float) for v in(p,q,n)); d=(q-p)/np.linalg.norm(q-p); S.add(name,'paint_black',pipe([p+n*1.22,p+n*stand,q+n*stand,q+n*1.22],od,1.3,12)); ft=[p-d*.0,q+d*.0]
        for f in ft: T=face(*f,n); D=T[:3,:3].T@d; a=math.degrees(math.atan2(D[1],D[0])); T=T@P(rz=a); S.add(name+' foot','forged',ext(outline([(-2.4,-.95),(2.4,-.95),(2.4,.95),(-2.4,.95)],.8),.5,c=.06).translate((0,0,.25))+cyl(1.75,.9).translate((0,0,.75)),T); S.studs(name+' foot',.5,[T@P(s*1.7,0,.5) for s in(-1,1)])
    # tall irons at all four corners: rear ones on the back sheet and on the sides, front ones on the legs
    k=math.cos(PI/4)
    for s in(-1,1):
        a,b=X0+8.3-8.3*k,s*(W-8.3+8.3*k); grab((a,b,ZB+12),(a,b,ZS-10.5),(-k,s*k,0),1.125,2.9,'corner grab iron, back')
        a,b=X1-7+7*k,s*(W-7+7*k); grab((a,b,ZB+22),(a,b,ZL-5),(k,s*k,0),1.125,2.9,'corner grab iron, front')
        grab((U(13.),s*W,ZB+8.),(U(31.),s*W,ZB+8.),(0,s,0),1.,1.5,'step grab iron, side')
        if s<0: grab((X0,-30,ZB+53.5),(X0,-46,ZB+53.5),(-1,0,0),1.,2.3,'back grab iron')      # on the left the ladder is there to hold on to
    # hand rail along the back over the deck edge, on stanchions
    z=ZC+5.9; Y=np.linspace(-46,46,5); S.add('back hand rail','paint_black',pipe([(X0+1.2,-50,ZC-.2),(X0+1.2,-50,z),(X0+1.2,50,z),(X0+1.2,50,ZC-.2)],1.125,2.5,12)); S.add('hand rail stanchion','forged',rev([(0,0),(1.05,0),(1.05,.3),(.55,.6),(.42,2.),(.42,4.7),(.8,5.0),(.8,5.9),(.5,6.15),(0,6.2)],n=12)-cyl(1.14,4,'y').translate((0,0,5.34)),[P(X0+1.2-0,y,ZC+.56) for y in Y[1:-1]]); S.add('hand rail stanchion nut','steel',nut(.5),[P(X0+1.2,y,z+.78) for y in Y[1:-1]])
    # ladder on the back sheet, fig 1793: bars 2 by 1/2, 14 in apart, the inner one 8 in from the middle; three rungs 18 in apart, their middle line 3 in off the tank; the bars reach from 2 1/4 in under the coping's top 4 ft 10 in down, the inner one is 6 ft 4 1/2 in high and goes over the coping
    z1=ZC-2.25; z0=z1-58; xo,xi=X0-4.,X0-2.; xc=X0+T1+.02; xk=xc+T1+.02; zz=[z1-17.5-18*k for k in range(3)]; rh=M.batch_boolean([cyl(.64,60,'y').translate((X0-3,0,z)) for z in zz],m3.OpType.Add); U_=lambda *a:M.batch_boolean(list(a),m3.OpType.Add)
    foot=lambda y0,y1,z,x:U_(bx(xi-.1,x,min(y0,y0+.5),max(y0,y0+.5),z,z+2),bx(x-.5,x,y0 if y1>y0 else y1,y1 if y1>y0 else y0+.5,z,z+2))
    S.add('ladder side rail','paint_black',U_(bx(xo,xi,22.5,23,z0,z1,.05),foot(22.5,25.5,z0,X0-.01),foot(22.5,25.5,z1-2,xc-.01))-rh,tag='printed')
    lo=M.extrude(CS([outline([(xo,z1-3,0),(xi+6+2,z1-3,0),(xi+8,z1+18.5,3.5),(xo,z1+18.5,3.5)])])-CS([outline([(xi,z1-3.1,0),(xi+6,z1-3.1,0),(xi+6,z1+16.5,1.6),(xi,z1+16.5,1.6)])]),.5).transform([[1,0,0,0],[0,0,-1,8.5],[0,1,0,0]])-bx(xi+5.9,xi+9,7,9,z1-4,z1-2)
    S.add('ladder side rail over the coping','paint_black',U_(bx(xo,xi,8,8.5,z0,z1-2.9,.05),lo,foot(8,5.,z0,X0-.01),bx(xk+.01,xi+8,8,8.5,z1-2,z1),bx(xk+.01,xk+.51,5,8.5,z1-2,z1))-rh,tag='printed')
    S.add('ladder rung','paint_black',cyl(.75,13.98,'y')+cyl(.625,15.02,'y')+U_(*[rev([(0,0),(.42,0),(.3,.14),(0,.2)],n=10).rotate((-90*s,0,0)).translate((0,s*7.51,0)) for s in(-1,1)]),[P(X0-3,15.5,z) for z in zz],tag='printed')
    S.bolts('ladder bolt',.5,[face(X0-.51,y,z0+1.5,(-1,0,0)) for y in(24.6,6.2)],1.14); S.bolts('ladder bolt, coping',.5,[face(xc-.51,24.6,z1-1.,(-1,0,0))],.83); S.bolts('ladder bolt, coping',.5,[face(xk+.51,6.2,z1-1.,(1,0,0))],.83)
    # tread step castings
    tread=box(5.6,11,.6,.12)-M.batch_boolean([box(.35,9.6,.3,0).translate((a,0,.28)) for a in np.arange(-2.2,2.3,.88)],m3.OpType.Add); arm=ext([(0,0),(5.2,0),(5.2,-.6),(.8,-4.6),(0,-4.6)],.6,'y')
    S.add('tank step tread','cast',tread,[P(X0-3.6,s*50.5,ZB+z+0) for s in(-1,) for z in(22.,38.)]); S.add('tank step arm','cast',arm.mirror((1,0,0)),[P(X0-.56,-50.5+d,ZB+z-.31) for d in(-4,4) for z in(22,38)]); S.bolts('tank step bolt',.625,[face(X0-.75,-50.5+d*1.0,ZB+z-3.,(-1,0,0)) for d in(-1.6,1.6) for z in(22,38)],1.) if False else S.add('tank step foot','cast',box(.545,10.4,3,.1),[P(X0-.277,-50.5,ZB+z-2.2) for z in(22,38)]); S.add('tank step bolt','steel',head(.625),[face(X0-.55,-50.5+d,ZB+z-2.3,(-1,0,0)) for d in(-2.4,2.4) for z in(22,38)])
    # marker lamps' brackets at the rear corners, lamp bracket and poker brackets
    sock=ext(outline([(-1.6,0),(1.6,0),(1.6,.4),(.9,.4),(.9,5),(-.9,5),(-.9,.4),(-1.6,.4)],0),.35,'y'); q=lambda s:P(U(2.4),s*(W-2.4),ZC-6,rz=-45*s) ; ca=math.cos(PI/4); cp=[(X0+8.3-8.3*ca,s*(W-8.3+8.3*ca),ZC-7,(-ca,s*ca,0)) for s in(-1,1)]; S.add('marker bracket','forged',ext([(0,-3),(.5,-3),(.5,1.2),(3.4,1.2),(3.4,1.7),(2.7,1.7),(2.7,6),(2.2,6),(2.2,1.7),(0,1.7)],1.8,'y',c=.05).rotate((0,0,0)),[face(a,b,c,n)@np.array([[0,1,0,0],[0,0,1,0],[1,0,0,0],[0,0,0,1.]]) for a,b,c,n in cp]); S.add('marker bracket bolt','steel',head(.5),[face(a+n[0]*.5,b+n[1]*.5,c-1.9+d,n) for a,b,c,n in cp for d in(0,1.9)])
    S.add('lamp bracket on the back','forged',ext([(0,-4),(.5,-4),(.5,0),(6,0),(6,.6),(3.5,.6),(3.5,5),(2.9,5),(2.9,.6),(0,.6)],2.4,'y',c=.06).mirror((1,0,0)),P(X0-.0,-12,ZS+3-9)); S.add('lamp bracket bolt','steel',head(.625),[face(X0-.5,-12,ZS-6-z,(-1,0,0)) for z in(1.3,3.2)])
    pb=ext([(-1.75,4.6),(1.75,4.6),(2.1,0),(-2.1,0)],.4,'x')+box(2.2,4,.4,.05).translate((-.9,0,.2))-bx(-3,3,-1.42,-.18,.74,9)-bx(-3,3,.38,1.62,.74,9)+pipe([(0,-1.6,.5),(0,-3.6,1.6),(0,-3.4,4.4)],.7,1.2,8).translate((-.8,0,.02)); S.add('poker bracket','steel',pb,[P(x,s*(W-T1*1.5),ZC+.2) for x in(-453.9,-405.9,-366.8) for s in(-1,1)] if False else [P(x,s*57.4,ZC-.52) for x in(-452.,-415.9,-368.8) for s in(1,)],tag='assumed')
    # fire irons lying in them
    zi=ZC+.75; rk=lambda l:cyl(1.,l,'x',n=10); hook=pipe([(0,0,0),(5,0,0),(5,0,4.5),(1.8,0,4.5)],1.,1.6,8)
    S.add('fire rake','steel',rk(112)+box(2.,13,1.,.1).translate((-56,0,-.2))+M.batch_boolean([box(4,.8,.9,.06).translate((-58.5,y,-.3)) for y in(-5.8,-3,0,3,5.8)],m3.OpType.Add)+tube(4.4,2.8,.9,'z').translate((57.5,0,0)),P(-409.9,57.6-6.,zi+1.6,rz=1.5)) if False else S.add('fire rake','steel',rk(104)+box(1.,1.4,12,.1).translate((-52,0,5.2))+M.batch_boolean([box(3.4,.9,.8,.06).translate((-54,0,y)) for y in(-.2,2.5,5.2,7.9,10.6)],m3.OpType.Add)+tube(4.4,2.8,.9,'y').translate((53.8,0,0)),P(-409.,58.4,zi-.02))
    S.add('slice bar','steel',rk(100)+ext([(-49.5,-.5),(-54,-1.1),(-58,-1.2),(-58,1.2),(-54,1.1),(-49.5,.5)],.6)+tube(4.4,2.8,.9,'z').translate((51.8,-1.6,0)),[P(-409.,56.6,zi-.02)]); S.add('clinker hook','steel',rk(100)+pipe([(-49.8,0,0),(-54,0,0),(-54,0,5.),(-52,0,7)],1.,1.8,8)+tube(4.4,2.8,.9,'y').translate((50.5,0,1.7)),[P(-410.,56.6,zi+1.0)])
    # stop brackets behind the tank, on the deck: after fig 1810 (8 wide, 7 high), but 2.7 deep where 5 is printed, with four bolts for its six rivets: the sill box stands close behind
    S.add('tank stop bracket','cast',ext([(0,0),(-4.9,0),(-4.9,1),(-1,7),(0,7)],8,'y',c=.08)-box(5,6,2).translate((-3.4,0,1.9)) if False else ext([(0,0),(-2.7,0),(-2.7,1),(-1,7),(0,7)],1,'y',c=.08)+box(1,8,7,.1).translate((-.5,0,3.5))+box(2.7,8,1,.1).translate((-1.35,0,.5)),[P(X0-.05,y,ZB+.02) for y in(-32,17.5)],tag='assumed'); S.add('tank stop bracket bolt','steel',head(.75),[face(X0-1.05,y+a,ZB+b,(-1,0,0)) for y in(-32,17.5) for a in(-2.6,2.6) for b in(2.6,5.4)])
def boxes():
    G='paint_black'
    for s in(-1,1):
        x0,x1=U(47),U(62); w=26; y=s*40.; z=ZT+1.; H=11.; cx=(x0+x1)/2; l=x1-x0
        b=bx(x0,x1,y-w/2,y+w/2,z,z+H,.05)-bx(x0+.4,x1-.4,y-w/2+.4,y+w/2-.4,z+.4,z+H+1); S.add('tool box body',G,b); S.add('tool box bearer','wood',box(l,2,.98,.08),[P(cx,y+d,ZT+.5) for d in(-10,10)]); S.add('tool box lid',G,bx(x0-.7,x1+.5,y-w/2-.7,y+w/2+.7,z+H+.02,z+H+.35,.05)+(bx(x0-.7,x1+.5,y-w/2-.7,y+w/2+.7,z+H-1.4,z+H+.1)-bx(x0-.45,x1+.6,y-w/2-.45,y+w/2+.45,z+H-2,z+H+1))); S.add('tool box corner iron','steel',ang(1.5,1.5,.18,H-1.8,'z').translate((-.2,-.2,0)),[P(x0,y-w/2,z+H/2-.8),P(x0,y+w/2,z+H/2-.8,rz=-90)])
        S.add('tool box rivet','steel',rv(.375,9),[face(x0-.2,y+e*(w/2-.85),z+h,(-1,0,0)) for e in(-1,1) for h in(1.5,4.5,7.5)]); S.add('tool box hinge','steel',box(3.4,2,.2,.03).translate((-1.7,0,.1))+cyl(.7,2.2,'y').translate((.25,0,.0)),[P(x1+.4,y+d,z+H+.36) for d in(-8,8)]); S.add('tool box hinge screw','steel',RVS,[P(x1-a,y+d,z+H+.56) for d in(-8,8) for a in(.6,2)]); S.add('tool box hasp','steel',box(.2,1.6,4.2,.04),P(x0-.82,y,z+H-1.4)); S.add('tool box staple','steel',pipe([(0,-.5,0),(-1.,-.5,0),(-1.,.5,0),(0,.5,0)],.3,.3,6),P(x0-.85,y,z+H-2.6)); S.add('padlock','brass',box(1.7,.7,1.7,.15)-M.batch_boolean([cyl(.31,1.2,c=0).translate((a,0,.7)) for a in(-.5,.5)],m3.OpType.Add),P(x0-1.85,y,z+H-4.105)); S.add('padlock shackle','steel',pipe([(-.5,0,.2),(-.5,0,1.8),(.5,0,1.8),(.5,0,.2)],.3,.45,6),P(x0-1.85,y,z+H-4.105)); S.add('tool box handle','steel',pipe([(0,-2.2,0),(0,-2.2,-1.6),(0,2.2,-1.6),(0,2.2,0)],.5,.6,8).rotate((0,-60,0)),P(x0-.2,y,z+6.2) if False else P(cx,y+s*(w/2+.1),z+6,rz=90*s))
def slab(c,H=8.6,s=2.1,t=1.25):
    "one capital in the broad, heavy slab face of the 1914 photograph, drawn from bars; lower left corner on the origin"
    R=lambda x0,y0,x1,y1: CS([[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]); D=lambda x0,x1,w,y0=0.,y1=H: CS([[(x0,y0),(x0+w,y0),(x1+w,y1),(x1,y1)]]); u=lambda *q: CS.batch_boolean(list(q),m3.OpType.Add)
    if c=='I': return u(R(1.5,0,1.5+s,H),R(0,0,s+3,t),R(0,H-t,s+3,H))
    if c=='P': return u(R(1.2,0,1.2+s,H),R(0,0,s+2.9,t),R(0,H-t,3,H),CS([outline([(1.2,3.3),(10.6,3.3,2.5),(10.6,H,2.5),(1.2,H)],0,7)])-CS([outline([(1.2+s,3.3+t),(8.4,3.3+t,1.2),(8.4,H-t,1.2),(1.2+s,H-t)],0,6)]))
    if c=='L': return u(R(1.2,0,1.2+s,H),R(0,0,10.4,t),R(9.,0,10.4,3.2),R(0,H-t,s+2.7,H))
    if c=='E': return u(R(1.2,0,1.2+s,H),R(0,0,10.6,t),R(9.2,0,10.6,3.),R(0,H-t,10.2,H),R(8.8,H-3.,10.2,H),R(1.2,H/2-.55,7.,H/2+.55),R(5.9,H/2-1.5,7.,H/2+1.5))
    if c=='N': return u(R(1.3,0,2.8,H),R(9.6,0,11.1,H),D(8.3,1.,2.8),R(0,0,4.1,t),R(0,H-t,3.4,H),R(8.3,H-t,12.4,H))
    if c=='V': return u(D(5.,1.2,2.7),D(5.2,9.7,1.6),R(0,H-t,5.1,H),R(8.,H-t,12.4,H))
    if c=='A': return u(D(1.3,5.,1.6),D(8.8,4.9,2.7),R(3.,2.1,9.6,3.2),R(0,0,4.4,t),R(7.4,0,12.7,t))
    if c=='Y': return u(R(5.1,0,5.1+s,4.2),D(5.1,1.2,2.6,3.6,H),D(5.6,9.6,1.6,3.6,H),R(3.6,0,8.7,t),R(0,H-t,5.,H),R(8.,H-t,12.4,H))
    p=path([(8.4,6.6,0),(8.,H-.85,0),(1.5,H-.85,0),(1.1,4.9,0),(8.7,3.9,0),(8.7,.85,0),(1.4,.85,0),(1.,2.2,0)],1.55,7); d=[CS.circle(.85,14).translate((a[0],a[1])) for a in p]; return u(*[CS.batch_hull([a,b]) for a,b in zip(d,d[1:])],R(8.,5.5,9.3,H),R(.2,0,1.5,3.1))
def lettering():
    # 8 in high and 13 ft 4 in long, px 275 to 691 of the photograph, so its middle at x -496.5 with the correction for the slanting view, and 38.2 in under the top of the coping (see LIN); heavy broad slab letters close together; solids .03 thick, a hair off the sheet
    H,LEN,XC,ZC_=8.2,160.,-496.5,ZB+35.8; word='PENNSYLVANIA'; one={c:slab(c,H).scale((1.085,1)) for c in set(word)}; one={c:M.extrude(q.translate((-(q.bounds()[0]+q.bounds()[2])/2,-H/2)),.03) for c,q in one.items()}; wd=[one[c].bounding_box()[3]-one[c].bounding_box()[0] for c in word]; kern=[{'VA':-2.7,'LV':-.7}.get(word[i:i+2],0.) for i in range(11)]+[0.]
    def bars(name,s,y,h,x0,x1,z,vert=False):
        "a straight line in short lengths: one bar 280 in long and half an inch high is lost by renderers"
        n=max(1,math.ceil((x1-x0)/20)); l=(x1-x0)/n; S.add(name,'gold',box(h,.026,l+.002,0) if vert else box(l+.002,.026,h,0),[P(z,s*y,x0+l*(i+.5)) if vert else P(x0+l*(i+.5),s*y,z) for i in range(n)],tag='scaled')
    for s,pl in((-1,1),(1,-1)):
        gap=(LEN-sum(wd)-sum(kern))/(len(word)-1); x=XC-pl*LEN/2
        for c,w_,k_ in zip(word,wd,kern): S.add('letter of PENNSYLVANIA','gold',one[c],P(x+pl*w_/2,s*(W+.012),ZC_)@(P(rx=90) if s<0 else P(rz=180)@P(rx=90)),tag='scaled'); x+=pl*(w_+gap+k_)
        def frame(name,x0,x1,z0,z1,r,w):
            r=min(r,(x1-x0)/2-.4)
            o=CS.non_zero([outline([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],r,8)]); q=(o-o.offset(-w,m3.JoinType.Round))-CS([[(x0-1,z0+r),(x1+1,z0+r),(x1+1,z1-r),(x0-1,z1-r)]])-CS([[(x0+r,z0-1),(x1-r,z0-1),(x1-r,z1+1),(x0+r,z1+1)]])
            for c in q.decompose(): S.add(name+', corner','gold',ext(c,.026,'y').translate((0,s*(W+.015),0)),tag='scaled')
            for z in(z0+w/2,z1-w/2): bars(name,s,W+.015,w,x0+r,x1-r,z)
            for x_ in(x0+w/2,x1-w/2): bars(name,s,W+.015,w,z0+r,z1-r,x_,True)
        for x0,x1 in LIN: frame('gold lining, outer line',x0,x1,LZ[0],LZ[1],4.5,.55); frame('gold lining, inner line',x0+1.35,x1-1.35,LZ[0]+1.35,LZ[1]-1.35,3.4,.3)
        # the pale line under the coping: round the rear corner, all along, and down at the front
        yl=W-T1-.009; bars('gold line on the coping',s,yl,.4,X0+8.3,-368.,ZC-4.1); ln=[(-368.,ZC-4.1)]+[(-368.+6.5*math.sin(t),ZC-7.9+3.8*math.cos(t)) for t in np.linspace(.2,PI/2,9)]+[(-361.5,ZS+.5)]
        S.add('gold line on the coping, front end','gold',ext(CS.batch_boolean([CS.batch_hull([CS.circle(.2,8).translate(a),CS.circle(.2,8).translate(b)]) for a,b in zip(ln,ln[1:])],m3.OpType.Add),.026,'y').translate((0,s*yl,0)),tag='scaled')
        S.add('gold line on the coping, round the corner','gold',upz(PL.offset(-T1+.004,m3.JoinType.Round,quality=48)-PL.offset(-T1-.018,m3.JoinType.Round,quality=48),ZC-4.3,ZC-3.9)^bx(X0-1,X0+8.3,min(s*50,s*70),max(s*50,s*70),0,200),tag='scaled')
    S.add('number on the back','gold',text('1737',9,.03,plane='right').rotate((0,0,-90)),P(X0-.017,0,ZB+36.)); 
    q=P(X0-.19,0,ZB+20.); S.add('capacity plate','brass',ext(outline([(-3.5,-2),(3.5,-2),(3.5,2),(-3.5,2)],.45),.344,'x',c=.05),q,tag='printed')
    for z,w in((1.05,'7000 GALS'),(0,'No 1737'),(-1.05,'27000 LBS')): S.add('capacity plate lettering','paint_black',text(w,.75,.05,'helvetiker_bold',plane='right').rotate((0,0,-90)),q@P(-.199,0,z))
    S.add('capacity plate screw','brass',rivet(.3),[q@face(-.17,a,b,(-1,0,0)) for a in(-3.05,3.05) for b in(-1.6,1.6)])
def tools():
    "the fireman's scoop, coal pick and broom, and the sprinkling hose that lays the dust"
    pan=(ext(outline([(-7,-5.2,1),(5,-6.,2),(7.5,-3,2),(7.5,3,2),(5,6.,2),(-7,5.2,1)],1),3.6,'z')-ext(outline([(-9,-5.05),(4.9,-5.85,2),(7.35,-2.9,2),(7.35,2.9,2),(4.9,5.85,2),(-9,5.05)],1),3.6,'z').translate((-.0,0,.16)))
    T=P(-338,25,ZPL+1.807,rz=-20); S.add("fireman's scoop",'steel',pan,T); S.add('scoop socket','steel',pipe([(6.6,0,.4),(9.5,0,2.1),(15,0,5.2)],1.8,8,10),T); S.add('scoop handle','wood',pipe([(14.9,0,5.1),(18,0,7.),(27.1,0,12.75)],1.35,30,10),T); S.add('scoop grip','wood',cyl(1.2,5.2,'y',n=10).translate((28.6,0,14.4)),T); S.add('scoop grip fork','steel',pipe([(28.6,-2.7,14.4),(27.6,-2.4,13.2),(26.6,0,12.4),(27.6,2.4,13.2),(28.6,2.7,14.4)],.6,1.2,8),T)
    # pick and broom stand in clips against the right leg
    for x,l,nm in((-330.3,32,'coal pick'),(-342.4,36,'broom')):
        q=P(x,-YL+1.3,ZPL+.02); S.add(nm+' handle','wood',cyl(1.35,l,n=12).translate((0,0,l/2+(0 if nm=='coal pick' else 9))),q); S.add('tool clip','steel',tube(1.95,1.37,1.,n=16)+box(.5,.5,1.).translate((0,-1.05,0)),[q@P(0,0,z) for z in(14.,27.)])
        if nm=='coal pick': S.add('coal pick head','forged',sweep([(.55,.7),(-.55,.7),(-.55,-.7),(.55,-.7)],[(7.6,0,l-3.4),(4,0,l-1.9),(1.2,0,l-1.5),(-1.2,0,l-1.5),(-4,0,l-1.9),(-6.4,0,l-3.)])+cyl(2.3,1.6).translate((0,0,l-1.5))-cyl(1.35,9,c=0).translate((0,0,l)),q)
        else: S.add('broom','wood',rev([(0,9.2),(1.0,9.2),(1.5,7.5),(3.2,0),(0,0)],n=14).scale((1,.4,1)),q)
    # hose: valve on the leg, three turns on its hook, nozzle
    c=np.array((X1+1.5,-51.2,ZB+53.)); a=np.linspace(.6,2*PI*3.1,72); k=[(.5*math.cos(t),.5*math.sin(t)) for t in np.linspace(0,2*PI,8,endpoint=False)]; pts=[c+(.9*t/6.283,2.9*math.sin(t),7.6*math.cos(t)-.0) for t in a]; S.add('sprinkling hose','hose',sweep(k,pts+[pts[-1]+(1.2,.4,-3),pts[-1]+(1.3,.6,-6.5)])); S.add('sprinkling hose coupling','brass',cyl(1.7,1.6)-cyl(1.02,3,c=0),face(*pts[0],pts[0]-pts[1])); S.add('sprinkling nozzle','brass',cone(1.3,.6,4.2).rotate((180,0,0)).translate((0,0,-2.1)),P(*(pts[-1]+(1.3,.6,-6.52)))); S.add('hose hook','forged',pipe([(-1.12,0,6.4),(3.4,0,6.4),(3.9,0,8.8)],.8,1.,8),P(*c)); S.add('hose hook foot','forged',box(.4,1.7,3.2,.06),P(c[0]-1.3,c[1],c[2]+6.4)); S.add('hose hook screw','steel',head(.4),[face(c[0]-1.1,c[1],c[2]+6.4+d,(1,0,0)) for d in(-1.1,1.1)])
# ------------------------------------------------------------------ coal
def lump(i):
    "coal breaks along flat cleats: a block, its corners and edges struck off at odd angles"
    r=np.random.default_rng(300+i); b=np.array([1.,r.uniform(.7,.98),r.uniform(.48,.8)]); m=box(*(2*b),0).rotate((0,0,0)); sk=np.eye(4); 
    for _ in range(r.integers(9,14)):
        n=r.normal(size=3); n/=np.linalg.norm(n); reach=np.abs(n*b).sum(); d=reach*r.uniform(.62,.86); m=m.trim_by_plane((-n).tolist(),float(-d))
    v=np.asarray(m.to_mesh().vert_properties[:,:3]); v=v+r.normal(0,.035,v.shape); m=M.hull_points(v.tolist()); return m.scale((((4*PI/3)/m.volume())**(1/3)*.93,)*3)     # radius 1 by volume
_SL=np.array(path([(XS0-5.9,0,ZT+.03),(XS0,0,ZT+.03),(XS1,0,ZF),(-384.8,0,ZF)],24,6))
def base(x,y): return np.where(x<XS0-6,ZT+.4,np.where(x<XS1+6,np.interp(x,_SL[:,0],_SL[:,2])+.5,np.where(x<-379.8,np.interp(x,[-395.8,-379.8],[ZF+.95,ZPL+.02]),ZPL+.02)))
def halfw(x): return np.where(x<-371.8,58.6,np.interp(x,[-371.8,-357.8],[58.4,YL-.5]))
def surf(x,y):
    "top of the load: low, as on the photograph (the whole face of the coal back shows above the coping), falling at its own slope toward the gate"
    a=np.abs(y)/60; crown=3.*(1-a**1.9); wob=1.3*np.sin(x*.11+y*.05)+1.1*np.sin(x*.047-y*.13+2)+.8*np.sin(x*.21+y*.19); fr=ZL-7.+(-350.8-x)*.8+2.*np.cos(y*.12); return np.minimum(ZC-8.5+crown+wob*np.clip(1.15-a,0,1),fr)
def spill(x,y): "through the opening, |y|<12.5"; return ZPL+14.5-(x+352.3)*.78-np.abs(y)*.12
def cells(P,real,ok,trim,name):
    """broken coal without a lump inside another: every lump is the room nearer to its own middle than to any other's (a Voronoi cell), closed in a little and its corners struck off along flat cleats.
    P: middles, the first `real` of them become lumps, the others only bound them. ok: solids of the walls. trim: what the lump must not enter."""
    from scipy.spatial import Voronoi; V=Voronoi(P); o=[]
    for i in range(real):
        reg=V.regions[V.point_region[i]]
        if -1 in reg or not reg: continue
        v=V.vertices[reg]
        if np.ptp(v,axis=0).max()>15: continue
        c=v.mean(0); m=M.hull_points((c+(v-c)*.985).tolist()); r=(m.volume()*.2387)**(1/3)
        for _ in range(4): n=rng.normal(size=3); n/=np.linalg.norm(n); d=max((np.asarray(m.to_mesh().vert_properties[:,:3])@n).max()-r*rng.uniform(.12,.4),n@c); m=m.trim_by_plane((-n).tolist(),float(-d))
        for w in ok: m=m^w
        lo=np.array(m.bounding_box()) if not m.is_empty() else None
        if lo is None: continue
        for h,(a,b) in trim:
            if (lo[:3]<b).all() and (lo[3:]>a).all(): m=m-h
        d=m.decompose()
        if not d: continue
        m=max(d,key=lambda q:q.volume())
        if m.volume()<2.5: continue
        r=(m.volume()*.2387)**(1/3); S.add(name or('coal, large lump' if r>3. else 'coal, broken lump' if r>2. else 'coal, egg'),'coal',m,tag='assumed'); o.append(m)
    return o
def settle(names,floor):
    "a lump that touches nothing which stands goes straight down until it does"
    stand=[(m,np.array(b).reshape(2,3)) for m,b in floor]; L_=[(p,k,_world(p,k)) for p in S.p if p['name'] in names for k in range(len(p['T']))]; L_.sort(key=lambda q:q[2].bounding_box()[2]); n=0; far=0
    def hit(m):
        b=np.array(m.bounding_box()).reshape(2,3); return any((h[0]<b[1]).all() and (h[1]>b[0]).all() and (m^s_).volume()>1e-6 for s_,h in stand)
    free=[q for q in L_]; go=True
    while go:                                                              # first what stands as it lies
        go=False
        for q in free[:]:
            m=q[2]; b=np.array(m.bounding_box()).reshape(2,3)
            if any(hit(m.translate(v)) for v in((0,0,-.02),(.02,0,0),(-.02,0,0),(0,.02,0),(0,-.02,0),(0,0,.02))): stand.append((m,b)); free=[w for w in free if w is not q]; go=True
    for p,k,m in free:
        d=0
        while d<12 and not hit(m.translate((0,0,-d-.02))): d+=.02
        assert d<12,('a lump finds no floor',p['name'],m.bounding_box()); m=m.translate((0,0,-d)); T=p['T'].copy(); T[k,2,3]-=d; p['T']=T; stand.append((m,np.array(m.bounding_box()).reshape(2,3))); n+=1; far=max(far,d)
    print(f'   {names[0]}: {n} of {len(L_)} lumps let down on to what lies under them, at most {far:.2f} in')
def _world(p,k): T=p['T'][k].astype(float); return M(m3.Mesh(vert_properties=np.ascontiguousarray(p['V'],np.float32),tri_verts=np.ascontiguousarray(p['F'],np.uint32))).transform(T[:3].tolist())
def coal():
    f=.45 if FAST else 1.; things=[]          # everything of this file that the coal may touch
    for p in S.p:
        if p['name'].startswith(('gold','letter','coal,')): continue
        W_=p['V']@np.swapaxes(p['T'][:,:3,:3].astype(float),1,2)+p['T'][:,None,:3,3]; lo,hi=W_.min(1),W_.max(1)
        for k in range(len(lo)): 
            if hi[k][0]>-660 and hi[k][2]>ZF: things.append((p,k,lo[k],hi[k]))
    def near(a,b): return [(_world(p,k),(l,h)) for p,k,l,h in things if (l<b).all() and (h>a).all()]
    bulk=near((XB-.3,-60,ZF),(-349,60,ZC+3)); bulk=[(m,b) for m,b in bulk if m.volume()>.6]
    xa,xb=XB+.4,-350.85; side=[M.cube((xb-xa,2*58.9,90)).translate((xa,-58.9,ZF))-M.batch_boolean([M.hull_points([(-357.4,g*(YL-.4),z) for z in(0,200)]+[(-372.2,g*58.95,z) for z in(0,200)]+[(-340,g*58.95,z) for z in(0,200)]+[(-340,g*(YL-.4),z) for z in(0,200)]) for g in(-1,1)],m3.OpType.Add)]
    # seeds: an even throw in the crust and in a slab along the middle (so that a cut at y=0 goes through lumps); outside of that only bounding seeds
    n=int(26000*f); C=np.c_[rng.uniform(xa-6,xb+6,n),rng.uniform(-64,64,n),rng.uniform(ZF-6,ZC+7,n)]; top=surf(C[:,0],C[:,1]); low=base(C[:,0],C[:,1]); keep=[]; from scipy.spatial import cKDTree; tr=cKDTree(C); dead=np.zeros(n,bool); rad=np.clip(np.exp(rng.normal(math.log(4.6),.28,n)),3.,9.)
    for i in range(n):
        if dead[i]: continue
        keep.append(i); dead[tr.query_ball_point(C[i],rad[i])]=True
    C=C[keep]; top,low=top[keep],low[keep]; hw=halfw(C[:,0]); inn=(C[:,0]>xa)&(C[:,0]<xb)&(np.abs(C[:,1])<hw)&(C[:,2]<top)&(C[:,2]>low+.4); crust=inn&(C[:,2]>top-6.5); mid=inn&~crust&(np.abs(C[:,1])<4.5); o1=np.r_[np.where(crust)[0],np.where(~crust)[0]]; o2=np.r_[np.where(mid)[0],np.where(~mid)[0]]
    L1=cells(C[o1],int(crust.sum()),side,bulk,None); L2=cells(C[o2],int(mid.sum()),side,bulk,'coal, inside the load')
    # spilled through the opening on to the shovelling plate
    n=int(900*f); Q=np.c_[rng.uniform(-352,-326,n),rng.uniform(-16,16,n),rng.uniform(ZPL-4,ZPL+22,n)]; tr=cKDTree(Q); dead=np.zeros(n,bool); keep=[]
    for i in range(n):
        if dead[i]: continue
        keep.append(i); dead[tr.query_ball_point(Q[i],rng.uniform(2.7,4.6))]=True
    Q=Q[keep]; inn=(np.abs(Q[:,1])<12.2)&(Q[:,0]>-350.8)&(Q[:,0]<-331.5)&(Q[:,2]>ZPL)&(Q[:,2]<np.maximum(spill(Q[:,0],Q[:,1]),ZPL)+1.); o=np.r_[np.where(inn)[0],np.where(~inn)[0]]; gate=near((-352,-13,ZPL-.6),(-326,13,ZPL+24)); L3=cells(Q[o],int(inn.sum()),[M.cube((25,24.9,24)).translate((-350.8,-12.45,ZPL+.02))],gate,'coal, spilled through the gate')
    # the fines between and under them: one body, hollowed where the lumps lie
    nx,ny=(40,22) if FAST else(84,46); xs=np.linspace(xa,xb-.1,nx); t=np.linspace(-1,1,ny); X=np.repeat(xs[:,None],ny,1); Y=t[None]*halfw(xs)[:,None]; Zt=np.maximum(surf(X,Y)-5+rng.uniform(-.5,.9,X.shape),base(X,Y)+.6); m=heights(X,Y,base(X,Y),Zt); v=m.volume()+float(np.trapezoid(np.trapezoid(np.maximum(surf(X,Y)-Zt,0),Y,axis=1),X[:,0]))
    m=m-M.batch_boolean(L1+L2+[a for a,_ in bulk],m3.OpType.Add); big=max(m.decompose(),key=lambda q:q.volume()); S.add('coal fines in the load','soot',big,tag='calculated')
    print('   load: %.0f cubic feet to its top, at 52 lb a cubic foot %.1f tons; %d lumps; fines body %d triangles'%(v/1728,v/1728*52/2000,len(L1)+len(L2)+len(L3),big.num_tri()))
    settle(('coal, large lump','coal, broken lump','coal, egg','coal, inside the load'),bulk+[(big,np.array(big.bounding_box()).reshape(2,3))]); settle(('coal, spilled through the gate',),gate+[(big,np.array(big.bounding_box()).reshape(2,3))])
    # odd lumps where the fireman and the coaling left them: each lies on its broadest face and clear of everything else
    shapes=[]
    for i in range(6):
        m=lump(i); g=m.to_mesh(); q=np.asarray(g.vert_properties[:,:3])[np.asarray(g.tri_verts)]; n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); k=int(np.linalg.norm(n,axis=1).argmax()); m=m.transform(np.linalg.inv(face(0,0,0,-n[k]))[:3].tolist()).rotate((180,0,0)); b=m.bounding_box(); m=m if abs(b[2])<abs(b[5])*3 else m; shapes.append(m.translate((0,0,-m.bounding_box()[2])))
    want=[((-645,-582),(s*40,s*56),ZT) for s in(-1,1) for _ in range(7)]+[((-338.8,-329),(-56,-40) if s<0 else (48.5,56),ZL-.02) for s in(-1,1) for _ in range(4)]+[((-334,-325.5),(s*15,s*33),ZPL) for s in(-1,1) for _ in range(6)]; at={}; put=[]
    for j,((a,b),(c,d),z) in enumerate(want):
        for _ in range(60):
            q=rng.uniform(.5,1.4); T=P(rng.uniform(a,b),rng.uniform(min(c,d),max(c,d)),z+.004,rz=rng.uniform(0,360))@np.diag([q,q,q,1]); m=shapes[j%6].transform(T[:3].tolist()); b_=np.array(m.bounding_box())
            if any((m^h).volume()>1e-6 for h,_ in near(b_[:3],b_[3:])) or any((m^h).volume()>1e-6 for h in put): continue
            put.append(m); at.setdefault(j%6,[]).append(T); break
    for i,T in at.items(): S.add('coal, spilled on the deck','coal',shapes[i],T)
def heights(X,Y,lo,hi):
    n,m=X.shape; hi=np.maximum(hi,lo+.05); V=np.vstack([np.c_[X.ravel(),Y.ravel(),hi.ravel()],np.c_[X.ravel(),Y.ravel(),lo.ravel()]]); N=n*m; F=[]; I=lambda i,j:i*m+j
    for i in range(n-1):
        for j in range(m-1): a,b,c,d=I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1); F+=[(a,b,c),(a,c,d),(N+a,N+c,N+b),(N+a,N+d,N+c)]
    edge=[I(i,0) for i in range(n)]+[I(n-1,j) for j in range(1,m)]+[I(i,m-1) for i in range(n-2,-1,-1)]+[I(0,j) for j in range(m-2,0,-1)]
    for a,b in zip(edge,edge[1:]+edge[:1]): F+=[(a,N+a,N+b),(a,N+b,b)]
    return M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=np.array(F,np.uint32)))
def old_coal():
    "keep the coal of the last build while other parts change: python tender.py nocoal"
    z=np.load(os.path.join(RAW,'tender.npz')); 
    for i,m in enumerate(json.loads(str(z['meta']))):
        if m['name'].startswith('coal,') or m['name'].startswith('coal fines'): S.p.append(dict(name=m['name'],mat=m['mat'],node='',cut=m['cut'],tag=m['tag'],V=z[f'V{i}'],F=z[f'F{i}'],T=z[f'T{i}']))
def fit():
    "what is let into what (letin.py)"
    give(S,[('shovelling plate','slope sheet'),('coping angle inside, back','ladder side rail over the coping'),('sprinkling hose coupling','sprinkling hose'),('hand rail stanchion','back hand rail'),('tank bottom sheet, middle','scoop pipe inside the tank',.03),('coping sheet','water leg top sheet'),('coping sheet','leg slant sheet'),('water leg sheet round the front corner','water bottom front sheet'),('leg slant sheet','tank side sheet, front'),('leg inner sheet','top beading, water leg'),('water leg sheet round the front corner','shovelling plate'),
     ('upright brace plate','upright brace angle'),('back brace plate','back stiffening angle'),('frame side angle','side stiffening angle'),('swash plate','side stiffening angle'),('swash plate','lengthwise tie',.06),('swash plate hole ring','lengthwise tie',.06),('lengthwise swash plate','cross tie',.06),('lengthwise swash plate','diagonal brace, crossing',.03),
     ('scoop pipe band, half','scoop pipe inside the tank'),('scoop pipe stay','scoop pipe band, half'),('top beading, back','back hand rail'),('top beading, back','hand rail stanchion'),('coal back plate','coping angle inside'),('coal back beading','coping angle inside'),
     ('tank vent flange','tank vent pipe'),('curved closet door','door latch stem',.02),('closet door hinge','curved closet door'),('broom','broom handle'),('scoop socket','scoop handle'),("scoop socket","fireman's scoop"),('strainer hanger','strainer rim'),('strainer rim','filling strainer, side'),('strainer rim','filling strainer, end'),('tool box handle','tool box body'),
     ('scoop grip fork','scoop grip'),('scoop handle','scoop grip fork'),('coal pick head','coal pick handle'),('poker bracket','coping sheet'),('poker bracket','top beading, side'),('tank valve handle stop','tank valve stuffing box'),('tank valve shaft','tank valve handle'),('tank valve shaft casing','tank valve shaft guide'),('tank valve shaft guide','tank valve shaft'),('step grab iron, side foot','step grab iron, side'),
     ('manhole lid*','lid handle'),('closet floor','leg corner angle'),('closet floor','leg seam strap'),('closet floor','side butt strap, front'),('closet shelf','leg seam strap'),('lengthwise swash post','diagonal brace, crossing',.03),('lengthwise swash post','cross tie',.06),('scoop pipe stay','scoop pipe inside the tank',.02),('coal back stay foot','coal back stay'),('top beading, water leg','leg top angle'),('top beading, side','leg top angle'),('lid hinge pin','lid hinge pin cotter'),('tank cock handle','tank cock plug'),('gauge cock handle','gauge cock plug'),('tank cock body','tank cock plug'),('gauge cock body','gauge cock plug'),('coal board handle foot','coal board handle'),('scoop valve body','scoop valve air pipe'),('tank cock spout','tank cock body'),('gauge cock spout','gauge cock body'),('tank cock flange','water gauge plate'),('tank cock flange','tank cock body'),('drip cup','drip pipe'),('drip cup bracket','drip cup'),('drip cup bracket','drip pipe'),('hose hook foot','hose hook'),('tool box hasp','tool box staple'),('tool box hinge','tool box lid'),
     ('gold line on the coping','gold line on the coping, front end'),('coping sheet','slope sheet'),('shovelling door eye','shovelling door chain'),('scoop pipe pipe strap','scoop valve air pipe'),('top beading, water leg','top beading, side')])
def main():
    for f in(sheets,framing,rivets,coalback,manhole,scoop,vents,gates,closets,valves,irons,boxes,lettering,tools,old_coal if 'nocoal' in sys.argv else coal):
        n=len(S.p); f(); print('  ',f.__name__,sum(len(p['T']) for p in S.p[n:]),sum(len(p['F'])*len(p['T']) for p in S.p[n:]))
        if f is tools: fit()
    import screws; screws.whole(S,{'door latch screw':(.32,.66),'water gauge plate screw':(.25,.43),'tool box hinge screw':(.33,.53),'capacity plate screw':(.25,.66),'shovelling plate screw':(.5,1.3)})      # these stood as heads on a surface; sizes assumed
    from riveting import whole; whole(S,keep=('crossing rivet',))
    print('   rivets of the swash rings left out where a brace passes:',drop(S,'swash ring rivet',['diagonal brace*']))
    if 'nocoal' not in sys.argv or 1: give(S,[(a,b) for a in('coal fines in the load','coal, large lump') for b in('slope angle rivet','leg slant sheet rivet','leg inner sheet rivet','foot sheet rivet','slope sheet lap rivet')])
    from letin import spot; spot(S)
    for p in S.p: p['T'][:,0,3]+=L.TENDER_DX                 # every number above is where the tender stood until 24 Dec; layout.TENDER_DX moves it to the printed first-to-last-axle length
    S.save(); sys.path.insert(0,'order'); import listcheck; listcheck.check('tender')
if __name__=='__main__': main()
