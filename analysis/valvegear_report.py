#!/usr/bin/env python3
"""Valve gear events from the independent solver, and its largest difference from the lead's."""
from common import *
import valvegear_check as v, valvegear_compare as c
r=[]; add=lambda i,x,u,note='',inp='': r.append(dict(id=i,value=x,unit=u,tag='computed',inputs=inp,note=note))
K=v.trunnion(v.G0); G=v.printed(v.G0); a=v.travel_arm(G); z=v.events(G,a)['zero']; e=v.events(G,a,1440,z)
add('valve.lead_full_gear',e['lead_front'],'in',f"both ends the same; hand {14*3.5/30.5-1.3125:.4f}",'combination lever 3.5 and 27, lap 1 5/16: published'); add('valve.trunnion_x',K['trx'],'in','worked out from the eccentric rod; the print has 55'); add('valve.trunnion_x_from_lever',K['trx_lever'],'in','worked out from the plumb lever, another condition; the print has 55'); add('valve.trunnion_z',K['trz'],'in','worked out; the print has 18.25'); add('valve.die_at_7in_travel',-e['s'][0],'in','the printed slot allows 11.5 less half the die, about 9.2'); add('valve.cutoff_full_front',e['front']['cutoff'],'% stroke'); add('valve.cutoff_full_back',e['back']['cutoff'],'% stroke')
cuts=[60,50,40,30,25]; L_=c.lead(cuts)['o']; O=c.ours(G,cuts); w=(0,'')
for q,l,o in zip(cuts,L_,O):
    for k,e_ in(('f','front'),('b','back')):
        for n in('cutoff','release','compression'):
            d=abs(l[k][n]-o[e_][n]); w=max(w,(d,f'{n}, {e_}, {q} %'))
    if q in(50,25):
        for e_ in('front','back'):
            for n in('cutoff','release','compression'): add(f'valve.{n}_{e_}_{q}',o[e_][n],'% stroke')
add('valve.two_code_worst_gap',w[0],'% stroke',w[1]); save('valvegear_report',r)
