"""frontend: front deck, bumper beam, draft gear and Janney coupler, slatted pilot, steps, hand holds, running boards with their brackets, board fittings. K4s No. 1737.
Places after the railroad's own elevation of No. 1737 in Engineering (London), 4 August 1916, p. 98, fig. 2, and the photograph above it (fig. 1). Forms after the railroad's drawings in the Locomotive Dictionary 1916 (running boards Figs. 1104 to 1108, pilot step 1064, deck plate 554, front frame casting 555, pivoted pilot coupler 1059 and 1071); those sizes are of other classes, so here they are 'assumed'.
JOINTS (right side; the left is its mirror)
  frame        bar ends (Engineering, 1 Sept 1916, plate XXII, figs. 96 to 98): x 239.5 to 257.5, |y| 19 to 22.9, z 35.75 to 47.75, run into my beam's pockets; nine bolts of mine a side go across through beam, bar and front casting at x 242.75, 248.5, 254.25, z 38.7, 42.2, 45.6. Behind x 239.5 the bar is |y| 19.5 to 21.75; my deck bearer lies on it with 1/2 in screws at x 227.2, 234.4, 242.5, my deck brackets are bolted to its outside at z 42.6.
  cylinders    tail rod tubes y -+44.5, z 41, end at x 257.4 inside the beam's outer pockets; my clips hold them at x 233.25. My stools stand on the valve chest's cast seats at x 169.5 and 198.5, |y| 50.5, z 76.8.
  smokebox     hole 14.8 in the front board at (184, -+50.5) for the casing of the steam pipe. The board ends at x 224.9. His stay stands on it, x 221.05 to 223.4, |y| 45.7 to 51.5: bolt holes .69 at x 222.2, |y| 46.75 and 50.35.
  brakes       air pump stands through the left board, opening x -57.6 to -24.2 right through the edge; reservoirs and cooling pipe hang from the board; brake and signal pipes pass under the beam and between the pilot's slats, top z 27.3. Their hose ends rest in my dummy couplings on the pilot's bottom rail at y -9.3 and -15.5.
  trucks       safety chain staples in the bars, clear of my beam's wings (|y| 23 to 25.2 from x 239.6, z 35.7 to 47.7).
  boiler       bracket feet, 7/8 studs, on the jacket at z 91.5: right x -88, -48, -15, 20, 76, 106; left x -88, -67, -15, 20, 76, 106; at z 86: x 129.4, 139 (none in a lap of the barrel), both sides, all screwed through jacket and lagging into the sheet; on the wrapper no bracket (the photograph shows none) but an angle under the board's inner edge, 12 studs a side at z 87.2 between the stays, assumed.
  backhead     the front end of the screw reverse gear stands out through the cab's front sheet into my box, x -224.7 to -212.4, |y| to 53.4, top z 114.5.
  valve gear   the reach rod leaves that box through a window |y| 46.2 to 51.6, z 92 to 102. Its guide on the board near x -83 is the valve gear's.
  cab          boards and box end against the front sheet, x -224.75.
SIZES AND THEIR SOURCES (inches, z from the rail)
  figures on fig. 2: board tops z 89 and 79; coupler centre z 34.5; heel of the pilot x 252.5, toe x 286. Bar ends and bolts: plate XXII as above.
  scaled there: deck x 224.9 to 261.5, top z 49.1; beam x 247.4 to 260.9, z 28 to 48.6; step of the board x 111.5, its front end 224.9; pilot's foot z 6.7; side step z 15.9; front step x 232 to 240.4, z 64.6; box at the cab. The sheet draws the 5 ft 1 in from the leading axle to the toe 3.4 in too long, and the heel 4.5 in too far forward, against its own figures: scaled places ahead of the axle are uncertain by about that much.
  photograph, fig. 1: slanted strut from the board's end to the deck; no step under the board at the cab.
  borrowed from other classes, so assumed here: buttons on the plates 2 3/4 apart, brackets with three studs, ribbed step treads, front frame casting between the bars, coupler on a pivot pin with yoke and springs.
  assumed, no front view is printed: every width in y (deck 104, beam 99, boards 47.5 to 60, 33 slats at 3.1), the beam's hollow form, bolt and rivet sizes, push pole pockets, sockets for lamp and flag, tool box.
  calculated: placings on the round of the boiler, chain links, springs filling the room between the followers."""
from kit import *
from kit import _hex
import layout as L
from letin import give, drop
S=Sub('frontend'); add=S.add; RNG=np.random.default_rng(1737)
def turned_(at): at=[at] if isinstance(at,np.ndarray) and at.ndim==2 else list(at); return [t@P(rz=float(RNG.uniform(0,60))) for t in at]          # every nut stands at its own angle
_b,_s=S.bolts,S.studs; S.bolts=lambda n,d,at,*a,**k:_b(n,d,turned_(at),*a,**k); S.studs=lambda n,d,at,*a,**k:_s(n,d,turned_(at),*a,**k)
OR=m3.OpType.Add
def U(*a): a=[q for b in a for q in (b if isinstance(b,(list,tuple)) else [b])]; return M.batch_boolean(a,OR) if len(a)>1 else a[0]
def bx(x0,x1,y0,y1,z0,z1,c=.06): return box(x1-x0,y1-y0,z1-z0,c,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)) if c else M.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
def prX(poly,x0,x1,holes=(),c=0): return ext(poly,x1-x0,'x',holes,c).translate(((x0+x1)/2,0,0))       # outline in (y,z)
def prY(poly,y0,y1,holes=(),c=0): return ext(poly,y1-y0,'y',holes,c).translate((0,(y0+y1)/2,0))       # outline in (x,z)
def prZ(poly,z0,z1,holes=(),c=0): return ext(poly,z1-z0,'z',holes,c).translate((0,0,(z0+z1)/2))       # outline in (x,y)
def rv(d,grip,n=10):
    "a driven rivet: snap head on z=0, body, second head below"
    R,h=.82*d,.6*d; return rev([(0,-grip-h),(R*.62,-grip-h*.8),(R,-grip),(d/2,-grip),(d/2,0),(R,0),(R*.86,h*.55),(R*.5,h*.9),(0,h)],n=n)
