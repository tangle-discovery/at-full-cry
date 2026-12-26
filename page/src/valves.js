// Setting the valves. Each side may stand wrong in three places: the return crank on its pin, the length of the eccentric rod, the length of the valve stem. The linkage of physics/ says where the valve then is; nothing here is drawn by hand.
import {Gear} from '../../physics/valvegear.mjs'; import V from '../../dense/valve_setting.json';
const PI=Math.PI, T=2*PI, RAD=PI/180, TRIAL=.05; // the ends of the lever and the throw of the return crank come from the gear itself
export const SHOP=V;
export class Setting{
  constructor(P){ this.base=new Gear(P); const G=this.G=this.base.G; this.fwd=this.base.armFor(G.uMax); this.aft=this.base.armFor(G.uBack??G.uMin); const CRANK=this.throw=G.ecc; // an inch at the pin of the return crank is 1/ecc of a radian
    const F=V.assumed.faults, one=q=>({crank:q.return_crank_deg*RAD*CRANK,rod:q.eccentric_rod_in,stem:q.stem_in}); this.f=[one(F.right),one(F.left)]; this.memo=new Map(); this.P=P; }
  gear(s){ const f=this.f[s], k=f.crank.toFixed(4)+'|'+f.rod.toFixed(4), G=this.G; if(!this.memo.has(k)){ if(this.memo.size>60) this.memo.clear(); const q=new Gear({...this.P,trX:G.trX,shaftX:G.shaftX,eccRod:G.eccRod+f.rod,eccAdv:f.crank/this.throw}); q.off=this.base.off; this.memo.set(k,q); } return this.memo.get(k); }
  at(s,th,arm){ const q=this.gear(s), keep=q.s; q.reset(arm,0); let v=0; for(let j=1;j<=24;j++) v=q.pose(th*j/24,arm).v; q.s=keep; return v+this.f[s].stem; }
  // how far each port stands open at its dead centre: front ahead, front in back gear, back ahead, back in back gear
  leads(s){ const L=this.G.lap; return [this.at(s,0,this.fwd)-L,this.at(s,0,this.aft)-L,-this.at(s,PI,this.fwd)-L,-this.at(s,PI,this.aft)-L]; }
  spread(s){ const l=this.leads(s); return Math.max(...l)-Math.min(...l); }
  // the best these three adjustments can do on this gear, found by trying: what "equal" can mean here. The stem moves front and back leads against each other, so it always halves them
  best(){ if(this.top) return this.top; const keep=this.f[0], G=this.G.lap, F=q=>{ this.f[0]={...q,stem:0}; const l=this.leads(0); q.stem=(Math.min(l[2],l[3])+Math.max(l[2],l[3])-Math.min(l[0],l[1])-Math.max(l[0],l[1]))/4; this.f[0]=q; return this.spread(0); }; let q={crank:0,rod:0,stem:0}, v=F(q); for(let h=.12;h>.004;h/=2) for(let go=1;go;){ go=0; for(const [k,d] of [['rod',h],['rod',-h],['crank',h],['crank',-h]]){ const n={...q,[k]:q[k]+d}; if(Math.abs(n[k])>.38) continue; const w=F(n); if(w<v-1e-5){ q=n; v=w; go=1; } } } this.f[0]=keep; return this.top={f:q,spread:v}; }
  get goal(){ return Math.max(.06,this.best().spread+.03); }
  // do the shop's own acts, made on the solids, reach that goal on the gear the page has now? They were done on one state of the gear; after a change to it they must be done again
  shopFits(){ return this.fits??=[0,1].every(s=>{ const keep=this.f[s]; const F=V.assumed.faults[['right','left'][s]]; this.f[s]={crank:F.return_crank_deg*RAD*this.throw,rod:F.eccentric_rod_in,stem:F.stem_in}; for(const q of Setting.acts(s)) if(!q.read) this.f[s][q.k]+=q.by; const ok=this.spread(s)<this.goal; this.f[s]=keep; return ok; }); }
  table(s,arm){ const q=this.gear(s), keep=q.s, t=q.table(arm,360).map(v=>v+this.f[s].stem); q.s=keep; return t; }
  // where in the turn each cylinder end lets its steam go, in degrees of the right crank, and the steps between
  beats(arm){ const eF=this.G.exhF??this.G.exh, eB=this.G.exhB??this.G.exh, o=[]; /* the two ends clear differently */ for(const s of [0,1]){ const t=this.table(s,arm); for(let i=0;i<360;i++){ const a=t[i], b=t[i+1], put=(x,end)=>o.push({deg:((i+x-s*90)%360+360)%360,side:s,end}); if(a>eF&&b<=eF) put((a-eF)/(a-b),0); if(a<-eB&&b>=-eB) put((-eB-a)/(b-a),1); } } o.sort((a,b)=>a.deg-b.deg); return {at:o,gaps:o.map((q,i)=>((o[(i+1)%o.length].deg-q.deg)%360+360)%360)}; }
  worst(arm){ return Math.max(...this.beats(arm).gaps.map(g=>Math.abs(g-90))); }
  // every act on one side after the first reading, as dense/valve_replay.json has them (tests/valves_unit.mjs compares): a change; for rod and crank first a trial of 1/20 in, read, taken back. After each the four leads are read again: at both dead centres, ahead and in back gear
  static acts(s){ const o=[], read=()=>{ for(const end of [0,1]) for(const arm of [0,1]) o.push({read:1,end,arm}); }; for(const q of Setting.steps(s)){ if(q.k!='stem'){ o.push({k:q.k,by:TRIAL,trial:1}); read(); o.push({k:q.k,by:q.by-TRIAL,now:q.by}); } else o.push({k:q.k,by:q.by,now:q.by}); read(); } return o; }
  // the changes the shop's rules asked for on this side, in their order
  static steps(s){ const N={'valve stem':'stem','eccentric rod':'rod','return crank':'crank'}, side=['right','left'][s]; return V.stages.filter(q=>q.side==side&&N[q.stage]).map(q=>({k:N[q.stage],by:q.change,say:q.do,leaf:q.leaf})); }
}
