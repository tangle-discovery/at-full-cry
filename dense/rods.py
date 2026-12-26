"""rods: main rods, side rods, knuckle joints, crossheads, guides, guide yoke. Right side built, left mirrored.
Printed: Railway Age Gazette Mech. Ed. (Railway Mechanical Engineer) March 1915 p114 figs 10, 11 and p115 fig 12 (crosshead, main rod, side rods of the K4s); Engineering, 1 Sept 1916, plate XXII figs 105 to 110 (guides, stirrup and guide yoke of the K4s);
 15 Sept 1916 p. 244 figs 151 to 158 (crosshead, its key and wrist pin).
JOINTS
 main pin (drivers): 8 in journal y -40.5 to -47.5 (main rod, brass 6 31/32), 9 in journal y -34.5 to -40.5 (side rod, bush 5 31/32): 1/32 side play on each, as the print gives it. The return crank (valvegear) at y=-48 is the collar.
 front and rear pins (drivers): 6 in journal y -34.98 to -39.73 (4 3/4 long, bush 4 23/32 at -35.0 to -39.72); collar, screws and lock wire are made by drivers.
 union link (valvegear) rides on the wrist pin's own outer end, centre y=-52: the K4s print has no separate union arm.
 piston rod (cylinders): taper end 4.625 to 5.19 dia, x 6.6 to 16.4 from the wrist pin. Its key slot is 4 x 1.375, tilted 30 deg, x 9.88 to 13.88; key and safety pin are here.
 guides: top bar x 103.25 to 161.125, 12 wide, one piece with its rib; two lower strips with a slot of 6 in between them; front bolts at x 159.5 through a lug of the back cylinder cover (cylinders).
 yoke: middle x 125.5, two castings joined on the centre line. Foot on the frame's outer face |y| 24.02, x 114.75 to 136.25, six bolts a side: z 47 at x 116.4, 121, 130, 134.4 and z 43.75 at x 121, 130. Its bottom plate lies on the frame at z 51 and on the frame's cross casting, whose bolts come up at x 122.25 and 128.75, |y| 2.6, 6.6, 10.7, 14.9 (frame).
 waist sheet (frame) bolts to the yoke's back face x 123.5, |y| 12.4 to 32.6, z 61.45 to 64.9.
 tread below the crosshead: strap 2 in wide bolted to the frame's outer face y=-24 at x 144.62, between the brake hanger's bolt and the bolts of the equaliser's fulcrum casting; two .875 bolts at z 41.0 and 44.2; tread x 136 to 149, y -36.5 to -42.5, z 26.6 to 27.1.
SIZES AND THEIR SOURCES (inches). M15 = Railway Age Gazette, Mechanical Edition, March 1915, p114 figs 10, 11 and p115 fig 12. J14 = the same, July 1914, photograph of No. 1737, p343. LD = Locomotive Dictionary 1916.
 M15 figs 11 and 12 read again figure by figure, December: MOTION.md, 'The rods against their sheets', lists every one. The crown of each side rod eye and the main rod's cup had been misread.
 printed, M15: main rod 8 1/4 deep at the back, 7 3/4 at the front, flanges 3 5/8 wide, 1 3/8 and 1 1/8 thick, web 7/16; main pin 8 x 6 31/32; wrist pin 5 1/2. Side rod 7 deep, 3 1/2 wide, flange 3/4, web 3/8; end pins 6 x 4 23/32,
  main bush 9 x 5 31/32 (LD fig. 885, p. 440; pins there 9 x 6 and 6 x 4 3/4); eyes 11, 14 3/4 and 13 dia, knuckle bush 8 1/2, 4 wide; knuckle slot 2 to 2 1/16, tongue 2 to 1 15/16, pin 7 11/32 at the large end. Crosshead one steel casting: shoe 24 x 12 x 1 3/8, body 10 1/2 wide, cheeks 1 5/8 and bosses 1/2 more, 1 1/8 before the pin, mouth 5 1/2, neck 16 3/8 long, 8 1/2 dia, collar 11 x 3.
 scaled: tread and strap below the crosshead (J14; the strap stands 2 in forward of the photograph's place to clear bolts on the frame).
 assumed: running clearances; how the main brass is split; guide liners, corners and cores of the yoke, splice plates; how the hollow plug is held; grease plugs, springs and
  charge; oil cups; dust cap; bolts, nuts and split pins where M15 gives no size; places of the stamped marks; all oil.
"""
from kit import *
import kit, layout as L
S=Sub('rods'); J=L.J; R_=J['rods_K4s']; X_=J['crosshead_K4s']          # M15 fig. 12 read again on a large scan: both knuckle eyes 6 1/2 R, 2 1/4 of metal round the bush: bush 8 1/2 outside (12 1/2 and 8 3/4 were misread)
hexs=kit._hex; ID=np.eye(4)
def U(*a): return M.batch_boolean(list(a),m3.OpType.Add)
def hnut(af,h,d,k=6): return hexs(af,h,k=k)-cyl(d+.02,4*h+4,c=0,n=32)
def cy(d,y0,y1,x=0,z=0,c=None,n=None): return cyl(d,abs(y1-y0),'y',c,n).translate((x,(y0+y1)/2,z))
def arc(cx,cy,r,a0,a1,n=8): return [(cx+r*math.cos(t),cy+r*math.sin(t)) for t in np.radians(np.linspace(a0,a1,n))]
# ------------------------------------------------ solids with true sloped edges
def bev(poly,h,axis='z',c=.25):
    "plate of thickness h cut to an outline, every edge planed off at 45 degrees by c"
    p=np.array(poly,float); q=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1e-4]]; p=q if np.linalg.norm(q[0]-q[-1])>1e-4 else q[:-1]
    if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])<0: p=p[::-1]
    e=np.roll(p,-1,0)-p; e/=np.linalg.norm(e,axis=1)[:,None]; m=np.c_[-e[:,1],e[:,0]]; k=np.roll(m,1,0)+m; k/=np.maximum(np.sum(k*m,1),.35)[:,None]; b=p+c*k; n=len(p)
    V=np.vstack([np.c_[b,np.full(n,-h/2)],np.c_[p,np.full(n,-h/2+c)],np.c_[p,np.full(n,h/2-c)],np.c_[b,np.full(n,h/2)]]); F=[]
    for r in range(3):
        for i in range(n): j=(i+1)%n; F+=[(r*n+i,r*n+j,r*n+n+j),(r*n+i,r*n+n+j,r*n+n+i)]
    t=np.array(m3.triangulate([b.tolist()])); F+=[tuple(3*n+v for v in q) for q in t]+[tuple(q[::-1]) for q in t]; a=M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=np.array(F,np.uint32)))
    if a.is_empty(): print('  bev failed, plain plate used',a.status()); a=ext(poly,h,'z')
    return a if axis=='z' else a.transform([[1,0,0,0],[0,0,-1,0],[0,1,0,0]]) if axis=='y' else a.transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])
def erode(X,x,t,c):
    "inset of the profile (x,t) by a rolling ball of radius c, at stations X"
    f=lambda q: np.interp(q,x,t,left=0,right=0); d=np.linspace(-1,1,17)*np.asarray(c)[:,None]; return np.maximum(np.min(f(X[:,None]+d)-np.sqrt(np.maximum(np.asarray(c)[:,None]**2-d**2,0)),axis=1),.004)
def loft(top,plan,c,step=1.6):
    "forged bar along x: half depth top [(x,z)], half width plan [(x,y)], both single valued; c = edge break, number or [(x,c)]"
    tx,tz=np.array(sorted(top,key=lambda p:p[0]),float).T; px,pw=np.array(sorted(plan,key=lambda p:p[0]),float).T; a,b=max(tx[0],px[0])+.002,min(tx[-1],px[-1])-.002
    X=np.unique(np.round(np.r_[tx,px,a,b,a+.02,b-.02],3)); X=X[(X>=a)&(X<=b)]; X=X[np.r_[True,np.diff(X)>.012]]; o=[]
    for u,v in zip(X,X[1:]): o+=list(np.linspace(u,v,max(1,int(np.ceil((v-u)/(step if v-u>4 else .6))))+1)[:-1]) if v-u<4 else [u]
    X=np.array(o+[X[-1]]); C=np.full(len(X),c) if np.isscalar(c) else np.interp(X,*np.array(c,float).T); z,w=np.interp(X,tx,tz),np.interp(X,px,pw); zi,wi=np.minimum(erode(X,tx,tz,C),z-.002),np.minimum(erode(X,px,pw,C),w-.002); n=len(X); V=[]
    for i in range(n): V+=[(X[i],s*u,q*v) for s,u,q,v in((1,w[i],-1,zi[i]),(1,w[i],1,zi[i]),(1,wi[i],1,z[i]),(-1,wi[i],1,z[i]),(-1,w[i],1,zi[i]),(-1,w[i],-1,zi[i]),(-1,wi[i],-1,z[i]),(1,wi[i],-1,z[i]))]
    F=[]
    for i in range(n-1):
        for j in range(8): p,q=i*8+j,i*8+(j+1)%8; F+=[(p,q,q+8),(p,q+8,p+8)]
    for j in range(1,7): F+=[(0,j+1,j),((n-1)*8,(n-1)*8+j,(n-1)*8+j+1)]
    s=M(m3.Mesh(vert_properties=np.array(V,np.float32),tri_verts=np.array(F,np.uint32))); s=s if s.volume()>0 else M(m3.Mesh(vert_properties=np.array(V,np.float32),tri_verts=np.array(F,np.uint32)[:,::-1]))
    if s.is_empty(): print('  loft failed',s.status())
    return s
