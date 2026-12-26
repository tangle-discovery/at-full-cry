"""frame: the two bar frames, their splice, binders, cross-ties, fulcrum casting, waist sheets, expansion bearers, deck casting, cab brackets and the spring rigging of K4s No. 1737.
    . ~/shop/env.sh; python frame.py          builds out/frame.npz
                     python frame.py drill    measures the neighbours' bolts first (frame_holes.json) and drills their holes, then builds
SOURCES (inches). The drawings were looked at and measured, never copied into the repository.
  F  Engineering (London), 1 Sept 1916, plate XXII figs 96 to 98: the frame of class K4s, dimensioned. Its line of heights is the driving axle, z 40; ahead of the guide yoke the cylinder line, z 41
  A  the same, 4 Aug 1916, p. 98 fig. 2: elevation of No. 1737 (positions printed, heights of springs and hangers scaled, +-.5)
  G  1 Sept 1916, plate XXII figs 105 to 110: guide yoke of the K4s and the waist sheet beside it
  B  18 Aug 1916, plate XIV fig. 10: boiler of the K4s with the places of the waist sheets
  T  25 June 1915, p. 701 and plate XLIV figs 49 to 111: trailing truck and driver hangers of the E6s, "the same type of truck is used on this company's engines of the 4-6-2 and 2-8-2 types"
  L  30 July 1915, p. 108 and plate VIII figs 1 to 57: leading truck and its equaliser, E6s; the text of 1916 (p. 296) refers to it for the K4s
  LD Locomotive Dictionary 1916: deck casting fig. 530, springs figs 933, 935, 1022
PRINTED (F unless said): lengths, bar thicknesses and heights of the bars, section 1; the splice; ends and bolts of the binders; hangers 24 from every driver (A, T); equaliser beam 6 ft 5 long with its fulcrum 2 ft 6 1/8 behind the truck centre (L); hinge pin 3 3/4 dia, 21 1/2 long, opening 9 1/2 (T); links 4 wide with slots 1 by 3 1/2, pins 2 dia (T).
SCALED: place of the rear bar across (|y| 17.5 to 20.5) and of the front bar; heights of the bolt holes; lower rail z 29 to 33.75 beside its printed depth of 4 3/4; heights of the springs.
CROSS-TIE at x 41.5 (driver 1 to 2): Engineering, 29 Sept 1916, plate XXVI figs 168 to 170: deck 28 1/4 long with six openings (the half drawn shows four, two of them on the centre line), two rows of bolts in each lip, X-shaped wall; heights and openings scaled there. The one at x -41.5 is taken to be the same casting: assumed.
ASSUMED: thickness of leaves; cab brackets; expansion bearers; deck casting after LD.
JOINTS  (right side; the left is its mirror)
  driving box     jaws: L.JAW_TOP and L.JAW_BOT, open down to z 28.625; the taper is on the BACK side; binder with a pit down to z 26.6 for |x| under 5; wedge bolt hole at axle x -9.5; spring saddle feet on the box top z=49.5, |y| 14.7 to 15.85 and 24.65 to 25.6
  oil box         outer face y=-24, x axle+10.6 to +17.4, z 54.2 to 58.4
  cylinders       seat x 161 to 208, top z 47, bottom 35, |y| 18 to 24; twelve bolts at x 184 -+3.25, 9.5, 15.75, z 37 and 44.75 (F)
  guide yoke      on the outer face y=-24, x 114.6 to 136.4, frame top z 51; waist sheet x 123 to 123.5, |y| 12.25 to 32.75, bolted to the yoke's back
  reverse shaft   top rail z 59.25, 6 wide, whole between x 26.5 and 56
  boiler          waist sheets 1/2 thick behind the webs of the boiler's tees (boiler.WC), bolted through boiler.wbolts. Mud ring shoe top z=56.98, x -131.8 to -125.6. Back: sheet at x -260.9 to -260.3
  brakes          outer face between the drivers free but for the hanger links at axle -+24 (|y| 24.15 to 25.15); tapered pin hole at (-128, 36.9) for the hanger behind driver 3 (F); brake shaft brackets on the holes x 110.8, 113.9, 117 at z 30.5 and 109.5, 113.9, 117 at z 36 (1.02 dia); brake pipe through the waist sheets at y -14.6, z 60.85; pipes down through the rear cross-tie at (-31.9, 16.2), (-31.9, 12.9) and (-49, -14); lane for pipes past the trailing truck |y| 12.8 to 15.2, z 34 to 39, x -101 to -260, through windows in the hinge casting; lower rail z 29 to 33.75
  trailing truck  hinge pin (-107,0), eye z 28.1 to 31.1; gibs at x -107, z 18, |y| 21.45; bearing bracket on the splice: columns x -166 -+2.25, 6.75, 11.25, rows z 34.75, 38.25, 41.75, outer face |y| 24.5
  engine truck    long beam on the centre line, x 105 to 186, its front end z 35.5 on the seat of the truck centre at x 184
  drawbar         pin 2.75 dia at L.DRAWBAR_PIN, slot z 30 to 36, open to the rear; safety bar pins 2 dia at |y| 12.5, all three 7.95 in ahead of the frame's end (Locomotive Dictionary 1916, p. 680 fig. 1852); the sprung buffer on the rear wall is airman's
  cab             bracket at x -246: seat z=66, |y| 50.6 to 57.7, bolts at z 67.4. Rear: hollow arms of the deck casting, top z 59.0, outer face |y| 51.75, x -294.25 to -284.3, walls .8
  front           bars end at x 257.5: |y| 19.5 to 21.75 from x 213, 19 to 22.9 over the last 18 in, z 35.75 to 47.75; nine bolts of the front end's in each
"""
from kit import *
from kit import _hex
import sys
import layout as L
S=Sub('frame'); Y=21.; AX=(83.,0.,-83.); ZT,ZU=L.Z_FRAME_TOP,L.Z_FRAME_TOPRAIL_UNDER; ZL0,ZL1=L.Z_FRAME_LOWRAIL
def measure_holes():
    "every bolt of the neighbours that stands where my castings are, from their files in raw/, into frame_holes.json"
    import re; o=[]; left=[]
    for p in load_all([q for q in L.SUBS if q not in('frame','tender','cab','backhead') and os.path.exists(f'{RAW}/{q}.npz')],RAW):
        if not re.search(r'(bolt|screw|stud|staple|plug)$|bolt,',p['name']): continue
        V=p['V']; z=V[:,2]; r=np.hypot(V[:,0],V[:,1]); low=z<min(-.3,.35*z.min())
        if z.min()>-.8 or not low.any() or r[low].max()>1.1: continue
        for T in p['T']:
            c=T[:3,3].astype(float); n=T[:3,2].astype(float); e=c+n*z.min(); a,b=np.minimum(c,e),np.maximum(c,e)
            if b[1]>.6 and c[1]>=.6 and b[0]>-303 and a[0]<259 and a[1]<26 and 12<b[2] and a[2]<72: left.append([round(float(v),3) for v in (*c,*n,r[low].max(),-z.min()+.05)])
            if c[1]<.6 and b[0]>-303 and a[0]<259 and b[1]>-26 and 12<b[2] and a[2]<72: o.append([round(float(v),3) for v in (*c,*n,r[low].max(),-z.min()+.05)])
    tw=lambda h: any(abs(h[0]-q[0])<.06 and abs(h[1]+q[1])<.06 and abs(h[2]-q[2])<.06 for q in o); left=[h for h in left if not tw(h)]; print(len(left),'of them on the left side only'); o+=left          # y over .6: a hole on the left side alone
    json.dump(o,open(HERE+'/frame_holes.json','w')); print(len(o),'bolts of the neighbours measured')
if 'drill' in sys.argv: measure_holes()
HOLES=json.load(open(HERE+'/frame_holes.json')) if os.path.exists(HERE+'/frame_holes.json') else []   # [x,y,z, nx,ny,nz, radius, length]: every bolt of a neighbour that goes into these castings, on the right side and centre; written by  python frame.py drill,  which then builds
def drills(q,mirror=False,left=False):
    "holes of the right side and the middle; mirror: of both sides, for a casting across the engine; left: only those that the left side has alone, for a left-hand casting already drilled like its twin"
    b=q.bounding_box(); o=[]
    for h in HOLES:
        lone=h[1]>.6
        if left and not lone: continue
        for sg in((1,) if lone and (mirror or left) else () if lone else (1,-1) if mirror else (1,)):
            p=np.array((h[0],sg*h[1],h[2])); n=np.array((h[3],sg*h[4],h[5])); e=p-n*h[7]
            if any(min(p[i],e[i])-1.2>b[i+3] or max(p[i],e[i])+1.2<b[i] for i in range(3)): continue
            o.append(cyl(2*h[6]+.04,h[7]+.1,c=0,n=16,at=(0,0,-h[7]/2)).transform(face(*p,n)[:3]))
    return q-M.batch_boolean(o,m3.OpType.Add) if o else q
CASTINGS=('main frame','front frame extension','rear frame','machined pad','cross-tie','hinge casting','deck casting','brace','plate','cab bracket','pedestal binder','waist sheet','equaliser fulcrum')
def add(name,mat,solid,at=None,both=False,**k):
    "S.add, with the neighbours' bolt holes drilled first in castings that stand where they were made"
    if any(name.endswith(c) for c in CASTINGS):
        for t in([np.eye(4)] if at is None else at if isinstance(at,list) else [at]):
            q=drills(solid.transform(t[:3]),not both); l=drills(q.mirror((0,1,0)),left=True) if both else None
            if both and l.volume()<q.volume()-1e-3: S.add(name,mat,q,**k); S.add(name,mat,l,**k)          # the left one has a hole more than its twin
            else: S.add(name,mat,q,both=both,**k)
        return
    S.add(name,mat,solid,at,both=both,**k)
