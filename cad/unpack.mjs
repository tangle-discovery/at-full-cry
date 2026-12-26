// The page's compressed GLB back to a plain one, with the same decoder the page uses.   node unpack.mjs in.glb out.glb
import fs from 'fs'; import {MeshoptDecoder as D} from 'meshoptimizer'; await D.ready;
const [,,inp,outp]=process.argv, b=fs.readFileSync(inp), jl=b.readUInt32LE(12), g=JSON.parse(b.subarray(20,20+jl)), bin=b.subarray(28+jl), out=[]; let off=0;
g.bufferViews=g.bufferViews.map(v=>{ const x=v.extensions?.EXT_meshopt_compression; let u;
  if(x){ u=new Uint8Array(x.count*x.byteStride); D.decodeGltfBuffer(u,x.count,x.byteStride,bin.subarray(x.byteOffset||0,(x.byteOffset||0)+x.byteLength),x.mode,x.filter); } else u=bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);
  const p=Buffer.concat([Buffer.from(u),Buffer.alloc((4-u.length%4)%4)]); out.push(p); const w={buffer:0,byteOffset:off,byteLength:u.length}; if(v.byteStride) w.byteStride=v.byteStride; off+=p.length; return w; });
g.buffers=[{byteLength:off}]; for(const k of ['extensionsUsed','extensionsRequired']) g[k]=g[k].filter(e=>e!='EXT_meshopt_compression');
let j=Buffer.from(JSON.stringify(g)); j=Buffer.concat([j,Buffer.alloc((4-j.length%4)%4,32)]); const h=Buffer.alloc(20), h2=Buffer.alloc(8);
h.writeUInt32LE(0x46546C67,0);h.writeUInt32LE(2,4);h.writeUInt32LE(28+j.length+off,8);h.writeUInt32LE(j.length,12);h.writeUInt32LE(0x4E4F534A,16);h2.writeUInt32LE(off,0);h2.writeUInt32LE(0x004E4942,4);
fs.writeFileSync(outp,Buffer.concat([h,j,h2,...out]));
