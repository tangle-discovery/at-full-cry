// Does the nozzle's share add up? node validation/outsider/edge_sum.mjs   Reads analysis/edge/result.json, middle values at 47.3 mph.
import {readFileSync} from 'fs'; const r=JSON.parse(readFileSync(new URL('../../analysis/edge/result.json',import.meta.url))), a=2241.5, b=3183.9, p=x=>(100*x).toFixed(0)+' %';
console.log(`measured: round ${a} at 37.8 mph, lugged ${b} at 47.3 mph, gain ${(b-a).toFixed(0)}`);
for(const [n,R,L] of [['our cylinders','47.3 top plain','47.3 top lug'],['scaled from E6s runs','sister plain','sister lug']]) if(r[R]){ const x=r[R][1], y=r[L][1];
  console.log(`${n}: round ${x}, lugged ${y}.  speed and cut-off ${a} to ${x} = ${(x-a).toFixed(0)}, nozzle ${y-x}, sum ${(y-a).toFixed(0)}, not ${(b-a).toFixed(0)}`);
  console.log(`   nozzle share: of 942 ${p((y-x)/(b-a))}; of this route's own total ${p((y-x)/(y-a))}; if the lugged end is the measured run ${p((b-x)/(b-a))}`); }