def runout(xs,w0,w1,Rr,sg,n=16):
    "concave runout in plan: tangent to half width w0 at xs, rising to w1 in direction sg"
    a1=math.acos(1-(w1-w0)/Rr); return [(xs+sg*Rr*math.sin(a),w0+Rr*(1-math.cos(a))) for a in np.linspace(0,a1,n)]
def flute(x0,x1,h,web,hw,Rr=3.25,rc=.5,d=0.):
    "one flute on +y: cutter runout Rr in plan at both ends; d shrinks it all round (for the oily skin)"
    f=web/2+d; k=math.sqrt(Rr**2-(Rr-(hw-web/2))**2); a=math.acos(1-(hw-web/2)/Rr); x0,x1=x0+d,x1-d; A=[(x0+k-Rr*math.sin(t),f+Rr*(1-math.cos(t))) for t in np.linspace(a,0,10)]; B=[(x1-k+Rr*math.sin(t),f+Rr*(1-math.cos(t))) for t in np.linspace(0,a,10)]
    q=ext([(A[0][0],9)]+A+B+[(B[-1][0],9)],20,'z'); h-=d
    return q^ext(outline([(f,-h,rc),(9,-h,0),(9,h,0),(f,h,rc)],0,6),abs(x1-x0)+9,'x').translate(((x0+x1)/2,0,0))^ext(outline([(x0,-h),(x1,-h),(x1,h),(x0,h)],.5,6),40,'y')
def flutes(*a,**k): f=flute(*a,**k); return f+f.mirror((0,1,0))
def lips(x0,x1,h,w,c=.11): "the inner corners of the flanges broken along the open flute"; q=ext([(w-c,h),(w+.2,h+c+.2),(w+.2,h-.3),(w-c,h-.3)],x1-x0,'x').translate(((x0+x1)/2,0,0)); q=q+q.mirror((0,0,1)); return q+q.mirror((0,1,0))
cup_wall=lambda Re: rev([(0,Re-.4),(1.7,Re-.4),(1.75,Re-.02),(1.75,Re),(1.62,Re+.04),(1.54,Re+.12),(1.5,Re+.25),(1.5,Re+2.26),(1.41,Re+2.375),(0,Re+2.375)],n=48)          # figs. 11 and 12: 3 outside, 2 3/8 high, foot 3 1/2; bore 2 scaled
cup_bore=lambda Re: rev([(0,Re),(.75,Re),(.9,Re+.04),(.98,Re+.14),(1.,Re+.25),(1.,Re+2.3),(1.08,Re+2.4),(0,Re+2.4)],n=40)
def grease_cup(node,x,z,od,id_):
    "screw plug grease cup on the forged barrel whose mouth is at z: plug, lock nut, spring, follower"
    k=id_/3.; T=[P(x,0,z)]; th=[(0,-.75*k)]+[(id_/2-.02-(.07 if i%2 else 0),-.75*k+i*.125) for i in range(int(1.5*k/.125))]+[(id_/2-.1,.78*k),(0,.78*k)]
    S.pair('grease cup screw plug','steel',U(rev(th,n=28),hexs(2.0*k,.85*k).translate((0,0,.75*k))),node,T,cut=False); S.pair('grease cup lock nut','steel',hnut(id_+.75,.5,id_-.06).translate((0,0,.01)),node,T,cut=False)
    S.pair('grease cup spring','steel',coil(2.0*k,.2,3.5,.75*k,n=14).translate((0,0,-1.51*k)),node,T,cut=False); S.pair('grease cup follower','brass',cyl(id_-.12,.16).translate((0,0,-1.6*k)),node,T,cut=False)
def split_loft(up,dn,plan,c):
    "loft whose upper and lower edge differ: up and dn are half depths [(x,z)]"
    return U(loft(up,plan,c).trim_by_plane((0,0,1),0),loft(dn,plan,c).trim_by_plane((0,0,-1),0))
def oil_plug(rb,Re):
    """hollow plug that stands in the crown of an eye, solid and the hole for it. rb inside of the bush, Re from the pin's middle to the flat. Fig. 12 draws it: a head in a step under the grease cup, a shank through the eye,
    a thinner end on through the bush, a small bore from top to bottom. Hole 1 5/32 worked back from the printed stresses, 9,400 and 7,500 (40,000 lb over 1 1/2 or 1 7/8 by 4 less the hole); head 1 3/4 x 1/2, end 13/16 and bore 3/8 scaled.
    That it keeps the bush from turning is our reading, the sheet does not say it. How it is held is not on the print: ours lies loose in its hole, with the grease above it"""
    od=dict([(3,4.),(4.5,5.5)])[rb]
    pl=rev([(.1875,rb+.27),(.36,rb+.27),(.4,rb+.31),(.4,od+.02),(.573,od+.02),(.573,Re-.495),(.885,Re-.495),(.885,Re-.04),(.85,Re-.005),(.1875,Re-.005)],n=48); return pl,rev([(0,od-.3),(.578125,od-.3),(.578125,Re-.5),(.89,Re-.5),(.89,Re+.02),(0,Re+.02)],n=48)
def struck(name,mat,solid,node,marks,**k):
    """a rod with its marks struck in by hand with 3/8 in letter punches: sunk .02, bare metal, every punch a little off the line. No picture shows any mark on her: ASSUMED, and put low on the rod's end where a fitter looks and a visitor does not. marks: (text, x, y of the face, z); {S} becomes R or L, so that the two sides are two solids of one name"""
    for sd,pl,sg in(('R','right',-1),('L','left',1)):
        g=np.random.default_rng(1737); q=solid if sg<0 else solid.mirror((0,1,0))
        for t,x,y,z in marks:
            t=t.replace('{S}',sd); w=.36
            for n,ch in enumerate(t):
                if ch==' ': continue
                a=text(ch,.375+.0*n,.04,'helvetiker_bold',plane=pl).rotate((0,g.uniform(-5,5),0)); d=(n-(len(t)-1)/2)*w+g.uniform(-.025,.025); q=q-a.translate((x-sg*d,sg*(y+g.uniform(-.003,.004)),z+g.uniform(-.03,.03)))
        S.add(name,mat,q,np.eye(4),node+'_'+sd,**k)
