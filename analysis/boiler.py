#!/usr/bin/env python3
"""Boiler: shell, seam, stays, then the crown sheet when the water leaves it.
Steel: NBS Technologic Paper 219 (1922), half-inch railway firebox plate 45-55,000 lb grade, tested 21 to 453 C.
Above that: NIST TN 1907 retained strength; NIST NCSTAR 1-3D eq 6-10..6-13 (Fields and Fields) creep, fitted 350-650 C.
Outside check: Goss, Coatesville low-water test, 20 June 1912, radial stay boiler."""
from common import *
B=M['boiler_K4s']; KSI=6.894757
NBS_T=np.array([21,92,156,243,295,407,453.]); NBS_UTS=np.array([56700,53300,62350,67400,66900,50000,0.]); NBS_PL=np.array([28850,27250,25500,18600,16400,14200,13500.])
PITCH=(4.5,4.35); STAY_ROOT=1.0-1.732/12                                         # pitch measured from the July 1914 prints, +/-0.1 in; stay 1 in, 12 thread: assumed
def Ry(T): t=np.maximum(np.asarray(T,float)-20,0); return .09+(1-.09)*np.exp(-.5*(t/588)**7.514-.5*(t/676))
def Ru(T): t=np.maximum(np.asarray(T,float)-20,0); return .110+(1-.110)*np.exp(-.5*(t/560)**4.906-.5*(t/592)**4.906)
SY,SU=28850.,56700.                                                              # NBS hot-rolled firebox plate at 21 C; proportional limit stands for yield, low side
def creep_strain(T,s_ksi,tmin):
    B_=-1.1+.0035*T; C_=2.1+.0064*T; A_=10**(-(6.1+.00573*T)) if T<500 else 10**(-(13.25-.00851*T)); return A_*tmin**B_*s_ksi**C_/100
def cp(T): # J/kgK, structural steel, EN 1993-1-2 form with the 735 C peak
    T=float(T); return 425+.773*T-1.69e-3*T*T+2.22e-6*T**3 if T<600 else (666+13002/(738-T) if T<735 else (545+17820/(T-731) if T<900 else 650))
SB=5.670e-8
def heat(qfire,Tg,mode='dry',h_steam=60.,Tsat=197.,n=9,tmax=1200.,dt=.05,emis=.8):
    """crown sheet through its thickness. fire side: grey furnace, eps_eff set so that a wet sheet takes qfire (W/m2); steam side: h_steam plus radiation to steam and wrapper."""
    t=B['crown_sheet']*.0254; dx=t/(n-1); k0=42.; Tw=240.; F=qfire/(SB*((Tg+273)**4-(Tw+273)**4)); T=np.full(n,Tsat+15.)+np.linspace(0,qfire*t/k0,n)[::-1]; out=[(0.,T[0],T.mean())]; tt=0.
    while tt<tmax:
        q1=F*SB*((Tg+273)**4-(T[0]+273)**4); q2=h_steam*(T[-1]-Tsat)+.5*SB*((T[-1]+273)**4-(Tsat+273)**4); c=np.array([cp(x) for x in T]); k=np.maximum(54-3.33e-2*T,27.3) ; km=(k[1:]+k[:-1])/2
        f=km*(T[:-1]-T[1:])/dx; r=np.zeros(n); r[0]=(q1-f[0])/(dx/2); r[-1]=(f[-1]-q2)/(dx/2); r[1:-1]=(f[:-1]-f[1:])/dx
        T=T+dt*r/(7850*c); tt+=dt
        if len(out)*1.<tt: out.append((tt,T[0],T.mean()))
    return np.array(out),F
def furnace(coal_lbh,frac_fb=None):
    """mean firebox heat flux and flame temperature. Heat absorbed by the box: about 0.45 of the boiler's duty is assumed at low rates, falling to 0.33 at 170 lb/ft2 (assumed; Coatesville Series A gives 40 to 54 %)."""
    A=M['boiler']['hs_firebox_ft2']*.0929; g_=coal_lbh/M['boiler']['grate_ft2']; share=np.interp(g_,[20,170],[.50,.35]) if frac_fb is None else frac_fb
    evap=np.interp(coal_lbh,[0,5146,11813],[0,51842,87414]); return evap*.4536/3600*2.257e6*share/A      # equivalent evaporation, published K4s runs
def plate_need(p,s0):
    """pressure at which a continuous 3/8 plate on a square grid of stays folds: p = 16 Mp / (net span)^2, Mp = s0 t^2/4, head 1.5 in (assumed)."""
    t=B['crown_sheet']; ln=np.sqrt(PITCH[0]*PITCH[1])-.75; return 4*s0*t*t/ln**2
