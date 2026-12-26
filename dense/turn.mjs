// Poses of the moving nodes over a turn, in inches, engine frame:   node turn.mjs DEG CUTOFF|aARM [...]   (the valve gear builder's motion.mjs; same formulas as physics/ and MOTION.md)
import {Gear,reversed} from '../physics/valvegear.mjs'; import {K4S} from '../physics/params.mjs';
const PI=Math.PI, AX=40, all=[]; const a=process.argv.slice(2);
for(let i=0;i<a.length;i+=2){ const deg=+a[i], cut=a[i+1], out={deg,cut}, th=deg*PI/180;
 for(const [k,off] of [['_R',0],['_L',-PI/2]]){ const q=new Gear(K4S.gear), G=q.G, arm=cut[0]=='a'?+cut.slice(1):q.armForCutoff(+cut), t=th-off, w=((t%(2*PI))+2*PI)%(2*PI); q.reset(arm,0); for(let j=1;j<=40;j++) q.pose(w*j/40,arm); const p=q.pose(w,arm), cx=G.crank*Math.cos(t), cz=-G.crank*Math.sin(t), A=(x0,z0,x1,z1)=>Math.atan2(z1-z0,x1-x0), P=(n,x,z,r)=>{out[n+k]=[x,AX+z,r]};
  P('mainrod',p.wx,G.cylZ,A(cx,cz,p.wx,G.cylZ)); P('piston',p.wx,G.cylZ,0); P('siderod_front',cx,cz,0); P('siderod_rear',cx-14.5,cz,0); P('ecc_crank',0,0,-t); P('ecc_rod',p.ex,p.ez,A(p.ex,p.ez,G.trX+p.foot[0],G.trZ+p.foot[1])); P('link',G.trX,G.trZ,p.ph); P('radius_bar',p.D[0],p.D[1],A(p.D[0],p.D[1],p.T[0],p.T[1]));
  P('die',p.D[0],p.D[1],p.ph-p.u/G.bar); P('comb_lever',p.v+q.off,G.valveZ,-p.be); P('union_link',p.wx,G.cylZ,A(p.wx,G.cylZ,p.F[0],p.F[1])); const u=G.liftAt/G.bar, lx=p.D[0]+u*(p.T[0]-p.D[0]), lz=p.D[1]+u*(p.T[1]-p.D[1]); P('lift_link',p.P[0],p.P[1],A(p.P[0],p.P[1],lx,lz)+PI/2);
  P('valve',183.875+p.v,G.valveZ,0); if(k=='_R'){ const r=reversed(G,arm); out.arm=arm; out.u=p.u; out.reverse_shaft=[G.shaftX,AX+G.shaftZ,arm]; out.reach_rod=[r.reach[0],AX+r.reach[1],r.reachTurn]; out.reverse_nut=[r.nut[0],AX+r.nut[1],0]; out.spring_rod=[r.rod[0],AX+r.rod[1],r.rodTurn]; out.spring_k=r.k; } }
 all.push(out); }
console.log(JSON.stringify(all));
