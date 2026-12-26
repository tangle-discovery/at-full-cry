"""Boiler of K4s No. 1737: shell courses, straps, rivets, lagging, jacket, bands, dome, throttle, dry pipe, inside feed pipe, sand box, safety valves, washout plugs, pads.
    . ~/shop/env.sh; python boiler.py              everything, about 30 s, writes out/boiler.npz
    . ~/shop/env.sh; python boiler.py jacket pads  only those groups, written to ~/render/bo/test for a quick look
Everything along the barrel is made in (x, angle, radius): angle 0 = left side, 90 = top, 180 = right (near) side, 270 = belly. jr(x) is the outside of the jacket about an axis at height jc(x).

SIZES AND WHERE THEY COME FROM   J14 = Railway Age Gazette, Mechanical Edition, July 1914, page. LD = Locomotive Dictionary 1916, page or figure
printed    : dome course 89 in outside, 1 in plate; second course 87 in outside at the back, 81 15/16 inside at the front, 15/16 plate, so the third course is 81 15/16 outside at the back; ring at the front 1 in thick, 78 1/2 inside, 23 1/4 long, round the third course, the flange of the tube sheet and into the smokebox; the axis drops 3 5/16 in from the dome course to the smokebox; lengths of the courses (J14 344).
             The sizes prove one another: 121-43 1/2 = 77 1/2 is the inside of the dome course at the belly, 117 11/16-39 1/4 = 78 7/16 is the inside of the ring, just one 15/16 plate higher. The belly runs level from the dome to the smokebox and the whole taper is on top.
             dome flanged in one piece (J14 343). Dry pipe 8 1/2 in inside. Feed pipe inside the boiler 3 in outside, 2 1/2 bore, entering through the back head above the crown (LD D512, D563, D569; J14 344). Hand hole yoke and plate (LD Fig. 245, a drawing of this railroad).
scaled     : seams, from the photograph of this very boiler without its covering (LD D244): lengthwise seams in six rows, outer rows 13 in pitch, four inner rows 6 1/2 in; ring seams: 75, 74 and 72 rivets in a row, rows 2 in apart, laps 5 3/4, all printed (Engineering, 18 August 1916, p. 147); the lap in the front ring is 4 3/4 with us, the sheet ends .4 behind the tube sheet.
             washout plugs: three a side on the shoulder of the firebox and one on the front course (LD D244); the flanges seen there are under the covering and are not modelled. Outline of dome, throttle and gussets from the section (J14 344), dry pipe hangers from LD Fig. 218.
             dome casing, sand box, safety valves, three steps, hand rail sockets, sand outlets: from the side view of No. 1737 (J14 343). Form of the sand box casing LD Fig. 251, of the hip casing LD Fig. 253.
calculated : radii of the tapered courses between the printed ends; rivet lengths from the plates they hold; every opening in lagging and jacket from the thing that stands in it.
assumed    : lagging 2 3/4 in of magnesia in two layers with broken joints; jacket sheets 1/8 in at each lap, bands 2 1/2 in wide, where the bands stand (only those at x -8, -122 and -167 can be seen), screws every 3 1/2 in; inside of the throttle valve;
             stud and bolt sizes; hangers of the feed pipe; sand tank and strainer; blow-off cocks; pads under the pump bracket and at the waist sheets.
Known gaps: on the photograph the foot of the sand box hangs down the flanks to about z 152; here it is round and ends at z 158. Nothing on paper shows the inside of the throttle valve or the blow-off cocks.
Where layout.py and the paper differ the paper is used: the dome casing ends at z 179.3 (level with the stack in the side view), not 175.6.

JOINTS
smokebox   : brings the shell from x 160 on. My front ring (x 142.6 to 165.85, printed 23 1/4 long, radius 39.25 to 40.25 about z 117.6875) goes round the end of my third course and the flange of the front tube sheet, and the smokebox shell is lapped round it from x 160 on. My jacket ends at x 150.6, radius 42.1, with a closing ring over the end of the lagging.
firebox    : brings the front tube sheet (flange inside my front ring, 104 rivets driven through ring and flange at x 149.7, heads on radius 40.25), bored 9.5 at z 146.69 for my dry pipe; the lower half of the dome course, which is one piece with his throat sheet (drawn and drilled by my lower_half()); wrapper and stays;
             the inside feed pipe to (-80, 0, 148.0), which I carry on along the left of the dry pipe to x 60, two hangers, open end down. My washout plugs sit on his seat bushings. My lagging has a pocket for every stay cap, read from his out/firebox.npz: run his script first.
             The dry pipe ends at x 149.9 against his superheater header.
backhead   : throttle stem coupling at x -236; my throttle rod starts at x -235.7 on the line y 0, z 145.0 at x -241.1, rising .0398 in per inch forward. A hole 10.4 by 12 in the roof jacket and lagging round the steam turret at x -218.6, and a pocket for the end of his reverse gear bed (x to -227.5, z 109 to 114.8, right side).
mountings  : no check valves on the barrel. Hand rail sockets at x -204, -125, -44, 33.5, 113, z 135. Sand outlets: face of the flange 5.6 in across, .9 in out along (0, -+.62, .78) from (46, -+20.6, 160.6), four .45 tapped holes, bore 1.4.
             Whistle flange: face at x -54.5, z 170.5, four 1/2 in studs on 4.3 in, his flange .6 thick under my nuts. Blow-off cocks stand on wedge pads on the slope of the throat sheet, bore along x at y -+37, z 64.5; the pipe ends at (-121.2, -+40.8, 44.9), lever hole .56 at (-119.0, -+46.9, 68.7), ahead of the throat sheet and outside its corner. The three steps on the right side are mine.
brakes     : four pads riveted to the shell under the feet of the pump bracket, x -2.5 and 15.5, z 107 and 124.2, let through the lagging; his studs go through the jacket into them.
cab        : nothing round behind x -224 but the jacket sheet, one flat band and its clamp. Safety valves x -112 to -98.5, roof post at x -118. Jacket ends at x -232.4.
valvegear  : on the right side nothing stands outside y -47.8 for x -226 to -70, z 90 to 103: his reach rod slides there. Draw bolts of the firebox bands hang below the running board.
frame      : brings waist sheets, front furnace bearer and back expansion sheet. I bring a pad riveted to the shell and let through lagging and jacket for each waist sheet, outer face radius 46.36 about z 121, +-23 degrees from the bottom, x 37.7 to 41.9, -41.8 to -37.6, 99.7 to 103.9.
"""
from kit import *; import layout as L
import kit as K_
import json
from scipy.interpolate import CubicSpline,PchipInterpolator; import functools,time,os
ip=np.interp; D2R=PI/180
# ---------------------------------------------------------------- shapes along the boiler (July 1914, p. 344)
XL1,XL2=-4.5,71.75                            # front edges of the dome course and the second course: fig. 10 prints 2 ft 0, 4 ft 4 1/4 and, back from there, 1 ft 4 1/2, 2 ft 3, 2 ft 8 3/4 from the front tube sheet at 148; fig. 41 sets the first rivet row 2 ft 3 5/8 before the dome centre, the same place
XLAP=66.; XK=[XL1,XLAP,XL2,142.6]          # the lap of second and third course is rolled round and level, not coned: only so can one slide into the other
def jc(x): return ip(x,XK,[121.,119.406,119.406,117.6875])           # belly level: 77.5+41.906 = 78.4375+40.969 = 119.406
def jr(x): return ip(x,XK+[150.6],[46.35,43.76,43.76,42.3,42.1])
def r1(x): return 44.5+0*np.asarray(x,float)
def r2(x): return ip(x,[XL1,XLAP],[43.5,41.906])                                    # printed: 87 in inside the dome course; 81 15/16 inside its own front end
def r3(x): return ip(x,[XL1,XLAP,XL2,142.6],[43.5-.9375,40.969,40.969,39.25])                 # printed: 81 15/16 and 78 1/2 in, both outside: inside the second course and inside the front ring
def rout(x): return r1(x) if x<XL1 else r2(x) if x<XL2 else r3(x) if x<142.6 else 40.25
def top(x): return jc(x)+jr(x)
def pl(x,a,r,spin=0): t=a*D2R; return face(x,r*math.cos(t),jc(x)+r*math.sin(t),(0,math.cos(t),math.sin(t)),spin)
def onj(x,a,h=0,spin=0): return pl(x,a,jr(x)+h,spin)
def rodz(x): return 145.+.0398*(x+241.1)          # 2 ft 0 in above the boiler's centre at the back head: figure in Engineering, 1 Sept 1916, p. 194, fig. 75; its rise keeps it between the two rows of cross stays
# ---- sections of the outer (o) and the inner box (i) of the firebox
# Engineering (London), 18 August 1916, plate XIV, figs. 11, 12 and 14 (archive.org sim_engineering_1916-08-18_102_2642, leaf n16): the box narrows to the back. Half width at the top 34 1/2 in behind and 41 in front, outside; 26 3/4 behind at the turn of the crown, printed (the fraction is blotted; by the scale of the figure 26.7).
# In front the crown's half width is scaled, 36. Behind, both sides run straight from the foot to the turn; in front they bulge to meet the dome course, 44 1/2 at the axis. Printed at the foot all along: 40 + 5/16 + 5 + 3/8
SIDE=dict(o=([(40,45.6875),(68,45.6875),(77,45.4),(90,42.9),(105,40.),(120,37.15),(133.8,34.5)],[(40,45.6875),(68,45.6875),(77,45.65),(90,45.55),(105,45.35),(119,45.),(133,42.6)]),
          i=([(40,40.),(68,40.),(77,39.8),(90,36.6),(105,32.75),(115,30.4),(124.,28.1)],[(40,40.),(68,40.),(77,39.95),(90,39.9),(105,39.7),(118,39.2),(129.,37.55)]))
TOP=dict(o=(34.5,41.,38.25,6.25,192,6.,.7,-81.8125),i=(26.75,36.,14.75,6.,168,5.,1.,-80.))      # half width behind and in front, height above the axis behind and its rise, radius of the top, of its corner
def _box(k,x,d):
    "one half of the section at x, grown by d: top, its radius, corner radius, middle of the top's arc, middle of the corner (y,z), angle where they meet, and the side as half width over height"
    w0,w1,h0,h1,R,rc,kc,xe=TOP[k]; t=(x+238.75)/(xe+238.75); w=w0+(w1-w0)*t+d; top=121+h0+t*h1+d; R=R+d; rc=rc+kc*d; zr=top-R; cx=w-rc; cz=zr+math.sqrt((R-rc)**2-cx**2); a,b=(np.array(q,float) for q in SIDE[k]); q=a+(b-a)*min(max(t,-.15),1.1); q[:,1]+=d; q=np.vstack([q,(cz,w)]); return top,R,rc,zr,cx,cz,math.atan2(cz-zr,cx),PchipInterpolator(q[:,0],q[:,1])
def box_half(k,x,d):
    "that half as points (y,z) from the foot to the middle of the top"
    top,R,rc,zr,cx,cz,ta,sp=_box(k,x,d); zz=np.r_[np.linspace(40,85,4)[:-1],np.linspace(85,cz,14)]; o=np.c_[sp(zz),zz]
    return np.vstack([o,[(cx+rc*math.cos(a),cz+rc*math.sin(a)) for a in np.linspace(0,ta,7)[1:]],[(R*math.cos(a),zr+R*math.sin(a)) for a in np.linspace(ta,PI/2,9)[1:]]])
def _fb(x,d): return _box('o',x,d)
def fside(x,d,z): return float(_fb(x,d)[7](z))
def fslope(x,z): return (fside(x,.35,z-1)-fside(x,.35,z+1))/2          # how the side leans there
def fcz(x,d): return _fb(x,d)[5]
def fline(x,d,zs=(),nc=7,nr=16):
    "points (y,z): heights zs of the left side, the corner, the roof, and back down on the right"
    zt,R,rc,zr,cx,cz,ta,sp=_fb(x,d); A=[(float(sp(z)),z) for z in zs]; B=[(cx+rc*math.cos(a),cz+rc*math.sin(a)) for a in np.linspace(0,ta,nc)]; C=[(R*math.cos(a),zr+R*math.sin(a)) for a in np.linspace(ta,PI-ta,nr)][1:-1]
    h=A+B; return np.array(h+C+[(-y,z) for y,z in h[::-1]])
def skin(I,O,closed=False):
    "a sheet between two grids of points (nu, nx, 3)"
    I,O=np.asarray(I,float),np.asarray(O,float); nu,nx=I.shape[:2]; V=np.concatenate([I.reshape(-1,3),O.reshape(-1,3)]); n=nu*nx; g=np.arange(n).reshape(nu,nx); g=np.vstack([g,g[:1]]) if closed else g; q=[]
    def quad(a,b,c,d): q.append(np.stack([a.ravel(),b.ravel(),c.ravel()],1)); q.append(np.stack([a.ravel(),c.ravel(),d.ravel()],1))
    a,b,c,d=g[:-1,:-1],g[1:,:-1],g[1:,1:],g[:-1,1:]; quad(a+n,b+n,c+n,d+n); quad(a,d,c,b)
    quad(g[:-1,0],g[1:,0],g[1:,0]+n,g[:-1,0]+n); quad(g[:-1,-1],g[:-1,-1]+n,g[1:,-1]+n,g[1:,-1])
    if not closed: quad(g[0,:-1],g[0,:-1]+n,g[0,1:]+n,g[0,1:]); quad(g[-1,:-1],g[-1,1:],g[-1,1:]+n,g[-1,:-1]+n)
    F=np.concatenate(q); T=V[F]; F=F if np.einsum('ij,ij->i',T[:,0],np.cross(T[:,1],T[:,2])).sum()>0 else F[:,::-1]; return M(m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=F.astype(np.uint32)))
def ring(xs,ri,ro,a0=0,a1=360,n=None,wave=None):
    "part of the barrel: ri and ro are functions of x (or numbers), angles in degrees"
    full=abs(a1-a0)>=360; n=n or max(2,round(abs(a1-a0)/(3.75 if full else 5))); A=np.linspace(a0,a1,n+1)[:-1 if full else None]*D2R; w=wave or (lambda u,v: 0.); f=lambda r,x: float(r(x)) if callable(r) else r
    G=lambda r: [[(x,(f(r,x)+w(x,a*44))*math.cos(a),jc(x)+(f(r,x)+w(x,a*44))*math.sin(a)) for x in xs] for a in A]; return skin(G(ri),G(ro),full)
def wave(k):
    "how a jacket sheet lies: a wave of about .02 in, a foot or two long, different on every sheet"
    r=np.random.default_rng(1737+k); q=[(r.uniform(.17,.42)*s,r.uniform(.14,.36),r.uniform(0,6.3),r.uniform(.0035,.006)) for s in(1,-1,1,-1)]; return lambda u,v: sum(a*math.sin(p*u+o*v+c) for p,o,c,a in q)
