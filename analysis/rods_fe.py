#!/usr/bin/env python3
"""Rods in 3D: NGSolve (own mesher, p=2) and CalculiX (gmsh tets, C3D10), same solid, different meshes and different pin models.
Eyes are plain blocks: the open stub, wedge and brasses are NOT modelled, so only shank stress is reported. Then the side rod eye in plane stress with its brass bushing.
usage: rods_fe.py          about a minute
       rods_fe.py fine     mesh study, several minutes, writes rods_fe_convergence.json"""
from common import *
import rods, sys, subprocess, re, gmsh
from ngsolve import *
import ngsolve as ng
SetNumThreads(2)
WD=os.path.join(OUT,'fe'); os.makedirs(WD,exist_ok=True)
SPEC=dict(main=dict(L=L,d0=7.75,d1=8.25,b=3.625,hw=5.5,tw=.4375,rf=.5,x0=10.6,x1=116.,e0=(-6.5,4.4,5.,2.75),e1=(136.5,7.2,5.5,4.),load=114000.,tri=1),
          side=dict(L=LS,d0=7.,d1=7.,b=3.5,hw=5.5,tw=.375,rf=.5,x0=6.5,x1=77.,e0=(-6.5,5.6,4.,4.),e1=(88.5,5.6,4.,4.),load=79800.,tri=0))
def solid(k):
    s=SPEC[k]; o=gmsh.model.occ; gmsh.model.add(k); h=s['hw']/2; b,t=s['b']/2,s['tw']/2; r=.655*s['rf']; LL=s['L']
    # inner profile: web, fillets and 0.3 in of each flange, constant along the rod
    f0=.3; pts=[(-b,-h-f0),(b,-h-f0),(b,-h),(t+r,-h),(t,-h+r),(t,h-r),(t+r,h),(b,h),(b,h+f0),(-b,h+f0),(-b,h),(-t-r,h),(-t,h-r),(-t,-h+r),(-t-r,-h),(-b,-h)]
    P_=[o.addPoint(s['x0'],y,z) for y,z in pts]  # each 1/2 in fillet becomes a chamfer of equal area: same section, far fewer elements
    ln=[]
    for i in range(16):
        a,b_=P_[i],P_[(i+1)%16]; ln.append(o.addLine(a,b_))
    v=[o.extrude([(2,o.addPlaneSurface([o.addCurveLoop(ln)]))],s['x1']-s['x0'],0,0)[1]]
    for sg in(1,-1):  # tapered outer part of each flange
        q=[o.addPoint(x,-s['b']/2,sg*z) for x,z in((s['x0'],h+f0-.001),(s['x1'],h+f0-.001),(s['x1'],s['d1']/2),(s['x0'],s['d0']/2))]
        v.append(o.extrude([(2,o.addPlaneSurface([o.addCurveLoop([o.addLine(q[i],q[(i+1)%4]) for i in range(4)])]))],0,s['b'],0)[1])
    for (xe,hh,w,rb),x0,xj in((s['e0'],0.,s['x0']+.01),(s['e1'],LL,s['x1']-.01)):
        lo,hi=sorted((xe,xj)); bx=(3,o.addBox(lo,-w/2,-hh,hi-lo,w,2*hh)); cy=(3,o.addCylinder(x0,-9,0,0,18,0,rb)); v+=o.cut([bx],[cy])[0]
    o.fuse(v[:1],v[1:]); o.synchronize(); return s
