// What drifting does to the engine afterwards: open the throttle again and read the cylinders. node validation/outsider2/after_drift.mjs
import {plant} from '../outsider/drive.mjs';
const L=plant(); const read=(n,s)=>{ let W=0,B=0,k=0; for(let i=0;i<s*60;i++){ const b=L.e.mBoil; L.advance(1/60); W+=L.ihp; if(L.e.mBoil>b) B+=L.e.mBoil-b; k++; } console.log(`${n}: ${(W/k).toFixed(0)} ihp, ${(B/s*7936.6).toFixed(0)} lb/h, walls ${(L.e.Tw.reduce((a,b)=>a+b)/4-273).toFixed(0)} C`); };
for(let i=0;i<1800;i++) L.advance(1/60); read('47.3 mph, 45 %, before',10); L.throttle=0; for(let i=0;i<180*60;i++) L.advance(1/60); read('throttle shut, third minute',10); L.throttle=1; for(let i=0;i<60;i++) L.advance(1/60); read('open again, first 10 s',10); read('next 10 s',10); read('next 20 s',20);
