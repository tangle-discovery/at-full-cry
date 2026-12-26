// Is the gas path right? node analysis/even_beat/check_path.mjs
import {solve,stream,Jeff} from './cases.mjs'; import {path,stat,V} from '../breath.mjs'; const m=a=>stat(a).mean, f=(x,n=3)=>x.toFixed(n);
for(const mph of [3,20,47.3,80]){ const z=solve('four',mph),{t,k}=z, r=path(t,k), n=t.N, c=x=>Array(n).fill(x);
  console.log(`${mph} mph. Over a turn: into the fire ${f(m(r.mg),4)}, through the tubes ${f(m(r.mt),4)}, up the stack ${f(m(r.mst),4)} kg/s. Steam from boiler ${f(t.boil,4)}, out of nozzle ${f(t.Ms,4)}`);
  // steady pull must give the algebraic answer: impulse of the path solver put back through the closed form
  const s=path({...t,ms:c(t.Ms),J:c(t.Jm)},k), J=Jeff(k,t.Ms,m(s.mg)); console.log(`  steady pull: closed form wants ${f(J,2)} N, was given ${f(t.Jm,2)}; residual swing ${f(stat(s.mg).swing,4)} %`);
  // hand: everything as flow squared, jet as steam squared, no weight in the gas => gas follows steam exactly
  const kq={...k,coal:0,kA:k.kA+k.kB*Math.max(1,m(r.air))**-.2,kB:0}, a=t.ms.map(x=>x*x), J0=Jeff(kq,t.Ms,2*t.Ms)/t.Ms**2, q=path({...t,J:a.map(x=>x*J0)},kq,{inert:.02,stack:.02,vs:.05,vf:.05,h0:1e-5,turns:2}); console.log(`  all square laws, gas made nearly weightless: gas/steam ${f(m(q.mg)/t.Ms,4)}, by hand 2.0000`);
  // hand: loss by ripple alone. pull as given, steam steady: flow falls by about half the square of the ripple left in the flow
  if(mph>20){ const w=stat(r.mt).rms/100; console.log(`  ripple in tube flow ${f(100*w,2)} % rms: by hand costs ${f(50*w*w,3)} % of flow; jet impulse beaten/unbroken ${f(t.Jm/stream(t.Ms,t.hex,t.Tex,1,t.rpm,n,101325+m(r.ps)).Jm,4)}`); }
  for(const cells of [1,4,12]){ const x=path(t,k,{cells,h0:4e-5}); console.log(`  tubes in ${cells} lengths: air ${f(m(x.air),4)}, swing at smokebox ${f(-stat(x.ps).swing,0)} %, firebox ${f(-stat(x.pf).swing,0)} %, air ${f(stat(x.air).swing,1)} %`); } }
