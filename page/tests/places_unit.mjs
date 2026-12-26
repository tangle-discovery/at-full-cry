// The page's written places follow the machine: with today's marks nothing moves; with other marks every mark lands where it now is, and no two neighbouring points are torn apart. Run by run.py.
import {mover,REF} from '../src/places.js'; let bad=0, n=0; const say=(...a)=>{ bad++; console.log('WRONG',...a); }, near=(a,b,t=1e-6)=>a.every((x,i)=>Math.abs(x-b[i])<=t);
{ const f=mover(structuredClone(REF)); for(let i=0;i<200;i++){ const p=[-300+i*3,(i%13)*8-50,i%180]; n++; if(!near(f(...p),p)) say('moved with the same marks',p,f(...p)); } }
const W=structuredClone(REF); W.cyl=[186.5,-45,42]; W.chest=[186.5,-51,69]; W.stack=[182,181]; W.dome=[-33,176]; W.axis=122; W.smoke=118; W.sheets=[-78,147]; W.back=-252; W.axles.truck1=230; const f=mover(W);
const is=(w,p,q)=>{ n++; if(!near(f(...p),q,1e-6)) say(w,p,'->',f(...p).map(v=>+v.toFixed(3)),'wanted',q); };
is('cylinder',[184,-44,41],W.cyl); is('chest',[184,-49.75,67],W.chest); is('left chest',[184,49.75,67],[186.5,51,69]); is('chimney top',[184,0,180],[182,0,181]); is('dome',[-36,0,175.6],[-33,0,176]); is('main axle',[0,0,40],[0,0,40]); is('tender',[-346,0,18],[-346,0,18]);
for(let x=-300;x<260;x+=2) for(const y of [-50,-44,0,44]) for(let z=0;z<185;z+=3){ const a=f(x,y,z), b=f(x+1,y,z), c=f(x,y,z+1); n+=2; if(Math.abs(b[0]-a[0]-1)>.6||Math.abs(c[2]-a[2]-1)>.6||Math.hypot(b[1]-a[1],b[2]-a[2],c[0]-a[0],c[1]-a[1])>.6) say('torn at',x,y,z); }
console.log(`${n} places tried, ${bad} wrong`); process.exit(bad?1:0);