def step(k):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); solid(k); f=f'{WD}/{k}.step'; gmsh.write(f); vol=sum(gmsh.model.occ.getMass(*e) for e in gmsh.model.getEntities(3)); gmsh.finalize(); return f,vol
def ngs(k,h,step_f):
    from netgen.occ import OCCGeometry
    s=SPEC[k]; LL=s['L']; geo=OCCGeometry(step_f); m=ng.Mesh(geo.GenerateMesh(maxh=h,grading=.4)); m.Curve(2)
    V=VectorH1(m,order=2); u,v=V.TnT(); mu=E_STEEL/2/(1+NU); lam=E_STEEL*NU/(1+NU)/(1-2*NU); ep=lambda w:Sym(Grad(w)); sg=lambda w:2*mu*ep(w)+lam*Trace(ep(w))*Id(3)
    n=specialcf.normal(3); bnd=[]
    r0,r1=s['e0'][3],s['e1'][3]; I0=IfPos((r0+.05)**2-(x*x+z*z),1,0); I1=IfPos((r1+.05)**2-((x-LL)**2+z*z),1,0); kp=3e7
    a=BilinearForm(V,symmetric=True); a+=InnerProduct(sg(u),ep(v))*dx+kp*(I0+I1)*(u*n)*(v*n)*ds+1e3*u[1]*v[1]*dx; a.Assemble()  # radial springs: pins that turn freely
    inv=a.mat.Inverse(V.FreeDofs(),inverse='sparsecholesky'); g1,g2=GridFunction(V),GridFunction(V)
    f=LinearForm(-kp*1e-2*I0*n[0]*(v*n)*ds).Assemble(); g1.vec.data=inv*f.vec
    R_=-Integrate(kp*I0*((g1*n)+1e-2*n[0])*n[0]*ds,m); g1.vec.data=(s['load']/abs(R_))*g1.vec
    # stubs straddle their pins and balance about them, so only the shank whips
    w=om(70); q=RHO/g*w*w*R*(x/LL if s['tri'] else 1)*IfPos(x-s['x0'],1,0)*IfPos(s['x1']-x,1,0); f=LinearForm(q*v[2]*dx).Assemble(); g2.vec.data=inv*f.vec
    def sx(gf,px,zz): return sg(gf)[0,0](m(px,.0,zz))
    xs=np.linspace(s['x0']+7,s['x1']-7,41); zt=lambda p:s['d0']/2+(s['d1']-s['d0'])/2*(p-s['x0'])/(s['x1']-s['x0'])-.01
    A=np.array([[sx(g1,p,0.),max(abs(sx(g2,p,zt(p))),abs(sx(g2,p,-zt(p))))] for p in xs]); return xs,A,V.ndof
