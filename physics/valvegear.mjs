// Walschaerts gear solved as the linkage it is: no harmonic shortcuts. Inches, origin at the main axle,
// x forward, z up, right-hand side. theta = 0 at front dead centre, positive running forward.
// PUBLISHED, Railway Age Gazette Mech. Ed. April 1915 p164 fig 16: eccRod, bar, foot, lapArm, valveArm,
//   union, liftAt, liftLink, slotUp, slotDn. fig 15: valve ring faces 3 in apart.
// DERIVED: footOff 4.86. The leaf prints 6 1/2 from the foot to the curve of the slot, on the arc of 18 1/4. As a chord that is 4.61, square to the slot 4.88. Only the second leaves nearly equal leads with the printed rod of 53 (as a chord back gear would lead .518 and .057).
// PUBLISHED, Engineering (London), 29 Sept 1916, plate XXVI, figs 168 to 171, the drawing of the K4s gear: ecc (15 in circle), trX, trZ, shaftX, shaftZ, liftArm, reachArm.
//   4 Aug 1916 p. 99: ports 2 1/8 and 2 1/16 wide, lap 1 5/16, travel 7. Which port is which end is not said: ASSUMED portF front, portB back. port is their mean, for code that knows one width.
// DERIVED here: exhF, exhB, exh (ring faces 3 in apart less lap less port; a CLEARANCE when positive, a lap when negative).
//   fullFwd: the die height at which the valve travels the published 7.0 in. The slot would let the die down to -(slotDn-dieHalf)=-9.0, and there these parts give 7.43 in: the stop of the reverse is not printed.
//   uBack: the die touches the upper end of the slot at its highest place in the turn. ASSUMED: dieHalf.
export const K4S_GEAR={ crank:14, rod:129, cylZ:1, ecc:7.5, eccRod:53, trX:55, trZ:18.25, foot:18.25, footOff:4.86,
  bar:88.875, lapArm:3.5, valveArm:27, valveZ:27, union:14.03125, liftAt:14, liftLink:13, liftArm:18.4375, shaftX:50, shaftZ:33, reachArm:22,
  slotUp:10.375, slotDn:11.5, dieHalf:2.5, fullFwd:-8.27, uBack:6.4, lap:1.3125, exh:.40625, port:2.09375, portF:2.125, portB:2.0625, exhF:.4375, exhB:.375 };
// What stood here until the drawing of 1916 was found: throw, trunnion and shaft after the E6s. The L1s and E6s models of params.mjs keep it, so that their outside checks stay what they were.
export const EARLIER_GEAR={ crank:14, rod:129, cylZ:1, ecc:7, eccRod:53, trX:0, trZ:18.11, foot:18.25, footOff:4.86,
  bar:88.875, lapArm:3.5, valveArm:27, valveZ:27, union:14.03125, liftAt:14, liftLink:13, liftArm:18.5, shaftX:0, shaftZ:31.25,
  slotUp:10.375, slotDn:11.5, dieHalf:2.5, lap:1.3125, exh:0.3125, port:2.0 };
export function complete(G){ G={...G}; const s=Math.asin((G.valveZ+G.lapArm-G.trZ)/G.bar); G.ph0=s;
  G.f0=[-G.footOff,-Math.sqrt(G.foot**2-G.footOff**2)]; const f=rot(...G.f0,s);
  if(!G.trX) G.trX=(Math.sqrt(G.eccRod**2-(G.trZ+f[1]-G.ecc)**2)+Math.sqrt(G.eccRod**2-(G.trZ+f[1]+G.ecc)**2))/2-f[0];
  if(!G.shaftX) G.shaftX=G.trX-5.1; G.valveX=G.trX+G.bar*Math.cos(s); G.uMax=G.fullFwd??-(G.slotDn-G.dieHalf); G.uMin=G.slotUp-G.dieHalf; return G; }