# =========================================================================== MAIN ROD (origin on the wrist pin, main pin at x=-129)
def main_rod():
    N='mainrod'; b=-J['rods']['main_len']; hb,hf=R_['main_depth_back']/2,R_['main_depth_front']/2; wf=R_['main_flange_w']/2; ws,wt=2.5,2.734375; kw_=dict(cut=False,tag='printed')
    # fig. 11: both flares 3 1/2 from the flutes' ends at 6 11/16 and 10 5/8; back stub 12 3/4 deep, down to the shank by 3 1/2 R about 5 1/2 (6 11/16 less 1 3/16) and 6 R; step of 1 1/4 R at 4 5/8; front end 5 7/8 out, round by 8 R, corners 1 1/4 R, step of 2 1/2 R, below 1 in behind the key's middle, above scaled 1/4 in before it
    fr=runout(-10.625-math.sqrt(3.5**2-(3.5-wt+wf)**2),wf,wt,3.5,1); bk=runout(b+6.6875+math.sqrt(3.5**2-(3.5-ws+wf)**2),wf,ws,3.5,-1)
    def edge(e):
        q=[(5.875-8+math.sqrt(64-z*z),z,0) for z in(0,.8,1.6,2.3,3.)]; a0=math.acos(1-(4.375-hf)/2.5); m=e-2.5*math.sin(a0)
        front=outline(q+[(5.875-8+math.sqrt(64-4.375**2),4.375,1.25),(e,4.375,0)],0,9)+[(m+2.5*math.sin(a),hf+2.5*(1-math.cos(a))) for a in np.linspace(a0,0,9)[1:]]
        d=9.5; X=b+5.5+math.sqrt(d*d-(hb+6-2.875)**2); a1=math.atan2(X-b-5.5,hb+6-2.875); back=[(X-6*math.sin(a),hb+6-6*math.cos(a)) for a in np.linspace(0,a1,11)]+[(b+5.5+3.5*math.sin(a),2.875+3.5*math.cos(a)) for a in np.linspace(a1,0,9)[1:]]+[(b-3.375-1.25*math.sin(a),7.625-1.25*math.cos(a)) for a in np.linspace(0,PI/2,9)]
        return front+back+[(b-4.645,7.75),(b-11.875,7.75),(b-12.005,7.625)]
    up,dn=edge(-8.),edge(-9.25)
    plan=[(5.875,wt-.25),(5.62,wt)]+fr+bk+[(b-9.5,ws)]+arc(b-9.5,0,2.5,90,179,16)[1:]+[(b-12.005,.01)]
    env=split_loft(up,dn,plan,[(b-13,.12),(b+6,.12),(-9,.12),(-6,.25),(7,.25)]); env=U(env,ext(up+[(x,-z) for x,z in dn[::-1]],2*wt,'y',c=.25)^box(4,20,30,0).translate((5.5,0,0)))          # front end: see disc() in side_rods()
    fl=lambda d=0: flutes(b+6.6875,-10.625,2.75,R_['main_web'],2.5,d=d); F=fl(); cupz=8.75
    jaw=U(ext(outline([(b-20,-4.5),(b-5.125,-4.5),(b-5.125,-4.375),(b+5,-4.375,1.),(b+5,4.375,1.),(b-5.125,4.375),(b-5.125,4.5),(b-20,4.5)],0,6),20,'y'))
    # cup: 3 outside for grease (4 is the oil cup's), 2 3/8 high; hole through the crown 1/2, scaled
    body=U(env-F-lips(b+9.2,-12.9,2.75,wf)-jaw,cup_wall(6.375).translate((b,0,0)))-cup_bore(6.375).translate((b,0,0))-cyl(.5,4,n=16).translate((b,0,5.5))
    wedge=bev([(b-6.125,11.95),(b-6.6,12.2),(b-7.3,12.3),(b-8.05,12.2),(b-8.55,11.95),(b-7.13,-8.35),(b-6.125,-8.35)],2.,'y',c=.16); wh=ext([(b-6.115,12.3),(b-8.58,12.3),(b-7.14,-8.35),(b-6.115,-8.35)],2.01,'y'); bx=b-9.375
    bolt=U(cyl(2.,15.5,c=.03,n=40).translate((bx,0,0)),cyl(2.9,1.35,c=.2).translate((bx,0,8.43))-box(2,4,3).translate((bx+2.0,0,8.6)),cyl(1.5,3.525,c=.15,n=32).translate((bx,0,-9.3625))); body=body-wh-cyl(2.04,40,c=0,n=40).translate((bx,0,0))
    # front stub: brass opening 7 x 6 with 1/2 in corners, slot of the wedge block, key way, set screw
    op=ext([(3.5,2.5),(3,3),(-3,3),(-3.5,2.5),(-3.5,-2.5),(-3,-3),(3,-3),(3.5,-2.5)],9,'y'); slot=ext(outline([(-3.4,2),(-6.875,2,.4),(-6.875,-2,.4),(-3.4,-2)],0,5),9,'y'); lip=ext(outline([(-3.4,2.5),(-6.9,2.5,.5),(-6.9,-2.5,.5),(-3.4,-2.5)],0,5),.376,'y')
    kp=lambda g=0: ext([(-9.25-g,-2.5),(-6.92+g,-2.5),(-6.2+g,3.55),(-9.25-g,3.55)],3+2*g,'z')^bev(outline([(-9.27-g,-1.5-g),(-6.1+g,-1.5-g),(-6.1+g,1.5+g),(-9.27-g,1.5+g)],.45,5),12 if g else 7.1,'y',c=.01 if g else .14)
    kw=kp(.01)+kp(.01).translate((0,-1,0)); body=body-op-slot-lip.translate((0,wt-.187,0))-lip.translate((0,-wt+.187,0))-kw-cyl(.7,3.,c=0,n=16).translate((-8.25,0,-2.5))-cyl(.8125,1.4,c=0,n=16).translate((-8.25,0,-3.825))-cyl(.25,4,n=12).translate((0,0,4))-rev([(0,3.6),(.62,3.9),(.62,5),(0,5)],n=20)
    struck('main rod','ground',body,N,[('1737 {S}M',b-8.75,ws,-6.15)],**kw_); S.pair('oiled skin of main rod flute','turned',(F-fl(.03))^env.scale((1,.985,1)),N,cut=False)
    # ------- back end
    S.pair('main rod filler block','turned',box(5.24,4.96,8.98,.2).translate((b-7.75,0,0))-wh-cyl(2.04,40,c=0,n=40).translate((bx,0,0))-U(*[cyl(.76,3,'y',c=0,n=16).translate((b-6.95,-2,z)) for z in(3.25,-3.25)]),N,**kw_)
    S.pair('main rod wedge','turned',wedge,N,**kw_); S.pair('main rod stub bolt','turned',bolt-cyl(.24,4,'x',n=8).translate((bx,0,-10.88)),N,**kw_); S.pair('stub bolt washer','steel',tube(3.,1.53,.375).translate((bx,0,-7.94)),N,**kw_)
    S.pair('stub bolt nut','steel',hnut(2.4,1.24,1.5),N,[P(bx,0,-9.38,rz=10)],**kw_); S.pair('stub bolt lock nut','steel',hnut(2.4,1.24,1.5),N,[P(bx,0,-10.63,rz=32)],**kw_); S.pair('stub bolt cotter','steel',cotter(.2,2.0),N,[P(bx,0,-10.88,rz=20)],cut=False)
    sc=[P(b-6.95,-2.5,z,90)@P(rz=45) for z in(3.25,-3.25)]; S.pair('wedge set screw','steel',U(box(.86,.86,.62,.07).translate((0,0,.66)),shank(.75,1.6).translate((0,0,.4))),N,sc,**kw_); S.pair('wedge set screw washer','steel',tube(1.3,.77,.3).translate((0,0,.16)),N,sc,cut=False)
    _nt=lambda s: [(s*(7.125-.875*math.cos(a)),-s*(3.25+.875*math.sin(a)),0) for a in np.linspace(.9643,0,5)]+[(s*(7.125-.875*math.cos(a)),s*(3.25+.875*math.sin(a)),0) for a in np.linspace(0,.9643,5)]          # flanges cut back 3/8 by 7/8 R
    fp=outline([(-6.625,6.37,1.37),*_nt(-1),(-6.625,-6.37,1.37),(6.625,-6.37,1.37),*_nt(1),(6.625,6.37,1.37)],0,5); fl_=bev(fp,.495,'y',c=.14); hy=R_['main_pin_l']/2
    boss=rev([(0,2.9),(5.625,2.9),(5.625,3.0),(5.533,3.048),(5.455,3.123),(5.4,3.22),(5.375,3.354),(5.375,hy-.09),(5.28,hy),(0,hy)],'y',72); solid=U(ext(outline([(-4.99,-4.36,1.),(4.99,-4.36,1.),(4.99,4.36,1.),(-4.99,4.36,1.)],0,5),5.02,'y'),fl_.translate((0,2.752,0)),fl_.translate((0,-2.752,0)),boss,boss.mirror((0,1,0)))
    br=solid-cyl(R_['main_pin_d']+.02,20,'y',c=0,n=72)-U(*[box(.625,2*hy-.75,1.,.05).translate((0,0,4.0)).rotate((0,a,0)) for a in(45,135,225,315)])-box(.25,2*hy-.75,.4,.05).translate((0,0,3.9875))-cyl(.875,2,n=24).translate((0,0,5.0))
    for nm,s in(('front',1),('back',-1)): S.pair(f'main rod {nm} brass','bronze',br^box(20,20,20,0).translate((s*10.06,0,0)),N,[P(b)],**kw_)
    lin=(br^box(.054,20,20,0).translate((-.03,0,0)))-box(2,20,8.6,0); S.pair('main brass liner','steel',lin^box(20,20,20,0).translate((0,0,10)),N,[P(b),P(b+.06)],cut=False); S.pair('main brass liner','steel',lin^box(20,20,20,0).translate((0,0,-10)),N,[P(b),P(b+.06)],cut=False); S.pair('grease stick in main brass','leather',box(.6,5.6,.46,.04).translate((0,0,4.25)),N,[P(b)@P(0,0,0,0,a) for a in(45,135,225,315)],cut=False)
    S.pair('liner behind main brass','steel',box(.11,4.9,8.6,.02),N,[P(b-5.063)],cut=False); grease_cup(N,b,cupz,3,2); S.pair('grease charge','leather',rev([(0,4.2),(.42,4.2),(.42,4.34),(.24,4.36),(.24,6.38),(.76,6.4),(.9,6.45),(.97,6.63),(.97,7.6),(0,7.6)],n=30).translate((b,0,0)),N,cut=False)
    # ------- front end
    fb=ext([(3.48,2.49),(2.99,2.98),(-2.99,2.98),(-3.48,2.49),(-3.48,-2.49),(-2.99,-2.98),(2.99,-2.98),(3.48,-2.49)],2*wt-.03,'y',c=.04)-cyl(R_['wrist_pin_d']+.02,20,'y',c=0,n=60)-cyl(.25,8,n=10)
    for nm,s in(('front',1),('back',-1)): S.pair(f'wrist pin {nm} brass','brass',fb^box(20,20,20,0).translate((s*10.05,0,0)),N,**kw_)
    S.pair('wrist brass liner','steel',box(.09,5.3,.2,.01),N,[P(0,0,2.88),P(0,0,-2.88)],cut=False)
    wb=U(ext(outline([(-3.52,1.98),(-6.6,1.98,.4),(-6.6,-1.98,.4),(-3.52,-1.98)],0,5),2*wt-.02,'y'),*[ext(outline([(-3.52,2.48),(-6.86,2.48,.5),(-6.86,-2.48,.5),(-3.52,-2.48)],0,5),.36,'y').translate((0,s*(wt-.19),0)) for s in(1,-1)])-kw; S.pair('wrist pin wedge block','steel',wb,N,**kw_)
    ky=U(kp().trim_by_plane((0,1,0),-2.35),cy(1.125,-5.95,-2.2,-8.25,0,.12))-box(.62,2.4,2,.1).translate((-8.25,.3,-1.6)); S.pair('wrist pin key','turned',ky-cyl(.2,3,'x',n=8).translate((-8.25,-5.72,0)),N,**kw_)
    dish=rev([(.62,3.42),(.62,3.75),(2.0,3.75),(2.25,3.5),(2.25,2.735),(1.88,2.735),(1.88,3.3),(1.75,3.42)],'-y',40); S.pair('wrist pin key dished washer','turned',dish,N,[P(-8.25)],**kw_)
    kn=hnut(1.8,.72,1.125); S.pair('wrist pin key nut','steel',kn,N,[P(-8.25,-3.76,0,90)],**kw_); S.pair('wrist pin key lock nut','steel',kn,N,[P(-8.25,-4.5,0,90)@P(rz=22)],**kw_); S.pair('wrist pin key cotter','steel',cotter(.16,1.6),N,[P(-8.25,-5.72,0,90)@P(rz=30)],cut=False)
    S.pair('wrist pin key set screw','steel',U(box(1.0,1.0,.75,.08).translate((0,0,1.15)),shank(.75,3.2).translate((0,0,.8))),N,[P(-8.25,0,-4.375,180)],**kw_);
    S.pair('wrist pin grease plug','brass',U(rev([(0,-.4),(.55,-.3),(.6,0),(.9,.02),(.9,.18),(0,.18)],n=20),box(.62,.62,.6,.05).translate((0,0,.42))),N,[P(0,0,4.375)],cut=False)
