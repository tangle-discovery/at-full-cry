// Are the published comparisons made at a periodic state? Same runs as validation/e6s_engine.mjs (6 turns from 440 K walls), then with the walls settled.
// node validation/outsider/warmup.mjs [turns=6,300]
import {Engine} from '../../physics/engine.mjs'; import {E6S,CAL} from '../../physics/params.mjs'; import * as S from '../../physics/steam.mjs'; import {csv} from '../e6s_engine.mjs';
const list=(process.argv[2]||'6,300').split(',').map(Number), runs=csv('E6s_bulletin27_runs.csv').filter(r=>r.superheat_F&&r.ihp); const st=x=>{const m=x.reduce((s,v)=>s+v,0)/x.length; return `${(100*m).toFixed(1)} +/- ${(100*Math.sqrt(x.reduce((s,v)=>s+(v-m)**2,0)/x.length)).toFixed(1)} %`;};
const N=720, out={}; for(const n of list){ const a=[],b=[],lo=[],hi=[]; let dT=0; for(const r of runs){ const e=new Engine(E6S,CAL); e.setCutoff(r.cutoff_pct); const p=((r.branch_pipe_psig||r.boiler_psig-6)+14.4)*S.psi, sup={p,T:S.Tsat(p)+r.superheat_F/1.8,K:900,open:1};
    if(n>6){ // settle the walls: jump each by its own drift until a turn leaves it where it was
      const om=r.rpm*2*Math.PI/60, dt=2*Math.PI/om/N; for(let i=0;i<3*N;i++) e.step(dt,om,sup); for(let k=0;k<n/6;k++){ const t=[...e.Tw]; for(let i=0;i<N;i++) e.step(dt,om,sup); e.Tw=e.Tw.map((v,i)=>v+(v-t[i])*8); for(let i=0;i<N;i++) e.step(dt,om,sup); } }
    const t0=[...e.Tw], o=e.cycle(r.rpm,sup,S.ATM,n>6?3:6,N); dT=Math.max(dT,...e.Tw.map((v,i)=>Math.abs(v-t0[i])/(n>6?3:6))); const x=o.ihp/r.ihp-1; a.push(x); if(r.steam_to_engines_lb_h){ const y=o.steamLbh/r.steam_to_engines_lb_h-1; b.push(y); (r.cutoff_pct<30?lo:hi).push(y); } }
  console.log(`${n} turns: ihp ${st(a)} | steam ${st(b)} | steam below 30 % cut-off ${st(lo)}, above ${st(hi)} | walls still moving ${dT.toFixed(2)} K a turn`); }