def ccx(k,h):
    s=SPEC[k]; LL=s['L']; gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); solid(k); O=gmsh.option.setNumber
    O('Mesh.MeshSizeMax',h); O('Mesh.Algorithm3D',10); O('General.NumThreads',2); gmsh.model.mesh.generate(3); gmsh.model.mesh.setOrder(2)
    nt,xyz,_=gmsh.model.mesh.getNodes(); X=dict(zip(nt,xyz.reshape(-1,3))); et,el,en=gmsh.model.mesh.getElements(3); T=en[0].reshape(-1,10)[:,[0,1,2,3,4,5,6,7,9,8]]; eid=el[0]; gmsh.finalize()
    used=np.unique(T); f=f'{WD}/{k}'; w=om(70)
    bore=lambda x0,r:[int(i) for i in used if abs(np.hypot(X[i][0]-x0,X[i][2])-r)<2e-3]
    N0,N1=bore(0,s['e0'][3]),bore(LL,s['e1'][3]); nx=int(used.max())+1
    ls=lambda a:'\n'.join(', '.join(map(str,a[i:i+10]))+',' for i in range(0,len(a),10))
    with open(f+'.inp','w') as F:
        F.write('*NODE,NSET=NALL\n'+'\n'.join('%d,%.8g,%.8g,%.8g'%((int(i),)+tuple(X[i])) for i in used)+'\n%d,0,0,0\n%d,0,0,0\n%d,%g,0,0\n%d,%g,0,0\n'%(nx,nx+1,nx+2,LL,nx+3,LL))
        F.write('*ELEMENT,TYPE=C3D10,ELSET=E\n'+'\n'.join('%d,'%e+','.join(map(str,t)) for e,t in zip(eid,T))+f'\n*NSET,NSET=B0\n{ls(N0)}\n*NSET,NSET=B1\n{ls(N1)}\n')
        F.write(f'*RIGID BODY,NSET=B0,REF NODE={nx},ROT NODE={nx+1}\n*RIGID BODY,NSET=B1,REF NODE={nx+2},ROT NODE={nx+3}\n*MATERIAL,NAME=S\n*ELASTIC\n{E_STEEL},{NU}\n*DENSITY\n{RHO/g}\n*SOLID SECTION,ELSET=E,MATERIAL=S\n')
        F.write(f'*BOUNDARY\n{nx},2,3\n{nx+2},1,3\n{nx+1},1,1\n{nx+1},3,3\n{nx+3},1,1\n{nx+3},3,3\n*STEP\n*STATIC\n*CLOAD\n{nx},1,{-s["load"]}\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n*STEP\n*STATIC\n*CLOAD,OP=NEW\n*DLOAD\n')
        for e,t in zip(eid,T):
          if s['x0']<np.mean([X[i][0] for i in t[:4]])<s['x1']: F.write('%d,GRAV,%.6g,0,0,1\n'%(e,w*w*R*(np.mean([X[i][0] for i in t[:4]])/LL if s['tri'] else 1)))
        F.write('*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n')
    p=subprocess.run(['ccx',f],capture_output=True,text=True,env={**os.environ,'OMP_NUM_THREADS':'2'},cwd=WD)
    S=[]; on=False
    for l in open(f+'.frd'):
        if l.startswith(' -4  STRESS'): S.append({}); on=True
        elif on and l.startswith(' -1'): S[-1][int(l[3:13])]=float(l[13:25])
        elif l.startswith(' -3'): on=False
    ids=np.array(sorted(S[0])); C=np.array([X[i] for i in ids]); s1=np.array([S[0][i] for i in ids]); s2=np.array([S[1][i] for i in ids]); xs=np.linspace(s['x0']+7,s['x1']-7,41); A=[]
    zt=lambda p:s['d0']/2+(s['d1']-s['d0'])/2*(p-s['x0'])/(s['x1']-s['x0'])
    for q in xs:
        top=(abs(C[:,0]-q)<2.6)&(abs(abs(C[:,2])-zt(C[:,0]))<.01); web=(abs(C[:,0]-q)<2.6)&(abs(C[:,2])<1.5)
        fit=lambda m,v:np.polyval(np.polyfit(C[m,0]-q,v[m],1),0); A.append([fit(web,s1),fit(top,abs(s2))])
    for e in('.inp','.frd','.dat','.sta','.cvg','.12d'):
        if os.path.exists(f+e): os.remove(f+e)
    return xs,np.array(A),3*len(used)
def eye(h,order=3,gap=False):
    """side rod end eye, plane stress 4 in thick: 11 od, 8 bore, brass bush 1 in thick pressed in, 6 in pin pulling away from the shank.
    gap=True: bush loose, load reaches the steel over the outer half of the bore only as a cosine pressure."""
    from netgen.occ import WorkPlane, OCCGeometry, Glue, Circle, Rectangle, MoveTo
    ro,rb,rp=5.5,4.,3.; st=(Circle((0,0),ro).Face()+MoveTo(3.,-3.5).Rectangle(17.,7.).Face())-Circle((0,0),rb).Face(); st.faces.name='steel'
    br=Circle((0,0),rb).Face()-Circle((0,0),rp).Face(); br.faces.name='brass'; shp=st if gap else Glue([st,br])
    m=ng.Mesh(OCCGeometry(shp,dim=2).GenerateMesh(maxh=h)); m.Curve(3); V=VectorH1(m,order=order); u,v=V.TnT(); t=4.
    Ey=m.MaterialCF({'steel':E_STEEL,'brass':14e6}); nu=.3; ep=lambda w:Sym(Grad(w)); sg=lambda w:Ey/(1-nu**2)*((1-nu)*ep(w)+nu*Trace(ep(w))*Id(2)); n=specialcf.normal(2)
    r=sqrt(x*x+y*y); far=IfPos(x-19.99,1,0); r0=rb if gap else rp; I=IfPos(r0+.02-r,1,0)*IfPos(-x,1,0)
    a=BilinearForm(V,symmetric=True); a+=t*InnerProduct(sg(u),ep(v))*dx+1e9*far*u*v*ds; a.Assemble()
    q=1.; f=LinearForm(I*(-x/r)*(-1)*(n*v)*(-1)*ds).Assemble(); gf=GridFunction(V); gf.vec.data=a.mat.Inverse(V.FreeDofs())*f.vec
    F=abs(Integrate(I*(-x/r)*n[0]*ds,m)); k=80000/F
    hoop=lambda rr,ph:k*(lambda s,c,s_:s[0]*s_*s_+s[3]*c*c-2*s[1]*s_*c)(sg(gf)(m(rr*np.cos(ph),rr*np.sin(ph))),np.cos(ph),np.sin(ph))
    ph=np.radians(np.linspace(60,180,49)); inn=[hoop(rb+.01,p) for p in ph]; out=[hoop(ro-.01,p) for p in ph]
    return max(inn),float(np.degrees(ph[int(np.argmax(inn))])),max(out),hoop(ro-.01,np.pi/2),V.ndof
