#!/usr/bin/env python3
"""Main and side rods by hand: nominal stresses against the PRR's own figures (RAG Mech. Ed. March 1915 pp111-115), then whip.
The PRR figures are static: full boiler pressure on the piston, no whip. Whip is what they left out of the table."""
from common import *
import sys
def isec(d,b,hw,tw,rf):
    """area, I about the strong axis, I about the weak axis; fillets included. hw = clear depth between flanges."""
    tf=(d-hw)/2; A=2*b*tf+hw*tw+4*(1-np.pi/4)*rf**2
    Iy=(b*d**3-(b-tw)*hw**3)/12+4*(1-np.pi/4)*rf**2*(hw/2-.223*rf)**2; Iz=2*tf*b**3/12+hw*tw**3/12
    return A,Iy,Iz
F_PUB=114000.
def main_sec(x):  # x from the wrist pin; flanges taper 1 1/8 to 1 3/8 between the stubs
    s=np.clip((x-10.6)/(116-10.6),0,1); return isec(7.75+.5*s,3.625,5.5,.4375,.5)
SIDE=isec(7.,3.5,5.5,.375,.5)
def whip_main(mph,n=2001):
    """pinned beam, inertia load rho*A*w^2*R*x/L acting outward, crank square to the rod. returns x, M(x), stress."""
    x=np.linspace(0,L,n); A,I,_=np.array([main_sec(t) for t in x]).T; q=RHO*A/g*om(mph)**2*R*x/L
    dx=x[1]-x[0]; ct=lambda y:np.concatenate([[0],np.cumsum((y[1:]+y[:-1])/2*dx)])
    V=ct(q); Mo=ct(V); Mo=Mo[-1]*x/L-Mo; return x,Mo,Mo*(2.75+(1.125+.25*np.clip((x-10.6)/105.4,0,1)))/I
def side_whip(mph,span): return RHO*SIDE[0]/g*om(mph)**2*R*span**2/8*3.5/SIDE[1]
if __name__=='__main__':
    r=[]; add=lambda i,v,u,t='computed',inp='',note='',pub=None: r.append(dict(id=i,value=v,unit=u,tag=t,inputs=inp,note=note,published=pub))
    add('piston.load_back_face',P*A_B,'lb',inp='205 psi, 27 in bore, 4.5 in rod',note='The published 114,000 lb is the back face, rod area taken off; the front face carries more.',pub=F_PUB)
    add('piston.load_front_face',P*A_F,'lb',inp='tail rod 3.75 in')
    A,I,Iz=main_sec(10.6); add('main_rod.shank_stress_front',F_PUB/A,'psi',inp='7.75 x 3.625 I, web 7/16, R 1/2',note='smallest section',pub=10500)
    A2,_,_=main_sec(116); add('main_rod.shank_stress_back',F_PUB/A2,'psi')
    add('piston_rod.shank_stress',F_PUB/(np.pi/4*(4.5**2-2.5**2)),'psi',inp='4.5 od, 2.5 bore',pub=10400)
    add('main_pin.bearing_pressure',F_PUB/64,'psi',inp='8 x 8 in',pub=1780); add('crosshead_pin.bearing_pressure',F_PUB/(5.5*5.5),'psi',inp='5.5 x 5.5 in',pub=3700)
    add('knuckle_pin.bearing_pressure',.7*F_PUB/14,'psi',inp='7 x 2 in, 70 % of piston load',pub=5710); add('coupled_pin.bearing_pressure',F_PUB/3/28.5,'psi',inp='6 x 4.75 in, one third of piston load',pub=1330)
    add('main_pin_side.bearing_pressure',2*F_PUB/3/54,'psi',inp='9 x 6 in, two thirds of piston load',pub=1400)
    add('side_rod.shank_stress',.7*F_PUB/SIDE[0],'psi',inp='7 x 3.5 I, flange 3/4, web 3/8',pub=10600)
    add('side_rod.eye_bending_prr_method',80000*9.5/16/(4*1.5**2/6),'psi',inp='P*D/16/Z, mean dia 9.5, section 4 x 1.5',note='Reproduces the PRR 31,700: a curved bar with no bushing. RAG May 1915 p209 letter says the method is wrong; rods_fe.py settles it.',pub=31700)
    add('side_rod.eye_tension',80000/(2*1.5*4),'psi',inp='gross section 2 x 1.5 x 4 in',note='MISS. The published 9,400 needs 8.5 in2; the oil hole at the top of the eye would have to take out 3.5 in2. Not explained.',pub=9400)
    for v in (70,90,100):
        x,Mo,s=whip_main(v); k=s.argmax(); add(f'main_rod.whip_{v}mph',s[k],'psi',inp=f'{om(v):.2f} rad/s',note=f'at {x[k]:.0f} in from the wrist pin'); add(f'side_rod.whip_{v}mph',side_whip(v,LS),'psi',inp='83 in back span')
        add(f'main_rod.combined_static_plus_whip_{v}mph',s[k]+F_PUB/main_sec(x[k])[0],'psi',note='conservative: full piston load at the instant of greatest whip')
        add(f'side_rod.combined_{v}mph',side_whip(v,LS)+.7*F_PUB/SIDE[0],'psi',note='conservative, as above')
        add(f'recip.inertia_force_{v}mph',RECIP/g*om(v)**2*R*(1+R/L),'lb',inp='1,376 lb a side, front dead centre',note='what the rod must hold with the throttle shut')
    # speed at which inertia with the throttle shut equals the design piston load
    add('recip.speed_inertia_equals_design_load',np.sqrt(F_PUB*g/(RECIP*R*(1+R/L)))*RW/17.6,'mph')
    # elastic limit speed
    x,Mo,s=whip_main(70); k=s.argmax(); add('main_rod.speed_to_elastic_limit',70*np.sqrt((50000-F_PUB/main_sec(x[k])[0])/s[k]),'mph',inp='elastic limit 50,000 psi (published, p111)',note='on combined stress'); add('side_rod.speed_to_elastic_limit',70*np.sqrt((50000-.7*F_PUB/SIDE[0])/side_whip(70,LS)),'mph')
    Am,Im,Izm=main_sec(L/2); pe=np.pi**2*E_STEEL/L**2
    add('main_rod.buckling_strong',pe*Im/F_PUB,'factor',note='Euler, pinned, in the plane of motion'); add('main_rod.buckling_weak_pinned',pe*Izm/F_PUB,'factor',note='sideways, brasses slack: the thin margin'); add('main_rod.buckling_weak_fixed',4*pe*Izm/F_PUB,'factor',note='sideways, brasses snug on long pins')
    add('side_rod.buckling_weak_pinned',np.pi**2*E_STEEL*SIDE[2]/LS**2/(.7*F_PUB),'factor')
    save('rods',r)
