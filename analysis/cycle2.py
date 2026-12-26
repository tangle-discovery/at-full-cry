#!/usr/bin/env python3
"""SECOND CODE for the cylinders: one engine cycle by crank angle, written from the balances and not from physics/engine.mjs.
Six control volumes (four cylinder ends, steam chest and pipes, exhaust passage), each with a mass and an internal energy balance.
Differs from engine.mjs on purpose in everything but the stated inputs:
  steam      IAPWS-95 through CoolProp, equilibrium wet steam below saturation (engine.mjs: Callendar 1900, which stays dry when it should be wet)
  integrator LSODA, variable order and step, restarted at every port edge, rtol 1e-7 (engine.mjs: explicit fixed steps)
  port flow  isentropic nozzle on the local real-gas exponent k = -(v/p)(dp/dv)_s of the upstream steam
  walls      cast iron as a half space: surface temperature from the heat flux by Fourier series, mean set so no net heat goes in over a turn
Shared, because it is input: dimensions, CAL coefficients, valve motion table (its own second code is valvegear_check.py).
usage: python analysis/cycle2.py [case,case,...|all] [--steam callendar|dry] [--wall lumped] [--knoz 1.3] [--tol 1e-7] [--N engine steps] [--revs engine turns] [-v]
about 15 s a case; split the list over two processes with CYCLE2_OUT=file for each.   writes analysis/out/cycle2[_variant].json"""
import json, subprocess, sys, os, time
import numpy as np, numba as nb
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
import CoolProp.CoolProp as CP
HERE=os.path.dirname(os.path.abspath(__file__)); PSI=6894.757; LB=.45359237; IN=.0254; ATM=101325.; F=1/1.8
AS=CP.AbstractState('HEOS','Water')
def tsat(p): AS.update(CP.PQ_INPUTS,p,1); return AS.T()
def h_pT(p,T): AS.update(CP.PT_INPUTS,p,T); return AS.hmass()

# ---------- steam as tables of ln p and T over (ln v, du) with du = u - u_g(v): the saturation line is a grid line, so its kink is kept sharp
NX,NY=100,81; X=np.linspace(np.log(.06),np.log(6.),NX); Y=np.linspace(-6e5,1.0e6,NY)
def split_dy(Z,j0): # derivative along du taken separately on each side of the saturation line
    lo=CubicSpline(Y[:j0+1],Z[:,:j0+1],axis=1)(Y[:j0+1],1); hi=CubicSpline(Y[j0:],Z[:,j0:],axis=1)(Y[j0:],1); return lo,hi
def steam_table(kind):
    j0=int(np.argmin(abs(Y))); assert abs(Y[j0])<1e-6
    LP=np.zeros((NX,NY)); TT=np.zeros((NX,NY)); UG=np.zeros(NX)
    if kind=='callendar':
        sys.path.insert(0,HERE); R=461.5;n=10/3;b=.001;c0=.0263;B=1.943e6
        for i,x in enumerate(X):
            v=np.exp(x); UG[i]=2.55e6
            for j,y in enumerate(Y):
                p=max(500.,(UG[i]+y-B)/(n*(v-b))); T=p*(v-b)/R
                for _ in range(60): T=p*(v-b+c0*(373.15/T)**n)/R
                LP[i,j]=np.log(p); TT[i,j]=T
    else:
        from scipy.optimize import brentq
        for i,x in enumerate(X):
            v=np.exp(x)
            def fg(T): AS.update(CP.QT_INPUTS,1,T); return AS.rhomass()*v-1
            Ts=brentq(fg,300,600); AS.update(CP.QT_INPUTS,1,Ts); UG[i]=AS.umass()
            Tg=np.linspace(Ts,Ts+950,160); ug=[]; pg=[]
            for T in Tg:
                if T==Ts: ug.append(UG[i]); AS.update(CP.QT_INPUTS,1,Ts); pg.append(AS.p()); continue
                AS.update(CP.DmassT_INPUTS,1/v,T); ug.append(AS.umass()); pg.append(AS.p())
            s=CubicSpline(np.array(ug)-UG[i],np.c_[np.log(pg),Tg]); LP[i,j0:],TT[i,j0:]=s(Y[j0:]).T
            Tw=np.linspace(280,Ts,160); uw=[];pw=[]
            for T in Tw:
                AS.update(CP.QT_INPUTS,0,T); vf,uf=1/AS.rhomass(),AS.umass(); AS.update(CP.QT_INPUTS,1,T); vg_,ug_=1/AS.rhomass(),AS.umass()
                q=(v-vf)/(vg_-vf); uw.append(uf+q*(ug_-uf)); pw.append(AS.p())
            if kind=='dry': # supersaturated: the dry-steam surface continued below saturation by its own slope in ln p and T (test of condensation only)
                gam=1.3; e=ug[1]-ug[0]; dT=(Tg[1]-Tg[0])/e
                Tm=Ts+Y[:j0]*dT; TT[i,:j0]=Tm; LP[i,:j0]=np.log(pg[0])+np.log(np.maximum(Tm/Ts,.2))
            else:
                s=CubicSpline(np.array(uw)-UG[i],np.c_[np.log(pw),Tw],extrapolate=True); lo=Y[:j0]; k=lo>=uw[0]-UG[i]
                LP[i,:j0],TT[i,:j0]=s(np.maximum(lo,uw[0]-UG[i])).T
    def pack(Z):
        zx=CubicSpline(X,Z,axis=0)(X,1); a,bb=split_dy(Z,j0); c,d=split_dy(zx,j0)
        out=np.zeros((2,4,NX,NY)); 
        for s,(zy,zxy,sl) in enumerate(((a,c,slice(0,j0+1)),(bb,d,slice(j0,NY)))): out[s,0]=Z; out[s,1]=zx; out[s,2][:,sl]=zy; out[s,3][:,sl]=zxy
        return out
    return dict(ug=np.c_[UG,CubicSpline(X,UG)(X,1)],lp=pack(LP),T=pack(TT),j0=j0)
