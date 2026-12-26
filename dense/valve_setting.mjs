// The valve gear of one side with given faults, for valve_setting.py.   Reads one JSON line {rod, adv, th, arm} and answers one line.
// rod: length of the eccentric rod, in. adv: how far the return crank stands from its place, rad. th: crank of this side, rad. arm: reverse shaft, rad.
import readline from 'node:readline'; import {Gear} from '../physics/valvegear.mjs'; import {K4S} from '../physics/params.mjs';
const right=new Gear(K4S.gear), R=right.G, PI=Math.PI, memo=new Map();          // the engine as designed: gives the fixed places of link and shaft
const gear=(rod,adv)=>{ const k=rod+'|'+adv; if(!memo.has(k)){ const q=new Gear({...K4S.gear,trX:R.trX,shaftX:R.shaftX,eccRod:rod,eccAdv:adv}); q.off=right.off; memo.set(k,q); } return memo.get(k); };
for await(const line of readline.createInterface({input:process.stdin})){ const a=JSON.parse(line);
  if(a.ask==='arms'){ console.log(JSON.stringify({forward:right.armFor(R.uMax),back:right.armFor(R.uBack),ecc:R.ecc,rod:R.eccRod,cut:Object.fromEntries((a.cut||[]).map(c=>[c,right.armForCutoff(c)]))})); continue; }
  const q=gear(a.rod,a.adv), w=((a.th%(2*PI))+2*PI)%(2*PI); q.reset(a.arm,0); for(let j=1;j<=40;j++) q.pose(w*j/40,a.arm); const p=q.pose(w,a.arm); 
  if(!a.nodes){ console.log(JSON.stringify({v:p.v,wx:p.wx})); continue; }
  // the places of the moving nodes of this side, formulas of turn.mjs, for the gear as it stands at this moment, wrong or right: {node:[x,z,turn]}, inches, engine frame
  const G=q.G, AX=40, t=a.th, cx=G.crank*Math.cos(t), cz=-G.crank*Math.sin(t), A=(x0,z0,x1,z1)=>Math.atan2(z1-z0,x1-x0), n={}, P=(k,x,z,r)=>{n[k]=[+x.toFixed(4),+(AX+z).toFixed(4),+r.toFixed(6)]}, lag=a.lag||0, wx=p.wx+lag;
  const q0=gear(R.eccRod,0); q0.reset(a.arm,0); for(let j=1;j<=40;j++) q0.pose(w*j/40,a.arm); const p0=q0.pose(w,a.arm), swing=A(0,0,p.ex,p.ez)-A(0,0,p0.ex,p0.ez);          // how far the return crank is turned from its drawn place
  P('mainrod',wx,G.cylZ,A(cx,cz,wx,G.cylZ)); P('piston',wx,G.cylZ,0); P('siderod_front',cx,cz,0); P('siderod_rear',cx-14.5,cz,0); P('ecc_crank',0,0,-t+Math.atan2(Math.sin(swing),Math.cos(swing))); P('ecc_rod',p.ex,p.ez,A(p.ex,p.ez,G.trX+p.foot[0],G.trZ+p.foot[1])); P('link',G.trX,G.trZ,p.ph); P('radius_bar',p.D[0],p.D[1],A(p.D[0],p.D[1],p.T[0],p.T[1]));
  P('die',p.D[0],p.D[1],p.ph-p.u/G.bar); P('comb_lever',p.v+q.off,G.valveZ,-p.be); P('union_link',p.wx,G.cylZ,A(p.wx,G.cylZ,p.F[0],p.F[1])); const u=G.liftAt/G.bar, lx=p.D[0]+u*(p.T[0]-p.D[0]), lz=p.D[1]+u*(p.T[1]-p.D[1]); P('lift_link',p.P[0],p.P[1],A(p.P[0],p.P[1],lx,lz)+PI/2); P('valve',183.875+p.v,G.valveZ,0);
  console.log(JSON.stringify({v:p.v,wx:p.wx,nodes:n})); }