if __name__=='__main__':
    FINE='fine' in sys.argv; res=[]; data={}; add=lambda i,v,u,note='',pub=None,inp='': res.append(dict(id=i,value=v,unit=u,tag='computed',inputs=inp,note=note,published=pub))
    for k in('main','side'):
        f,vol=step(k); s=SPEC[k]; A0=(rods.main_sec if k=='main' else lambda x:rods.SIDE)
        for h in((2.4,) if not FINE else (2.4,1.5,1.)): xs,N,nd=ngs(k,h,f); print(k,'ngsolve h',h,nd,'axial',N[2,0],'whip',N[:,1].max()); data[f'{k}_ngs_{h}']=[nd,N[2,0],N[:,1].max()]
        for h in((2.2,) if not FINE else (2.2,1.6,1.2)): xc,C,nc=ccx(k,h); print(k,'ccx h',h,nc,'axial',C[2,0],'whip',C[:,1].max()); data[f'{k}_ccx_{h}']=[nc,C[2,0],C[:,1].max()]
        hand_ax=s['load']/A0(xs[2])[0]; hw=rods.whip_main(70)[2].max() if k=='main' else rods.side_whip(70,LS)
        add(f'{k}_rod.fe_axial_ngsolve',N[2,0],'psi',f'hand at the same section {hand_ax:.0f}'); add(f'{k}_rod.fe_axial_ccx',C[2,0],'psi')
        add(f'{k}_rod.fe_whip70_ngsolve',N[:,1].max(),'psi',f'hand {hw:.0f}; peak at {xs[N[:,1].argmax()]:.0f} in'); add(f'{k}_rod.fe_whip70_ccx',C[:,1].max(),'psi',f'hand {hw:.0f}')
        add(f'{k}_rod.fe_weight_solid',vol*RHO,'lb','plain block eyes, so not comparable with the published total')
    for gap,nm in((False,'bushed'),(True,'loose')):
        for h in((.6,) if not FINE else (.6,.3)): e=eye(h,3,gap); print('eye',nm,h,e); data[f'eye_{nm}_{h}']=e
        add(f'side_rod.eye_{nm}_inner_hoop',e[0],'psi',f'bore, at {e[1]:.0f} deg from the shank. '+('Published figure: May 1915 letter, bush tight' if nm=='bushed' else 'PRR print says 31,700 by curved-bar formula'),{'bushed':8500,'loose':31700}[nm],'80,000 lb')
        add(f'side_rod.eye_{nm}_outer_hoop_side',e[3],'psi','outside, square to the pull. The May 1915 letter gives +5,000 for a tight bush, from a bursting formula; the eye really bends and this fibre is squeezed',None,'80,000 lb'); add(f'side_rod.eye_{nm}_outer_max',e[2],'psi','outside, over the crown of the eye'+(': the letter says nearly 10,500 for a loose bush, and this says it is wrong' if nm=='loose' else ''),{'bushed':None,'loose':10500}[nm],'80,000 lb')
    if FINE: json.dump(data,open(os.path.join(HERE,'rods_fe_convergence.json'),'w'),indent=1,default=float)   # unknowns, axial psi, whip psi at 70 mph by mesh size
    else: save('rods_fe',res,data)