def drill(s,at,d,up=3.,dn=3.,n=10): c=cyl(d,up+dn,c=0,n=n).translate((0,0,(up-dn)/2)); return M.batch_boolean([s]+[c.transform(t[:3]) for t in at],m3.OpType.Subtract)
def seat(s,x0,w0,w1,R=None,ztop=None):
    "bend the foot of a thing made upright over (0,0) so that it lies on the jacket (or on another round top): full bend below z=w0, none above w1. Then stand it at x0"
    f=ztop or top; r=R or jr; z0=float(f(x0))
    def g(V): x,y,z=V[:,0],V[:,1],V[:,2]; w=np.clip((w1-z)/(w1-w0),0,1); rr=np.array([float(r(x0+q)) for q in x]); tt=np.array([float(f(x0+q)) for q in x]); h=tt-z0+np.sqrt(np.maximum(1,rr**2-np.minimum(np.abs(y),rr*.98)**2))-rr; return np.stack([x+x0,y,z+z0+w*h],1)
    return s.warp_batch(g)
def ribbon(p,t):
    "outline of a flat strap of thickness t along a polyline"
    p=np.array(p,float); u=np.diff(p,axis=0); u/=np.linalg.norm(u,axis=1)[:,None]; m=np.vstack([u[:1],u[:-1]+u[1:],u[-1:]]); m/=np.linalg.norm(m,axis=1)[:,None]; k=np.r_[1,1/np.maximum(.5,np.sum(m[1:-1]*u[1:],1)),1]; nn=np.c_[-m[:,1],m[:,0]]*k[:,None]*t/2; return [tuple(q) for q in p+nn]+[tuple(q) for q in (p-nn)[::-1]]
def thru(d,g,n=10,h2=True):
    "a driven rivet: snap head standing on z=0, shank, second head under the grip g"
    R,h=.8*d,.6*d; H=[(R,0),(.93*R,.45*h),(.62*R,.84*h),(0,h)]; lo=[(r,-g-z) for r,z in H[::-1]] if h2 else [(0,-g)]; return rev(lo+[(d/2,-g),(d/2,0)]+H,n=n)
def scr(d=.32): return M.batch_boolean([dome(1.9*d,.62*d),box(2.4*d,.2*d,.3*d,0,(0,0,.62*d))],m3.OpType.Subtract)+cyl(d,.8,c=0,n=8,at=(0,0,-.38))
_hx=K_._hex; add_=m3.OpType.Add if m3 else 0; sub_=m3.OpType.Subtract if m3 else 0; circ=lambda n,st=0.: np.linspace(st,st+2*PI,n,endpoint=False)
DZ_TOP=179.3                                                                          # top of the dome casing, scaled: the p. 344 side view draws it level with the stack, 59.3 in above the axis
SZ=176.8                                                                              # top of the sand box casing under its lid
FBZ=88.; TJ=.125                                                                      # foot of the firebox jacket; step at each jacket lap
def bun(W,H,z0,e,r1=0.,n=15,p=2.6):
    "a pressed top like a bun: superellipse from the side at z0 to the crown, drawn in by e"
    o=[]
    for t in np.linspace(.12,PI/2,n):
        r=(W-e)*max(0,math.cos(t))**(2/p); o.append((r if r>1e-6 else 0.,z0+(H-e-z0)*math.sin(t)**(2/p)))
    if not r1: return o
    o=[q for q in o if q[0]>r1]; return o+[(r1,ip(r1,[o[-1][0]-3,o[-1][0]],[H-e,o[-1][1]]))]
def flat(x0,x,y,h): z=math.sqrt(jr(x)**2-y*y); return face(x,y,jc(x)+z+h,(0,y,z))
def build(only=()):
    "python boiler.py jacket pads: only those groups, saved as boiler_test.npz in ~/render"
    S=Sub('boiler')
    for f in(shell,domework,gussets,throttle,feed,lagging,jacket,fittings,pads):
        if not only or f.__name__ in only: t=time.time(); f(S); print(f'  {f.__name__} {time.time()-t:.1f} s, {sum(len(p["T"]) for p in S.p)} pieces')
    if only: K_.OUT=os.path.expanduser('~/render/bo/test'); print('test only, written to',K_.OUT)
    if not only:
        from letin import give
        give(S,[(a,b) for b,l in {'sand outlet casting': ['sand box skirt', 'jacket sheet, barrel, *'], 'sand box filling ring': ['sand box top', 'sand box lid', 'sand box lid hinge'], 'sand box top': ['sand box lid hasp'], 'dry pipe, back length': ['dry pipe flange'],
 'lagging wire': ['hand rail post socket', 'outer lagging block', 'jacket sheet, barrel, *'], 'blow-off cock body': ['blow-off pipe union'], 'blow-off pipe': ['blow-off pipe union', 'blow-off cock body'], 'hip casing': ['jacket band'],
 'pump bracket pad': ['inner lagging block'], 'step bracket': ['step tread'], 'step tread rib': ['step tread'], 'jacket sheet, barrel, right': ['step bracket', 'step tread'],
 'whistle elbow stub': ['dome casing skirt', 'dome casing bead'], 'whistle flange nut': ['dome casing skirt'], 'dome casing skirt': ['dome casing bead'], '* course*sheet': ['dry pipe hanger', 'feed pipe hanger', 'washout sleeve body', 'waist tee liner inside the shell'],
 'throttle rod': ['throttle rod adjusting sleeve', 'throttle rod jaw'], 'safety valve casting': ['safety valve disc'], 'safety valve nut': ['safety valve casting'], 'safety valve spindle': ['safety valve easing lever'],
 'sand box lid handle': ['sand box lid strap'], 'roof post': ['jacket sheet, firebox roof'], 'roof gusset shell rivet': ['hip lagging block'], '* seam *rivet': ['inner lagging block'],
 'feed pipe hanger rivet': ['inner lagging block'], 'sand box base flange bolt': ['outer lagging block'], 'sand tank': ['outer lagging block', 'lagging wire'], 'hand rail post socket': ['jacket sheet, *'],
 'jacket screw': ['hip lagging block', 'firebox side lagging block'], 'throat casing screw': ['firebox side lagging block'], 'sand strainer bar': ['sand strainer'], 'bell crank': ['throttle stem jaw']}.items() for a in l])
        give(S,[('lagging wire','washout sleeve body'),('hip lagging block','hip casing heel plate'),('hip lagging block','dome course*'),('third course sheet','girth seam rivet, second to third course')])
        give(S,[('feed pipe hanger','feed pipe hanger rivet'),('feed pipe hanger','inside feed pipe, front length'),('band draw bolt ear','jacket band, firebox')])
        give(S,[(a,b) for a,l in {'jacket band, firebox': ['washout sleeve body', 'washout sleeve'], 'dry pipe hanger cap': ['dry pipe hanger bolt'], 'standpipe and elbow': ['bell crank bracket tap bolt'], 'sand box skirt': ['sand box base flange bolt', 'sand box base flange'], 'sand box lid hasp': ['sand box filling ring', 'sand box lid'], 'sand box lid strap': ['sand box filling ring'],
  'dry pipe, front length': ['dry pipe collar rivet', 'dry pipe sleeve rivet'], 'dry pipe, back length': ['dry pipe sleeve rivet'], 'safety valve disc': ['safety valve seat', 'safety valve spindle'],
 'hip casing heel plate': ['throat casing plate'], 'jacket sheet, firebox side, *': ['lagging wire'], 'lagging wire': ['pump bracket pad', 'hand hole casing ring', 'jacket screw'], 'dome casing foot screw': ['dome flange rivet'],
 'dome lagging wire': ['whistle elbow stub'], 'hip casing': ['hip casing screw'], 'sand box lid handle': ['sand box lid'], 'sand tank': ['jacket screw'],
 'hand rail post socket': ['hand rail socket screw'], 'washout sleeve': ['washout plug'], 'second course sheet': ['pump bracket pad rivet', 'girth seam rivet, *'], 
 'third course sheet': ['front ring rivet'], 'dry pipe hanger': ['dry pipe hanger bolt'], 'bell crank bracket': ['bell crank bracket tap bolt'], 'bell crank shaft': ['bell crank shaft taper pin'],
 'bell crank shaft collar': ['bell crank shaft taper pin']}.items() for b in l])          # here the first gives way to each in its list: holes, spot faces, seats
    from screws import whole; whole(S,{'band clamp lug rivet':(.3,.29),'sand box lid strap rivet':(.3,.7)})
    clearcut(S,{k:['frontend/board bracket stud','frontend/wall angle stud'] for k in('jacket sheet*','belly jacket sheet*','jacket band*','jacket foot angle')},.0625)          # drilled 1/8 in wider than the fitter's studs, which screw into the steel behind
    clearcut(S,{'hip lagging block':['firebox/roof sheet','firebox/left side sheet','firebox/right side sheet','firebox/hip seam rivet']},.02)
    clearcut(S,{'lagging end strip':['firebox/staybolt, painted head','firebox/roof seam rivet','firebox/side seam outside strap','firebox/paint on the *']},.03)
    store_skin(S)
    clearcut(S,{'jacket sheet*':['mountings/bell stand stud','mountings/two oil pipe clip foot','brakes/bracket to boiler stud*','mountings/stack pipe union nut','mountings/whistle rod guide','mountings/pump steam pipe union nut','mountings/blower pipe','mountings/exhaust pipe union nut','mountings/stack pipe union spud','frontend/running board bracket, barrel','smokebox/stack pipe end union ring'],'belly jacket sheet, throat':['frontend/running board bracket, barrel','frontend/board bracket stud'],'jacket band':['frontend/board bracket stud','frontend/running board bracket, barrel','smokebox/stack pipe end union ring'],'sand box skirt':['mountings/sand neck from the box to the trap','mountings/sand neck stud'],'dome casing skirt':['mountings/whistle flange'],'hip casing':['mountings/oil pipe to the *'],'jacket sheet, firebox roof':['mountings/oil pipe to the *']})
    opened(S,'jacket sheet, barrel, left',[box(3.3,20,4.5,0,at=(x,40,89.9)) for x in(-32.5,-50.5)])          # round the lower feet of the pump bracket, as brakes asked; the pads fill the openings
    against(S,{'dome course, upper sheet':['roof sheet','left side sheet','right side sheet','hip seam rivet'],'roof gusset plate':['long stay'],'feed pipe hanger':['brace rod'],'belly jacket sheet*':['throat sheet'],'throat casing plate':['throat sheet'],'hand rail post socket':['left side sheet','right side sheet']})
    S.save(); return S
COVER=('jacket sheet','belly jacket sheet','jacket band','sand box skirt','dome casing skirt','hip casing','throat casing plate','jacket front closing ring')
def store_skin(S):
    "the covering before any opening for the mountings is cut, into raw/boiler.skin: mountings.py sets and beds its feet on this. Were it to use the cut sheets, each build would move the feet and the next one the openings, and make.py would never come to rest"
    os.makedirs(K_.RAW,exist_ok=True); f=os.path.join(K_.RAW,'boiler.skin'); q=[p for p in S.p if p['name'].startswith(COVER)]; d={'meta':np.array(json.dumps([dict(name=p['name'],mat=p['mat'],node=p['node'],cut=p['cut'],tag=p['tag']) for p in q]))}
    for i,p in enumerate(q): d[f'V{i}'],d[f'F{i}'],d[f'T{i}']=p['V'],p['F'],p['T']
    with open(f+'.tmp','wb') as h: np.savez(h,**d)
    os.replace(f+'.tmp',f)
def opened(S,name,cut):
    "openings in one covering sheet, stored in place"
    from letin import _solid
    c=M.batch_boolean(cut,add_)
    for p in S.p:
        if p['name']!=name or len(p['T'])>1: continue
        T=p['T'][0].astype(float); g=_solid(p['V'].astype(float)@T[:3,:3].T+T[:3,3],p['F'])
        if (g^c).volume()<1e-4: continue
        n=max((g-c).decompose(),key=lambda q:q.volume()).to_mesh(); I_=np.linalg.inv(T); p['V'],p['F']=(np.array(n.vert_properties[:,:3],float)@I_[:3,:3].T+I_[:3,3]).astype(np.float32),np.array(n.tri_verts,np.int32); print(f'  .. boiler: {name}: openings cut, {(g^c).volume():.2f} cu in')
def against(S,table):
    "a sheet or foot of this file is fitted against a sheet of the firebox: what still stands in it, hundredths of an inch, is taken off"
    import fnmatch; from letin import _solid
    P=[p for p in K_.load_all(['firebox'],K_.RAW)]
    for sh,l in table.items():
        c=M.batch_boolean([_solid(p['V'].astype(float)@T[:3,:3].T+T[:3,3],p['F']) for p in P if p['name'].strip() in l for T in p['T'].astype(float)],add_)
        for p in S.p:
            if fnmatch.fnmatchcase(p['name'],sh):
                if len(p['T'])>1: continue
                T=p['T'][0].astype(float); g=_solid(p['V'].astype(float)@T[:3,:3].T+T[:3,3],p['F']); d=(g^c).volume()
                if d<1e-4: continue
                n=max((g-c).decompose(),key=lambda q:q.volume()).to_mesh(); I_=np.linalg.inv(T); p['V'],p['F']=(np.array(n.vert_properties[:,:3],float)@I_[:3,:3].T+I_[:3,3]).astype(np.float32),np.array(n.tri_verts,np.int32); print(f'  .. boiler: {p["name"]} fitted to the firebox, {d:.2f} cu in off')