# ------------------------------------------------------------------ tools of this file
def bev(poly,h,c=.3,axis='z',holes=()):
    "a plate cut to an outline, all edges truly bevelled by c. poly and holes: point lists"
    A=np.array(poly,float); A=A[np.linalg.norm(np.roll(A,-1,0)-A,axis=1)>1e-4]; ar=np.sum(A[:,0]*np.roll(A[:,1],-1)-np.roll(A[:,0],-1)*A[:,1]); R=[A if ar>0 else A[::-1]]
    for q in holes:
        if len(q)==3 and not hasattr(q[0],'__len__'): k=seg(q[2]); t=np.linspace(0,2*PI,k,endpoint=False); q=[(q[0]+q[2]/2*math.cos(a),q[1]+q[2]/2*math.sin(a)) for a in t]
        q=np.array(q,float); ar=np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]); R.append(q if ar<0 else q[::-1])
    def inset(p,c):
        e=np.roll(p,-1,0)-p; e/=np.linalg.norm(e,axis=1)[:,None]; n=np.c_[-e[:,1],e[:,0]]; m=np.roll(n,1,0); return p+c*(n+m)/np.maximum(.3,1+np.sum(n*m,1))[:,None]
    I=[inset(p,c) for p in R]; N=sum(map(len,R)); a=np.vstack(R); b=np.vstack(I); H=h/2; V=np.vstack([np.c_[b,np.full(N,-H)],np.c_[a,np.full(N,-H+c)],np.c_[a,np.full(N,H-c)],np.c_[b,np.full(N,H)]]); T=np.array(m3.triangulate([p.tolist() for p in I])); F=[T[:,::-1],T+3*N]; o=0
    for p in R:
        k=len(p); i=np.arange(k)+o; j=(np.arange(k)+1)%k+o
        for l in range(3): F+=[np.c_[i+l*N,j+l*N,j+(l+1)*N],np.c_[i+l*N,j+(l+1)*N,i+(l+1)*N]]
        o+=k
    s=M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=np.vstack(F).astype(np.uint32))); want=sum(.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]) for p in R)*h; print('   bev area',round(s.volume()/want,3)) if not s.is_empty() and not .8<s.volume()/want<1.01 else None
    if s.is_empty(): print('   bev fell back',s.status()); return ext(poly,h,axis,c=0)
    return s if axis=='z' else s.transform([[1,0,0,0],[0,0,-1,0],[0,1,0,0]]) if axis=='y' else s.transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])