# =========================================================================== SIDE RODS
def eye_top(xc,Re,rb,h,s,n=9):
    "top edge of an eye from its far tip over the crown and down the fillet rb to a shank of half depth h lying toward s: [(x,z)]"
    cz=h+rb; cx=math.sqrt((Re+rb)**2-cz**2); ta=math.degrees(math.atan2(cz,cx)); a0=math.degrees(math.atan2(-cz,-cx)); return [(xc+s*Re*math.cos(t),Re*math.sin(t)) for t in np.radians(np.linspace(179,ta,40))]+[(xc+s*(cx+rb*math.cos(t)),cz+rb*math.sin(t)) for t in np.radians(np.linspace(a0,-90,n))[1:]]
def eye_flat(xc,Re,rb,h,s):
    "the same edge on the side of the cup: a flat 3 1/2 long at Re, straight flanks tangent to the round of the tip and to the fillet rb"
    cz=h+rb; cx=math.sqrt((Re+rb)**2-cz**2); c=math.hypot(1.75,Re); a=math.atan2(1.75,Re)+math.acos(Re/c); tip=[(xc-s*Re*math.sin(t),Re*math.cos(t)) for t in np.linspace(math.radians(89),a,24)]+[(xc-s*1.75,Re),(xc+s*1.75,Re)]
    u,v=1.75-cx,Re-cz; d=math.hypot(u,v)
    e=math.atan2(v,u)+math.acos(min(1,rb/d)); n=np.array((-math.cos(e),-math.sin(e)))          # flank tangent to the fillet; n points out of the metal's edge toward the fillet
    if 1.75*-n[0]+Re*-n[1]<Re and abs(1.75*n[0]+Re*n[1])<Re: a1=math.atan2(cx,cz); return tip+[(xc+s*Re*math.sin(t),Re*math.cos(t)) for t in np.linspace(a,max(a1,a+.01),6)]+eye_top(xc,Re,rb,h,s)[40:]          # it would cut into the round: the round stays, with the flank tangent to it
    t0=math.degrees(e); t0=t0-360 if t0>0 else t0; return tip+[(xc+s*(cx+rb*math.cos(t)),cz+rb*math.sin(t)) for t in np.radians(np.linspace(t0,-90,10))]