@nb.njit(cache=True)
def herm(t): return (1+2*t)*(1-t)**2, t*(1-t)**2, t*t*(3-2*t), t*t*(t-1), 6*t*t-6*t, 3*t*t-4*t+1, 6*t-6*t*t, 3*t*t-2*t
@nb.njit(cache=True)
def look(Z,i,j,s,a,b,c,d,hx,hy):
    A=Z[s]; r=0.
    for p,(q,w) in enumerate(((a[0],a[1]),(a[2],a[3]))):
        for m,(e,g) in enumerate(((b[0],b[1]),(b[2],b[3]))):
            r+=q*e*A[0,i+p,j+m]+w*hx*e*A[1,i+p,j+m]+q*g*hy*A[2,i+p,j+m]+w*hx*g*hy*A[3,i+p,j+m]
    return r
@nb.njit(cache=True)
def state(v,u,x0,hx,y0,hy,nx,ny,j0,ug,LP,TT):
    """p, T and the isentropic exponent k from v,u"""
    x=np.log(v); f=(x-x0)/hx; i=min(max(int(np.floor(f)),0),nx-2); t=f-i; a=herm(t)
    usat=a[0]*ug[i,0]+a[1]*hx*ug[i,1]+a[2]*ug[i+1,0]+a[3]*hx*ug[i+1,1]; dus=(a[4]*ug[i,0]+a[6]*ug[i+1,0])/hx+a[5]*ug[i,1]+a[7]*ug[i+1,1]
    y=u-usat; g=(y-y0)/hy; j=min(max(int(np.floor(g)),0),ny-2); s=1 if j>=j0 else 0; b=herm(g-j)
    lp=look(LP,i,j,s,a,b,a,b,hx,hy); T=look(TT,i,j,s,a,b,a,b,hx,hy)
    ax=(a[4]/hx,a[5]/hx,a[6]/hx,a[7]/hx); by=(b[4]/hy,b[5]/hy,b[6]/hy,b[7]/hy)
    lpx=look(LP,i,j,s,ax,b,a,b,hx,hy); lpy=look(LP,i,j,s,a,by,a,b,hx,hy)
    p=np.exp(lp); k=-(lpx-lpy*dus)+lpy*p*v   # -(v/p)(dp/dv)_u + v (dp/du)_v ... with (du/dv)_s = -p
    return p,T,k,y
@nb.njit(cache=True)
def G(p1,v1,k,p2):
    """isentropic mass flux, kg/s per m2 of effective area"""
    r=p2/p1
    if r>=1.: return 0.
    rc=(2/(k+1))**(k/(k-1)); r=max(r,rc); lin=1.
    if r>.9995: lin=(1-r)/.0005; r=.9995        # laminar-like start: keeps the slope finite when two spaces equalise
    return lin*np.sqrt(2*k/(k-1)*p1/v1*(r**(2/k)-r**((k+1)/k)))
