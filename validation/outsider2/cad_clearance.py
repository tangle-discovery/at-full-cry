#!/usr/bin/env python3
"""Clearance volume and port length of the cylinder as DRAWN, against what the physics runs with (8.3 % and 29.9 in). python validation/outsider2/cad_clearance.py
Space at dead centre between piston, head and valve: the cylinder end out of the solids, the passage by the same loft cad/src/cylinders.py cuts."""
import sys,os,math,warnings; warnings.filterwarnings('ignore')
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); sys.path.insert(0,R+'/cad/src')
from kit import *
import params,assembly,piston,cylinders
P=assembly.setup(params.load()); C=P.cylinder_K4s; b=P.cylinder.bore/2; x=P.cyl_x; y=P.cyl_y; z=P.cyl_z; vy=P.valve_y; vz=P.axle_z+P.gear_K4s.valveZ; h=P.cylinder.stroke/2+6; vb=C.valve_bush_od/2
vol=lambda s: sum(q.volume for q in (s.solids() if hasattr(s,'solids') else [s])); swept=math.pi*b*b*P.cylinder.stroke
H=cylinders.heads(P); back,front=H['cast'][0],H['cast'][1]; pis,rings=piston.piston(P); rod=piston.rod(P); nut=piston.nut(P)
out={}
for s,head,th in ((1,front,0),(-1,back,math.pi)):
    wx=(P.rods.main_len+P.crank) if s>0 else (P.rods.main_len-P.crank); mv=lambda q: Pos(wx,y,z)*q                      # wrist pin at the dead centre, 1 in offset ignored
    moving=fuse(mv(pis),mv(rod),mv(nut)); mid=wx+piston.piston_x(P); end=x+s*(h+1); body=cyl('x',b,min(mid,end),max(mid,end),(y,z)); space=body-moving-head-fuse(*[mv(r) for r in rings])
    cav=[q.volume for q in space.solids()]
    a=x+s*(C.port_from_centre+C.port_w/2); pw=C.port_w; t=x+s*(h-3.4); lo=z+b-1.0
    pas=Part(Solid.make_loft([Wire.make_polygon([(a-pw/2,vy-5,vz-5),(a+pw/2,vy-5,vz-5),(a+pw/2,vy+4,vz-5),(a-pw/2,vy+4,vz-5)]),Wire.make_polygon([(t-1,y-6,lo),(t+1,y-6,lo),(t+1,y+6,lo),(t-1,y+6,lo)])],True).wrapped)
    ann=cyl('x',vb+1.0,a-pw/2,a+pw/2,(vy,vz)); port=fuse(pas,ann)-cyl('x',P.valve.dia/2,x-60,x+60,(vy,vz))-cyl('x',b,x-60,x+60,(y,z))
    bushiron=cyl('x',vb,a-pw/2,a+pw/2,(vy,vz))-cyl('x',P.valve.dia/2+.02,x-60,x+60,(vy,vz)); e=P.valve_K4s.len_between_rings/2+P.valve.lap
    bars=bushiron-fuse(*[Pos(0,vy,vz)*Rot(45*i,0,0)*box(x+s*min(e,1e9) if s>0 else x-(e+P.valve.port_width),x+(e+P.valve.port_width) if s>0 else x-e,-2.1,2.1,5,8) for i in range(8)])
    v=vol(port)-vol(bars); print(f"{'front' if s>0 else 'back'}: cylinder end {max(cav):.0f} cu in ({len(cav)} pieces {[round(c) for c in sorted(cav)[-3:]]}), port and passage {v:.0f}, together {100*(max(cav)+v)/swept:.1f} % of {swept:.0f} swept")
r=P.valve.dia/2; print(f'valve bush: 8 windows 4.2 in wide on a {2*r:g} in bore = {8*2*r*math.asin(2.1/(r+.02)):.1f} in of port round the bush, bars {2*r*math.pi/8-2*r*math.asin(2.1/(r+.02)):.2f} in; physics uses .794 x {2*math.pi*r:.1f} = {.794*2*math.pi*r:.1f} in, measured on the L1s')
print(f'tail rod: drawn {P.piston_K4s.tail_d}, machine.json cylinder.tail_rod_d {P.cylinder.tail_rod_d}; die half length: machine.json {P.gear_K4s.dieHalf}, physics 2.5')
