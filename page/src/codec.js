// One model, both directions: an adaptive binary range coder and, on top of it, closed triangle solids and placements. The packer runs it with enc=true, the page with enc=false.
import {clock,drain} from './slice.js';
export class Coder{
  constructor(buf){ this.enc=!buf; this.r=0xffffffff; this.low=0; this.code=0; this.b=buf||new Uint8Array(1<<16); this.p=0; if(buf){ for(let i=0;i<4;i++) this.code=(this.code*256+(buf[this.p++]|0)); } }
  static model(n){ return new Uint16Array(n).fill(32768); }
  put(x){ if(this.p>=this.b.length){ const n=new Uint8Array(this.b.length*2); n.set(this.b); this.b=n; } this.b[this.p++]=x; }
  carry(){ let i=this.p-1; while(i>=0&&this.b[i]==255) this.b[i--]=0; if(i>=0) this.b[i]++; }
  // m[i]: chance of a 0 in 1/65536; two speeds of learning in one: the pair m[i], m[i+1] would cost memory, one speed that slows down is enough
  bit(m,i,v){ const p=m[i], bound=Math.floor(this.r/65536)*(p<64?64:p>65472?65472:p); let b;
    if(this.enc){ b=v; if(b){ this.low+=bound; if(this.low>=4294967296){ this.low-=4294967296; this.carry(); } this.r-=bound; } else this.r=bound; }
    else if(this.code<bound){ b=0; this.r=bound; } else { b=1; this.code-=bound; this.r-=bound; }
    m[i]=b?p-(p>>5):p+((65535-p)>>5);
    while(this.r<16777216){ this.r=this.r*256; if(this.enc){ this.put(Math.floor(this.low/16777216)); this.low=(this.low%16777216)*256; } else this.code=(this.code*256+(this.b[this.p++]|0)); }
    return b; }
  raw(n,v){ let o=0; for(let i=n-1;i>=0;i--){ const h=Math.floor(this.r/2); let b; if(this.enc){ b=Math.floor(v/2**i)%2; if(b){ this.low+=h; if(this.low>=4294967296){ this.low-=4294967296; this.carry(); } this.r-=h; } else this.r=h; } else if(this.code<h){ b=0; this.r=h; } else { b=1; this.code-=h; this.r-=h; } o=o*2+b; while(this.r<16777216){ this.r*=256; if(this.enc){ this.put(Math.floor(this.low/16777216)); this.low=(this.low%16777216)*256; } else this.code=(this.code*256+(this.b[this.p++]|0)); } } return o; }
  // whole number >=0: its length in bits by a learned tree, the top two bits below the first learned, the rest plain
  num(m,o,v){ let n=0; if(this.enc) n=v?32-Math.clz32(v):0; let k=1; { let x=0; for(let i=4;i>=0;i--){ const b=this.bit(m,o+k,this.enc?(n>>i)&1:0); k=k*2+b; x=x*2+b; } n=x; } if(n<2) return n; let r=1, left=n-1; const c=o+32+n*6; { const b=this.bit(m,c,this.enc?(v>>(left-1))&1:0); r=2+b; left--; if(left>0){ const d=this.bit(m,c+1+b,this.enc?(v>>(left-1))&1:0); r=r*2+d; left--; } } if(left>0) r=r*2**left+this.raw(left,this.enc?v%2**left:0); return r; }
  int(m,o,v){ const a=this.num(m,o,this.enc?Math.abs(v):0); if(!a) return 0; return this.bit(m,o+230,this.enc?(v<0?1:0):0)?-a:a; }
  end(){ for(let i=0;i<4;i++){ this.put(Math.floor(this.low/16777216)); this.low=(this.low%16777216)*256; } return this.b.slice(0,this.p); }
}
export const NUM=232;
// ---- a triangle solid. Corners are whole numbers of the mesh's own step. Order of corners and triangles is not kept.
export class MeshModel{
  constructor(){ const M=Coder.model; this.op=M(4*4*8*8*4); this.start=M(8); this.eq=M(4096); this.sg=M(NUM*12); this.hd=M(NUM*6); this.ref=M(NUM*2); this.mt=M(3*64*8); }
}
// q: {V:Int32Array(3nv), F:Uint32Array} when encoding. Returns {V,F} in the order in which they travel.
export const codeMesh=(c,M,q)=>drain(codeMeshG(c,M,q));
export function* codeMeshG(c,M,q){
  const enc=c.enc, nf=c.num(M.hd,0,enc?q.F.length/3:0), nv=c.num(M.hd,NUM,enc?q.V.length/3:0), V=new Int32Array(nv*3), F=new Uint32Array(nf*3);
  const lo=[0,0,0], bits=[0,0,0]; for(let k=0;k<3;k++){ if(enc){ let a=1e9; for(let i=k;i<q.V.length;i+=3) a=Math.min(a,q.V[i]); lo[k]=a; } lo[k]=c.int(M.hd,NUM*2,lo[k]); }
  // half edges, three to a triangle: h -> corner F[h], next in the triangle; lists by starting corner
  const head=new Int32Array(nv).fill(-1), nxt=new Int32Array(nf*3), open=new Uint8Array(nf*3), deg=new Uint8Array(nv), outO=new Int32Array(nv).fill(-1), inO=new Int32Array(nv).fill(-1);
  let EH,EN,done,map,back; if(enc){ EH=new Int32Array(nv).fill(-1); EN=new Int32Array(nf*3); done=new Uint8Array(nf); map=new Int32Array(nv).fill(-1); back=new Int32Array(nv); for(let h=0;h<nf*3;h++){ const a=q.F[h]; EN[h]=EH[a]; EH[a]=h; } }
  const nx=h=>h%3==2?h-2:h+1, seek=(H,N,G,a,b,dn)=>{ for(let h=H[a];h>=0;h=N[h]) if(G[nx(h)]==b&&!(dn&&dn[(h/3)|0])) return h; return -1; };
  let n=0,t=0,scan=0,o1=0,o2=0; const stack=new Int32Array(nf*3+3); let sp=0; const X=[0,0,0], mtf=[new Int32Array(8),new Int32Array(8),new Int32Array(8)];
  const vert=(a,b,d,old)=>{ // a new corner beyond the edge a-b, whose other side has corner d (-1: nothing known); old: its number in q while encoding
    let hit=0; for(let k=0;k<3;k++){ const v=enc?q.V[old*3+k]-lo[k]:0, A=a>=0?V[a*3+k]:0, B=b>=0?V[b*3+k]:A, D=d>=0?V[d*3+k]:A, P=A+B-D, L=mtf[k]; let r=0,got=false; const f=(a<0?0:1)*1024+k*256;
      const same=(x,j)=>{ if(got) return; if(c.bit(M.eq,f+(hit&3)*64+j,enc?(v===x?1:0):0)){ r=x; got=true; hit=hit<<1|1; } };
      if(a>=0){ const z=(A==B?1:0)+(A==D?2:0)+(B==D?4:0); same(P,z); if(!got&&A!=P) same(A,8+z); if(!got&&B!=P&&B!=A) same(B,16+z); if(!got&&D!=P&&D!=A&&D!=B) same(D,24+z); }
      if(!got){ hit=hit<<1; let j=-1; if(enc){ j=L.indexOf(v); } const g=c.bit(M.eq,2048+(a<0?0:1)*32+k*4+(hit&2),enc?(j>=0?1:0):0); if(g){ let x=1; for(let i=2;i>=0;i--) x=x*2+c.bit(M.mt,k*64+x,enc?(j>>i)&1:0); r=L[x-8]; } else r=P0(P,k)+c.int(M.sg,NUM*(k+(a<0?0:3)+((hit>>1)&1?6:0)),enc?v-P0(P,k):0); }
      let i=L.indexOf(r); if(i<0) i=7; for(;i>0;i--) L[i]=L[i-1]; L[0]=r; X[k]=r; }
    V[n*3]=X[0]; V[n*3+1]=X[1]; V[n*3+2]=X[2]; if(enc){ map[old]=n; back[n]=old; } return n++; };
  const P0=(p,k)=>p<0?0:p;
  const tri=(a,b,w)=>{ const h=t*3; F[h]=a; F[h+1]=b; F[h+2]=w; t++; for(let e=0;e<3;e++){ const x=F[h+e],y=F[h+(e+1)%3]; const o=seek(head,nxt,F,y,x); if(o>=0&&open[o]){ open[o]=0; if(outO[y]==o) outO[y]=-1; if(inO[x]==o) inO[x]=-1; } else { open[h+e]=1; outO[x]=h+e; inO[y]=h+e; stack[sp++]=h+e; } } for(let e=0;e<3;e++){ const x=F[h+e]; nxt[h+e]=head[x]; head[x]=h+e; if(deg[x]<255) deg[x]++; } };
  const ref=(w,m)=>c.num(M.ref,m*NUM,enc?n-1-w:0);
  const some=()=>{ for(let g=0;g<150&&t<nf;g++){
    if(!sp){ let s=[-1,-1,-1]; if(enc){ while(done[scan]) scan++; done[scan]=1; s=[q.F[scan*3],q.F[scan*3+1],q.F[scan*3+2]]; } const w=[]; for(let i=0;i<3;i++){ const nw=c.bit(M.start,i,enc?(map[s[i]]<0?1:0):0); w.push(nw?vert(i?w[i-1]:n-1,i?w[0]:n-1,i?w[0]:n-1,s[i]):n-1-ref(enc?map[s[i]]:0,0)); } tri(w[0],w[1],w[2]); continue; }
    const h=stack[--sp]; if(!open[h]) continue; const a=F[h], b=F[nx(h)], d=F[nx(nx(h))]; // the triangle wanted holds the edge b->a
    let e=-1,w=-1,op=0; if(enc){ e=seek(EH,EN,q.F,back[b],back[a],done); if(e>=0) w=q.F[nx(nx(e))]; }
    // guesses for the third corner: along the open rim after the edge, or before it
    let R=-1,L=-1; { let g=inO[a]; if(g>=0&&open[g]&&g!=h) R=F[g]; g=outO[b]; if(g>=0&&open[g]&&g!=h) L=F[nx(g)]; } if(L==R) L=-1; if(R==b||R==a) R=-1; if(L==a||L==b) L=-1;
    if(enc){ const x=e<0?-1:map[w]; op=e<0?4:x<0?0:x==R?1:x==L?2:3; }
    const cx=((o1*4+o2)*8+Math.min(7,deg[a]))*8+Math.min(7,deg[b]), m=M.op; let z;
    if(!c.bit(m,cx*4,enc?(op?1:0):0)) z=0; else if(R>=0&&!c.bit(m,cx*4+1,enc?(op!=1?1:0):0)) z=1; else if(L>=0&&!c.bit(m,cx*4+2,enc?(op!=2?1:0):0)) z=2; else z=c.bit(m,cx*4+3,enc?(op==4?1:0):0)?4:3;
    o2=o1; o1=Math.min(3,z); if(z==4){ open[h]=0; continue; } if(enc) done[(e/3)|0]=1;
    tri(b,a,z==0?vert(a,b,d,w):z==1?R:z==2?L:n-1-ref(enc?map[w]:0,1)); } };
  while(t<nf){ some(); if(clock.up()) yield; }
  for(let i=0;i<V.length;i+=3){ V[i]+=lo[0]; V[i+1]+=lo[1]; V[i+2]+=lo[2]; }
  return {V,F}; }
