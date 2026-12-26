// physics/engine.mjs with any number of double-acting cylinders at any crank angles. Same laws, same constants; physics/ itself is not touched.
// Side 0 leads when the others stand at positive angles. With two cylinders at 0 and -90 degrees (the original, whose side 1 leads) it must give the same numbers as physics/engine.mjs: node analysis/even_beat/engine_n.mjs
import * as S from '../../physics/steam.mjs'; import {Engine} from '../../physics/engine.mjs';
const {inch,psi,ATM}=S, PI2=2*Math.PI;
export class EngineN extends Engine{
  // total cylinder volume, port length and rod shares are those of P, shared among the cylinders
  constructor(P,C,angles=[0,90]){ const n=angles.length, f=Math.sqrt(2/n); super({...P,bore:P.bore*f,rodD:P.rodD*f,tailD:P.tailD*f},C); this.n=n; this.angles=angles.map(a=>a*Math.PI/180); this.peri*=2/n;
    this.A=Array.from({length:2*n},(_,i)=>i%2?this.Ab:this.Af); this.Vc=P.clear*Math.PI/4*this.P.bore**2*P.stroke*inch**3; this.Tw=this.A.map(()=>440); this.fillAll(); }
  fillAll(){ const fill=(V,p,T)=>{const v=S.vOf(p,T); return {V,m:V/v,U:V/v*S.uOf(p,T),p,T,v};}; this.c=this.A.map((_,i)=>fill(this.vol(i,0)[0],ATM,480)); this.s=fill(this.Vs,2e5,560); this.e=fill(this.Ve,ATM,420); this.W=this.mIn=this.mEx=this.mBoil=0; this.W4=this.A.map(()=>0); }
  ang(side,th=this.th){ return this.angles?th-this.angles[side]:super.ang(side,th); }
  zero(){ this.W=this.mIn=this.mEx=this.mBoil=this.imp=this.Qw=0; this.W4=this.A.map(()=>0); }
  // step() is Engine's: it cuts the caller's step to Engine.STEP and calls this
  step1(dt,om,sup,pOut=ATM){ const C=this.C,G=this.gear.G,c=this.c,s=this.s,e=this.e, dp=sup.p-s.p; let mi=dp>0?(sup.open||0)*Math.sqrt(dp/(sup.K*s.v)):0, ds=mi*dt, dUs=mi>0?mi*dt*S.hOf(sup.p,sup.T):0, de=0, dUe=0;
    const suck=(q,A,p0,T)=>q.p>p0-50?0:Math.min(A*S.flux(p0,S.vOf(p0,T),q.p)*dt,.35*(p0-q.p)/(q.p/q.m*1.3)); { const f=suck(s,.002,ATM-4000,400); ds+=f; dUs+=f*S.hOf(ATM,400); const h=suck(e,this.An,pOut,590); de+=h; dUe+=h*S.hOf(ATM,590); this.back=(this.back||0)+h; }
    this.th+=om*dt; for(let i=0;i<c.length;i++){ const q=c[i],side=i>>1,sg=i%2==0?1:-1,x=sg*this.valve(this.ang(side),side),[V]=this.vol(i,this.th),dV=V-q.V; let dm=0,dU=-q.p*dV; q.p0=q.p; q.dV=dV;
      const oi=Math.min(G.port,Math.max(0,x-G.lap)), oe=Math.min(G.port,Math.max(0,-x+G.exh)), tr=(src,dst,A)=>{ if(A<=0) return 0; const hi=src.p>dst.p?src:dst,lo=hi===src?dst:src; let f=A*C.cdPort*S.flux(hi.p,hi.v,lo.p)*dt; const lim=.35*(hi.p-lo.p)/(hi.p/hi.m*1.3+lo.p/lo.m*1.3); if(f>lim) f=lim; return hi===src?f:-f; };
      if(oi>0){ const f=tr(s,q,oi*inch*this.peri),h=f>0?s:q,H=h.U/h.m+h.p*h.v; dm+=f; dU+=f*H; ds-=f; dUs-=f*H; this.mIn+=f; }
      if(oe>0){ const f=tr(q,e,oe*inch*this.peri),h=f>0?q:e,H=h.U/h.m+h.p*h.v; dm-=f; dU-=f*H; de+=f; dUe+=f*H; }
      const Aw=2*this.A[i]+Math.PI*this.P.bore*inch*(V-this.Vc)/this.A[i]+.25*2/this.n, wet=this.Tw[i]<S.Tsat(q.p)?C.hWet||1:1, Q=wet*C.hCyl*Math.pow(q.p/5e5,.8)*Aw*((wet>1?Math.max(q.T,S.Tsat(q.p)):q.T)-this.Tw[i])*dt; dU-=Q; this.Tw[i]+=Q/9000; q.V=V; q.m=Math.max(1e-4,q.m+dm); q.U+=dU; }
    const out=this.An*S.flux(e.p,e.v,pOut)*dt,He=e.U/e.m+e.p*e.v; de-=out; dUe-=out*He; this.mEx+=out; [this.J,this.md]=[jet(e.p,e.v,out/dt,this.An,pOut),out/dt]; this.imp+=this.J*dt;
    s.m+=ds; s.U+=dUs; e.m+=de; e.U+=dUe; for(const q of [...c,s,e]){ q.v=q.V/q.m; [q.p,q.T]=S.state(q.U/q.m,q.v); }
    for(let i=0;i<c.length;i++){ const q=c[i],w=(q.p0+q.p)/2*q.dV,d=q.p0*q.dV-w; q.U+=d; q.p+=.3*d/q.V; this.W+=w; this.W4[i]+=w; } this.mBoil+=mi*dt; return mi; } }
// jet impulse at the nozzle: momentum plus pressure thrust, as in physics/engine.mjs
export const jet=(p,v,m,An,pOut)=>{ const pt=Math.max(pOut,p*.5457), ut=m*(v-S.b)*Math.pow(p/pt,1/S.g)/An; return m*ut+(pt-pOut)*An; };
if(process.argv[1]?.endsWith('engine_n.mjs')){ const {K4S,CAL}=await import('../../physics/params.mjs'), {rpmOf}=await import('../../physics/engine.mjs'), pB=217.4*psi, sup={p:pB,T:S.Tsat(pB)+95,K:CAL.kPipe,open:1};
  for(const [m,c] of [[20,60],[80,25]]) for(const E of [Engine,EngineN]){ const e=new E(K4S,CAL,[0,-90]); e.setCutoff(c); const o=e.cycle(rpmOf(m,80),sup,ATM-2500,8,1440); console.log(E.name.padEnd(8),m,'mph',o.ihp.toFixed(3),'ihp',o.steamLbh.toFixed(2),'lb/h',o.J.toFixed(3),'N',o.pe.toFixed(4),'psi'); }
  for(const revs of [8,20,40]){ const e=new EngineN(K4S,CAL); e.setCutoff(25); const o=e.cycle(rpmOf(80,80),sup,ATM-2500,revs,1440), t=1440*2*Math.PI/(o.wrpm*2*Math.PI/60)/1440; console.log('80 mph, turns',revs,'steam in',o.steam.toFixed(4),'out',(e.mEx/t).toFixed(4),'air drawn in',e.back); } }
