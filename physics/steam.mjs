// Superheated steam by Callendar's equation (1900), the one the machine's own designers used.
//   v - b = R T/p - c(T),  c = c0 (373.15/T)^n,  u = n p (v-b) + B,  isentrope p (v-b)^(1+1/n) = const
// p follows explicitly from (m, U, V), so an indicator card can be integrated live. SI units.
export const R=461.5, n=10/3, g=1+1/n, b=0.001, c0=0.0263, B=1.9430e6;
export const c=T=>c0*Math.pow(373.15/T,n);
export const vOf=(p,T)=>R*T/p-c(T)+b;
export const uOf=(p,T)=>n*p*(vOf(p,T)-b)+B;
export const hOf=(p,T)=>uOf(p,T)+p*vOf(p,T);
export const pOf=(u,v)=>Math.max(500,(u-B)/(n*(v-b)));
export const TOf=(p,v)=>{let T=p*(v-b)/R; for(let i=0;i<3;i++) T=p*(v-b+c(T))/R; return T;};
const G1=(g-1)/g, RC=Math.pow(2/(g+1),g/(g-1)), GC=Math.sqrt(g)*Math.pow(2/(g+1),(g+1)/(2*(g-1)));
// mass flow per unit effective area, from (p1,v1) to p2 (<=p1)
export function flux(p1,v1,p2){ const r=p2/p1; if(r>=1) return 0;
  if(r<=RC) return GC*Math.sqrt(p1/v1);
  return Math.sqrt(2/G1*p1/v1*Math.max(0,Math.pow(r,2/g)-Math.pow(r,(g+1)/g))); }
// saturation line, 0.7 to 25 bar: fits to IAPWS-IF97, checked in validation/steam_check.py
export const Tsat=p=>{const y=Math.log10(p/1e5); return 372.754+y*(64.36+y*(12.857+y*(2.232+y*0.824)));};
export const psi=6894.757, inch=0.0254, lb=0.45359237, ATM=101325;
// Below the saturation line: water and steam in equilibrium. pg(v) = pressure of dry saturated steam of volume v, Rankine's power law through this file's own steam. Returns [p,T].
const vs=p=>vOf(p,Tsat(p)), ka=Math.log(vs(20e5)/vs(1e5))/Math.log(20), v1=vs(1e5), uf=p=>{const T=Tsat(p); return (4212+(T-373.15))*(T-273.15);}; export const hWater=T=>(4212+(T-373.15))*(T-273.15);
export function state(u,v){ const p=pOf(u,v), pg=1e5*Math.pow(v/v1,1/ka); if(p>=pg||pg<=500) return [p,TOf(p,v)];
  const f=q=>{const a=uf(q); return a+(v-b)/(vs(q)-b)*(uOf(q,Tsat(q))-a)-u;}; let q0=pg*.97,q1=pg,f0=f(q0),f1=f(q1); for(let i=0;i<12&&Math.abs(f1)>50;i++){ const q=Math.max(3000,q1-f1*(q1-q0)/(f1-f0)); q0=q1;f0=f1;q1=q;f1=f(q1); } return [q1,Tsat(q1)]; }
