#!/usr/bin/env python3
"""Second code for the crown sheet: CalculiX, one quarter of one stay bay, 3/8 in plate, large deflection, plastic, 205 psi on top.
Plate held under a 1.5 in dia ring at the stay. Material: NIST TN 1907 eq 2.13 with the NBS firebox plate's cold yield. Finds the deflection mid-bay against temperature."""
from common import *
import subprocess, boiler as b
WD=os.path.join(OUT,'fe'); os.makedirs(WD,exist_ok=True)
def curve(T):
    S0=b.SY*.006894757; K=(1006-.759*S0)*np.exp(-(T/540)**7.82); e=np.array([0,.002,.005,.01,.02,.05,.1,.2,.4]); s=b.Ry(T)*S0+K*e**.503; return e,np.maximum.accumulate(s/.006894757)+np.arange(len(e))*1.
def E_(T): t=T-20; return E_STEEL*np.exp(-.5*(t/639)**3.768-.5*(t/1650)**1.)
def run(T,n=6,nz=2,p=P,name='crown'):
    a,c,t=b.PITCH[0]/2,b.PITCH[1]/2,b.B['crown_sheet']; nx,ny,nzz=2*n+1,2*n+1,2*nz+1; idn=lambda i,j,k:1+i+nx*(j+ny*k); X={}
    el=[]
    for k in range(nz):
        for j in range(n):
            for i in range(n):
                I,J,K=2*i,2*j,2*k; q=lambda d:idn(I+d[0],J+d[1],K+d[2])
                el.append([q(d) for d in((0,0,0),(2,0,0),(2,2,0),(0,2,0),(0,0,2),(2,0,2),(2,2,2),(0,2,2),(1,0,0),(2,1,0),(1,2,0),(0,1,0),(1,0,2),(2,1,2),(1,2,2),(0,1,2),(0,0,1),(2,0,1),(2,2,1),(0,2,1))])
    use=sorted({m for e in el for m in e}); inv={}
    for k in range(nzz):
        for j in range(ny):
            for i in range(nx): inv[idn(i,j,k)]=(i,j,k,a*i/(nx-1),c*j/(ny-1),t*k/(nzz-1))
    f=os.path.join(WD,name); hold=[m for m in use if inv[m][2]==nzz-1 and np.hypot(inv[m][3],inv[m][4])<=.76]; e,s=curve(T); mid=idn(nx-1,ny-1,0)
    st=lambda nm,l:f'*NSET,NSET={nm}\n'+'\n'.join(','.join(map(str,l[i:i+10]))+',' for i in range(0,len(l),10))+'\n'
    with open(f+'.inp','w') as F:
        F.write('*NODE,NSET=NALL\n'+'\n'.join('%d,%.6f,%.6f,%.6f'%((m,)+inv[m][3:]) for m in use)+'\n*ELEMENT,TYPE=C3D20R,ELSET=E\n')
        for i,q in enumerate(el): F.write(f'{i+1},'+','.join(map(str,q[:15]))+',\n'+','.join(map(str,q[15:]))+'\n')
        F.write(st('SX',[m for m in use if inv[m][0] in(0,nx-1)])+st('SY',[m for m in use if inv[m][1] in(0,ny-1)])+st('H',hold)+f'*NSET,NSET=MID\n{mid}\n')
        F.write(f'*MATERIAL,NAME=S\n*ELASTIC\n{E_(T):.4g},.3\n*PLASTIC\n'+'\n'.join(f'{y:.5g},{x:g}' for x,y in zip(e,s))+f'\n*SOLID SECTION,ELSET=E,MATERIAL=S\n*BOUNDARY\nSX,1,1\nSY,2,2\nH,3,3\n*STEP,NLGEOM,INC=400\n*STATIC\n.05,1.,1e-5,.1\n*DLOAD\n'+'\n'.join(f'{i+1},P2,{p}' for i in range(len(el)-n*n,len(el)))+'\n*NODE PRINT,NSET=MID,FREQUENCY=1\nU\n*NODE FILE,FREQUENCY=999\nU\n*END STEP\n')
    o=subprocess.run(['ccx',f],capture_output=True,text=True,cwd=WD,env={**os.environ,'OMP_NUM_THREADS':'2'}); h=[]; tm=None
    for l in open(f+'.dat'):
        if 'time' in l: tm=float(l.split()[-1])
        q=l.split()
        if len(q)==4 and q[0]==str(mid): h.append((tm*p,-float(q[3])))
    return np.array(h),bool(len(h) and h[-1][0]>=.999*p)
if __name__=='__main__':
    r=[]; add=lambda i,v,u,inp='',note='',pub=None: r.append(dict(id=i,value=v,unit=u,tag='computed',inputs=inp,note=note,published=pub)); d={}
    for T in(200,680,720,740,760):
        h,ok=run(T); d[T]=[h[-1].tolist() if len(h) else None,ok]; print(T,h[-1] if len(h) else None,ok)
        if ok: add(f'crown_fe.sag_{T}C',h[-1][1],'in',inp='205 psi, 4.5 x 4.35 in bay',note='sheet still on its stays')
    h,ok=run(680,10,3); add('crown_fe.sag_680C_fine',h[-1][1],'in',note='finer mesh'+('' if ok else ', NOT converged to full load')); 
    # temperature at which the bay sags 1/8 in, against the hand folding temperature
    Ts=[T for T in d if d[T][1]]; w=[d[T][0][1] for T in Ts]; k=.0625
    add('crown_fe.temp_sag_sixteenth',np.interp(k,w,Ts),'C',note=f'mid-bay sag 1/16 in, where the bay has folded; hand folding temperature {b.crit(P)["fold"]:.0f} C')
    save('crown_fe',r,d)