def clearcut(S,table,gap=.04):
    "clearance holes and nicks in thin covering sheets where another builder's pipe, nut or foot goes through; the pieces are read from raw/"
    import fnmatch; from letin import _solid
    P=[p for p in K_.load_all(sorted({f.split('/')[0] for l in table.values() for f in l}),K_.RAW)]
    for sh,l in table.items():
        F=[p for p in P if any(fnmatch.fnmatchcase(p['sub']+'/'+p['name'].strip(),f) for f in l)]; new=[]
        todo=list(S.p)
        while todo:
            p=todo.pop(0)
            if not fnmatch.fnmatchcase(p['name'].strip(),sh): new.append(p); continue
            if len(p['T'])>1: todo[:0]=[dict(p,T=p['T'][k:k+1],**({'K':p['K'][k:k+1]} if 'K' in p else {})) for k in range(len(p['T']))]; continue          # one shape in several places: each place is cut by itself
            T0=p['T'][0].astype(float); a=_solid(p['V'],p['F']); I=np.linalg.inv(T0); c=[]
            for q in F:
                for T in q['T'].astype(float):
                    s=_solid(q['V'],q['F']).transform((I@T)[:3].tolist())
                    if (s^a).volume()>5e-4: c+=[s.translate(tuple(gap*np.array(e,float))) for e in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
            if c:
                q_=sorted(M.batch_boolean([a]+c,sub_).decompose(),key=lambda z:-z.volume()); k=q_[0]
                if len(q_)>1 and q_[1].volume()>.01*k.volume(): print(f"  !! {S.name}: {p['name'].strip()} would be parted by {len(c)//6} pieces of others: left whole"); new.append(p); continue
                g=k.to_mesh(); print(f"  .. {S.name}: {p['name'].strip()} cut clear of {len(c)//6} pieces of others, {a.volume()-k.volume():.2f} cu in out"); p=dict(p,V=np.array(g.vert_properties)[:,:3].astype(np.float32),F=np.array(g.tri_verts))
            new.append(p)
        S.p=new
# Waist sheets: Engineering 1916, plate XIV, fig. 10, spaces printed, laid off from the front tube sheet at 148; the front one also by the drawing of the guide yoke (1 September 1916, figs. 105 to 110)
XBW=XL2-5.75+33.                                                                      # belly washout plug: 2 ft 9 in from the edge of the third course on the K4s (fig. 10)
WC=(28.25,55.25,-27.6,-54.6,123.75)                                                   # the middle of each tee's web, 1/2 in thick; the frame builder's sheets lie against it
TEF=.625                                                                              # tee on the shell: foot 5/8 thick, 6 in wide, web 1/2 in thick and 6 in deep: assumed, but for the front one's length
def tarc(x): return [(278.65,323.15),(216.85,261.35)] if x>100 else [(247.,293.)]          # angles of the foot; front: one each side, 36 in long round the shell from 7 in off the middle (fig. 109)
def tees(x):
    "rivets of a waist tee, 7/8 in: places on the outside of its foot"
    o=[]
    for a0,a1 in tarc(x):
        n=12 if x>100 else 9
        for s in(-1,1): o+=[(pl(x+s*1.9,a0+2.+(a1-a0-4.)*i/(n-1),float(rout(x+s*1.9))+TEF+.01),TEF+.01) for i in range(n)]
    return o
def teeh(x): return [t@P(0,0,-g-.5) for t,g in tees(x)]
def TH(i): return [t for k in i for t in teeh(WC[k])]
def ppad(x,z): return pl(x,math.degrees(math.asin((z-float(jc(x)))/float(jr(x)))),float(rout(x)))
PPR=lambda: [pl(x+u,math.degrees(math.asin((z-float(jc(x)))/float(jr(x))))+v,float(jr(x))-TJ-.02) for x,z in PMP for u in(-1.8,1.8) for v in(-2.1,2.1)]
DFX,DFY=25.875,23.5          # the flange of the dome is oval: 4 ft 3 3/4 long, 3 ft 11 across, printed on figs. 41 and 42 (Engineering, 18 August 1916, p. 149)
def dplace(rho,n,st=0,h=0.,deg=None):
    "places on the dome course round the axis of the dome; rho is the distance on the middle line, the row keeps its distance from the oval edge"
    o=[]
    for i in range(n): t=2*PI*(i+st)/n if deg is None else deg[i]*D2R; x,y=L.X_DOME+rho*math.cos(t),(rho-DFX+DFY)*math.sin(t); z=math.sqrt(44.5**2-y*y); nn=np.array((0,y,z))/44.5; o.append(face(x,y+nn[1]*h,121+z+nn[2]*h,nn))
    return o
DR=dplace(24.25,44,.5,1.05)+dplace(22.,44,.5,1.05)+dplace(19.65,8,0,1.05,[s+q for s in(0,180) for q in(-16,-8.2,8.2,16)])          # 1 in rivets, rows 1 ft 10 and 2 1/4 more from the middle, printed; the short third row before and behind is drawn there. 44 in a row: measured on fig. 41 (page scan 3736 x 5100, crop 500,2600 to 1400,3460): the rivets drawn stand 4.1, 12.1 and 20.3 degrees off the middle line, 8.1 to 8.2 degrees apart; that they go on so all round is assumed
# the hips. "The upper of the two plates forms not only half the ring, but is flanged so as to form the hips for the front end of the fire-box shell" (Engineering, 18 August 1916, p. 147; figs. 9, 10 and 13). From the round it swells to the square outline in 4 3/10 in, then runs back under the wrapper as a flange
HX0,HX1,HFL=-81.8,-77.5,-85.9          # front edge of the wrapper, where the round begins, back edge of the flange: lap 4.1 in, rivets 1.2 and 2.8 in from the edge, all scaled on fig. 13
_HT={}
def _hr(x,d,a):
    "radius from the boiler's axis to the outline of the box at x, grown by d, at angle a"
    k=(round(x,3),d)
    if k not in _HT: p=fline(x,d,np.linspace(100,152,40),12,60); _HT[k]=(np.degrees(np.unwrap(np.arctan2(p[:,1]-121,p[:,0]))),np.hypot(p[:,0],p[:,1]-121))
    return float(np.interp(a,*_HT[k]))
def hipline(a,inner=False):
    "outer or inner face of the hip along x at angle a: points (x, radius)"
    d,C=(-1.385,43.5) if inner else (-.385,44.5); b0,b1=_hr(HFL,d,a),_hr(HX0,d,a); h=b1-C; s=1 if h>=0 else -1; R1,R2=((1.15,3.15) if inner else (2.15,2.15)) if s>0 else ((2.65,1.65) if inner else (1.65,2.65))
    q=math.acos(max(0.,1-abs(h)/(R1+R2))); f=np.linspace(0,q,9); u=[(HX0+R1*math.sin(v),b1-s*R1*(1-math.cos(v))) for v in f]; xe=HX0+(R1+R2)*math.sin(q); w=[(xe-R2*math.sin(v),C+s*R2*(1-math.cos(v))) for v in f[::-1]]
    return [(HFL,b0),(-84.,_hr(-84.,d,a))]+u+w+[(-77.0,C)]
def hipr(x,a,inner=False):
    "its radius at x"
    p=np.array(hipline(a,inner)); return float(np.interp(x,p[:,0]+1e-6*np.arange(len(p)),p[:,1]))
def hipskin(a0,a1,n=None):
    A=np.linspace(a0,a1,n or max(3,round((a1-a0)*1.0)))
    g=lambda i: [[(x,rr*math.cos(a*D2R),121+rr*math.sin(a*D2R)) for x,rr in hipline(a,i)] for a in A]; return skin(g(True),g(False))
HDIE=21.          # below the middle line, in degrees: here the flare of the hip has run out into the round. Assumed; the prints show the sheet in one piece and do not say where
def hiprun(a0,a1):
    "the hip with its flare running out between 15.8 degrees and HDIE below the middle line"
    D_=lambda a: max(-(a if a<90 else 180-a),0)          # degrees below the middle line; there the flange runs back until it meets the front of the throat (firebox.py trims it there)
    st=179.92/179; n=int(abs(a1-a0)/st); A=np.array([a0]+[a1-st*j for j in range(n,-1,-1)] if a0<0 else [a0+st*j for j in range(n+1)]+[a1]); K=[min(1.,max(0.,(HDIE-D_(a))/(HDIE-15.8))) for a in A]; K=[k*k*(3-2*k) for k in K]
    g=lambda i: [[(x,(c:=(43.5 if i else 44.5)+k*(rr-(43.5 if i else 44.5)))*math.cos(a*D2R),121+c*math.sin(a*D2R)) for x,rr in [(HFL-4.1*min(1.,max(0.,(D_(a)-11.)/4.)),hipline(a,i)[0][1])]+hipline(a,i)[1:]] for a,k in zip(A,K)]; return skin(g(True),g(False))
def hipends(a0,a1,x0,r0,r1_,inner):
    "end of a butt strap that follows the hip: between r0 and r1_ off its outer or inner face"
    A=np.linspace(a0,a1,41); X=np.r_[np.linspace(x0,-77.5,15),-77.0]; q=lambda e,x: e if abs(e)>.1 else e*min(1.,max(0.,-77.5-x)); g=lambda e: [[(x,(hipr(x,a,inner)+q(e,x))*math.cos(a*D2R),121+(hipr(x,a,inner)+q(e,x))*math.sin(a*D2R)) for x in X] for a in A]; return skin(g(r0),g(r1_))
def HIPR():
    "rivets of the hip flange: two rows, staggered, through wrapper and flange; places on the outside of the wrapper"
    o=[]
    for x,of in((-83.,0.),(-84.6,.5)):
        p=fline(x,0,np.linspace(113.6,150,30),14,60); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; n=int(s[-1]/2.5)
        for i in range(n):
            u=(i+of+.25)*s[-1]/n
            if u>=s[-1]: continue
            y,z=[float(np.interp(u,s,p[:,k])) for k in(0,1)]; y1,z1=[float(np.interp(u+.05,s,p[:,k])) for k in(0,1)]; y0,z0=[float(np.interp(u-.05,s,p[:,k])) for k in(0,1)]; v=np.array((0,z1-z0,-(y1-y0))); v/=np.linalg.norm(v); o.append(face(x,y,z,v))
    return o
def seam_places(x0,x1,a,r):
    "rivets of a long seam: those through both straps, those through the wide inner strap only"
    s0=lambda o: o/float(r((x0+x1)/2))/D2R; t=.625; n=int((x1-x0-3.4)/6.+.02); xs=[x0+1.7+6.*i for i in range(n+1)]; xs+=[x1-1.7] if x1-1.7-xs[-1]>2.8 else []; m=[(p+q)/2 for p,q in zip(xs,xs[1:])]
    return [pl(x,a+s0(o),float(r(x))+t) for o,q in((-2.,xs),(2.,m),(-4.3125,m),(4.3125,xs)) for x in q],[pl(x,a+s0(o),float(r(x))) for o in(-8.3125,8.3125) for x in xs[::2]+([xs[-1]] if len(xs)%2==0 and xs[-1]-xs[-2]>2.8 else [])]
SEAM1=lambda n1=75: [pl(XL1-3.875,360*i/n1,44.5) for i in range(n1)]+[pl(XL1-1.875,360*(i+.5)/n1,44.5) for i in range(n1)]
def lower_half():
    "lower half of the dome course, drilled. The throat sheet is flanged in one piece with it (J14 343 in words, 345 as a photograph), so firebox.py asks for it here and joins the two"
    h=[t for a in(0,180) for q in seam_places(-79.,-10.9,a,r1) for t in q]
    return drill(drill(drill(drill(drill((ring((-81.85,XL1),lambda x: 43.5,r1,180.04,359.96,179)-box(20,120,43.4,0,at=(-87.5,0,127.3)))+hiprun(-HDIE,-.04)+hiprun(180.04,180+HDIE),h,1.31),[q for q in SEAM1() if q[2,3]<124],1.19),[pl(-74.,270,44.5)],3.7),TH((2,3)),.93),PPR(),.78)
def hipnotch():
    "the back edge of the flange is notched round the washers and nuts of the last cross stays"
    try: c=[cyl(3.,2.6,c=0,n=16).transform(np.asarray(T,float)[:3]) for p in K_.load_all(['firebox']) if p['name'] in('cross stay nut','cross stay washer','cross stay') for T in p['T'] if -88<T[0,3]<-84]
    except Exception: c=[]
    return M.batch_boolean(c,add_) if c else M()
def shell(S):
    X1,X2,X3=(-81.7,XL1),(XL1-5.75,XL2),(XL2-5.75,147.35); P1=lambda x: 43.5; P2=lambda x: float(r2(x))-.9375; P3=lambda x: float(r3(x))-.9375
    n2,nf=74,72; seam1=SEAM1(); seam2=[pl(XL2-3.875,360*i/n2,float(r2(XL2-3.875))) for i in range(n2)]+[pl(XL2-1.875,360*(i+.5)/n2,float(r2(XL2-1.875))) for i in range(n2)]
    ringf=[pl(143.975,360*i/nf,40.25) for i in range(nf)]+[pl(145.975,360*(i+.5)/nf,40.25) for i in range(nf)]
    TSR=[pl(149.7,360*i/104,40.25) for i in range(104)]          # the firebox builder's rivets through the flange of the front tube sheet
    FSR=[pl(160.92,355*i/71,40.25) for i in range(72)]+[pl(162.62,2.5+355*i/71,40.25) for i in range(72)]          # the smokebox builder's rivets through his lapped shell
    # Engineering 1916, p. 149, fig. 43: straps 5/8 in, 12 5/8 and 20 5/8 wide; rows 2, 4 5/16 and 8 5/16 from the middle; p. 147: rivets 1 1/4 in, pitch 6 and 12
    # long seams: the sheet meets its own other edge between butt straps, wide inside and narrow outside; six rows of rivets, the outer rows at double pitch through the inner strap only
    def long(name,x0,x1,a,r):
        s0=lambda o: o/float(r((x0+x1)/2))/D2R; ri=lambda x: float(r(x))-(1. if r is r1 else .9375); wi,wo,t=10.3125,6.3125,.625; g=1. if r is r1 else .9375
        both,wide=seam_places(-79. if r is r1 else x0,x1,a,r); hp=r is r1
        S.add(name+' outside butt strap','forged',drill(ring([-77.5 if hp else x0,x1],r,lambda x: float(r(x))+t,a-s0(wo),a+s0(wo),40)+(hipends(a-s0(wo),a+s0(wo),-81.6,.004,t,False) if hp else M()),both,1.31),tag='printed'); S.add(name+' inside butt strap','forged',drill(drill(ring([-77.5 if hp else x0,x1],lambda x: ri(x)-t,ri,a-s0(wi),a+s0(wi),40)+(hipends(a-s0(wi),a+s0(wi),-81.0,-t,-.004,True) if hp else M()),both+wide,1.31),PLG()[:2],1.95,9,9,28),tag='printed'); S.add(name+' long seam rivet','forged',thru(1.25,g+2*t),both,tag='printed'); S.add(name+' long seam outer row rivet','forged',thru(1.25,g+t),wide,tag='printed'); return both+wide
    h1=sum([long('dome course',-80.5,-10.9,a,r1) for a in(0,180)],[]); h2=long('second course',-4.2,65.4,126,r2); h3=long('third course',72.1,141.8,38,r3)
    domehole=cyl(25,40,at=(L.X_DOME,0,170),c=0,n=56)
    S.add('dome course, upper sheet','forged',drill(drill(drill(ring((-77.5,X1[1]),P1,r1,.04,179.96,179)+hipskin(.04,179.96)-domehole-hipnotch(),h1,1.31),[q for q in seam1 if q[2,3]>118],1.19),DR+GRV(),1.03),tag='printed')
    S.add('second course sheet','forged',drill(drill(drill(ring([X2[0],XL1,XLAP,X2[1]],P2,r2,126.04,485.96,360),h2,1.31),seam1+seam2,1.19),TH((0,1)),.93),tag='printed')
    S.add('third course sheet','forged',drill(drill(drill(drill(ring([X3[0],XL2,142.6,X3[1]],P3,r3,38.04,397.96,360),h3,1.31),seam2+ringf,1.19),[pl(XBW,270,40.5),pl(112.,270,40.5),pl(115.8,128,40.5)],3.7),TH((4,)),.93),tag='printed')
    S.add('girth seam rivet, dome to second course','forged',thru(1.125,1.94),seam1,tag='printed'); S.add('girth seam rivet, second to third course','forged',thru(1.125,1.875),seam2,tag='printed')
    S.add('front ring','forged',drill(drill(tube(80.5,78.5,23.25,'x',c=.1,n=360).translate((154.225,0,117.6875)),ringf,1.19,1,2),TSR+FSR,.93,1,2)-M.batch_boolean([cyl(1.06,4,c=0,n=24).transform(pl(164.4,270+g*(math.degrees(math.asin(5/41.))+k*math.degrees(4.625/41.)),39.75)[:3]) for g in(1,-1) for k in range(6)],add_),tag='printed'); S.add('front ring rivet','forged',thru(1.125,1.94),ringf,tag='printed')
def oval(v):
    "the round flange drawn out to its oval, the neck untouched"
    q=np.hypot(v[:,0],v[:,1])+1e-9; e=1/np.hypot(v[:,0]/q/DFX,v[:,1]/q/DFY); k=np.where(q>18.9,(18.9+(q-18.9)*(e-18.9)/(25.1-18.9))/q,1.); return np.c_[v[:,0]*k,v[:,1]*k,v[:,2]]
def domework(S):
    # one pressed piece: "the dome is flanged in one piece" (p. 343); opening 1 ft 9 1/2, twenty 7/8 in studs on a circle of 2 ft 0 1/2, printed on fig. 42; height 10.1 above the sheet: one of the two figures there, 4 5/8 and 5 5/8 or 5 3/8, cannot be told in the scan
    XD=L.X_DOME; prof=[(17.5,.04),(19.4,.04),(21.3,.04),(23.2,.04),(25.1,.04),(25.1,1.04),(23.2,1.04),(21.3,1.04),(18.9,1.04)]+[(18.9-3.35*math.sin(t),4.39-3.35*math.cos(t)) for t in np.linspace(.2,PI/2,7)]+[(15.55,6.5)]+[(12.05+3.5*math.cos(t),6.6+3.5*math.sin(t)) for t in np.linspace(.1,PI/2,7)]+[(10.75,10.1),(10.75,9.1)]+[(12.05+2.5*math.cos(t),6.6+2.5*math.sin(t)) for t in np.linspace(PI/2,0,6)]+[(14.55,4.4)]+[(17.5-2.95*math.cos(t),4.2-4.16*math.sin(t)) for t in np.linspace(.15,PI/2-.15,6)]
    C20=circ(20); ds=[P(XD+12.25*math.cos(t),12.25*math.sin(t),165.5+10.1) for t in C20]; wh=cyl(3.,12,'x',c=0,n=24,at=(-54,0,170.5))
    S.add('steam dome','forged',drill(seat(rev(prof,n=72).warp_batch(oval),XD,4.4,9.,lambda x: 44.5,lambda x: 165.5),DR,1.0,1.2,1.4)-wh,tag='printed'); S.add('dome flange rivet','forged',thru(1.,2.05),DR,tag='printed')
    cz=175.72; S.add('dome joint ring','copper',tube(23.,21.6,.12,n=64),P(XD,0,175.66)); cap=rev([(0,0),(13.2,0),(13.2,1.),(10.7,1.05),(9.9,1.55),(0,1.75)],n=64)+M.batch_boolean([box(16,.7,1.,.1,(0,0,1.75)).rotate((0,0,60*i)) for i in range(3)],add_)
    S.add('dome cap','cast',drill(cap,[P(12.25*math.cos(t),12.25*math.sin(t),0) for t in C20],.95).translate((XD,0,cz))); CT=[t@P(0,0,cz-175.6+1.0,rz=7*i) for i,t in enumerate(ds)]; S.add('dome cap stud','steel',stud(.875,1.25,2.1),CT); S.add('dome cap nut','steel',nut(.875),CT); S.add('dome cap lifting plug','brass',_hx(1.3,.7),P(XD,4.,cz+1.6))
    # casing standing on the jacket: skirt, top, bead over the joint
    H=DZ_TOP-top(XD); W=17.3; cs=lambda e: [(23.4-e*.2,.31-e),(20.6-e*.3,.8-e),(18.9-e*.8,2.-e*.6),(W+.25-e,4.2-e*.2),(W-e,6.)]+bun(W,H,6.,e)
    csg=seat(rev(cs(0)+cs(.13)[::-1],n=96),XD,.6,7.)-cyl(3.7,12,'x',c=0,at=(-54,0,170.5))-cyl(5.8,12,'x',c=0,n=48,at=(-59.8,0,170.5)); zc=top(XD)+4.42; S.add('dome casing skirt','paint_green',csg.trim_by_plane((0,0,-1),-zc+.02),tag='scaled'); S.add('dome casing top','paint_green',csg.trim_by_plane((0,0,1),zc+.02),tag='scaled')
    S.add('dome casing bead','paint_green',tube(2*W+1.0,2*W+.42,.55,c=.2,n=80),P(XD,0,zc)); S.add('dome casing screw','paint_green',scr(),[face(XD+(W+.12)*math.cos(a),(W+.12)*math.sin(a),zc+1.2,(math.cos(a),math.sin(a),0)) for a in circ(20,.15)]); S.add('dome casing foot screw','paint_green',scr(),[flat(XD,XD+22.5*math.cos(t),22.5*math.sin(t),.48) for t in circ(24,.1)])
    st=lambda a0,a1,rI,rO,z0,z1: M.extrude(CS([[(rO*math.cos(a),rO*math.sin(a)) for a in np.linspace(a0,a1,5)]+[(rI*math.cos(a),rI*math.sin(a)) for a in np.linspace(a1,a0,5)]]),z1-z0).translate((0,0,z0)); flare=seat(rev([(0,-1),(25.2,-1),(25.2,1.1),(19.,1.1)]+[(18.97-3.35*math.sin(t),4.42-3.35*math.cos(t)) for t in np.linspace(.2,PI/2,7)]+[(15.63,6.5),(15.63,8.),(0,8.)],n=72),XD,4.4,9.,lambda x: 44.5,lambda x: 165.5); sv=st(.004,2*PI/16-.004,15.65,16.95,164.5,172.6); foot=cyl(92.5,60,'x',c=0,n=120,at=(XD,0,121))
    for i in range(16): g=sv.rotate((0,0,360*i/16)).translate((XD,0,0))-foot-flare; S.add('dome lagging stave','lagging',g-cyl(3.6,14,'x',c=0,at=(-54,0,170.5)) if i in(7,8) else g)
    S.add('dome lagging crown segment','lagging',st(.004,PI/4-.004,13.3,14.6,0,.9),[P(XD,0,175.7,rz=45*i) for i in range(8)]); w=pipe([(16.98*math.cos(a),16.98*math.sin(a),0) for a in np.linspace(0,2*PI-.04,40)],.09,0,6); S.add('dome lagging wire','steel',w,[P(XD,0,z) for z in(169.0,172.2)])
    F=(-1,0,0); S.add('whistle elbow stub','cast',rev([(1.05,-1.),(1.5,-1.),(1.5,2.),(2.7,2.2),(2.7,2.9),(1.05,2.9)],n=24)-M.batch_boolean([cyl(.5,3,c=0,n=12).transform((np.linalg.inv(face(-51.6,0,170.5,F))@t)[:3]) for t in circle(4,2.15,(-54.5,0,170.5),F,45)],add_),face(-51.6,0,170.5,F)); S.add('whistle stub joint','copper',tube(3.6,2.1,.08),face(-54.54,0,170.5,F)); WS=circle(4,2.15,(-54.5,0,170.5),F,45); S.add('whistle flange stud','steel',stud(.5,1.45,.7),WS); S.add('whistle flange nut','steel',nut(.5),[t@P(0,0,.65) for t in WS])
def throttle(S):
    # a balanced valve of two discs in a box on top of the standpipe; steam goes in over the upper seat and under the lower one, and out through the neck to the standpipe
    xb,xs=-41.,-31.6; zb=168.6; out=rev([(0,-5.2),(4.6,-5.2),(4.9,-4.4),(6.1,-3.2),(6.5,-1.5),(6.5,1.5),(6.1,3.2),(5.4,4.2),(5.4,5.),(0,5.)],n=48).translate((xb,0,zb)); inn=rev([(0,-3.9),(5.1,-3.1),(5.7,-1.4),(5.7,1.4),(5.2,2.9),(0,3.8)],n=48).translate((xb,0,zb)); nk=lambda d,x=0,e=0: M.batch_boolean([cyl(d,xs-xb-2+x,'x',c=0,n=48,at=((xb+2-x+xs)/2,0,zb)),cyl(d,9.2+e,c=0,n=48,at=(xs,0,zb-4.6-e/2)),ball(d,48).translate((xs,0,zb))],add_)          # a square elbow with a round corner: a bend as short as this would fold through itself
   
    fb=circle(8,5.8,(xs,0,zb-8.2),start=22.5); bx=out+nk(9.4)+cyl(12.9,1.,at=(xs,0,zb-8.7),n=40)-inn-nk(8.2,.5,.5)-cyl(9.0,6,at=(xb,0,zb+4),c=0,n=40)-cyl(8.2,6,at=(xb,0,zb-4),c=0,n=40)-cyl(8.2,4,at=(xs,0,zb-9),c=0,n=40); S.add('throttle box','cast',drill(bx,fb,.66,.2,2))
    S.add('throttle upper seat ring','bronze',rev([(4.0,0),(4.5,0),(4.5,1.1),(4.3,1.1),(4.0,.75)],n=40),P(xb,0,zb+3.9)); S.add('throttle lower seat ring','bronze',rev([(3.4,0),(4.1,0),(4.1,1.1),(3.7,1.1),(3.4,.75)],n=40),P(xb,0,zb-5.1))
    vlv=rev([(0,-4.28),(3.46,-4.28),(3.683,-4.02),(3.85,-3.7),(3.5,-3.3),(1.2,-2.9),(1.,-1.5),(1.,3.4),(1.4,4.4),(4.05,4.71),(4.283,4.98),(4.42,5.15),(4.3,5.5),(1.6,5.75),(1.3,5.9),(0,5.9)],n=40)+M.batch_boolean([box(6.6,.45,1.3,.05,(0,0,4.0)).rotate((0,0,90*i)) for i in range(2)]+[box(5.8,.45,1.4,.05,(0,0,-4.6)).rotate((0,0,90*i)) for i in range(2)],add_); S.add('throttle valve, balanced, two discs','bronze',vlv-cyl(.82,1.6,c=0,n=16).translate((0,0,5.2))-cyl(1.12,1.5,c=0,n=16).translate((0,0,-4.65)),P(xb,0,zb))
    pz=147.5; px=xb-4.6; zr=float(rodz(px)); S.add('throttle stem','turned',cyl(1.1,zb-3.95-pz-.9),P(xb,0,(zb-3.95+pz+.9)/2)); S.add('throttle stem nut','steel',nut(.8),P(xb,0,zb+5.9)); S.add('throttle stem end','turned',stud(.8,1.05),P(xb,0,zb+5.9)); S.add('throttle stem jaw','forged',box(1.9,2.6,2.4,.15,(0,0,.2))-box(3,1.05,2.13,0,(0,0,-.185))-cyl(.76,5,'y',c=0)-cyl(1.12,2,c=0,n=16).translate((0,0,1.9)),P(xb,0,pz))
    S.add('bell crank','forged',ext(bar((0,0),(4.6,0),1.35,.85),.95,'y',[(0,0,1.5),(4.6,0,.76)],.05)+ext(bar((0,0),(0,zr-pz),1.35,.95),.95,'y',[(0,0,1.5),(0,zr-pz,.9)],.05)-cyl(1.5,3,'y',c=0),P(px,0,pz)); S.add('bell crank shaft','turned',cyl(1.5,7.4,'y'),P(px,0,pz)); S.add('bell crank shaft collar','steel',tube(2.4,1.53,.5,'y'),[P(px,y,pz) for y in(-3.4,3.4)]); S.add('bell crank shaft taper pin','turned',taperpin(.3,2.7),[P(px,y,pz) for y in(-3.4,3.4)])
    S.add('throttle stem pin','turned',cyl(.75,3.2,'y'),P(xb,0,pz)); S.add('throttle stem pin cotter','steel',cotter(.14,1.2),P(xb,1.42,pz,rz=90))
    zd=L.SBZ+29; ze=zb-9.2; bl=xs-4.85-px; brk=cyl(2.8,.9,'y')+ext([(-.9,-1.0),(.9,-1.0),(2.6,-.2),(4.,.75),(bl-.6,1.6),(bl-.6,4.2),(bl-1.4,4.2),(0,1.35)],.7,'y')+box(.8,3.4,4.,.1,(bl-.4,0,2.4))+cyl(1.7,1.25,'y')-cyl(1.52,3,'y',c=0); S.add('bell crank bracket','cast',brk,[P(px,y,pz) for y in(-2.1,2.1)]); S.add('bell crank bracket tap bolt','steel',head(.5)+shank(.5,1.3),[face(px+bl-.8,y,pz+z,(-1,0,0)) for y in(-3.3,3.3) for z in(1.2,3.6)])
    # standpipe and elbow, with the flat pad that carries the crank bracket; walls .45 in and 5/8 in bolts leave room for a spanner beside the pipe (assumed)
    ep=path([(xs,0,ze-.1),(xs,0,zd),(xs+14.4,0,zd)],8.,7.5); pad=box(5.4,7.8,4.6,.2,(xs-4.85+2.7,0,pz+2.4)); eo=pipe(ep,9.4,0,40)+cyl(12.9,1.,at=(xs,0,ze-.6),n=40)+cyl(12.9,1.,'x',at=(xs+13.9,0,zd),n=40)+pad; eb=circle(8,5.8,(xs+13.4,0,zd),(-1,0,0),22.5)
    S.add('standpipe joint tap bolt','steel',head(.625)+shank(.625,2.05),fb); S.add('standpipe joint ring','copper',tube(9.6,8.3,.1),P(xs,0,ze-.05)); S.add('standpipe and elbow','cast',drill(drill(eo-pipe([(xs,0,ze+.5)]+ep[1:-1]+[(xs+15.,0,zd)],8.5,0,40),[t@P(0,0,-1) for t in fb],.6,.2,2),eb,.66,1.5,1.5))
    # dry pipe in two lengths, 8 1/2 in inside
    x0=xs+14.5; S.add('dry pipe joint ring','copper',tube(9.4,8.5,.1,'x'),P(x0-.05,0,zd)); S.add('dry pipe flange','cast',drill(flange(12.9,9.1,1.),circle(8,5.8,start=22.5),.66),face(x0,0,zd,(1,0,0),0)); S.bolts('dry pipe flange bolt',.625,eb,2.1)
    xm=62.; xe=149.9; sr=[face(xm+dx,4.85*math.cos(t),zd+4.85*math.sin(t),(0,math.cos(t),math.sin(t))) for k,dx in enumerate((-4.2,-1.8,1.8,4.2)) for t in circ(14,k*PI/14)]; dh=lambda s: drill(s,sr,.53,1,1.2)
    S.add('dry pipe, back length','forged',dh(tube(9.1,8.5,xm-x0-.1,'x',n=40).translate(((x0+xm)/2,0,zd))),tag='printed'); S.add('dry pipe, front length','forged',dh(tube(9.1,8.5,xe-xm-.1,'x',n=40).translate(((xe+xm)/2,0,zd))),tag='printed'); S.add('dry pipe sleeve','forged',dh(tube(9.7,9.12,11,'x',n=40).translate((xm,0,zd)))); S.add('dry pipe sleeve rivet','forged',thru(.5,.6),sr)
    cr=[face(145.9,4.95*math.cos(t),zd+4.95*math.sin(t),(0,math.cos(t),math.sin(t))) for t in circ(12)]; S.add('dry pipe collar at the tube sheet','forged',rev([(4.56,0),(4.95,0),(4.95,1.7),(6.6,1.8),(6.6,2.6),(4.56,2.6)],'x',40).translate((145.1,0,zd))); S.add('dry pipe collar rivet','forged',thru(.5,.7),cr); S.add('dry pipe collar tap bolt','steel',head(.625)+shank(.625,2.4),circle(10,5.85,(149.4,0,zd),(1,0,0),18))          # put in from the smokebox side, through the outer step of the ring the header is drawn against
    for x in(-3.,24.,87.5,137.):          # hangers as Fig. 218 of the 1916 Dictionary: 3 in iron, feet 15 in out, a cap under the pipe
        ri=float(r2(x) if x<71 else r3(x))-.9375; zz=lambda y: float(jc(x))+math.sqrt(ri**2-y*y)-.27; U=[(15.8,zz(15.8)),(13.4,zz(13.4)),(12.2,zz(12.2)-.9),(8.,zd+.27),(5.05,zd+.27)]+[(4.82*math.cos(t),zd+.27+4.82*math.sin(t)) for t in np.linspace(.12,PI/2,9)]; U+=[(-y,z) for y,z in U[-2::-1]]; lw=[(7.2,zd-.27),(5.05,zd-.27)]+[(4.82*math.cos(t),zd-.27-4.82*math.sin(t)) for t in np.linspace(.12,PI-.12,17)]+[(-5.05,zd-.27),(-7.2,zd-.27)]
        S.add('dry pipe hanger','forged',ext(ribbon(U,.5),3,'x').translate((x,0,0)),tag='scaled'); S.add('dry pipe hanger cap','forged',ext(ribbon(lw,.5),3,'x').translate((x,0,0)),tag='scaled'); S.bolts('dry pipe hanger bolt',.625,[P(x,s*6.45,zd+.52) for s in(1,-1)],1.04); ro=float(rout(x)); g=ro-ri+.5; S.add('dry pipe hanger rivet','forged',thru(.875,g),[pl(x+dx,90+s*math.degrees(math.asin(14.6/ro)),ro) for s in(1,-1) for dx in(-.75,.75)])
    # rod back to the cab
    xa=-235.7; zz=lambda x: float(rodz(x)); S.add('throttle rod','turned',pipe([(xa,0,zz(xa)),(px-2.9,0,zz(px-2.9))],1.5,0,16)); S.add('throttle rod jaw','forged',ext(bar((0,0),(-2.6,0),1.05,.95),2.6,'y',[(0,0,.9)],.05)-box(2.6,1.05,3,0,(.2,0,0))-cyl(1.52,1.6,'x',c=0,n=16).translate((-3.7,0,-.03)),P(px,0,zr)); S.add('throttle rod pin','turned',cyl(.89,3.3,'y'),P(px,0,zr)); S.add('throttle rod pin cotter','steel',cotter(.14,1.2),P(px,1.48,zr,rz=90)); S.add('throttle rod adjusting sleeve','steel',_hx(2.7,4.4).translate((0,0,-2.2))-cyl(1.52,9,c=0,n=20),P(-66,0,zz(-66),ry=90)); S.add('throttle rod lock nut','steel',nut(1.5),[P(-63.5,0,zz(-63.5),ry=90),P(-68.5,0,zz(-68.5),ry=-90)])
def washout(d=2.25):
    "square head on a plug that tapers inward, as a plug must to be screwed tight, in its sleeve ring"
    return {'washout sleeve':('brass',rev([(d*.42,0),(d*.78,0),(d*.74,.42),(d*.42,.42)],n=24)),'washout plug':('brass',rev([(0,.2),(d*.45,.2),(d*.47,.62),(0,.62)],n=24)+box(.95,.95,1.0,.08).translate((0,0,1.05)))}
def feed(S):
    # the injectors stand in the cab; their feed pipe runs forward inside the boiler and lets the water fall in front, past the hottest tubes
    # two of them, one for each injector (Engineering 1916, plate XIV, figs. 10 and 11): between the crown stays, on through the steam room and down at x 112; places scaled, 2 1/2 in outside. In front they lie clear of the tops of the tubes
    from scipy.interpolate import interp1d
    A=[(-79.9,YFP,147.3),(-60,YFP,147.5),(-36,YFP,147.4),(20,27.6,146.),(66,26.6,143.9),(98,24.2,142.6),(110,23.,142.3),(112.4,23.,139.6)]; at=interp1d([q[0] for q in A],np.array(A)[:,1:].T)
    for s in(1,-1):
        q=path([(x,s*y,z) for x,y,z in A],2.2); c=pipe(q,2.5,0,22)-pipe([(-81,s*YFP,147.3)]+q[1:-1]+[(112.4+.9,s*23.,138.6)],2.07,0,22); S.add('inside feed pipe, front length','copper',c,tag='scaled'); S.add('feed pipe union tail','brass',tube(3.85,2.56,2.6,'x',n=24).translate((-79.5,s*YFP,147.3)))
        y,z=at(-12.); S.add('feed pipe coupling','brass',_hx(3.7,3.2).translate((0,0,-1.6))-cyl(2.52,9,c=0,n=24),face(-12.,s*float(y),float(z),(1,-s*.006,-.027)))
        for x in((-47.,6.,62.) if s>0 else(-47.,-22.,74.6,100.)):
            y,z=[float(v) for v in at(x)]; ri=float(r1(x) if x<XL1 else r2(x) if x<XL2 else r3(x))-(1. if x<XL1 else .9375); zt=lambda v: float(jc(x))+math.sqrt(ri**2-v*v)-.2; b=1.47; U=[(y-3.8,zt(y-3.8)),(y-b,zt(y-b)),(y-b,z)]+[(y-b*math.cos(t),z-b*math.sin(t)) for t in np.linspace(.2,PI-.2,11)]+[(y+b,z),(y+b,zt(y+b)),(y+3.6,zt(y+3.6))]
            S.add('feed pipe hanger','forged',ext(ribbon([(s*u,v) for u,v in U],.38),2.2,'x').translate((x,0,0)),tag='scaled'); ro=float(rout(x)); S.add('feed pipe hanger rivet','forged',thru(.75,ro-ri+.38),[pl(x,math.degrees(math.acos(s*v/ro)),ro) for v in(y-2.7,y+2.75)])
YFP=27.8          # where the two feed pipes pass the front end of the box, between the outer rows of crown stays
GUS=(50.2,65.9,82.,98.,114.1,129.8)                                                    # angles of the six roof gussets: so that the long stays pinned to them pass between the rows of crown stays; about as fig. 14 of 1916 has them
GX1=lambda a: -61.6 if abs(a-90)<20 else -55.2          # front tip; fig. 10 draws it to -55, but the two middle ones stop at the flange of the dome
GXS=lambda a: np.linspace(-74.2,GX1(a)-1.4,4 if abs(a-90)<20 else 5)
GRV=lambda: [pl(x,a+u*math.degrees(1.95/44.5),44.5) for a in GUS for u in(1,-1) for x in GXS(a)]
LPIN=[(b,x,z,(z-121)/math.sin(b*D2R)) for b,x,z in((82.,-73.6,158.),(82.,-69.5,151.6),(65.9,-73.6,155.5),(65.9,-69.5,150.),(50.2,-71.,149.))]      # pins of the long stays: angle of the gusset, x, z, distance from the axis. Upper x -73.6, lower -69.5 (fig. 10)
def gussets(S):
    # plates hung in the roof of the dome course behind the dome; they hold the flat front of the Belpaire roof to the barrel (outline from the section on p. 344, angles as Fig. 218 of the 1916 Dictionary)
    for a in GUS:
        x1=GX1(a); X=GXS(a); rv=[(x,-1.75) for x in (X[1:]+X[:-1])/2]+[(X[0]+.2,-1.75)]; hole=M.batch_boolean([cyl(.8,6,'y',c=0,n=10).translate((x,0,z)) for x,z in rv],add_); pt=ext(outline([(-75.8,-.18),(x1,-.18),(x1,-1.9 if x1<-60 else -1.2),(-64.9,-14.5),(-70.8,-14.5),(-75.8,-6.5)] if abs(a-90)<38 else [(-75.8,-.18),(x1,-.18),(x1,-1.2),(-64.9,-14.5),(-73.6,-14.5),(-73.6,-4.8),(-75.8,-4.)],.7,4),.5,'y')-hole          # fig. 10, scaled
        an=lambda s: (ext([(s*.26,-.16),(s*3.2,-.16),(s*3.2,-.56),(s*.66,-.6),(s*.66,-3.1),(s*.26,-3.1)],x1+75.8,'x').translate(((x1-75.8)/2,0,0))-hole)-M.batch_boolean([cyl(.9,6,c=0,n=10).translate((x,s*1.95,0)) for x in X],add_)
        T=np.eye(4); c,q=math.cos(a*D2R),math.sin(a*D2R); T[:3,1]=(0,q,-c); T[:3,2]=(0,c,q); T[:3,3]=(0,43.5*c,121+43.5*q); S.add('roof gusset plate','forged',pt-M.batch_boolean([cyl(1.28,3,'y',c=0,n=20).translate((x,0,rho-43.5)) for b,x,z,rho in LPIN if abs(b-min(a,180-a))<.1],add_),T,tag='scaled')
        for s in(1,-1): S.add('roof gusset angle','forged',an(s),T)
        S.add('roof gusset angle rivet','forged',thru(.75,1.32),[T@face(x,.66,z,(0,1,0)) for x,z in rv])
    S.add('roof gusset shell rivet','forged',thru(.875,1.56),GRV())
# ================================================================= lagging: magnesia blocks in two layers, joints broken, held by wire
ZL=lambda x: -79.97+(x-111.8)/1.17                                                    # x of the sloping throat edge of the jacket at height z
def hip(x,a):
    """jacket radius over the hips at x (-81.9 to -68.9) and angle a. The square outline goes over into the round one normal by normal: every place keeps the direction it faces, and the radius of the corner grows
    evenly from that of the firebox jacket to that of the barrel, as in a sheet bent over the lagging. Round from x -70.2 on, so that the band lies on it all round"""
    k=getattr(hip,'t',None)
    if k is None:
        from scipy.spatial import ConvexHull
        p=fline(-81.9,1.85,np.linspace(88.4,150,40),12,60)-np.array((0,121.)); h=p[ConvexHull(p).vertices]; h=np.roll(h,-int(np.argmin(h[:,1]-1e3*(h[:,0]>0))),axis=0)          # from the foot of the left side over the roof to the right
        e=np.diff(h,axis=0); n=np.unwrap(np.arctan2(-e[:,0],e[:,1])); q=np.repeat(h,2,axis=0)[1:-1]; f=np.repeat(n,2); lo,hi=np.radians(-60),np.radians(240)
        f=np.concatenate([np.linspace(lo,f[0],40)[:-1],f,np.linspace(f[-1],hi,40)[1:]]); q=np.concatenate([np.repeat(q[:1],39,0),q,np.repeat(q[-1:],39,0)]); F=np.linspace(0,1,9)          # (the way a place faces, where it lies on the square outline); a corner of the polygon faces every way between its two sides
        f2=np.concatenate([a_+(b_-a_)*F[:-1] for a_,b_ in zip(f,f[1:])]+[f[-1:]]); q2=np.concatenate([a_+(b_-a_)*F[:-1,None] for a_,b_ in zip(q,q[1:])]+[q[-1:]]); u=p-0.; hip.t=k=(f2,q2); tp=np.degrees(np.unwrap(np.arctan2(u[:,1],u[:,0]))); tp-=360*round(float(tp[0]+37)/360); hip.p=(tp[np.argsort(tp)],np.hypot(u[:,0],u[:,1])[np.argsort(tp)]); hip.c={}
    s=float(np.clip((x+81.9)/11.7,0,1)); s=s*s*(3-2*s); c=getattr(hip,'c',None)
    if c is None: hip.c=c={}
    if s not in c: v=(1-s)*k[1]+s*46.35*np.c_[np.cos(k[0]),np.sin(k[0])]; th=np.degrees(np.unwrap(np.arctan2(v[:,1],v[:,0]))); th=np.maximum.accumulate(th+np.arange(len(th))*1e-9); c[s]=(th,np.hypot(v[:,0],v[:,1]))
    if 0. not in c: hip(-81.9,a)
    return ip(a,*c[s])-(1-s)*max(0.,float(ip(a,*c[0.])-ip(a,*hip.p)))          # the sides of the box are a little hollow; the hollow runs out with the corner
def slope_cut(): return ext([(-300,60),(ZL(60),60),(ZL(109.7),109.7),(-81.9,109.7),(-81.9,200),(-300,200)],140,'y')          # everything behind and above the sloping throat edge
PLG=lambda: [onj(115.8,128,.15),onj(XBW,270,.15)]          # washout plugs of the barrel: the one on the front course shows on the photograph of the Dictionary, D244, and as a boss on fig. 9 of plate XIV; the one in the belly is measured on fig. 10; the opening at x -74 is a hand hole, below. Two on top at x 21, without source or reason, are gone
HHB=((-74.,270),(112.,270))          # hand holes in the belly. Fig. 10 draws an opening 1 ft 7 3/8 behind the first belly brace, with a round liner about 23 in across, and does not name it: that it is a hand hole is our reading; the other one is assumed
SPL=[]                              # none on the plate of 1916; before, four assumed:                                  # washout plugs on the seat bushings of the firebox builder; the photograph shows none of them, so they stay under the jacket
def corner(x,s): c=_fb(x,2.); a=.9; return face(x,s*(c[4]+c[2]*math.cos(a)),c[5]+c[2]*math.sin(a),(0,s*math.cos(a),math.sin(a)))
CRN=lambda: [corner(x,s) for x,s in((-223.,-1),(-160.,-1),(-97.,-1),(-191.5,1),(-128.5,1))]      # washout plugs on the shoulders of the roof, three right and two left: Engineering 1916, plate XIV, figs. 11 and 13, 5 ft 3 in apart
SKX=(-205.1,-125,-44,33.5,113); RZ=135.0                                                  # hand rail post sockets: height 1 ft 5 5/16 in above the smokebox centre, Engineering 4 August 1916, fig. 4; x scaled from fig. 2 (that at -125 stands at -122.5 there; moved clear of the jacket band, the hindmost 1.1 back, between two flexible stays)
def skt(x): a=180-math.degrees(math.asin((RZ-jc(x))/float(jr(x)))); return face(x,-fside(x,1.85,RZ)-.02,RZ,(0,-1,0)) if x<-82 else face(*onj(x,a,.15)[:3,3],(0,-1,0))
MIR=np.diag([1.,-1,1,1])
PMP=[(-41.5+u,z) for u in(-9,9) for z in(90.5,99.5)]                                   # feet of the air pump bracket (brakes builder), left side
PST=lambda: [face(x,48.8,z+q,(0,1,0)) for x,z in PMP for q in(-1.2,1.2)]
@functools.lru_cache(None)
def pen():
    "all that stands through the covering: (place, axis along its z, diameter or solid, L lagging or J jacket or both)"
    o=[(t,3.6,'LJ') for t in PLG()+CRN()]+[(onj(x,a),8.75,'LJ') for x,a in HHB]+[(face(x,s*46.5,z,(0,s,fslope(x,z))),3.6,'L') for x,z in SPL for s in(1,-1)]+[(P(-107.,s*21.,77.6),box(7.,9.,7.2),'LJ') for s in(1,-1)]+[(face(x,-46.5,z,(0,-1,0)),2.2,'LJ') for x in(-228.,-224.,-220.) for z in(101.3,97.55)]+[(m@skt(x),1.62,'LJ') for x in SKX for m in(np.eye(4),MIR)]
    o+=[(P(-231,-48.,111.9),box(15.6,9.2,5.9,0,(-4,-2,0)),'LJ')]          # end of the reverse gear bed (backhead builder)
    o+=[(P(-118,0,163.),.95,'LJ'),*[(P(-103,s*10.,165),10.7,'LJ') for s in(1,-1)],(P(-218.6,0,162),box(10.4,12.,20,.3),'LJ')]+[(t@P(0,0,d),1.12,'J') for t in PST() for d in(-8,-15)]+[(face(x,44.6,z,(0,1,0)),box(5.1,5.3,9),'L') for x,z in PMP]
    try:          # the caps of the stays (firebox builder) stand in pockets in the blocks
        for p in K_.load_all(['firebox']):
            if 'stay cap' in p['name']: o+=[(T,3.0,'C') for T in p['T']]
            if p['name'] in('staybolt','staybolt, painted head','throat flange rivet','mud ring rivet'): o+=[(T,1.75,'B') for T in p['T']]
            if p['name']=='cross stay nut': o+=[(T,2.9,'C') for T in p['T'] if T[1,2]*T[1,3]>0]
    except Exception: pass
    return [(np.asarray(t,float),np.asarray(t,float)[:3,3],q if isinstance(q,M) else cyl(q,9 if w not in 'CB' else 3.4 if w=='C' else 1.,c=0,n=10 if w in 'CB' else 24),w) for t,q,w in o]
def clear(g,w='L'):
    if g.is_empty(): return g
    b=g.bounding_box(); lo=np.array(b[:3])-3.2; hi=np.array(b[3:])+3.2; c=[q.transform(t[:3]) for t,p,q,k in pen() if (w in k or w=='L' and k=='C') and (p>lo).all() and (p<hi).all()]; return M.batch_boolean([g]+c,sub_) if c else g
uni_=lambda l: M.batch_boolean(list(l),add_)
def wcut(x0,x1,g):
    for x in WC:
        if x1>x-3.2 and x0<x+3.2: g=g-uni_([ring([x-3.2,x+3.2],34.,52.,a0-(5.2 if x<100 else 1.2),a1+(5.2 if x<100 else 1.2),18) for a0,a1 in tarc(x)])
    return g
def lagging(S):
    gap=.045; NB=22; da=360/NB; dcyl=cyl(52.2,60,at=(L.X_DOME,0,170),c=0,n=64); straps=[(-81,-11,0),(-81,-11,180),(-5,66,126),(71.5,142,38)]
    def near(x0,x1,a0,a1): return any(x1>s0+1 and x0<s1-1 and min(abs((a0+a1)/2-s-360*k) for k in(-1,0,1,2))<(a1-a0)/2+9.2 for s0,s1,s in straps)
    def put(name,x0,x1,a0,a1,ri,ro):
        g=ring([x0+.03]+[k for k in(XL1,XLAP,XL2) if x0+1<k<x1-1]+[x1-.03],ri,ro,a0+gap,a1-gap,3)
        if x1>-62 and x0<-10 and 40<(a0+a1)/2<140: g=g-dcyl
        g=clear(g)
        if a1>214 and a0<326: g=wcut(x0,x1,g)
        for q in g.decompose():
            if q.volume()>1: S.add(name,'lagging',q)
    XI=[-69,-40,-10.8,None,-3.5,19.5,43,65.4,None,72.5,95,118.5,142]; XO=[-69,-54,-25,4,30,56,82,108,130,142]
    for x0,x1 in zip(XI,XI[1:]):
        if x0 is None or x1 is None: continue
        for i in range(NB):
            a0=i*da; a1=a0+da; b=1.3 if near(x0,x1,a0,a1) else .05
            if x0<-12 and b>1: continue
            if b>1:          # over a butt strap there is room for the inner layer only where the covering is thick enough
                q=[u for u in np.linspace(x0,x1,41) if float(jr(u)-rout(u))>2.4]
                if len(q)<8: continue
                x1_=q[-1]
            else: x1_=x1
            put('inner lagging block',x0,x1_,a0,a1,lambda x: float(rout(x))+b,lambda x: float(jr(x))-.97)
    for x0,x1 in zip(XO,XO[1:]):
        for i in range(NB): a0=(i+.5)*da; a1=a0+da; b=1.3 if near(x0,x1,a0,a1) else .7; put('outer lagging block',x0,x1,a0,a1,lambda x: max(float(jr(x))-.93,float(rout(x))+b),lambda x: float(jr(x))-.16)
    for i in range(NB):          # over the hips
        a0=i*da; a1=a0+da; w=lambda a: a if a<270 else a-360; A=sorted(set(np.linspace(a0+gap,a1-gap,7).tolist()+[q for q in(193.45,193.86,346.14,346.55) if a0+.3<q<a1-.3])); X=np.r_[np.linspace(-81.35,-77.3,12),np.linspace(-76.,-69.06,5)]; inn=1.35 if near(-81,-69,a0,a1) else .2; f=lambda x,a: float(hip(x,w(a)))-.24 if -13.5<w(a)<193.5 else 46.19
        G=lambda r: [[(x,r(x,a)*math.cos(a*D2R),121+r(x,a)*math.sin(a*D2R)) for x in X] for a in A]; S.add('hip lagging block','lagging',clear(skin(G(lambda x,a: min(f(x,a)-.04,max(44.5,hipr(x,w(a)) if -15<w(a)<195 else 44.5)+inn)),G(f))))          # where the casing comes down to the sheet the lagging runs out thin
    for ri,ro,o in((44.55,45.38,0),(45.42,46.2,.5)):          # belly of the dome course behind x -82, down to the throat
        for i in range(10):
            a0=198.5+(i+o)*14.3; a1=min(a0+14.3,341.5)
            if a1-a0<3: continue
            G=lambda r: [[(x,r*math.cos(a*D2R),121+r*math.sin(a*D2R)) for x in(max(-117,ZL(121+46.35*math.sin(a*D2R))+.6),-81.6)] for a in np.linspace(a0+gap,a1-gap,4)]; S.add('belly lagging block','lagging',clear(skin(G(ri),G(ro)),'B'))
    XF=[-231.6,-206,-181,-156,-131,-106,-82.1]; ZS=[88.2,99,110,121,132,143]; line=slope_cut()          # firebox: sides and roof
    for lay,(d0,d1) in enumerate(((.7,1.16),(1.2,1.64))):
        for k in range(6):
            x0,x1=XF[k]+.03,XF[k+1]-.03
            if lay and k<5: x1+=6
            if lay and k: x0+=6
            for j in range(6):
                z0=ZS[j]+(5.5 if lay and j else 0)+(1.7 if j==0 and k==4 else 0); z1=(ZS[j+1]+(5.5 if lay else 0) if j<5 else None)
                Q=(lambda x,d: [(fside(x,d,z),z) for z in np.linspace(z0+gap,fcz(x,d),3)]+[tuple(q) for q in fline(x,d,(),5,16)[1:5]]) if j==5 else (lambda x,d: [(fside(x,d,z),z) for z in np.linspace(z0+gap,z1-gap,4)])
                G=lambda d: np.array([[(x,*q) for q in Q(x,d)] for x in(x0,x1)]).transpose(1,0,2); g=skin(G(d0),G(d1))
                if k==5 and j<3 or lay and k==4 and j<1: g=g^line
                for h in(g,g.mirror((0,1,0))):
                    for q in clear(h).decompose():
                        if q.volume()>1: S.add('firebox side lagging block','lagging',q)
            for j in range(6):
                n=6; w=(.5/n if lay else 0); u0,u1=j/n+(w if lay and j else 0),(j+1)/n+(w if lay and j<n-1 else 0)
                def Q(x,d): p=fline(x,d,(),5,25)[4:-4]; s=np.linspace(0,1,len(p)); return [(ip(u,s,p[:,0]),ip(u,s,p[:,1])) for u in np.linspace(u0+.001,u1-.001,4)]
                G=lambda d: np.array([[(x,*q) for q in Q(x,d)] for x in(x0,x1)]).transpose(1,0,2); g=skin(G(d0),G(d1)); [S.add('firebox roof lagging block','lagging',q) for q in clear(g).decompose() if q.volume()>1]
    for x in(-61.5,-47,-19,-3,11,33.5,48,77,90,116,136):          # iron wires round the blocks
        r=float(jr(x))-.105; a,b=(118,422) if -62<x<-10 else (0,358); S.add('lagging wire','steel',pipe([(x,r*math.cos(t),jc(x)+r*math.sin(t)) for t in np.radians(np.linspace(a,b,64))],.09,0,5))
    F_=[fline(-231.62,d,np.linspace(88.4,150,25),7,18) for d in(.06,1.66)]
    for q in clear(skin([[(x,*p) for x in(-231.66,-231.6)] for p in F_[0]],[[(x,*p) for x in(-231.66,-231.6)] for p in F_[1]])).decompose():
        if q.volume()>.05: S.add('lagging end strip','paint_black',q,tag='assumed')
    for x in(-225,-212,-194,-175,-150,-138,-115): S.add('lagging wire','steel',pipe([(x,y,z) for y,z in fline(x,1.665,np.linspace(89,150,25),7,18)],.09,0,5))
# ================================================================= jacket: separate sheets with laps, screws, and bands 3 in wide over the ends of the sheets
XB=[-68.4,-8.1,70.5,149.2]                                                            # few and faint, as on the photograph; the band at -8 is seen there (S), the others are assumed
def notched(a):
    "the foot angle is cut out round the stay heads, caps and rivets it meets"
    c=[cyl(d,5.,c=0,n=12).transform(T[:3].astype(float)) for p in K_.load_all(['firebox']) for d in [{'staybolt, painted head':1.8,'flexible stay cap, painted':3.0,'throat flange rivet':1.7}.get(p['name'])] if d for T in p['T'] if T[1,3]>0 and 84<T[2,3]<90.5]
    return a-M.batch_boolean(c,add_) if c else a
def jacket(S):
    dh=cyl(40.4,60,at=(L.X_DOME,0,170),c=0,n=64); e=.05
    for k,(x0,x1) in enumerate(zip(XB,XB[1:])):
        x0=x0+e if k else -68.8; x1=x1-e if k<2 else 150.6; m=max(4,int((x1-x0)/3.4)); xs=sorted(set(np.linspace(x0,x1,m).tolist()+[q for q in(XL1,142.6) if x0+1<q<x1-1])); A,B=(100,242) if k%2==0 else(82,240); o=.005; a_,b_=wave(2*k),wave(2*k+1)
        g1=ring(xs,lambda x: float(jr(x))-TJ,jr,A,B,40,a_); g2=ring(xs,lambda x: float(jr(x))+o+.02,lambda x: float(jr(x))+o+.02+TJ,B-2.2,A+362.2,54,b_)
        for nm,g in(('right',g1),('left',g2)):
            g=clear(g-dh if k==0 else g,'J')
            g=wcut(x0,x1,g)
            S.add(f'jacket sheet, barrel, {nm}','paint_green',max(g.decompose(),key=lambda q:q.volume()),tag='scaled')
        n=int((x1-x0-5)/3.4); xx=[x0+2.5+(x1-x0-5)*i/n for i in range(n+1)]; S.add('jacket screw','paint_green',scr(),[onj(x,a,o+.02+TJ,23*i) for i,x in enumerate(xx) for a in(B-1.1,A+1.1) if not(k==0 and a<130 and abs(x-L.X_DOME)<24)])
    S.add('jacket front closing ring','paint_green',tube(83.9,82.46,.18,'x',n=128).translate((150.5,0,float(jc(150.5)))))
    ang=ext([(0,0),(1.9,0),(1.9,.22),(.24,.22),(.24,1.35),(0,1.35)],1.9,'y')-cyl(.55,2,'x',c=0,n=12).translate((0,0,.82)); g_,t_=.175,.07          # angle lug, local x along the girth
    def spin(T,d): u=T[:3,:3].T@np.array(d,float); return T@P(rz=math.degrees(math.atan2(u[1],u[0])))
    for k,x_ in enumerate(XB):          # two halves, drawn up by a clamp at either side of the belly
        r=float(jr(x_))+g_; h=r+t_
        # two of them show on the photograph as dark lines with the clip on the near side under the hand rail; the others are flush, with their clips under the belly
        dark=k in(1,3); cl=(180-math.degrees(math.asin((127.5-float(jc(x_)))/float(jr(x_)))),270.) if dark else (230.,310.)
        for a,b in((cl[1]-356.4,cl[0]-3.6),(cl[0]+3.6,cl[1]-3.6)): S.add('jacket band','paint_black' if dark else 'paint_green',ring([x_-1.25,x_-1.2,x_+1.2,x_+1.25],lambda q: float(jr(q))+g_,lambda q: float(jr(q))+g_+(t_ if abs(q-x_)<1.22 else t_-.03),a,b),tag='scaled')
        for ac in cl:
            n=np.array((0,-math.sin(ac*D2R),math.cos(ac*D2R)))
            for sg in(1,-1): T=spin(pl(x_,ac+sg*3.65,h),n*sg); S.add('band clamp lug','paint_black',ang,T); S.add('band clamp lug rivet','paint_black',rivet(.3),[T@P(1.,s*.6,.22) for s in(1,-1)])
            off=h*3.65*D2R; rb=(h+.82)*math.cos(3.65*D2R); c=np.array((x_,rb*math.cos(ac*D2R),jc(x_)+rb*math.sin(ac*D2R))); S.bolts('band clamp bolt',.5,[face(*(c+n*(off+.25)),n)],2*off+.5,mat='paint_black')
    # hip casing, pressed, from the Belpaire corners to the round barrel (Fig. 253 of the 1916 Dictionary shows the one of the E6s), and the plates that close its heels
    X=np.linspace(-81.9,-68.9,27); A=np.linspace(-13.9,193.9,240); G=lambda e: [[(x,(hip(x,a)+e)*math.cos(a*D2R),121+(hip(x,a)+e)*math.sin(a*D2R)) for x in X] for a in A]; S.add('hip casing','paint_green',clear(skin(G(0),G(TJ)),'J'),tag='scaled')
    for s,a in((1,-13.9),(-1,193.9)): c,q=math.cos(a*D2R),math.sin(a*D2R); I=np.array([[(x,46.37*c,121+46.37*q),(x,(hip(x,a)+.02)*c,121+(hip(x,a)+.02)*q)] for x in X[:-1]]); S.add('hip casing heel plate','paint_green',skin(I,I+np.array((0,-q,c))*(.1*(-1 if s>0 else 1))))
    S.add('hip casing screw','paint_green',scr(),[pl(-80.6,a,float(hip(-80.6,a))+TJ) for a in np.linspace(-12,192,53)])
    # belly behind the hip casing, down to the throat
    S.add('belly jacket sheet','paint_green',clear(ring(np.linspace(-81.9,-68.9,5),46.225,46.35,194,346,40,wave(20)),'J')); G=lambda r: [[(x,r*math.cos(a*D2R),121+r*math.sin(a*D2R)) for x in(max(-117.4,ZL(121+46.35*math.sin(a*D2R))),-81.)] for a in np.linspace(196,344,40)]; S.add('belly jacket sheet, throat','paint_green',skin(G(46.38),G(46.5))); S.add('jacket screw','paint_green',scr(),[pl(-81.4,a,46.5) for a in np.linspace(202,338,30)])
    # firebox: three bays; the roof sheet laps over the side sheets under the corner
    XF=[-232.4,-167.,-122.,-81.95]; cut=slope_cut(); zz=(FBZ,)+tuple(np.linspace(93,143,12)); zl=lambda x: fcz(x,1.85)-1.5; wv=lambda f,pts: [(x,y*(1+f(x,z)/47),z+(f(x,y+50) if abs(y)<34 else 0)) for x,y,z in pts]
    for b,(x0,x1) in enumerate(zip(XF,XF[1:])):
        x0+=e*(b>0); x1-=e*(b<2); xs=np.linspace(x0,x1,int((x1-x0)/4)); f=[wave(30+3*b+j) for j in range(3)]
        for s,nm in((1,'left'),(-1,'right')):
            G=lambda d: np.array([wv(f[(s+1)//2],[(x,s*fside(x,d,z),z) for z in list(zz)+list(np.linspace(143,zl(x),5)[1:])]) for x in xs]).transpose(1,0,2); g=skin(G(1.725),G(1.85)); S.add(f'jacket sheet, firebox side, {nm}','paint_green',clear(g^cut if x1>-100 else g,'J'))
        H=lambda d: np.array([wv(f[2],[(x,*q) for q in fline(x,d,[zl(x)-1.6],9,26)]) for x in xs]).transpose(1,0,2); r=skin(H(1.875),H(2.)); S.add('jacket sheet, firebox roof','paint_green',clear(r,'J'))
        n=int((x1-x0-5)/3.6); S.add('jacket screw','paint_green',scr(),[face(x,fside(x,2.,zl(x)-.8),zl(x)-.8,(0,1,0),17*i) for i,x in enumerate([x0+2.5+(x1-x0-5)*i/n for i in range(n+1)])],both=True)
        S.add('jacket foot screw','paint_green',scr(),[face(x,fside(x,1.85,FBZ+.9)+.07,FBZ+.9,(0,1,0),31*x) for x in np.arange(x0+3,min(x1,-101),5.)],both=True)
    # closing plate along the sloping throat edge, and the foot angle under the edge of the side sheets
    Z=np.linspace(FBZ,109.7,12); I=np.array([[(ZL(z),math.sqrt(46.35**2-(z-121)**2)+.33,z),(ZL(z),fside(ZL(z),1.85,z),z)] for z in Z]); nn=np.array((1.17,0,-1))/1.539*.1; S.add('throat casing plate','paint_green',skin(I,I+nn),both=True); S.add('throat casing screw','paint_green',scr(),[face(*(q[1]*.93+q[0]*.07+nn-np.array((0,.7,0))),(1.17,0,-1)) for q in I[1:-1]],both=True)
    XA=np.linspace(-232,-101.5,6); st=lambda y0,z0,y1,z1: np.array([[(x,fside(x,y0,z0)+.06,z0),(x,fside(x,y1,z1)+.06,z1)] for x in XA]); [S.add('jacket foot angle','paint_black',q,both=True) for q in notched(skin(st(.04,FBZ-.3,1.84,FBZ-.3),st(.04,FBZ-.02,1.84,FBZ-.02))+skin(st(.04,FBZ-2.,.29,FBZ-2.),st(.04,FBZ-.1,.29,FBZ-.1))).decompose()]; S.add('jacket foot angle stud','paint_black',head(.5),[face(x,fside(x,.44,FBZ-1.3),FBZ-1.3,(0,1,0)) for x in np.arange(-223.1,-104,8.)+np.array([.5]+[0]*12+[1.75,0])],both=True)
    for x in(-230.8,-167.,-122.):          # the last two are seen on the photograph
        G=lambda d: np.array([[(q,*p) for p in fline(q,d+(0 if abs(q-x)<1.22 or d<2.06 else -.03),zz,9,26)] for q in(x-1.25,x-1.2,x+1.2,x+1.25)]).transpose(1,0,2); S.add('jacket band, firebox','paint_green',clear(skin(G(2.03),G(2.1)),'J') if x<-200 else skin(G(2.03),G(2.1)),tag='scaled')
        # the draw bolt hangs below the running board, out of sight and clear of the reach rod: ear at the foot of the band, bolt down to an anchor under the foot angle
        y=fside(x,2.1,88.5); u=x+.5; T=spin(face(u,y,88.03,(0,1,0)),(0,0,1)); S.add('band draw bolt ear','paint_black',ext([(0,0),(1.2,0),(1.2,.22),(.24,.22),(.24,1.35),(0,1.35)],1.45,'y')-cyl(.55,2,'x',c=0,n=12).translate((0,0,.82)),T,both=True); S.add('band clamp lug rivet','paint_black',rivet(.3),[T@P(.72,s*.45,.22) for s in(1,-1)],both=True)
        S.bolts('band draw bolt',.5,[face(u,y+.82,88.27,(0,0,1))],2.63,mat='paint_black',both=True); S.add('band draw bolt anchor','paint_black',box(1.45,2.6,.35,.05,(0,-.7,0))-cyl(.56,1,c=0,n=12),P(u,y+.82,85.81),both=True)
# ================================================================= what stands on the boiler
def fittings(S):
    # washout plugs, square heads, in a sleeve that goes down through the lagging to the sheet; on the photograph only the plug shows, a dark dot in the jacket
    wm={'washout sleeve':'cast','washout plug':'forged'}; wp=washout(2.25); up=lambda l: tube(3.5,1.95,l,c=.05,n=28).translate((0,0,-l/2)); wq={n:(m,q.scale((1,1,.78))) for n,(m,q) in wp.items()}
    def big(at,l,**k): S.kit(wp,at,mats=wm,tag='scaled',**k); S.add('washout sleeve body','cast',up(l),at,**k)
    big(CRN(),2.1)
    for t in PLG(): x=t[0,3]; big([t],float(jr(x))+.15-float(rout(x))+.9)
    S.kit(wp,[face(x,-fside(x,.35,z),z,(0,-1,0)) for x,z in((-138,66.),)],mats=wm,both=True); S.add('belly washout pad','forged',drill(ring([XBW-5,XBW+5],lambda x: float(r3(x))-.95-.75,lambda x: float(r3(x))-.95,262,278,4),[PLG()[-1]],1.95,8,8,28))
    # hand holes: plate inside, yoke, bolt and nut outside (Fig. 245 of the 1916 Dictionary, a Pennsylvania drawing)
    hh=[pl(x,a,float(rout(x))) for x,a in HHB]; [S.add('hand hole casing ring','paint_black',tube(8.6,7.7,float(jr(x)-rout(x))+.3,n=36).translate((0,0,float(jr(x)-rout(x))/2+.17)),pl(x,a,float(rout(x)))) for x,a in HHB]; ov=lambda d,h,z: M.cylinder(h,d/2,d/2,28).scale((1,.86,1)).translate((0,0,z)); yk=ext(outline([(-2.4,.34),(-1.7,.34),(-1.2,.9),(1.2,.9),(1.7,.34),(2.4,.34),(2.4,1.1),(1.1,2.1),(-1.1,2.1),(-2.4,1.1)],.25,4),1.3,'y',c=.08)-cyl(.9,6,c=0,n=16)
    lnr=(ring([-86.,-62.],lambda x: 42.87,lambda x: 43.49,250,290,24)^cyl(23.,20,at=(-74.,0,77.5),c=0,n=48))-cyl(4.4,20,at=(-74.,0,77.5),c=0,n=28)-M.batch_boolean([cyl(1.,20,at=(-84.5,y,77.5),c=0,n=24) for y in(-4.,0,4.)],m3.OpType.Add); LV=[pl(-74.+9.9*math.cos(q),270+math.degrees(9.9*math.sin(q)/44.5),44.5) for q in circ(16,PI/16)]; S.add('hand hole liner','forged',drill(lnr,LV,.93),tag='scaled'); S.add('hand hole liner rivet','forged',thru(.875,1.64),LV)
    S.add('hand hole ring','forged',ov(6.4,.32,.0)-ov(4.4,1,-.3),hh); S.add('hand hole plate','cast',ov(3.9,.3,.0),hh); S.add('hand hole yoke','cast',yk,hh,tag='printed'); S.add('hand hole bolt','turned',stud(.875,3.3,0),hh); S.add('hand hole nut','steel',nut(.875),[t@P(0,0,2.1) for t in hh])
    for x in SKX:          # hand rail sockets, scaled from the photograph; the foot is cut to lie on the jacket
        T=skt(x); q=(rev([(.5,-1.6),(1.55,-1.6),(1.55,.3),(.95,.5),(.95,1.2),(.5,1.2)],n=20)).transform(T[:3]); jk=cyl(2*float(jr(x))+.06,8,'x',c=0,n=160).translate((x,0,jc(x))) if x>-82 else box(8,2*fside(x,1.85,RZ)+.04,12,0,(x,0,RZ)); foot=lambda jk: (q-jk)+tube(1.5,1.0,1.95,n=16,at=(0,0,-.825)).transform(T[:3]); S.add('hand rail post socket','cast',foot(jk),tag='scaled'); S.add('hand rail post socket','cast',foot(cyl(2*float(jr(x))+.33,8,'x',c=0,n=160).translate((x,0,jc(x))) if x>-82 else jk).mirror((0,1,0)),tag='scaled'); S.add('hand rail socket screw','paint_black',scr(.26),[T@P(s*1.22,0,.36) for s in(1,-1)],both=True)
    for x,z in PMP: a=math.degrees(math.asin((z-float(jc(x)))/float(jr(x)))); dn=48.8-float(jr(x))*math.cos(a*D2R)+6.; S.add('pump bracket pad','forged',drill(drill(ring([x-2.45,x+2.45],lambda q: float(rout(q))+.01,lambda q: float(jr(q))-TJ-.02,a-2.9,a+2.9,4),PPR(),.78),[t for t in PST() if (t[2,3]>95)==(z>95)],1.0,1,dn,12))
    for t in PPR(): x=t[0,3]; S.add('pump bracket pad rivet','forged',rev([(0,-float(jr(x))+TJ+.02+float(rout(x))-1.015-.42),(.36,-float(jr(x))+TJ+.02+float(rout(x))-1.015-.36),(.6,-float(jr(x))+TJ+.02+float(rout(x))-1.015),(.375,-float(jr(x))+TJ+.02+float(rout(x))-1.015),(.375,-.02),(0,-.02)],n=10),t)
    for x,z in((15.5,151.2),(26.5,127.2),(15.5,107.2)):          # three black steps up to the sand box, right side (photograph)
        a=180-math.degrees(math.asin((z-jc(x))/float(jr(x)))); q=onj(x,a,.15)[:3,3]; y,zz=float(q[1]),float(q[2]); c=float(jc(x)); R=float(jr(x))+.16; k=lambda e: -math.sqrt(R*R-(zz-c+e)**2)-y; out=min(k(-3.4),k(0),k(2.4))-5.2
        pr=[(k(e),e) for e in np.linspace(-3.4,2.4,6)]+[(k(e)-.45,e) for e in(2.4,.95)]+[(out+.38,.42),(out+.38,-.1),(k(-.8)-1.2,-.1),(k(-3.4)-.45,-3.4)]; S.add('step bracket','paint_black',ext(pr,.5,'x'),[P(x+dx,y,zz) for dx in(-4.6,4.6)],tag='scaled')
        w=k(.8)-out-.7; S.add('step tread','paint_black',box(11.,w,.4,.1)+box(11.,.34,2.3,.1,(0,-w/2+.17,-.95))+M.batch_boolean([box(.34,w,1.9,.1,(e*5.33,0,-.75)) for e in(1,-1)],add_)-M.batch_boolean([box(8.4,.5,1,.05,(0,j*1.1,0)) for j in(-1.5,-.5,.5,1.5)],add_),P(x,y+out+w/2,zz+.72),tag='scaled'); S.add('step tread rib','paint_black',box(8.4,.16,.34,.03),[P(x,y+out+w/2+j*1.1,zz+1.0) for j in(-1,0,1)]); S.add('step bracket foot','paint_black',box(1.9,1.5,.3,.05),[pl(x+dx,a+u,R+.17) for dx in(-3.4,3.4) for u in(-3.2,2.2)]); S.add('step bracket stud','paint_black',head(.5),[pl(x+dx,a+u,R+.32) for dx in(-3.1,3.1) for u in(-3.2,2.2)])
    zr=float(_fb(-118,2.)[0]); S.add('roof post','cast',rev([(0,0),(1.5,0),(1.5,.35),(.7,.5),(.55,1.),(.55,2.7),(.8,2.9),(.8,3.4),(0,3.6)],n=20),P(-118,0,zr),tag='scaled'); S.add('roof post stem','brass',cyl(.9,2.),P(-118,0,zr-1.))
    # ------------------------------------------------------------- two safety valves side by side, each on its own flange with four studs: Engineering 1916, plate XIV, fig. 11 (4 August, p. 98, fig. 2 prints 5 ft 7 in behind the dome)
    zq=_fb(-103.,0); X=(0.,); lean=math.asin(10./zq[1]); TV=[P(-103.,s*zq[1]*math.sin(lean),zq[3]+zq[1]*math.cos(lean)+.02)@P(rx=-s*math.degrees(lean))@P(ry=-math.degrees(math.atan2(6.25,156.94))) for s in(1,-1)]; bore=lambda d,z0=-9,z1=30: M.batch_boolean([cyl(d,z1-z0,c=0,n=28).translate((x,0,(z0+z1)/2)) for x in X],add_)
    def add(n,m,q,at=None): S.add(n,m,q,TV if at is None else [T@t for T in TV for t in at],tag='scaled')
    add('safety valve saddle','cast',(cyl(10.,1.1,at=(0,0,.55),n=48,c=.1)+cyl(6.6,2.3,at=(0,0,1.15),n=40)+cyl(9.6,.8,at=(0,0,1.9),n=48,c=.08))-bore(3.4)); add('safety valve joint','copper',cyl(9.2,.08,at=(0,0,2.36),c=0,n=48)-bore(3.5))
    bd=lambda x: cyl(5.2,.9,at=(x,0,2.85),n=36)+rev([(0,0),(2.25,0),(2.2,1.6),(2.75,1.8),(2.75,3.2),(2.4,3.4),(0,3.4)],n=36).translate((x,0,3.3)); wn=M.batch_boolean([box(.42,5.9,1.,.05).rotate((0,0,30*i)).translate((x,0,5.75)) for x in X for i in range(6)],add_); add('safety valve casting','cast',cyl(9.6,.9,at=(0,0,2.85),n=48,c=.1)+bd(0.)-bore(3.3)-bore(4.3,3.6)-wn)
    add('safety valve seat','bronze',rev([(1.25,0),(1.64,0),(1.64,1.1),(1.25,1.0)],n=28),[P(x,0,2.42) for x in X]); add('safety valve disc','bronze',rev([(0,0),(1.2,0),(1.2,.15),(1.55,.35),(1.9,.35),(1.9,.75),(.6,.9),(.4,1.3),(0,1.3)],n=28),[P(x,0,3.2) for x in X]); add('safety valve spring','steel',coil(2.4,.42,5,2.16,14),[P(x,0,4.12) for x in X]); add('safety valve spring button','forged',rev([(.3,0),(1.5,0),(1.4,.3),(.3,.35)],n=20),[P(x,0,6.3) for x in X]); add('safety valve spindle','turned',cyl(.5,5.5),[P(x,0,7.15) for x in X]); add('safety valve cap','cast',rev([(.27,0),(2.75,0),(2.75,.35),(1.7,.37),(1.2,.9),(1.2,1.6),(.27,1.6)],n=36),[P(x,0,6.72) for x in X]); add('safety valve cap screw','steel',head(.3),[P(x+2.4*math.cos(u),2.4*math.sin(u),7.1) for x in X for u in circ(6,.2)]); add('safety valve adjusting bolt','forged',_hx(1.1,.55).translate((0,0,.25))+cyl(.95,.3).translate((0,0,.15))-cyl(.52,3,c=0,n=12),[P(x,0,8.32) for x in X]); add('safety valve lock nut','forged',_hx(1.35,.35)-cyl(.52,3,c=0,n=12),[P(x,0,9.13) for x in X]); add('safety valve easing lever','forged',ext(bar((0,0),(2.6,0),.42,.25),.22),[P(0,0,9.6,rz=160)])
    S.studs('safety valve',.625,[T@P(4.05*math.cos(u),4.05*math.sin(u),3.3) for T in TV for u in circ(4,PI/4)],mat='forged')
    # ------------------------------------------------------------- sand box: pressed casing (Fig. 251, a Pennsylvania drawing, for its form; sizes from the photograph), tank, sand, strainer, lid
    X0=L.X_SANDBOX; tp=float(top(X0)); H=SZ-tp; W=18.75; cs=lambda e: [(22.8-e*.2,.66-e),(21.-e*.3,1.05-e),(19.9-e*.8,2.-e*.6),(W+.2-e,3.6-e*.2),(W-e,5.6)]+bun(W,H,5.6,e,5.6)
    # sand outlets, a casting each side let through the skirt to the wall of the tank; the sand trap (mountings builder) is bolted on its face
    n=np.array((0,.62,.78)); n/=np.linalg.norm(n); c=np.array((X0,20.6,160.6))+n*.9; F=np.eye(4); F[:3,0]=(-1,0,0); F[:3,1]=(0,-n[2],n[1]); F[:3,2]=n; F[:3,3]=c; pg=lambda e: ext([(-1.9-e,-.5+e),(-1.9-e,-4),(5.4,-4),(5.4,.3+e),(3.1,.3+e),(2.4,-.5+e)],3.3+2*e,'x').transform(F[:3]); ps=pipe([(0,0,1.),(0,0,-.95),(0,6.2,-.6)],1.4,.8,14).transform(F[:3]); bz=cyl(2*float(jr(X0))+.05,12,'x',c=0,n=160).translate((X0,0,jc(X0)))
    S.add('sand outlet casting','cast',drill((cyl(5.6,.9,c=.05).translate((0,0,-.45)).transform(F[:3])+pg(0))-ps-bz-cyl(34.86,30,c=0,n=96,at=(X0,0,165)),[F@P(u*1.591,v*1.591,0) for u in(1,-1) for v in(1,-1)],.45,.5,.75),both=True,tag='scaled'); gg=pg(.06); cut_=[gg,gg.mirror((0,1,0)),ps,ps.mirror((0,1,0))]
    full=seat(rev(cs(0)+cs(.2)[::-1],n=96),X0,.6,6.); full=M.batch_boolean([full]+cut_,sub_); zc=tp+4.6; S.add('sand box skirt','paint_green',full.trim_by_plane((0,0,-1),-zc+.02),tag='scaled'); S.add('sand box top','paint_green',full.trim_by_plane((0,0,1),zc+.02),tag='scaled'); S.add('sand box bead','paint_green',tube(2*W+1.0,2*W+.3,.6,c=.2,n=80),P(X0,0,zc)); S.add('sand box seam screw','paint_green',scr(),[face(X0+(W+.05)*math.cos(a),(W+.05)*math.sin(a),zc+.95,(math.cos(a),math.sin(a),0)) for a in circ(22)])
    S.add('sand box base flange','paint_green',seat(rev([(18.2,.32),(23.3,.32),(23.3,.57),(18.2,.57)],n=96),X0,9,9.1)-gg-gg.mirror((0,1,0))); S.add('sand box base flange bolt','paint_green',head(.5)+shank(.5,1.4),[flat(X0,X0+22.4*math.cos(t),22.4*math.sin(t),.59) for t in circ(26,.11) if abs(math.cos(t))>.16])
    S.add('sand tank','steel',seat(rev([(0,1.03),(17.4,1.03),(17.4,6.),(16.6,8.),(12.,H-1.5),(6.4,H-.6),(6.4,H-.9),(11.8,H-1.8),(16.35,8.),(17.15,6.),(17.15,1.25),(0,1.25)],n=72),X0,1.,6.)-ps-ps.mirror((0,1,0))); S.add('sand','firebrick',seat(rev([(0,1.27),(17.05,1.27),(17.05,5.5),(13,7.2),(6,8.2),(0,8.5)],n=48),X0,1.2,5.5)); S.add('sand strainer','steel',tube(10.4,10.1,3.,n=32),P(X0,0,SZ-1.5)); S.add('sand strainer bar','steel',cyl(.22,10.1,'y',n=8),[P(X0+d,0,SZ-2.9) for d in(-3.6,-2.4,-1.2,0,1.2,2.4,3.6)])
    lz=SZ+.75; S.add('sand box filling ring','cast',rev([(5.3,-.3),(6.6,-.3),(6.6,.1),(5.9,.25),(5.9,.72),(5.3,.72)],n=48),P(X0,0,SZ)); S.add('sand box lid','paint_green',rev([(0,.15),(5.2,.0),(6.3,-.1),(6.35,.3),(5.6,.65),(2.2,1.0),(0,1.05)],n=48),P(X0,0,lz)); S.add('sand box lid handle','steel',pipe([(-1.7,0,0),(-1.7,0,.95),(1.7,0,.95),(1.7,0,0)],.42,.5,10),P(X0,0,lz+.95)); S.add('sand box lid hinge','cast',box(2.2,1.6,.5,.08)+cyl(.9,.5,'y',at=(.9,.55,.3))+cyl(.9,.5,'y',at=(.9,-.55,.3))-cyl(1.0,.6,'y',c=0,n=18).translate((.9,0,.3))-cyl(.37,4,'y',c=0,n=14).translate((.9,0,.3)),P(X0-7.6,0,SZ+.1)); S.add('sand box hinge pin','turned',cyl(.36,2.4,'y'),P(X0-6.7,0,SZ+.4)); S.add('sand box lid strap','forged',box(5.4,.5,.25,.05,(0,0,0)).rotate((0,-6.5,0)).translate((X0-4.2,0,lz+.95))+box(.3,.5,1.25,.05,(X0-6.82,0,SZ+.86))+cyl(.86,.5,'y',at=(X0-6.7,0,SZ+.4))-cyl(.37,2,'y',c=0,n=14).translate((X0-6.7,0,SZ+.4))); S.add('sand box lid strap rivet','steel',rivet(.3),[P(X0-5.2+1.4*i,0,lz+.96+.16*i,ry=-6.5) for i in range(3)]); S.add('sand box lid hasp','cast',box(1.6,1.2,1.5,.1),P(X0+7.1,0,SZ+.4))
    # ------------------------------------------------------------- blow-off cocks at the throat
    for s in(1,-1):
        T=P(-120.7,s*37.,64.5); b6=circ(6,.4); xs=lambda z: -122.8+.855*(z-64.5)+.03; nn=(.76,0,-.65)
        S.add('blow-off cock pad','cast',ext([(-124.345,62.66),(-124.345,61.7),(-120.3,61.7),(-120.3,67.2),(xs(67.2)-.02,67.2)],5.6,'y').translate((0,s*37.,0))-cyl(1.9,12,'x',c=0,n=24).translate((-121,s*37.,64.5))-M.batch_boolean([cyl(1.75,1.5,c=0,n=16).transform(face(x_,s*36.,z_,nn)[:3]) for x_,z_ in((-122.72,64.63),(-120.12,67.67))],add_),tag='assumed')
        S.add('blow-off cock flange','cast',drill(cyl(5.4,.8,'x'),[P(0,2.12*math.cos(u),2.12*math.sin(u),ry=90) for u in b6],.52)-cyl(1.9,3,'x',c=0),T@P(.82)); S.studs('blow-off cock',.5,[T@P(1.22,2.12*math.cos(u),2.12*math.sin(u),ry=90) for u in b6])
        S.add('blow-off cock body','brass',(cyl(2.7,2.2,'x',at=(2.34,0,0))+rev([(0,-2.4),(2.0,-2.4),(2.3,-1.9),(2.3,1.9),(2.6,2.),(2.6,2.6),(0,2.6)],n=28).translate((4.6,0,0))+cyl(2.4,2.4,'z',at=(4.6,0,-3.4)))-cyl(1.9,4.2,'x',c=0,at=(3.,0,0))-cone(2.6,3.1,4.9).translate((4.6,0,.35))-cyl(1.9,4,'z',c=0,at=(4.6,0,-3.6)),T); S.add('blow-off cock plug','bronze',cone(2.5,3.05,4.4)+cyl(1.2,1.8,at=(0,0,2.64))+cyl(.78,.62,at=(0,0,3.83))+cyl(.59,.7,at=(0,0,4.45)),T@P(4.6,0,.35)); S.add('blow-off cock gland','brass',rev([(.65,0),(2.5,0),(2.5,.5),(1.2,.6),(1.2,.9),(.65,.9)],n=24),T@P(4.6,0,2.62)); S.studs('blow-off cock gland',.375,[T@P(4.6+2.*math.cos(u),2.*math.sin(u),3.12) for u in circ(4,.8)])
        S.add('blow-off cock lever','forged',ext(bar((0,0),(-2.9,s*9.9),.95,.53),.6,holes=[(0,0,.8),(-2.9,s*9.9,.56)]),T@P(4.6,0,4.2)); S.add('blow-off cock nut','steel',nut(.6),T@P(4.6,0,4.55)); S.add('blow-off pipe','forged',pipe([(4.6,0,-4.0),(4.6,0,-10.5),(-.5,s*3.8,-19.6)],1.9,4,14),T); S.add('blow-off pipe union','brass',_hx(3.1,1.3)-cyl(1.9,5,c=0),T@P(4.6,0,-5.3))
def wbolts(x): "bolt holes in the web of a tee for the waist sheet: two rows of eleven (fig. 109), 13/16 in"; return [pl(x-.25,a0+3.+(a1-a0-6.)*i/10,float(rout(x))+h) for a0,a1 in tarc(x) for h in(2.6,4.8) for i in range(11) if x<100 or 12.8<abs(pl(x,a0+3.+(a1-a0-6.)*i/10,float(rout(x))+h)[1,3])<32.2]          # the front plates reach from |y| 12.25 to 32.75; no hole is left without its bolt
def pads(S):
    for k,x in enumerate(WC):
        t=1. if x<-5 else .9375
        for a0,a1 in tarc(x):
            n=14; g=ring([x-3,x+3],lambda q: float(rout(q))+.01,lambda q: float(rout(q))+TEF,a0,a1,n)+ring([x-.25,x+.25],lambda q: float(rout(q))+TEF-.1,lambda q: float(rout(q))+6.,a0,a1,n)
            for b in wbolts(x): g=g-cyl(.8125,3,'x',c=0,n=12).translate(b[:3,3])
            S.add('waist tee','forged',drill(g,teeh(x),.93),tag='printed' if x>100 else 'assumed')
            S.add('waist tee liner inside the shell','forged',drill(ring([x-3.4,x+3.4],lambda q: float(rout(q))-t-.635,lambda q: float(rout(q))-t-.01,a0-1,a1+1,14),teeh(x),.93),tag='printed')
        for T,g in tees(x): S.add('waist tee rivet','forged',thru(.875,g+t+.635),T,tag='printed')
if __name__=='__main__': import sys; build(sys.argv[1:])
