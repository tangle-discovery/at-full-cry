#!/usr/bin/env python3
"""Valve gear tolerance stack on the true linkage (analysis/valvegear_check.py): what each error does to lead, cutoff and the beat.
Tolerances are assumed 1914 back-shop working limits; change TOL and rerun. usage: stack.py [samples]"""
import sys, os, json, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','analysis'))
import valvegear_check as v; from common import save, P, M
G=v.printed(v.G0); A7=v.travel_arm(G); Z=v.events(G,A7)['zero']; NOTCH={25:v.arm_for(G,25,Z),50:v.arm_for(G,50,Z)}
HEAD=dict(q.split('=') for q in open(os.path.join(H,'..','analysis','torque_input_70.csv')).readline().split() if '=' in q)
CL=float(HEAD['clearance']); HP=float(HEAD['ihp'])   # clearance and power at 70 mph, 30 %, as the engine model last ran
TOL=dict(ecc_ang=(.5,'deg','eccentric crank set round its pin, 1/16 in at 7 1/2 in radius'),ecc=(1/32,'in','eccentric throw'),eccrod=(1/32,'in','eccentric rod length'),trx=(1/32,'in','link trunnion fore and aft'),trz=(1/16,'in','link trunnion height, box wear and spring sag'),
    up=(1/64,'in','combination lever short arm'),low=(1/32,'in','combination lever long arm'),bar=(1/32,'in','radius bar length'),union=(1/32,'in','union link'),spindle=(1/64,'in','valve on its spindle'),arm=(.1,'deg','lift arm, one side against the other'))
QUARTER=.10 # deg, wheel quartering, 1/40 in at the crank pin
def ev(d,notch,mode='set'):
    """mode 'set': the valve setter has divided the lead in full gear and only the spindle error remains; 'cold': assembled to print and never set."""
    g=dict(G); 
    for k,x in d.items():
        if k!='arm': g[k]=g[k]+x
    arm=NOTCH[notch]+np.radians(d.get('arm',0)); z=Z
    if mode=='set': z=v.solve(g,np.array([0.,np.pi]),A7)['xv'].mean()
    return v.events(g,arm,240,z)
def mep(e,pa=190.,pb=22.):
    """ideal hyperbolic card for one end, psi, and steam per stroke in swept volumes at admission density. Used only for differences."""
    c,r,k=e['cutoff']/100,e['release']/100,e['compression']/100; p1=(c+CL)*np.log((r+CL)/(c+CL))
    w=pa*(c+p1)+(pa*(c+CL)/(r+CL)+pb)/2*(1-r)-pb*(1-k)-pb*(k+CL)*np.log((k+CL)/CL); m=(c+CL)-(k+CL)*pb/pa; return w,m
def engine(dR,dL,q,notch,mode):
    R,Lf=ev(dR,notch,mode),ev(dL,notch,mode); w=[mep(e[k]) for e in(R,Lf) for k in('front','back')]; W=sum(a for a,_ in w); m=sum(b for _,b in w)
    # beats: release instants in degrees of the right crank; even is 90 apart
    t=np.sort(np.array([R['front']['deg']['release'],R['back']['deg']['release']+180,Lf['front']['deg']['release']+90+q,Lf['back']['deg']['release']+270+q])%360); gap=np.diff(np.append(t,t[0]+360)); st=np.array([b for _,b in w])
    return dict(lead=[e[k] for e in(R,Lf) for k in('lead_front','lead_back')],cut=[e[k]['cutoff'] for e in(R,Lf) for k in('front','back')],W=W,m=m,gap=gap,beat=100*(st.max()/st.min()-1))
