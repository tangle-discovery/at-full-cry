"""Rebuild individual L1s test runs by matching the same marker across figures (independent axes), and report closure of the readings."""
import csv,numpy as np
from scipy.optimize import linear_sum_assignment as LSA
R=[r for r in csv.reader(open('../data/L1s_1917.csv')) if r and not r[0].startswith('#')][1:]
g=lambda f,s:np.array([(float(r[4+1]),float(r[7])) for r in R if r[1]==f and r[3]==s and r[2]=='point' and r[0]=='L1s'])
GRATE=70.0
f10=g('fig10','indicated_horsepower'); f8=g('fig8','dry_coal_per_ihp_hour'); f9=g('fig9','superheated_steam_per_ihp_hour'); f5=g('fig5','equiv_evap_per_lb_dry_coal'); f6=g('fig6','equiv_evap_per_lb_dry_coal'); f7=g('fig7','boiler_efficiency')
def match(A,B,sc,cut):
    A,B=np.array(A),np.array(B); d=np.sqrt((((A[:,None]-B[None])/sc)**2).sum(2)); d2=np.minimum(d,cut*3); i,j=LSA(d2); return {a:b for a,b in zip(i,j) if d[a,b]<cut}
base=[(c/GRATE,h,c/h) for c,h in f10]            # coal rate, ihp, coal/ihp from fig 10
m8=match([(b[1],b[2]) for b in base],[(x,y) for x,y in f8],[8,.08],4)
m9=match([(b[1],) for b in base],[(x,) for x,_ in f9],[8],3) if 0 else match([(b[1],0) for b in base],[(x,0) for x,_ in f9],[8,1],3)
m5=match([(b[0],0) for b in base],[(x,0) for x,_ in f5],[.8,1],3)
rows=[]
print('n10,8,9,5,6,7',*map(len,(f10,f8,f9,f5,f6,f7)),'matched',len(m8),len(m9),len(m5))
dc=[f8[b][1]-base[a][2] for a,b in m8.items()]; print('coal/ihp fig8 minus fig10-derived: mean %.3f sd %.3f'%(np.mean(dc),np.std(dc)))
# fig5 -> evap = rate*GRATE*EE ; fig6 x*HS*... find heating surface that closes
o=[(x*GRATE*y,y) for x,y in f5]; 
best=None
for HS in np.arange(4600,5300,5):
    m=match([(e/HS,y) for e,y in o],[(x,y) for x,y in f6],[.12,.05],4)
    if len(m)<20: continue
    s=np.std([o[a][0]/HS-f6[b][0] for a,b in m.items()]); k=(-len(m),s)
    if best is None or k<best[0]: best=(k,HS,m)
print('heating surface that closes figs 5 and 6: %d ft2 (published total, fire side, incl. superheater: 4847.7), matched %d, sd %.3f lb/ft2/h'%(best[1],-best[0][0],best[0][1]))
# efficiency closure: EE*970.4/BTU
m56=best[2]; 
E=np.array([y*970.4/14140*100 for _,y in f5]); print('efficiency from fig5 and 14140 Btu/lb: max %.1f min %.1f; fig7 max %.1f min %.1f'%(E.max(),E.min(),f7[:,1].max(),f7[:,1].min()))
fd=[('fig2','draft_front_of_diaphragm'),('fig2','draft_back_of_diaphragm'),('fig2','draft_firebox'),('fig2','draft_ashpan'),('fig1','firebox_temp'),('fig1','smokebox_temp'),('fig1','superheat')]
S={s:g(f,s) for f,s in fd}
hdr=['run','coal_rate_lb_ft2_h','ihp','dry_coal_lb_ihp_h','steam_lb_ihp_h','equiv_evap_lb_lb','equiv_evap_lb_h','steam_lb_h']+[s for _,s in fd]
for a in np.argsort(f10[:,0]):
    c,h=f10[a]; r=c/GRATE; st=f9[m9[a]][1] if a in m9 else np.nan; ee=f5[m5[a]][1] if a in m5 else np.nan
    row=[r,h,c/h,st,ee,ee*c,st*h]
    rr=f5[m5[a]][0] if a in m5 else r
    others=np.delete(f10[:,0]/GRATE,a); amb=np.min(np.abs(others-r))<1.2
    for _,s in fd:
        d=abs(S[s][:,0]-rr); o_=np.sort(d); near=[S[s][i,1] for i in np.where(d<.9)[0]]
        row.append(near[0] if len(near)==1 and not amb else np.nan)     # ambiguous x -> left blank
    rows.append(row)
with open('../data/L1s_1917_runs.csv','w') as fh:
    fh.write('# COMPUTED by digitise/link_runs.py from L1s_1917.csv: one row per L1s test, rebuilt by matching markers that share an abscissa. Blank = no unique match. coal_rate = fig 10 coal / 70 ft2.\n')
    w=csv.writer(fh); w.writerow(hdr)
    for i,r in enumerate(rows): w.writerow([i+1]+['' if np.isnan(v) else '%.4g'%v for v in r])
