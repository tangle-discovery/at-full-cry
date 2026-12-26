#!/usr/bin/env python3
"""Rim pull against crank angle from both cylinders with inertia, where it breaks the wheels loose, and how fast they run away.
Input: analysis/torque_input*.csv (written by torque_input.mjs from the lead's cylinder model). Falls back to an ideal card."""
from common import *
import sys
def load(f):
    q=os.path.join(HERE,f)
    if os.path.exists(q):
        h=open(q).readline(); mph=float(h.split('mph=')[1].split()[0]); return np.loadtxt(q,delimiter=',',skiprows=2),mph,'physics/engine.mjs'
    return None
def ideal(cut=.82,p=205.,pb=2.,cl=.12,comp=.05,n=720):
    """square admission, hyperbolic expansion to 92 % stroke, exhaust, hyperbolic compression."""
    th=np.arange(n)*360/n; s=lambda t:(1-(R*np.cos(t)+np.sqrt(L*L-(R*np.sin(t))**2)-L+R)/(2*R)+0)
    def end(t):
        x=1-(R*np.cos(t)+np.sqrt(L*L-(R*np.sin(t))**2)-(L-R))/(2*R); out=np.sin(t)>=0; a=p+14.7
        return np.where(out,np.where(x<cut,a,np.where(x<.92,a*(cut+cl)/(x+cl),pb+14.7)),np.where(x<comp,(pb+14.7)*(comp+cl)/(x+cl),pb+14.7))-14.7
    t=np.radians(th); return np.array([th,end(t),end_b(t,cut,p,pb,cl,comp),end(t+np.pi/2),end_b(t+np.pi/2,cut,p,pb,cl,comp)]).T
def end_b(t,cut,p,pb,cl,comp):
    x=(R*np.cos(t)+np.sqrt(L*L-(R*np.sin(t))**2)-(L-R))/(2*R); out=np.sin(t)<0; a=p+14.7
    return np.where(out,np.where(x<cut,a,np.where(x<.92,a*(cut+cl)/(x+cl),pb+14.7)),np.where(x<comp,(pb+14.7)*(comp+cl)/(x+cl),pb+14.7))-14.7
def rim(D,mph,scale=1.,inertia=True):
    """rim pull F(theta), and vertical wheel load variation from rod thrust and overbalance. theta: right crank, 0 at front dead centre; the left leads it by a quarter turn, as in physics/engine.mjs ang()."""
    th=np.radians(D[:,0]); w=om(mph); F=np.zeros(len(th)); N=np.full(len(th),6*STATIC)
    for k in(0,1):
        a=th+k*np.pi/2; pf,pb=D[:,1+2*k]*scale,D[:,2+2*k]*scale; z=R*np.sin(a)+CZ; c=np.sqrt(L*L-z*z)
        dx=-R*np.sin(a)-R*np.cos(a)*z/c                                          # d(crosshead)/d(theta), forward positive; the 1 in cylinder offset is worth 2 % of power here
        acc=w*w*(-R*np.cos(a)-(R*np.cos(a))**2/c+R*np.sin(a)*z/c-(R*np.cos(a)*z)**2/c**3)
        T=pb*A_B-pf*A_F-(RECIP/g*acc if inertia else 0)                         # forward thrust on the crosshead
        F+=T*dx/RW; N+=-T*z/c                                                    # rod thrust pushes the main wheel down
        N+=(FRAC*RECIP/g*w*w*R*np.sin(a))*-1                                     # overbalance is opposite the crank
    return F,N
FRAC=M['weights']['recip_balanced_frac']
RAILS=dict(dry=.30,wet=.20,oily=.10)  # assumed, see notes
def kinetic(mu,v,kind):
    """adhesion against slip speed (ft/s): Polach form, mu*((1-A)exp(-B w)+A); A, B from Polach 2005 typical values, dry .4/.6, wet .4/.2 s/m, oily near flat."""
    A_,B=dict(dry=(.4,.6),wet=(.4,.2),oily=(.6,.2))[kind]; w=v*.3048; return mu*((1-A_)*np.exp(-B*w)+A_)
J_W=3*(9500.*30.**2)/g+4*565*R**2/g                                             # assumed: 9,500 lb a driving pair, 30 in gyration; rods and pins at crank radius
def runaway(D,mph0,kind,thr=1.,dt=5e-4,tmax=6.,steam=True):
    """drivers spin while the engine holds its speed. Steam: chest pressure falls as wheel speed outruns the ports, p*(1/(1+(rpm/240)^2)), assumed."""
    mu=RAILS[kind]; F,N=rim(D,0.,thr); th=D[:,0]; w=om(max(mph0,.1)); w0=w; a=0.; t=0.; out=[]
    F=np.append(F,F[0]); N=np.append(N,N[0]); th=np.append(th,360.+th[0]); a=th[np.argmax(F/N)]; slipping=False
    while t<tmax:
        q=np.interp(a%360,th,F); n=np.interp(a%360,th,N); rpm=w*30/np.pi; p=1/(1+(rpm/240)**2) if steam else 1
        v=(w-w0)*RW/12; f=q*p
        if not slipping: slipping=f>mu*n
        if slipping:
            w+=(f-kinetic(mu,max(v,0),kind)*n)*RW/J_W*dt
            if w<=w0: w=w0; slipping=False
        a+=np.degrees(w*dt); t+=dt; out.append((t,w*RW/17.6,a))
    return np.array(out)
