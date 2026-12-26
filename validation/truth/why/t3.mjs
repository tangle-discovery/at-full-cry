import {ENGINE,CAL,L1S} from './m/physics/params.mjs'; import {Engine,rpmOf} from './m/physics/engine.mjs'; import * as S from './m/physics/steam.mjs'; import {steady} from './m/physics/boiler.mjs';
// whole engine at rest between fire and cylinders: iterate boiler and engine
export function whole(P,C,mph,cut,pg,{film=1}={}){ let sh=100,pO=S.ATM-2500,r,b; const e=()=>{const x=new Engine(P,C); x.setCutoff(cut); return x;}; for(let k=0;k<7;k++){ const p=pg*S.psi+S.ATM,T=S.Tsat(p)+sh; r=e().cycle(rpmOf(mph,P.driver),{p,T,K:C.kPipe+C.kChest,open:1},pO,9,720); b=steady(P,C,{J:r.J,ms:r.steam,Tex:r.Tex,pB:p}); sh=b.superF/1.8; pO=S.ATM-b.draft*249; } return {ihp:Math.round(r.ihp),steam:Math.round(r.steamLbh),draft:+b.draft.toFixed(1),coal:+b.g.toFixed(0),superF:+b.superF.toFixed(0),boilerHolds:b.ok,short:+b.short.toFixed(3),eff:+b.eff.toFixed(1)}; }
const plain={...CAL,jetEff:CAL.jetPlain}, P7={...ENGINE,nozzle:38.45};
const L=(n,x)=>console.log(n,JSON.stringify(x));
L('lugs 47.3 mph 60.3 %',whole(ENGINE,CAL,47.3,60.3,201.3)); L('PLAIN 47.3 mph 60.3 %',whole(P7,plain,47.3,60.3,201.3));
L('plain 37.8 mph 46.4 %',whole(P7,plain,37.8,46.4,202.2)); L('LUGS 37.8 mph 46.4 %',whole(ENGINE,CAL,37.8,46.4,202.2));
for(const c of [48,50,52,54,56,58]) L('plain 47.3 mph '+c,whole(P7,plain,47.3,c,201.3));
for(const m of [30,37.8,47.3]) for(const c of [40,50,60]) { }
for(const [n,C] of [['as is',CAL],['nothing thrown out unburnt',{...CAL,spark:0}]]) for(const c of [25,45,60]) L(n+' cut '+c,whole(ENGINE,C,47.3,c,201.3));