// From the reverse shaft outward, inches, main axle at 0,0 (Engineering, 29 Sept 1916, plate XXVI; 4 Aug 1916 p. 98 fig. 4). spring: pin of its arm from the shaft with the arms level, line of the hanging spring behind the shaft, its seat under the deck, length of the rod down to the follower, length of the coils in the pose of the 1914 photograph (the node's length 1). screw: height of the nut's pin in the cab and length of the straight reach rod.
export const RIG={ photo:-.2281, spring:{pin:[-3.64,-1.4], x:-3.6, seat:17.4, rod:34.5, free:19.44}, screw:{z:69.5, rod:282.755} };
export function reversed(G,arm){ const S=RIG.spring, N=RIG.screw, c=Math.cos(arm), s=Math.sin(arm), x=G.shaftX+S.pin[0]*c-S.pin[1]*s, z=G.shaftZ+S.pin[0]*s+S.pin[1]*c, X=G.shaftX+S.x;
  const turn=Math.asin((X-x)/S.rod), foot=z-S.rod*Math.cos(turn);          // the rod leans so that its follower stays under the seat
  const px=G.shaftX-G.reachArm*s, pz=G.shaftZ+G.reachArm*c, nut=px-Math.sqrt(N.rod**2-(pz-N.z)**2);
  const p0=G.shaftZ+G.reachArm;
  return { reach:[px,pz], rod:[x,z], rodTurn:turn, k:(S.seat-foot)/S.free, nut:[nut,N.z], reachTurn:Math.atan2(pz-N.z,px-nut)-Math.asin((p0-N.z)/N.rod) }; }