def main(N=300):
    r=[]; add=lambda i,x,u,note='',inp='': r.append(dict(id=i,value=x,unit=u,tag='computed',inputs=inp,note=note)); rows=[]
    base={n:engine({},{},0,n,'set') for n in(25,50)}; b=base[25]
    add('tol.nominal_cutoff_split_25',b['cut'][0]-b['cut'][1],'% stroke','front less back with every part to print: the rods\' own angularity'); add('tol.nominal_beat_uneven_25',b['beat'],'% steam','loudest beat over softest, every part to print'); add('tol.nominal_beat_gap_error_25',np.abs(b['gap']-90).max(),'deg')
    wc={'lead':0,'cutsplit':0}
    for k,(t,u,why) in TOL.items():
        o={}
        for mode in('set','cold'):
            hi,lo=ev({k:t},25,mode),ev({k:-t},25,mode); o[mode]=[(hi[x]-lo[x])/2 for x in('lead_front','lead_back')]+[(hi[x]['cutoff']-lo[x]['cutoff'])/2 for x in('front','back')]
        rows.append((k,t,u,*o['cold'],*o['set'],why)); wc['lead']+=max(abs(o['set'][0]),abs(o['set'][1])); wc['cutsplit']+=abs(o['set'][2]-o['set'][3])
    with open(os.path.join(H,'sensitivity.csv'),'w') as F:
        F.write('# at 25 % cutoff; change for plus one tolerance. cold = assembled to print and not set; set = lead divided in full gear afterwards\npart,tolerance,unit,cold_lead_front_in,cold_lead_back_in,cold_cutoff_front_pct,cold_cutoff_back_pct,set_lead_front_in,set_lead_back_in,set_cutoff_front_pct,set_cutoff_back_pct,what\n')
        for q in rows: F.write(','.join(f'{x:.5g}' if isinstance(x,float) else str(x).replace(',',';') for x in q)+'\n'); print(f'{q[0]:9s}'+' '.join(f'{x:8.4f}' for x in q[3:11]))
    add('tol.worst_case_lead_error',wc['lead'],'in','every tolerance at its limit the wrong way, valves set, 25 % cutoff'); add('tol.worst_case_cutoff_split_added',wc['cutsplit'],'% stroke','front to back, over the nominal split')
    big=max(rows,key=lambda q:abs(q[5]-q[6])); add('tol.largest_single_cutoff_split_cold',abs(big[5]-big[6]),'% stroke',big[0]+': '+big[7+4]); 
    rng=np.random.default_rng(1914); S={}
    for mode in('cold','set'):
        for n in(25,50):
            o=[]
            for i in range(N if n==25 else N//2):
                d=[{k:float(np.clip(rng.normal(0,t/2),-1.5*t,1.5*t)) for k,(t,_,_) in TOL.items()} for _ in(0,1)]; o.append(engine(*d,rng.normal(0,QUARTER/2),n,mode))
            S[mode,n]=o; c=np.array([x['cut'] for x in o]); l=np.array([x['lead'] for x in o]); bt=np.array([x['beat'] for x in o]); gp=np.array([np.abs(x['gap']-90).max() for x in o]); B0=base[n]
            # power lost at the same steam: work per pound against the nominal engine
            eff=np.array([x['W']/x['m'] for x in o])/(B0['W']/B0['m']); lost=100*(1-eff); p95=lambda x:float(np.percentile(x,95)); t=f'{mode}_{n}'
            add(f'tol.mc_lead_spread_{t}',p95(np.ptp(l,axis=1)),'in','95 of 100 engines have less difference among their four leads'); add(f'tol.mc_cutoff_spread_{t}',p95(np.ptp(c,axis=1)),'% stroke','same, among the four cutoffs'); add(f'tol.mc_beat_uneven_{t}',p95(bt),'% steam','loudest beat over softest'); add(f'tol.mc_beat_gap_{t}',p95(gp),'deg','worst error in spacing from an even 90 deg'); add(f'tol.mc_power_lost_{t}',HP*p95(np.maximum(lost,0))/100,'hp',f'at the same steam, of {HP:.0f} ihp; ideal card, so differences only')
    # Monte Carlo convergence
    a=[x['beat'] for x in S['set',25]]; add('tol.mc_half_sample_check',float(np.percentile(a[:N//2],95)),'% steam','beat figure from half the samples')
    # gross errors a driver would report
    for nm,d in(('ecc_crank_slipped_3deg',{'ecc_ang':3.}),('ecc_rod_eighth_long',{'eccrod':.125}),('valve_eighth_off_spindle',{'spindle':.125})):
        e=engine(d,{},0,25,'cold'); add(f'tol.fault_{nm}_beat',e['beat'],'% steam','one side only, 25 % cutoff'); add(f'tol.fault_{nm}_power',HP*(1-e['W']/e['m']/(b['W']/b['m'])),'hp','at the same steam'); add(f'tol.fault_{nm}_cutoffs',e['cut'][0]-e['cut'][1],'% stroke','front less back on the bad side; good side is %.1f'%(e['cut'][2]-e['cut'][3])); add(f'tol.fault_{nm}_gap',np.abs(e['gap']-90).max(),'deg')
    save('tolerances/stack.py',r)
if __name__=='__main__': main(int(sys.argv[1]) if len(sys.argv)>1 else 300)
