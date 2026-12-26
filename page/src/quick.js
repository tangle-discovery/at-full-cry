// The engine model's own step (physics/engine.mjs, step and step1) written out for speed: ten short steps in every millisecond must fit in a telephone's frame.
// Same equations, same order, same step length, read from the engine itself. tests/quick_unit.mjs runs both side by side and allows a part in a hundred thousand; when the model changes, that test fails and this file follows.
import * as S from '../../physics/steam.mjs';
const {R,n,g,b,c0,B,ATM,inch}=S, PI2=2*Math.PI, HP=Math.PI/2, IG=1/g, G1=(g-1)/g, RC=Math.pow(2/(g+1),g/(g-1)), GC=Math.sqrt(g)*Math.pow(2/(g+1),(g+1)/(2*(g-1))), LG=1/Math.LN10;
// 10/3 = 3 + 1/3, and both powers of the flow come from one
const c=T=>{ const k=373.15/T; return c0*k*k*k*Math.cbrt(k); };
const flux=(p1,v1,p2)=>{ const r=p2/p1; if(r>=1) return 0; if(r<=RC) return GC*Math.sqrt(p1/v1); const y=Math.pow(r,IG); return Math.sqrt(2/G1*p1/v1*Math.max(0,y*y-r*y)); };
const Tsat=p=>{ const y=Math.log(p/1e5)*LG; return 372.754+y*(64.36+y*(12.857+y*(2.232+y*.824))); };
// steam is dry nearly always: a table that lies safely above the saturation line says so without a power; near the line the model's own function decides
const VN=4096, V0=.02, V1=6, DRY=new Float64Array(VN+1), vs=p=>S.vOf(p,S.Tsat(p)), IK=Math.log(20)/Math.log(vs(20e5)/vs(1e5)), v1=vs(1e5); { for(let i=0;i<=VN;i++) DRY[i]=1e5*Math.pow((V0+Math.max(0,i-1)*(V1-V0)/VN)/v1,IK)*1.0001; }
let Tq=0; const wetF=(q,u,v)=>{ const T=Tq=Tsat(q), w=R*T/q-c(T), a=(4212+(T-373.15))*(T-273.15); return a+(v-b)/w*(n*q*w+B-a)-u; };
// p is held at 500 Pa or more by its formula; that floor says nothing of dryness (very wet steam falls to it too), only the saturation line decides
export function settle(q){ const v=q.v=q.V/q.m, u=q.U/q.m, p=Math.max(500,(u-B)/(n*(v-b))), i=(v-V0)/(V1-V0)*VN; let pg; if((i>=0&&i<VN&&p>=DRY[i|0])||p>=(pg=1e5*Math.pow(v/v1,IK))){ const a=p*(v-b); let T=a/R; T=(a+p*c(T))/R; T=(a+p*c(T))/R; T=(a+p*c(T))/R; q.p=p; q.T=T; return; }
  let q0=pg*.97, q1=pg, f0=wetF(q0,u,v), f1=wetF(q1,u,v); for(let k=0;k<12&&Math.abs(f1)>50;k++){ const z=Math.max(3000,q1-f1*(q1-q0)/(f1-f0)); q0=q1; f0=f1; q1=z; f1=wetF(z,u,v); } q.p=q1; q.T=Tq; }