// ---- where the pieces lie: position in 1/128 in, turning as the three smaller parts of a quaternion, and whether the solid is mirrored (its own y turned over)
const POS=128, QS=16383*Math.SQRT2;
export const qmul=(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]];
export const qrot=(q,v)=>{ const [x,y,z,w]=q, tx=2*(y*v[2]-z*v[1]), ty=2*(z*v[0]-x*v[2]), tz=2*(x*v[1]-y*v[0]); return [v[0]+w*tx+y*tz-z*ty,v[1]+w*ty+z*tx-x*tz,v[2]+w*tz+x*ty-y*tx]; };
const pq=q=>{ let k=0; for(let i=1;i<4;i++) if(Math.abs(q[i])>Math.abs(q[k])+1e-5) k=i; const s=q[k]<0?-1:1, o=[k]; for(let i=0;i<4;i++) if(i!=k) o.push(Math.round(q[i]*s*QS)); return o; }, uq=o=>{ const q=[0,0,0,0]; let r=1,j=1; for(let i=0;i<4;i++) if(i!=o[0]){ q[i]=o[j++]/QS; r-=q[i]*q[i]; } q[o[0]]=Math.sqrt(Math.max(0,r)); return q; };
const mirror=(p,q,m)=>[[p[0],-p[1],p[2]],[-q[0],q[1],-q[2],q[3]],1-m];                    // the same piece on the other side of the engine
const rel=(a,b)=>{ const ci=[-a.q[0],-a.q[1],-a.q[2],a.q[3]]; let d=qrot(ci,[b.p[0]-a.p[0],b.p[1]-a.p[1],b.p[2]-a.p[2]]); let r=qmul(ci,b.q); if(a.m){ d=[d[0],-d[1],d[2]]; r=[-r[0],r[1],-r[2],r[3]]; } return {p:d,q:r,m:a.m^b.m}; }, onto=(a,d)=>{ let p=d.p,q=d.q; if(a.m){ p=[p[0],-p[1],p[2]]; q=[-q[0],q[1],-q[2],q[3]]; } p=qrot(a.q,p); return {p:[p[0]+a.p[0],p[1]+a.p[1],p[2]+a.p[2]],q:qmul(a.q,q),m:a.m^d.m}; };
const near=(a,b)=>a.m==b.m&&Math.hypot(a.p[0]-b.p[0],a.p[1]-b.p[1],a.p[2]-b.p[2])<.03&&Math.abs(a.q[0]*b.q[0]+a.q[1]*b.q[1]+a.q[2]*b.q[2]+a.q[3]*b.q[3])>1-2e-6;
export const codeInst=(c,kinds)=>drain(codeInstG(c,kinds));
export function* codeInstG(c,kinds){ // kinds: [{n,fixed,I:[{p,q,m}]}]; fixed: stands in the engine's frame, so that the left side may mirror the right
  const M=Coder.model, st=M(64), ps=M(NUM*4), qs=M(NUM*4), hist=[], e=c.enc;
  for(let ki=0;ki<kinds.length;ki++){ if(--clock.n<0&&clock.up()) yield; const k=kinds[ki], n=k.n, out=[]; let last=null,prev=null; const h=(n&1)||!k.fixed||n<2?n:n/2;
    let half=0; if(h<n){ if(e){ half=1; for(let i=0;i<h&&half;i++){ const a=k.I[i],[p,q,m]=mirror(a.p,a.q,a.m); if(!near({p,q,m},k.I[i+h])) half=0; } } half=c.bit(st,0,half); } const N=half?h:n;
    let fol=0; if(N>2){ const G=hist.filter(x=>x.length==N).slice(-6); if(e) for(let j=G.length-1;j>=0&&!fol;j--){ const d=rel(G[j][0],{...round(k.I[0])}); if(G[j].every((u,i)=>near(onto(u,d),k.I[i]))) fol=G.length-j; } if(G.length) fol=c.num(ps,NUM*3,fol); if(fol) fol=G[G.length-fol]; }
    for(let i=0;i<(fol?1:N);i++){ if(--clock.n<0&&clock.up()) yield; const w=e?ints(k.I[i]):null, L=last||{p:[0,0,0],q:[3,0,0,0],m:0}, Q=prev||L, o={p:[0,0,0],q:null,m:0};
      o.m=c.bit(st,1+(last?1+L.m:0),e?w.m:0); const lin=prev?c.bit(st,8,e?+[0,1,2].every(j=>Math.abs(w.p[j]-2*L.p[j]+Q.p[j])<=2):0):0; for(let j=0;j<3;j++){ const g=lin?2*L.p[j]-Q.p[j]:L.p[j]; o.p[j]=g+c.int(ps,NUM*(lin?0:last?1:2),e?w.p[j]-g:0); }
      if(c.bit(st,9+(last?1:0),e?+[0,1,2,3].every(j=>w.q[j]==L.q[j]):0)) o.q=L.q; else { o.q=[0,0,0,0]; o.q[0]=c.bit(st,12,e?w.q[0]>>1:0)*2; o.q[0]+=c.bit(st,13+o.q[0],e?w.q[0]&1:0); for(let j=1;j<4;j++){ const g=o.q[0]==L.q[0]?L.q[j]:0; if(c.bit(st,20+j,e?(w.q[j]==0?1:0):0)) continue; if(c.bit(st,24+j,e?(w.q[j]==g?1:0):0)) o.q[j]=g; else if(c.bit(st,28+j,e?(w.q[j]==-L.q[j]?1:0):0)) o.q[j]=-L.q[j]; else o.q[j]=c.int(qs,NUM*(j-1),e?w.q[j]:0); } }
      prev=last; last=o; out.push({p:o.p.map(x=>x/POS),q:uq(o.q),m:o.m}); }
    if(fol){ const d=rel(fol[0],out[0]); for(let i=1;i<N;i++) out.push(onto(fol[i],d)); }
    if(N>2) hist.push(out.slice()); if(half) for(let i=0;i<h;i++){ const a=out[i],[p,q,m]=mirror(a.p,a.q,a.m); out.push({p,q,m}); } k.out=out; }
  return kinds; }
