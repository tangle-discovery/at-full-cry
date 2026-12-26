// The whole machine in time: fire, boiler, two cylinders, wheels on rail (or on the plant's rollers), fireman and engineer. SI inside.
import * as S from './steam.mjs'; import {Engine} from './engine.mjs'; import {gas,lost,losses,blast,geometry,COAL,hFeed} from './boiler.mjs'; import {ENGINE,CAL} from './params.mjs';
const {inch,psi,lb,ATM}=S;
export const SCOOP=15*lb;                      // assumed: a level No. 5 scoop of run-of-mine
export const FEED=8.8;                         // assumed: two injectors, together 70,000 lb/h; the plant fed 65,400 in its best run
const POP=1.1; // kg/s from one 3 1/2 in safety valve at 205 lb: Napier's rule, area = pi x 3.5 x .10 in lift x sin 45, W = A p / 70 lb/s. The lift is assumed.
export const ASSUME={ water0:15800, waterFull:17600, crownWater:12900, bedRef:900, bedThin:260, Jw:1.02e4, clean:1, trainT:700e3 };
export class Loco{
  constructor(P=ENGINE,C=CAL,A=ASSUME){ this.P=P;this.C={...C};this.C0=C;this.A=A; this.X=geometry(P); this.e=new Engine(P,C); this.R=P.driver*inch/2; this.N=P.onDrivers*4.4482; this.Me=(P.weight+P.tender)*lb;
    Object.assign(this,{t:0,p:P.pBoiler*psi+ATM,M:A.water0,B:850,green:0,clinker:0,Tsh:S.Tsat(P.pBoiler*psi+ATM)+90,v:0,om:0,throttle:0,cut:80,reverse:1,brake:0,sand:0,mu0:.27,inj:0,blower:0,damper:1,door:0,grade:0,
      train:A.trainT,mode:'plant',setV:21,Jf:0,msf:0,mbf:0,coalUsed:0,waterUsed:0,g:0,events:[],crownT:470,priming:0,dead:null,slip:0,steamOut:0,smoke:0,shov:0,ihp:0,safety:0,draft:0,ma:.3,oilAge:0,auto:0}); this.gasAcc=1; this.r=gas(P,C,this.X,1,.1,.05,this.p); this.L=losses(C,this.X,this.r,1); this.load=0; this.e.setCutoff(80); this.cutSet=80; this.revI=0;this.W0=0;this.t0=0; this.dirt=1; this.pull=0; this.Wl=0; this.still=0; }
  // coupled to a train and at rest: throttle shut, cylinder cocks open, nothing turning
  stand(){ this.v=this.om=this.throttle=this.brake=this.slip=this.F=this.load=this.pull=this.ihp=this.Jf=this.msf=this.mbf=0; this.setCut(80); this.e.rest(); this.trace=[]; this.traceI=0; this.Jh?.fill(0); this.W0=this.Wl=this.e.W; this.t0=this.t; this.revI=Math.floor(this.e.th/(2*Math.PI)); }
  say(k,x){ this.events.push({t:this.t,k,...x}); if(this.events.length>200) this.events.shift(); }
  shovel(n=1){ this.B+=SCOOP*n; this.green+=SCOOP*n; this.door=.9; this.shov+=n; this.coalUsed+=SCOOP*n; this.say('shovel'); }
  // in back gear the die would leave the printed slot of the link past 6.77 in up, which is 74 per cent here
  setCut(c){ if(this.reverse<0) c=Math.min(c,this.P.backCut||74); if(Math.abs(c-this.cutSet)>.4){ this.cutSet=c; this.e.setCutoff(Math.max(9,Math.min(82,c))); } }
  // back on the rollers, already turning, as the plant would have her
  onPlant(mph=this.P.startMph||47.3){ this.mode='plant'; this.gearTo(1); this.e.rest(this.p*.8); this.trace=[]; this.setV=this.v=mph/2.237; this.om=this.v/this.R; this.throttle=1; this.brake=0; this.setCut(45); this.W0=this.Wl=this.e.W; this.t0=this.t; }
  // the reverse: forward 1, back -1. Angles are counted in the direction the gear drives, so the wheel stays put and the count changes sign
  gearTo(d){ if(d==this.reverse) return; this.reverse=d; this.e.hand=d; this.e.th=-this.e.th; this.revI=Math.floor(this.e.th/(2*Math.PI)); this.W0=this.e.W; this.t0=this.t; this.trace=[]; if(d<0) this.setCut(this.cutSet); }
  // fire and boiler, ~20 Hz: slow parts of the loop, fed by the averaged blast
  fire(dt){ const {P,C,X,A}=this, bed=Math.pow(Math.max(.05,this.B)/A.bedRef,.8)*(1+3*this.clinker);
    const bl=this.blower*900+3, J=this.Jf+this.blower*650, ms=this.msf+this.blower*.35;
    const lamB=C.lambdaMin+2.6*Math.exp(-((this.B/A.bedThin)**2))+this.door*.15;       // a thin fire lets air through unburnt; an open door lets it over the top
    const alive=Math.min(1,this.B/60), deep=Math.max(0,Math.min(1,(this.B/A.bedRef-1.5)/1.2)), rich=1-.4*deep; // a deep bed turns its carbon dioxide back to monoxide: the same air, up to 40 % less heat (assumed; producer gas is the limit)
    const step=ma=>{ const burn=ma/(COAL.AFR*lamB)*alive, g=burn/X.Ag*737.3, ca=lost(C,g); return gas(P,C,X,ma,burn/(1-ca)+1e-5,Math.max(.05,this.msf),this.p,{dirt:this.dirt,rich}); };
    let lo=.02,hi=20,r=this.r; for(let i=0;i<9;i++){ const ma=(lo+hi)/2; r=step(ma); const pull=J>30?blast(C,X,J,ms+.05,r.mg,r.Tsb,390)+12:14; if(pull>losses(C,X,r,ma,bed).total/this.damper**2) lo=ma; else hi=ma; }
    const k=1-Math.exp(-dt/2.5), mix=(a,b)=>a+(b-a)*k; this.ma=mix(this.ma,lo); r=step(this.ma); this.r=r; this.L=losses(C,X,r,this.ma,bed); this.draft=this.L.total/249.09;
    if(this.draft>20) this.B-=this.B*Math.min(.05,.002*(this.draft-20))*dt; // the blast lifts the bed off the bars (rate assumed)
    const cool=Math.min(.6,this.green/350); this.Q=mix(this.Q??r.Q,r.Q*(1-cool)); this.Tf=mix(this.Tf??r.Tg,r.Tg*(1-.35*cool)); this.Tsb=mix(this.Tsb??r.Tsb,r.Tsb);
    this.Tsh=mix(this.Tsh,Math.max(S.Tsat(this.p)+2,this.msf>.1?Math.min(r.Tsh,900):Math.min(this.Tf*.55,820)));
    const used=r.burn/(1-r.carry)*dt; this.B=Math.max(0,this.B-used); this.green=Math.max(0,this.green-this.green*dt/(9+this.green/20)); this.g=used/dt/X.Ag*737.3; this.spark=r.carry*r.burn; this.clinker=Math.min(1,this.clinker+used*(3.5e-6+4e-4*deep)); if(this.clinker>.1&&!this.w2){this.w2=1;this.say('clinker');} // a bed starved of air melts its own ash (rate assumed)
    this.smoke=Math.min(1,this.green/45*(1-Math.min(.6,this.ma/14)))+.08; this.door=Math.max(0,this.door-dt*1.1);
    // boiler heat balance: pressure is the temperature of 16 tonnes of water
    const Ts=S.Tsat(this.p), hf=hFeed(70), hg=S.hOf(this.p,Ts), feed=this.inj*FEED; { const q=(this.p-ATM)/psi-P.pBoiler, n=this.safety|0; this.safety=q>1+2*n&&n<3?n+1:n&&q<2*n-5?n-1:n; } const pop=this.safety*POP*this.p/(220*psi), // three pops set 2 lb apart
      out=this.mbf+pop+this.blower*.35+.05;
    const dTdp=(S.Tsat(this.p+1e4)-S.Tsat(this.p-1e4))/2e4, hl=4300*(Ts-273.15), cap=(this.M*4500+9e6)*dTdp; this.p+=(this.Q-out*(hg-hl)-feed*(hl-hf))*dt/cap; this.p=Math.max(ATM*1.02,this.p);
    this.M+=(feed-out)*dt; this.waterUsed+=feed*dt; this.steamOut=out;
    // swelling: the glass reads high while steaming hard, and drops when the throttle shuts
    this.level=this.M+130*Math.min(9,this.mbf); this.glass=(this.level-A.crownWater-500)/(A.waterFull-A.crownWater-500);
    this.priming=Math.max(0,Math.min(1,(this.level-A.waterFull)/700));
    if(this.level<A.crownWater){ const bare=Math.min(1,(A.crownWater-this.level)/500); this.crownT+=(Math.min(this.Tf*.72,1250)-this.crownT)*bare*dt/45; if(this.crownT>620&&!this.w1){this.w1=1;this.say('crown bare');} } else { if(this.crownT>850&&!this.dead) this.break('water on a red crown sheet'); this.crownT+=(Ts+20-this.crownT)*dt/6; this.w1=0; }
    if(this.crownT>975&&!this.dead) this.break('crown sheet'); }
  break(why){ this.dead=why; this.say('broken',{why}); if(/crown/.test(why)){this.p=ATM*1.05;this.throttle=0;this.B=0;this.ihp=this.msf=this.mbf=this.Jf=0;} }
  adhesion(vs,v){ const a=Math.abs(vs), peak=this.mu0*(this.sand?1.35:1)/(1+.0085*Math.abs(v)*2.237*.45), c=a/(.012*(Math.abs(v)+.8)); return Math.sign(vs)*peak*(c/(1+c*c/4))*(c<2?1:(1/(1+.05*(a-.024*(Math.abs(v)+.8))))*(1+c*c/4)/c*1); }
  resist(){ const V=Math.abs(this.v)*2.237, eng=(this.Me/907.2)*(5.4+.0034*V*V*.6)+0, tr=this.train/907.2*(4+.03*V+.0012*V*V); // lb: engine machine and air resistance; Davis-form cars
    return (eng+tr)*4.448*Math.sign(this.v||1)*Math.min(1,Math.abs(this.v)*4)+(this.Me+this.train)*9.81*this.grade/100; }
  // mechanical step, dt up to about 1 ms
  mech(dt){ const e=this.e, T0=this.dead?.length?0:1; const s=this.sup||(this.sup={}); s.p=this.p;s.T=this.Tsh;s.K=this.C.kPipe+this.C.kChest;s.open=T0*Math.pow(this.throttle,1.6)*1.0; if(this.priming>0) s.T=Math.max(S.Tsat(this.p)+2,this.Tsh-250*this.priming);
    e.cocks=this.mode=='road'&&this.throttle<.02&&Math.abs(this.v)<.5;
    e.iron||=[...e.Tw]; const mi=e.step(dt,this.om*this.reverse,s,ATM-this.draft*249); let T=e.torque()*this.reverse*(e.dir||1); this.T=T;
    const friction=.045*Math.abs(T)+900*Math.min(1,Math.abs(this.om)*3); const vs=this.om*this.R-this.v, bF=this.brake*this.N*.55*.18*Math.min(1,Math.abs(this.om)*2);
    // implicit in the creep so the rail contact stays stable
    const f=this.adhesion(vs,this.v)*this.N, h=1e-4, k=(this.adhesion(vs+h,this.v)*this.N-f)/h, Kp=Math.max(0,k), I=this.A.Jw; const Tnet=T-Math.sign(this.om)*(friction+bF*this.R)-f*this.R;
    let dom=Tnet*dt/(I+Kp*this.R*this.R*dt); if(Math.abs(this.om)<.02&&Math.abs(T-f*this.R)<friction+bF*this.R) dom=-this.om; this.om+=dom; const F=f+Kp*dom*this.R; this.F=F;
    if(this.mode=='plant'){ this.load=F; this.v+=((this.setV-this.v)*2.2)*dt; if(this.v<.01&&this.setV==0) this.v=0; } else { const m=(this.Me+this.train)*1.05, br=this.brake*(this.Me+this.train)*1.15; const net=F-this.resist()-(Math.abs(this.v)>.02?br*Math.sign(this.v):0); if(Math.abs(this.v)<.02&&Math.abs(F-(this.Me+this.train)*9.81*this.grade/100)<this.resist0()+br) this.v=0; else this.v+=net/m*dt; }
    { const own=this.mode=='plant'?0:this.Me/907.2*4.448, D=this.mode=='plant'?F:Math.abs(this.v)<.02?Math.sign(F)*Math.max(0,Math.abs(F)-14*own):F-(5.4+.002*(this.v*2.237)**2)*own*Math.sign(this.v); this.pull+=(D-this.pull)*(1-Math.exp(-dt/.35)); } // what the drawbar feels: the rail's push less what the engine itself takes
    this.still=Math.abs(this.om)<.01?this.still+dt:0; if(this.still>1.5&&this.trace?.length){ const p=this.trace[this.traceI]; this.trace=[]; if(p) this.trace[this.traceI]=p; }
    { const i=((e.th/(2*Math.PI))%1+1)%1*240|0, tr=this.trace||(this.trace=[]); tr[this.traceI=i]=[(e.c[0].V-e.Vc)/(e.Af*e.L),e.c[0].p,e.c[1].p,e.J]; const J=this.Jh||(this.Jh=new Float32Array(64)); this.Jt=(this.Jt||0)+dt; while(this.Jt>5e-4){ this.Jt-=5e-4; J[this.Ji=((this.Ji||0)+1)%64]=e.J; } } // the indicator pencil, and the last 32 ms of blast
    this.slip=this.om*this.R-this.v; const q=1-Math.exp(-dt/.35); this.Jf+=(e.J-this.Jf)*q; this.msf+=(mi-this.msf)*q; this.mbf=this.msf;
    if(this.priming>.35&&Math.abs(this.om)>6&&!this.dead){ this.waterHammer=(this.waterHammer||0)+dt*this.priming*Math.abs(this.om)/25; if(this.waterHammer>4) this.break('cylinder head, water carried over'); } }
  resist0(){ return ((this.Me+this.train)/907.2)*14*4.448; }
  fireman(){ const A=this.A, want=A.bedRef*(.55+.45*Math.min(1,this.msf/7)); if(this.B+this.green*.2<want&&this.t-(this.lastS||-9)>(this.mode=='plant'?4.4:6.5)){ this.shovel(); this.lastS=this.t; } this.inj+=(Math.max(0,Math.min(1,this.steamOut/FEED+(A.water0-this.M)/900))-this.inj)*.05; const ps=(this.p-ATM)/psi; this.blower=this.throttle<.05&&ps<this.P.pBoiler-5?.4:0; this.damper+=(Math.max(.72,Math.min(1,1-(ps-this.P.pBoiler+4)/12))-this.damper)*.03; } // he holds her just under the pops with the ashpan damper
  advance(dt){ if(dt<=0) return; const w=Math.abs(this.om), hs=Math.min(1e-3,w>1?.012/w:1e-3), n=Math.max(1,Math.ceil(dt/hs)), h=dt/n; for(let i=0;i<n;i++) this.mech(h); this.t+=dt; this.gasAcc+=dt; if(this.gasAcc>.05){ this.fire(this.gasAcc); if(this.auto) this.fireman(); this.gasAcc=0; }
    const rv=Math.floor(this.e.th/(2*Math.PI)); if(rv!=this.revI){ const tt=this.t-this.t0; if(tt>.02&&tt<3){ this.ihp=(this.e.W-this.W0)/tt/745.7; } this.W0=this.e.W; this.t0=this.t; this.revI=rv; }
    if(this.t-this.t0>=(this.om?Math.min(3,1.3*2*Math.PI/Math.abs(this.om)):0)){ this.ihp+=((this.e.W-this.Wl)/dt/745.7-this.ihp)*(1-Math.exp(-dt/.5)); if(Math.abs(this.ihp)<1) this.ihp=0; } this.Wl=this.e.W; }
}
