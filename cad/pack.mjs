// raw GLB -> KHR_mesh_quantization + EXT_meshopt_compression, every node name and pivot left exactly as it was.
// Positions are rounded to 1/32767 of the part, or to 0.1 mm where that would be finer.  The dequantising scale sits on the surface child (uniform, no offset), so pivots stay in metres.   node pack.mjs in.glb out.glb
import fs from 'fs'; import {MeshoptEncoder as E, MeshoptSimplifier as S} from 'meshoptimizer'; await E.ready; await S.ready;
const [,,inp,outp]=process.argv, b=fs.readFileSync(inp), jl=b.readUInt32LE(12), g=JSON.parse(b.subarray(20,20+jl)), bin=b.subarray(28+jl);
const get=i=>{const a=g.accessors[i], v=g.bufferViews[a.bufferView], n=a.count*{SCALAR:1,VEC3:3,VEC4:4}[a.type], C=a.componentType==5125?Uint32Array:Float32Array; return new C(bin.buffer.slice(bin.byteOffset+v.byteOffset,bin.byteOffset+v.byteOffset+n*4));};
const out=[], views=[], accs=[]; let off=0, raw=0; const pad=u=>{const p=(4-u.length%4)%4; return p?Buffer.concat([u,Buffer.alloc(p)]):u;};
const view=(u8,count,stride,mode,filter)=>{ let enc= mode=='TRIANGLES'?E.encodeIndexBuffer(u8,count,stride):E.encodeVertexBufferLevel(u8,count,stride,3,0); enc=Buffer.from(enc); const padded=pad(enc); out.push(padded);
  views.push({buffer:1,byteOffset:raw,byteLength:count*stride,...(mode=='TRIANGLES'?{target:34963}:{byteStride:stride,target:34962}),extensions:{EXT_meshopt_compression:{buffer:0,byteOffset:off,byteLength:enc.length,byteStride:stride,count,mode,...(filter?{filter}:{})}}});
  off+=padded.length; raw+=count*stride; raw=(raw+3)&~3; return views.length-1; };
const scale=[], R=v=>Math.round(v);
g.meshes=g.meshes.map((m,k)=>{ const p=m.primitives[0]; let P=get(p.attributes.POSITION), N=get(p.attributes.NORMAL), I=get(p.indices); const n0=P.length/3;
  const [remap,n]=E.reorderMesh(I,true,true); const P2=new Float32Array(n*3), N2=new Float32Array(n*3); for(let i=0;i<n0;i++){const j=remap[i]; if(j==0xffffffff)continue; for(let c=0;c<3;c++){P2[j*3+c]=P[i*3+c];N2[j*3+c]=N[i*3+c];}} P=P2;N=N2;
  let mx=0; for(const v of P) mx=Math.max(mx,Math.abs(v)); const s=Math.max(mx/32767,1e-4); scale[k]=s; const q=new Int16Array(n*4), lo=[1e9,1e9,1e9], hi=[-1e9,-1e9,-1e9];
  for(let i=0;i<n;i++) for(let c=0;c<3;c++){const v=R(P[i*3+c]/s); q[i*4+c]=v; lo[c]=Math.min(lo[c],v); hi[c]=Math.max(hi[c],v);}
  const n4=new Float32Array(n*4); for(let i=0;i<n;i++){n4[i*4]=N[i*3];n4[i*4+1]=N[i*3+1];n4[i*4+2]=N[i*3+2];n4[i*4+3]=0;} const nq=E.encodeFilterOct(n4,n,4,8);
  const a0=accs.length; accs.push({bufferView:view(new Uint8Array(q.buffer),n,8,'ATTRIBUTES'),componentType:5122,count:n,type:'VEC3',min:lo,max:hi});
  accs.push({bufferView:view(new Uint8Array(nq.buffer,nq.byteOffset,n*4),n,4,'ATTRIBUTES','OCTAHEDRAL'),componentType:5120,normalized:true,count:n,type:'VEC3'});
  const w=n<65536?2:4, ix=w==2?Uint16Array.from(I):Uint32Array.from(I); accs.push({bufferView:view(new Uint8Array(ix.buffer),I.length,w,'TRIANGLES'),componentType:w==2?5123:5125,count:I.length,type:'SCALAR'});
  return {primitives:[{attributes:{POSITION:a0,NORMAL:a0+1},indices:a0+2,material:p.material}]}; });
for(const n of g.nodes){ if(n.mesh===undefined) continue; const s=scale[n.mesh]; n.scale=(n.scale||[1,1,1]).map(v=>v*s); const x=n.extensions?.EXT_mesh_gpu_instancing; if(x){ const T=get(x.attributes.TRANSLATION).map(v=>v/s), c=T.length/3; accs.push({bufferView:view(new Uint8Array(T.buffer),c,12,'ATTRIBUTES'),componentType:5126,count:c,type:'VEC3'}); x.attributes={...x.attributes,TRANSLATION:accs.length-1};
  if(x.attributes.ROTATION!==undefined){ const Q=get(x.attributes.ROTATION); accs.push({bufferView:view(new Uint8Array(Q.buffer),c,16,'ATTRIBUTES'),componentType:5126,count:c,type:'VEC4'}); x.attributes.ROTATION=accs.length-1; } } }
g.accessors=accs; g.bufferViews=views; g.buffers=[{byteLength:off},{byteLength:raw,extensions:{EXT_meshopt_compression:{fallback:true}}}];
g.extensionsUsed=['KHR_mesh_quantization','EXT_meshopt_compression','EXT_mesh_gpu_instancing']; g.extensionsRequired=['KHR_mesh_quantization','EXT_meshopt_compression','EXT_mesh_gpu_instancing'];
let j=Buffer.from(JSON.stringify(g)); j=Buffer.concat([j,Buffer.alloc((4-j.length%4)%4,32)]); const h=Buffer.alloc(20), h2=Buffer.alloc(8), B=Buffer.concat(out);
h.writeUInt32LE(0x46546C67,0);h.writeUInt32LE(2,4);h.writeUInt32LE(28+j.length+B.length,8);h.writeUInt32LE(j.length,12);h.writeUInt32LE(0x4E4F534A,16);h2.writeUInt32LE(B.length,0);h2.writeUInt32LE(0x004E4942,4);
fs.writeFileSync(outp,Buffer.concat([h,j,h2,B])); console.log('packed',((28+j.length+B.length)/1e6).toFixed(2),'MB, json',(j.length/1e3|0),'kB,',g.meshes.length,'meshes');