const vOf=(p,T)=>R*T/p-c(T)+b, hOf=(p,T)=>{ const v=vOf(p,T); return n*p*(v-b)+B+p*v; };
const suck=(q,A,p0,T,dt)=>q.p>p0-50?0:Math.min(A*flux(p0,vOf(p0,T),q.p)*dt,.35*(p0-q.p)/(q.p/q.m*1.3));
const move=(a,q,A,Cd,dt)=>{ if(a.p>q.p){ const f=A*Cd*flux(a.p,a.v,q.p)*dt, l=.35*(a.p-q.p)/(a.p/a.m*1.3+q.p/q.m*1.3); return f>l?l:f; } const f=A*Cd*flux(q.p,q.v,a.p)*dt, l=.35*(q.p-a.p)/(q.p/q.m*1.3+a.p/a.m*1.3); return -(f>l?l:f); };
const IRON={C:23800*.4536*500/4,K:50*1.1/.025}; // the casting behind the skin, as in engine.mjs
const dW=new Float64Array(4);
// ---- a turn worked out once and used again. Where the short steps are too many for the machine that shows the page (e.spare), a turn that ended as it began is kept at every half degree and read back while nothing changes.
// It is let go as soon as speed, steam, lever, valves or draught move away from what they were; the engine then works on from the very state the kept turn had there.
const BINS=720, F=28, take=(e,A,o,mi,J,md,ut)=>{ for(let i=0;i<6;i++){ const q=i<4?e.c[i]:i==4?e.s:e.e; A[o++]=q.p; A[o++]=q.T; A[o++]=q.m; A[o++]=q.U; } A[o++]=mi; A[o++]=J; A[o++]=md; A[o]=ut; };
class Turn{ constructor(){ this.A=new Float64Array(BINS*F); this.a=new Float64Array(F); this.b=new Float64Array(F); this.r=new Float64Array(F); this.n=0; this.on=false; this.last=-1; this.kept=0; this.live=0; }
  drop(){ this.n=0; this.on=false; this.last=-1; this.like=null; }
  same(e,om,s,pOut){ const k=this.like, v=e.valveOff; return k&&k.c===e.c&&k.tab===e.tab&&k.valve===e.valve&&k.cocks===e.cocks&&k.hand===e.hand&&k.v0===(v?.[0]||0)&&k.v1===(v?.[1]||0)&&Math.abs(om-k.om)<.05*Math.abs(k.om)&&Math.abs(s.p-k.p)<.02*k.p&&Math.abs(s.T-k.T)<8&&Math.abs(s.open-k.open)<.02*k.open+1e-4&&Math.abs(pOut-k.out)<1500; }
  begin(e,om,s,pOut){ const v=e.valveOff; this.drop(); if(Math.abs(om)<.5) return; this.like={c:e.c,tab:e.tab,valve:e.valve,cocks:e.cocks,hand:e.hand,v0:v?.[0]||0,v1:v?.[1]||0,om,p:s.p,T:s.T,open:s.open,out:pOut}; }
  // one short step done: every half degree that was passed is written down
  note(e,t0,mi,J,md,ut){ take(e,this.b,0,mi,J,md,ut); const w=BINS/PI2, x0=t0*w, x1=e.th*w, lo=Math.min(x0,x1), hi=Math.max(x0,x1); if(this.last>=0) for(let k=Math.ceil(lo);k<=hi;k++){ if(k==lo) continue; const u=(k-x0)/(x1-x0), o=((k%BINS)+BINS)%BINS*F; if(this.n>=BINS){ let d=0; for(let i=0;i<24;i++) if(i%4!=1) d=Math.max(d,Math.abs(this.a[i]+(this.b[i]-this.a[i])*u-this.A[o+i])/Math.abs(this.A[o+i])); this.off=Math.max(this.off,d); if(++this.n>=2*BINS){ if(this.off<.01) this.on=true; else this.n=BINS; this.was=this.off; this.off=0; } } else if(++this.n==BINS) this.off=0; for(let i=0;i<F;i++) this.A[o+i]=this.a[i]+(this.b[i]-this.a[i])*u; } this.last=1; const z=this.a; this.a=this.b; this.b=z; }
  read(th){ const x=((th/PI2%1)+1)%1*BINS, i=Math.floor(x)%BINS, u=x-Math.floor(x), o=i*F, p=(i+1)%BINS*F, r=this.r, A=this.A; for(let k=0;k<F;k++) r[k]=A[o+k]+(A[p+k]-A[o+k])*u; return r; } }
