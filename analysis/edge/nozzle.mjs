// How much of the 942 hp was the nozzle? Boiler-limited ihp of the K4s with each nozzle, same speed. Jet constants come from the L1s pair only.
import {run} from '../../validation/fit_jet.mjs'; import {K4S,CAL} from '../../physics/params.mjs';
export function limit(mph,plain,C=CAL){ const nz=plain?38.45:38.19, at=cut=>{const {o,b}=run(K4S,C,{mph,cut,p:201.5,nz,plain}); return {cut,ihp:o.ihp,w:o.steamLbh,bal:b.short,ok:b.ok,draft:b.draft,g:b.g,sh:b.superF,back:o.pe};};
  let lo=25,hi=75,a=at(lo); for(let k=0;k<6;k++){ const m=(lo+hi)/2,r=at(m); if(r.ok){lo=m;a=r;} else hi=m; } return a; }
if(process.argv[1]?.endsWith('nozzle.mjs')){ const mph=+process.argv[2]||47.3, C={...CAL,...JSON.parse(process.argv[3]||'{}')}; const f=(n,r)=>console.log(`${mph} mph ${n}: limit cut-off ${r.cut.toFixed(1)} %  ihp ${r.ihp.toFixed(0)}  steam ${r.w.toFixed(0)}  draft ${r.draft.toFixed(1)} in  coal ${r.g.toFixed(0)} lb/ft2h  superheat ${r.sh.toFixed(0)} F  back ${r.back.toFixed(1)} psi`);
  const a=limit(mph,0,C),b=limit(mph,1,C); f('four projections',a); f('plain circular   ',b); console.log(`nozzle alone: ${(a.ihp-b.ihp).toFixed(0)} ihp`); }