if __name__=='__main__':
    r=[]; add=lambda i,v,u,t='computed',inp='',note='',pub=None: r.append(dict(id=i,value=v,unit=u,tag=t,inputs=inp,note=note,published=pub)); data={}
    got=load('torque_input.csv'); D,mph,src=got if got else (ideal(),5.,'ideal card'); F,N=rim(D,mph); I=ideal(); Fi,Ni=rim(I,0.,inertia=False)
    add('traction.mean_start',F.mean(),'lb',inp=src,note='indicated, full gear, regulator wide open',pub=None); add('traction.mean_start_ideal_card',Fi.mean(),'lb',inp='82 % cutoff')
    add('traction.prr_formula_80pct',.8*P*BORE**2*28/80,'lb',inp='0.8 P d2 s/D',note='The July 1914 table prints 41,845 lb, which is 0.80 of 205 psi on this formula',pub=41845)
    for nm,f,n,d in(('',F,N,D),('_ideal',Fi,Ni,I)):
        k=f.argmax(); add('traction.peak_over_mean'+nm,f.max()/f.mean(),'ratio',note=f'at {d[k,0]:.0f} deg of the right crank'); add('traction.min_over_mean'+nm,f.min()/f.mean(),'ratio',note=f'at {d[f.argmin(),0]:.0f} deg')
    dem=F/N; k=dem.argmax(); add('adhesion.demand_peak',dem.max(),'mu',note=f'adhesion needed wide open at starting, worst at {D[k,0]:.0f} deg'); add('adhesion.demand_mean',F.mean()/(6*STATIC),'mu'); add('adhesion.factor',6*STATIC/(.8*P*BORE**2*28/80),'ratio',note='published 4.78',pub=4.78)
    for kd,mu in RAILS.items():
        lo,hi=0.,1.5
        for _ in range(40):
            m_=(lo+hi)/2; f,n=rim(D,mph,m_); (lo,hi)=(m_,hi) if (f/n).max()<mu else (lo,m_)
        add(f'adhesion.slip_pressure_{kd}',lo*205,'psi',inp=f'mu {mu}, assumed',note='steam chest gauge pressure at which the wheels let go, full gear' if lo<1.49 else 'never'); add(f'adhesion.angle_{kd}',D[(rim(D,mph,lo)[0]/rim(D,mph,lo)[1]).argmax(),0],'deg')
        add(f'adhesion.mean_pull_at_slip_{kd}',lo*F.mean(),'lb',note='all the pull this rail allows')
    for kd in('wet','oily'):
        o=runaway(D,3.,kd); t30=np.interp(30,o[:,1],o[:,0]) if o[:,1].max()>30 else np.nan; add(f'wheelspin.time_to_30mph_{kd}',t30,'s',inp='from 3 mph, regulator left wide open; 9,500 lb a pair assumed'); add(f'wheelspin.speed_after_2s_{kd}',np.interp(2,o[:,0],o[:,1]),'mph'); o2=runaway(D,3.,kd,dt=2.5e-4); add(f'wheelspin.speed_after_2s_{kd}_half_step',np.interp(2,o2[:,0],o2[:,1]),'mph'); add(f'wheelspin.top_speed_{kd}',o[:,1].max(),'mph'); add(f'wheelspin.turns_to_30mph_{kd}',np.interp(t30,o[:,0],(o[:,2]-o[0,2])/360) if t30==t30 else np.nan,'turns')
        data[kd]=o[::40].tolist()
    # hand: angular acceleration
    add('wheelspin.hand_accel_oily',(F.mean()-.06*6*STATIC)*RW**2/J_W/17.6,'mph/s',note='mean pull less sliding friction at 0.06, over the wheel inertia'); add('wheelspin.rotating_mass_equiv',J_W*g/RW**2,'lb',note='at the rim')
    got=load('torque_input_70.csv')
    if got:
        D7,m7,_=got; f,n=rim(D7,m7); f0,_=rim(D7,m7,inertia=False); add('traction.mean_70mph',f.mean(),'lb',inp='30 % cutoff'); add('traction.peak_over_mean_70mph',f.max()/f.mean(),'ratio',note='with inertia'); add('traction.peak_over_mean_70mph_no_inertia',f0.max()/f0.mean(),'ratio'); add('adhesion.demand_peak_70mph',(f/n).max(),'mu',note='slips here only on a bad rail'); data['rim70']=np.c_[D7[:,0],f,n][::4].tolist()
        add('traction.closure_70mph',100*(f.mean()*m7/375/float(open(os.path.join(HERE,'torque_input_70.csv')).readline().split('ihp=')[1].split()[0])-1),'%',note='work at the rim against the indicated power it came from')
    data['rim']=np.c_[D[:,0],F,N][::4].tolist(); save('adhesion',r,data)