def solve_T(f,lo=200.,hi=950.):
    for _ in range(60):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    return lo
def crit(p):
    """three temperatures: plate folds between stays (yield), bag opens (tensile), sheet pulls off the threads."""
    t=B['crown_sheet']; load=p*(PITCH[0]*PITCH[1]-np.pi/4); shear=np.pi*1.*t*.5
    return dict(fold=solve_T(lambda T:plate_need(p,SY*Ry(T))-p),bag=solve_T(lambda T:plate_need(p,SU*Ru(T))-p),strip=solve_T(lambda T:.577*SU*Ru(T)*shear-load))
if __name__=='__main__':
    r=[]; add=lambda i,v,u,t='computed',inp='',note='',pub=None: r.append(dict(id=i,value=v,unit=u,tag=t,inputs=inp,note=note,published=pub)); data={}
    for nm,od,t in(('dome',M['boiler']['dome_course_od'],B['plate_dome']),('second',85.0,B['plate_barrel']),('front',max(M['boiler']['front_course_od']),B['plate_barrel'])):
        ri=od/2-t; ro=od/2; add(f'boiler.hoop_{nm}_course',P*ri/t,'psi',inp=f'{od:g} od, {t:g} plate',note=f'thick wall exact {P*(ro*ro+ri*ri)/(ro*ro-ri*ri):.0f} at the bore'+('; mid-taper diameter' if nm=='second' else '; at its large end, where the stress is highest; 8,378 at the small one' if nm=='front' else ''))
    hs=P*(89/2-1)/1.0; h2=P*(85/2-.9375)/.9375; hm=max(hs,h2)
    add('boiler.seam_efficiency_needed_fs4',100*hm*4/55000,'%',inp='55,000 psi plate, factor 4 (the 1914 federal inspection practice)',note='longitudinal seam is not dimensioned in any print we have'); add('boiler.safety_factor_solid_plate',55000/hm,'factor'); add('boiler.safety_factor_seam_85',.85*55000/hm,'factor',t='computed',inp='butt seam, double welt, 85 %: assumed'); add('boiler.burst_pressure_seam_85',P*.85*55000/hm,'psi')
    add('boiler.longitudinal_stress',P*(89/2-1)/2/1.0,'psi',inp='ends pull on the shell alone'); s1=hm
    As=np.pi/4*STAY_ROOT**2
    for nm,a in(('side',3.9*4.),('crown',PITCH[0]*PITCH[1])): add(f'stay.load_{nm}',P*(a-np.pi/4),'lb',inp=f'{a:.1f} in2 a stay, pitch measured from print'); add(f'stay.stress_{nm}',P*(a-np.pi/4)/As,'psi',inp='1 in stay, 12 thread, root .856, no tell-tale hole: assumed',note='Common 1914 limit 7,500 psi for screwed stays')
    add('crown.total_load',P*M['boiler']['firebox_len']*M['boiler']['firebox_w']/2000,'tons',note='what the stays hold up, in short tons'); add('crown.plate_rule_pressure',112*6**2/PITCH[0]/PITCH[1],'psi',inp='P = 112 t^2 / p^2, t in sixteenths (ASME 1914 rule for plates to 7/16 in)',note='allowed pressure cold and wet; must be 205 or more')
    add('crown.fold_pressure_cold',plate_need(P,SY),'psi',note='hand, plastic hinge between stays, at 21 C'); c=crit(P)
    for k,n in(('fold','plate starts to fold between stays'),('strip','threads strip and the sheet leaves the stays')): add(f'crown.temp_{k}',c[k],'C',note=f'{n}; {c[k]*1.8+32:.0f} F')
    # heating
    qf=furnace(11813); add('crown.heat_flux_full_fire',qf/1000,'kW/m2',inp='11,813 lb/h dry coal (Apr 1915 run), 35 % of the duty in the box: assumed')
    runs={}
    for nm,q,hs_ in(('full',qf,60.),('full_hot_spot',1.4*qf,60.),('full_cool_steam',qf,120.),('half',furnace(5146),60.)):
        o,F=heat(q,1400.,h_steam=hs_); runs[nm]=o[::5].tolist(); tt=lambda T:float(np.interp(T,o[:,2],o[:,0])) if o[:,2].max()>T else float('nan'); data[nm+'_eps']=F
        if nm=='full':
            add('crown.wet_metal_fire_side',o[0,1],'C',note='sheet clean and covered'); add('crown.heating_rate_at_start',(o[20,2]-o[0,2])/20,'C/s',note=f'hand: q/(rho cp t) = {(q-60*30)/(7850*520*.009525):.2f}'); add('crown.steady_dry_temperature',o[-1,2],'C')
            for k in('fold','strip'): add(f'crown.time_to_{k}_full_fire',tt(c[k]),'s',note='from bare metal, no splash'); 
            o2,_=heat(q,1400.,n=17,dt=.012); add('crown.time_to_strip_full_fire_fine',float(np.interp(c['strip'],o2[:,2],o2[:,0])),'s',note='twice the layers, a quarter of the step')
            add('crown.time_to_dull_red',tt(550.),'s',note='first red a man could see in the dark, about 550 C')
        else: add(f'crown.time_to_strip_{nm}',tt(c['strip']),'s')
    # creep between fold and strip: bending strip with the creep law, stress = p L^2/(8*2) / (t^2/4)
    sb=P*(np.sqrt(PITCH[0]*PITCH[1])-.75)**2/4/B['crown_sheet']**2; o=np.array(runs['full']); e=0.; teb=np.nan
    for (t0,_,T0),(t1,_,T1) in zip(o[:-1],o[1:]):
        T=(T0+T1)/2; 
        if T<350: continue
        # strain hardening form: advance equivalent time
        A1=creep_strain(T,sb/1000,1.); b=-1.1+.0035*T; te=(e/A1)**(1/b) if e>0 else 0; e=creep_strain(T,sb/1000,te+(t1-t0)/60)
        if e>.02 and np.isnan(teb): teb=t1; Tb=T
    add('crown.creep_2pct_time_full_fire',teb,'s',inp=f'folding stress {sb:.0f} psi',note=f'2 % bending creep reached at {Tb:.0f} C: the bulge a shopman could feel'+(' (creep law stretched past its 650 C data)' if Tb>650 else ''))
    for T_ in(500.,550.,600.,650.):
        lo,hi=-3.,7.
        for _ in range(60):
            m_=(lo+hi)/2; (lo,hi)=(m_,hi) if creep_strain(T_,sb/1000,10**m_)<.02 else (lo,m_)
        add(f'crown.creep_hours_to_2pct_{T_:.0f}C',10**lo/60,'h',inp=f'{sb:.0f} psi bending',note='held there by splash or scale; NCSTAR 1-3D law'+('' if 10**lo<2e4 else ', stretched past its test times'))
    # water level
    slope=B['crown_front_z']-B['crown_back_z']; Wsurf=M['boiler']['firebox_w']*1.05*160/144+80*(228)/144; add('crown.slope_front_high',slope,'in',note='front of the crown, against the tube sheet, comes bare first'); evap=65400/62.4/.86/3600; add('crown.fall_rate_full_steam',evap*12/(Wsurf)*60,'in/min',inp=f'65,400 lb/h, water surface {Wsurf:.0f} ft2',note='injectors shut off, whole surface'); add('crown.glass_to_bare',3/(evap*12/Wsurf*60),'min',note='from 3 in over the crown, the legal bottom of the glass')
    # outside check: Coatesville
    c2=crit(230.); q2=furnace(4200.); o,_=heat(q2,1300.); tG=float(np.interp(c2['strip'],o[:,2],o[:,0])); add('check.coatesville_strip_temp',c2['strip'],'C',inp='230 psi, 3/8 plate, our stay pitch (theirs not recovered from the scan)',note='the test sheet failed by pulling off its stays, uncracked, as this mode says')
    add('check.coatesville_time_dry_to_failure',tG/60,'min',inp='26,000-30,000 lb/h firing',note='A floor, and a MISS if read as a forecast: the sheet let go 17.5 min after the glass read crown level, with the glass then 14.5 in low. The glass reads solid water; the crown is wetted by swell and splash above it. Our clock starts at dry metal.',pub=17.5)
    fall=14.5/17.5; sw=fall*(17.5-tG/60); add('check.coatesville_implied_swell',sw,'in',note='how far the boiling water must have stood above the glass to square the two'); add('check.coatesville_implied_void',100*sw/(60+sw),'%',inp='about 60 in of water leg, assumed',note='steam share by volume: a plausible figure for hard boiling, so the two can both be right. When the regulator shuts, the swell drops and the crown goes bare at once.')
    save('boiler',r,dict(runs=runs,stress_fold=sb,crit=c))
