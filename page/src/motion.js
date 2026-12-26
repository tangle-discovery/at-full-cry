// Every moving piece of the running gear from the linkage itself. No globals: the page, the film and any test give it the nodes and one state.
import {Gear,reversed} from '../../physics/valvegear.mjs';
const I=.0254, PI=Math.PI, AX=40*I, ang=(x0,z0,x1,z1)=>Math.atan2(z1-z0,x1-x0);
export class Motion{
  constructor(N,gear){ this.N=N; this.sides=[{s:'R',gear:new Gear(gear),off:0},{s:'L',gear:new Gear(gear),off:-PI/2}]; this.G=this.sides[0].gear.G; this.knuckle=14.5; this.mid=183.875; this.gear=gear; this.stand(N); }
  // where the pack stands the pieces at rest (crank on front centre, reverse shaft as it lies) tells the two lengths no table here has
  stand(N){ this.N=N; const r=n=>N[n]?.userData?.rest, a=N.reverse_shaft?.userData?.turn; if(r('siderod_front_R')!==undefined&&r('siderod_rear_R')!==undefined) this.knuckle=+((r('siderod_front_R')-r('siderod_rear_R'))/I).toFixed(3); if(r('valve_R')!==undefined&&a!==undefined){ const g=new Gear(this.gear); g.reset(a,0); this.mid=+(r('valve_R')/I-g.pose(0,a).v).toFixed(3); this.read=1; } }
  // th: right crank from front centre, radians, growing as she runs ahead. dist: metres run. arm: angle of the reverse shaft's lifting arm (engine.arm). valveOff: [right, left] inches a valve has been pushed out of place
  set({th=0,dist=0,arm=0,valveOff=null}){ const {N,G}=this, put=(n,x,z,a)=>{ const o=N[n]; if(o){ o.position.x=x*I; o.position.y=AX+z*I; o.rotation.z=a; } };
    for(const n of ['wheels_drv1','wheels_drv2','wheels_drv3']) if(N[n]) N[n].rotation.z=-th; for(const [n,r] of [['wheels_trk1',18],['wheels_trk2',18],['wheels_trl',25],['wheels_tnd1',18],['wheels_tnd2',18],['wheels_tnd3',18],['wheels_tnd4',18]]) if(N[n]) N[n].rotation.z=-dist/(r*I);
    for(const q of this.sides){ const t=th-q.off, k='_'+q.s, a=((t%(2*PI))+2*PI)%(2*PI), g=q.gear; if(q.last===undefined||Math.abs(a-q.last)>.5||q.arm===undefined||Math.abs(arm-q.arm)>.12){ g.reset(arm,0); for(let i=1;i<=8;i++) g.pose(a*i/8,arm); } q.last=a; q.arm=arm; const p=q.p=g.pose(a,arm), cx=q.cx=G.crank*Math.cos(t), cz=q.cz=-G.crank*Math.sin(t);
      put('mainrod'+k,p.wx,G.cylZ,ang(cx,cz,p.wx,G.cylZ)); put('piston'+k,p.wx,G.cylZ,0); put('siderod_front'+k,cx,cz,0); put('siderod_rear'+k,cx-this.knuckle,cz,0);
      put('ecc_crank'+k,0,0,-t-(g.G.eccAdv||0)); put('ecc_rod'+k,p.ex,p.ez,ang(p.ex,p.ez,G.trX+p.foot[0],G.trZ+p.foot[1])); put('link'+k,G.trX,G.trZ,p.ph); put('radius_bar'+k,p.D[0],p.D[1],ang(p.D[0],p.D[1],p.T[0],p.T[1]));
      put('die'+k,p.D[0],p.D[1],p.ph-p.u/G.bar); put('comb_lever'+k,p.v+g.off,G.valveZ,-p.be); put('union_link'+k,p.wx,G.cylZ,ang(p.wx,G.cylZ,p.F[0],p.F[1])); const u=G.liftAt/G.bar, lx=p.D[0]+u*(p.T[0]-p.D[0]), lz=p.D[1]+u*(p.T[1]-p.D[1]); put('lift_link'+k,p.P[0],p.P[1],ang(p.P[0],p.P[1],lx,lz)+PI/2); put('lift_arm'+k,G.shaftX,G.shaftZ,arm);
      if(N['valve'+k]) N['valve'+k].position.x=(this.mid+p.v+(valveOff?.[q.s=='R'?0:1]||0))*I; }
    // from the reverse shaft back to the cab: dense/MOTION.md
    const set=(n,x,z,a)=>{ const o=N[n]; if(o){ o.position.x=x*I; o.position.y=z*I; o.rotation.z=a; } }; if(N.reverse_shaft) N.reverse_shaft.rotation.z=arm; const rv=reversed(G,arm);
    set('reach_rod',rv.reach[0],40+rv.reach[1],rv.reachTurn); set('spring_rod',rv.rod[0],40+rv.rod[1],rv.rodTurn); if(N.counter_spring) N.counter_spring.scale.x=rv.k; // the coils hang from the deck and change length with the follower under them
    set('reverse_nut',rv.nut[0],40+rv.nut[1],0); this.nut=rv.nut[0]; if(N.cab_reverse) N.cab_reverse.rotation.z=2*PI*(rv.nut[0]+224.2); } // a screw of one inch lead, assumed
}
