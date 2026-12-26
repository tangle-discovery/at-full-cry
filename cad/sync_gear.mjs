// Copies the solved pivot geometry from physics/valvegear.mjs (its owner) into machine.json gear_K4s.  node cad/sync_gear.mjs [--check]
import fs from 'fs'; import {K4S_GEAR} from '../physics/valvegear.mjs';
const p=new URL('../machine.json',import.meta.url), t=fs.readFileSync(p,'utf8'), m=JSON.parse(t).gear_K4s; let s=t, n=0;
const i0=s.indexOf('"gear_K4s"'); let head=s.slice(0,i0), body=s.slice(i0);
for(const k of Object.keys(m)) if(typeof m[k]=='number'&&K4S_GEAR[k]!==undefined&&m[k]!==K4S_GEAR[k]){ n++; console.log(k,m[k],'->',K4S_GEAR[k]); body=body.replace(`"${k}":${m[k]}`,`"${k}":${K4S_GEAR[k]}`); }
if(process.argv.includes('--check')) process.exit(n?1:0); if(n) fs.writeFileSync(p,head+body); console.log(n,'changed');