def side_rods():
    sp=J['wheels']['driver_spacing']; k=J['rods']['knuckle_from_main']; h=R_['side_depth']/2; w=R_['side_flange_w']/2; y4=R_['side_eye_w']/2; web=R_['side_web']; Rm,Re,Rk=R_['eye_main_d']/2,R_['eye_end_d']/2,R_['eye_knuckle_d']/2; ft=R_['side_flange_t']; kw_=dict(cut=False,tag='printed'); C=.25
    def bush(id_,od,fd,ln,cl,gr=6): l=2+cl; o=ln-l; return rev([(id_/2+.05,-o),(od/2-.09,-o),(od/2,-o+.09),(od/2,2.004),(fd/2-.06,2.004),(fd/2,2.06),(fd/2,l-.09),(fd/2-.09,l),(id_/2+.05,l),(id_/2,l-.05),(id_/2,-o+.05)],'y',72)-U(*[box(.4,ln-1.0,.5,.05).translate((0,l-ln/2,id_/2)).rotate((0,360/gr*i,0)) for i in range(gr)])-cyl(.8125,20,c=0,n=24).translate((0,0,10))
    gch=lambda rb,Re: rev([(0,rb+.24),(.18,rb+.24),(.18,Re),(.75,Re+.01),(.88,Re+.06),(.97,Re+.25),(.97,Re+1.2),(0,Re+1.2)],n=30); pg={r:oil_plug(r,q) for r,q in((4.5,Rm),(3,Re))}
    bm=bush(R_['side_main_d']+.04,11.,12.25,R_['side_main_l'],1.); be=bush(R_['side_pin_d']+.04,8.,8.25,R_['side_pin_l'],.5,4)          # collar cl on the inner side, as fig. 885 has it: 1/2 in, 7/32 out at the end eyes; 1 in and 31/32 at the main eye
    hole=lambda d,x=0: cy(d,-9,9,x,c=0,n=72)+rev([(d/2,1.88),(d/2+.13,2.02),(d/2+.13,3),(d/2,3)],'-y',72).translate((x,0,0))
    # ---- front rod: origin on the main crank pin, front eye at +83, tongue of the knuckle at -14.5
    N='siderod_front'; pl=[(-Rm,y4-C),(-Rm+C,y4)]+runout(7.75,w,y4,3.25,-1)+runout(sp-6.25,w,y4,3.25,1)+[(sp+Re-C,y4),(sp+Re,y4-C)]; ec=[(-99,C),(5.5,C),(8,.12),(sp-6.5,.12),(sp-4.4,C),(200,C)]          # sheet: eye 4 thick to 6 1/2 and 5 from the pins, there the flutes end too
    disc=lambda x,R,y,c: cy(2*R,-y,y,x,c=c,n=160)          # the round eye itself: where the two broken edges of loft() cross at the tip it leaves grooves up to .2 deep
    env=U(split_loft(eye_flat(0,Rm,12,h,1)+eye_flat(sp,Re,7.5,h,-1),eye_top(0,Rm,12,h,1)+eye_top(sp,Re,7.5,h,-1),pl,ec),disc(0,Rm,y4,C),disc(sp,Re,y4,C)).trim_by_plane((1,0,0),-7.125)          # flat 7 1/8 behind the main pin, where the tongue begins
    # tongue: 2 thick, from the knuckle's middle thinner to 1 15/16 at its end, corner 1/4 R; .01 a side of running clearance is ours; 3/4 R against the flat of the eye
    g=.01; tq=[(x,z) for x,z in eye_top(-k,Rk,5.5,4.5,1)+[(-8.,4.5)] if x<=-8.]+[(x,z) for x,z in eye_top(0,Rm,5.5,4.5,-1,24) if -8.<x<-1]; tong=U(loft(tq,[(-k-Rk,.75),(-k-Rk+.07,.9),(-k-Rk+.25,1.),(9,1.)],.2),disc(-k,Rk,1.,.25))^ext([(-30,-.9688+g),(-k-Rk,-.96875+g),(-k,-1+g),(9,-1+g),(9,1-g),(-k,1-g),(-k-Rk,.96875-g),(-30,.9688-g)],40,'z')
    q=[(-.75,-.1)]+[(-.75+.75*math.sin(t),.75-.75*math.cos(t)) for t in np.linspace(0,PI/2,16)]+[(.2,.75),(.2,-.1)]; fil=ext([(-7.125+x,1-g+y) for x,y in q],3.8,'z'); q2=rev([(7.375-x,1-g+y) for x,y in q][::-1],'y',160); q2=q2^box(3,9,7.4,0).translate((-6.5,0,0))-box(9,9,3.79,0).translate((-7,0,0)); fil=U(fil,q2); fil=U(fil,fil.mirror((0,1,0)))
    fl=lambda d=0: flutes(6.5,sp-5.,h-ft,web,2.0,d=d); kb=R_['knuckle_bush_od']['v']; F=fl(); cups=lambda f,*at: U(*[f(q).translate((x,0,0)) for x,q in at]); at=((0,Rm),(sp,Re)); z0,z1=Rm+2.375,Re+2.375
    body=U(env-F-lips(8.,sp-6.5,h-ft,w,.1),tong,fil,cups(cup_wall,*at))-cups(cup_bore,*at)-pg[4.5][1]-pg[3][1].translate((sp,0,0))-hole(11.)-hole(8.,sp)-cy(kb,-9,9,-k,c=0,n=72)-cyl(.25,4,n=10).translate((-k,0,5.5))-box(1.5,1.1,.4,.02).translate((-k,0,Rk))
    struck('front side rod','ground',body,N,[('1737 {S}F',sp,y4,-4.72)],**kw_); S.pair('oiled skin of side rod flute','turned',(F-fl(.03))^env.scale((1,.985,1)),N,cut=False)
    S.pair('main bush of side rod','brass',bm,N,**kw_); S.pair('end bush of side rod','brass',be,N,[P(sp)],**kw_); S.pair('grease stick in side rod bush','leather',box(.36,3.6,.2,.03),N,[P(0,0,0,0,60*i)@P(0,0,4.62) for i in range(6)]+[P(sp,0,0,0,90*i)@P(0,0,3.12) for i in range(4)],cut=False)
    PG='hollow plug under the grease cup'; S.pair(PG,'steel',pg[4.5][0],N,**kw_); S.pair(PG,'steel',pg[3][0],N,[P(sp)],**kw_); grease_cup(N,0,z0,3,2); grease_cup(N,sp,z1,3,2); [S.pair('grease charge','leather',gch(r,q),N,[P(x)],cut=False) for x,r,q in((0,4.5,Rm),(sp,3,Re))]
    S.pair('knuckle bush','bronze',tube(kb-.01,7.01,1.95,'y',c=.05,n=72)-cyl(.25,20,n=10).translate((0,0,10))-U(*[box(.35,3,.3,.03).translate((0,0,3.5)).rotate((0,a,0)) for a in(45,135,225,315)]),N,[P(-k)],cut=False)
    # ---- rear rod: origin on the knuckle pin, fork here, rear eye at -68.5
    N='siderod_rear'; D=sp-k; hg=R_['knuckle_gap']/2; pl=[(-D-Re,y4-C),(-D-Re+C,y4)]+runout(-D+6.25,w,y4,3.25,-1)+runout(-9.625,w,y4,3.25,1)+[(Rk-C,y4),(Rk,y4-C)]; ec=[(-200,C),(-D+4.4,C),(-D+6.5,.12),(-9.9,.12),(-7.6,C),(99,C)]
    env=U(split_loft(eye_flat(-D,Re,7.5,h,1)+eye_top(0,Rk,12,h,-1),eye_top(-D,Re,7.5,h,1)+eye_top(0,Rk,12,h,-1),pl,ec),disc(-D,Re,y4,C),disc(0,Rk,y4,C)); z2=Re+2.375; fl=lambda d=0: flutes(-D+5.,-8.375,h-ft,web,2.0,d=d); t=hg+31/32+1/16; r=lambda y: R_['knuckle_pin_big']/2-(t-y)/12; F=fl()
    body=U(env-F-lips(-D+6.5,-9.9,h-ft,w,.1),cup_wall(Re).translate((-D,0,0)))-cup_bore(Re).translate((-D,0,0))-pg[3][1].translate((-D,0,0))-hole(8.,-D)-ext([(-6.5,-1),(0,-1),(6.5,-hg),(9,-hg),(9,hg),(6.5,hg),(0,1),(-6.5,1)],20,'z')-cyl(2,20,c=0,n=48).translate((-6.5,0,0))-rev([(0,-4),(r(-4),-4),(r(4),4),(0,4)],'y',72)-box(.42,1.2,.5,0).translate((-r(t),hg+.6,0))
    struck('rear side rod','ground',body,N,[('1737 {S}B',-D,y4,-4.72)],**kw_); S.pair('oiled skin of side rod flute','turned',(F-fl(.03))^env.scale((1,.985,1)),N,cut=False); S.pair('end bush of side rod','brass',be,N,[P(-D)],**kw_); S.pair('grease stick in side rod bush','leather',box(.36,3.6,.2,.03),N,[P(-D,0,0,0,90*i)@P(0,0,3.12) for i in range(4)],cut=False)
    S.pair(PG,'steel',pg[3][0],N,[P(-D)],**kw_); grease_cup(N,-D,z2,3,2); S.pair('grease charge','leather',gch(3,Re),N,[P(-D)],cut=False)
    a,b,c=t-1,t-3,t-4; pin=rev([(2.5,t),(r(t)-.004,t),(r(a)-.004,a),(3.496,a),(3.496,b),(r(b)-.004,b),(r(c)-.004,c)]+[(2.125-.375*math.sin(q),c-.375+.375*math.cos(q)) for q in np.linspace(0,PI/2,7)]+[(1.75,c-2.5625),(1.625,c-2.5625),(1.625,c-3.23),(1.54,c-3.3125),(1.0,c-3.3125)]+[(1.875-.875*math.cos(q),b-1.125+.875*math.sin(q)) for q in np.linspace(0,PI/2,8)]+[(2.125+.375*math.sin(q),b+.375-.375*math.cos(q)) for q in np.linspace(0,PI/2,6)],'y',72)-cyl(.47,6,'x',n=16).translate((0,c-2.9375,0))-box(.62,1.2,.5,0).translate((-r(t)+.08,hg+.6,0))
    S.pair('knuckle pin','turned',pin,N,**kw_); S.pair('knuckle pin key','steel',box(.48,.9,.48,.03).translate((-r(t)+.1,hg+.52,0)),N,**kw_)
    yw=-hg-31/32-.004; S.pair('knuckle pin washer','turned',tube(9.,3.52,.5,'y',c=.12,n=64).translate((0,yw-.25,0))-rev([(0,yw+.1),(2.26,yw+.1),(2.26,yw-.09),(1.74,yw-.52),(0,yw-.52)],'y',64),N,**kw_); kn=hnut(5.4,.98,3.5); S.pair('knuckle pin nut','steel',kn,N,[P(0,yw-.505,0,90)@P(rz=12)],**kw_); S.pair('knuckle pin lock nut','steel',kn,N,[P(0,yw-1.49,0,90)@P(rz=41)],**kw_)
    S.pair('knuckle taper pin','turned',turn(taperpin(.492,4.2),'x').translate((0,c-2.9375,0)),N,**kw_); S.pair('knuckle dust cap','steel',cyl(4.96,.14,'y',c=.03).translate((0,t-.6,0))+box(.5,.3,.5,.05).translate((0,t-.4,0)),N,cut=False)
    S.pair('knuckle oil cup','brass',U(box(2.,1.9,.5,.05).translate((0,0,Rk+.26)),cyl(1.3,.4).translate((0,0,Rk+.62)),box(.5,.5,.35,.04).translate((0,0,Rk+.92)))-cy(2*Rk+.01,-3,3,c=0,n=96),'siderod_front',[P(-k)],**kw_)
