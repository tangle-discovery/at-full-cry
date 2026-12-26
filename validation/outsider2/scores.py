#!/usr/bin/env python3
"""The two sealed predictions, taken apart. Reads the filed csv files, changes nothing. python3 validation/outsider2/scores.py"""
import csv,os,statistics as st,numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',''); rd=lambda f:list(csv.DictReader(l for l in open(D+f) if l[0]!='#')); F=lambda v:float(v) if v not in ('',None) else None
s=lambda e:f'{100*st.mean(e):+5.1f} % scatter {100*st.pstdev(e):4.1f}, worst {100*max(e,key=abs):+5.1f} (n={len(e)})'
P={r['run']:r for r in rd('E3sd_prediction.csv')}; H={r['run']:r for r in rd('data/E3sd_heldback.csv')}; R=rd('data/E3sd_runs.csv')
for r in H.values():
    for e in rd('data/E3sd_heldback_errata.csv'):
        c=e.get('name')
        if e['run']==r['run'] and c in r: r[c]=e['used']
rows=[(k,float(p['valve_in']),float(p['rpm']),float(p['cutoff_actual_pct']),float(p['ihp_pred'])/F(H[k]['ihp'])-1,float(p['steam_lb_h_pred'])/F(H[k]['steam_to_engines_lb_h'])-1) for k,p in P.items()]
print('No. 318, as filed');
for n,f in (('all 19',lambda q:1),('14 in valve, the engine as built',lambda q:q[1]==14),('10 and 7 in',lambda q:q[1]<14),('14 in, 240 rpm and over',lambda q:q[1]==14 and q[2]>=240),('14 in, 200 rpm and under',lambda q:q[1]==14 and q[2]<=200)):
    q=[x for x in rows if f(x)]; print(f'  {n:34s} power {s([x[4] for x in q])} | steam {s([x[5] for x in q])}')
# the yardstick the E2a prediction was filed with, applied to No. 318: a plane in cut-off and speed for mean pressure, a line for steam against power, open runs of each valve only
op=[r for r in R if r['split']=='open' and F(r['ihp'])]; e=[];w=[]
for D_ in (14,'small'):
    O=[r for r in op if (float(r['valve_in'])==14)==(D_==14)]; X=np.array([[1,F(r['cutoff_actual_pct']),F(r['rpm'])/100] for r in O]); y=np.array([F(r['ihp'])/F(r['rpm'])/(F(r['boiler_psig'])+14.3) for r in O]); b=np.linalg.lstsq(X,y,rcond=None)[0]
    X2=np.array([[1,F(r['ihp'])] for r in O]); b2=np.linalg.lstsq(X2,np.array([F(r['steam_to_engines_lb_h']) for r in O]),rcond=None)[0]
    for r in R:
        if r['split']!='open' and (float(r['valve_in'])==14)==(D_==14): i=(b@[1,F(r['cutoff_actual_pct']),F(r['rpm'])/100])*F(r['rpm'])*(F(r['boiler_psig'])+14.3); e.append((D_,i/F(H[r['run']]['ihp'])-1)); w.append((D_,(b2@[1,i])/F(H[r['run']]['steam_to_engines_lb_h'])-1))
print(f'  fit to the open runs, no physics     power {s([x for _,x in e])} | steam {s([x for _,x in w])}')
print(f'     its 14 in half                    power {s([x for d,x in e if d==14])} | steam {s([x for d,x in w if d==14])}')
E=rd('E2a_prediction.csv'); G={r['run']:r for r in rd('data/E2a_heldback.csv')}
m=lambda c,k:[F(p[c])/k(G[p['run']])-1 for p in E if k(G[p['run']])]; ih=lambda h:F(h['ihp']); sw=lambda h:F(h['dry_steam_lb_h'])-(F(h['steam_lost_from_boiler_lb_h']) or 0)
print('No. 5266, as filed'); print(f'  the model                            power {s(m("ihp_pred",ih))} | steam {s(m("steam_lb_h_pred",sw))}'); print(f'  fit to the open runs, no physics     power {s(m("ihp_plain",ih))} | steam {s(m("steam_lb_h_plain",sw))}')
