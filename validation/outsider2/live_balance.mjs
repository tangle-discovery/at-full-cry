// Water and heat over a whole drive of the live engine: throttle, cut-off, drift, stop. node validation/outsider2/live_balance.mjs
import {plant} from '../outsider/drive.mjs'; import * as S from '../../physics/steam.mjs'; import {COAL,hFeed} from '../../physics/boiler.mjs';
const L=plant(), z=L.e; z.mBoil=0; let M0=L.M,w0=L.waterUsed,out=0,Q=0,Hs=0,W0=z.W,p0=L.p,Ws=0,burn=0,H0=[z.s,z.e,...z.c].reduce((a,q)=>a+q.U,0),mE0=[z.s,z.e,...z.c].reduce((a,q)=>a+q.m,0), ex=z.mEx, sup=0, Qs=0;
const U=(M,p)=>{const T=S.Tsat(p); return M*4300*(T-273.15)+9e6*(T-273.15);}, U0=U(L.M,L.p);
const plan=[[20,{throttle:1,cut:45}],[20,{throttle:.5,cut:30}],[20,{throttle:1,cut:60}],[30,{throttle:0}],[20,{throttle:.8,cut:35}]]; let hOut=0,feedH=0;
for(const [s,a] of plan){ L.throttle=a.throttle; if(a.cut) L.setCut(a.cut); for(let i=0;i<s*60;i++){ const g0=L.gasAcc, m0=L.M, b0=z.mBoil; L.advance(1/60); const mi=z.mBoil-b0; Hs+=mi*(S.hOf(L.p,L.Tsh)-S.hOf(L.p,S.Tsat(L.p))); Qs+=L.r.Qs/60; if(L.gasAcc==0||L.gasAcc<g0){ const dt=g0+1/60; out+=L.steamOut*dt; Q+=L.Q*dt; hOut+=L.steamOut*dt*S.hOf(L.p,S.Tsat(L.p)); feedH+=L.inj*8.8*dt*hFeed(70); burn+=L.r.burn*dt; } } }
console.log(`water: fed ${(L.waterUsed-w0).toFixed(1)} kg, steam counted out of the boiler ${out.toFixed(1)}, boiler gained ${(L.M-M0).toFixed(1)}; residual ${(L.waterUsed-w0-out-(L.M-M0)).toFixed(2)}`);
console.log(`steam the engine took ${z.mBoil.toFixed(1)} kg; boiler gave ${out.toFixed(1)} with pops, leak and blower in it`);
console.log(`boiler heat: from the fire ${(Q/1e6).toFixed(1)} MJ, feed ${(feedH/1e6).toFixed(1)}, steam out ${(hOut/1e6).toFixed(1)}, stored ${((U(L.M,L.p)-U0)/1e6).toFixed(1)}; residual ${((Q+feedH-hOut-(U(L.M,L.p)-U0))/1e6).toFixed(2)} MJ (${(100*(Q+feedH-hOut-(U(L.M,L.p)-U0))/Q).toFixed(1)} % of the heat)`);
console.log(`superheat: gas gave the elements ${(Qs/1e6).toFixed(1)} MJ, steam carried ${(Hs/1e6).toFixed(1)}`);