# =========================================================================== CROSSHEAD (rides with the piston; origin on the wrist pin)
def crosshead():
    N='piston'; kw_=dict(cut=False,tag='printed'); T=X_['shoe_top']; n=X_['neck_len']; hw=X_['shoe_w']/2; hl=X_['shoe_len']/2; Rn=X_['neck_d']/2
    # one electric steel casting: shoe plate, hollow neck under it, two cheeks with bosses, round neck and collar for the piston rod
    plate=box(2*hl,2*hw-.02,1.123,.1).translate((0,0,T-.6875))          # 1 3/8 over the block tin, which is 1/8 on both faces: 1 1/8 of steel
    web=ext(outline([(-hl,T-1.2),(-hl,7.65,.3),(-7.4,7.2,4.5),(-4.55,4.3,2.5),(-4.7,3.2,0),(7.3,3.2,0),(7.37,5.2,2.5),(9.1,7.25,2.0),(hl,7.65,.3),(hl,T-1.2)],0,9),12,'y')
    q_=[(2.865,T-1.2),(2.865,7.87,0),(2.95,7.7,0),(3.85,4.7,.75),(4.75,4.33,0),(4.75,3.0)]; out=ext(outline([(-u,*v) for u,*v in q_]+q_[::-1],0,6),30,'x'); q_=[(2.21,T-1.25,.5),(2.25,7.7,0),(2.89,5.7,0),(3.1,4.8,0),(3.12,2.9)]; inn=ext(outline([(-u,*v) for u,*v in q_]+q_[::-1],0,6),2*hl-1.,'x')
    web=(web^out)-inn; web=web+(U(*[box(.5,5.7,3.2,.05).translate((x,0,7.8)) for x in(-3.75,3.75)],*[box(2.0,5.9,.5,.12).translate((x,0,6.25)) for x in(-3.75,3.75)])^out)
    ck=bev(outline([(-5.5,0,0)]+arc(0,0,5.5,180,128,8)[1:]+[(-4.7,4.45,1.0),(-3.9,4.7,0),(5.7,4.7,.4),(5.7,-3.4,1.0),(4.4,-4.2,1.0),(3.2,-4.9,1.6),(2.12,-6.25,.35),(-2.12,-6.25,.35),(-3.0,-5.0,1.6)]+arc(0,0,5.5,232,180,8)[1:-1],0,6),1.625,'y',c=.22); bs=rev([(0,2.75),(4.375,2.75),(4.375,5.02),(4.15,5.25),(0,5.25)],'y',72)+rev([(4.3,4.85),(4.95,4.85),(4.62,4.95),(4.42,5.2),(4.3,5.2)],'y',72)
    body=U(plate,web,*[q for s in(1,-1) for q in(ck.translate((0,s*3.9375,0)),bs if s>0 else bs.mirror((0,1,0)))],box(4.24,6.6,.95,.1).translate((0,0,-5.75)),rev([(0,6.375),(Rn,6.375),(Rn,n-3.75),(Rn+.16,n-3.35),(Rn+.55,n-3.05),(5.2,n-3),(5.5,n-2.7),(5.5,n-.3),(5.2,n),(0,n)],'x',84),box(2.1,8.5,8.6,.25).translate((6.4,0,0)))
    r=lambda y: (6.125-(5.25-y)/12)/2
    # pocket in front of the wrist pin: ends 6 3/8 from the pin over its whole width, corners round in plan, about 1/2 (drawn without a figure, scaled at 66 pixels to the inch: March 1915, p. 114, fig. 10)
    rg=rev([(3.0,2.75),(4.375,2.75),(4.375,3.3),(3.0,3.3)],'y',72); plan_=ext(outline([(-9,-3.12),(6.375,-3.12,.5),(6.375,3.12,.5),(-9,3.12)],0,6),30,'z'); body=body-(U(ext(outline([(-8,-5.2),(3.2,-5.2,1.2),(6.375,-3.9,1.0),(6.375,4.3,1.0),(4.4,5.95,.8),(-8,5.95)],0,6),5.5,'y'),ext(outline([(-8,-5.0),(6.375,-3.75,.9),(6.375,4.3,1.0),(4.4,5.9,.8),(-8,5.9)],0,5),6.24,'y'))^plan_)+rg+rg.mirror((0,1,0))
    body=body-rev([(0,6),(r(6),6),(r(-6),-6),(0,-6)],'y',72)-box(.89,2.52,1.2,.02).translate((0,4.0,2.92))-rev([(0,n-9),(2.3125,n-9),(2.594,n+.01),(2.75,n+.2),(0,n+.2)],'x',72)-cyl(2.375,4,'x',c=0).translate((7.4,0,0))
    ky=ext(outline([(-2.0,-.6875),(2.0,-.6875),(2.0,.6875),(-2.0,.6875)],.68,6),12.75,'y')^ext(outline([(-1.6,-6.375,0),(1.6,-6.375,0),(1.85,-6.125,0),(2.0,-5.9,0),(2.0,5.9,0),(1.85,6.125,0),(1.6,6.375,0),(-1.35,6.375,0),(-1.6,6.125,0),(-1.62,5.9,0),(-2.0,-5.9,0),(-1.85,-6.125,0)],0),4,'z')
    KT=P(n-4.515,0,0)@P(rx=30); slot=ext(outline([(-2.03,-.71,.69),(2.02,-.71,.69),(2.02,.71,.69),(-2.03,.71,.69)],0,6),16,'y'); body=body-slot.transform(KT[:3].tolist())
    capb=[(3.42*math.cos(a),3.42*math.sin(a)) for a in np.radians((0,180,270))]; body=body-U(*[cy(.54,4.0,6,x,z,c=0,n=14) for x,z in capb]+[cyl(.89,1.75,c=0,n=16).translate((x,y,T)) for x in(-10.75,10.75) for y in(-4.5,4.5)])
    body=body-U(*[cy(.26,s*2.3,s*3.,-11.25+3.75*i,8.28,c=0,n=10) for i in range(7) for s in(1,-1)])
    S.pair('crosshead body','cast',body,N,**kw_)
    # ------- block tin on the shoe: top face with oil grooves, two lower faces, the edges
    g=[ext([(-.16,.02),(.16,.02),(0,-.1)],12.4,'y').translate((x,0,T)) for x in(-9.5,0,9.5)]+[ext([(-.16,.02),(.16,.02),(0,-.1)],24.4,'x').translate((0,y,T)) for y in(-5.25,0,5.25)]; hs=U(*[cyl(.3,2,c=0,n=12).translate((x,y,T)) for x in(-10.75,10.75) for y in(-4.5,4.5)])
    S.pair('crosshead shoe tin, top face','ground',box(2*hl-.04,2*hw-.04,.125,.02).translate((0,0,T-.0625))-U(*g)-hs,N,**kw_)
    lf=box(2*hl-.04,2.97,.124,.02).translate((0,4.495,T-1.3125)); S.pair('crosshead shoe tin, lower face','ground',lf-U(*[ext([(-.14,-.02),(.14,-.02),(0,.08)],3,'y').translate((x,4.5,T-1.375)) for x in(-9.5,0,9.5)]),N,[ID,mir(ID)],**kw_)
    S.pair('crosshead web tin','ground',box(2*hl-.5,.124,1.23,.02).translate((0,2.93,8.505))-U(*[cy(.52,2,4,-11.25+3.75*i,8.28,c=0,n=14) for i in range(7)]),N,[ID,mir(ID)],cut=False); S.pair('tin anchor in shoe','steel',cyl(.87,.74,n=16).translate((0,0,T-.5)),N,[P(x,y,0) for x in(-10.75,10.75) for y in(-4.5,4.5)],**kw_)          # web tin: keeps the shoe sideways between the lower bars, 6 apart
    S.pair('oil hole plug in crosshead neck','brass',U(cyl(.5,.12,'y',n=14).translate((0,2.9,0)),cyl(.25,.5,'y',n=10).translate((0,2.65,0))),N,[P(-11.25+3.75*i,0,8.28) for i in range(7)]+[P(-11.25+3.75*i,0,8.28,0,0,180) for i in range(7)],**kw_)
    # ------- wrist pin, printed whole: large end inboard, 5 1/2 journal, taper fit, 2 in neck for the union link, castle nut
    pin=rev([(1.75,5.25),(r(5.25)-.08,5.25),(r(5.2)-.003,5.17),(r(2.75)-.003,2.75),(2.75,2.75),(2.75,-2.7),(r(-2.75)-.003,-2.76),(r(-5.25)-.003,-5.2),(r(-5.25)-.1,-5.25),(1.16,-5.25),(1.0,-5.41),(1.0,-8.56),(.75,-8.56),(.75,-9.8),(.62,-9.9375),(.25,-9.9375),(.25,-4.6),(1.75,-3.8)],'y',72)
    pin=pin-cy(.375,-5.6,1.7,0,2.25,c=0,n=12)-U(*[cyl(.25,2,n=10).translate((0,y,2.6)) for y in(1.0,-1.75)])-box(.89,2.5,1.1,.02).translate((0,4.0,2.95))-cyl(.22,3,'x',n=8).translate((0,-9.66,0)); S.pair('wrist pin','ground',pin,N,**kw_)
    S.pair('wrist pin key fast in crosshead','steel',box(.87,2.4,.9,.05).translate((0,4.04,2.86)),N,**kw_); S.pair('wrist pin oil passage plug','brass',cyl(.42,.33,'y',n=14).translate((0,-5.21,2.25)),N,**kw_)
    S.pair('wrist pin washer','steel',tube(3.25,1.53,.25,'y',c=.05).translate((0,-8.67,0)),N,**kw_); nt=U(hnut(2.4,.72,1.5),cyl(2.15,.35,c=.04).translate((0,0,.89))-cyl(1.52,3,c=0,n=72))-U(*[box(3,.3,.42,0).rotate((0,0,60*i)).translate((0,0,.88)) for i in range(3)]); S.pair('wrist pin castle nut','steel',nt,N,[P(0,-8.8,0,90)@P(rz=8)],**kw_)
    S.pair('wrist pin split pin','steel',cotter(.2,2.3),N,[P(0,-9.66,0,90)@P(rz=98)],cut=False)
    S.pair('union link sleeve on wrist pin','turned',U(tube(3.7,2.05,1.11,'y',c=.08,n=72).translate((0,-5.825,0)),tube(2.72,2.05,2.17,'y',c=.05,n=72).translate((0,-7.455,0)))-rev([(0,-5.2),(1.22,-5.2),(1.02,-5.45),(0,-5.45)],'y',72),N,cut=False)
    S.pair('wrist pin retaining plate','turned',tube(8.2,3.6,.3,'y',c=.06,n=64).translate((0,5.41,0))-U(*[cy(.68,4,7,x,z,c=0,n=14) for x,z in capb]),N,cut=False); S.pair('wrist pin retaining bolt','steel',head(.625)+shank(.625,1.6),N,[P(x,5.565,z,-90) for x,z in capb],cut=False)
    S.pair('wrist pin dust cap','steel',turn(dome(3.56,.45),'y').translate((0,5.3,0))+cyl(3.44,.5,'y').translate((0,5.08,0)),N,cut=False); S.pair('locking wire','steel',U(*[pipe([(x,5.86,z) for x,z in(capb[i],capb[(i+1)%3])],.09,0,6) for i in(1,2)]),N,cut=False)
    # ------- piston rod key, tilted 30 degrees, with its safety pin
    S.pair('piston rod key','turned',ky-cyl(.3,4,c=0,n=10).translate((.55,-5.62,0)),N,[KT],**kw_); S.pair('piston rod key safety pin','steel',taperpin(.3,2.3),N,[KT@P(.55,-5.62,0)],**kw_)