const rot=(x,z,a)=>[x*Math.cos(a)-z*Math.sin(a), x*Math.sin(a)+z*Math.cos(a)];
export function wrist(G,th){ const x=G.crank*Math.cos(th), z=-G.crank*Math.sin(th); return x+Math.sqrt(G.rod**2-(z-G.cylZ)**2); }
export class Gear{
  constructor(G=K4S_GEAR){ this.G=complete(G); this.off=0; this.centre(); }
  // solve the pose; arm = lifting-arm angle from horizontal (rad); u = die height on the link (negative below the trunnion)
  pose(th,arm){ const G=this.G, s=this.s, d=(G.eccAdv||0);
    const ex=G.ecc*Math.sin(th+d), ez=G.ecc*Math.cos(th+d);
    const wx=wrist(G,th), [f0x,f0z]=G.f0;
    let ph=s.ph; for(let i=0;i<8;i++){ const f=a=>{const [x,z]=rot(f0x,f0z,a); return Math.hypot(G.trX+x-ex,G.trZ+z-ez)-G.eccRod;};
      const e=f(ph), k=(f(ph+1e-5)-e)/1e-5; const dp=e/k; ph-=dp; if(Math.abs(dp)<1e-10)break; } s.ph=ph;
    const px=G.shaftX+G.liftArm*Math.cos(arm), pz=G.shaftZ+G.liftArm*Math.sin(arm);
    const die=u=>{const [x,z]=rot(G.bar-Math.sqrt(G.bar**2-u*u),u,ph); return [G.trX+x,G.trZ+z];};
    const res=(u,be,v)=>{ const D=die(u), T=[v+G.lapArm*Math.sin(be),G.valveZ+G.lapArm*Math.cos(be)],
        F=[v-G.valveArm*Math.sin(be),G.valveZ-G.valveArm*Math.cos(be)], bx=T[0]-D[0], bz=T[1]-D[1], L=Math.hypot(bx,bz);
      const q=G.liftAt/G.bar; return [L-G.bar, Math.hypot(F[0]-wx,F[1]-G.cylZ)-G.union, Math.hypot(D[0]+q*bx-px,D[1]+q*bz-pz)-G.liftLink]; };
    let x=[s.u,s.be,s.v];
    for(let i=0;i<30;i++){ const r=res(...x), J=[0,1,2].map(j=>{const y=[...x]; y[j]+=1e-6; const q=res(...y); return q.map((a,k)=>(a-r[k])/1e-6);});
      const a=J[0],bb=J[1],cc=J[2], det=(p,q,r)=>p[0]*(q[1]*r[2]-q[2]*r[1])-q[0]*(p[1]*r[2]-p[2]*r[1])+r[0]*(p[1]*q[2]-p[2]*q[1]);
      const D=det(a,bb,cc), dx=[det(r,bb,cc)/D,det(a,r,cc)/D,det(a,bb,r)/D]; let m=0;
      for(let j=0;j<3;j++){ const lim=[2,.1,2][j], e=Math.max(-lim,Math.min(lim,dx[j])); x[j]-=e; m=Math.max(m,Math.abs(e)); } if(m<1e-9)break; }
    [s.u,s.be,s.v]=x; const D=die(x[0]);
    return {v:x[2]-this.off, u:x[0], be:x[1], ph, wx, ex, ez, D, T:[x[2]+G.lapArm*Math.sin(x[1]),G.valveZ+G.lapArm*Math.cos(x[1])],
      F:[x[2]-G.valveArm*Math.sin(x[1]),G.valveZ-G.valveArm*Math.cos(x[1])], P:[px,pz], foot:rot(f0x,f0z,ph)}; }
  // valve set the shop way: spindle adjusted until lead is equal at both ends, in mid gear and working gear averaged
  centre(){ this.off=0; const a=this.armFor(this.G.uMax); let L=[]; for(const th of [0,Math.PI]){ this.reset(a,th); L.push(this.pose(th,a).v);} this.off=(L[0]+L[1])/2; }
  reset(arm,th){ const G=this.G; const v=G.valveX, u=(arm-this.arm0())*G.liftArm; this.s={u,be:-Math.asin((G.crank+G.rod+G.union-v)/G.valveArm),v,ph:G.ph0}; for(let k=0;k<=12;k++) this.pose(th*k/12,arm); }
  arm0(){ const G=this.G; return Math.asin((G.trZ+(G.valveZ+G.lapArm-G.trZ)*G.liftAt/G.bar+G.liftLink-G.shaftZ)/G.liftArm); }
  armFor(u){ const G=this.G; return Math.asin(Math.max(-.98,Math.min(.98,(G.trZ+u+(G.valveZ+G.lapArm-G.trZ-u)*G.liftAt/G.bar+G.liftLink-G.shaftZ)/G.liftArm))); }
  table(arm,N=360){ this.reset(arm,0); const T=new Float64Array(N+1); for(let i=0;i<=N;i++) T[i]=this.pose(i/N*2*Math.PI,arm).v; return T; }
  // events as percent of stroke for one end ('f' front, 'b' back)
  events(arm,end='f',N=1440){ const T=this.table(arm,N), G=this.G, sg=end=='f'?1:-1, w0=wrist(G,0), w1=wrist(G,Math.PI);
    const pct=i=>{const w=wrist(G,i/N*2*Math.PI); return 100*(end=='f'?(w0-w):(w-w1))/(w0-w1);};
    const s0=end=='f'?0:N/2, o={}, port=(end=='f'?G.portF:G.portB)??G.port, exh=(end=='f'?G.exhF:G.exhB)??G.exh; const at=k=>sg*T[((s0+k)%N+N)%N];
    o.lead=at(0)-G.lap; o.travel=Math.max(...T)-Math.min(...T); o.maxOpen=Math.min(port,Math.max(...Array.from(T,x=>sg*x))-G.lap);
    const find=(from,f)=>{for(let k=from;k<from+N;k++) if(f(at(k))*f(at(k+1))<=0&&f(at(k))!=0){const t=f(at(k))/(f(at(k))-f(at(k+1)));return k+t;} return NaN;};
    const pc=k=>pct(s0+k), start=N/60|0;
    o.cutoff=pc(find(start,x=>x-G.lap)); const rel=find(start,x=>x-exh); o.release=pc(rel);
    const cmp=find(rel+N/30|0,x=>x-exh); o.compression=pc(cmp); o.preadm=pc(find(cmp+1|0,x=>x-G.lap)); return o; }
  armForCutoff(cut){ let lo=this.G.uMax,hi=-0.3; for(let i=0;i<26;i++){const m=(lo+hi)/2,a=this.armFor(m); const c=(this.events(a,'f',360).cutoff+this.events(a,'b',360).cutoff)/2; if(c>cut) lo=m; else hi=m;} this.uSet=(lo+hi)/2; return this.armFor(this.uSet); }
}
