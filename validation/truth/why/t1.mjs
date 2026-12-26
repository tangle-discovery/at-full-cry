import {Loco} from './m/physics/loco.mjs'; import {K4S,CAL,ENGINE} from './m/physics/params.mjs'; import * as S from './m/physics/steam.mjs'; import {Engine} from './m/physics/engine.mjs'; import {steady} from './m/physics/boiler.mjs';
const run=(L,s,f)=>{ for(let i=0;i<s*50;i++){ f?.(L); L.advance(.02);} return L; };
const show=(n,L)=>console.log(n,{mph:+(L.v*2.237).toFixed(1),cut:L.cutSet,ihp:+L.ihp.toFixed(0),draft:+L.draft.toFixed(2),coalLbFt2h:+L.g.toFixed(0),lbPerIhpH:+(L.msf/L.ihp*7936.6).toFixed(2),p:+((L.p-S.ATM)/S.psi).toFixed(0)});
const T0=Date.now();
{ const L=new Loco(); L.onPlant(47.3); L.auto=1; L.setCut(60); run(L,60); show('plant 60 %',L); const d=L.draft, g=L.g;
  run(L,25,L=>{L.throttle=0;}); show('throttle shut 25 s',L);
  const M=new Loco(); M.onPlant(47.3); M.auto=1; M.setCut(60); run(M,60); run(M,25,L=>{ L.Jf=0; const s=L.e.step; }); 
  const st=M.fire.bind(M); M.fire=dt=>{ const j=M.Jf; M.Jf=0; st(dt); M.Jf=j; }; run(M,25); show('steam on, its push on the smoke taken out',M); }
{ const L=new Loco(); L.onPlant(47.3); L.auto=1; L.setCut(50); run(L,40); show('early: 50 %',L); L.setCut(25); run(L,40); show('early: 25 %',L); }
console.log((Date.now()-T0)/1000,'s');
