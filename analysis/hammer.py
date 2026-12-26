#!/usr/bin/env python3
"""Hammer blow, wheel lift, fore-aft shake and nosing. Hand: harmonic. Code: a particle model of every rod and piston, forces from
finite-difference accelerations of the true linkage, no small-angle or two-mass shortcuts.
Rests on the printed 60 per cent balance of the to and fro weight, NOT on our own drawn counterweights: those come out far short (dense/balancecheck.py), their depth being a guess."""
from common import *
FRAC=M['weights']['recip_balanced_frac']; OB=FRAC*RECIP/3        # overbalance per wheel, lb at crank radius
YC=M['layout_K4s']['cyl_y']['v']; YS=M['layout_K4s']['siderod_y']['v']; YW=29.75  # cylinder and side rod planes from machine.json (assumed there, +/-1 in); tread plane assumed
def aug(mph,w=OB): return w/g*om(mph)**2*R
def plane(rev_main,rev_side):
    """Wheel balanced statically only: rods outside the wheel leave a couple. Returns (own-side, 90 deg) correction, lb at crank radius."""
    return (rev_main*(YC-YW)+rev_side*(YS-YW))/(2*YW)
def particles(mph,n=720,N=60,cw=None,front_frac=None):
    """right side only. vertical force on the main wheel's crank pin side and horizontal shake, from masses on the real linkage."""
    w=om(mph); th=np.linspace(0,2*np.pi,n,endpoint=False); h=1e-3; Lr=L
    # rod as point masses: shank from its printed section, the rest lumped at the two pins so that total and CG match the published end weights
    import rods
    mt=W['rod_total']; f=W['rod_front']/mt; s=np.linspace(0,1,N); xs=s*L; dx=L/(N-1)
    mm=np.where((xs>10.6)&(xs<116),RHO*dx*np.array([rods.main_sec(q)[0] for q in xs]),0.); rest=mt-mm.sum(); c=(mt*(1-f)-(mm*s).sum())/rest; mm[0]+=rest*(1-c); mm[-1]+=rest*c
    global ROD_REV; ROD_REV=(mm*s*s).sum()
    def pos(t):
        px,pz=R*np.cos(t),-R*np.sin(t); wx=px+np.sqrt(L*L-(pz-1.)**2); return px,pz,wx
    acc=lambda f_:(f_(th+h)-2*f_(th)+f_(th-h))/h**2*w*w
    X=lambda t:pos(t)[2]; Fx=-(RECIP-W['rod_front'])/g*acc(X); Fz=0*th; Fz_pin=0*th
    for si,mi in zip(s,mm):
        ax=acc(lambda t:(1-si)*pos(t)[2]+si*pos(t)[0]); az=acc(lambda t:(1-si)*1.+si*pos(t)[1]); Fx-=mi/g*ax; Fz-=mi/g*az; Fz_pin-=si*mi/g*az
    side=W['side_front']+W['side_back']+W['side_main']; Fx-=side/g*acc(lambda t:pos(t)[0])
    # counterweights: revolving share plus 60 % of the reciprocating weight, opposite the crank
    cw_tot=W['rod_back']+side+3*OB; Fx+=cw_tot/g*acc(lambda t:pos(t)[0])
    Vmain=Fz_pin-W['side_main']/g*acc(lambda t:pos(t)[1])+(W['rod_back']+W['side_main']+OB)/g*acc(lambda t:pos(t)[1])
    return th,Fx,-Vmain   # -V: extra load on the rail is minus the upward pull
