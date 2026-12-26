#!/usr/bin/env python3
"""Independent K4s Walschaerts solver: closed vector loops, Newton on 4 unknowns, every crank angle solved at once.
Written without reading the method in physics/valvegear.mjs. Inches. x forward from main axle, z up from main axle.
Published link lengths: RAG Mech. Ed. April 1915 p164 Fig.16 (read by eye from page image).
Eccentric circle, trunnion, lift shaft, lift arm: Engineering (London), 29 Sept. 1916, plate XXVI, the K4s's own drawing. Until 25 December 2026 the E6s's stood here (throw 7), while the other solver had moved to the K4s's.
Sizes shared with the other solver, method not: the comparison tests the solving, not the sizes. trunnion() still works the trunnion out from three layout conditions, to be held against the printed 55 and 18 1/4.
The foot stands 4.86 behind the line of the slot, the same READING of the print as in physics/valvegear.mjs."""
import numpy as np, json
G0=dict(crank=14.,rod=129.,cylz=1.,ecc=7.5,ecc_ang=-90.,eccrod=53.,foot=18.25,footback=4.86,bar=88.875,slotR=88.875,
        up=3.5,low=27.,union=14+1/32,valvez=27.,lap=1.3125,exhF=.4375,exhB=.375,port=2.09375,liftpin=14.,liftlink=13.,liftarm=18.4375,
        shaft_dx=-5.,shaft_dz=14.75, spindle=0.)
def wrist(G,th):
    x=G['crank']*np.cos(th); z=-G['crank']*np.sin(th)
    return x+np.sqrt(G['rod']**2-(z-G['cylz'])**2)
def foot_in_link(G):
    """foot in link axes (u toward valve, v up the slot tangent at the trunnion)."""
    return -G['footback'],-np.sqrt(G['foot']**2-G['footback']**2)
def trunnion(G):
    """Mid-gear: radius bar end sits at lever top with lever plumb, slot centre there too; foot must lie on the
    perpendicular to the eccentric throw so the link stands central at both dead centres."""
    G=dict(G); a,b=foot_in_link(G)
    xA=np.sqrt(G['rod']**2-G['cylz']**2)+np.sqrt(G['union']**2-(G['cylz']-(G['valvez']-G['low']))**2); zA=G['valvez']+G['up']
    G['_xV0']=xA
    # central foot position on the axle line z=0
    fx=np.sqrt(G['eccrod']**2-G['ecc']**2)
    # unknown trunnion z: rod slope s, foot z = trz + rotated -> 0
    z=17.
    for _ in range(60):
        s=np.arcsin((zA-z)/G['bar']); z=-(a*np.sin(s)+b*np.cos(s))
    G.update(trz=z,trx=fx-(a*np.cos(s)-b*np.sin(s)),trx_lever=xA-G['bar']*np.cos(s),phi0=s); return G
def printed(G):
    """trunnion where the K4s's drawing has it; link upright angle and valve centre from the plumb lever at mid gear."""
    G=dict(G); G.update(trx=55.,trz=18.25); G['phi0']=float(np.arcsin((G['valvez']+G['up']-G['trz'])/G['bar'])); G['_xV0']=G['trx']+G['bar']*np.cos(G['phi0']); return G
def link_angle(G,th):
    e=th+np.radians(G['ecc_ang']); ex=G['ecc']*np.cos(e); ez=-G['ecc']*np.sin(e); a,b=foot_in_link(G)
    dx,dz=ex-G['trx'],ez-G['trz']; d=np.hypot(dx,dz); f=np.hypot(a,b)
    c=(f*f+d*d-G['eccrod']**2)/(2*f*d); base=np.arctan2(dz,dx); foot=base+np.arccos(np.clip(c,-1,1))  # foot is on the front side of the eccentric line
    return foot-np.arctan2(b,a)
def solve(G,th,arm):
    """arm: lift arm angle above horizontal, rad (reverse gear). returns valve stem x, die offset s, etc."""
    th=np.atleast_1d(th).astype(float); n=len(th); W=wrist(G,th); ph=link_angle(G,th); R=G['slotR']
    u=np.array([np.cos(ph),np.sin(ph)]); v=np.array([-u[1],u[0]]); T=np.array([[G['trx']],[G['trz']]])
    S=np.array([G['trx']+G['shaft_dx']+G['liftarm']*np.cos(arm),G['trz']+G['shaft_dz']+G['liftarm']*np.sin(arm)])
    y=np.tile(np.array([[-5.],[G['phi0']],[0.],[G['_xV0']]]),(1,n))
    def F(y):
        s,al,ps,xv=y; be=s/R; D=T+R*(1-np.cos(be))*u+R*np.sin(be)*v; w=np.array([np.cos(al),np.sin(al)])
        A=D+G['bar']*w; L=D+G['liftpin']*w; U=(xv-G['low']*np.sin(ps),G['valvez']-G['low']*np.cos(ps))
        return np.array([A[0]-xv-G['up']*np.sin(ps),A[1]-G['valvez']-G['up']*np.cos(ps),np.hypot(L[0]-S[0],L[1]-S[1])-G['liftlink'],U[0]-W-np.sqrt(G['union']**2-(U[1]-G['cylz'])**2)])  # union pin always ahead of the wrist pin
    for it in range(30):
        f=F(y); J=np.empty((n,4,4))
        for k,h in enumerate((1e-5,1e-7,1e-7,1e-5)):
            yy=y.copy(); yy[k]+=h; J[:,:,k]=((F(yy)-f)/h).T
        d=np.linalg.solve(J,-f.T[:,:,None])[:,:,0].T; m=np.abs(d).max(0); y+=d*np.minimum(1,3/np.maximum(m,1e-30))
        if m.max()<1e-10: break
    return dict(xv=y[3],s=y[0],res=np.abs(F(y)).max(),W=W)
