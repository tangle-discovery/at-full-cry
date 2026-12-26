// Writes analysis/torque_input.csv (starting, 5 mph) and torque_input_70.csv from the lead's cylinder model.
// usage: node analysis/torque_input.mjs [mph cutoff]
import {Engine,rpmOf} from '../physics/engine.mjs'; import {K4S,CAL} from '../physics/params.mjs'; import fs from 'fs';
const check=process.argv.includes('--check');          // --check: write nothing, fail if the stored files are not what the present physics gives
const here=new URL('.',import.meta.url).pathname;
const out=(f,mph,cut,psi)=>{ const e=new Engine(K4S,CAL); e.setCutoff(cut); const slow=mph<15;
  const r=e.cycle(rpmOf(mph,K4S.driver),{p:(psi+14.696)*6894.757,T:slow?500:590,K:4500,open:1},101325,slow?5:12,slow?2880:1440);
  const L=r.card.filter((_,i)=>i%(slow?4:2)==0).map(c=>[((c[0]*180/Math.PI)%360+360)%360,...c.slice(1,5).map(p=>p/6894.757-14.696)]).sort((a,b)=>a[0]-b[0]);
  const txt=`# computed by physics/engine.mjs; mph=${mph} cutoff_pct=${cut} boiler_psig=${psi} ihp=${r.ihp.toFixed(1)} clearance=${K4S.clear}\ncrank_deg_right,p_front_R,p_back_R,p_front_L,p_back_L\n`+L.map(x=>x.map(v=>v.toFixed(3)).join(',')).join('\n')+'\n'; if(check){ const same=fs.readFileSync(here+f,'utf8')===txt; console.log(f,same?'is what physics/ gives now':'STALE: run node analysis/torque_input.mjs'); if(!same) process.exitCode=1; } else { fs.writeFileSync(here+f,txt); console.log(f,r.ihp); } };
const a=process.argv.slice(2).filter(x=>x!='--check').map(Number); if(a.length==2) out('torque_input.csv',a[0],a[1],205); else { out('torque_input.csv',5,82,205); out('torque_input_70.csv',70,30,205); }