def screw(d): return U(dome(1.75*d,.5*d),cyl(d,2.2*d,c=0,n=10).translate((0,0,-1.1*d)))-box(2.1*d,.22*d,.4*d,0,(0,0,.5*d))
def oval(cx,cz,w,h): r=h/2; return [(cx+s*(w/2-r)+r*math.cos(a),cz+r*math.sin(a)) for s,a0 in((1,-PI/2),(-1,PI/2)) for a in np.linspace(a0,a0+PI,9)]
def arr(p,q,step,nrm=(0,0,1),spin=0): n=max(2,int(round(np.linalg.norm(np.subtract(q,p))/step))+1); return row(p,q,n,nrm,spin)
def tread(w,d,t,pitch=.7,h=.09,r=.8):
    "tread plate w (x) by d (y), top at z=0, with a raised knurl"
    p=prZ(outline([(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],r),-t,0,c=.05); n,m=int((w-.8)/pitch),int((d-.8)/pitch); k=M.cylinder(h+.03,pitch*.52,pitch*.2,4).translate((0,0,-.03)); return U(p,U([k.translate(((i-(n-1)/2)*pitch,(j-(m-1)/2)*pitch,0)) for i in range(n) for j in range(m)]))
button=lambda h=.13,r=.36:M.revolve(CS([[(0,-.04),(r,-.04),(r*.72,h*.7),(0,h)]]),9)
def buttons(x0,x1,y0,y1,keep=lambda x,y:True,p=2.75,worn=lambda x,y:False):
    "the pressed buttons of the railroad's floor plate; worn low where men walk"
    n=max(1,int((x1-x0)/p)); m=max(1,int((y1-y0)/p)); A,B=button(),button(.07,.33); o=[]
    for i in range(n):
        for j in range(m):
            x=(x0+x1)/2+(i-(n-1)/2)*p; y=(y0+y1)/2+(j-(m-1)/2)*p
            if keep(x,y): o.append((B if worn(x,y) else A).translate((x,y,0)))
    return U(o)
def flat(w,t,pts,r=1.2): return sweep([(-w/2,-t/2),(w/2,-t/2),(w/2,t/2),(-w/2,t/2)],path(pts,r))
I_=np.eye(4)
T_=L.J['trim_K4s']; WD=T_['deck_w']['v']/2      # the other front sizes of trim_K4s came from the July 1914 photograph; the elevation of No. 1737 (Engineering, 4 Aug 1916, p. 98, fig. 2) replaces them:
ZD=49.1; X0D=224.9; XF=261.5; ZP=6.7; ZS=15.9; ZFS=64.6; HEEL,TOE=252.5,286.      # deck top, its two ends, pilot's foot, side step, front step: scaled there; heel and toe of the pilot: figures (2 ft 3 1/2 in and 5 ft 1 in ahead of the leading axle)
CZ=34.5; XP=255.; HX=264.      # coupler: centre 2 ft 10 1/2 in, a figure of fig. 2; pivot pin; head origin, so that the knuckle's face stands at x 280.6 (scaled 280.5)
XB0,XB1=247.4,260.9; WB=49.6; ZB=28.; ZBT=ZD-.5
SC=dict(tag='scaled')
# ====================================================================== 1. FRONT DECK
DK=outline([(X0D,-WD),(XF,-WD,4),(XF,WD,4),(X0D,WD)],0,10); cs=CS([DK]); SEAM=20.6
hatch=(231.5,243.5,-8.,8.)
occupied=[(230.6,234.6,41.2,47.8),(hatch[0]-1.2,hatch[1]+1.2,-9.2,9.2),(247.6,261.,-10.6,10.6),(246.,253.8,11,28),(224.,229.6,-29.4,29.4),(224.,232.4,36.6,40.),(255.,259.4,15,18),(255.,259.4,30.4,33.4),(255.,259.4,45.,50),(249.6,255.4,41.6,47.2)]
def clear(x,y): return not any(a<x<b and c<y<d for a,b,c,d in occupied+[(a,b,-d,-c) for a,b,c,d in occupied])
def deckplate(y0,y1,name):
    q=cs.offset(-.02,m3.JoinType.Miter)^CS([[(X0D-1,y0),(XF+1,y0),(XF+1,y1),(X0D-1,y1)]]); p=M.extrude(q,.5).translate((0,0,ZD-.5))
    if y0<0<y1: p=p-bx(hatch[0],hatch[1],hatch[2],hatch[3],ZD-2,ZD+2,0)
    xs=buttons(X0D+4.2,XF-3.2,y0+(3.2 if y0>-WD else 2.4),y1-(3.2 if y1<WD else 2.4),lambda x,y:clear(x,y) and math.hypot(max(0,x-(XF-5)),max(0,abs(y)-47))<2.2,worn=lambda x,y:x>234 and 9<abs(y)<30).translate((0,0,ZD)); add(name,'paint_black',U(p,xs),**SC)
deckplate(-SEAM+.04,SEAM-.04,'front deck plate, middle'); deckplate(SEAM+.04,WD,'front deck plate, side'); deckplate(-WD,-SEAM-.04,'front deck plate, side')
# deep edge plate, bent round the front corners, in three lengths
ring=lambda a,b:(cs.offset(-a,m3.JoinType.Miter) if a else cs)-cs.offset(-b,m3.JoinType.Miter)
edge=M.extrude(ring(0,.45),2.88).translate((0,0,ZD-3.4))-bx(X0D-1,X0D+.46,-WD-1,WD+1,40,60,0)
side=lambda s:bx(X0D-1,XF-14,*sorted((s*40,s*60)),40,60,0)
add('deck edge plate, front','paint_black',edge-side(1)-side(-1),**SC); [add('deck edge plate, side','paint_black',edge^side(s),**SC) for s in(1,-1)]
an=M.extrude(ring(.46,.74),2.1).translate((0,0,ZD-2.64))+M.extrude(ring(.46,2.7),.27).translate((0,0,ZD-.79)); an=an-bx(X0D-1,X0D+.8,-WD-1,WD+1,40,60,0)-bx(X0D-1,X0D+3.,2.9-WD,WD-2.9,40,60,0)-bx(XB0-.4,XF+1,-WB-.4,WB+.4,40,60,0)
[add('deck edge angle iron','paint_black',q) for q in (an^side(1),an^side(-1),an-side(1)-side(-1)-bx(200,300,-60,0,40,60,0),an-side(1)-side(-1)-bx(200,300,0,60,40,60,0))]
add('deck back angle iron','paint_black',U(bx(X0D,X0D+2.5,24.6,WD-3,ZD-.79,ZD-.52),bx(X0D,X0D+.27,24.6,WD-3,ZD-3,ZD-.52)),I_,both=True)
R58=rv(.625,.77); R58e=rv(.625,.73)
down=[q for s in(1,-1) for q in arr((X0D+1.5,s*(WD-1.7),ZD),(XF-6,s*(WD-1.7),ZD),3.1)]+[q for s in(1,-1) for q in arr((X0D+1.4,s*30.1,ZD),(X0D+1.4,s*46,ZD),3.1)]
down=[q for q in down if not(abs(q[1,3])>48 and min(abs(q[0,3]-x) for x in(229.3,235.9))<1.1)]; add('deck edge rivet','paint_black',R58,down)      # none where the knee brackets stand under the angle
add('deck edge plate rivet','paint_black',R58e,[q for s in(1,-1) for q in arr((X0D+2.2,s*WD,ZD-1.9),(XF-6.5,s*WD,ZD-1.9),3.1,(0,s,0)) if abs(q[0,3]-244)>2.1 and min(abs(q[0,3]-x) for x in(229.3,235.9))>.95])
S.bolts('deck to beam bolt',.75,[face(XF,y,ZD-1.9,(1,0,0)) for y in np.linspace(-45.5,45.5,18)],1.65)
S.add('deck seam bolt','steel',head(.75)+shank(.75,1.36),[face(x,s*(SEAM+d),ZD+.1,spin=17*i) for i,x in enumerate(np.arange(X0D+3.5,XB0-1,5.1)) for s in(1,-1) for d in(-1.55,1.55)]); add('deck bolt washer','steel',washer(.75,.1),[face(x,s*(SEAM+d),ZD) for x in np.arange(X0D+3.5,XB0-1,5.1) for s in(1,-1) for d in(-1.55,1.55)])
csk=lambda p:rev([(0,-1.75),(.25,-1.75),(.25,-.28),(.47,-.02),(0,-.02)],n=16)
BSX=(227.2,234.4,242.5); add('deck bearer on the frame','forged',bx(226,247.3,18.1,23.2,47.77,ZD-.52,.05)-U([rev([(0,-2),(.255,-2),(.255,-.28),(.5,0),(.5,.2),(0,.2)],n=16).translate((x,20.6,ZD-.52)) for x in BSX]),I_,both=True)
add('deck bearer screw','steel',csk(0),[P(x,20.6,ZD-.52) for x in BSX],both=True)      # 1/2 in, tapped into the bar's top: holes printed there (Engineering, 1 Sept 1916, plate XXII), places scaled
# the angle that stands on the rear edge of the deck in fig. 2
add('deck back upstand, angle iron','paint_black',U(bx(X0D,X0D+.27,-28.6,28.6,ZD,ZD+4.2,.05),bx(X0D,X0D+2.4,-28.6,28.6,ZD,ZD+.27,.05)),**SC); add('deck back upstand rivet','paint_black',rv(.5,.8),[face(X0D+1.5,y,ZD+.27) for y in(-23.6,-16.,-10.,-4.,4.,10.,16.,23.6)])
# supports of the side deck: ribbed knee brackets from the frame
bear=U(prX([(23.5,50.86),(51.2,50.86),(51.2,49.4),(46,49.0),(36,46.6),(22.4,43.7),(22.4,49.8),(23.5,49.8)],-.25,.25),bx(-1.6,1.6,23.5,47.45,50.55,50.88,.05),bx(-2.6,2.6,21.77,22.5,43.4,50.0,.1),sweep([(-.2,-.9),(.2,-.9),(.2,.9),(-.2,.9)],[(0,22.4,43.9),(0,36,46.75),(0,46,49.1),(0,51.0,49.5)])).translate((0,0,ZD-51.4))
BRX=(229.3,235.9); add('deck bracket from the frame','paint_black',bear,[P(x) for x in BRX],both=True)
S.bolts('deck bracket bolt',.75,[face(x+dx,22.5,z,(0,1,0)) for x in BRX for dx in(-1.8,1.8) for z in(42.6,)],1.6,nuts=False,both=True); add('deck bracket rivet','paint_black',rv(.625,.9),[face(x+dx,y,ZD) for x in BRX for dx in(-1.05,1.05) for y in(31.,35.4,40.8,46.4)],both=True)
# hatch over the draft gear
hx0,hx1,hy0,hy1=hatch; add('draft gear hatch frame','cast',bx(hx0-1.1,hx1+1.1,hy0-1.1,hy1+1.1,ZD,ZD+.38,.08)-bx(hx0+.7,hx1-.7,hy0+.7,hy1-.7,ZD-1,ZD+1,0))
add('hatch frame screw','steel',screw(.45),[face(x,y,ZD+.38,spin=x*31+y*13) for x in(hx0-.45,hx1+.45) for y in np.linspace(hy0+.2,hy1-.2,5)]+[face(x,y,ZD+.38,spin=x*9) for y in(hy0-.45,hy1+.45) for x in(hx0+2.7,hx0+6.,hx0+9.3)])
add('draft gear hatch lid','cast',tread(hx1-hx0-1.7,hy1-hy0-1.7,.34,.72),P((hx0+hx1)/2,0,ZD+.73))
kn=lambda l,y=0:turn(M.cylinder(l,.32,.32,16,True)-M.cylinder(l+1,.165,.165,16,True),'y').translate((0,y,.3))
add('hatch hinge leaf','forged',U(bx(.1,1.6,-.95,.95,0,.2,.04),kn(1.9)),[P(hx0+.6,y,ZD+.74) for y in(-5,5)]); add('hatch hinge leaf, fixed','forged',U(bx(-1.4,-.1,-1.7,1.7,0,.2,.04),(kn(.7,1.35)+kn(.7,-1.35)).translate((0,0,.34)),[bx(-.32,-.12,q-.35,q+.35,.1,.6,0) for q in(-1.35,1.35)]),[P(hx0+.6,y,ZD+.74-.34) for y in(-5,5)]) 
add('hatch hinge pin','turned',cyl(.322,3.9,'y',c=0,n=16),[P(hx0+.6,y,ZD+1.04) for y in(-5,5)]); add('hatch lift ring','forged',pipe([(1.1*math.cos(a),1.1*math.sin(a),0) for a in np.linspace(0,2*PI*.985,22)],.32,0,8),P(hx0+9.5,0,ZD+1.02)); add('hatch lift staple','forged',pipe([(0,-.45,-.2),(0,-.45,.6),(0,.45,.6),(0,.45,-.2)],.28,.3,8),P(hx0+8.4,0,ZD+.72))
# cast cover over the beam's middle, the low lump in the photograph
hump=prX([(-8.6,0),(8.6,0),(8.6,.3),(7.6,.85),(-7.6,.85),(-8.6,.3)],248.6,260.4,c=.12)-prX([(-7.8,-1),(7.8,-1),(7.1,.4),(-7.1,.4)],249.4,259.6)
add('beam cover casting','cast',U(hump,[bx(248.6,260.4,s*9.3-.95,s*9.3+.95,0,.45,.1) for s in(1,-1)]).translate((0,0,ZD)),**SC); S.bolts('beam cover bolt',.75,[face(x,s*9.5,ZD+.45,spin=x*40) for x in(249.8,254.5,259.2) for s in(1,-1)],1.6,nuts=False)
# ====================================================================== 2. BUMPER BEAM, FRONT FRAME CASTING
b=prZ(outline([(XB0,-WB),(XB1,-WB,1.8),(XB1,WB,1.8),(XB0,WB)],0,8),ZB,ZBT,c=.2); cav=[]
# the frame bars run into the beam: they end at x 257.5 (figure, Engineering, 1 Sept 1916, plate XXII, fig. 96), |y| 19 to 22.9, z 35.75 to 47.75, nine bolts across each end; the tail rods end at 257.4 (figure, 29 Sept, fig. 168)
for a,c,x1 in((8.7,16.7,XB1-1.05),(18.9,23.0,257.55),(25.2,28.7,XB1-1.05),(29.8,37.5,XB1-1.05),(40.2,48.8,XB1-.95)):      # pockets open to the rear
    for s in(1,-1):
        m_=s*(a+c)/2; x0=XB0-1; q=box(x1-x0,c-a,ZBT-ZB-2.2,.5,((x0+x1)/2,m_,(ZB+ZBT)/2))
        if a==18.9: q=U(bx(x0,x1,m_-2.05,m_+2.05,35.65,47.85,0),bx(x0,x1,m_-1.6,m_+1.6,29.1,34.6,.3))
        cav.append(q); cav.append(prZ(oval(254.5,m_,3.7,3.6 if c-a>4.2 else 2.4) if c-a<7 else [(254.5+v,m_+w) for w,v in oval(0,0,7,3.8)],ZB-1,ZB+3))
cav+=[bx(XB0-1,XB1-1.05,-6.25,6.25,ZB-1,40.4,0),bx(XB0-1,XB1-1.05,-6.25,6.25,41.8,ZBT-1.1,0),bx(XB0-1,XB1+1,-8.6,8.6,ZB-1,29.87,0),bx(257.95,XB1+1,-9.1,9.1,ZB-1,31.5,0),prX(outline([(-4.4,27),(4.4,27),(4.4,39.3),(-4.4,39.3)],1),XB1-2,XB1+1),cyl(3.7,3,c=0).translate((XP,0,41)),bx(254.5,XB1-1.05,2.6,4.7,40,42.2,0),bx(254.5,XB1-1.05,-4.7,-2.6,40,42.2,0),bx(XB0-1,XB0+3.1,-WB-1,WB+1,ZB-1,31.6,0)]+[cyl(8.1,3,'x',c=0).translate((258.95,s*44.5,41)) for s in(1,-1)]+[bx(XB0-1,256.2,*sorted((s*28.4,s*30.1)),37.4,46.9,0) for s in(1,-1)]      # the ribs beside the frame are notched from behind, so that the nine long bolts can be put in. Before them: round pockets for the caps of the tail rod tubes, whose screws reach x 260.3 (print: tail rods end at 257.4); room for the truck's wheel cleaners
add('bumper beam','cast',U(b-U(cav),[bx(XB0+.02,XB0+1.6,*sorted((s*3.7,s*6.4)),30.5,40.6,.1) for s in(1,-1)],[bx(239.6,XB0+1.2,*sorted((s*23.02,s*25.2)),35.7,47.7,.12) for s in(1,-1)]),**SC)
S.bolts('beam and casting bolt, through the frame',1.25,[face(x,25.2,z,(0,1,0),11*z+x) for x in(242.75,248.5,254.25) for z in(38.7,42.2,45.6)],8.5,both=True)
fc=U(bx(228,XB0-.02,-17.98,17.98,33,ZBT,.3),bx(239.6,XB0-.02,-18.96,18.96,33,47.7,.2)); fcc=[box(20.0,9.0,ZBT-33-2.6,.8,(239.4,s*12.2,(33+ZBT)/2)) for s in(1,-1)]+[bx(229.6,249,-6.25,6.25,32,47.4,0),bx(226,230,-3.2,3.2,32,41.5,0)]+[prZ(oval(238,s*12.2,9,4.4),32,36) for s in(1,-1)]+[bx(hx0+.3,hx1-.3,-6.2,6.2,45,52,0)]
add('front frame casting','cast',U(fc-U(fcc),[bx(228,XB0-.02,s*7.4-1.12,s*7.4+1.12,29.87,34,.1) for s in(1,-1)],bx(235,XB0-.02,-6.3,6.3,40.1,40.9,0)-bx(237.4,245.2,-3.4,3.4,39,42,0),[bx(x-.4,x+.4,-6.3,6.3,40.5,43.2,0) for x in(236.2,246.8)],[bx(229.3,XP-23.25,*sorted((s*3.3,s*6.4)),30.5,40.5,.1) for s in(1,-1)]))
# push pole pockets in the beam ends' face
pk=U(bx(0,.9,-3.7,3.7,-3.7,3.7,.15),cyl(6.4,1.9,'x').translate((.9,0,0)))-turn(M.sphere(2.6,36),'x').translate((2.6,0,0))
add('push pole pocket','cast',pk,[P(XB1,s*33.6,41.6) for s in(1,-1)]); S.bolts('push pole pocket bolt',.875,[face(XB1+.9,s*33.6+a,41.6+c,(1,0,0),a*c*20) for s in(1,-1) for a in(-2.9,2.9) for c in(-2.9,2.9)],1.95)
# ====================================================================== 3. COUPLER, PIVOTED, WITH ITS DRAFT GEAR (cut of y=0)
H=lambda pts,r=0:outline([(HX+p[0],p[1])+tuple(p[2:]) for p in pts],r)
headplan=H([(3.4,-3),(3.4,3),(4.9,3.9,1),(7.0,6.3,1.5),(10.2,7.5,1),(13.1,7.5,.25),(12.4,6.3,.4),(9.9,4.9,1.2),(9.0,2.9,1),(10.3,2.1,.4),(10.3,-1.0,.5),(12.2,-1.6,.5),(15.3,-2.2,.8),(16.1,-3.9,1.6),(14.6,-5.9,1.6),(11.8,-6.3,2),(8.4,-6.3,.8),(8.1,-7.8,.7),(6.5,-7.8,.7),(5.9,-6.0,1),(4.6,-3.6,1)])
prof=[(HX+2,-3),(HX+4.5,-3.3),(HX+7.4,-5.8),(HX+18,-5.8),(HX+18,5.8),(HX+7.4,5.8),(HX+4.5,3.3),(HX+2,3)]
chead=ext(headplan,11.6,'z',c=.3)^ext(prof,20,'y')
kn_plan=H([(16.6,-3.4,1.6),(16.6,1.3,1.4),(14.9,2.2,1.2),(13.2,1.1,.8),(13.4,-1.2,.8),(11.9,-2.1,.6),(9.1,-1.7,.4),(9.1,-4.0,.5),(11.4,-5.1,1),(14.2,-6.1,1.6)])
gap=CS([kn_plan]).offset(.22,m3.JoinType.Round); chead=chead-M.extrude(gap,9.7).translate((0,0,-4.85))
kp=(HX+13.6,-3.8); chamber=U(bx(HX+5.3,HX+8.1,-1.7,1.7,-7,6.2,0),bx(HX+7.5,HX+9.15,-1.55,.05,-7,.35,0))      # open below: the lock goes in from there with its lift pin and hangs from the split cap by the pin's ring
chead=chead-U([bx(HX+3.9,HX+8.6,4.6,9,a,c,.3) for a,c in((-4.1,-2.2),(-1.6,1.6),(2.2,4.1))])                      # pockets in the guard arm side
shk=U(bx(XP+1,HX+4.4,-2.95,2.95,-3,3,.3),cyl(5.9,6,c=.3).translate((XP,0,0)),prZ(outline([(HX+1.5,-2.95),(HX+2.9,-2.95),(HX+5.2,-4.5),(HX+5.2,4.5),(HX+2.9,2.95),(HX+1.5,2.95)],.3),-1.1,1.1),prY([(HX+1.5,-2.9),(HX+2.9,-2.9),(HX+5.6,-4.6),(HX+5.6,4.6),(HX+2.9,2.9),(HX+1.5,2.9)],-.7,.7))-U([bx(XP+4.2,HX+2.2,s*2.95-.45,s*2.95+.45,a,c,.2) for s in(1,-1) for a,c in((.5,2.3),(-2.3,-.5))])
horn=bx(HX+5.0,HX+8.6,-2.4,2.4,5.2,6.5,.3)
ears=U(cyl(3.6,1.25,c=.2).translate((*kp,5.9)),cyl(3.6,1.0,c=.2).translate((*kp,-5.8)))
add('coupler head and shank','cast',(U(chead,shk,horn,ears)-U(cyl(1.72,30,c=0).translate((*kp,0)),cyl(3.1,8,c=0).translate((XP,0,0)),chamber,bx(HX+5.9,HX+7.5,-.75,.75,4,8,0))).translate((0,0,CZ)),**SC)
add('coupler knuckle','forged',(ext(kn_plan,9.4,'z',c=.35)-cyl(1.59,20,c=0).translate((*kp,0))-cyl(1.0,20,c=0).translate((HX+15.0,.9,0))-bx(HX+8.8,HX+10.4,-3.2,0,-1.2,1.2,.2)).translate((0,0,CZ)),**SC)
add('knuckle pin','turned',U(cyl(1.6,13.9,c=.15).translate((0,0,-.25)),cyl(2.5,.7,c=.2).translate((0,0,6.9)))-cyl(.3,4,'x',c=0).translate((0,0,-6.75)),P(*kp,CZ)); add('knuckle pin cotter','steel',cotter(.24,2.4),P(*kp,CZ-6.75,rz=35))
add('coupler lock','cast',U(bx(HX+5.5,HX+7.9,-1.5,1.5,-4.6,1.8,.2),bx(HX+5.9,HX+7.5,-1.3,1.3,1.5,4.2,.2),bx(HX+7.6,HX+9.0,-1.4,-.1,-3.34,.2,.15)).translate((0,0,CZ))-bx(HX+6.4,HX+7.0,-.45,.45,CZ+2.6,CZ+5,0)-cyl(.405,4,'y',c=0).translate((HX+6.7,0,CZ+3.1)))
add('lock lift pin','forged',U(bx(HX+6.42,HX+6.98,-.32,.32,CZ+2.7,CZ+7.4,.08),bx(HX+5.97,HX+7.43,-.17,.17,CZ+6.862,CZ+7.3,.03),turn(tube(1.5,.72,.34),'y').translate((HX+6.7,0,CZ+7.9)))-cyl(.405,4,'y',c=0).translate((HX+6.7,0,CZ+3.1))); add('lock chamber cap','cast',bx(-1.6,1.6,.005,2.35,-.175,.175,.03)-cyl(1.05,3,c=0),[P(HX+6.7,0,CZ+6.68,rz=a) for a in(0,180)]); add('lock toggle pin','turned',cyl(.4,2.7,'y').translate((HX+6.7,0,CZ+3.1)))
S.studs('lock cap',.375,[face(HX+x,y,CZ+6.5) for x in(5.65,7.75) for y in(-1.75,1.75)],up=.5)
add('pivot bushing','turned',tube(3.08,2.56,6.0).translate((XP,0,CZ)))
add('coupler pivot pin','turned',U(cyl(2.5,10.7,c=.2).translate((0,0,-.3)),cyl(3.4,.55,c=.12).translate((0,0,4.95)),box(.45,.7,.55,.04,(1.75,0,4.95)))-cyl(.42,6,'y',c=0).translate((0,0,-5.2)),P(XP,0,CZ)); add('pivot pin cotter','steel',cotter(.34,2.9),P(XP,0,CZ-5.2,rx=180))
# yoke: two straps with eyes, bent round the back
yk=outline([(XP-24.8,-4.62,1.6),(XP-24.8,4.62,1.6),(XP+3.4,4.62),(XP+3.4,3.12),(XP-23.3,3.12,1.1),(XP-23.3,-3.12,1.1),(XP+3.4,-3.12),(XP+3.4,-4.62)],0)
yoke=ext(yk,6.6,'y',c=.12)^U(bx(XP-28,XP,-2.6,2.6,-7,7,0),cyl(6.6,14,c=0,n=40).translate((XP,0,0))); add('coupler yoke','forged',(yoke-cyl(2.62,14,c=0).translate((XP,0,0))).translate((0,0,CZ)))
fol=lambda x0,x1:bx(x0,x1,-6.1,6.1,CZ-2.98,CZ+2.98,.2)
add('front follower with buffing shoe','cast',U(fol(XP-9.2,XP-7.62),bx(XP-8,XP-1.2,-2.4,2.4,CZ-2.8,CZ+2.8,.2)-cyl(6.14,8,c=0).translate((XP,0,CZ))))
add('middle follower','cast',fol(XP-16.,XP-14.9)); add('rear follower','cast',fol(XP-23.2,XP-21.6))
for x0,x1 in((XP-14.9,XP-9.2),(XP-21.6,XP-16.)):
    l=x1-x0; at=[P(x0,sy,CZ) for sy in(-3.05,3.05)]; add('draft spring, outer coil','forged',coil(4.55,1.0,4.2,l,20,'x'),at); add('draft spring, inner coil','forged',coil(2.35,.62,6,l,16,'x'),at); add('draft spring spool','turned',cyl(1.3,l-1.3,'x').translate((l/2-.64,0,0)),at)
add('draft gear carrier plate','cast',U(bx(228,XP+2.85,-8.4,8.4,28.95,29.8,.12),bx(230.6,XP-3.,-2.6,2.6,29.6,29.875,.05),[bx(XP-13.5,XP+2.6,y-.4,y+.4,28.2,29.1,.12) for y in(-4,4)],[bx(228,XP-20.8,y-.4,y+.4,28.4,29.1,.12) for y in(-4,4)],cyl(5.4,1.0).translate((XP,0,28.5)))-cyl(4.5,2.6,c=0).translate((XP,0,29.2)))
S.studs('carrier plate',.875,[face(x,s*7.4,28.95,(0,0,-1),x*9) for x in(229.6,234.4,241.,245.6,251.7,256.4) for s in(1,-1)],up=1.4)
# striking plate, carry iron
add('coupler striking plate','cast',prX(outline([(-7.4,31.7),(7.4,31.7),(7.4,40.2),(5.6,42.4),(-5.6,42.4),(-7.4,40.2)],.8),XB1,XB1+1.5,c=.2)-prX(outline([(-4.3,30),(4.3,30),(4.3,39.2),(-4.3,39.2)],.8),XB1-1,XB1+3)); S.bolts('striking plate bolt',.875,[face(XB1+1.5,s*y,z,(1,0,0),z*8) for s in(1,-1) for y,z in((5.3,34),(5.3,38.4),(3.6,41.1))],2.6)
add('coupler carry iron','forged',U(bx(258.45,260.8,-8.9,8.9,30.5,31.48,.1),bx(258.9,259.9,-6.,6.,29.85,30.7,.1))); S.studs('carry iron',.75,[face(259.6,s*7.5,30.5,(0,0,-1),s*9) for s in(1,-1)],up=1.4)
# ====================================================================== 4. UNCOUPLING LEVER: a round rod across the deck, turning in stanchions; from its middle an arm reaches forward and a chain hangs to the lock (photograph 1914, end of the arm at x 267 to 271, z 57)
RZ=ZD+2.6; RX=257.2; AX,AZ=HX+6.7,57.3; lev=pipe([(RX,.0,RZ),(RX,49.8,RZ),(263.4,49.8,RZ-.8),(263.4,49.8,RZ-13.)],1.05,1.5,12); tp=face(RX,0,RZ,(.35,0,1)); tph=taperpin(.315,2.31).transform(tp[:3].tolist()); add('uncoupling lever','forged',U(lev,lev.mirror((0,1,0)),[ball(1.5,12).translate((263.4,s*49.8,RZ-13.)) for s in(1,-1)])-tph,**SC)
add('uncoupling lever lifting arm','forged',U(prY(bar((RX,RZ),(AX,AZ),1.1,.62),-.35,.35),cyl(2.1,1.8,'y').translate((RX,0,RZ)))-cyl(1.05,3,'y',c=0).translate((RX,0,RZ))-cyl(.45,3,'y',c=0).translate((AX,0,AZ))-tph,**SC); add('lifting arm taper pin','turned',taperpin(.32,2.3),face(RX,0,RZ,(.35,0,1)))
SY=[s*y for s in(1,-1) for y in(16.4,31.8,46.4)]; st=U(rev([(0,0),(1.25,0),(1.25,.35),(.72,.55),(.56,.9),(.52,RZ-ZD-1.1),(.6,RZ-ZD-.8),(0,RZ-ZD-.6)],n=16),cyl(2.0,1.3,'y',c=.12).translate((0,0,RZ-ZD)))-cyl(1.1,4,'y',c=0).translate((0,0,RZ-ZD)); add('lever stanchion on the deck','forged',st,[P(RX,y,ZD) for y in SY]); add('stanchion stud','steel',cyl(.75,1.9).translate((0,0,-.6)),[P(RX,y,ZD) for y in SY])
add('uncoupling lever collar','steel',tube(1.8,1.07,.6,'y'),[P(RX,s*y,RZ) for s in(1,-1) for y in(15.4,45.4)]); add('collar set screw','steel',head(.3),[face(RX,s*y,RZ+.88) for s in(1,-1) for y in(15.4,45.4)])
add('lift chain link','forged',chainlink(1.5,.26),[P(AX,0,55.905-.974*i,rz=90*(i%2)) for i in range(14)]); add('lift chain shackle','forged',U(pipe([(0,-.5,-.3),(0,-.5,-1.03),(0,.5,-1.03),(0,.5,-.3)],.25,.4,8),[cyl(.9,.26,'y').translate((0,s*.5,0)) for s in(1,-1)])-cyl(.42,3,'y',c=0),P(AX,0,AZ)); add('lift chain shackle pin','turned',U(cyl(.4,1.7,'y'),turn(nut(.32),'y').translate((0,.66,0))),P(AX,0,AZ))
# ====================================================================== 5. PILOT
NS,PT,SW=16,3.1,1.25; zt0,zt1=28.6,33.4; XR=XB1+1.4; XS_=HEEL+4.
xl=lambda y:XS_+(TOE-XS_)*(1-(max(abs(y),2.5)-2.5)/49.5)                    # front line of the bottom rail
nrm=np.array((49.5,TOE-XS_)); nrm/=np.linalg.norm(nrm)
rail=lambda s:U(prZ([(HEEL,s*51.2),(xl(51.2)-.1,s*51.2),(xl(4.5)-.1,s*4.5),(xl(4.5)-5.,s*4.5),(HEEL+3,s*46.)],ZP,ZP+.7,c=.08),prZ([(xl(52),s*52),(xl(4.0),s*4.0),(xl(4.0)-.6,s*4.0),(xl(52)-.6,s*52)],ZP,ZP+2.9,c=.08))
[add('pilot bottom rail','paint_black',rail(s),**SC) for s in(1,-1)]
nose=prZ(outline([(TOE,-2.2),(TOE,2.2),(xl(8)+.35,8),(xl(8)-4.2,8),(TOE-6.6,4),(TOE-6.6,-4),(xl(8)-4.2,-8),(xl(8)+.35,-8)],.5),ZP-.45,ZP+3.4,c=.25)-U([prZ([(xl(20),s*20),(xl(4)+.03,s*4),(xl(4)-9,s*4),(xl(20)-9,s*20)],ZP-.02,ZP+2.92) for s in(1,-1)])-prZ([(TOE-.55,-2.3),(TOE-.55,2.3),(xl(5)-.55,5),(xl(7.4)-.55,7.4),(TOE-16,7.4),(TOE-16,-7.4),(xl(7.4)-.55,-7.4),(xl(5)-.55,-5)],ZP+.55,ZP+9); add('pilot nose shoe','cast',nose,**SC)
S.add('nose shoe bolt','steel',head(.75)+shank(.75,.92),[face(xl(y)+.35,s*y,ZP+1.5,(nrm[0],s*nrm[1],0)) for s in(1,-1) for y in(5.4,7.05)])      # tapped into the rail: the slats leave no room for nuts
def octs(x0,x1,y,z,t,c): return M.hull_points([(x,y+q,z+k) for x,q in((x0,-SW/2),(x0,SW/2),(x1-c,-SW/2),(x1-c,SW/2),(x1,-SW/2+c),(x1,SW/2-c)) for k in(0,t)])
low={0,1,2,3}; feet=[];tops=[]
for i in range(-NS,NS+1):
    y=i*PT; f=xl(y)-.62-(0 if i else .5); dr=abs(i) in low
    if dr: topx=XR+.5+(f-XR)*.36; tz=25.6
    else: topx=XR+.52; tz=zt1-.6
    a,b_,c_=octs(f-2.7,f+.55,y,ZP+.72,.05,.36),octs(topx,topx+1.9,y,tz-4.2,.05,.36),octs(topx,topx+1.7,y,tz-.05,.05,.3); s=1 if y>=0 else -1; tp=((-nrm[0],-s*nrm[1],0),-(nrm[0]*(xl(y)-.62)+nrm[1]*abs(y)))
    if i: a=U(a,a.translate((0,0,3.4))).hull().trim_by_plane(*tp)                          # the foot is planed to bed on the rail
    q=U(M.batch_hull([a,b_]),M.batch_hull([b_,c_]))
    add('pilot slat','paint_black',q,**SC); feet.append((f,y,s,i)); tops.append((topx,y,tz,dr))
S.bolts('slat foot bolt',.625,[face(xl(y),y,ZP+1.75,(nrm[0],s*nrm[1],0),37*i) for f,y,s,i in feet if abs(y)>8.5 and i not in(-3,-5)],2.2)
S.bolts('slat head bolt',.625,[face(tx+1.75,y,zt1-1.8,(1,0,0),y*23) for tx,y,tz,dr in tops if not dr],2.3); S.bolts('slat head bolt',.625,[face(tx+1.8,y,24.3,(1,0,0),y*23) for tx,y,tz,dr in tops if dr],2.55)
Y0=9.7; add('pilot top rail, angle iron','paint_black',U(bx(XR,XR+.5,Y0,WD,zt0,zt1,.08),bx(XR,XR+3.6,Y0,WD,zt1-.5,zt1,.08)),I_,both=True,**SC)
ctr=[(tops[NS+i][0],tops[NS+i][1]) for i in(-3,-2,-1,0,1,2,3)]; add('pilot middle rail under the coupler','paint_black',sweep([(-1.9,-.31),(1.9,-.31),(1.9,.31),(-1.9,.31)] if False else [(-.31,-1.9),(.31,-1.9),(.31,1.9),(-.31,1.9)],[(x-.35,y,24.3) for x,y in [(ctr[0][0]-1.2,-11.05)]+ctr+[(ctr[-1][0]-1.2,11.05)]]))
hx_=ctr[0][0]-1.2; xm=hx_-.04; add('pilot middle rail hanger','paint_black',U(prY([(XR+.51,zt1-.6),(XR+3,zt1-.6),(XR+3,30.2),(xm+2.8,26.8),(xm+2.8,22.4),(xm,22.4),(xm,25.4),(XR+.51,28.7)],11.1,11.7,c=.06),bx(XR+.51,XR+1.1,9.75,11.3,28.7,zt1-.6,.06),bx(xm,xm+.6,9.96,11.3,22.4,26.2,.06)),I_,both=True); S.bolts('middle rail hanger bolt',.625,[face(XR+1.1,10.4,z,(1,0,0)) for z in(29.8,31.8)]+[face(xm+.6,10.53,z,(1,0,0)) for z in(23.2,25.3)],1.1,both=True)      # ears turned inward and bolted to both rails
# blocks between beam and top rail, braces behind
PBY=[s*y for s in(1,-1) for y in(13.95,26.35,35.65)]; add('pilot bracket block','cast',bx(XB1,XR,-2.1,2.1,zt0-.2,zt1-.6,.1),[P(0,y,0) for y in PBY]); S.bolts('pilot bracket bolt',.75,[face(XR+.5,y,z,(1,0,0)) for y in PBY for z in(30.2,32.1)],3.0)
for y in(10.85,23.25,38.75):
    f=xl(y)-6.2; z0=ZP+1.0; bp=[(254.5,y,ZB-.4),(254.5,y,ZB-3.3),(f-1.6,y,z0+1.6),(f+1.2,y,z0+.4)]; add('pilot back brace','forged',U(pipe(bp,1.15,2,10),bx(f-1.2,f+2.7,y-.8,y+.8,z0-.27,z0+.3,.08),cyl(1.5,2.2,'x').translate((f+.4,y,z0+.62))),I_,both=True); bh=pipe(bp,1.16,2,10); S.bolts('back brace foot bolt',.625,[face(f+1.95,y,z0+.3)],1.1,both=True)
    add('back brace beam lug','cast',U(bx(252.3,256.7,y-1.6,y+1.6,ZB-.55,ZB-.02,.08),cyl(1.9,1.5).translate((254.5,y,ZB-1.)))-bh,I_,both=True); S.studs('back brace lug',.5,[face(x,y+a,ZB-.55,(0,0,-1)) for x in(252.8,256.2) for a in(-1.1,1.1)],up=.8,both=True)
add('pilot back tie bar','paint_black',prZ([(HEEL+.2,-51),(HEEL+2.8,-51),(HEEL+2.8,51),(HEEL+.2,51)],ZP+.72,ZP+1.22,c=.06)); S.bolts('back tie bar bolt',.625,[face(HEEL+1.5,s*y,ZP+1.22) for s in(1,-1) for y in(49.8,47)],1.25)
for y in(17.05,32.55): add('pilot cross bar','paint_black',bx(HEEL+.4,xl(y)-3.4,y-.85,y+.85,ZP+1.23,ZP+1.7,.06),I_,both=True); S.bolts('cross stay bolt',.625,[face(x,y,ZP+1.7) for x in(HEEL+1.5,)],1.0,both=True); S.bolts('cross stay bolt',.625,[face(xl(y)-4.4,y,ZP+1.7)],1.75,both=True)
# ====================================================================== 6. DUMMY COUPLINGS that hold the hose ends (hoses: brakes; same path as in brakes.py hose())
def dummy(y,od,sy,yf):
    d=od/1.66; x=279+2*d; z0=27-2.*d; e=(x+6.5,y+sy,z0-13); p=path([(x,y,z0),(x,y,z0-4),(x+2.9,y,z0-9),(e[0]-1.9,e[1]-.38*sy,e[2]+1.1),e],3); v=np.array(e)-np.array(p[-2]); v/=np.linalg.norm(v); T0=face(*e,v); T=T0@P(.92*d,0,3.*d)
    F=P(xl(yf),yf,0,rz=-math.degrees(math.atan2(nrm[1],nrm[0]))); q=lambda s,M_: s.transform(M_[:3].tolist()); foot=q(bx(.01,.4,-1.15,1.15,ZP+.25,ZP+2.95,.08),F); neck=q(bx(.01,.55,-.55,.55,ZP+2.5,ZP+3.4,.1),F); back=q(cyl(1.3,.3,'x').translate((.65,0,0)),T); mid=q(ball(1.0,12).translate((1.3,0,.2)),T)
    add('dummy coupling','cast',U(foot,M.batch_hull([neck,mid]),M.batch_hull([mid,back]),q(cyl(3.5*d,.5,'x').translate((.26,0,0)),T),q(prX(outline([(-1.2*d,-2.0*d),(1.2*d,-2.0*d),(.8*d,-1.2*d),(-.8*d,-1.2*d)],.2),.02,.5),T))-q(cyl(2.8*d,2.7*d,c=0).translate((0,0,1.35*d)),T0)); S.bolts('dummy coupling bolt',.625,[F@P(.4,0,ZP+1.42)@face(0,0,0,(1,0,0))],2.6)
dummy(-14,1.66,1.5,-9.3); dummy(-17,1.05,-1.5,-15.5)
# ====================================================================== 7. SIDE STEPS
add('side step tread','cast',U(tread(10.,8.4,.55,.72).translate((260.1,55.75,ZS)),bx(255.3,264.9,59.35,59.85,ZS-.1,ZS+.75,.08),bx(255.3,264.9,51.32,51.8,ZS-3.2,ZS-.3,.08),[prX([(51.6,ZS-.5),(59.35,ZS-.5),(59.1,ZS-1.0),(51.6,ZS-3.2)],x-.3,x+.3) for x in(258.0,261.6)]),I_,both=True,**SC)
add('side step hanger','forged',U(prY(outline([(256.3,ZB-.02),(261.,ZB-.02),(261.,ZS-3.6),(256.3,ZS-3.6)],.3),50.6,51.3,c=.08),bx(256.3,261.,43.4,51.2,ZB-.72,ZB-.02,.08)),I_,both=True,**SC)
S.bolts('side step bolt',.75,[face(x,51.8,ZS-1.4,(0,1,0),x*19) for x in(256.9,260.3)]+[face(259.6,51.8,ZS-2.7,(0,1,0))],1.2,both=True); S.studs('step hanger',.875,[face(x,y,ZB-.72,(0,0,-1),x*7) for x in(257.4,259.9) for y in(45.,47.4)],up=1.3,both=True)
# ====================================================================== 8. STEP UP TO THE SMOKEBOX FRONT
add('front step tread','cast',U(tread(8.4,14.6,.6,.72).translate((236.2,19.5,ZFS)),[bx(232.6,240.,y-.3,y+.3,ZFS-1.6,ZFS-.4,.08) for y in(13.8,25.2)],[bx(x-.3,x+.3,13.6,25.4,ZFS-1.3,ZFS-.4,.08) for x in(233.4,239)]),I_,both=True,**SC)
a=235.9                                                       # one leg each side, as fig. 2 and the photograph above it show it
for y,s in((13.2,1),(25.8,-1)): add('front step leg','forged',sweep([(-.28,-.9),(.28,-.9),(.28,.9),(-.28,.9)],[(a-2.6,y,ZFS-.95),(a+1.0,y,ZFS-1.3),(a+13.0,y,ZD+1.6),(a+14.6,y,ZD+1.2)]),I_,both=True,**SC); y2=y+s*.52; add('front step foot plate','cast',U(bx(a+10.1,a+17.0,y-1.6,y+1.6,ZD,ZD+.25,.06),bx(a+12.2,a+15.2,y2-.22,y2+.22,ZD+.1,ZD+2.6,.08)),I_,both=True)
S.bolts('front step leg bolt',.625,[face(x,12.92,ZFS-1.0,(0,-1,0)) for x in(a-1.2,a+.6)]+[face(x,26.08,ZFS-1.0,(0,1,0)) for x in(a-1.2,a+.6)],.9,both=True); add('foot plate bolt','steel',head(.625)+shank(.625,1.7),[face(a+x,y+s*1.,ZD+.25,spin=40*x) for x in(10.95,16.3) for y,s in((13.2,-1),(25.8,1))],both=True); S.bolts('step leg foot bolt',.5,[face(a+14.,12.92,ZD+1.5,(0,-1,0)),face(a+14.,26.08,ZD+1.5,(0,1,0))],1.1,both=True)
add('front step tie rod','turned',cyl(.75,14.4,'y'),[P(a+6.6,19.5,ZFS-7.55)],both=True); add('tie rod nut','steel',nut(.75),[face(a+6.6,y,ZFS-7.55,(0,s,0)) for y,s in((12.9,-1),(26.1,1))],both=True)
# slanted strut from the end of the running board down to the deck: seen in the photograph of 1737, Engineering, 4 Aug 1916, p. 98, fig. 1 (fig. 2 leaves it out)
sq=[(-1.0,-.31),(1.0,-.31),(1.0,.31),(-1.0,.31)]; yS=38.2; ZB_=L.Z_BOARD_FRONT
add('board end strut','forged',U(sweep(sq,path([(220.4,yS,ZB_-2.2),(220.4,yS,ZB_-3.6),(228.6,yS,ZD+3.4),(228.6,yS,ZD+.2)],1.5)),M.batch_hull([bx(219.4,221.4,yS-.31,yS+.31,ZB_-3.4,ZB_-2.2,0),bx(219.1,221.7,yS+4.6,45.4,ZB_-.95,ZB_-.33,0)]),bx(227.2,232.5,yS-1.1,yS+1.1,ZD,ZD+.6,.08)),I_,both=True,**SC)
S.bolts('board end strut bolt',.625,[face(220.4,44.,ZB_),face(231.6,yS,ZD+.6)],1.5,both=True)
# ====================================================================== 9. SOCKETS
soc=U(bx(-2.3,2.3,-2.3,2.3,0,.5,.1),bx(-1.25,1.25,-1.25,1.25,.3,4.2,.12))-bx(-.7,.7,-.7,.7,1.2,6,0); add('lamp socket','cast',soc,[P(252.5,s*44.4,ZD) for s in(1,-1)]); add('lamp socket bolt','steel',head(.5)+shank(.5,1.9),[face(252.5+a,s*44.4+c,ZD+.5) for s in(1,-1) for a in(-1.8,1.8) for c in(-1.8,1.8)]); add('lamp socket set screw','steel',U(cyl(.4,1.3).translate((0,0,-.4)),box(.9,.18,.7,.05,(0,0,.5))),[face(252.5,s*(44.4+1.13),ZD+3.0,(0,s,0)) for s in(1,-1)])
add('flag socket','cast',U(tube(2.0,1.2,5.4).translate((0,1.45,.2)),bx(-2.4,2.4,.02,.5,-2.6,.1,.08),bx(-.3,.3,.3,1.2,-2.4,1.6,.06)),[P(244.,WD,ZD,rz=0),P(244.,-WD,ZD,rz=180)]); S.bolts('flag socket bolt',.5,[face(244.+a,s*(WD+.5),ZD-1.9,(0,s,0)) for s in(1,-1) for a in(-1.75,1.75)],1.25)
# ====================================================================== 10. TAIL ROD TUBE CLIPS
TX=(232.6,); TR=3.42; clp=U(prX([((TR+.45)*math.cos(a),(TR+.45)*math.sin(a)) for a in np.linspace(0,PI,17)]+[(TR*math.cos(a),TR*math.sin(a)) for a in np.linspace(PI,0,17)],-.9,.9),[bx(-.9,.9,*sorted((s*(TR+.02),s*(TR+1.7))),.03,.5,.06) for s in(1,-1)])
add('tail rod tube clip, lower half','forged',clp.rotate((180,0,0)),[P(x,L.Y_MAINROD,41) for x in TX],both=True); add('tail rod tube clip, upper half','forged',clp,[P(x,L.Y_MAINROD,41) for x in TX],both=True); S.bolts('tube clip bolt',.625,[face(x,L.Y_MAINROD+s*(TR+1.05),41.5) for x in TX for s in(1,-1)],1.0,both=True)
add('tube clip hanger','forged',U(prX([(-.9,TR+.2),(.9,TR+.2),(1.6,7.2),(-1.6,7.2)],-.3,.3),bx(-1.6,1.6,-2.6,2.6,ZD-42.02,ZD-41.52,.06)),[P(x,L.Y_MAINROD,41) for x in TX],both=True); add('tube clip hanger rivet','paint_black',rv(.625,1.0),[face(x+a,L.Y_MAINROD+c,ZD) for x in TX for a in(-1.05,1.05) for c in(-1.9,1.9)],both=True)
# ====================================================================== 11. RUNNING BOARDS
ZR,ZF=L.Z_BOARD_REAR,L.Z_BOARD_FRONT; X_S,X_FE=111.5,224.9; YI,YO,YFI=47.5,60.,42.
JF=[X_S,158.,X_FE]; XC=-224.73; PO=(-57.6,-24.2)              # XC: front sheet of the cab. PO: the air pump stands down through the left board and is lifted out by this opening, which goes right through the edge (agreed with brakes)
JR={-1:[(XC+1.02,-140.),(-140.,-56.),(-56.,28.),(28.,X_S)],1:[(XC+1.02,-140.),(-140.,PO[0]),(PO[1],28.),(28.,X_S)]}; SEAMS={-1:[-140.,-56.,28.],1:[-140.,28.]}; MY=np.diag([1.,-1.,1.,1.]); Sd=lambda q,s:q if s>0 else q.mirror((0,1,0))
NX0,NX1,NY=42.4,59.,50.2      # notch in the right board: the reach arm of the reverse shaft comes up through it (board below the arm's pin on the plate; size agreed with the motion builder). It lies under the reach rod's casing
NC=bx(NX0,NX1,-NY,-YI+2,ZR-3,ZR+3,0); from kit import load_all,RAW
BB=[T[:3,3] for q in load_all(['brakes'],RAW) if q['name'].endswith('board bolt') for T in q['T']]      # airman's bolts through the board: no button under their heads
nk=lambda s: (lambda x,y: not(s<0 and NX0-1.2<x<NX1+1.2 and y<NY+2.4) and all(p[1]*s<0 or math.hypot(p[0]-x,abs(p[1])-y)>1.05 for p in BB))
add('frame round the reach arm notch','paint_black',(bx(NX0-1.75,NX1+1.75,-NY-1.75,-YI-.12,ZR-.57,ZR-.32,.03)-bx(NX0-.02,NX1+.02,-NY-.02,-YI+2,ZR-1,ZR+1,0))+(bx(NX0-.27,NX1+.27,-NY-.27,-YI-.12,ZR-2.07,ZR-.32,.03)-bx(NX0-.02,NX1+.02,-NY-.02,-YI+2,ZR-3,ZR+1,0)),I_)
add('notch frame rivet','paint_black',rv(.5,.57,9),[face(x,-NY-.98,ZR) for x in np.linspace(NX0-.6,NX1+.6,6)]+[face(x,-YI-.95,ZR) for x in(NX0-1.02,NX1+1.02)])
for s in(1,-1):
    for a,b in JR[s]: add('running board plate, rear length','paint_black',Sd(U(bx(a+.03,b-.03,YI,YO-.02,ZR-.31,ZR,.03),buttons(a+2.6,b-2.6,YI+1.0,YO-2.0,nk(s),worn=lambda x,y:51.5<y<56.8).translate((0,0,ZR))),s)-(NC if s<0 and a<NX0<b else M()),I_,**SC)
hole=cyl(14.8,6,c=0,n=64).translate((184,L.Y_VALVE,ZF)); keepf=lambda x,y:math.hypot(x-116.4,y-47.)>2.9 and math.hypot(x-126,y-45.)>1.7 and math.hypot(x-184,y-L.Y_VALVE)>9.4 and math.hypot(max(0,x-220.),max(0,y-55.2))<2.5 and math.hypot(x-221.5,y-45)>3.6 and not(219.9<x<224.6 and 44.5<y<52.7)      # flat under the foot of the smokebox stay
hole=U(hole,*[cyl(.69,6,c=0,at=(222.2,y,ZF)) for y in(46.75,50.35)],cyl(2.7,6,c=0,at=(177.9,42.4,ZF)))      # its two 5/8 in bolts
PH=U(cyl(2.0,3,c=0).translate((116.4,47.,ZF)),cyl(1.1,3,c=0).translate((126,45.,ZF)))      # right side only: the pipe to the stack and the cylinder cock air pipe come up through the board
for a,b,r in((JF[0],JF[1],0),(JF[1],JF[2],4.)):
    fp=U(prZ(outline([(a+.03,YFI),(b-.03,YFI),(b-.03,YO-.02,r),(a+.03,YO-.02)],0,8),ZF-.31,ZF,c=.03)-hole,buttons(a+2.4,b-2.4,YFI+.8,YO-1.9,keepf,worn=lambda x,y:52<y<57).translate((0,0,ZF)))
    add('running board plate, front length','paint_black',fp,I_,**SC); add('running board plate, front length','paint_black',(fp-PH).mirror((0,1,0)),I_,**SC)
ang=[(0,0),(0,-1.75),(-.25,-1.75),(-.25,-.25),(-1.75,-.25),(-1.75,0)]      # 1 3/4 by 1 3/4 by 1/4, printed for the road's Atlantic (Locomotive Dictionary 1916, p. 500, fig. 1105): borrowed
for s in(1,-1):
    for a,b in JR[s]: add('running board edge angle','paint_black',Sd(prX([(YO+u,ZR-.32+v) for u,v in ang],a+.04,b-.04),s),I_,**SC)
eo=CS([outline([(X_S+.04,30),(X_FE,30),(X_FE,YO,4),(X_S+.04,YO)],0,8)]); er=lambda d1,x0,x1:(eo-eo.offset(-d1,m3.JoinType.Miter))^CS([[(x0,YFI),(x1,YFI),(x1,70),(x0,70)]])
for x0,x1 in((X_S+1.8,JF[1]-.04),(JF[1]+.04,300.)): add('running board edge angle, front','paint_black',U(M.extrude(er(.25,x0,x1),1.75).translate((0,0,ZF-2.07)),M.extrude(er(1.75,x0,x1),.25).translate((0,0,ZF-.57))),I_,both=True,**SC)
R5=rv(.5,.57,9); add('running board rivet','paint_black',R5,[MY@q@MY if s<0 else q for s in(1,-1) for a,b in JR[s] for q in arr((a+2.2,YO-1.0,ZR),(b-2.2,YO-1.0,ZR),3.0)]); add('running board rivet','paint_black',R5,[q for a,b in((X_S+3.2,JF[1]),(JF[1],X_FE-5)) for q in arr((a+2,YO-1.,ZF),(b-2,YO-1.,ZF),3.0) if abs(q[0,3]-184)>9]+arr((X_FE-1.,YFI+1.4,ZF),(X_FE-1.,YO-5,ZF),3.0),both=True)
add('running board butt strap','paint_black',bx(-1.75,1.75,YI+.2,YO-1.8,ZR-.58,ZR-.32,.03),[P(x,0 if s>0 else -(YI+YO-1.6)) for s in(1,-1) for x in SEAMS[s]]); add('running board butt strap, front','paint_black',bx(-1.75,1.75,YFI+.2,YO-1.8,ZF-.58,ZF-.32,.03),P(JF[1]),both=True)
add('butt strap rivet','paint_black',rv(.5,.58,9),[face(x+d,s*y,ZR) for s in(1,-1) for x in SEAMS[s] for d in(-.95,.95) for y in(48.7,51.6,54.5,57.2)]); add('butt strap rivet','paint_black',rv(.5,.58,9),[face(JF[1]+d,y,ZF) for d in(-.95,.95) for y in(43.4,46.2,49,51.8,54.6,57.2)],both=True)
# step down at x=112
add('running board riser plate','paint_black',bx(X_S-.35,X_S,46,YO-.02,ZF-.31,ZR-.33,.03),I_,both=True,**SC); add('riser angle iron, top','paint_black',U(bx(X_S-2.1,X_S-.36,47.6,57.9,ZR-.6,ZR-.33,.04),bx(X_S-.64,X_S-.36,47.6,57.9,ZR-2.1,ZR-.35,.04)),I_,both=True); add('riser angle iron, foot','paint_black',U(bx(X_S+.01,X_S+1.75,46.2,59.6,ZF,ZF+.28,.04),bx(X_S+.01,X_S+.29,46.2,59.6,ZF,ZF+1.75,.04)),I_,both=True)
add('riser rivet','paint_black',rv(.5,.63,9),[face(X_S+.02,y,ZR-1.3,(1,0,0)) for y in np.linspace(48.4,57,5)]+[face(X_S+.29,y,ZF+1.15,(1,0,0)) for y in np.linspace(47.2,58.6,5)]+[face(X_S+1.1,y,ZF+.28) for y in np.linspace(47.2,58.6,5)]+[face(X_S-1.3,y,ZR) for y in(54.2,57)],both=True); add('riser rivet','paint_black',rv(.5,.63,9),[face(X_S-1.3,y,ZR) for y in(48.6,51.4)])      # right side: the casing of the reversing gear stands there
# ---- brackets
def RC(x):
    "radius and axis height of the skin that a bracket stands on"
    if x>=162: return L.R_SMOKEBOX+.02,L.SBZ
    r=float(np.interp(x,[-82,-5,28,60,78,108,125,150,152],[46.4,46.4,45.4,43.97,43.19,42.7,42.55,42.5,42.5])); return r,74.6+r
def lobes(pts,r,t0,t1,rb=1.0,hb=.16):
    "three-cornered foot with round corners and a raised seat under each nut, standing on z=t0"
    c=lambda p,q,n=20:M.cylinder(1,q,q,n); d=M.batch_hull([M.cylinder(t1-t0-.12,r,r,20).translate((*p,t0)) for p in pts]+[M.cylinder(t1-t0,r-.12,r-.12,20).translate((*p,t0)) for p in pts]); return U(d,[M.cylinder(t1-t0+hb,rb,rb*.94,18).translate((*p,t0)) for p in pts])
def bracket(x,zb,zf):
    "forged bracket after Fig. 1107: foot on the boiler with three studs, neck, tee arm under the board"
    r,c=RC(x); a=math.asin((zf-c)/r); n=np.array((math.cos(a),math.sin(a))); t=np.array((-n[1],n[0])); p=n*r+np.array((0,c)); zt=zb-.33; ye=p[0]+(5.0 if zb>85 else 7.5); yi=min(ye+1.2,46.5)
    foot=lobes([(3.5,-1.95),(3.5,1.95),(-3.5,0)],1.4,.05,.79).transform([[0,1,0,0],[t[0],0,n[0],p[0]],[t[1],0,n[1],p[1]]])
    w_=lambda q,r=0:(float(q[0]),float(q[1]),r); out=outline([w_(p+n*.8+t*2.2),w_(p+n*.8-t*2.9),w_((ye-.6,zt-3.5),6.),w_((ye+3.2,zt-2.9),6.),w_((min(ye+9,52),zt-2.25),6.),w_((56.4,zt-1.6),3.),w_((58.2,zt-.9),.6),w_((58.2,zt)),w_((ye,zt),1.5)],0,8)
    web=prX([tuple(q) for q in out],-.42,.42).trim_by_plane((0,n[0],n[1]),float(n@p)+.02)
    fl=U(prX([(yi-1.5,zt-.62),(58.2,zt-.62),(58.2,zt),(yi-1.5,zt)],-2.,2.,c=.08),M.batch_hull([prX([(yi-1.6,zt-.62),(yi-.6,zt-.62),(yi-.6,zt),(yi-1.6,zt)],-2.,2.),prX([tuple(p+n*.4+t*2.4),tuple(p+n*.4+t*1.4),tuple(p+n*.95+t*1.4),tuple(p+n*.95+t*2.4)],-2.4,2.4)]))
    return U(foot,web,fl),[face(dx,*(p+t*u+n*.95),(0,n[0],n[1])) for dx,u in((-1.95,3.5),(1.95,3.5),(0,-3.5))],[face(dx,y,zb) for y in np.linspace(yi+2.2,57.0,3) for dx in(-1.35,1.35)]
# the hanger of the 1914 photograph at x -114, right side: edges spreading like a V under the board, a straight stem down to z 70, a level line ending in a square corner at its foot. Shape read from the photograph, use inferred:
# a flat bar with its palm bolted under the board, the main reservoir pipe held at its foot. The left side was not photographed; none is drawn there.
zp_,yp_=70.8,51.265
add('board hanger','paint_black',U(ext([(-115.3,69.4),(-112.7,69.4),(-112.7,79.),(-111.25,83.),(-110.9,ZR-.33),(-117.1,ZR-.33),(-116.75,83.),(-115.3,79.)],.5,'y').translate((0,-yp_-.25,0)),bx(-117.1,-110.9,-yp_-.5,-50.0,ZR-.83,ZR-.33,.04))-U(*[cyl(.42,4,'y',c=0).translate((-114.,-yp_,zp_+d)) for d in(-.95,.95)]),I_,tag='scaled')
S.bolts('board hanger bolt',.5,[face(x,-50.8,ZR) for x in(-116.4,-111.6)],.85)
add('board hanger U bolt','steel',pipe([(-114.,-52.4,zp_+.95),(-114.,-49.74,zp_+.95),(-114.,-49.74,zp_-.95),(-114.,-52.4,zp_-.95)],.375,.85,10)); add('board hanger U bolt nut','steel',nut(.375),[face(-114.,-yp_-.5,zp_+d,(0,-1,0)) for d in(-.95,.95)])
tr_=lambda x,l:[P(x)@q for q in l]; ST=[];AR=[]
mir=lambda l:[MY@q@MY for q in l]; STG=[]; SK={'steel':[],'paint_green':[]}
for x in(-88.,-15.,76.,106.): s,a,b=bracket(x,ZR,91.5); add('running board bracket, barrel','paint_green',s,P(x),both=True); STG+=tr_(x,a); AR+=tr_(x,b)
for x,q in((20.,0),(20.,1),(-67.,0),(-48.,1)):                                                                 # right x=20 is clear of the reach rod's bent end
    s,a,b=bracket(x,ZR,91.5); a,b=tr_(x,a),tr_(x,b); add('running board bracket, barrel','paint_green',s.mirror((0,1,0)) if q else s,P(x)); SK['paint_green']+=mir(a) if q else a; S.bolts('board bracket bolt',.5,mir(b) if q else b,.95)
for x in(129.4,139.): s,a,b=bracket(x,ZF,86. if x<160 else 91.); s=s-U([cyl(1.95,4,c=0).translate((0,0,2.02)).transform(np.asarray(T,float)[:3]) for T in a]); add('running board bracket, front','paint_green' if x<160 else 'forged',s,P(x),both=True); (STG if x<160 else ST).extend(tr_(x,a)); AR+=tr_(x,b)
SK['steel']+=ST+mir(ST); SK['paint_green']+=STG+mir(STG)
def shell(names=('second course sheet','third course sheet','throat sheet','front ring','left side sheet','right side sheet','smokebox shell plate')):
    "sheets of boiler and wrapper as built, one solid a piece, with its box"
    o=[]
    for p in kit_load(['boiler','firebox'],kit_raw):
        if p['name'] in names:
            for T in p['T'].astype(float): W=p['V'].astype(float)@T[:3,:3].T+T[:3,3]; o.append((M(m3.Mesh(vert_properties=W.astype(np.float32),tri_verts=p['F'].astype(np.uint32))),W.min(0),W.max(0)))
    return o
def reach(T,sh,x=0.,y=0.):
    "from the plane z=0 of T down to the first sheet, and that sheet's thickness"
    q=M.cube((.03,.03,7.),True).translate((x,y,-3.5)).transform(T[:3]); b=np.array(q.bounding_box()); r=[]
    for m,a,c in sh:
        if (a>b[3:]).any() or (c<b[:3]).any(): continue
        for d in (m^q).decompose(): v=(np.asarray(d.to_mesh().vert_properties)[:,:3]-T[:3,3])@T[:3,2]; r.append((-v.max(),-v.min()))
    return min(r) if r else None
from kit import load_all as kit_load, RAW as kit_raw
# the studs of the brackets are screwed through jacket and lagging into the sheet, .75 in deep or through a thin one;
_sh=shell()
for mat_,L_ in SK.items():
    by={}
    for T in L_:
        q=reach(T,_sh); assert q,('no sheet behind a bracket stud',T[:3,3]); by.setdefault(round(q[0]+min(.75,q[1]-q[0]-.02),1),[]).append(T)
    for d_,l in sorted(by.items()): add('board bracket stud',mat_,stud(.875,1.3,d_),l)
    if L_: add('board bracket nut',mat_,nut(.875),L_)
# along the wrapper: the photograph of 1914 shows no bracket on the right side, although the sheet is light enough there to show one, so none is drawn. What could be there unseen carries the inner edge: an angle
# on 5/8 in studs in the wrapper, between the stay bolts, distance rings between it and the jacket's foot angle; its leg ends .3 below the board's outer angle, which hides it. Assumed.
# Aft of x -207 the sheet leans too much for a stud square to the angle; from there the board spans 17 in to the cab's lap angle, on which it lies. The hot boiler carries it .87 in back (joints' figure, calculated).
# One man of 200 lb on the outer edge: 11.3 in out, 2,260 in lb over some 22 in of the .4 in leg = 3,900 lb per sq in; three studs share a pull of 5,400 lb, 9,000 lb per sq in each at the root of the thread. Two men side by side over the same three studs: 7,800 in the leg, 18,000 at the thread: enough for a moment's crowd, not for work
WX=((-215.0,-168.),(-165.,-142.),(-138.,-122.8),(-120.3,-113.)); WS=[-205.1,-201.1,-197.1,-189.1,-181.1,-173.1]+[-161.1,-153.1,-145.1,-137.1,-129.1,-116.]; WZ=87.2; YW=47.5; _sj=shell(('jacket foot angle',))
RR=[(lambda W:(float(W[:,0].min()),float(W[:,0].max())))(p['V']@T[:3,:3].T.astype(float)+T[:3,3]) for p in kit_load(['valvegear'],kit_raw) if p['name']=='reach rod rest' for T in p['T']]      # the rests of the reach rod stand on the right board: their feet and nuts keep clear of the angle
for s in(1,-1):
    hole=[bx(lo-.3,hi+.3,47.92,60,80,95,0) for lo,hi in RR] if s<0 else []
    for a,b in WX:
        q=prX([(YW,86.66),(YW+.4,86.66),(YW+.4,ZR-.73),(49.9,ZR-.73),(49.9,ZR-.33),(YW,ZR-.33)],a,b); add('board wall angle','paint_black',Sd(U(q)-U(hole) if hole else q,s),I_)
    for x in WS:
        T=face(x,s*(YW+.4),WZ,(0,s,0)); q=reach(T,_sh); assert q,('no sheet behind a wall angle stud',x,s); k=min(z[0] for a in np.linspace(0,2*PI,8,endpoint=False) if (z:=reach(T,_sj+_sh,.42*math.cos(a),.42*math.sin(a))))-.4
        add('wall angle stud','steel',stud(.625,.8,round(q[1]-.02,3)),T); add('wall angle stud nut','steel',nut(.625),T); add('wall angle distance ring','steel',tube(.95,.68,k).translate((0,0,-.405-k/2)),T)
    S.bolts('wall angle bolt',.5,[face(x,s*49.1,ZR) for x in [-211.5,-203.1,-194.,-184.1,-177.1,-158.5,-155.,-144.,-131.,-127.5,-118.] if s>0 or not any(lo-.6<x<hi+.6 for lo,hi in RR)],.75)

S.bolts('board bracket bolt',.5,AR,.95,both=True)
add('running board stool on the valve chest','cast',U(bx(-2.4,2.4,-2.6,2.6,0,ZF-77.82,.1)),[P(x,L.Y_VALVE,77.5) for x in(169.5,198.5)],both=True); S.bolts('stool foot tap bolt',.625,[face(x+a,50.5+c,ZF,spin=x*a) for x in(169.5,198.5) for a in(-1.6,1.6) for c in(-1.8,1.8)],1.7,nuts=False,both=True)      # a block: between chest and board there is 1.2 in only; four bolts through board and block, tapped into the chest
# ====================================================================== 12. BOARD FITTINGS
# the box against the cab's front sheet, right side: covers the front end of the screw reverse gear, which stands out through the sheet to x -215 (fig. 2: x -224.75 to -212.4, top z 114.5, scaled; drawn .6 higher to clear the nuts of the top slide); open toward the jacket, whose edge it follows, and in front where the reach rod leaves it (window |y| 46.2 to 51.6, z 92 to 102, motion's rod). It is riveted to the cab by a flange and stands .3 above the board, which slides back under it as the boiler grows warm
BX0,BX1,BY0,BZ=XC-.045,-212.4,-53.4,115.1
from kit import load_all,RAW
_j=[M(m3.Mesh(vert_properties=(q['V']@T[:3,:3].T+T[:3,3]).astype(np.float32),tri_verts=q['F'].astype(np.uint32))).trim_by_plane((1,0,0),BX0-1).trim_by_plane((-1,0,0),-BX1-1) for q in load_all(['boiler'],RAW) if q['name'].startswith(('jacket sheet, firebox side, right','jacket sheet, firebox roof','jacket band, firebox')) for T in q['T'].astype(float)]
_j=[tuple(p) for q in _j if not q.is_empty() for p in np.asarray(q.to_mesh().vert_properties)[:,:3]]; _j=np.array([p for p in _j if p[1]<-30]); _zz=np.arange(84.,122.,2.); _yy=[max([-p[1] for p in _j if abs(p[2]-z)<4]+[40.])+.3 for z in _zz]      # outside of the jacket beside the box, .3 clear
JK=prX([(-y,z) for y,z in zip(_yy,_zz)]+[(-10,122),(-10,84)],BX0-2,BX1+2)
add('box over the front end of the reverse gear','paint_black',U(bx(BX0,BX1,BY0,-41.,ZR+.32,BZ,.15),bx(BX0,BX0+.15,BY0-1.2,-41,ZR+.32,BZ+1.,.03))-U(bx(BX0-1,BX1-.25,BY0+.25,-30,ZR-1,BZ-.25,0),bx(BX1-1,BX1+1,-51.6,-46.2,92.,102.,0),JK),**SC)
# toolbox on the left board
tx0,tx1,ty0,ty1,tz=-184.,-150.,49.2,58.6,ZR; add('toolbox','paint_black',bx(tx0,tx1,ty0,ty1,tz+.5,tz+10.4,.12)-bx(tx0+.2,tx1-.2,ty0+.2,ty1-.2,tz+.8,tz+12,0)); add('toolbox lid','paint_black',U(prX([(ty0-.2,tz+12.4),(ty1+.5,tz+10.6),(ty1+.5,tz+9.9),(ty1+.3,tz+9.9),(ty1+.3,tz+10.42),(ty0-.2,tz+12.2)],tx0-.4,tx1+.4),[prX([(ty0,tz+10.44),(ty1,tz+10.44),(ty1,tz+10.6),(ty0,tz+12.24)],*x) for x in((tx0,tx0+.2),(tx1-.2,tx1))])); add('toolbox back plate','paint_black',bx(tx0+.22,tx1-.22,ty0,ty0+.2,tz+10.42,tz+12.1,.03)); add('toolbox skid','wood',bx(-1.,1.,ty0,ty1,tz,tz+.5,.05),[P(x) for x in(tx0+3,-167,tx1-3)])
add('toolbox strap iron','paint_black',U(bx(-.75,.75,ty1+.01,ty1+.16,tz+.6,tz+9.6,.03)),[P(x) for x in(tx0+4.6,tx1-4.6)]); add('toolbox rivet','paint_black',rv(.375,.4,8),[face(x,ty1,z,(0,1,0)) for x in(tx0+.8,tx1-.8) for z in np.arange(tz+1.4,tz+9.6,1.6)]+[face(x,ty1,tz+1.1,(0,1,0)) for x in np.arange(tx0+2.6,tx1-2,2.2)]+[face(x+a,ty1+.16,z,(0,1,0)) for x in(tx0+4.6,tx1-4.6) for a in(-.4,.4) for z in(tz+2.6,tz+5,tz+7.4)])
add('toolbox hasp','forged',U(prY([(-.8,0),(.8,0),(.55,-3.2),(-.55,-3.2)],-.09,.09)-bx(-.2,.2,-1,1,-2.6,-1.5,0),cyl(.36,1.7,'x').translate((0,0,.1))),P(-167,ty1+.65,tz+10.1)); add('toolbox staple','forged',pipe([(0,-.6,-.35),(0,.78,-.35),(0,.78,.35),(0,-.6,.35)],.2,.25,8),P(-167,ty1+.62,tz+8.05))
add('padlock body','brass',U(prY(outline([(-.85,-1.9),(.85,-1.9),(1.0,-.2),(-1.0,-.2)],.45),-.36,.36,c=.08),cyl(.5,.12,'y').translate((0,.38,-1.0))),P(-167,ty1+1.0,tz+7.2)); add('padlock shackle','steel',pipe([(-.55,0,-.4),(-.55,0,.8),(.55,0,.8),(.55,0,-.4)],.24,.5,8),P(-167,ty1+1.0,tz+7.25)); add('padlock key cover','brass',prY(bar((0,0),(0,-.7),.18,.28),.0,.09),P(-167,ty1+1.45,tz+6.5))
add('toolbox lid hinge','forged',U(cyl(.42,2.6,'x'),bx(-1.2,1.2,-.1,.0,-2.2,0,.03),bx(-1.2,1.2,0,2.0,.1,.24,.03)),[P(x,ty0-.22,tz+12.4) for x in(tx0+5,tx1-5)]); add('toolbox end handle','forged',pipe([(0,-2,0),(1.1,-2,0),(1.1,2,0),(0,2,0)],.42,.6,8),[P(tx1,(ty0+ty1)/2,tz+7),P(tx0,(ty0+ty1)/2,tz+7,rz=180)]); S.bolts('toolbox bolt',.5,[face(x,y,tz+.8) for x in(tx0+3,-167,tx1-3) for y in(51,57)],1.2)
give(S,[('padlock body','padlock shackle',.01),('toolbox lid','toolbox lid hinge'),
 ('front step foot plate','front step leg'),('front step leg','front step tie rod'),('pilot slat','pilot middle rail*'),('pilot slat','pilot back tie bar'),('pilot slat','pilot bottom rail'),('pilot slat','pilot nose shoe'),('pilot slat','pilot top rail*'),
 ('pilot middle rail under the coupler','pilot middle rail hanger'),('pilot back brace','pilot bottom rail'),('back brace beam lug','pilot back brace'),
 ('bumper beam','push pole pocket'),('coupler yoke','rear follower'),('deck bracket from the frame','deck edge angle iron'),
 ('running board edge angle','running board riser plate'),('tube clip hanger','tail rod tube clip, upper half'),('front step tread','front step leg'),
 ('draft gear hatch lid','hatch *'),('hatch lift staple','hatch lift ring'),('uncoupling lever lifting arm','uncoupling lever'),('uncoupling lever collar','uncoupling lever'),('uncoupling lever','lifting arm taper pin'),('uncoupling lever lifting arm','lifting arm taper pin'),('uncoupling lever lifting arm','lift chain link',.02),('toolbox hasp','padlock body',.01),('toolbox lid','toolbox hasp'),
 ('running board plate, rear length','toolbox skid')])
from letin import relieve; relieve(S,['running board bracket, barrel'],['boiler/jacket sheet, barrel*','boiler/belly jacket sheet*','boiler/jacket band*','boiler/band clamp lug'],(0,0,1))
from letin import relieve; relieve(S,['box over the front end of the reverse gear'],['cab/boiler opening rivet'],(-1,0,0))
from letin import spot; spot(S)
if __name__=='__main__':
    S.save(); import sys; sys.path.insert(0,'order'); import listcheck; listcheck.check('frontend')
