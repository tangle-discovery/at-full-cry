// The round nozzle as the page has it (CAL.jetPlain), steam rate by steam rate. node validation/outsider2/round_nozzle.mjs
// holds = the fire makes the heat that steam needs; margin = heat made over heat needed, less one.
import {steady} from '../../physics/boiler.mjs'; import {K4S,L1S,CAL} from '../../physics/params.mjs'; import {jet} from '../vincent.mjs'; import * as S from '../../physics/steam.mjs';
const Tx=w=>215+.0032*Math.max(0,w-22000);
for(const [n,P,a] of [['L1s',L1S,38.45],['K4s',K4S,38.45]]) for(const [j,je] of [['round, page constant '+CAL.jetPlain,CAL.jetPlain],['round, .728 (middle of the nozzle study)',.728],['lugs '+CAL.jetEff,CAL.jetEff]]){ let s=`${n} ${j}: `; for(const w of [20000,25000,28000,31000,34000,37000,39977,43000,46170,50000,55000,60000,65400]){ const ms=w*S.lb/3600,q=jet(ms,Tx(w),(j[0]=='l'?38.19:a)/144,CAL.cdNoz),b=steady(P,{...CAL,jetEff:je},{J:q.J,ms,Tex:(Tx(w)-32)/1.8+273.15,pB:219*S.psi}); s+=` ${w}:${b.ok?'ok':(100*b.short).toFixed(1)+'%'}/${b.draft.toFixed(1)}in/${b.g.toFixed(0)}`; } console.log(s); }
console.log('plant, round nozzle: L1s 46,170 lb/h at 8.6 in and 94.6 lb coal; K4s 39,977 lb/h at 5.7 in and 74.3 lb coal');