@nb.njit(cache=True)
def per(tab,th): # periodic C1 table
    n=tab.shape[0]; f=(th/(2*np.pi))%1.*n; i=int(f)%n; t=f-int(f); h=2*np.pi/n; a=herm(t); m=(i+1)%n
    return a[0]*tab[i,0]+a[1]*h*tab[i,1]+a[2]*tab[m,0]+a[3]*h*tab[m,1]
@nb.njit(cache=True)
def rhs(th,y,c,valve,wall,Ap,x0,hx,y0,hy,nx,ny,j0,ug,LP,TT,out):
    """c: om,crank,rod,cylz,Vc,Vs,Ve,An,peri*cd,lap,exh,port,hCyl,bore,pB,hB,K,pOut,w0,w1 (SI). y: m,U x6, then W x4, Qin x4, mBoil, mExh, |Q|, int hA x4, int hAT"""
    om,cr,rod,cz,Vc,Vs,Ve,An,pc,lap,exh,port,hc,bore,pB,hB,K,pOut,w0,w1,Apass,knoz=c
    d=np.zeros(y.shape[0]); p=np.zeros(6);T=np.zeros(6);k=np.zeros(6);v=np.zeros(6);h=np.zeros(6);V=np.zeros(6);dV=np.zeros(4); V[4]=Vs;V[5]=Ve
    for i in range(4):
        a=th-(i//2)*np.pi/2; z=-cr*np.sin(a)-cz; rt=np.sqrt(rod*rod-z*z); w=cr*np.cos(a)+rt; dw=-cr*np.sin(a)+z*cr*np.cos(a)/rt
        if i%2==0: V[i]=Vc+Ap[i]*(w0-w); dV[i]=-Ap[i]*dw*om
        else: V[i]=Vc+Ap[i]*(w-w1); dV[i]=Ap[i]*dw*om
    for i in range(6):
        v[i]=V[i]/y[2*i]; u=y[2*i+1]*1e6/y[2*i]; p[i],T[i],k[i],_=state(v[i],u,x0,hx,y0,hy,nx,ny,j0,ug,LP,TT); h[i]=u+p[i]*v[i]
    for i in range(4):
        a=th-(i//2)*np.pi/2; x=(1. if i%2==0 else -1.)*per(valve,a)
        ai=min(port,max(0.,x-lap))*pc; ae=min(port,max(0.,exh-x))*pc
        for A,j in ((ai,4),(ae,5)):
            if A<=0: continue
            if p[i]>p[j]: f=A*G(p[i],v[i],k[i],p[j]); H=h[i]
            else: f=-A*G(p[j],v[j],k[j],p[i]); H=h[j]
            d[2*i]-=f; d[2*i+1]-=f*H; d[2*j]+=f; d[2*j+1]+=f*H
        Aw=2*Ap[i]+np.pi*bore*(V[i]-Vc)/Ap[i]+Apass; hA=hc*(p[i]/5e5)**.8*Aw; Q=hA*(T[i]-per(wall[i],th)); d[2*i+1]-=Q+p[i]*dV[i]
        d[12+i]=p[i]*dV[i]; d[16+i]=Q; d[23+i]=hA; d[22]+=abs(Q); out[i]=Q/Aw; out[4+i]=p[i]; out[14+i]=T[i]
    dp=pB-p[4]; mi=np.sqrt(abs(dp)/(K*v[4]))*(1 if dp>0 else 0); d[8]+=mi; d[9]+=mi*hB; d[20]=mi
    mo=An*G(p[5],v[5],knoz if knoz>0 else k[5],pOut); d[10]-=mo; d[11]-=mo*h[5]; d[21]=mo; out[8]=p[4]; out[9]=p[5]; out[10]=T[5]; out[11]=h[5]; out[12]=mo; out[13]=T[4]
    for i in range(6): d[2*i+1]*=1e-6
    return d/om
def wall_wave(q,om,kw=48.,al=1.35e-5): # cast iron; surface temperature of a half space from a periodic heat flux
    c=np.fft.rfft(q); n=np.arange(len(c)); Z=np.zeros(len(c),complex); Z[1:]=1/(kw*np.sqrt(1j*n[1:]*om/al)); return np.fft.irfft(c*Z,len(q))
def run(c,ST,wallmode='halfspace',tol=1e-7,maxrev=40,verbose=False):
    P,g,C=c['P'],c['gear'],c['cal']; om=c['rpm']*2*np.pi/60; A=np.pi/4*P['bore']**2; Af=(A-np.pi/4*P['tailD']**2)*IN*IN; Ab=(A-np.pi/4*P['rodD']**2)*IN*IN; Ap=np.array([Af,Ab,Af,Ab])
    cr,rod,cz=g['crank']*IN,g['rod']*IN,g['cylZ']*IN; w0=cr+np.sqrt(rod**2-cz**2); w1=-cr+np.sqrt(rod**2-cz**2)
    Vc=P['clear']*A*P['stroke']*IN**3; perim=np.pi*P['valveD']*C['perim']*IN; Vs,Ve=c['vol']['Vs'],c['vol']['Ve']; An=P['nozzle']*IN*IN*C['cdNoz']
    con=np.array([om,cr,rod,cz,Vc,Vs,Ve,An,perim*C['cdPort'],g['lap']*IN,g['exh']*IN,g['port']*IN,C['hCyl'],P['bore']*IN,c['p'],h_pT(c['p'],c['T']),c['K'],c['pOut'],w0,w1,.25,c.get('knoz',0.)])
    vt=np.array(c['tab'][:-1])*IN; n=len(vt); ths=np.arange(n+1)*2*np.pi/n; cs=CubicSpline(ths,np.r_[vt,vt[0]],bc_type='periodic'); valve=np.c_[vt,cs(ths[:-1],1)]
    # every angle at which a port edge opens, closes or stands full open: restart the integrator there
    br={0.,2*np.pi}
    for i in range(4):
        s=1 if i%2==0 else -1
        for lev in (g['lap'],g['exh'],g['lap']+g['port'],g['exh']-g['port']):
            for r in CubicSpline(ths,np.r_[vt,vt[0]]*s-lev*IN,bc_type='periodic').roots(extrapolate=False): br.add(float((r+(i//2)*np.pi/2)%(2*np.pi)))
    br=np.array(sorted(br)); br=br[np.r_[True,np.diff(br)>1e-9]]
    args=(ST['x0'],ST['hx'],ST['y0'],ST['hy'],NX,NY,ST['j0'],ST['ug'],ST['lp'],ST['T'])
    NW=720; tw=np.arange(NW)*2*np.pi/NW; Tm=np.full(4,455.); wall=np.zeros((4,NW,2)); wall[:,:,0]=455.
    def rho_u(p,T): AS.update(CP.PT_INPUTS,p,max(T,tsat(p)+3)); return AS.rhomass(),AS.umass()
    y=np.zeros(27)
    def V0(i): a=-(i//2)*np.pi/2; w=cr*np.cos(a)+np.sqrt(rod**2-(-cr*np.sin(a)-cz)**2); return Vc+Ap[i]*((w0-w) if i%2==0 else (w-w1))
    for i,(p,T,V) in enumerate([(3e5,480,V0(i)) for i in range(4)]+[(c['p']*.97,c['T'],Vs),(1.3e5,420,Ve)]):
        r,u=rho_u(p,T); y[2*i]=r*V; y[2*i+1]=r*V*u/1e6
    out=np.zeros(18); nf=0; hist=[]
    if ST['kind']=='callendar': # its u datum differs: rescale start energies and the supply enthalpy
        R=461.5;nn=10/3;b=.001;cc=lambda T:.0263*(373.15/T)**nn
        uo=lambda p,T:nn*p*(R*T/p-cc(T))+1.943e6; vo=lambda p,T:R*T/p-cc(T)+b
        for i,(p,T,V) in enumerate([(3e5,480,V0(i)) for i in range(4)]+[(c['p']*.97,c['T'],Vs),(1.3e5,420,Ve)]): y[2*i]=V/vo(p,T); y[2*i+1]=y[2*i]*uo(p,T)/1e6
        con[15]=uo(c['p'],c['T'])+c['p']*vo(c['p'],c['T'])
    at=np.r_[1e-9*np.ones(12),np.full(4,1.),np.full(4,1.),1e-7,1e-7,1.,np.full(4,1.)]; at[1:12:2]=1e-9
    for rev in range(maxrev):
        y[12:]=0; ystart=y.copy(); f=lambda t,yy:rhs(t,yy,con,valve,wall,Ap,*args,out)
        grid=[];Yg=[]
        last=rev==maxrev-1 or (len(hist)>0 and hist[-1]<2e-5)
        for a,b in zip(br[:-1],br[1:]):
            te=np.arange(np.ceil(a/(2*np.pi)*1440-1e-9),np.floor(b/(2*np.pi)*1440+1e-9)+1)*2*np.pi/1440; te=te[(te>=a)&(te<b-1e-12)]
            s=solve_ivp(f,(a,b),y,method='LSODA',rtol=tol,atol=at,t_eval=np.r_[te,b],first_step=min(1e-5,(b-a)/4)); nf+=s.nfev
            if s.status!=0: raise RuntimeError(s.message)
            y=s.y[:,-1].copy(); grid+=list(te); Yg.append(s.y[:,:-1])
        Yg=np.concatenate(Yg,1); grid=np.array(grid); rec=np.zeros((len(grid),18))
        for j in range(len(grid)): rhs(grid[j],Yg[:,j],con,valve,wall,Ap,*args,out); rec[j]=out
        ch=float(max(np.max(abs(y[:12]-ystart[:12])/abs(ystart[:12])),np.max(abs(y[16:20]))/max(y[22],1))); hist.append(ch)
        if verbose: print(rev,ch,y[12:16].sum()*om/2/np.pi/745.7,Tm)
        if last: break
        # wall: shift the mean until the turn takes no net heat; swing from the flux of this turn
        dT=y[16:20]/y[23:27]*1.0; Tm=Tm+dT*(1.0 if rev>1 else .8)
        for i in range(4):
            q=np.interp(tw,grid,rec[:,i],period=2*np.pi)
            if wallmode=='lumped': sw=np.cumsum(q-q.mean()); area=2*Ap[i]+np.pi*P['bore']*IN*P['stroke']*IN/2+.25; sw=sw*(2*np.pi/NW/om)*area/9000.; sw-=sw.mean()
            else: sw=wall_wave(q,om)
            w=Tm[i]+sw; wall[i]=np.c_[w,CubicSpline(np.r_[tw,2*np.pi],np.r_[w,w[0]],bc_type='periodic')(tw,1)]
    t=2*np.pi/om; L=P['stroke']*IN; W=y[12:16]; r=dict(ihp=W.sum()/t/745.7,steam=y[20]/t/LB*3600,steam_out=y[21]/t/LB*3600,mean=list(W/(Ap*L)/PSI),pe=(rec[:,9].mean()-ATM)/PSI,ps=rec[:,8].mean()/PSI,Tex=float((rec[:,10]*rec[:,12]).sum()/rec[:,12].sum()),Tw=list(Tm),Qw=y[22],revs=rev+1,nfev=nf,resid=ch,
      energy=float(1-(W.sum()+(rec[:,11]*rec[:,12]).mean()*t)/(y[20]*con[15])))
    th=grid; r['ends']=[]
    for i in range(4):
        a=(th-(i//2)*np.pi/2)%(2*np.pi); o=np.argsort(a); r['ends'].append(np.c_[a[o],rec[o,4+i],(1 if i%2==0 else -1)*np.array([per(valve,x) for x in a[o]])/IN,rec[o,14+i]].tolist())
    return r
def points(ends,g,P):
    """per end: exhaust closes, admission opens, and the peak between that and ten degrees past dead centre (psig); mean pressure on the return stroke while the exhaust is open"""
    R=[]
    for i,e in enumerate(ends):
        e=np.array([q[:3] for q in e]); a0=0 if i%2==0 else np.pi; a=(e[:,0]-a0)%(2*np.pi); o=np.argsort(a); a=a[o]; p=(e[o,1]-ATM)/PSI; x=e[o,2]
        ret=a>np.pi; k=np.where(ret&(x>g['exh']))[0][0]; m=np.where(ret&(x>g['lap']))[0]; m=m[0] if len(m) else len(a)-1
        cut=np.where((a>.1)&(x<g['lap']))[0][0]; rel=np.where((a>.1)&(x<g['exh']))[0][0]; near=np.r_[p[m:],p[a<np.radians(10)]]
        R.append([p[cut],p[rel],p[(a>np.pi)&(a<a[k])].mean(),p[k],p[m],near.max()])
    return dict(zip(('p_cut','p_rel','p_back','p_comp_start','p_comp_end','p_peak'),np.mean(R,0).tolist()))
def cases():
    psi=lambda g,b=14.4:(g+b)*PSI; dr=lambda inches:ATM-249.*inches
    L=[dict(name='K4s_47_60',cls='K4S',mph=47.3,cut=60.3,p=psi(201.3),sh=215.2,K=None,pOut=dr(18.8)),
       dict(name='K4s_38_46',cls='K4S',over={'nozzle':38.45},mph=37.8,cut=46.4,p=psi(202.2),sh=157.2,K=None,pOut=dr(5.7)),
       dict(name='K4s_70_25',cls='K4S',mph=70,cut=25,p=psi(205),sh=200.,K=None,pOut=dr(8.))]
    import csv
    rows={r['test']:r for r in csv.DictReader(l for l in open(HERE+'/../validation/data/E6s_bulletin27_runs.csv') if l[0]!='#')}
    for t in ('3854','3852','3847','3853','3851','3846','3834','3838'):
        r=rows[t]; L.append(dict(name=f"E6s_{t}",cls='E6S',rpm=float(r['rpm']),mph=float(r['mph']),cut=float(r['cutoff_pct']),p=psi(float(r['branch_pipe_psig'])),sh=float(r['superheat_F']),K=900,pOut=ATM,test=dict(ihp=float(r['ihp']),steam=float(r['steam_to_engines_lb_h']),pe=float(r['exhaust_passage_psig']))))
    for c in L: c['T']=tsat(c['p'])+c['sh']*F
    return L
def build(kind):
    ST=steam_table(kind); ST.update(kind=kind,x0=X[0],hx=X[1]-X[0],y0=Y[0],hy=Y[1]-Y[0]); return ST
if __name__=='__main__':
    ar=[a for a in sys.argv[1:] if not a.startswith('--')]; opt=lambda k,d:sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
    kind,wm,tol=opt('--steam','iapws'),opt('--wall','halfspace'),float(opt('--tol','1e-7')); names=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('--') else 'all'
    L=[c for c in cases() if names=='all' or any(c['name'].startswith(n) for n in names.split(','))]
    if '--revs' in sys.argv: [c.update(revs=int(opt('--revs','20'))) for c in L]
    if '--knoz' in sys.argv: [c.update(knoz=float(opt('--knoz','1.3'))) for c in L]  # nozzle too quick for drops to form: dry exponent
    if '--N' in sys.argv: [c.update(N=int(opt('--N','1440'))) for c in L]
    D=json.loads(subprocess.run(['node',HERE+'/cycle2.mjs'],input=json.dumps(L),capture_output=True,text=True,check=True).stdout)
    t0=time.time(); ST=build(kind); fn=os.environ.get('CYCLE2_OUT') or HERE+'/out/cycle2'+('' if (kind,wm)==('iapws','halfspace') else f'_{kind}_{wm}')+'.json'; res=json.load(open(fn)) if os.path.exists(fn) else {}
    for c in D:
        t1=time.time(); r=run(c,ST,wm,tol,verbose='-v' in sys.argv); a=points(r['ends'],c['gear'],c['P']); b=points(c['js']['ends'],c['gear'],c['P']); js=c['js']
        row=dict(rpm=round(c['rpm'],2),cut=c['cut'],p_psig=c['p']/PSI-14.4,T_K=c['T'],K=c['K'],second=dict(ihp=r['ihp'],steam=r['steam'],pe=r['pe'],ps=r['ps'],Tex=r['Tex'],Tw=r['Tw'],Qw=r['Qw'],mean=r['mean'],**a),engine=dict(ihp=js['ihp'],steam=js['steam'],pe=js['pe'],ps=js['ps'],Tex=js['Tex'],Tw=js['Tw'],Qw=js['Qw'],mean=js['mean'],**b),
          revs=r['revs'],nfev=r['nfev'],resid=r['resid'],energy_balance=r['energy'],measured=c.get('test'))
        res[c['name']]=row; pc=lambda k:100*(row['engine'][k]/row['second'][k]-1)
        print(f"{c['name']:10s} rpm {c['rpm']:.0f} cut {c['cut']:.1f} | ihp {js['ihp']:.0f} v {r['ihp']:.0f} ({pc('ihp'):+.1f}%) | steam {js['steam']:.0f} v {r['steam']:.0f} ({pc('steam'):+.1f}%) | exh {js['pe']:.2f} v {r['pe']:.2f} psig | cyl back {b['p_back']:.1f} v {a['p_back']:.1f} | comp end {b['p_comp_end']:.0f} v {a['p_comp_end']:.0f} | peak {b['p_peak']:.0f} v {a['p_peak']:.0f} | cut {b['p_cut']:.0f} v {a['p_cut']:.0f} rel {b['p_rel']:.0f} v {a['p_rel']:.0f} | Tex {js['Tex']:.0f} v {r['Tex']:.0f} | revs {r['revs']} nf {r['nfev']} E {r['energy']:.1e} {time.time()-t1:.1f}s",flush=True)
        json.dump(res,open(fn,'w'),indent=1)