# =========================================================================== GUIDES (stand still; engine frame, right side drawn, mirrored)
# Engineering, 1 Sept 1916, plate XXII figs 105 to 110, this class. Printed: top bar 4 ft 9 7/8 in long and 12 wide, 2 7/8 thick with a rib 5 1/2 wide and 1 1/2 high; its back end 25 3/4 behind the middle of the crosshead's travel, its front bolts 2 ft 0 1/2 in behind the middle of the cylinder;
# guide space 1 3/8, its floor 9 1/8 above the middle of the cylinder (fig. 108), so the top bar's face stands 10 1/2 above it; both bars are cut back 1/2 (scaled) over the last 6 3/8 for the tongue of the cylinder cover;
# side bars 6 in apart, deeper in the middle; a stirrup 1 thick, 3 wide and 14 1/2 over all round the back end, which holds the side bars and would catch the main rod; yoke 5 ft 0 1/2 in (sheet face) less 2 in behind the cylinder. Scaled: bevel and depth of the side bars, bosses. Assumed: bolt heads, liners, oil cups.
def guides():
    kw_=dict(both=True,cut=False,tag='printed'); y0=-L.Y_MAINROD; Z=41+X_['shoe_top']+.015; x0,x1,xc=103.25,161.125,125.5; zb=Z-X_['shoe_t']-.03; RF=x1-6.375; rel=lambda s: ext(outline([(RF,-s*1),(RF,s*.5,.4),(x1+1,s*.5),(x1+1,-s*1)][::s],0,5),13,'y'); bx=lambda a,b,c,d,e,f,r=.06: box(b-a,d-c,f-e,r,((a+b)/2,(c+d)/2,(e+f)/2)); zc=lambda d,x,y,z_0,z_1: cyl(d,z_1-z_0,c=0).translate((x,y,(z_0+z_1)/2)); cup=lambda x: Z+float(np.interp(x,[x0+4.5,121.5,135.25,x1-4.5],[3.1,4.375,4.375,3.1]))
    bb=[(x0+2.,s*4.) for s in(1,-1)]; fb=[(x1-1.625,s*4.75) for s in(1,-1)]; yb=[xc-1.875,xc+1.875]; oc=[xc-12.5,xc+12.5]
    top=bx(x0,x1,-6.,6.,Z,Z+2.875,.12)+ext(outline([(x0+4.5,Z+2.7),(x1-4.5,Z+2.7),(x1-4.5,Z+3.1,.2),(135.25,Z+4.375,1),(121.5,Z+4.375,1),(x0+4.5,Z+3.1,.2)]),5.5,'y',c=.2)
    grv=[ext([(-.15,-.02),(.15,-.02),(0,.11)],x1-x0-14,'x').translate(((x0+x1)/2,y,Z)) for y in(-3.6,3.6)]+[ext([(-.15,-.02),(.15,-.02),(0,.11)],10,'y').transform(P(x,0,Z,rz=a)[:3].tolist()) for x,a in((113,28),(119,-28),(132,28),(138,-28))]
    top=top-rel(1).translate((0,0,Z))-U(*grv,*[zc(1.27,x,y,Z-1,Z+5) for x,y in bb],*[zc(2.1,x,y,Z-1,Z+.85) for x,y in bb],*[zc(1.53,x,y,Z-1,Z+5) for x,y in fb],*[zc(1.77,x,0,Z-1,Z+6) for x in yb],*[zc(2.8,x,0,Z-1,Z+1.12) for x in yb],*[zc(.4,x,0,Z-1,Z+6) for x in oc+[xc+7]],*[zc(1.06,x,0,cup(x)-.01,Z+6) for x in oc])          # the cups stand on flat seats cut in the slope
    S.add('upper guide bar','ground',top,[P(0,y0)],**kw_)
    prof=[(x0,zb),(x0,zb-2.875),(x0+4.5,zb-2.875),(xc-5,zb-3.9),(xc+7,zb-3.9),(x1-6.4,zb-2.875),(x1,zb-2.875),(x1,zb)]; sec=[(-6.,zb),(-6.,zb-4),(-3.85,zb-4),(-3.05,zb-1.45),(-3.05,zb)]
    # behind, the bevel runs through to the end: a square end there was struck by the crosshead at the back dead centre
    bar=ext(sec,x1-x0,'x').translate(((x0+x1)/2,0,0))+bx(x1-4.5,x1,-6,-3.05,zb-2.875,zb,0); bar=bar^ext(prof[::-1],40,'y',c=0); sz_=48.5
    bar=bar-rel(-1).translate((0,0,zb))-U(*[ext([(-.13,.02),(.13,.02),(0,-.1)],3.2,'y').translate((x,-4.5,zb)) for x in np.arange(108,154,6.5)],zc(1.53,fb[1][0],-4.75,zb-5,zb+1),cy(1.15,-7,0,x0+2.,sz_,c=0),cy(1.95,-4.15,-2,x0+2.,sz_,c=0)); S.add('lower guide bar','ground',bar,[P(0,y0),P(0,y0)@mir(ID)],**kw_)
    # front end: top bar and side bars clamp the lug of the back cylinder cover
    S.add('guide liner','brass',bx(-2.2,2.2,-5.95,-3.1,-.03,.03,0)-cyl(1.54,1,c=0).translate((x1-1.625-(x1-2.3),-4.75,0)),[P(x1-2.3,y0,z)@(ID if s<0 else mir(ID)) for s in(1,-1) for z in(zb-.5+.035,Z+.5-.035)],both=True,cut=False)
    lg=Z+2.875-(zb-2.875); S.add('front guide bolt','turned',head(1.5).scale((1,1,.86))+shank(1.5,lg+2.0),[P(x,y0+y,zb-2.875,180) for x,y in fb],**kw_); S.add('front guide bolt castle nut','turned',castle(1.5),[P(x,y0+y,Z+2.875) for x,y in fb],**kw_); S.add('front guide bolt split pin','steel',cotter(.2,2.4),[P(x,y0+y,Z+2.875+1.3,rz=30) for x,y in fb],**kw_)
    # stirrup round the back end, PRINTED 14 1/2 over all and 1 thick: 12 1/2 inside, so the 12 in shoe of the crosshead has 1/4 to a side. A crosshead with its whole 5/16 of lawful play worn on one face reaches it. That is the print's, and stands; do not widen it
    xs=x0+2.; zt=Z+2.875; st=ext(outline([(-2.95,zt+.01),(-2.95,zt+1.01,.2),(-7.25,zt+1.01,.9),(-7.25,32.2,2.0),(7.25,32.2,2.0),(7.25,zt+1.01,.9),(2.95,zt+1.01,.2),(2.95,zt+.01),(6.25,zt+.01),(6.25,33.2,1.2),(-6.25,33.2,1.2),(-6.25,zt+.01)],0,6),3.,'x',c=.06).translate((xs,0,0))
    st=st-U(*[zc(1.27,x,y,zt-1,zt+3) for x,y in bb],*[cy(1.15,s*5,s*9,xs,sz_,c=0) for s in(1,-1)]); S.add('main rod safety stirrup','forged',st,[P(0,y0)],**kw_)
    S.add('stirrup bolt','turned',cyl(2.05,.75,c=.04).translate((0,0,.425))+cyl(1.25,zt+1.01-Z+1.6,c=.08).translate((0,0,.4+(zt+1.01-Z+1.6)/2)),[P(x,y0+y,Z) for x,y in bb],**kw_); S.add('stirrup bolt castle nut','turned',castle(1.25),[P(x,y0+y,zt+1.02) for x,y in bb],**kw_); S.add('stirrup bolt split pin','steel',cotter(.17,2.),[P(x,y0+y,zt+1.02+1.08,rz=20) for x,y in bb],**kw_)
    for s in(1,-1):
        F=face(xs,y0+s*4.1,sz_,(0,s,0)); S.add('side bar bolt','turned',cyl(1.9,.5,c=.04).translate((0,0,-.25))+cyl(1.125,4.75,c=.08).translate((0,0,2.2)),[F],**kw_); S.add('side bar packing','steel',tube(2.2,1.15,.235).translate((0,0,2.025)),[F],**kw_); G_=F@P(0,0,3.16); S.add('side bar bolt castle nut','turned',castle(1.125),[G_],**kw_); S.add('side bar bolt split pin','steel',cotter(.16,1.9),[G_@P(0,0,.97,rz=30)],**kw_)
    for x in oc: S.kit(oilcup(.9),[P(x,y0,cup(x)-.01)],'guide',both=True,cut=False)
    S.kit(oilcup(.6),[P(xc+7,y0,Z+4.375)],'guide middle',both=True,cut=False)
    yoke(y0,Z,xc,yb,bx,zc)
