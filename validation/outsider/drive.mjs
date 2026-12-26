// Drives physics/loco.mjs exactly as page/src/main.js does (1/60 s frames) and prints one line a minute.
// node validation/outsider/drive.mjs <scenario> [minutes]     scenarios are at the bottom
import {Loco} from '../../physics/loco.mjs'; import * as S from '../../physics/steam.mjs';
export const plant=(o={})=>{ const L=new Loco(); L.auto=1; L.throttle=1; L.setV=21.15; L.setCut(45); L.v=21.15; L.om=L.v/L.R; L.B=880; Object.assign(L,o); for(let i=0;i<150;i++) L.advance(1/60); L.events.length=0; L.shov=0; L.waterUsed=0; L.coalUsed=0; return L; };   // the page's opening state
export const road=(o={})=>{ const L=plant(); L.mode='road'; L.v=0;L.om=0;L.throttle=0;L.brake=0;L.setCut(80);L.sand=0; Object.assign(L,o); return L; };          // the page's "Take it on the road"
export const F=K=>(K-273.15)*1.8+32; let hd=0;
export const line=(L,x={})=>{ const o={t:(L.t/60).toFixed(2)+'m',mph:(L.v*2.237).toFixed(1),rim:(L.om*L.R*2.237).toFixed(1),psi:((L.p-S.ATM)/S.psi).toFixed(0),ihp:L.ihp.toFixed(0),pull:(L.F/4448).toFixed(1),steamLbh:(L.msf*7936.6).toFixed(0),feedLbh:(L.inj*4.6*7936.6).toFixed(0),waterKg:L.M.toFixed(0),glass:(L.glass*100).toFixed(0)+'%',level:(L.level||0).toFixed(0),bedKg:L.B.toFixed(0),g:L.g.toFixed(0),lam:L.r.lam.toFixed(2),fireF:F(L.Tf||300).toFixed(0),shF:((L.Tsh-S.Tsat(L.p))*1.8).toFixed(0),draft:L.draft.toFixed(1),stackF:F(L.Tsb||300).toFixed(0),crownF:F(L.crownT).toFixed(0),pop:L.safety,prime:L.priming.toFixed(2),scoops:L.shov,dead:L.dead||'',...x}; if(!hd++) console.log(Object.keys(o).join(' | ')); console.log(Object.values(o).join(' | ')); };
export function run(L,min,act=()=>{},every=60){ const n=Math.round(min*3600), t0=L.t; let next=L.t+every; for(let i=0;i<n;i++){ act(L,L.t-t0); L.advance(1/60); if(L.t>=next-1e-6){ line(L); next+=every; } if(L.dead&&!L._d){ L._d=1; line(L,{BROKE:L.dead}); break; } } return L; }
const SC={
 page:(m=60)=>run(plant(),m),                                                                  // leave the page alone, fireman on
 max:(m=20)=>{const L=plant(); L.setCut(60.3); run(L,m);},                                     // the 1915 run: 47.3 mph, 60.3 %
 best:(m=20)=>{const L=plant(); L.auto=0; L.setCut(60.3); run(L,m,(L,t)=>{ L.inj=1; if(L.B<850) L.shovel(); });}, // best possible hands: injector wide open, bed held
 start:(m=5)=>run(road(),m,(L,t)=>{ L.throttle=Math.min(1,t/20); },10),
 startfull:(m=3)=>run(road(),m,(L,t)=>{ L.throttle=1; },5),
 wet:(m=3)=>run(road({mu0:.13}),m,(L,t)=>{ L.throttle=1; },5),
 wetsand:(m=3)=>run(road({mu0:.13,sand:1}),m,(L,t)=>{ L.throttle=1; },5),
 noinj:(m=30)=>{const L=plant(); L.auto=0; run(L,m,L=>{ L.inj=0; if(L.B<850) L.shovel(); });},
 thick:(m=20)=>{const L=plant(); L.auto=0; for(let i=0;i<200;i++) L.shovel(); run(L,m,L=>{ L.inj=1; });},
 thin:(m=20)=>{const L=plant(); L.auto=0; run(L,m,L=>{ L.inj=.9; });},
 slam:(m=10)=>run(plant(),m,(L,t)=>{ L.throttle=t<60?1:0; },15),
 long:(m=15)=>{const L=plant(); L.setV=31.3; L.setCut(80); run(L,m);},
 flood:(m=20)=>{const L=plant(); L.auto=0; L.setCut(25); run(L,m,L=>{ L.inj=1; if(L.B<850) L.shovel(); });},
 blower:(m=30)=>{const L=plant(); L.throttle=0; L.setV=0; L.auto=0; L.p=120*S.psi; run(L,m,L=>{ L.blower=1; if(L.B<850) L.shovel(); });},
 cold:(m=30)=>{const L=plant(); L.throttle=0; L.setV=0; L.auto=0; run(L,m);},                       // standing, everything shut, no fireman
 reverse:(m=3)=>run(road({reverse:-1}),m,(L,t)=>{ L.throttle=Math.min(.6,t/20); },10),
};
if(process.argv[1]?.endsWith('drive.mjs')){ const s=SC[process.argv[2]]; if(!s){ console.log(Object.keys(SC).join(' ')); process.exit(1);} s(process.argv[3]?+process.argv[3]:undefined); }
