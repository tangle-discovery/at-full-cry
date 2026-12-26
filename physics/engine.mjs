// Two cylinders, four working spaces, live steam pipe and exhaust passage, stepped in time. SI inside.
import * as S from './steam.mjs'; import {Gear,wrist} from './valvegear.mjs';
const {inch,psi,ATM}=S, PI2=2*Math.PI;
const IRON={C:23800*.4536*500/4,K:50*1.1/.025};
export class Engine{
  constructor(P,C){ this.P=P; this.C=C; this.gear=P.gearOf?P.gearOf(P):new Gear(P.gear); const G=this.gear.G;
    const r=inch, A=Math.PI/4*P.bore**2; this.Af=(A-Math.PI/4*P.tailD**2)*r*r; this.Ab=(A-Math.PI/4*P.rodD**2)*r*r;
    this.A=[this.Af,this.Ab,this.Af,this.Ab]; this.L=P.stroke*inch; this.Vc=P.clear*A*P.stroke*r**3;
    this.w0=wrist(G,0); this.w1=wrist(G,Math.PI); this.peri=(P.portLen||Math.PI*P.valveD*C.perim)*inch; // clear port length after the bridges
    this.Vs=0.45; this.Ve=0.42; this.An=P.nozzle*inch*inch*C.cdNoz;
    this.th=0; this.setCutoff(50); this.Tw=[440,440,440,440];
    this.rest(2e5);
    this.W=0; this.mLeak=0; this.mIn=0; this.mEx=0; this.Qw=0; this.imp=0; this.leadErr=[0,0]; this.W4=[0,0,0,0]; }
  // standing, drained: steam at the pressure of the air in cylinders and passages
  rest(ps=ATM){ const fill=(V,p,T)=>{const v=S.vOf(p,T); return {V,m:V/v,U:V/v*S.uOf(p,T),p,T,v};}; this.c=[0,1,2,3].map(i=>fill(this.vol(i,this.th||0)[0],ATM,480)); this.s=fill(this.Vs,ps,560); this.e=fill(this.Ve,ATM,420); this.J=this.md=this.ut=0; }
  setArm(a){ this.arm=a; this.tab=this.gear.table(a,360); return this; }
  setCutoff(c){ this.cut=c; return this.setArm(this.gear.armForCutoff(c)); }
  valve(th,side){ let a=((th+(this.eccSlip?.[side]||0))/PI2%1+1)%1*360; const i=a|0; return this.tab[i]+(a-i)*(this.tab[i+1]-this.tab[i])+(this.valveOff?.[side]||0); }
  // side 0 right leads by 90 deg; space 0 RF 1 RB 2 LF 3 LB (F = ahead of the piston)
  ang(side,th=this.th){ return th+side*Math.PI/2*(this.hand||1); } // the left crank leads by a quarter turn running forward, "standard practice" at the railroad's Juniata shop by 1911 (Machinery); no K4s print found. hand -1 in back gear, where the right side then leads
  vol(i,th){ const a=this.ang(i>>1,th), G=this.gear.G, z=-G.crank*Math.sin(a), rt=Math.sqrt(G.rod**2-(z-G.cylZ)**2), w=G.crank*Math.cos(a)+rt;
    const dw=-G.crank*Math.sin(a)-(z-G.cylZ)*(-G.crank*Math.cos(a))/rt; // d(wrist)/d(theta), in
    const x=i%2==0?(this.w0-w):(w-this.w1); return [this.Vc+this.A[i]*x*inch, this.A[i]*(i%2==0?-dw:dw)*inch, dw*inch]; }
  torque(th=this.th){ let T=0; for(let s=0;s<2;s++){ const F=(this.c[2*s+1].p-ATM)*this.Ab-(this.c[2*s].p-ATM)*this.Af; T+=F*this.vol(2*s,th)[2]; } return T; }
  // supply: {p, T, K} boiler pressure, superheated temperature, loss: dp = K m^2 v ; pOut smokebox pressure
  // iron, live engine only: the skin that swings each stroke (9,000 J/K a cylinder end, assumed: 2 mm deep) is backed by the casting behind it, 23,800 lb for the four ends in parts.csv, through 25 mm of iron. In a steady cycle() it would change nothing, only take ten minutes to say so.
  // Whatever step the caller takes, the steam moves in steps of Engine.STEP at most; jet, flow and speed at the nozzle are then the means over the caller's step.
  // STEP is chosen by a limit: halving it moves power and steam by less than .3 % from 60 to 320 rpm (validation/step_check.mjs, in check.sh). Until 24 December 2026 the caller's step was used as it came, up to 1.4 ms: power up to 2.9 % low at 60 rpm.
  static STEP=1e-4;
  step(dt,om,sup,pOut=ATM){ const n=Math.ceil(dt/Engine.STEP-1e-9); if(!(n>1)) return this.step1(dt,om,sup,pOut); let mi=0,J=0,md=0,ut=0; for(let k=0;k<n;k++){ mi+=this.step1(dt/n,om,sup,pOut)/n; J+=this.J/n; md+=this.md/n; ut+=this.ut/n; } this.J=J; this.md=md; this.ut=ut; return mi; }
  step1(dt,om,sup,pOut=ATM){ const C=this.C, G=this.gear.G, c=this.c, s=this.s, e=this.e;
    // regulator and superheater
    const dp=sup.p-s.p; let mi=0; if(dp>0) mi=(sup.open||0)*Math.sqrt(dp/(sup.K*s.v)); let ds=mi*dt, dUs=mi>0?mi*dt*(sup.h||S.hOf(sup.p,sup.T)):0, de=0, dUe=0;
    // drifting: pistons pull on empty pipes. The steam chest relief valve lets air in, the stack lets smokebox gas in (both carried as hot dry vapour)
    const suck=(q,A,p0,T)=>{ if(q.p>p0-50) return 0; const f=Math.min(A*S.flux(p0,S.vOf(p0,T),q.p)*dt,.35*(p0-q.p)/(q.p/q.m*1.3)); return f; };
    { const f=suck(s,.002,ATM-4000,400); ds+=f; dUs+=f*S.hOf(ATM,400); const h=suck(e,this.An,pOut,590); de+=h; dUe+=h*S.hOf(ATM,590); }
    if(C.leakSE&&s.p>e.p){ const f=C.leakSE*S.flux(s.p,s.v,e.p)*dt, H=s.U/s.m+s.p*s.v; ds-=f; dUs-=f*H; de+=f; dUe+=f*H; this.mLeak+=f; } // slide valve: from chest to exhaust under the face, never through a cylinder
    this.th+=om*dt; const dW=[0,0,0,0];
    for(let i=0;i<4;i++){ const q=c[i], side=i>>1, sg=i%2==0?1:-1, x=sg*this.valve(this.ang(side),side);
      const [V]=this.vol(i,this.th), dV=V-q.V; let dm=0,dU=-q.p*dV; q.p0=q.p; q.dV=dV;
      const oa=Math.max(0,x-G.lap), oi=Math.min(G.port,G.port2?oa+Math.min(oa,G.port2):oa), oe=Math.min(G.port,Math.max(0,-x+G.exh))+(this.leak?.[i]||0); // port2: second passage of a double-ported valve
      const tr=(src,dst,A)=>{ if(A<=0) return 0; const hi=src.p>dst.p?src:dst, lo=hi===src?dst:src; let f=A*C.cdPort*S.flux(hi.p,hi.v,lo.p)*dt;
        const lim=0.35*(hi.p-lo.p)/(hi.p/hi.m*1.3+lo.p/lo.m*1.3); if(f>lim) f=lim; return hi===src?f:-f; };
      if(oi>0){ const f=tr(s,q,oi*inch*this.peri), h=f>0?s:q, H=h.U/h.m+h.p*h.v; dm+=f; dU+=f*H; ds-=f; dUs-=f*H; this.mIn+=f; }
      if(oe>0){ const f=tr(q,e,oe*inch*this.peri), h=f>0?q:e, H=h.U/h.m+h.p*h.v; dm-=f; dU-=f*H; de+=f; dUe+=f*H; }
      if(this.cocks&&q.p>ATM){ const f=Math.min(2.6e-4*S.flux(q.p,q.v,ATM)*dt,.3*q.m), H=q.U/q.m+q.p*q.v; dm-=f; dU-=f*H; } // cylinder cocks, 5/8 in bore (assumed), open while standing
      // wall: the metal swings to and fro about a mean that settles where the heat in equals the heat out
      const Aw=2*this.A[i]+Math.PI*this.P.bore*inch*(V-this.Vc)/this.A[i]+(this.P.Apass||0.25); if(C.film){ const [f,h]=film(q,i,Aw,dt,C.film,C,this); dm-=f; dU-=h; } else { const wet=this.Tw[i]<S.Tsat(q.p)?C.hWet||1:1, Q=wet*C.hCyl*Math.pow(q.p/5e5,0.8)*Aw*((wet>1?Math.max(q.T,S.Tsat(q.p)):q.T)-this.Tw[i])*dt; dU-=Q; this.Tw[i]+=Q/9000; this.Qw+=Math.abs(Q); if(this.iron){ const g=IRON.K*(this.Tw[i]-this.iron[i])*dt; this.Tw[i]-=g/9000; this.iron[i]+=g/IRON.C; } }
      q.V=V; q.m=Math.max(1e-4,q.m+dm); q.U+=dU; }
    const out=this.An*S.flux(e.p,e.v,pOut)*dt, He=e.U/e.m+e.p*e.v; de-=out; dUe-=out*He; this.mEx+=out;
    // jet momentum plus pressure thrust: what the stack gets to work with
    const pt=Math.max(pOut,e.p*0.5457), vt=(e.v-S.b)*Math.pow(e.p/pt,1/S.g), ut=dt>0?out/dt*vt/this.An:0;
    this.J=out/dt*ut+(pt-pOut)*this.An; this.md=out/dt; this.imp+=this.J*dt; this.ut=ut;
    s.m+=ds; s.U+=dUs; e.m+=de; e.U+=dUe;
    for(const q of [c[0],c[1],c[2],c[3],s,e]){ q.v=q.V/q.m; [q.p,q.T]=S.state(q.U/q.m,q.v); }
    // work at the mean of the pressures before and after, and the same work taken out of the steam: the balance closes to rounding
    for(let i=0;i<4;i++){ const q=c[i], w=(q.p0+q.p)/2*q.dV, d=q.p0*q.dV-w; q.U+=d; q.p+=.3*d/q.V; this.W+=w; this.W4[i]+=w; }
    this.mBoil=(this.mBoil||0)+mi*dt; return mi; }
  zero(){ this.W=this.mIn=this.mEx=this.mBoil=this.imp=this.Qw=this.mLeak=0; this.W4=[0,0,0,0]; }
  // run to a periodic state at fixed speed; returns cycle averages
  cycle(rpm,sup,pOut=ATM,revs=10,N=720){ const om=rpm*PI2/60, dt=PI2/om/N; for(let k=0;k<(revs-1)*N;k++){ this.step(dt,om,sup,pOut); if(this.C.film&&k%N==N-1) for(const q of this.c) settle(q.w); }
    this.zero(); const card=[],J=[]; let pe=0,ps=0; for(let k=0;k<N;k++){ this.step(dt,om,sup,pOut); card.push([this.th,...this.c.map(q=>q.p),this.s.p,this.e.p]); J.push(this.J); pe+=this.e.p/N; ps+=this.s.p/N; }
    const t=N*dt; return {ihp:this.W/t/745.7, steam:this.mBoil/t, steamLbh:this.mBoil/t/S.lb*3600, mean:this.W4.map((w,i)=>w/(this.A[i]*this.L)/psi), J:this.imp/t, pe:(pe-ATM)/psi, ps:ps/psi, Tex:this.e.T, card, Jt:J, wrpm:rpm}; }
}
// Wall of an engine without superheat (option C.film={r}; the superheated engines keep the plain film above).
// Steam that condenses stays on the iron as a film of water: heat passes through the film (still water's k/thickness) and an oil and surface resistance r, m2K/W, into iron that is itself conducted through, node by node.
// When the pressure falls below that of the hot iron the film boils off through the same resistance, until it is gone; then only the dry-steam coefficient is left. Returns [mass, energy] taken from the steam.
const DX=[.4,.6,.9,1.35,2,3].map(x=>x/1e3), KI=48, RC=3.55e6;
function film(q,i,Aw,dt,F,C,E){ const Ts=S.Tsat(q.p), hg=S.hOf(q.p,Ts), hf=S.hWater(Ts), w=q.w||(q.w={f:0,Ts,T:DX.map(()=>Ts-15),A:2*E.A[i]+Math.PI*E.P.bore*inch*E.L/2+(E.P.Apass||.25),Q:0,hA:0,in:0,min:9}), T=w.T, conv=C.hCyl*Math.pow(q.p/5e5,.8)*Aw;
  let Q,h,m=0,out=0; if(w.f>0||T[0]<Ts){ h=Aw/(F.r+w.f/(870*w.A)/.68+DX[0]/2/KI); Q=h*(Ts-T[0])*dt; const sup=conv*Math.max(0,q.T-Ts)*dt, sens=w.f*4300*(Ts-w.Ts); m=(Q+sens-sup)/(hg-hf); if(m<-w.f){ const k=m; m=-w.f; Q+=(m-k)*(hg-hf); } w.f+=m; out=m*hg+sup; if(m>0) w.in+=m; }
  else { h=conv; Q=h*(q.T-T[0])*dt; out=Q; }
  w.Ts=Ts; w.Q+=Q; w.hA+=h*dt; if(w.f<w.min) w.min=w.f; let f=Q/w.A; for(let k=0;k<T.length;k++){ const g=k<T.length-1?KI*(T[k]-T[k+1])/((DX[k]+DX[k+1])/2)*dt:0; T[k]+=(f-g)/(RC*DX[k]); f=g; } E.Qw+=Math.abs(Q); return [m,out]; }
// Once a turn while finding the repeating state: drain the water that never boiled off (left by the cold start), and move the iron by a secant step towards no net heat. drained and net must both end near nothing.
function settle(w){ w.drained=w.min; w.f-=w.min; const s=w.d?Math.max(.03*w.hA,Math.min(w.hA,(w.net-w.Q)/w.d)):w.hA; w.d=Math.max(-12,Math.min(12,.8*w.Q/s)); w.net=w.Q; w.T=w.T.map(t=>t+w.d); w.Q=w.hA=w.in=0; w.min=9; }
export const rpmOf=(mph,D)=>mph*88*12/(Math.PI*D);
