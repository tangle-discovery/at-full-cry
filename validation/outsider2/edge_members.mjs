// The nozzle study's own members, read again. node validation/outsider2/edge_members.mjs
// RESULT.md says "5th and 95th of 100"; counts the members on disk, the spread of the steam ratio it calls firm, the coal the "top" row burns, and what the E6s route is worth inside the E6s's own range.
import {readFileSync,readdirSync} from 'fs'; import {steady} from '../../physics/boiler.mjs'; import {K4S,L1S,CAL} from '../../physics/params.mjs'; import {rows,jet} from '../vincent.mjs'; import * as S from '../../physics/steam.mjs';
const D=new URL('../../analysis/edge/',import.meta.url).pathname, q=(a,p)=>{a=a.slice().sort((x,y)=>x-y); return a[Math.round(p*(a.length-1))];}, tri=a=>[.05,.5,.95].map(p=>+q(a,p).toFixed(3)).join('  ');
const files=readdirSync(D).filter(f=>/^part\d/.test(f)), A=files.flatMap(f=>{const m=JSON.parse(readFileSync(D+f)); console.log(f,m.length,'members'); return m;}); console.log('total',A.length);
console.log('steam, lugged / round, 5th middle 95th:',tri(A.map(o=>o['steam top lug']/o['steam top plain'])),' | lugged capped at 170.6 lb of coal:',tri(A.map(o=>o['steam 170 lb lug']/o['steam top plain'])));
const k=27*27*28/(23.5*23.5*26), Q=[[30776,1879.5],[37713,2131],[44530,2304.8]].map(r=>r.map(v=>v*k)), h=w=>{const i=w>Q[1][0]?1:0,[a,b]=[Q[i],Q[i+1]];return a[1]+(w-a[0])/(b[0]-a[0])*(b[1]-a[1]);};
console.log('E6s route: hardest E6s run scaled to the K4s',Q[2][0].toFixed(0),'lb/h; members whose lugged steam lies beyond it',A.filter(o=>o['steam top lug']>Q[2][0]).length,'of',A.length);
console.log('E6s route, nozzle worth: as printed',tri(A.map(o=>h(o['steam top lug'])-h(o['steam top plain']))),'| lugged steam as the plant printed it, 65,400:',tri(A.map(o=>h(65400)-h(o['steam top plain']))),'| coal capped at 170.6:',tri(A.map(o=>h(o['steam 170 lb lug'])-h(o['steam top plain']))));
// coal at the top, today's constants with the study's own closed loop
const Tx=w=>215+.0032*Math.max(0,w-22000), boil=(P,A,C,w)=>{const ms=w*S.lb/3600,j=jet(ms,Tx(w),A,C.cdNoz); return steady(P,C,{J:j.J,ms,Tex:(Tx(w)-32)/1.8+273.15,pB:219*S.psi});};
for(const w of [60000,65400,69639,72305]) { const b=boil(K4S,38.19/144,CAL,w); console.log(`K4s lugged, constants of the page, ${w} lb/h: ${b.ok?'holds':'SHORT '+(-100*b.short).toFixed(1)+' %'}, coal ${b.g.toFixed(0)} lb/sq ft h`); }
// the study's gate, applied to the page's own boiler: L1s 57,700 lb/h with lugs, 45,250 with the round nozzle
for(const [n,A2,je,w] of [['lugs',38.08/144,CAL.jetEff,57700],['round',38.45/144,CAL.jetPlain,45250]]){ const b=boil(L1S,A2,{...CAL,jetEff:je},w); let lo=20000,hi=85000; for(let i=0;i<12;i++){const m=(lo+hi)/2; if(boil(L1S,A2,{...CAL,jetEff:je},m).ok) lo=m; else hi=m;} console.log(`gate, page's boiler on the L1s, ${n}: must make ${w}, ${b.ok?'passes':'FAILS'}; its most is ${lo.toFixed(0)}`); }
// arithmetic of the third figure, 595
const r1=39977/2241.5, r2=65400/3183.9, w=46170, r=r1+(w-39977)/(65400-39977)*(r2-r1); console.log(`46,170 lb at the short run's ${r1.toFixed(1)} lb/ihp h = ${(w/r1).toFixed(0)} ihp, leaves ${(3183.9-w/r1).toFixed(0)}; at the rate between the two printed runs, ${r.toFixed(1)}, = ${(w/r).toFixed(0)}, leaves ${(3183.9-w/r).toFixed(0)}`);