def U(*s): return M.batch_boolean([q for q in s],m3.OpType.Add)
def rect(x0,x1,z0,z1,r=0,n=5): return outline([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],r,n)
def bx(x0,x1,y0,y1,z0,z1,c=.06): return box(x1-x0,y1-y0,z1-z0,c,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
def cy(d,p,q,c=.05): "a round bar from p to q"; p,q=np.array(p,float),np.array(q,float); l=np.linalg.norm(q-p); return cyl(d,l,c=c).transform(face(*((p+q)/2),(q-p))[:3])
OUT_=(0,-1,0); IN_=(0,1,0)          # normals on the right-hand frame: outward and inward

# ================================================================== 1. the bars (F)
JT,(JF,JB)=L.JAW_TOP,L.JAW_BOT; ZJ0=28.625; ZTOE=26.4; ENDS={83.:(-25.25,24.,4.5),0.:(-25.,24.,4.5),-83.:(-20.5,20.5,4.)}          # printed: ends of the binders from the axle, width of the pedestal toes
RJ=1.5          # top corners of the jaws: no figure is printed; scaled from fig. 97 at the three jaws, 1.2 to 2.0 in
def jaw(a):
    r,f,w=ENDS[a]; q=(JB-JT)/(ZU-ZJ0); xt=-JB-q*(ZJ0-ZTOE)
    return [(a+r-.25,ZJ0),(a-JB-w,ZJ0),(a-JB-w+.25,ZTOE,.2),(a+xt,ZTOE,.2),(a-JT,ZU,RJ),(a+JT,ZU,RJ),(a+JF,ZTOE,.2),(a+JF+w-.25,ZTOE,.2),(a+JF+w,ZJ0),(a+f+.25,ZJ0)]
arc=lambda cx,cz,r,a0,a1,n=8: [(cx+r*math.cos(t),cz+r*math.sin(t)) for t in np.radians(np.linspace(a0,a1,n))]
X_SPL=(-179.25,-152.75); ZSP=(29.375,44.5)
def main_bar():
    lo=[(X_SPL[0],ZSP[0]),(-104.6,ZSP[0])]+jaw(-83.)+[(-61.2,ZL0),(-26.4,ZL0)]+jaw(0.)+[(25.5,ZL0),(56.4,ZL0)]+jaw(83.)+[(107.4,28.)]
    lo+=[(108.6,28.),(108.8,25.8,.2),(111.4,25.8,.2),(111.6,28.)]+arc(125.5,28.,7.,180,90)+[(211.,35.),(212.5,35.75),(257.5,35.75,.3)]
    up=[(257.5,47.75,.3),(219.,47.75,8),(211.6,50.4,.6),(208.,50.4,.3),(208.,47.),(161.,47.),(161.,50.25),(137.3,50.25,.4),(136.5,51.),(109.5,51.,1.5),(97.,ZT,2),(-98.,ZT,.6),(-98.9,55.6,3),(-102.,53.6,3),(-124.4,48.7),(-124.4,49.),(-135.5,49.,.3),(-135.9,46.6,1.5),(-139.5,ZSP[1],2.5),(X_SPL[0],ZSP[1])]
    wf=lambda x0,x1,x2,x3,c,pad: outline([(x0,ZL1,3.5),(c-3.75,ZL1),(c-3.7,ZL1+.5),(c+3.7,ZL1+.5),(c+3.75,ZL1),(x1,ZL1,3.5),(x2,53.125,3.5)]+([(c+7,53.125),(c+7,52.375),(c-7,52.375),(c-7,53.125)] if pad else [])+[(x3,53.125,3.5)])
    w=[wf(-68.25,-15.9,-14.3,-68.25,-41.5,1),wf(14.25,67.1,68.7,14.25,41.5,0),outline([(-107.25,37),(-98.25,37),(-98.25,43),(-107.25,43)],2.9),outline([(97.25,33.2,1.5),(107.25,33.2,1.5),(107.25,41.5,2),(101.5,45.3,3),(97.25,45.3,3)])]
    s=bev(outline(lo+up,0,14),9.6,.25,'y',w).translate((0,-20.2,0))
    # plan, from the printed thicknesses: splice half 3 1/2, bar 2 3/4 + 1 1/2 about the line |y| 21, bar 6, front bar 2 1/4 and the thicker end of 18 in
    I=[(X_SPL[0],21.02),(X_SPL[1]+.03,21.02),(X_SPL[1]+.04,19.5),(-103.9,19.5,.8),(-102.8,18.),(211.,18.,.8),(213.5,19.5,1.5),(239.3,19.5),(239.8,19.),(257.5,19.,.2)]; O=[(257.5,22.9,.2),(239.8,22.9),(238.9,21.75,.8),(213.8,21.75,2),(211.,24.,.5),(-103.5,24.,.4),(-103.9,23.75),(-149.4,23.75,1.5),(-151.,24.5,.4),(X_SPL[0],24.5)]
    s=s^ext(outline([(x,-y,*r) for x,y,*r in I+O][::-1]),60,'z').translate((0,0,45))
    # raised to the full 6 in: the pad behind driver 3 with the boss of the tapered pin under it, and the two pairs of facings for the hinge casting
    s=U(s,ext(outline([(-135.45,40.1),(-130.4,40.1,1),(-130.4,36.9,2.4),(-128,34.2,2.4),(-125.4,36.9,2.4),(-124.45,40.1),(-124.45,48.95),(-135.45,48.95)],.3),6,'y').translate((0,-Y,0)),*[ext(outline([(-113.75,z0),(-110.25,z0),(-110.25,z1),(-113.75,z1)],1.7),4.85,'y').translate((0,-21.625,0)) for z0,z1 in((40.9,47.9),(30.1,36.3))])
    # 8 in over the driving boxes, the 5 in side of the line inward; only as deep as the top rail (section B-B, fig. 102)
    for a,x0,x1,r0,r1 in((-83.,-12.5,14.75,2.,2.),(0.,-14.75,14.75,2.,2.),(83.,-14.75,14.,2.,6.25)): s=s+bev([(a+x0-r0,-18.3),(a+x0,-16.),(a+x1,-16.),(a+x1+r1,-18.3)],ZT-ZU,.25,'z').translate((0,0,(ZT+ZU)/2))
    s=s-U(cyl(1.625,20,'y',c=0,at=(-139.9,-21.6,40.5)),cyl(1.625,20,'y',c=0,at=(-145.3,-21.6,34.75)))          # two round holes of fig. 97, 4 and 5 3/4 in between top, first and second (printed); their places along the bar and their size scaled, their use not said
    return s-cyl(44,1.05,'y',c=0,n=120,at=(228.375,-21.3,18.2))          # hollow for the truck wheel, 22 in radius
main=main_bar()
RB=(-294.25,-276.5,-273.25)
rear=bev(outline([(RB[0],29.,.3),(RB[1],29.,.5),(RB[1]+.2,35.,2),(-207.,35.,4),(-184.,ZSP[0],4),(X_SPL[1],ZSP[0]),(X_SPL[1],ZSP[1]),(-183.,ZSP[1],3),(-204.5,50.,4),(RB[0],50.,.3)],0),6,.2,'y').translate((0,-20.2,0))
rear=rear^ext(outline([(x,-y,*r) for x,y,*r in [(RB[0],19.5),(RB[1],19.5),(RB[1]+.02,17.5),(X_SPL[1],17.5,1.),(X_SPL[1],20.98),(-181.25,20.98,.4),(-183.,20.5,1),(RB[2],20.5,1.5),(RB[1]+1,22.25,.8),(RB[0],22.25)]][::-1]),60,'z').translate((0,0,40))
# ================================================================== 2. binders with their bolts (F)
D=1.25; BB={83.:((-23.5,-20.5,-17.5),(16.5,19.5,22.5)),0.:((-23.5,-20.5,-17.5),(16.5,19.5,22.5)),-83.:((-19.,-16.),(16.,19.))}
hub=[]; ZHB=ZL1-.06; ZNB=25.2
for a in AX:
    r,f,w=ENDS[a]; o=outline([(r,25.1,.4),(-16.2,22.6,1),(16.2,22.6,1),(f,25.1,.4),(f,28.6),(JF+w+.08,28.6),(JF+w-.17,26.3),(JF-.05,26.3),(JF-.05,28.6),(6.,28.6),(4.9,26.6,1.2),(-4.9,26.6,1.2),(-6.,28.6),(-JB+.05,28.6),(-JB-.15,26.3),(-JB-w+.17,26.3),(-JB-w-.08,28.6),(r,28.6)]); bs=[(x,-Y+(1.2 if a==-83. and x==-19. else -1.2 if a==-83. and x==-16. else 0)) for g in BB[a] for x in g]
    q=bev(o,6.,.15,'y').translate((0,-Y,0))-U(*[cyl(1.3,9,c=0,at=(x,y,26)) for x,y in bs],*[cyl(2.8,4,c=0,at=(x,y,ZNB-2)) for x,y in bs])-cyl(.94,20,c=0,at=(-9.5,-Y,26)); add('pedestal binder','forged',q,P(a),both=True)
    st=[(a+x,y) for x,y in bs if a==-83. and x<0]; bo=[(a+x,y) for x,y in bs if not(a==-83. and x<0)]
    hub+=[cyl(1.3,9,c=0,at=(x,y,30.5)) for x,y in bo]+[cyl(2.7,3.,c=0,at=(x,y,ZHB+1.5)) for x,y in bo]+[cyl(1.27,8.4,c=0,at=(x,y,29.6)) for x,y in st]
    at=[P(x,y,ZHB) for x,y in bo]; add('binder bolt','turned',head(D)+shank(D,ZHB-ZNB+2.1),at,both=True)
    if st: add('binder stud','turned',cyl(D,33.7-23.1).translate((0,0,(33.7+23.1)/2)),[P(x,y) for x,y in st],both=True)
    dn=[P(x,y,ZNB,180,0,17*i) for i,(x,y) in enumerate(bo+st)]; add('binder nut','steel',nut(D),dn,both=True); add('binder lock nut','steel',_hex(AF(D),.66)-cyl(D,3,c=0),[t@P(0,0,D+.03,rz=17) for t in dn],both=True)          # nut and lock nut: ours, no page read says how these nuts were held. The hollows of the binder are 2.8 in wide so that a socket of 2.7 goes in: assumed, not yet tried on the finished solids
# ================================================================== 3. splice behind driver 3 (F): 24 bolts of 1 1/4; the upper 18 also hold the truck's bearing bracket and are brought by the trucks
XR=[-166+4.5*(i-2.5) for i in range(6)]; ZLOW=31.25; ZR=(34.75,38.25,41.75)
rcut=U(*[cyl(1.27,12,'y',c=0,at=(x,-Y,z)) for x in XR for z in ZR+(ZLOW,)],*[cyl(2.6,2.,'y',c=0,at=(x,-24.5,ZLOW)) for x in XR])
add('splice bolt, head sunk','turned',head(1.25)+shank(1.25,8.6),[face(x,-23.48,ZLOW,OUT_,13*i) for i,x in enumerate(XR)],both=True); add('splice nut','steel',nut(1.25),[face(x,-17.5,ZLOW,IN_,17*i) for i,x in enumerate(XR)],both=True); add('splice cotter','steel',cotter(.18,2.1),[face(x,-17.5+1.62,ZLOW,IN_,150) for i,x in enumerate(XR)],both=True)
XRE=(-291.9,-285.7,-279.4); ZRE=(31.,36.8,44.3,48.2)          # bolts of the deck casting, scaled
XEB=(-269.5,-265.)          # 2 ft 0 3/4 and 4 1/2 in more from the frame's end, printed in fig. 97; stood 1.9 in too far back until measured again on 24 Dec 2026
ZHO=(48.5,45.3,34.6,31.5),(46.,42.7,34.7,31.7)               # holes for the hinge casting at x -100.5 and -112
ZTB=55.9; ZTL=31.4
HO=[(c+e*s,ZTB,1.02) for c in(-41.5,41.5) for s in(1,-1) for e in(4.,7.75,11.5)]+[(c+e,ZTL,1.02) for c in(41.5,-41.5) for e in(-1.9,1.9)]+[(-100.5,z,1.145) for z in ZHO[0]]+[(-112.,z,1.145) for z in ZHO[1]]+[(x,z,1.02) for x,z in((110.8,30.5),(113.9,30.5),(117.,30.5),(109.5,36.),(113.9,36.),(117.,36.),(110.1,42.8),(113.1,42.8),(116.2,42.8))]+[(x,40.1,1.145) for x in(121.,130.)]+[(153.5+e,z,1.145) for e in(-6.75,0,6.75) for z in(37.,43.)]
cut=U(*[cyl(d,9,'y',c=0,at=(x,-Y,z)) for x,z,d in HO],*[cyl(1.27,9,'y',c=0,at=(x,-Y,z)) for x in(-133.6,-126.4) for z in(42.1,46.1)],turn(cone(2.62,2.37,9),'y').translate((-128,-Y,36.9)),*[cyl(1.27,12,c=0,at=(-41.5+e,-Y,56)) for e in(-5.5,5.5)],*[cyl(.78,3,c=0,at=(x,-Y,53.125+.3)) for x in(59.,24.)])
end=U(*[cyl(1.27,9,'y',c=0,at=(x,-Y,z)) for x in XRE for z in ZRE],*[cyl(2.6,1.7,'y',c=0,at=(x,-22.25,z)) for x in XRE for z in ZRE],*[cyl(1.145,9,'y',c=0,at=(x,-19,z)) for x in XEB for z in(43.3,48.2)],*[cyl(1.145,9,'y',c=0,at=(-246+e,-19,z)) for e in(-2.25,2.25) for z in(43.3,48.2)])
add('main frame','cast',main-U(*hub)-cut-rcut+text('1737',2.6,.3,plane='right').translate((-14.7,-24.1,56.4)),both=True); add('rear frame','cast',rear-rcut-end+text('K4s 1737',2.6,.3,plane='right').translate((-233.,-20.55,42.5)),both=True)
FI=17.99
def through(name,d,pts,yi,flange,yo,nuts=True,l=None,cot=None):
    "bolts through a casting's flange and the bar: pts (x,z); yi inner face of the bar, yo its outer face; head outside, nut inside: a bolt this long goes in between the castings only from outside, where the sledge has room (nuts=False: tapped into the bar, head inside). Which way the K4s's stood is not printed: assumed. cot: the angle at which a cotter stands behind each nut; None: the end is cut off level with the nut and there is no cotter, where the casting leaves no room to put one in and spread it (no page read names one: what kept those nuts from turning is not known)"
    g=flange+yo-yi
    if not nuts: add(name,'turned',head(d)+shank(d,l or flange+1.6*d),[face(x,-yi+flange,z,IN_,11*i) for i,(x,z) in enumerate(pts)],both=True); return
    add(name,'turned',head(d)+shank(d,g+(1.1 if cot is None else 1.55)*d),[face(x,-yo,z,OUT_,11*i) for i,(x,z) in enumerate(pts)],both=True); add(name+' nut','steel',nut(d),[face(x,-yi+flange,z,IN_,23*i) for i,(x,z) in enumerate(pts)],both=True)
    if cot is not None: add(name+' cotter','steel',cotter(.13*d+.03,1.7*d),[face(x,-yi+flange+1.24*d,z,IN_,cot) for x,z in pts],both=True)
def seats(d,pts,yi,flange,dp=2.5): "spot faces for the nuts of through(), by its table size wide enough for a box spanner (not yet tried on the finished solids): what of a casting stands over them is cut away, on both sides"; return U(*[cyl(2.35*d+.1,dp,'y',c=0,at=(x,s*(yi-flange-dp/2+.004),z)) for x,z in pts for s in(1,-1)])
def slot(cx,cz,w,h): return outline([(cx-w/2,cz-h/2),(cx+w/2,cz-h/2),(cx+w/2,cz+h/2),(cx-w/2,cz+h/2)],h*.49,7)
# ================================================================== 4. cross-ties between the drivers with the waist sheets (holes drawn in F, places of the sheets from B, casting after Engineering, 29 Sept 1916, plate XXVI)
import boiler as BO          # the places of the tees and of the holes in their webs are the boiler's
SHEET=[(w-.5,w) for w in BO.WC]          # middle of my sheet, middle of the tee's web: the sheet lies behind the web
def crosstie(xc,xs):
    "deck between the top rails with a lip fore and aft for the waist sheets, a cross wall down to the lower rails. Each lip is notched at its ends round the outermost bolts, or their nuts could not be put on: the notch is assumed"
    a,b=xs[0]+.26,xs[1]-.26; pol=lambda p,x0,x1: ext(p,x1-x0,'x').translate(((x0+x1)/2,0,0)); sym=lambda h: h+[(-y,z) for y,z in h[::-1] if y>0]
    # outline between the rails: feet at the top rail and at the bottom rail, 14 1/2 from the middle between them; openings: a V above, a V below, a triangle on either side
    out=sym([(0,58.3),(FI,58.3),(FI,53.8),(16.6,53.3),(15.,52.3),(14.5,50.8),(14.5,37.6),(15.1,35.8),(16.9,34.6),(FI,33.9),(FI,29.4),(0,29.4)])
    T_=[outline(p,r,5) for p,r in((sym([(8.1,57.4),(7.4,53.),(0,46.1)]),1.),(sym([(0,42.6),(9.8,34.4),(9.,32.3)]),1.),([(12.1,51.2),(12.1,37.4),(10.2,37.4),(2.4,44.),(10.2,51.2)],1.2),([(-12.1,51.2),(-10.2,51.2),(-2.4,44.),(-10.2,37.4),(-12.1,37.4)],1.2))]
    cs_=lambda p: CS([p]) if CS([p]).area()>0 else CS([p[::-1]]); O_=cs_(out); H_=CS.batch_boolean([cs_(p) for p in T_],m3.OpType.Add); W_=O_-H_; rim=(O_-O_.offset(-.9,m3.JoinType.Miter))+((H_.offset(.7,m3.JoinType.Round,2,16)-H_)^O_)
    q=[bx(a,b,-FI,FI,58.1,59.2,.12)]+[bx(p,p+1.3,-FI,FI,53.8,59.2,.1) for p in(a,b-1.3)]+[bx(a,b,min(s*FI,s*(FI-1.1)),max(s*FI,s*(FI-1.1)),53.8,59.2,.15) for s in(1,-1)]+[pol(W_,xc-.5,xc+.5),pol(rim,xc-1.4,xc+1.4)]
    q+=[bx(xc-3.4,xc+3.4,min(s*FI,s*(FI-1.1)),max(s*FI,s*(FI-1.1)),29.4,33.9,.15) for s in(1,-1)]+[bx(xc-3.15,xc+3.15,-FI,FI,29.4,30.3,.1)]
    pear=lambda e: U(cyl(6.,5,c=0,at=(xc+e*8.05,0,58.6)),ext([(xc+e*2.9,0),(xc+e*6.3,-2.44),(xc+e*6.3,2.44)][::e],5,'z').translate((0,0,58.6)))
    q=U(*q)-U(*[pear(e) for e in(1,-1)],*[cyl(6.,5,c=0,at=(xc+e*8.05,y,58.6)) for e in(1,-1) for y in(-9.8,9.8)],*[cyl(1.4,5,c=0,at=(x,y,58.6)) for x,y in((-31.9,16.2),(-31.9,12.9),(-49.,-14.)) if xc<0],*[cyl(2.5,5,c=0,at=(46.4,0,58.6)) for _ in(1,) if xc>0]); ct=[(xc+e*s,ZTB) for s in(1,-1) for e in(4.,7.75,11.5)]; add('cross-tie between the drivers','cast',q-U(*[bx(p,p+1.32,min(s*15.15,s*16.904),max(s*15.15,s*16.904),53.6,57.3,0) for p in(a-.01,b-1.31) for s in(1,-1)])-seats(1.,ct,18,1.1)-seats(1.,[(xc+e,ZTL) for e in(-1.9,1.9)],18,1.1),tag='printed' if xc>0 else 'assumed')
    through('cross-tie bolt',1.,[(xc+e*s,ZTB) for s in(1,-1) for e in(4.,7.75,11.5)],18,1.1,24); through('cross-tie foot bolt',1.,[(xc+e,ZTL) for e in(-1.9,1.9)],18,1.1,24)
def upper(x,w,lo,hi):
    "upper edge of a sheet under the tee's foot, between |y| lo and hi, and the bolt holes of the web that fall on the sheet"
    R=float(BO.rout(x))+BO.TEF+.45; zc=float(BO.jc(x)); ar=[(y,zc-math.sqrt(R*R-y*y)) for y in np.linspace(lo,hi,31)]; return ar,[t for t in BO.wbolts(w) if min(abs(lo),abs(hi))*(lo*hi>0)+1.<abs(t[1,3])<max(abs(lo),abs(hi))-1. and lo<t[1,3]<hi]
def waist(x,w,f):
    "half-inch sheet from the lip of a cross-tie to the boiler's tee. f: the side of the sheet on which the tie stands"
    ar,t=upper(x,w,-19.5,19.5); ft=[(4.*i,55.2) for i in range(-3,4)]+[(4.*i+2.,56.7) for i in range(-4,4)]          # two rows as at the guide yoke, 4 in apart so that a spanner goes round each nut, the lower row two short because the heads of the cross-tie bolts begin at |y| 16.2: assumed
    ho=[(-9.,65.,5.),(9.,65.,5.)]
    add('waist sheet','paint_black',ext([(-17.6,54.),(17.6,54.),(17.6,60.)]+ar[::-1]+[(-17.6,60.)],.5,'x',[(q[1,3],q[2,3],.82) for q in t]+ho+[(y,z,.94) for y,z in ft]+([(-14.6,60.85,1.7)] if x>-40 else [])).translate((x,0,0)),tag='printed'); S.bolts('waist sheet foot bolt',.875,[face(x-f*.25,y,z,(-f,0,0),9*y) for y,z in ft],1.81); S.bolts('waist sheet bolt',.75,[face(x-.25,q[1,3],q[2,3],(-1,0,0),9*q[1,3]) for q in t],1.0)
for xc,ix in((-41.5,(3,2)),(41.5,(0,1))):
    crosstie(xc,[SHEET[i][0] for i in ix])
    for i,f in zip(ix,(1,-1)): waist(*SHEET[i],f)
# the front sheet, one plate a side, stands on the back of the guide yoke (G)
x,w=SHEET[4]; ar,t=upper(x,w,-32.75,-12.25); WY=[(-(13.75+3*i),63.7 if i%2==0 else 62.3) for i in range(7)]
add('waist sheet beside the guide yoke','paint_black',ext([(-12.25,61.4)]+ar[::-1]+[(-32.75,61.4)],.5,'x',[(y,z,.94) for y,z in WY]+[(q[1,3],q[2,3],.82) for q in t]).translate((x,0,0)),both=True,tag='printed'); S.bolts('waist sheet bolt',.75,[face(x-.25,q[1,3],q[2,3],(-1,0,0),9*q[1,3]) for q in t],1.0,both=True)
# cross casting under the plate of the guide yoke, after figs 109 and 110: top flange on the line of the frame's top, web with an arched underside over the long equaliser, side flanges that take the yoke's bolts at x 121 and 130 and a third pair of their own
GX=125.5; ou=[(FI,50.97),(FI,38.8),(17.,38.8)]+[(17.*math.sin(t),38.8+8.3*math.cos(t)) for t in np.linspace(PI/2*.96,0,16)]; ou=ou+[(-y,z) for y,z in ou[::-1] if y>0]
q=U(ext(ou if CS([ou]).area()>0 else ou[::-1],1.,'x').translate((GX,0,0)),bx(GX-6.,GX+6.,-FI,FI,50.,50.97,.08),*[bx(GX-6.,GX+6.,min(s_*FI,s_*(FI-1.)),max(s_*FI,s_*(FI-1.)),38.8,50.97,.1) for s_ in(1,-1)]); add('cross casting under the guide yoke','cast',q,tag='scaled')
through('cross casting bolt',1.125,[(x,40.1) for x in(121.,130.)],17.,1.2,24.,cot=90); S.bolts('yoke plate bolt',.875,[P(GX+e*3.85,s_*y,52.) for e in(1,-1) for s_ in(1,-1) for y in(2.6,6.6,10.7,14.9)],2.03)
# The nine holes a side at x 109.5 to 117, z 30.5, 36 and 42.8 (F) stand round the place of the driver brake shaft, 29 7/8 ahead of the driver: they are left to its brackets (brakes.py). No tie is drawn there
# ------------------------------------------------------------------ hinge of the trailing truck (T figs 94 to 99; feet to the K4s holes)
hx=-107.; ZE_=29.6; OP=9.5; j0,j1=ZE_-OP/2,ZE_+OP/2
q=[bx(-103.3,-97.9,s*FI-(1.25 if s>0 else 0),s*FI+(0 if s>0 else 1.25),30.,50.4,.2) for s in(1,-1)]+[bx(-114.2,-109.8,s*19.18-(1.25 if s>0 else 0),s*19.18+(0 if s>0 else 1.25),30.,47.9,.2) for s in(1,-1)]
webp=[(-16.9,49.),(-9.,j1+3.6),(9.,j1+3.6),(16.9,49.),(16.9,31.),(9.4,j0-2.3),(-9.4,j0-2.3),(-16.9,31.)]
q+=[(ext(webp,1.1,'x')-ext(outline([(-7.7,j0),(7.7,j0),(7.7,j1),(-7.7,j1)],.1),3,'x')-U(*[ext(outline([(s*14-1.7,33.4),(s*14+1.7,33.4),(s*14+1.7,39.6),(s*14-1.7,39.6)],1.2),3,'x') for s in(1,-1)])).translate((hx,0,0))]          # windows for the pipes beside the middle: the truck's cross member closes every lane below
def plate(p,x0,x1,t=1.): a,b=np.array(p[0],float),np.array(p[1],float); d=b-a; n=np.array((-d[1],d[0]))/np.linalg.norm(d)*t/2; o=[tuple(a-n),tuple(b-n),tuple(b+n),tuple(a+n)]; return ext(o,x1-x0,'x').translate(((x0+x1)/2,0,0))
for s in(1,-1):
    q+=[plate(((s*17.,48.7),(s*8.4,j1+3.1)),-111.,-102.),plate(((s*17.,31.6),(s*8.6,j0-1.6)),-111.,-102.),bx(-111.6,-102.,min(s*7.7,s*8.7),max(s*7.7,s*8.7),j0-1.5,j1+3.4,.1),bx(-111.4,-109.9,min(s*16.2,s*18.2),max(s*16.2,s*18.2),31.,47.4,.1),bx(-111.,-102.,min(s*16.,s*17.),max(s*16.,s*17.),31.,49.2,.1)]
q+=[bx(-112.2,-101.4,-8.7,8.7,j1,j1+2.,.15),bx(-112.2,-101.4,-8.7,8.7,j0-2.4,j0,.15),cyl(8.4,1.6,at=(hx,0,j1+2.4)),cyl(8.,1.,at=(hx,0,j0-2.7))]
add('trailing truck hinge casting','cast',U(*q)-seats(1.125,[(-100.5,z) for z in ZHO[0]],18,1.25)-seats(1.125,[(-112.,z) for z in ZHO[1]],19.19,1.25)-cyl(4.25,40,c=0,n=128,at=(hx,0,28))-cyl(5.4,3,c=0,at=(hx,0,j1+4.7))); PH=j1+3.2
for z,h in((j1+1.6,3.1),(j0-1.6,3.1)): add('hinge bushing','bronze',tube(4.25,3.78,h,n=128,at=(hx,0,z)))          # pressed in, which holds it from turning and wandering out; drawn size to size. About .004 in tight, .001 for each inch of diameter: handbook figure, assumed here
add('hinge pin','ground',U(cyl(3.75,19.1,n=128,at=(hx,0,PH-9.55)),cyl(5.,2.4,at=(hx,0,PH+1.2)))-cyl(3.,1.2,c=0,at=(hx,0,PH+2.2))-cyl(.5,13.,c=0,at=(hx,0,PH-4.4))-cyl(.5,4,'x',c=0,at=(hx+1,0,ZE_)),tag='printed'); add('hinge pin washer','steel',tube(5.8,3.8,.35,at=(hx,0,j0-3.4))); add('hinge pin cotter','steel',cotter(.4,4.8),P(hx,0,j0-4.02,180,0,35))
through('hinge casting bolt',1.125,[(-100.5,z) for z in ZHO[0]],18,1.25,24); through('hinge casting bolt',1.125,[(-112.,z) for z in ZHO[1]],19.19,1.25,24.05)
# ------------------------------------------------------------------ rear deck casting between the thinned ends of the bars, with the drawbar pocket (bolt places from F, casting after LD fig. 530)
dx,dz=L.DRAWBAR_PIN['engine'][0],L.DRAWBAR_PIN['engine'][2]; w=19.48; wi=17.46; ys=L.Y_SAFETY_BAR; e0,e1=RB[0],-262.; ZH=41.15          # under the head of the drawbar pin: it stands down in the casting, so that it can be lifted out under the deck
plan=ext(outline([(e0,-w),(RB[1]-.05,-w),(RB[1]-.05,-wi),(e1,-wi),(e1,wi),(RB[1]-.05,wi),(RB[1]-.05,w),(e0,w)]),60,'z').translate((0,0,40))
q=U(bx(e0,e1,-20,20,50.2,51.5,.0),bx(e1-1.3,e1,-20,20,29.1,51.,0),bx(e0,e1,-20,20,29.,30.1,0),bx(e0,e1,-20,20,36.1,37.4,0),*[bx(e0,RB[1],s*w-(1.4 if s>0 else 0),s*w+(0 if s>0 else 1.4),29.,51.4,0) for s in(1,-1)],*[bx(RB[1]-1.4,e1,s*wi-(1.2 if s>0 else 0),s*wi+(0 if s>0 else 1.2),29.,51.4,0) for s in(1,-1)],bx(e0,e0+1.6,-20,20,36.5,51.,0),bx(RB[1]-1.4,RB[1]-.1,-w,-16,29,51.4,0),bx(RB[1]-1.4,RB[1]-.1,16,w,29,51.4,0))^plan
q=q+U(*[bx(e0+1,e1-.5,y-.55,y+.55,37,50.9,0)-U(*[cyl(5.,3,'y',c=0,at=(x,y,43.)) for x in(-287,-269)]) for y in(-7.6,7.6)])+U(*[bx(-270,e1-.5,y-.5,y+.5,29.5,37,0) for y in(-8.2,8.2)])+U(cyl(8.6,2.2,at=(dx,0,37.6)),cyl(8.6,2.2,at=(dx,0,29.1)),cyl(6.5,14.1,at=(dx,0,44.1)))
q=q+U(*[U(cyl(6,2,at=(dx,y,37.6)),cyl(6,1.3,at=(dx,y,29.4))) for y in(-ys,ys)])-cyl(3.98,20,c=0,at=(dx,0,ZH-10.))-cyl(4.6,20,c=0,at=(dx,0,ZH+10.))-U(*[cyl(2.05,60,c=0,at=(dx,y,30)) for y in(-ys,ys)])-U(*[ext(slot(y,43,6,7),6,'x').translate((e1,0,0)) for y in(-12.6,0,12.6)])-U(*[cyl(4.2,4,c=0,at=(-267,y,50.9)) for y in(-12.6,12.6)])
q=q-U(*[bx(x-1.4,x+1.4,min(s*14.6,s*(w-1.4)),max(s*14.6,s*(w-1.4)),35.3,38.3,0) for x in XRE for s in(1,-1)])          # room for the nuts in the floor
q=q-U(*[cyl(2.75,1.7,'y',c=0,at=(x,s*(w-1.4-.86),z)) for x in XRE for z in ZRE for s in(1,-1)])
# a socket reaches the nuts straight from the middle: core holes through the two ribs in line with them, and a groove in the bottom floor under the lowest row. The ribs are assumed, the bolt holes scaled from fig. 97, so the ribs give way
q=q-U(*[cyl(2.75,3.,'y',c=0,at=(x,s*7.6,z)) for x in XRE for z in ZRE[2:] for s in(1,-1)],*[cyl(2.75,11.6,'y',c=0,at=(x,s*10.8,ZRE[0])) for x in XRE for s in(1,-1)],*[cyl(2.75,9.8,'y',c=0,at=(x,s*9.9,ZRE[1])) for x in(XRE[0],XRE[2]) for s in(1,-1)])
# hollow arms over the bars and out under the cab (after 1 Sept 1916, p. 194 figs 74, 75. Top z 59.0 and underside 44.5 from fig. 75, whose cab edge is printed 6 ft 6 in over the rail; outer face 51.75, read 51.5 to 52 in fig. 74, whose heights stand 1.4 in higher. The lug at the rear corner is drawn there; its use is not known and its hold on the arm is assumed), open to the rear; a plate goes down outside each bar, with holes to get at the sunk bolt heads
ARM=[(51.75,44.5),(51.75,59.),(20.,59.),(16.2,51.6),(16.2,50.1),(22.3,50.1),(22.3,29.5),(23.7,29.5),(23.7,32.5),(41.7,44.5)]; a_=CS([ARM]); a_=a_ if a_.area()>0 else CS([ARM[::-1]]); ring=a_-(a_.offset(-.8,m3.JoinType.Miter)^CS.square((60,40)).translate((22.9,20)))
arm=U(ext(ring,9.95,'x').translate((e0+4.975,0,0)),ext(a_,.8,'x').translate((-282.55,0,0)),*[ext(a_^CS.square((.8,40)).translate((y-.4,25)),9.9,'x').translate((e0+4.975,0,0)) for y in(39.2,)],*[bx(e0-3.2,e0+2.2,min(s_*51.6,s_*54.),max(s_*51.6,s_*54.),55.6,59.2,.1) for s_ in(1,)],bx(e0,-276.9,22.3,23.7,29.5,49.9,.1))-U(*[cyl(2.65,3,'y',c=0,at=(x,23,z)) for x in XRE for z in ZRE],*[cyl(2.65,16,'y',c=0,at=(x,29.5,ZRE[1])) for x in XRE])          # the bolts are driven from outside: the rib of the arm stands between two rows, and the arm's sloping floor has a core hole in line with each bolt of the second row: assumed
q=q+arm+arm.mirror((0,1,0)); add('rear deck casting','cast',q)
add('drawbar pin bushing','steel',tube(3.96,2.79,2.1),[P(dx,0,37.6),P(dx,0,29.1)])
# pin: Locomotive Dictionary 1916, p. 680 fig. 1854 (E6s): 2 3/4 dia, head 4 1/8 x 1, 13 1/2 under the head to the slot of its key, 1 3/4 x 5/16, and 3 more below
add('drawbar pin','ground',cyl(2.75,16.5,n=96,at=(dx,0,ZH-8.25))+cyl(4.125,1.,at=(dx,0,ZH+.5))-box(3.,.33,1.77,0).translate((dx,0,ZH-13.5-.885)),tag='printed'); add('drawbar pin washer','steel',tube(4.6,2.8,.3),P(dx,0,27.82)); add('drawbar pin key','steel',box(4.4,.3125,1.62,.03)-cyl(.17,2,'y',c=0,at=(1.85,0,0)),P(dx,0,ZH-13.5-.94),tag='scaled'); add('drawbar pin key cotter','steel',cotter(.16,.7),P(dx+1.85,0,ZH-13.5-.94))
# safety bar pins: the bar's eye is 2 1/16 (same page), so 2 in; their length and head are assumed
for y in(-ys,ys): add('safety bar pin','ground',cyl(2.,24.55,at=(dx,y,39.325))+cyl(3.4,.8,at=(dx,y,51.95))); add('safety bar pin cotter','steel',cotter(.3,3.),P(dx,y,27.9,180,0,90)); add('safety bar pin washer','steel',tube(4.,2.05,.35),P(dx,y,28.5))
at=[face(x,-21.45,z,OUT_,19*i) for i,(x,z) in enumerate((x,z) for x in XRE for z in ZRE)]; add('deck casting bolt','turned',head(1.25)+shank(1.25,5.2),at,both=True); add('deck casting nut','steel',nut(1.25),[t@P(0,0,-21.45+w-1.4,180) for t in at],both=True)
# ================================================================== 5. expansion bearers under the firebox
x0,x1=-134.9,-125.0; zp=49.
q=U(bx(x0,x1,-26.2,-15.6,zp+.02,zp+1.2,.1),bx(x0,x1,-25.4,-24.02,40.6,zp+1.,.15),bx(x0+1.6,x1-1.,-24.6,-19.3,zp+1,zp+5.4,.1)-bx(x0+3,x1-2.4,-30,-20.4,zp+1.6,zp+4.4,0),bx(x0,x1,-26.2,-15.6,zp+2.4,zp+3.6,.1),*[bx(x-.4,x+.4,-26.,-15.8,zp+.4,zp+3,0) for x in(x0+.6,x1-.6)])
XP=(x0+2,x1-1.4); add('expansion pad','cast',q,both=True); add('expansion pad wearing plate','bronze',bx(XP[0],XP[1],-24.4,-19.5,zp+5.42,zp+5.9,.05),both=True); 
# the front member of the mud ring hangs 5 in deeper in the middle (Engineering, 18 Aug 1916, plate XIV fig. 14; numbers from boiler and firebox): the shoe is a wedge whose top follows it, z 52.2 at |y| 12.9 to 57.2 at 23.6, and falls .089 per inch forward. A lip outside, under the nose of the clamp
rg=lambda x,y: 57.4-.0893*(x+131)-max(0.,23.6-y)*5./10.7-.03
add('mud ring shoe','cast',U(M.hull_points([(x,-y,z) for x in(-131.4,-125.6) for y in(19.6,23.6,24.2) for z in(zp+5.92,rg(x,y))]),bx(-131.4,-125.6,-24.72,-24.,zp+5.92,zp+6.5,.05)),both=True)
add('expansion clamp','forged',U(bx(x0+.6,x1-.3,-26.1,-25.1,zp+3.62,zp+7.2,.1),bx(x0+.6,x1-.3,-25.6,-24.35,zp+6.56,zp+7.2,.08)),both=True)          # outside only: inside the ring comes too low for one
S.bolts('expansion clamp bolt',.875,[face(x,-Y-5.12,zp+4.7,OUT_) for x in(x0+2.6,x1-1.6)],1.,nuts=False,both=True)
at=[face(x,-25.4,z,OUT_,17*x) for x in(-133.6,-126.4) for z in(42.1,46.1)]; add('expansion pad bolt','turned',head(1.25)+shank(1.25,9.3),at,both=True,tag='printed'); add('expansion pad nut','steel',nut(1.25),[t@P(0,0,-7.4,180) for t in at],both=True)
zr0=51.55
q=ext(outline([(-23.6,zr0+.1),(23.6,zr0+.1),(23.6,54.5,1),(30.3,56,1),(30.3,68.8),(18.4,68.8),(18.4,61,.6),(15.7,61,.6),(15.7,56,2),(-15.7,56,2),(-15.7,61,.6),(-18.4,61,.6),(-18.4,68.8),(-30.3,68.8),(-30.3,56,1),(-23.6,54.5,1)],0),.55,'x')-U(*[ext(outline([(y-h/2,z-1.8),(y+h/2,z-1.8),(y+h/2,z+1.8),(y-h/2,z+1.8)],min(1.056,h*.48) if h<2.3 else .8,6),3,'x') for y,z,h in((-24,63,2.2),(24,63,2.2),(-28.5,58.05,2.7))]); add('rear expansion plate','paint_black',q,P(-260.6))
mz=lambda x: 69-.0883*(x+261.75)-.03
for s in(-1,1): add('rear expansion plate angle','steel',ext([(-260.3,65.3),(-259.7,65.3),(-259.7,mz(-259.7)-.6),(-256.9,mz(-256.9)-.6),(-256.9,mz(-256.9)),(-260.3,mz(-260.3))],11.6,'y').translate((0,s*24.4,0))-U(*[bx(-262,-256,s*y-.6,s*y+.6,mz(-258.3)-.42,72) for y in(20.3,23.,25.7,28.4)]))          # relieved under the ring's lower rivets
add('rear expansion plate angle','steel',U(bx(-261.5,-260.9,-17.4,17.4,zr0,zr0+3.6,.05),bx(-266.2,-260.9,-17.4,17.4,zr0,zr0+.6,.05))); S.bolts('mud ring stud bolt',.75,[P(-258.3,s*y,mz(-258.3)-.6,180) for s in(-1,1) for y in(21.65,24.35,29.55)],.3,nuts=False)
S.bolts('expansion plate bolt',.875,[face(-260.9,s*y,66.5,(-1,0,0),8*y) for s in(-1,1) for y in(20.4,27.4)]+[face(-261.52,y,zr0+2.2,(-1,0,0),8*y) for y in np.linspace(-15.9,15.9,7)],1.2); S.bolts('expansion plate bolt',.875,[P(-264.6,y,zr0+.62,rz=9*y) for y in(-14.6,-5.,0,5.,14.6)],1.6,nuts=False)
# the sheet's own brackets, on the four bolt holes a side that F has there (x -269.5 and -265, printed); shape assumed
q=U(bx(-272.9,-260.95,-21.5,-20.52,41.6,56.,.12),bx(-261.95,-260.95,-23.4,-20.6,51.8,56.,.1)); add('rear expansion plate bracket','cast',q,both=True); at=[face(x,-21.5,z,OUT_,9*x) for x in XEB for z in(43.3,48.2)]; add('expansion plate bracket bolt','turned',head(1.125)+shank(1.125,5.8),at,both=True); add('expansion plate bracket nut','steel',nut(1.125),[t@P(0,0,-(5.24 if t[0,3]>-270 else 5.24),180) for t in at],both=True)
S.bolts('expansion plate bolt',.75,[face(-261.95,-22.5,z,(-1,0,0)) for z in(52.7,55.)],1.65,both=True)
# ================================================================== 6. cab brackets
def cabbr(comb):
    "bracket from the rear frame under the ash pan and up to the cab's side angle (z=66). comb: its web is drilled for the five air pipes that pass there"
    top=[(43.7,59,1.),(43.7,64.3,.6),(48.6,64.3,.6),(49.6,65.5,.5)] if comb else [(46.4,59.4,2),(47.8,65.5,1)]
    o=outline([(20.5,41.2),(20.5,49.8),(31,53.2,3),(42.4,57.2,2)]+top+[(57.6,65.5),(57.6,61.4,1.5),(52,57,3),(38,50,4),(29,44.2,3)]); hs=[(28.6,47.6,3.),(36.6,51.9,2.8),(42.9,54.6,1.8)]+([(45.6,62.9,1.05),(47.4,62.9,1.05),(50,63.4,1.3),(52.6,63.4,1.3),(55.2,63.4,1.3)] if comb else [(52,61,3.)])
    q=U(ext(o,1.1,'x',hs),bx(-3.6,3.6,20.52,21.8,41.1,49.9,.15),bx(-3.2,3.2,50.6,57.65,64.9,65.98,.12),bx(-3.,3.,56.3,57.25,65.9,68.4,.1))
    for pp,e in(([(21.2,41.5),(29,44.6),(38,50.3),(52,57.3),(57.4,61.7)],1),([(21.2,49.6),(31,53.),(42.4,57.)]+([(43.4,58.4)] if comb else [(46.4,59.4),(47.5,64.9)]),-1)):
        pts=[np.array(p,float) for p in pp]
        for a,b in zip(pts,pts[1:]): t=(b-a)/np.linalg.norm(b-a); n=np.array((-t[1],t[0]))*.4; q=q+ext([tuple(a-n-t*.15),tuple(b-n+t*.15),tuple(b+n+t*.15),tuple(a+n-t*.15)],3.6,'x')
    return (q-U(*[cyl(d,9,'x',c=0,at=(0,y,z)) for y,z,d in hs],*[cyl(2.45,8.6,'y',c=0,at=(e,26.1,z)) for e in(-2.25,2.25) for z in(43.3,48.2)])).mirror((0,1,0))          # the flange stands back from the bolts, which come in from outside: assumed
XC_=((-246.,1),)
for X_,c in XC_:
    add('cab bracket','cast',cabbr(c),P(X_),both=True); at=[face(X_+e,-21.8,z,OUT_,13*e) for e in(-2.25,2.25) for z in(43.3,48.2)]
    add('cab bracket bolt','turned',head(1.125)+shank(1.125,6.),at,both=True); add('cab bracket bolt nut','steel',nut(1.125),[t@P(0,0,-4.3,180) for t in at],both=True)
    add('cab angle bolt','turned',head(.75)+shank(.75,2.2),face(X_-1.8,-56.3,67.4,(0,1,0),-36),both=True); add('cab angle bolt','turned',head(.75)+shank(.75,2.6),face(X_+1.1,-55.9,67.4,(0,1,0),22),both=True); add('cab angle bolt nut','steel',nut(.75),[face(X_+e,-57.75,67.4,OUT_,20*e) for e in(-1.8,1.1)],both=True)          # the second goes through the foot of cab.py's floor post as well
# ================================================================== 7. spring rigging
# 13 leaves of 5/8 by 5 in: counted and scaled on the sister class E6s, whose driving springs carry nearly the same load. Heights scaled from A: top of the spring 74.9, keys of the equaliser 43.8 (leaf n5 of 4 Aug, crop x 1370 to 2300, y 2120 to 2600: 36 px of 9.54 px/in over the axle), gibs under the top rail 50. Hangers after T figs 49 to 54 and 83 to 93: a loop over the spring end, a turning link with its pins crossed, two flat links with a gib through their slots
SP=24.; N=13; TL=.625; ZTOP=74.6; CAM=.45
def leafsolid(i,camber=CAM,sp=SP,n=N,t=TL,full=26.4,ztop=ZTOP,w=5.,slotx=True,mn=4.6):
    hl=full if i<3 else full-(i-2)*(full-mn)/(n-3); xs=np.linspace(-hl,hl,2*max(5,int(hl/2.2))+1); z=lambda x: ztop-i*t+camber*(x/sp)**2; g=.008
    s=ext([(x,z(x)-t+g) for x in xs]+[(x,z(x)) for x in xs[::-1]],w,'y')
    pl=outline([(-hl,-w/2,.9),(hl,-w/2,.9),(hl,w/2,.9),(-hl,w/2,.9)],0,4) if hl>full-.1 else outline([(-hl,-w/2,2.0),(hl,-w/2,2.),(hl,w/2,2.),(-hl,w/2,2.)],0,4)
    s=s^ext(pl,40,'z').translate((0,0,ztop))
    if slotx and hl>sp-2.2: s=s-U(*[bx(e*sp-1.2,e*sp+1.2,-.55,.55,ztop-9,ztop+4,0) for e in(1,-1)])
    return s
SPR=[P(a,-Y) for a in AX]
for i in range(N): add(f'driving spring leaf','steel',leafsolid(i),SPR,both=True)
zb0=ZTOP-N*TL
band=bx(-2.3,2.3,-3.35,3.35,zb0-1.05,ZTOP+1.55,.25)-bx(-3,3,-2.52,2.52,zb0-.01,ZTOP+.62,0)-cyl(1.8,12,'y',c=0,at=(0,0,zb0-1.32)); add('spring band','forged',band,SPR,both=True)
add('spring band key','turned',(ext([(-3.4,.02),(3.4,.02),(3.4,.62),(-3.4,.5)],2.2,'y')-cyl(.65,3,c=0,n=16)).translate((0,0,ZTOP)),SPR,both=True); add('band rivet','steel',cyl(.9,.35,at=(0,0,.15))+cyl(.625,1.4,at=(0,0,-.6)),[t@P(0,0,ZTOP+1.56) for t in SPR],both=True)
zr=zb0-1.32; add('spring roller','ground',cyl(1.75,6.4,'y',at=(0,0,zr)),SPR,both=True)
# saddle: a foot each side of the frame on the box top
leg=lambda y0,y1,hole: ext(outline([(-5.4,49.52,.3),(5.4,49.52,.3),(5.4,51.,.6),(3.4,60.5,1.5),(2.6,zr-.1,.4),(-2.6,zr-.1,.4),(-3.4,60.5,1.5),(-5.4,51.,.6)]),y1-y0,'y',[(0,56.,2.6)] if hole else []).translate((0,(y0+y1)/2,0))
sad=U(leg(-25.6,-24.65,1),leg(-15.85,-14.7,1),bx(-2.6,2.6,-25.6,-14.7,60.4,zr-.1,.2),bx(-5.4,5.4,-15.85,-14.,49.52,50.4,.12))-cyl(1.78,14,'y',c=0,at=(0,-Y,zr)); add('spring saddle','forged',sad,[P(a) for a in AX],both=True)
# hangers. A loop hangs over each spring end on a gib; under it a link that turns fore and aft and sideways, its two pins crossed
ztp=ZTOP+CAM; ZL_=ztp+2.05; Z1=ZL_-9.; Z2=Z1-5.94; HX=[(a,s) for a in AX for s in(1,-1)]
loop=ext(outline([(-3.62,ZL_,1.4),(3.62,ZL_,1.4),(3.62,Z1+2.2,2.5),(1.9,Z1-1.6,1.6),(-1.9,Z1-1.6,1.6),(-3.62,Z1+2.2,2.5)]),4,'x')-ext(outline([(-2.62,ztp+1.03,.3),(2.62,ztp+1.03,.3),(2.62,ztp-3.3,1.2),(-2.62,ztp-3.3,1.2)]),9,'x')-cyl(2.03,9,'x',c=0,at=(0,0,Z1))-bx(-.8,.8,-9,9,Z1-4,Z1+2.05,0)
at=[P(a+s*SP,-Y) for a,s in HX]; add('spring hanger loop','forged',loop,at,both=True,tag='printed')
add('spring hanger gib','turned',U(ext([(-.5,ztp+.03),(.5,ztp+.03),(.42,ztp+1.0),(-.42,ztp+1.0)],5.,'y'),bx(-.5,.5,-.5,.5,ztp-1.2,ztp+.2,.05)),at,both=True)
tl=U(ext(outline([(-2.12,Z1+2.05,2.1),(2.12,Z1+2.05,2.1),(2.12,Z2-1.),(-2.12,Z2-1.)]),1.5,'x'),ext(outline([(-.75,Z1-1.8),(.75,Z1-1.8),(2.,Z2+1.2,1.),(2.,Z2-1.,1.),(1.2,Z2-1.95,.6),(-1.2,Z2-1.95,.6),(-2.,Z2-1.,1.),(-2.,Z2+1.2,1.)]),4.24,'y'))-cyl(2.03,9,'x',c=0,at=(0,0,Z1))-cyl(2.03,9,'y',c=0,at=(0,0,Z2)); CR=[t for t,(a,s) in zip(at,HX) if not(a==83. and s==1)]; add('hanger link with crossed pins','forged',tl,CR,both=True,tag='printed')
def pin(name,d,at,l,hd=.42,both=True):
    "pin along y: at (x,z) with the head on the outside at y0; collar washer and cotter inside"
    q=[face(x,y0,z,OUT_) for x,y0,z in at]; add(name,'ground',U(cyl(d,l+.25,at=(0,0,-l/2-.025)),cyl(1.45*d,hd,at=(0,0,hd/2))),q,both=both); add(name+' washer','steel',tube(1.75*d,1.04*d,.2),[t@P(0,0,-l+.62) for t in q],both=both); add(name+' cotter','steel',cotter(.14*d+.02,1.75*d),[t@P(0,0,-l+.17,180,0,33*i) for i,t in enumerate(q)],both=both)
add('hanger loop pin','ground',U(cyl(2.,4.9,'x',at=(-.3,0,0)),cyl(2.9,.42,'x',at=(2.22,0,0))),[t@P(0,0,Z1) for t in at],both=True,tag='printed'); add('hanger loop pin cotter','steel',cotter(.25,2.9),[t@P(-2.4,0,Z1,rx=20*i) for i,t in enumerate(at)],both=True)
def link(z0,z1,t=1.): return bev(outline([(-2.,z0,1.95),(2.,z0,1.95),(2.,z1,1.95),(-2.,z1,1.95)],0,10),t,.08,'y',[outline([(-.52,z0+1.45),(.52,z0+1.45),(.52,z0+4.95),(-.52,z0+4.95)],.5,5),(0,z1-2.,2.03)])
ZGF=50.55; ZGE=43.8; ZK=18.; YA,YB=(-24.65,-17.35),(-24.52,-18.38); EQP=[(0,-1),(-83,1)]; LUG=[(83,-1),(0,1)]; NOSE=[(-83,-1)]
gibq=lambda l: U(bx(-.48,.48,-l/2,l/2,-1.15,1.15,.2),bx(-.48,.48,-l/2,-l/2+.35,-1.45,1.15,.1),bx(-.48,.48,l/2-.35,l/2,-1.45,1.15,.1))          # turned-down ends keep it in the slots
for pts,zg,ys_,nm in((LUG,ZGF,YA,'frame'),(EQP,ZGE,YA,'equaliser'),(NOSE,ZK,YB,'truck')):
    add(f'spring hanger link to the {nm}','forged',link(zg-3.2,Z2+2.),[P(a+s*SP,y) for a,s in pts for y in ys_],both=True,tag='printed'); add(f'hanger gib under the {nm}','turned',gibq(ys_[1]-ys_[0]+2.),[P(a+s*SP,sum(ys_)/2,zg) for a,s in pts],both=True,tag='printed')
    pin('hanger pin',2.,[(a+s*SP,ys_[0]-.52,Z2) for a,s in pts],9.4 if ys_ is YA else 8.25)
    if ys_ is YA: add('hanger pin collar','steel',tube(3.2,2.05,.95,'y'),[P(a+s*SP,y,Z2) for a,s in pts for y in(ys_[0]+1.02,ys_[1]-1.02)],both=True)
seat=U(bx(-4.5,4.5,-2.05,2.05,51.95,53.1,.15),cyl(.75,1.6,at=(0,0,53.6)))-ext([(-.5,51.),(.5,51.),(.5,52.),(-.5,52.)],9,'y'); add('hanger seat under the top rail','cast',seat,[P(a+s*SP,-Y) for a,s in LUG],both=True,tag='printed')
# equaliser between drivers 2 and 3: its ends are pulled up by the hangers, its middle presses up on the frame's top rail (pad 14 in long and its bolts 5 1/2 each way printed in F)
EQ=[P(-41.5,-Y)]; h_=17.5; ez=ZGE+1.17
q=U(ext(outline([(-h_-2.2,ez,.5),(-h_+3,ez),(-6.5,41.4,6),(6.5,41.4,6),(h_-3,ez),(h_+2.2,ez,.5),(h_+2.2,ez+3.3,.8),(5.,49.,8),(-5.,49.,8),(-h_-2.2,ez+3.3,.8)]),3.,'y'),*[bx(e*h_-2.2,e*h_+2.2,-3.,3.,ez,ez+3.2,.2) for e in(1,-1)])-U(*[bx(e*h_-.52,e*h_+.52,-9,9,ez-1,ez+.12,0) for e in(1,-1)])-cyl(1.9,9,'y',c=0,at=(0,0,49.3)); add('driving equaliser','forged',q,EQ,both=True)
add('equaliser fulcrum roller','ground',cyl(1.85,5.6,'y',at=(0,0,49.32)),EQ,both=True); q=U(bx(-7,7,-2.9,2.9,51.1,52.36,.12),bx(-2.2,2.2,-2.8,2.8,49.5,51.3,.15))-cyl(1.9,9,'y',c=0,at=(0,0,49.32))-U(*[cyl(1.27,9,c=0,at=(e*5.5,0,51)) for e in(1,-1)]); add('equaliser fulcrum','cast',q,EQ,both=True)
add('fulcrum bolt','turned',head(1.25)+shank(1.25,ZT-51.1+1.6),[t@P(e*5.5,0,ZT) for t in EQ for e in(1,-1)],both=True); add('fulcrum bolt nut','steel',nut(1.25),[t@P(e*5.5,0,51.1,180) for t in EQ for e in(1,-1)],both=True)
# ------------------------------------------------------------------ driver 1 is balanced with the engine truck (A; parts after L figs 36 to 55)
XB_=107.; XF=153.875; XC=184.; ZF_=37.4; zb1=Z1-3.1
cb=ext(outline([(-25.2,zb1,1),(-25.2,zb1-3.3,.8),(-18.,zb1-3.6),(-3.,zb1-8.5,2),(3.,zb1-8.5,2),(18.,zb1-3.6),(25.2,zb1-3.3,.8),(25.2,zb1,1)]),4.6,'x')-U(*[bx(-1.6,1.6,y-2.2,y+2.2,zb1-9,zb1+1,.0) for y in(-Y,Y)],bx(-1.3,1.3,-2.3,2.3,zb1-9,zb1+1,0),*[bx(-9,9,y-.52,y+.52,zb1-4,zb1-3.18,0) for y in(-Y,Y)])-cyl(2.03,9,'x',c=0,at=(0,0,zb1-3.3)); add('cross beam of the front equaliser','forged',cb,P(XB_),tag='printed')
sl=(ext(outline([(-2.,Z1+1.9,1.9),(2.,Z1+1.9,1.9),(2.,zb1-6.9,1.9),(-2.,zb1-6.9,1.9)],0,10),1.4,'x')-cyl(2.03,9,'x',c=0,at=(0,0,Z1))-ext(outline([(-.52,zb1-5.6),(.52,zb1-5.6),(.52,zb1-2.1),(-.52,zb1-2.1)],.4,5),9,'x')); add('hanger link to the cross beam','forged',sl,P(XB_,-Y),both=True,tag='printed'); add('hanger gib under the cross beam','turned',bx(-2.8,2.8,-.48,.48,-1.15,1.15,.2),P(XB_,-Y,zb1-4.35),both=True)
zc0=zb1-3.3; zs=38.8; zc1=zs+8.1
ck=U(ext(outline([(-2.1,zc0+2.,2.05),(2.1,zc0+2.,2.05),(2.1,zc0-1.5,1),(1.4,zc0-3.5,3),(1.4,zc1+4.6,3),(2.1,zc1+3.,1),(2.1,zc1-2.1,2.05),(-2.1,zc1-2.1,2.05),(-2.1,zc1+3.,1),(-1.4,zc1+4.6,3),(-1.4,zc0-3.5,3),(-2.1,zc0-1.5,1)],0,9),2.2,'x'),ext(outline([(-1.4,zc1+5.6),(1.4,zc1+5.6),(2.1,zc1+3.),(2.1,zc1-2.1,2.05),(-2.1,zc1-2.1,2.05),(-2.1,zc1+3.)],0,9),4.6,'x'))-bx(-1.13,1.13,-9,9,zc1-4,zc1+3.,0)-U(cyl(2.03,9,'x',c=0,at=(0,0,zc0)),cyl(2.03,9,'x',c=0,at=(0,0,zc1))); add('forked link of the front equaliser','forged',ck,P(XB_))
sr=(ext(outline([(-1.9,zc1+2.,1.9),(1.9,zc1+2.,1.9),(3.37,zc1-3.,2),(3.37,zs-2.,.8),(-3.37,zs-2.,.8),(-3.37,zc1-3.,2)]),2.,'x')-ext(outline([(-2.2,zs),(2.2,zs),(2.2,zc1-3.2,1.2),(0,zc1-1.6,.4),(-2.2,zc1-3.2,1.2)]),9,'x')-cyl(2.03,9,'x',c=0,at=(0,0,zc1))); add('stirrup under the long equaliser','forged',sr,P(XB_),tag='printed')
for z,l,nm in((zc0,5.4,'cross beam pin'),(zc1,5.4,'stirrup pin')): add(nm,'ground',U(cyl(2.,l,'x',at=(-.35,0,0)),cyl(2.9,.4,'x',at=(l/2-.18,0,0))),P(XB_,0,z)); add(nm+' cotter','steel',cotter(.25,2.9),P(XB_-l/2-.02,0,z,rx=30))
o=outline([(-2.2,zs+.02,.3),(1.6,zs+.02,1.5),(4.,ZF_+.4),(20.,ZF_-2.45),(31.5,ZF_-4.95,30),(XF-XB_-6.5,ZF_-5.7,4),(XF-XB_+6.5,ZF_-5.7,4),(XC-XB_-19.,33.1,20),(XC-XB_-13.,34.9,8),(XC-XB_-8.9,36.7,2),(XC-XB_-4.8,37.5,1),(XC-XB_-3.6,37.5,.5),(XC-XB_-2.4,36.5,.6),(XC-XB_+2.2,36.5,1),(XC-XB_+3.,42.,2.4),(XC-XB_-4.,42.7,2),(-2.2,42.7,.8)]); lb=bev(o,4.,.2,'y').translate((XB_,0,0))+bx(XF-6.5,XF+6.5,-2.5,2.5,ZF_-5.6,42.65,.15)-ext(outline([(XF-1.53,ZF_-2.05),(XF+1.53,ZF_-2.05),(XF+1.53,ZF_+2.05),(XF-1.53,ZF_+2.05)],1.3,6),9,'y'); add('long equaliser to the engine truck','forged',lb,tag='printed')
add('fulcrum gib of the long equaliser','turned',ext(outline([(-1.5,-2.),(1.5,-2.),(1.5,2.),(-1.5,2.)],1.3,6),9.5,'y'),P(XF,0,ZF_),tag='printed')
# fulcrum casting, figs 36 to 39: an arch from bar to bar with two hubs that hang down on either side of the beam. The upper middle nut stands in a closed cell between arch and ribs: a core hole through the lower wall in line with it is meant to let nut and socket in; assumed, not yet tried on the finished solids, as is the relief beside the outer upper nuts
zt_=52.1; top=[(-FI,zt_-7.7),(-16.5,zt_-7.2),(-4.,zt_),(4.,zt_),(16.5,zt_-7.2),(FI,zt_-7.7)]; q=[]
for h0,h1 in((0,1.4),(6.6,8.)): q.append(ext([(y,z-h0) for y,z in top]+[(y,z-h1) for y,z in top[::-1]],16.5,'x').translate((XF-.375,0,0)))
q+=[ext([(y,z-.5) for y,z in top]+[(y,z-7.5) for y,z in top[::-1]],1.2,'x').translate((XF-.375+e*4.1,0,0)) for e in(1,-1)]+[bx(XF-8.62,XF+7.88,min(s*FI,s*(FI-1.4)),max(s*FI,s*(FI-1.4)),34.8,46.6,.15) for s in(1,-1)]+[bx(XF-8.62,XF+7.88,min(s*2.75,s*4.),max(s*2.75,s*4.),31.6,zt_-7.,.1) for s in(1,-1)]+[bx(XF-8.62,XF+7.88,min(s*2.75,s*5.3),max(s*2.75,s*5.3),30.5,31.8,.1) for s in(1,-1)]
q=U(*q)-(ext(outline([(XF-1.53,ZF_-2.05),(XF+1.53,ZF_-2.05),(XF+1.53,ZF_+2.05),(XF-1.53,ZF_+2.05)],1.3,6),12,'y'))-bx(XF-20,XF+20,-2.74,2.74,20,zt_-8.0,0)-seats(1.125,[(153.5+e,z) for e in(-6.75,0,6.75) for z in(37.,43.)],18,1.4)-U(*[bx(x0,x1,min(s*15.3,s*16.604),max(s*15.3,s*16.604),42.,44.,0) for x0,x1 in((XF-9,146.75),(160.25,XF+9)) for s in(1,-1)],*[cyl(2.75,11.3,'y',c=0,at=(153.5,s*10.954,43.)) for s in(1,-1)]); add('fulcrum casting of the long equaliser','cast',q,tag='printed'); through('fulcrum casting bolt',1.125,[(153.5+e,z) for e in(-6.75,0,6.75) for z in(37.,43.)],18,1.4,24)
add('strap under the long equaliser','steel',bx(-8.25,8.25,-5.25,5.25,-.75,0,.08),P(XF-.375,0,30.48)); S.bolts('strap bolt',.75,[P(XF-.375+x,y,29.73,180) for x in(-7,-2.4,2.4,7) for y in(-4.65,4.65)],1.9,nuts=False)
if __name__=='__main__': S.save()