def cross(th,f,up):
    k=np.where((f[:-1]<0)&(f[1:]>=0) if up else (f[:-1]>=0)&(f[1:]<0))[0]
    return th[k]-f[k]*(th[k+1]-th[k])/(f[k+1]-f[k])
def events(G,arm,n=1440,zero=None):
    """zero: valve centre setting (set in full gear by the shop); default equal lead."""
    th=np.linspace(0,2*np.pi,n+1); r=solve(G,th,arm); d0=solve(G,np.array([0.,np.pi]),arm)['xv']
    if zero is None: zero=d0.mean()
    x=r['xv']-zero+G['spindle']; L=G['lap']; W=r['W']; hi,lo=W.max(),W.min()
    pf=lambda t:(hi-wrist(G,t))/(hi-lo)*100; pb=lambda t:(wrist(G,t)-lo)/(hi-lo)*100
    t2=np.concatenate([th[:-1]-2*np.pi,th]); x2=np.concatenate([x[:-1],x])
    def ev(sign,ctr,p,c):
        xs=sign*x2; w=lambda t:(np.degrees(t-ctr)+360)%360
        ad=cross(t2,xs-L,True); co=cross(t2,xs-L,False); rl=cross(t2,xs-c,False); cp=cross(t2,xs-c,True)
        g=lambda a,lo_,hi_:next((t for t in a if lo_<=np.degrees(t-ctr)<hi_),np.nan)
        T=dict(preadm=g(ad,-90,60),cutoff=g(co,0,175),release=g(rl,0,200),compression=g(cp,-170 if ctr>0 else -170,-1))
        o={k:float(p(v)) for k,v in T.items()}; o['deg']={k:float(np.degrees(v-ctr)) for k,v in T.items()}
        o['max_open']=float(min(xs.max()-L,G['port'])); return o
    dd=d0-zero+G['spindle']
    return dict(front=ev(1,0,pf,G['exhF']),back=ev(-1,np.pi,pb,G['exhB']),travel=float(x.max()-x.min()),lead_front=float(dd[0]-L),lead_back=float(-dd[1]-L),zero=float(zero),
                s=[float(r['s'].min()),float(r['s'].max())],res=float(r['res']))
def arm_for(G,cut,zero=None,lo=-0.75,hi=0.12):
    f=lambda a:0.5*sum(events(G,a,360,zero)[k]['cutoff'] for k in('front','back'))-cut
    fl=f(lo)
    for _ in range(24):
        m=(lo+hi)/2; fm=f(m)
        if np.isnan(fm): hi=m; continue
        if (fm>0)==(fl>0): lo=m
        else: hi=m
    return (lo+hi)/2
def travel_arm(G,tr=7.0):
    lo,hi=-0.9,0.
    for _ in range(24):
        m=(lo+hi)/2
        try: t=events(G,m,240)['travel']
        except Exception: t=99
        if t>tr: lo=m
        else: hi=m
    return (lo+hi)/2
if __name__=='__main__':
    T=trunnion(G0); print('worked out',{k:round(float(T[k]),4) for k in('trx','trx_lever','trz','phi0')},'printed 55, 18.25'); G=printed(G0)
    a7=travel_arm(G); z=events(G,a7)['zero']; print('hand: lap+lead =',14*3.5/30.5,' lead =',14*3.5/30.5-1.3125)
    for a in [a7]+[arm_for(G,c,z) for c in (75,60,50,40,30,25)]:
        e=events(G,a,1440,z); f,b=e['front'],e['back']
        print(f"arm {np.degrees(a):6.1f} travel {e['travel']:.3f} lead {e['lead_front']:.3f}/{e['lead_back']:.3f} cut {f['cutoff']:.1f}/{b['cutoff']:.1f} rel {f['release']:.1f}/{b['release']:.1f} comp {f['compression']:.1f}/{b['compression']:.1f} open {f['max_open']:.3f}/{b['max_open']:.3f} die {e['s'][0]:.2f}..{e['s'][1]:.2f} res {e['res']:.1e}")
