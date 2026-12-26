#!/usr/bin/env python3
"""Printed tests of the claim, with no engine model in them. python3 analysis/even_beat/altoona.py
1. Fry's sentence (1926): at equal steam, do draft and boiler efficiency depend on beats a minute? E6s, L1s, K2sa, H8sb on the Altoona plant.
2. Lipetz's Atlantics (1926): how much of 'fuel falls more than water' is only the lower rate of firing?
3. Missouri Pacific 1699 (six beats) against L1s (four), at equal evaporation."""
import csv,os
import numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../validation/data/')
def rows(f): return [r for r in csv.DictReader(l for l in open(D+f) if not l.startswith('#'))]
def v(r,k):
    try: return float(r[k])
    except (ValueError,KeyError): return np.nan
def fit(X,y):
    ok=np.isfinite(X).all(1)&np.isfinite(y); X,y=X[ok],y[ok]; n,k=X.shape; b,*_=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; s=np.sqrt(e@e/(n-k)); se=s*np.sqrt(np.diag(np.linalg.inv(X.T@X))); return b,se,s,n
GROUPS=[]
def group(name,R,steam,draft,eff): GROUPS.append((name,*(np.array([v(r,k) for r in R]) for k in (steam,'rpm',draft,eff))))
def pooled(y,skip=()):
    """each engine and nozzle keeps its own level and slope against steam; the effect of doubling the beats is common to all"""
    G=[g for g in GROUPS if g[0] not in skip]; X=[];Y=[]
    for i,(n,S,N,d,E) in enumerate(G):
        for s,r,a,b in zip(S,N,d,E):
            row=np.zeros(2*len(G)+1); row[2*i]=1; row[2*i+1]=np.log(s/30000); row[-1]=np.log2(r/160); X.append(row); Y.append(np.log(a) if y=='draft' else b)
    b,se,s,n=fit(np.array(X),np.array(Y)); return b[-1],se[-1],s,n
if __name__=='__main__':
    group('E6s',rows('E6s_bulletin27_runs.csv'),'steam_to_engines_lb_h','draft_front_diaphragm_inH2O','boiler_eff_pct')
    K=rows('B23_K2sa_H8sb_runs.csv')
    for c in ('K2sa','H8sb'):
        for noz in sorted({r['nozzle_in2'] for r in K if r['class']==c}): group(f'{c} {noz}',[r for r in K if r['class']==c and r['nozzle_in2']==noz],'steam_to_engines_lb_h','draft_front_diaphragm_inH2O','boiler_efficiency_pct')
    B30=rows('L1s_bulletin30_runs.csv')   # half of these ran without the brick arch: another boiler, so another group
    for a in ('with','without'): group(f'L1s {a} arch',[r for r in B30 if r['brick_arch']==a],'steam_to_engines_lb_h','draft_front_diaphragm_inH2O','boiler_eff_pct')
    print('Altoona, four beats a turn. Groups:',', '.join(f'{g[0]} n={len(g[1])} rpm {np.nanmin(g[2]):.0f}-{np.nanmax(g[2]):.0f}' for g in GROUPS))
    for skip in [()]+[(g[0],) for g in GROUPS]:
        a,ae,s1,n=pooled('draft',skip); b,be,s2,m=pooled('eff',skip); print(f'  doubling the beats at equal steam: draft {100*(np.exp(a)-1):+.1f} % (+-{200*ae:.1f}), boiler efficiency {b:+.2f} points (+-{2*be:.2f}); n={n},{m}; scatter {100*s1:.0f} %, {s2:.1f} points','' if not skip else 'without '+skip[0])
    # 2. boiler efficiency against evaporation, then ask the same boiler for 10 and 18 per cent less steam
    print('\nFuel saved when the same boiler, four beats, is asked for 10 to 18 per cent less steam')
    # L1s 1917 (Bulletin 28) gives pounds of water a pound of coal; efficiency from the published 14,140 Btu
    curve=lambda R,w,e,k=1:np.array([(v(r,w),v(r,e)*k) for r in R if np.isfinite(v(r,w)*v(r,e))]).T
    E6=curve(rows('E6s_bulletin27_runs.csv'),'equiv_evap_lb_h','boiler_eff_pct'); L17=curve(rows('L1s_1917_runs.csv'),'equiv_evap_lb_h','equiv_evap_lb_lb',970.4/14140*100); LA=curve([r for r in B30 if r['brick_arch']=='with'],'equiv_evap_lb_h','boiler_eff_pct'); LN=curve([r for r in B30 if r['brick_arch']=='without'],'equiv_evap_lb_h','boiler_eff_pct')
    for name,(W,E) in (('E6s',E6),('L1s 1917',L17),('L1s with arch',LA)):
        (a,b),se,s,n=fit(np.c_[np.ones(len(W)),W],E)
        for f in (.4,.7,1): W0=f*W.max(); print(f'  {name} at {W0:6.0f} lb/h, efficiency {a+b*W0:.0f} %:',', '.join(f'water -{c} % gives fuel -{100*(1-(1-c/100)*(a+b*W0)/(a+b*W0*(1-c/100))):.1f} %' for c in (10,18)))
    # 3. No. 1699: Railway Mechanical Engineer, July 1925, table. dry coal lb/h, equivalent evaporation lb/h, boiler efficiency
    T=[(2778,32126,83),(3000,31104,74),(2852,32684,82),(3717,38332,74),(8636,67349,55),(10173,82877,58),(7056,71845,70),(10626,83453,54),(5005,46890,65),(11948,84705,49)]
    print('\nNo. 1699 (six beats, arch and syphon, 66.8 sq ft) less L1s (four beats, 70 sq ft), points of boiler efficiency at the same evaporation')
    for name,(w,e) in (('L1s with arch, 1916, coal 13,088 Btu',LA),('L1s without arch, 1916, same coal',LN),('L1s 1917, coal 14,140 Btu',L17)):
        c,ce,s,n=fit(np.c_[np.ones(len(w)),w],e); d=np.array([y-(c[0]+c[1]*b) for _,b,y in T if b<=w.max()*1.02]); print(f'  against {name}: n={n} scatter {s:.1f}; mean {d.mean():+.1f}, standard error {d.std(ddof=1)/len(d)**.5:.1f} ({len(d)} tests inside its range)')