export const turn=()=>new Turn();
export function step(E){ const own=E.prototype.valve;
  return function(dt,om,sup,pOut=ATM){ const C=this.C; if(C.leakSE||C.film||this.leak||this.gear.G.port2) return E.prototype.step.call(this,dt,om,sup,pOut); // engines the page does not run
    const K=this.spare?(this.turn||=new Turn()):null; if(!K&&this.turn) this.turn.drop();
    if(K){ if(!K.same(this,om,sup,pOut)) K.begin(this,om,sup,pOut); if(K.on){ K.kept+=dt; const mid=K.read(this.th+om*dt/2), mi=mid[24], J=mid[25], md=mid[26], ut=mid[27]; this.th+=om*dt; const r=K.read(this.th); for(let i=0;i<6;i++){ const q=i<4?this.c[i]:i==4?this.s:this.e, p0=q.p; q.p=r[i*4]; q.T=r[i*4+1]; q.m=r[i*4+2]; q.U=r[i*4+3]; if(i<4){ const vv=this.vol(i,this.th)[0], w=(p0+q.p)/2*(vv-q.V); q.p0=p0; q.dV=vv-q.V; q.V=vv; this.W+=w; this.W4[i]+=w; } q.v=q.V/q.m; } this.J=J; this.md=md; this.ut=ut; this.mBoil=(this.mBoil||0)+mi*dt; this.mIn+=mi*dt; this.mEx+=md*dt; this.imp+=J*dt; return mi; } K.live+=dt; }
    const N=Math.max(1,Math.ceil(dt/E.STEP-1e-9)), h=dt/N, G=this.gear.G, cy=this.c, s=this.s, e=this.e, P=this.P, tab=this.tab, plain=this.valve===own, hand=this.hand||1, Tw=this.Tw, iron=this.iron, W4=this.W4, An=this.An, peri=this.peri*inch, Ap=P.Apass||.25, bore=Math.PI*P.bore*inch, hS=sup.h||hOf(sup.p,sup.T), hW=C.hWet||1, wide=G.port;
    let MI=0,J_=0,md_=0,ut_=0, hA=0, hB=0;
    for(let k=0;k<N;k++){
      const dp=sup.p-s.p; let mi=0; if(dp>0) mi=(sup.open||0)*Math.sqrt(dp/(sup.K*s.v)); let ds=mi*h, dUs=mi>0?mi*h*hS:0, de=0, dUe=0;
      if(s.p<=ATM-4050){ const f=suck(s,.002,ATM-4000,400,h); ds+=f; dUs+=f*(hA||=hOf(ATM,400)); } if(e.p<=pOut-50){ const f=suck(e,An,pOut,590,h); de+=f; dUe+=f*(hB||=hOf(ATM,590)); }
      this.th+=om*h; const th=this.th;
      for(let side=0;side<2;side++){ const a=th+side*HP*hand, sn=Math.sin(a), cs=Math.cos(a), z=-G.crank*sn-G.cylZ, w=G.crank*cs+Math.sqrt(G.rod*G.rod-z*z); let x; if(plain){ const t=((a+(this.eccSlip?.[side]||0))/PI2%1+1)%1*360, i=t|0; x=tab[i]+(t-i)*(tab[i+1]-tab[i])+(this.valveOff?.[side]||0); } else x=this.valve(a,side);
        for(let d=0;d<2;d++){ const i=side*2+d, q=cy[i], xx=d?-x:x, vv=this.Vc+this.A[i]*(d?w-this.w1:this.w0-w)*inch, dV=vv-q.V, H0=q.p; let dm=0, dU=-H0*dV; dW[i]=dV; q.p0=H0; q.dV=dV;
          const oi=Math.min(wide,Math.max(0,xx-G.lap)), oe=Math.min(wide,Math.max(0,G.exh-xx));
          if(oi>0){ const f=move(s,q,oi*peri,C.cdPort,h), o=f>0?s:q, H=o.U/o.m+o.p*o.v; dm+=f; dU+=f*H; ds-=f; dUs-=f*H; this.mIn+=f; }
          if(oe>0){ const f=move(q,e,oe*peri,C.cdPort,h), o=f>0?q:e, H=o.U/o.m+o.p*o.v; dm-=f; dU-=f*H; de+=f; dUe+=f*H; }
          if(this.cocks&&H0>ATM){ const f=Math.min(2.6e-4*flux(H0,q.v,ATM)*h,.3*q.m), H=q.U/q.m+H0*q.v; dm-=f; dU-=f*H; }
          const Aw=2*this.A[i]+bore*(vv-this.Vc)/this.A[i]+Ap, Ts=Tsat(H0), wet=Tw[i]<Ts?hW:1, Q=wet*C.hCyl*Math.pow(H0/5e5,.8)*Aw*((wet>1?Math.max(q.T,Ts):q.T)-Tw[i])*h; dU-=Q; Tw[i]+=Q/9000; this.Qw+=Math.abs(Q); if(iron){ const f=IRON.K*(Tw[i]-iron[i])*h; Tw[i]-=f/9000; iron[i]+=f/IRON.C; }
          q.V=vv; q.m=Math.max(1e-4,q.m+dm); q.U+=dU; } }
      const out=An*flux(e.p,e.v,pOut)*h, He=e.U/e.m+e.p*e.v; de-=out; dUe-=out*He; this.mEx+=out;
      const pt=Math.max(pOut,e.p*.5457), md=out/h, ut=md*((e.v-b)*Math.pow(e.p/pt,IG))/An, J=md*ut+(pt-pOut)*An; this.imp+=J*h; J_+=J/N; md_+=md/N; ut_+=ut/N; MI+=mi/N;
      s.m+=ds; s.U+=dUs; e.m+=de; e.U+=dUe; settle(cy[0]); settle(cy[1]); settle(cy[2]); settle(cy[3]); settle(s); settle(e);
      for(let i=0;i<4;i++){ const q=cy[i], w=(q.p0+q.p)/2*dW[i], d=q.p0*dW[i]-w; q.U+=d; q.p+=.3*d/q.V; this.W+=w; W4[i]+=w; }
      this.mBoil=(this.mBoil||0)+mi*h; if(K?.like) K.note(this,th-om*h,mi,J,md,ut); }
    this.J=J_; this.md=md_; this.ut=ut_; return MI; }; }