def shake(mph):
    th,Fx,V=particles(mph); n=len(th); FL=np.roll(Fx,n//4); return np.abs(Fx+FL).max(),np.abs((Fx-FL)*YC).max(),np.abs(V).max()
def bounce(mph,unsprung=5500.,track=2.0e5,steps=4000,revs=6,ob=OB):
    """one wheel: unsprung weight, spring load steady, rail as a spring that cannot pull (rail stiffness per wheel 2e5 lb/in, assumed). Max gap under the tread."""
    w=om(mph); m=unsprung/g; dt=2*np.pi/w/steps; z=-STATIC/track; v=0.; hi=-9; c=.15*2*np.sqrt(track*m); ap=0; tmin=1e9
    for i in range(steps*revs):
        F=max(0.,-track*z-c*v) if z<0 else 0.; a=(F-STATIC+ob/g*w*w*R*np.sin(w*i*dt)*min(1,i/steps))/m; v+=a*dt; z+=v*dt
        if i>steps*2: hi=max(hi,z); tmin=min(tmin,F)
    return max(0.,hi),tmin
if __name__=='__main__':
    r=[]; add=lambda i,v,u,t='computed',inp='',note='',pub=None: r.append(dict(id=i,value=v,unit=u,tag=t,inputs=inp,note=note,published=pub))
    add('recip.weight_per_side',RECIP,'lb','published','Table VI: 520+480+11+365',pub=1376); add('wheel.static_load',STATIC,'lb','published','200,000/6'); add('hammer.overbalance_per_wheel',OB,'lb',inp='60 % of 1,376 over three wheels',note='equal split assumed; the print says 60 % only')
    for v in(50,60,70,80,90,100): add(f'hammer.augment_{v}mph',aug(v),'lb',inp=f'{om(v)*30/np.pi:.0f} rpm')
    add('hammer.augment_pct_70mph',100*aug(70)/STATIC,'% static',note='PRR limit is 30 % (RAG July 1914 p343, Mar 1915 p110). A limit, not a measurement.')
    add('hammer.lift_speed',70*np.sqrt(STATIC/aug(70)),'mph',note='augment equals static load, wheel and rail rigid')
    add('hammer.speed_at_30pct',70*np.sqrt(.3*STATIC/aug(70)),'mph')
    # what the balance planes do
    add('hammer.if_all_recip_on_main_pct',100*aug(70,FRAC*RECIP)/STATIC,'% static',note='the whole 60 % in the main wheel alone, for comparison')
    for nm,a,b in(('main',W['rod_back'],W['side_main']),('front',0,W['side_front']),('back',0,W['side_back'])):
        c=plane(a,b); eq=np.hypot(OB-c,c); add(f'hammer.static_balance_only_{nm}_pct',100*aug(70,eq)/STATIC,'% static','computed','rod planes from machine.json, tread plane 29.75 in assumed','counterweight in the wheel plane, no cross balance')
    Fx,Mz,V=shake(70); V70=V; add('hammer.augment_main_70mph_particles',V,'lb',inp='60-mass rod on the true linkage',note='second code'); add('hammer.particle_vs_hand_pct',100*(V/aug(70)-1),'%',note='Real, not numerical. Weighing the rod ends says 565 lb revolves; what the pin feels vertically is the rod inertia about the wrist pin over L squared, printed next. A counterweight cut to the scale weight is too heavy by the difference.')
    add('main_rod.effective_revolving_weight',ROD_REV,'lb',inp='shank section, end weights',note='published back end weight is 565 lb by the scales')
    add('hammer.augment_main_pct_70mph_true_rod',100*V/STATIC,'% static',note='if the shop balanced the main wheel for the weighed 565 lb')
    for v in(70,100): Fx,Mz,_=shake(v); add(f'shake.fore_aft_peak_{v}mph',Fx,'lb',note=f"hand, first harmonic only: {np.sqrt(2)*(1-FRAC)*RECIP/g*om(v)**2*R:.0f}"); add(f'nosing.couple_peak_{v}mph',Mz/12,'lb-ft',inp='cylinder centres 88 in apart')
    We=M['weights']['engine_working']; add('shake.fore_aft_amplitude',np.sqrt(2)*(1-FRAC)*RECIP*R/We,'in',note='engine free of the tender; the same at every speed'); Iy=We/g*480**2/12
    add('nosing.amplitude_at_pilot',np.sqrt(2)*(1-FRAC)*RECIP*R/g*YC/Iy*250,'in',inp='engine as a 40 ft uniform bar, assumed',note='from balance alone. Real nosing is mostly lateral slack in boxes and truck, which is not modelled.')
    # rod angularity: the vertical thrust that no counterweight touches
    t=np.linspace(0,np.pi,2001); add('rail.piston_thrust_vertical',P*A_B*np.max(np.sin(t)*R/np.sqrt(L*L-(R*np.sin(t))**2)),'lb',inp='full pressure at mid stroke',note='always downward on the main wheel running forward, and lifted off the guide: at starting it is larger than the hammer blow at 70 mph')
    mph=np.array([120,125,130,135,140,150]); b=[bounce(v) for v in mph]; d=dict(mph=mph.tolist(),gap=[q[0] for q in b],minload=[q[1] for q in b]); 
    for k,st in((125,4000),(125,12000)): add(f'hammer.wheel_gap_{k}mph'+('_fine' if st>4000 else ''),bounce(k,steps=st)[0],'in',inp='unsprung 5,500 lb a wheel, rail 2e5 lb/in, 15 % damping: assumed',note='tread clear of the rail; grows fast and becomes irregular above this')
    lo,hi=90.,160.
    for _ in range(12):
        m_=(lo+hi)/2
        if bounce(m_)[1]>0: lo=m_
        else: hi=m_
    add('hammer.lift_speed_dynamic',lo,'mph',inp='as above',note='rail spring and wheel mass included; below the rigid value because the wheel resonates on the rail'); add('axle.bounce_frequency_on_rail',np.sqrt(2e5*g/5500)/2/np.pi,'Hz','computed','as above',f'driver turns {om(70)/2/np.pi:.1f} per s at 70 mph')
    obm=OB*V70/aug(70); lo,hi=80.,160.
    for _ in range(12):
        m_=(lo+hi)/2
        if bounce(m_,ob=obm)[1]>0: lo=m_
        else: hi=m_
    add('hammer.lift_speed_dynamic_main_true_rod',lo,'mph',inp='as above, main wheel balanced for the weighed rod end',note='the first wheel to leave the rail')
    save('hammer',r,d)
