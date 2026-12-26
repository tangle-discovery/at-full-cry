#!/usr/bin/env python3
"""Axle, crank pin, bearings and their heat, springs and equalisers, tyre shrink against brake heat. Hand work with small ODEs; no FE."""
from common import *
import adhesion as ad
YC=M['layout_K4s']['cyl_y']['v']; YS=M['layout_K4s']['siderod_y']['v']; YB=float(np.mean(M['layout_K4s']['frame_y']['v'])); YW=29.75
Zc=lambda d,b:np.pi*(d**4-b**4)/32/d
HP=1.35582 # ft-lb/s to W
def pin_loads(f):
    """force on the main crank pin from one main rod through a turn, lb: steam plus all reciprocating and rod inertia (rod back end as a revolving 565 lb)."""
    D,mph,_=ad.load(f); a=np.radians(D[:,0]); w=om(mph); z=R*np.sin(a)+CZ; c=np.sqrt(L*L-z*z)
    acc=w*w*(-R*np.cos(a)-(R*np.cos(a))**2/c+R*np.sin(a)*z/c-(R*np.cos(a)*z)**2/c**3); T=D[:,2]*A_B-D[:,1]*A_F-RECIP/g*acc
    Fx,Fz=T,-T*z/c; Fx=Fx+W['rod_back']/g*w*w*R*np.cos(a); Fz=Fz-W['rod_back']/g*w*w*R*np.sin(a); return np.hypot(Fx,Fz),mph
def tyre(q,t_end,hc=3000.,bt=4.,n=9,m=9,hair=40.,T0=20.):
    """q W/m2 on the tread for t_end s. radial conduction through 4 in tyre, contact hc W/m2K (assumed), 3.5 in rim. returns t, mean tyre minus mean rim, tread temperature."""
    a=bt*.0254; dx=a/(n-1); dy=3.5*.0254/(m-1); k=48.; rc=7850*490.; X=np.full(n,T0); Y=np.full(m,T0); dt=.2*min(dx,dy)**2*rc/k; t=0; o=[]
    while t<t_end:
        f=k*(X[:-1]-X[1:])/dx; h=k*(Y[:-1]-Y[1:])/dy; j=hc*(X[-1]-Y[0]); r=np.zeros(n); s=np.zeros(m)
        r[0]=(q-hair*(X[0]-T0)-f[0])/(dx/2); r[1:-1]=(f[:-1]-f[1:])/dx; r[-1]=(f[-1]-j)/(dx/2); s[0]=(j-h[0])/(dy/2); s[1:-1]=(h[:-1]-h[1:])/dy; s[-1]=(h[-1]-hair*3*(Y[-1]-T0))/(dy/2)
        X=X+dt*r/rc; Y=Y+dt*s/rc; t+=dt; o.append((t,X.mean()-Y.mean(),X[0]))
    return np.array(o)