const ints=o=>({p:o.p.map(x=>Math.round(x*POS)),q:pq(o.q),m:o.m}), round=o=>{ const i=ints(o); return {p:i.p.map(x=>x/POS),q:uq(i.q),m:i.m}; };
// ---- corners with their own normals: round where the faces turn less than 41 degrees, sharp elsewhere. w: 128 flat, more on a narrow outer edge (worn), less in an inner corner (dirt)
export const shade=(V,F,step)=>drain(shadeG(V,F,step));
export function* shadeG(V,F,step=1/128){ const nv=V.length/3,nf=F.length/3, FN=new Float32Array(nf*3), FC=new Float32Array(nf*3), A=new Float32Array(nf), H=new Float32Array(nf), st=new Int32Array(nv+1), CR=.754;
  const faces=(f,z)=>{ for(;f<z;f++){ const a=F[f*3]*3,b=F[f*3+1]*3,c=F[f*3+2]*3, ux=V[b]-V[a],uy=V[b+1]-V[a+1],uz=V[b+2]-V[a+2],vx=V[c]-V[a],vy=V[c+1]-V[a+1],vz=V[c+2]-V[a+2]; let x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx; const l=Math.sqrt(x*x+y*y+z*z)||1; FN[f*3]=x/l; FN[f*3+1]=y/l; FN[f*3+2]=z/l; A[f]=l; H[f]=step*l/Math.sqrt(Math.max(ux*ux+uy*uy+uz*uz,vx*vx+vy*vy+vz*vz,(ux-vx)**2+(uy-vy)**2+(uz-vz)**2)||1); FC[f*3]=(V[a]+V[b]+V[c])/3; FC[f*3+1]=(V[a+1]+V[b+1]+V[c+1])/3; FC[f*3+2]=(V[a+2]+V[b+2]+V[c+2])/3; } }; for(let f=0;f<nf;f+=1000){ faces(f,Math.min(nf,f+1000)); if(clock.up()) yield; }
  for(let i=0;i<nf*3;i++) st[F[i]+1]++; for(let i=0;i<nv;i++) st[i+1]+=st[i]; const at=st.slice(0,nv), L=new Int32Array(nf*3); for(let i=0;i<nf*3;i++) L[at[F[i]]++]=i;
  const I=new Uint32Array(nf*3), P=[], N=[]; let n=0; const cn=new Int32Array(64*2), wide=new Float32Array(64);
  const corners=(v,z)=>{ for(;v<z;v++){ const s=st[v],e=st[v+1]; let m=0; const vx=V[v*3],vy=V[v*3+1],vz=V[v*3+2]; let k=0,kw=0;
    for(let i=s;i<e;i++){ const f=(L[i]/3)|0, ax=FN[f*3],ay=FN[f*3+1],az=FN[f*3+2]; let x=0,y=0,z=0; for(let j=s;j<e;j++){ const g=(L[j]/3)|0; if(ax*FN[g*3]+ay*FN[g*3+1]+az*FN[g*3+2]>CR){ const c=L[j],q=g*3,p1=F[q+(c-q+1)%3]*3,p2=F[q+(c-q+2)%3]*3, ux=V[p1]-vx,uy=V[p1+1]-vy,uz=V[p1+2]-vz,wx=V[p2]-vx,wy=V[p2+1]-vy,wz=V[p2+2]-vz, W=A[g]*A[g]/(Math.sqrt((ux*ux+uy*uy+uz*uz)*(wx*wx+wy*wy+wz*wz))||1); /* angle times size: a wide flat keeps its own direction, the narrow bend beside it takes the turn; without the size flats looked dented */ x+=FN[g*3]*W; y+=FN[g*3+1]*W; z+=FN[g*3+2]*W; }
        else { const dx=FC[g*3]-vx,dy=FC[g*3+1]-vy,dz=FC[g*3+2]-vz; k+=(ax*dx+ay*dy+az*dz)/(Math.sqrt(dx*dx+dy*dy+dz*dz)||1); kw++; } }
      const l=127/(Math.sqrt(x*x+y*y+z*z)||1), key=((Math.round(x*l)+128)<<16)|((Math.round(y*l)+128)<<8)|(Math.round(z*l)+128); let h=-1; for(let j=0;j<m;j++) if(cn[j*2]==key){ h=cn[j*2+1]; if(H[f]>wide[j]) wide[j]=H[f]; break; } if(h<0){ h=n++; if(m<64){ cn[m*2]=key; cn[m*2+1]=h; wide[m]=H[f]; m++; } P.push(v); N.push(key); } I[L[i]]=h; }
    for(let j=0;j<m;j++){ const w=kw?Math.max(1,Math.min(255,Math.round(128-127*Math.max(-1,Math.min(1,k/kw*1.6))*Math.min(1,.4/(wide[j]+.01))))):128; N[cn[j*2+1]]+=w*16777216; } } }; for(let v=0;v<nv;v+=200){ corners(v,Math.min(nv,v+200)); if(clock.up()) yield; }
  return {P,N,I,n}; }