def yoke(y0,Z,xc,yb,bx,zc):
    "two steel castings joined by plates on the centre line; web upright in the middle, flanges 4 wide; a foot down the outer face of each frame; at each end a post whose two long bolts lift the guide against it"
    kw_=dict(both=True,cut=False,tag='printed'); T=64.875; zs=Z+4.375+.125; yo=-y0; half=lambda a: ext(a,1.,'x',c=.05).translate((xc,0,0)); fl=lambda q: ext(q,4.,'x',c=.08).translate((xc,0,0)); n=lambda q: [(-y,z) for y,z in q][::-1]
    web=half(n(outline([(.01,51.9,0),(24.3,51.9,0),(43.4,57.6,0),(43.4,T,0),(.01,T,0)])))-ext(n(outline([(6.2,58.3),(11.3,58.3),(11.3,63.3),(6.2,63.3)],.7)),9,'x').translate((xc,0,0))-ext(n(outline([(29.6,56.6),(33.,57.2),(39.4,60.0),(39.4,61.6),(29.6,61.6)],.9)),9,'x').translate((xc,0,0))
    foot=ext(outline([(-10.75,51.9,.3),(-10.75,45.4,.6),(-5.6,42.25,.8),(5.6,42.25,.8),(10.75,45.4,.6),(10.75,51.9,.3),(4.6,54.0,5),(2.,59.5,3),(2.,62.),(-2.,62.),(-2.,59.5,3),(-4.6,54.0,5)]),1.25,'y',c=.1).translate((xc,-24.645,0))
    pt=n(outline([(.01,-5.),(.01,5.),(14.,5.,10),(24.,10.6,.4),(24.,-10.6,.4),(14.,-5.,10)],0,8)); base=ext(pt if np.sum([a[0]*b[1]-b[0]*a[1] for a,b in zip(pt,pt[1:]+pt[:1])])>0 else pt[::-1],.98,'z',c=.05).transform([[0,1,0,xc],[1,0,0,0],[0,0,-1,51.5]])
    post=U(*[zc(3.7,x,y0,zs+.6,T+.1) for x in yb],bx(xc-3.75,xc+3.75,y0-2.25,y0+2.25,zs,zs+1.1,.1),bx(xc-1.9,xc+1.9,y0-1.2,y0+1.2,zs+.5,T+.1,.05))
    q=U(web,foot,base,fl(n([(5.45,T-1.),(43.4,T-1.),(43.4,T),(5.45,T)])),fl(n([(24.3,51.),(43.2,57.5),(43.2,58.6),(24.3,52.1)])),bx(xc-2.,xc-.4,-32.6,-12.4,61.45,T,.1),post)
    FB=[(xc+x,z) for x,z in((-9.1,47.),(-4.5,47.),(4.5,47.),(8.9,47.),(-4.5,43.75),(4.5,43.75))]; CB=[(4.2 if k%2==0 else 1.9,T-1.-1.75*k) for k in range(6)]
    q=q-U(*[zc(1.77,x,y0,50,70) for x in yb],*[zc(.9375,xc+a*3.85,-y,50,53) for a in(1,-1) for y in(2.6,6.6,10.7,14.9)],*[cy(1.27,-30,-20,x,z,c=0) for x,z in FB],*[cyl(1.15,6,'x',c=0).translate((xc,-y,z)) for y,z in CB]); S.add('guide yoke','cast',q,**kw_)
    pl=bx(-.5,.5,-5.35,5.35,T-10.5,T,.06)-U(*[cyl(1.15,6,'x',c=0).translate((0,s*y,z)) for y,z in CB for s in(1,-1)]); S.add('yoke splice plate','steel',pl,[P(xc+s*1.01) for s in(1,-1)],tag='scaled',cut=False)
    F=[face(xc+1.51,s*y,z,(1,0,0),11*i) for i,(y,z) in enumerate(CB) for s in(1,-1)]; S.bolts('yoke splice bolt',1.125,F,3.02,cut=False)
    for g_,X_f in((8.29,(-4.5,4.5)),(7.29,(-9.1,8.9))):          # the inner four also hold the side flange of the cross casting under the yoke (frame.py)
        ff=[face(x,-25.27,z,(0,-1,0),13*i) for i,(x,z) in enumerate(FB) if round(x-xc,2) in X_f]; S.add('yoke foot bolt','turned',head(1.25)+shank(1.25,g_+1.9),ff,**kw_); S.add('yoke foot bolt nut','steel',nut(1.25),[t@P(0,0,-g_,180) for t in ff],**kw_); S.add('yoke foot bolt split pin','steel',cotter(.17,1.9),[t@P(0,0,-g_-1.42,180) for t in ff],**kw_)
    S.add('yoke liner','steel',bx(xc-3.75,xc+3.75,y0-2.25,y0+2.25,zs-.12,zs-.005,.01)-U(*[zc(1.77,x,y0,50,70) for x in yb]),both=True,cut=False)
    ln=T+.1-Z+2.1; S.add('guide bolt','turned',cyl(2.7,1.,c=.05).translate((0,0,.6))+cyl(1.75,ln-1.,c=.1).translate((0,0,1.+(ln-1.)/2)),[P(x,y0,Z) for x in yb],**kw_); S.add('guide bolt castle nut','turned',castle(1.75),[P(x,y0,T+.11) for x in yb],**kw_); S.add('guide bolt split pin','steel',cotter(.2,2.6),[P(x,y0,T+.11+1.52,rz=90+20*i) for i,x in enumerate(yb)],**kw_)
# =========================================================================== TREAD BELOW THE CROSSHEAD (1914 photograph: a small step on a strap, middle at x=142.6, z=22)
def tread():
    k=dict(both=True,cut=False); x=142.6; xb=144.62; bz=(41.0,44.2); st=ext(outline([(-24.02,45.6),(-24.77,45.6),(-24.77,39.75,.5),(-36.4,39.75,1.6),(-36.4,26.55,.4),(-42.0,26.55),(-42.0,25.8),(-35.65,25.8,1.1),(-35.65,39.0,.9),(-24.02,39.0,1.2)],0,6),2.,'x').translate((xb,0,0))
    S.add('strap of crosshead tread','forged',st-U(*[cy(.9,-26,-22,xb,z,c=0,n=14) for z in bz]),tag='scaled',**k)
    pl=bev(outline([(-6.5,-3.0,.6),(6.5,-3.0,.6),(6.5,3.0,.6),(-6.5,3.0,.6)],0,4),.45,'z',c=.1); pl=U(pl,*[box(12.0,.22,.16,.03).translate((0,-2.4+.8*i,.28)) for i in range(7)])-U(*[cyl(1.2,1,c=0,n=20).translate((xb-x+a,b_,.725)) for a in(-.5,.5) for b_ in(-1.6,1.2)]); S.add('crosshead tread','cast',pl,[P(x,-39.55,26.785)],tag='scaled',**k)
    S.add('tread strap bolt','steel',head(.875)+shank(.875,2.4),[P(xb,-24.78,z,90)@P(rz=9*z) for z in bz],**k); S.bolts('tread bolt',.5,[P(xb+a,-39.55+b_,25.79,180) for a in(-.5,.5) for b_ in(-1.6,1.2)],1.24,both=True,cut=False)
# =========================================================================== OIL
def oil():
    "brown oil: a thin film creeping out of each joint, short streaks thrown outward by the turning, drops hanging from the lowest edges"
    g=np.random.default_rng(1737)
    def film(r0,r1,n=60,h=.012,wob=.35): a=np.linspace(0,2*PI,n,endpoint=False); w=sum(g.uniform(.2,1)*np.sin(k*a+g.uniform(0,6)) for k in(1,2,3,5,8))/2.2; q=[((r1+wob*v)*math.cos(t),(r1+wob*v)*math.sin(t)) for t,v in zip(a,w)]; return ext(q,h,'y')-cyl(2*r0,1,'y',c=0,n=48)
    def thrown(r0,r1,n,keep,h=.014):
        o=[]
        for _ in range(n*6):
            a=g.uniform(0,2*PI); q=r0+(r1-r0)*g.beta(1.1,2.4); l=g.uniform(.1,.9)*(.4+.6*g.random()); w=g.uniform(.012,.035); c,s_=math.cos(a),math.sin(a); x,z=q*c,q*s_
            if keep(x+l*c,z+l*s_) and keep(x,z): o.append(ext([(x+(u*c-v*s_),z+(u*s_+v*c)) for u,v in((0,0),(.3*l,.6*w),(.85*l,w),(l,.5*w),(l,-.5*w),(.85*l,-w),(.3*l,-.6*w))],h,'y'))
            if len(o)>=n: break
        return U(*o)
    drop=rev([(0,.02),(.05,0),(.07,-.1),(.13,-.24),(.13,-.32),(.08,-.4),(0,-.42)],n=12); kw_=dict(cut=False); b=-J['rods']['main_len']; D=J['wheels']['driver_spacing']; k=J['rods']['knuckle_from_main']; lim=lambda x,z: abs(x)<6.0 and abs(z)<5.9
    S.pair('oil film on main brass','leather',film(4.05,4.4,wob=.22),'mainrod',[P(b,-3.492)],**kw_); S.pair('oil thrown on main brass','leather',thrown(5.5,8.5,24,lim),'mainrod',[P(b,-3.006)],**kw_)
    S.pair('oil thrown on main rod stub','leather',thrown(6.8,12.5,30,lambda x,z: ((-11.0<x<-6.7 and not abs(abs(z)-3.25)<.7) or(-11<x<-5 and 4.7<abs(z)<7.4)) and abs(z)<7.4 and not abs(abs(z)-4.5)<.15),'mainrod',[P(b,-2.503)],**kw_)
    for nd,x in(('siderod_front',D),('siderod_rear',-(D-k))): S.pair('oil film on side rod bush','leather',film(4.18,4.45,48,wob=.18),nd,[P(x,-2.004)],**kw_); S.pair('oil thrown on side rod eye','leather',thrown(4.6,7.4,20,lambda x,z,s=(1 if nd=='siderod_front' else -1): math.hypot(x,z)<5.15 or(-7.0<x*s<-3 and abs(z)<3.2)),nd,[P(x,-2.005)],**kw_)
    S.pair('oil drop','leather',drop,'mainrod',[P(b+x,y,z) for x,y,z in((-5.6,-1.9,-7.75),(1.2,-2.75,-6.37),(-1.6,2.7,-6.37))],**kw_); S.pair('oil drop','leather',drop,'siderod_front',[P(D+.6,-1.2,-5.46),P(-.9,1.1,-7.32)],**kw_); S.pair('oil drop','leather',drop,'siderod_rear',[P(-(D-k)-.4,-1.1,-5.48)],**kw_); S.pair('oil drop','leather',drop,'piston',[P(.8,-2.2,-6.22)],**kw_)
if __name__=='__main__': main_rod(); side_rods(); crosshead(); guides(); tread(); oil(); S.save()