if __name__=='__main__':
    r=[]; add=lambda i,v,u,t='computed',inp='',note='',pub=None: r.append(dict(id=i,value=v,unit=u,tag=t,inputs=inp,note=note,published=pub)); PL=114000.
    # crank pin: main rod outboard on 8 x 8, side rod inboard on 9 x 6, 4 in bore as on the E6s print
    M1=PL*4.; add('crank_pin.stress_main_journal',M1/Zc(8.,4.),'psi',inp='8 in dia, 4 in bore (bore from the E6s pin print), load at mid length'); M2=PL*(4+6+.25)-2/3*PL*3; add('crank_pin.stress_at_wheel',M2/Zc(9.,4.),'psi',inp='side rods take two thirds of the load back at mid length',note='wide open at starting, wheels coupled')
    M3=PL*(4+6+.25); add('crank_pin.stress_at_wheel_side_rods_off',M3/Zc(9.,4.),'psi',note='engine moved under steam with side rods down')
    add('crank_pin.safety_on_elastic_limit',50000/(M2/Zc(9.,4.)),'factor',inp='elastic limit 50,000 psi, published p111')
    # axle, at the box centre
    V=STATIC-5500; Mv=STATIC*(YW-YB); Mh=PL*(YC-YB)-2/3*PL*(YS-YB)-PL/3*R/RW*(YW-YB)*0; Tq=PL*R/3/2; Z=Zc(11.,3.); s_b=np.hypot(Mv,Mh)/Z; tau=Tq/2/Z
    add('axle.bending_stress',s_b,'psi',inp='11 in, 3 in bore; frame, cylinder and rod planes from machine.json',note='rail load and piston thrust together, at the box centre'); add('axle.torsion_stress',tau,'psi',note='half of one side main wheel share crossing the axle'); add('axle.equivalent_stress',np.sqrt(s_b**2+3*tau**2),'psi'); add('axle.bending_rolling_only',Mv/Z,'psi',note='coasting: the reversed stress seen every turn'); add('axle.safety_on_elastic_limit',50000/np.sqrt(s_b**2+3*tau**2),'factor')
    # bearings
    add('journal.pressure_static',V/165,'psi',inp='11 x 15 in, 5,500 lb unsprung a wheel assumed'); add('journal.pressure_piston_thrust',PL*(1+(YC-YB)/(2*YB))/165-2/3*PL*(1+(YS-YB)/(2*YB))/165,'psi',note='main box, fore and aft, starting; side rods carry two thirds away')
    F70,m=pin_loads('torque_input_70.csv'); add('crank_pin.mean_load_70mph',F70.mean(),'lb',inp='70 mph, 30 % cutoff card'); add('crank_pin.peak_load_70mph',F70.max(),'lb'); 
    vp=4*om(70)/12; vj=5.5*om(70)/12; add('crank_pin.pv_70mph',F70.mean()/64*vp,'psi ft/s',inp=f'{vp:.1f} ft/s'); add('journal.pv_70mph',V/165*vj,'psi ft/s',inp=f'{vj:.1f} ft/s')
    hA_pin,hA_box=90*.55,45*1.5; C_pin,C_box=330*.4536*480,900*.4536*480
    for nm,F,v,hA,C in(('crank_pin',F70.mean(),vp,hA_pin,C_pin),('journal',V,vj,hA_box,C_box)):
        q=lambda mu:mu*F*v*HP
        add(f'{nm}.friction_heat_mu02_70mph',q(.02)/1000,'kW',inp='friction 0.02, assumed'); add(f'{nm}.rise_mu01_70mph',q(.01)/hA,'C',inp=f'cooling {hA:.0f} W/K, assumed, +/-50 %'); add(f'{nm}.friction_limit_70mph',(200-25)*hA/(q(1.)),'mu',note='mean friction above which it settles hotter than 200 C: hard grease runs, then the babbitt (240 C) goes'); add(f'{nm}.minutes_to_200C_dry',-C/hA*np.log(1-175*hA/q(.08))/60 if q(.08)>175*hA else np.nan,'min',inp='grease gone, friction 0.08, assumed')
    add('crank_pin.minutes_to_babbitt_melt_dry',-C_pin/hA_pin*np.log(1-215*hA_pin/(.08*F70.mean()*vp*HP))/60,'min',inp='friction 0.08, 330 lb of pin and stub: assumed',note='about '+f'{-C_pin/hA_pin*np.log(1-215*hA_pin/(.08*F70.mean()*vp*HP))/3600*70:.0f} miles')
    # springs
    defl=2.25; k=V/defl; add('spring.rate_per_wheel',k,'lb/in','assumed',inp='2.25 in static deflection, assumed; no K4s spring is printed'); f=np.sqrt(g/defl)/2/np.pi; add('spring.bounce_frequency',f,'Hz'); add('spring.resonance_speed',f*np.pi*80/17.6,'mph',note='driver turns in step with the springs: the lope an engineer feels')
    for n,nm in((1,'no_equaliser'),(3,'drivers_2_3_trailer')): add(f'equaliser.load_loss_half_inch_low_joint_{nm}',100*k*.5/n/STATIC,'% static',inp='published: K4s trailer equalised with the two rear drivers',note='share of the wheel load lost over a 1/2 in low joint')
    add('equaliser.broken_spring_driver_load',100*(V*0+5500)/STATIC,'% static',note='a driver whose hanger breaks carries only itself; its share goes to its two mates'); add('equaliser.mates_after_broken_hanger',100*(1.5*V+5500)/STATIC,'% static')
    # tyre
    Di,Do=72.,80.; al=6.7e-6; dl=Di/960; A_t=4*5.75; A_r=30.; add('tyre.shrink_allowance',dl,'in','assumed',inp='1/80 in a foot of diameter, common practice; 4 in tyre is published, July 1914'); sg=E_STEEL*dl/Di*A_r/(A_r+A_t); add('tyre.hoop_stress',sg,'psi',inp='rim and spokes worth 30 in2: assumed',note=f'rigid centre gives {E_STEEL*dl/Di:.0f}'); p=sg*4/(Di/2); add('tyre.contact_pressure',p,'psi'); tq=p*.15*np.pi*Di*5.5*Di/2; add('tyre.grip_over_wheel_slip_torque',tq/(.3*STATIC*RW),'factor',inp='friction 0.15 steel on steel, 0.30 at the rail'); dT=dl/Di/(al*1.8); add('tyre.loosen_temperature_difference',dT,'C',note=f'tyre hotter than its centre by this and it is free; {dT*1.8:.0f} F'); need=dT*(1-.3*STATIC*RW/tq)
    area=np.pi*2.032*.09; 
    for nm,W_,note in(('hill',STATIC*.018*35*1.4667*HP,'holding its own weight down 1.8 % at 35 mph'),('dragging',STATIC*.6*.15*60*1.4667*HP,'brake stuck on at 60 mph under steam, 60 % brake ratio, shoe friction 0.15: one stuck wheel only, 480 hp; six would stall the engine')):
        o=tyre(W_/area,3600. if nm=='hill' else 900.); hit=o[o[:,1]>need]; add(f'tyre.heat_{nm}',W_/1000,'kW a wheel',note=note); add(f'tyre.difference_{nm}_max',o[:,1].max(),'C',inp='contact 3,000 W/m2K, assumed'); 
        if len(hit): add(f'tyre.time_to_loosen_{nm}',hit[0,0]/60,'min',note=f'tread {hit[0,2]:.0f} C then')
        for hc in(1000.,8000.):
            q_=tyre(W_/area,3600. if nm=='hill' else 900.,hc=hc); h_=q_[q_[:,1]>need]; add(f'tyre.{nm}_contact_{hc:.0f}',h_[0,0]/60 if len(h_) else q_[:,1].max(),'min' if len(h_) else 'C',note='time to loosen' if len(h_) else 'never loosens; greatest difference')
    KE=STATIC/2/32.174*(80*1.4667)**2*HP; add('tyre.stop_from_80mph_rise',KE/(np.pi*76*4*5.75*RHO*.4536*490),'C',note='every wheel stopping its own load; tyre alone takes the heat')
    save('running_gear',r)
