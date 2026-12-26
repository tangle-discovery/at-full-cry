// Fire, gas path, boiler and superheater, and the jet that pulls the gas. SI inside.
import * as S from './steam.mjs'; import {ft2} from './params.mjs';
const {inch,ATM}=S, SB=5.67e-8, inH2O=249.09;
export const COAL={ HHV:32.89e6, H2O:0.045, AFR:10.6 };   // 14,140 Btu/lb dry (published, L1s tests); steam in the gas leaves uncondensed; air for complete burning computed from the analysis
export const cpg=T=>1005+0.165*(T-300);                    // mean cp of flue gas from 300 K, J/kgK
const mu=T=>1.85e-5*Math.pow(T/300,.67), kg=T=>.0263*Math.pow(T/300,.80), Rg=288;
export function geometry(P){ const n=P.tubes,d=(P.tubeOD-2*P.tubeW)*inch,N=P.flues,D=(P.flueOD-2*P.flueW)*inch,e=1.5*inch;
  const At=n*Math.PI/4*d*d, Af=N*(Math.PI/4*D*D-4*Math.PI/4*e*e), Df=4*Af/N/(Math.PI*(D+4*e));
  // tubes and flues are swaged down at the back tube sheet (Engineering, 1916: 8.34 sq ft there against 9.1 behind): entrance loss on the neck's area (ASSUMED .5 head, the handbook's square edge; the real tube ends are beaded and lose less; .71 head in the tube's own velocity), sudden widening behind it, in velocity heads of the tube
  const s=((P.tubeNeck??d/inch)*inch/d)**2, Kn=.5/s**2+(1/s-1)**2;
  return {d,At,Af,Df,Kn,Aneck:n*Math.PI/4*d*d*s+N*Math.PI/4*((P.flueNeck??D/inch)*inch)**2,L:P.len*inch,Ht:n*Math.PI*d*P.len*inch,Hf:N*Math.PI*D*P.len*inch,Hs:P.hsSh*ft2,Hb:P.hsFb*ft2,Ag:P.grate*ft2,Aa:P.ashpan*ft2,
    Ac:Math.PI/4*(P.choke*inch)**2, Ae:Math.PI/4*(P.stackTop*inch)**2}; }
// lost share at b lb burnt per sq ft an hour, and the b that a firing rate g leaves
export const lost=(C,b)=>Math.min(.6,C.spark*Math.pow(b/100,C.sparkN));
export function burnt(C,g){ let b=g*.8; for(let i=0;i<12;i++){ const f=b-g*(1-lost(C,b)), k=1+(lost(C,b)<.6?g*lost(C,b)*C.sparkN/Math.max(b,1e-6):0); b=Math.max(1e-6,b-f/k); if(Math.abs(f)<1e-5*g) break; } return b; }
// gas side for a given air flow ma and coal fired mc (kg/s, dry); ms steam through the superheater
export function gas(P,C,X,ma,mc,ms,pB,{Ta=295,dirt=1,rich=1}={}){
  const g=mc/X.Ag*737.3;                                    // lb/ft2 h
  // what burns is set by the air. Of the coal thrown on, a share never burns: sparks, ash, unburnt gas and what the plant called unaccounted. It grows with the rate of burning
  const can=ma/(COAL.AFR*C.lambdaMin), burn=Math.min(can,burnt(C,g)*X.Ag/737.3), carry=1-burn/Math.max(1e-9,mc), lam=ma/(COAL.AFR*Math.max(1e-6,burn));
  const LHV=COAL.HHV-1.1e6, q=burn*LHV*rich, mg=ma+burn*.93+1e-9, Tsat=S.Tsat(pB);
  let Tad=1500; for(let i=0;i<6;i++) Tad=300+(q/mg-(300-Ta)*1005)/cpg(Tad);
  let lo=Tsat,hi=Tad,Tg=Tad; const QF=T=>SB*C.epsF*X.Hb*(Math.pow(Tad*T,2)-Math.pow(Tsat+15,4)), H=T=>cpg(T)*(T-300);
  for(let i=0;i<28;i++){ Tg=(lo+hi)/2; if(mg*(H(Tad)-H(Tg))>QF(Tg)) lo=Tg; else hi=Tg; }
  const Qf=mg*(H(Tad)-H(Tg));
  // split between tubes and flues at equal pressure drop
  const vt=Math.pow(X.d,.6), vf=Math.pow(X.Df,.6), mt=mg*X.At*vt/(X.At*vt+X.Af*vf), mf=mg-mt;
  const n=16; let T=Tg,U=Tg,Qt=0,Qs=0,Qw=0; const hs=2600*Math.pow(Math.max(.1,ms)/8,.8), h0=S.hOf(pB,Tsat);
  const hc=(m,A,D,T)=>.023*kg(T)/D*Math.pow(m*D/A/mu(T),.8)*.89*(1+Math.pow(D/X.L,.7));
  let Tss=Tsat+50,x0=0,f0=0; for(let it=0;it<5;it++){ T=Tg;U=Tg;Qt=Qs=Qw=0; // Tss, mean steam temperature in the elements: secant, held between boiling and the gas
    for(let i=0;i<n;i++){ const kt=hc(mt,X.At,X.d,T)*C.kTube*dirt, ct=mt*(cpg(T)+.165*(T-300)); const f=1-Math.exp(-kt*X.Ht/n/ct), q1=f*(T-Tsat-5)*ct; T-=q1/ct; Qt+=q1;
      const kf=(hc(mf,X.Af,X.Df,U)*C.kTube+ (i<3?25:8))*dirt, ks=1/(1/(kf*C.kSh)+1/hs), cf=mf*(cpg(U)+.165*(U-300));
      const a=kf*X.Hf/n, b=ks*X.Hs/n, Tm=(a*(Tsat+5)+b*Tss)/(a+b), dq=(1-Math.exp(-(a+b)/cf))*(U-Tm), Um=Tm+dq/((a+b)/cf);
      Qw+=a*(Um-Tsat-5); Qs+=b*(Um-Tss); U-=dq; }
    const Tout=ms>.05?S.TOf(pB,S.vOf(pB,Tsat))+Qs/(ms*2350):Tsat+200; const f1=Tsat+.55*(Tout-Tsat)-Tss, x1=Tss; if(it==4||Math.abs(f1)<.3) break; const sl=it?(f1-f0)/(x1-x0):-1; Tss=Math.min(Tg-20,Math.max(Tsat,x1-f1/(Math.abs(sl)>1e-6?sl:-1))); if(Math.abs(Tss-x1)<.02) break; x0=x1; f0=f1; }
  const Tsb=(mt*T+mf*U)/mg, Tsh=ms>.05?Math.max(Tsat,Tsat+Qs/(ms*2350)):Math.max(Tsat,Tg*.6);
  return {g,carry,burn,lam,Tad,Tg,Qf,Qt,Qw,Qs,Q:Qf+Qt+Qw,Tsb,Tsh:Math.min(Tsh,900),mg,mt,mf,Tsat}; }
