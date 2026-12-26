// True cut-off, release, compression and lead over a full turn, both ends, against the fixed captions the page shows. node validation/outsider/gearcheck.mjs
import {Gear,K4S_GEAR} from '../../physics/valvegear.mjs'; import {K4S} from '../../physics/params.mjs';
const G=new Gear(K4S.gear||K4S_GEAR);
for(const c of [15,20,30,45,60.3,80]){ const a=G.armForCutoff(c); const f=G.events(a,'f'), b=G.events(a,'b'); console.log(`set ${c} %:`,'front',Object.entries(f).map(([k,v])=>`${k} ${typeof v=='number'?v.toFixed(2):v}`).join(' '),'| back',Object.entries(b).map(([k,v])=>`${k} ${typeof v=='number'?v.toFixed(2):v}`).join(' ')); }
