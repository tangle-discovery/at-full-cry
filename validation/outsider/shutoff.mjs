// Shut the throttle at speed and see how long the arithmetic lives. node validation/outsider/shutoff.mjs [mph=47.3] [cut=45] [plant|road]
import {plant} from './drive.mjs'; import * as S from '../../physics/steam.mjs';
const mph=+(process.argv[2]||47.3), cut=+(process.argv[3]||45), mode=process.argv[4]||'plant', L=plant(); L.setCut(cut); L.setV=mph/2.237; if(mph!=47.3){ L.v=L.setV; L.om=L.v/L.R; for(let i=0;i<300;i++) L.advance(1/60);} L.mode=mode; L.throttle=0; const t0=L.t; const names=['RF','RB','LF','LB','pipe','exhaust'];
const snap=()=>[...L.e.c,L.e.s,L.e.e].map((q,i)=>`${names[i]} ${(q.p/S.psi).toFixed(1)}psia ${(q.T-273.15).toFixed(0)}C ${(q.m*1000).toFixed(1)}g`).join('  '); let prev='',ends=mph;
for(let i=0;i<60*90;i++){ const b=snap(); L.advance(1/60); if(!Number.isFinite(L.p+L.om+L.e.c[0].p+L.e.s.p)){ console.log(`${mph} mph ${cut}% ${mode}: NaN ${(L.t-t0).toFixed(2)} s after the throttle shut. Last good frame: ${b}`); process.exit(1); } if(i%600==0) console.log(`${(L.t-t0).toFixed(1)} s  boiler ${((L.p-S.ATM)/S.psi).toFixed(0)}  ${snap()}`); }
console.log(`${mph} mph ${cut}% ${mode}: lived 90 s, now ${(L.v*2.237).toFixed(0)} mph`);
