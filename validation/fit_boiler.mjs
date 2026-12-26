// Fits the gas-side constants to the L1s curves of Bulletin 28 (Railway Mechanical Engineer, June 1917, figs 1, 2, 5), and to the measured gas flow of eight L1s runs (Vincent, January 1938, group B4). Nothing else.
// The K4s runs are NOT read here. Values are read from the published smooth curves (reading error about 3 %).
import {gas,losses,geometry,COAL,hFeed} from '../physics/boiler.mjs'; import {L1S,CAL} from '../physics/params.mjs'; import * as S from '../physics/steam.mjs';
export const L1=[ // G, front, back, firebox, ashpan (in water), T firebox, T smokebox, superheat (F), lb equivalent evaporation per lb dry coal
 [20,1.0,.8,.35,.12,1580,370,55,11.5],[40,3.5,2.4,.95,.4,1950,420,105,10.8],[60,5.9,4.05,1.4,.55,2180,455,140,10.15],[80,8.3,5.6,1.8,.7,2350,485,165,9.5],
 [100,10.5,7.1,2.2,.8,2480,510,183,8.8],[120,12.7,8.6,2.6,.88,2555,525,198,8.15],[140,14.5,9.9,2.95,.92,2605,538,200,7.5],[170,17.2,11.9,3.45,.95,2640,548,200,6.55]];
// lb of gas per sq ft of grate an hour, a smooth line through tests 3923-3931
export const GAS=G=>{const t=[[40,500],[60,695],[80,915],[100,1050],[120,1150],[140,1275],[170,1370]]; let i=0; while(i<t.length-2&&G>t[i+1][0]) i++; const [a,b]=[t[i],t[i+1]]; return a[1]+(G-a[0])/(b[0]-a[0])*(b[1]-a[1]);};
const X=geometry(L1S), pB=218*S.psi, F=T=>(T-273.15)*1.8+32;
export function at(C,G,D){ const mc=G*L1S.grate*S.lb/3600; let ms=mc*7,r,L,ma; for(let k=0;k<4;k++){ let lo=.3,hi=40; for(let i=0;i<22;i++){ ma=(lo+hi)/2; r=gas(L1S,C,X,ma,mc,ms,pB); L=losses(C,X,r,ma); if(L.total>D*249.09) hi=ma; else lo=ma; }
    ms=r.Q/(S.hOf(pB,r.Tsat)-hFeed(65)); }
  const k=1/249.09, ev=ms*(S.hOf(pB,r.Tsh)-hFeed(65))/2.257e6/mc; return {G,gas:r.mg/L1S.grate*3600/S.lb,ma,lam:r.lam,carry:r.carry,back:(L.total-L.front)*k,fire:(L.ash+L.grate)*k,ash:L.ash*k,Tf:F(r.Tg),Ts:F(r.Tsb),sh:(r.Tsh-r.Tsat)*1.8,ev,ms}; }
const keys=['spark','sparkN','lambdaMin','kTube','kSh','epsF','kGrate','kFront','kLoss','kAsh'];
export function cost(C){ let e=0; for(const [G,f,b,fb,a,Tf,Ts,sh,ev] of L1){ const o=at(C,G,f); const q=(x,y,s)=>((x-y)/s)**2;
    if(G>=40) e+=q(o.gas,GAS(G),.025*GAS(G)) /* steam per lb of gas is the steadiest thing the plant measured: 43.8 within a few per cent over nineteen runs */; e+=q(o.back,b,.06*b+.1)+q(o.fire,fb,.1*fb+.1)+q(o.ash,a,.15*a+.05)+q(o.Tf,Tf,120)/* one pyrometer in a flame */+q(o.Ts,Ts,15)+q(o.sh,sh,8)+q(o.ev,ev,.2); } return e+20*Math.max(0,1.02-C.lambdaMin)**2*1e4+20*Math.max(0,C.epsF-1)**2*1e2; }
// node validation/fit_boiler.mjs [seed] | --show
if(process.argv[1]?.endsWith('fit_boiler.mjs')){ const t0=Date.now(); let C={...CAL};
  const mk=v=>{const o={...CAL}; keys.forEach((k,i)=>o[k]=CAL[k]*Math.exp(v[i])); return o;}, f=v=>cost(mk(v)); const n=keys.length;
  if(!process.argv.includes('--show')){ let s=[keys.map((_,i)=>.35*Math.sin(+(process.argv[2]||0)*(i*7.3+1.1)))]; for(let i=0;i<n;i++){const v=[...s[0]]; v[i]+=.25; s.push(v);} s=s.map(v=>[f(v),v]);
    for(let it=0;it<1500&&Date.now()-t0<50000;it++){ s.sort((a,b)=>a[0]-b[0]); const c=Array(n).fill(0); for(let i=0;i<n;i++) for(let j=0;j<n;j++) c[j]+=s[i][1][j]/n; const w=s[n], pt=a=>c.map((x,j)=>x+a*(w[1][j]-x)), T=a=>{const v=pt(a);return [f(v),v];};
      let r=T(-1); if(r[0]<s[0][0]){const e=T(-2); s[n]=e[0]<r[0]?e:r;} else if(r[0]<s[n-1][0]) s[n]=r; else {const k=T(.5); if(k[0]<w[0]) s[n]=k; else for(let i=1;i<=n;i++){const v=s[i][1].map((x,j)=>(x+s[0][1][j])/2); s[i]=[f(v),v];}} }
    s.sort((a,b)=>a[0]-b[0]); C=mk(s[0][1]); }
  console.log('cost',cost(C).toFixed(1),keys.map(k=>`${k}:${C[k].toPrecision(3)}`).join(', '));
  for(const r of L1){const o=at(C,r[0],r[1]); console.log(Object.entries(o).map(([k,v])=>k+' '+v.toFixed(2)).join(' '),' | meas',r.slice(2).join(' '));} }
