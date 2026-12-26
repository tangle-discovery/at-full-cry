// The page's "follow one breath" button: jump the crank to -14 deg as main.js follow() does, then compare the fixed caption angles with the gear's own events. node validation/outsider/beat.mjs
import {plant} from './drive.mjs'; import * as S from '../../physics/steam.mjs'; import {Gear,wrist} from '../../physics/valvegear.mjs';
const PI=Math.PI,g=p=>(p/S.psi-14.7).toFixed(0), D=(L)=>((L.e.th*180/PI)%360+360)%360;
const settle=()=>{const L=plant(); for(let i=0;i<240;i++) L.advance(1/60); return L;};
let worst=[0],nan=0; for(let k=0;k<24;k++){ const L=settle(); while(Math.abs(D(L)-k*15)>4) L.mech(2e-4); const b=L.e.c.map(q=>q.p); let pk=0,lo=1e9; const w0=L.e.W; L.e.th=(Math.floor(L.e.th/(2*PI))+1)*2*PI-14/57.3; for(let i=0;i<400;i++){ L.mech(1e-5); for(const q of L.e.c){ pk=Math.max(pk,q.p); lo=Math.min(lo,q.T); } } if(!Number.isFinite(pk+L.p+L.om)) nan++; if(pk>worst[0]) worst=[pk,k*15]; console.log(`pressed at ${String(k*15).padStart(3)} deg: cylinder peak ${g(pk)} lb gauge, coldest steam ${(lo-273.15).toFixed(0)} C, boiler ${g(L.p)}`); }
console.log('worst',g(worst[0]),'lb at',worst[1],'deg; NaN in',nan,'of 24');
const L=settle(), G=L.e.G||new Gear(), P=[]; const at={}; let prev=D(L); for(let i=0;i<40000;i++){ L.mech(1e-4); const d=D(L); for(const q of [80,95,115,138]) if(prev<q&&d>=q&&at[q]==null) at[q]=g(L.e.c[0].p); prev=d; }
const gear=new Gear(); for(const c of [20,45,60.3]){ const a=gear.armForCutoff(c), T=gear.table(a,1440), G=gear.G; let co,re; for(let i=30;i<720;i++){ if(co==null&&T[i]<G.lap) co=i/4; if(re==null&&T[i]<-G.exh*-1&&T[i]<G.exh) re=i/4; } console.log(`cut-off set ${c} %: valve shuts at ${co} deg (caption 95), opens to exhaust at ${re} deg (caption 138)`); }
console.log('at 45 %, front cylinder pressure at crank angle:',at);
