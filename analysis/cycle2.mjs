// Runs physics/engine.mjs on the cases of analysis/cycle2.py and hands over what the second code may share: dimensions, stated coefficients, valve motion.
// stdin: [{name,cls,over,mph|rpm,cut,p,T,K,pOut,revs,N}]  stdout: the same list with P, gear, CAL, valve table (in, every 1/1440 turn), wrist zero and the engine's own answer.
import {readFileSync} from 'fs'; import {Engine,rpmOf} from '../physics/engine.mjs'; import {K4S,E6S,L1S,CAL} from '../physics/params.mjs'; import * as S from '../physics/steam.mjs';
const PI2=2*Math.PI, out=[];
for(const c of JSON.parse(readFileSync(0,'utf8'))){ c.K??=CAL.kPipe; // K4s: the engine's own pipe loss
  const P={...{K4S,E6S,L1S}[c.cls],...(c.over||{})}, e=new Engine(P,{...CAL,...(c.cal||{})}); e.setCutoff(c.cut);
  const rpm=c.rpm||rpmOf(c.mph,P.driver), o=e.cycle(rpm,{p:c.p,T:c.T,K:c.K,open:1},c.pOut??S.ATM,c.revs||20,c.N||1440), k=e.card=o.card;
  const G=e.gear.G, ends=[0,1,2,3].map(i=>{ const sg=i%2?-1:1, turn=k.map(r=>[(e.ang(i>>1,r[0])%PI2+PI2)%PI2,r[i+1]]); // crank angle of that side, pressure
    const v=turn.map(([a,p])=>[a,p,sg*e.valve(a,i>>1)]); return v; });
  out.push({...c,rpm,P,gear:G,cal:e.C,tab:Array.from(e.gear.table(e.arm,1440)),vol:{Af:e.Af,Ab:e.Ab,Vc:e.Vc,Vs:e.Vs,Ve:e.Ve,An:e.An,peri:e.peri},
    js:{ihp:o.ihp,steam:o.steamLbh,mean:o.mean,pe:o.pe,ps:o.ps,Tex:o.Tex,Tw:e.Tw,J:o.J,Qw:e.Qw,ends,chest:k.map(r=>r[5]),exh:k.map(r=>r[6]),th:k.map(r=>r[0])}}); }
process.stdout.write(JSON.stringify(out));