// pressure losses along the gas path (Pa), each across a real opening
export function losses(C,X,r,ma,bed=1){ const mg=r.mg, rho=T=>ATM/(Rg*T), dyn=(m,A,T)=>.5*(m/A)**2/rho(T);
  const ash=C.kAsh*dyn(ma,X.Aa,295), grate=C.kGrate*bed*52*(ma/X.Ag)**1.8*1.0, f=.0062, Tm=(r.Tg+r.Tsb)/2;
  const G=r.mt/X.At, tube=C.kLoss*((X.Kn+1)*.5*G*G/rho(r.Tg)+4*f*X.L/X.d*.5*G*G/rho(Tm)), front=C.kFront*dyn(mg,X.At+X.Af,r.Tsb);
  return {ash,grate,tube,front,total:ash+grate+tube+front}; }
// blast: momentum balance in the choke, pressure recovered in the taper, stack gas mixed
export function blast(C,X,J,ms,mg,Tsb,Tex=400){ const M=ms+mg, Rm=(ms*461.5+mg*Rg)/M, cs=2000,cg=1080, T=(ms*cs*Tex+mg*cg*Tsb)/(ms*cs+mg*cg), rho=ATM/(Rm*T), V=M/(rho*X.Ac);
  return C.jetEff*J/X.Ac - rho*V*V + C.diffEff*.5*rho*V*V*(1-(X.Ac/X.Ae)**2); }
export const hFeed=(F=70)=>4187*((F-32)/1.8);
// steady running: the engine sets the steam and the blast; find the air the blast can pull and the coal that balances the heat
export function steady(P,C,{J,ms,Tex,pB,feedF=70,bed=1,dirt=1}){ const X=geometry(P);
  // air for a given coal: Illinois false position on pull minus resistance, about 7 gas-path solutions
  const air=mc=>{ let r; const f=ma=>{ r=gas(P,C,X,ma,mc,ms,pB,{dirt}); return blast(C,X,J,ms,r.mg,r.Tsb,Tex)-losses(C,X,r,ma,bed).total; }; let a=.1,b=45,fa=f(a),fb=f(b),m=a; if(fa<=0) return [a,(f(a),r)];
    m=Math.min(20,Math.max(.5,air.g||10)); for(let i=0;i<30;i++){ const fm=f(m); if(Math.abs(fm)<.5||b-a<1e-4*b) break; if(fm>0){ a=m;fa=fm; if(i&&air.s>0) fb/=2; air.s=1; } else { b=m;fb=fm; if(i&&air.s<0) fa/=2; air.s=-1; } m=i<1&&fm<0?Math.max((a+b)/3,a+.01):(a*fb-b*fa)/(fb-fa); } air.g=m; return [m,r]; };
  const need=r=>ms*(S.hOf(pB,r.Tsat)-hFeed(feedF)); let lo=.05,hi=4; const f=mc=>{const [ma,r]=air(mc); return r.Q-need(r);};
  // evaporation rises with coal to a peak, then falls: look for the first crossing
  let mc=.1,prev=f(mc),best=[mc,prev],ok=false; for(let x=.15;x<3.2;x+=.1){ const v=f(x); if(v>best[1]) best=[x,v]; if(v>=0){ lo=Math.max(.05,x-.1); hi=x; ok=true; break; } prev=v; }
  if(ok) for(let i=0;i<22;i++){ mc=(lo+hi)/2; if(f(mc)>=0) hi=mc; else lo=mc; } else mc=best[0];
  const [ma,r]=air(mc), L=losses(C,X,r,ma,bed), k=1/inH2O; return {ok,short:ok?0:best[1]/need(r),coalLbh:mc/S.lb*3600,g:mc/S.lb*3600/P.grate,ma,lam:r.lam,carry:r.carry,
    draft:L.total*k,back:(L.total-L.front)*k,fire:(L.ash+L.grate)*k,ash:L.ash*k,Tfire:(r.Tg-273.15)*1.8+32,Tad:(r.Tad-273.15)*1.8+32,Tsb:(r.Tsb-273.15)*1.8+32,superF:(r.Tsh-r.Tsat)*1.8,
    eff:ms*(S.hOf(pB,r.Tsh)-hFeed(feedF))/(mc*COAL.HHV)*100, r}; }
