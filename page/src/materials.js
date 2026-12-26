// One surface program for every piece. A row of the table says what a piece is made of; tool marks, sand skin, dust, oil and worn edges are computed at true scale, in inches on the piece itself.
import * as T from 'three';
// colour (as the eye sees it), roughness, metal, pattern, depth of the marks, dirt, colour of a rubbed edge, colour of a cut face, glow
// patterns: 0 smooth  1 sand-cast skin  2 brushed or ground along x  3 forged scale  4 turned rings  5 woven or fibrous  6 wood  7 lumps  8 rolled and painted sheet
const OX=0x7e3a2e, W=(c,r,m,p,b,d,e,s=OX,g=0)=>({c,r,m,p,b,d,e,s,g});
export const TABLE={ // Dark Green Locomotive Enamel is almost black; green shows only in the lights
 paint_jacket:W(0x151c19,.50,0,8,.3,.10,0x3c4944), paint_green:W(0x151e1a,.20,0,8,.4,.10,0x3c4944), paint_black:W(0x1b1b1b,.46,0,8,.5,.22,0x34322e), enamel_cast:W(0x141c18,.30,0,1,.35,.18,0x3b4741), smokebox:W(0x272829,.62,.20,1,.35,.07,0x585a5c), soot:W(0x12100f,.93,0,7,.5,.2,0x24201d,0x1b1918),
 cast:W(0x252423,.58,.05,1,.9,.35,0x55514a), forged:W(0x343230,.50,.35,3,.7,.35,0x6c6862), turned:W(0xa6a8a8,.30,1,4,.4,.14,0xd9dbdb), ground:W(0x9a9a97,.36,1,2,.45,.14,0xe0e2e2), steel:W(0x514f4b,.44,.6,3,.45,.30,0x8b8780), bolt:W(0x333230,.42,.1,0,.4,.3,0x605c55), bright:W(0xa7a9a9,.20,1,2,.25,.08,0xdfe0e0), rail_dirty:W(0x3a2f27,.78,.2,3,.9,.6,0x6e6459), tyre:W(0x2a2420,.50,.45,4,.25,.35,0x8f8b85), flute:W(0x4a4640,.42,.55,2,.4,.40,0x7c776e), tread:W(0x9fa1a1,.22,1,4,.2,.1,0xd0d2d2),
 brass:W(0x5d4a27,.46,.85,3,.35,.35,0x9c7c3e,0xc39a45), brass_bright:W(0xb98f43,.26,1,2,.25,.10,0xe2c076,0xc39a45), bronze:W(0x54402a,.48,.85,3,.4,.35,0x8f6d42,0xa9753d), copper:W(0x2b1d17,.50,.7,3,.35,.35,0x6e4030,0xb4633c), copper_bright:W(0x9c5736,.32,1,3,.3,.12,0xc98058,0xb4633c),
 lagging:W(0xb3aa98,.96,0,5,1.2,.2,0xc9c1b0,0xc6bda9), brick:W(0x7a5238,.95,0,7,.7,.2,0x94674a,0xa06a48), firebrick:W(0x5f4a3d,.88,0,7,1.1,.25,0x7a6152,0x96604a,.12), fire:W(0x2a0d05,.9,0,7,1,0,0x5a2208,0xff7a2a,1), coal:W(0x0b0b0c,.42,0,7,1.6,.25,0x1d1d1f,0x141416,.0), rubber:W(0x141312,.72,0,5,.3,.35,0x262422,0x1b1a19), hose:W(0x1b1815,.80,0,5,.8,.4,0x2d2823,0x2a2521), wood:W(0x4b321f,.62,0,6,.7,.25,0x6d4c30,0x8b6540),
 glass:W(0x9fb0b4,.05,0,0,0,.05,0xd0dada,0x9fc4c0), gauge_face:W(0xe4dcc6,.5,0,0,0,.03,0xe4dcc6,0xe4dcc6), leather:W(0x2f1d13,.58,0,5,.5,.2,0x4a3020,0x4a3020), gold:W(0xb08f4a,.42,.6,0,.2,.12,0xceb06c,0xb08f4a), red:W(0x6a1712,.45,0,0,.3,.2,0x7d2a22,0x6a1712), white:W(0x9d988a,.7,0,0,.3,.15,0xd6d2c6,0xc9c5b9), lime:W(0x7f7a6d,.95,0,7,.5,.1,0xc8c2b4,0xb4aea0), tube:W(0x4b3b30,.70,.4,3,.8,.3,0x6a5a4d,0x85827c) };
export const NAMES=Object.keys(TABLE);
// what the maker's word means in its place: paint covers castings and bolts outside, hands polish brass in the cab
export function surface(sub,name,mat){ if(/^coal fines/.test(name)) return 'coal';  const cab=sub=='backhead'||sub=='cab';
  if(sub=='boiler'&&name=='front ring') return 'smokebox'; /* it stands bare in front of the jacket and was blacked with the smokebox: our assumption */ if(mat=='paint_green'&&sub=='boiler') return 'paint_jacket'; /* Engineering, 4 August 1916, p. 98: the jacket shows no mirror image, only a broad soft gradient */ if(/polished band|rubbed face/.test(name)) return 'tread'; if(/tyre(,.*)?$/.test(name)&&!/screw|line where|tread/.test(name)) return 'tyre'; if(/flute/.test(name)) return 'flute'; if(/^(boiler|firebox|smokebox)$/.test(sub)&&/(^|[^h] )(fire |boiler |superheater |large |small )?(tube|flue)s?( ferrule| bead| swage)?$/.test(name)) return 'tube'; if(/^(brass|bronze)$/.test(mat)) return cab||/bell|whistle bell|badge|builder/.test(name)?(/handle|lever|grip|wheel|cock|lid|cup|rim|bezel|needle|badge|glass|union/.test(name)?'brass_bright':mat):mat; if(mat=='copper') return cab?'copper_bright':mat;
  if(mat=='cast'&&(/^(drivers|cylinders|trucks)$/.test(sub)&&/wheel|spoke|casing|jacket|cover|weight|chest/.test(name))) return 'enamel_cast'; if(/piston rod|valve stem|valve rod|guide bar|tail rod/.test(name)&&/ground|turned|steel/.test(mat)) return 'bright';
  if(mat=='steel'&&/bolt|nut|rivet|stud|screw|washer|cotter|pin|clip|clamp|strap|bracket/.test(name)&&!/^(rods|valvegear)$/.test(sub)) return 'bolt'; if(mat=='ground'&&!/^(rods|valvegear|cylinders|drivers)$/.test(sub)) return 'steel'; return TABLE[mat]?mat:'steel'; }
const lin=h=>new T.Color(h).toArray();
export function matTable(){ const n=NAMES.length, d=new Float32Array(n*16); NAMES.forEach((k,i)=>{ const m=TABLE[k]; d.set([...lin(m.c),m.r,m.m,m.p,m.b,m.d,...lin(m.s),m.g,...lin(m.e),0],i*16); }); const t=new T.DataTexture(d,4,n,T.RGBAFormat,T.FloatType); t.needsUpdate=true; return t; }
// a tile that repeats: r grain, g clouds, b a slope of the grain across x and y
export const tile=(()=>{ const n=256, h=new Float32Array(n*n), g=new Float32Array(n*n), d=new Uint8Array(n*n*4); let sd=7; const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647; const oct=f=>{ const q=Float32Array.from({length:f*f},rnd); return (x,y)=>{ const u=x/n*f,v=y/n*f,i=u|0,j=v|0,a=u-i,b=v-j,s=a*a*(3-2*a),t=b*b*(3-2*b),e=(p,r)=>q[(r%f)*f+p%f]; return (e(i,j)*(1-s)+e(i+1,j)*s)*(1-t)+(e(i,j+1)*(1-s)+e(i+1,j+1)*s)*t; }; }; const a=[4,8,16,32,64].map(oct);
  for(let y=0;y<n;y++) for(let x=0;x<n;x++){ const k=y*n+x; h[k]=.25*a[2](x,y)+.40*a[3](x,y)+.35*a[4](x,y); g[k]=.5*a[0](x,y)+.3*a[1](x,y)+.2*a[2](x,y); }
  for(let y=0;y<n;y++) for(let x=0;x<n;x++){ const k=y*n+x, X=(x+1)%n, x_=(x+n-1)%n, Y=(y+1)%n, y_=(y+n-1)%n, c=v=>Math.max(0,Math.min(255,v)); d[k*4]=c(h[k]*255); d[k*4+1]=c((g[k]-.5)*1.8*255+128); d[k*4+2]=c((h[y*n+X]-h[y*n+x_])*700+128); d[k*4+3]=c((h[Y*n+x]-h[y_*n+x])*700+128); }
  const t=new T.DataTexture(d,n,n); t.wrapS=t.wrapT=T.RepeatWrapping; t.magFilter=T.LinearFilter; t.minFilter=T.LinearMipmapLinearFilter; t.generateMipmaps=true; t.anisotropy=4; t.needsUpdate=true; return t; })();
// ---- vertex side: a piece is fetched by number; nothing is uploaded when it moves
const VP=`
uniform highp sampler2D uI,uNode,uLev,uScl; uniform int uWayN; uniform highp usampler2D uBase,uList,uState; uniform highp sampler2D uStep,uWay; uniform vec4 uMove; uniform float uApart; uniform float uAlpha[20]; uniform mat3 uGV; uniform vec3 uEye; uniform float uPx;
in vec4 pq; in vec4 nr;
flat out vec4 vF; flat out float vD; flat out float vT; flat out float vS; flat out mat3 vM; out vec4 vO; out vec3 vNo; out vec3 vG; out vec4 vA; out vec3 vP; flat out float vN;
vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);} float s1(float x){x=clamp(x,0.,1.);return x*x*(3.-2.*x);}
vec3 kN,kP; int kId;

#ifdef JOINED
in float pid;
#endif
void piece(){ int lev=int(pq.w+.5); vec4 L=texelFetch(uLev,ivec2(lev&127,lev>>7),0);
#ifdef JOINED
  kId=int(pid+.5); { uint z=texelFetch(uState,ivec2(kId&255,kId>>8),0).r>>1u; if(JOINED==1?z!=0u:JOINED==2?z!=2u:JOINED==3?(z==1u||z==4u):z!=4u){ kP=vec3(0.); kN=vec3(0.,1.,0.); return; } }
#else
  uvec2 b=texelFetch(uBase,ivec2(lev&127,lev>>7),0).rg; int o=int(FLIPPED?b.g:b.r)+gl_InstanceID; kId=int(texelFetch(uList,ivec2(o&255,o>>8),0).r);
#endif
  ivec2 t=ivec2((kId&255)*4,kId>>8);
  vec4 A=texelFetch(uI,t,0),Q=texelFetch(uI,t+ivec2(1,0),0),C=texelFetch(uI,t+ivec2(2,0),0); vec3 K=texelFetch(uScl,ivec2(kId&255,kId>>8),0).xyz /* a stretched piece: staybolts, coal */, p=(pq.xyz+L.xyz)*L.w*K, n=normalize((nr.xyz*255.-128.)/127./K); vO=vec4(p,nr.w); vNo=n; float sg=sign(A.w); p.y*=sg; n.y*=sg; p=qr(Q,p)+A.xyz; n=qr(Q,n); vP=p; vN=C.y;
  int nd=int(C.y); vec4 a=texelFetch(uNode,ivec2(0,nd),0),c=texelFetch(uNode,ivec2(1,nd),0),d=texelFetch(uNode,ivec2(2,nd),0); int sb=int(C.z); vA=vec4(vec3(dot(a,vec4(p,1.)),dot(c,vec4(p,1.)),dot(d,vec4(p,1.))),uApart); vec3 off=vec3(0.); vD=1.;
  if(uApart>0.){ vec4 own=texelFetch(uI,t+ivec2(3,0),0); int s=int(own.x); off=texelFetch(uStep,ivec2(s&255,s>>8),0).xyz; if(s==int(uMove.x)){ float q=clamp((uMove.y-own.y*(1.-uMove.z))/uMove.z,0.,1.); vD=smoothstep(0.,.14,q); int w=int(own.z); ivec2 way=ivec2((w>>10)*uWayN,w&1023); /* 1024 ways to a block, the blocks side by side */ int n=int(texelFetch(uWay,way,0).x); float left=(1.-s1(q))*texelFetch(uWay,way,0).y; for(int i=n;i>0;i--){ vec4 g=texelFetch(uWay,way+ivec2(i,0),0); float e=min(left,g.w); off-=g.xyz*e; left-=e; } } }
  mat3 R=mat3(a.x,c.x,d.x,a.y,c.y,d.y,a.z,c.z,d.z); kP=R*p+vec3(a.w,c.w,d.w)+off; kN=normalize(R*n); vG=kP;
#ifndef DEPTHONLY
  { float far=max(.02,length(kP-uEye)), one=uPx*far; if(C.w>=2e6) kP+=(kP-uEye)*(.012+one)/far; else if(C.w>=1e6) kP+=(uEye-kP)*min(.3,(.005+.5*one)/far); vS=(abs(A.w)-1.)*.0508/one; float wd=floor(mod(C.w,1e6)/1000.)*.05*.0254; kP+=kN*max(0.,.75*one-.32*wd); }
#endif
  if(FLIPPED){kP.z=-kP.z;kN.z=-kN.z;}
  uint st=texelFetch(uState,ivec2(kId&255,kId>>8),0).r; vT=mod(C.w,1000.)/100.; vF=vec4(C.x,float(st&1u),uAlpha[sb],fract(float(kId)*.6180339));
  
#ifndef DEPTHONLY
  mat3 S=uGV*(R/length(vec3(a.x,c.x,d.x))); vM=mat3(S*qr(Q,vec3(1,0,0)),S*qr(Q,vec3(0,sg,0)),S*qr(Q,vec3(0,0,1)));
#endif
}
`;
const FP=`
uniform highp sampler2D uMat; uniform sampler2D uTile; uniform highp sampler3D uVol; uniform vec3 uVlo,uVsz; uniform vec4 uCut; uniform vec3 uEye; uniform float uFire,uSel; uniform mat3 uGV;
flat in vec4 vF; flat in float vD; flat in float vT; flat in float vS; flat in mat3 vM; in vec4 vO; in vec3 vNo; in vec3 vG; in vec4 vA; in vec3 vP; flat in float vN; uniform highp sampler2D uPin; float kSky(vec4 s,vec3 d){return clamp(s.r+dot((s.gba-.502)*4.,d)*.75,0.,1.);} vec4 kVol(vec3 g,vec3 n){ vec3 e=vec3(g.x,-g.z,g.y)/.0254; e+=vec3(n.x,-n.z,n.y)*4.5; return texture(uVol,(e-uVlo)/uVsz); }
`;
const CUTV=`if(dot(vG,uCut.xyz)>uCut.w) discard;`;
export function dress(m,u,{flip=false,cut=false,glass=false,depth=false,joined=0}){
  m.onBeforeCompile=s=>{ Object.assign(s.uniforms,u); s.vertexShader=s.vertexShader.replace('#include <batching_pars_vertex>','#define FLIPPED '+flip+(depth?'\n#define DEPTHONLY':'')+(joined?'\n#define JOINED '+joined:'')+'\n'+VP).replace('#include <batching_vertex>','piece(); mat4 batchingMatrix=mat4(1.);').replace('#include <beginnormal_vertex>','vec3 objectNormal=kN;').replace('#include <begin_vertex>','vec3 transformed=kP;');
    if(depth){ s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec4 uCut; in vec3 vG;').replace('#include <clipping_planes_fragment>',CUTV); return; }
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+FP).replace('#include <clipping_planes_fragment>',`${cut?CUTV:''}
#ifdef APART
 if(vD<.999&&fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))>=vD) discard;
#endif

      bool cap=${cut?'!gl_FrontFacing':'false'}; int mi=int(vF.x+.5); vec4 m0=texelFetch(uMat,ivec2(0,mi),0),m1=texelFetch(uMat,ivec2(1,mi),0),m2=texelFetch(uMat,ivec2(2,mi),0),m3=texelFetch(uMat,ivec2(3,mi),0); vec3 kG=vG; ${cut?'if(cap){vec3 dv=vG-uEye;kG=uEye+dv*((uCut.w-dot(uCut.xyz,uEye))/dot(uCut.xyz,dv));}':''}`)
    .replace('#include <roughnessmap_fragment>',`
      vec3 aN=abs(vNo); int ax=aN.z>.72?2:(aN.x>aN.y?0:1); vec3 oP=vO.xyz; vec2 q=ax==2?oP.xy:ax==0?oP.yz:oP.xz; q+=vF.w*vec2(17.,31.); int pt=int(m1.y+.5); int nd=int(vN+.5); vec4 k0=texelFetch(uPin,ivec2(0,nd),0); int kd=int(k0.x+.5); bool lz=kd==1&&k0.z>.5&&ax!=2; if(lz) q=q.yx; float bump=m1.z,grime=m1.w; vec4 cl=texture2D(uTile,q*.021),gr; vec2 sl=vec2(0.);
      if(pt==2){ gr=texture2D(uTile,vec2(q.x*.05,q.y*2.6)); sl=vec2(0.,gr.a-.502)*.22; gr.r=mix(.5,gr.r,.30); /* the wheel's marks are finer than a sixteenth: from a few feet off they are only a sheen */ } else if(pt==4){ float r=length(oP.xy); gr=texture2D(uTile,ax==2?vec2(r*.6,.3):vec2(oP.z*.6,.3)); sl=ax==2?normalize(oP.xy+1e-4)*(gr.b-.502)*.5:vec2(0.,gr.b-.502)*.5; } else if(pt==6){ gr=texture2D(uTile,vec2(q.x*.02,q.y*.30)); sl=vec2(0.,gr.a-.502)*.8; } else if(pt==8){ gr=texture2D(uTile,q*.35); sl=(gr.ba-.502)*.05+(texture2D(uTile,q*.012).ba-.502)*.035; } else if(pt==7){ gr=texture2D(uTile,q*.12); sl=(gr.ba-.502)*1.5; } else { gr=texture2D(uTile,q*(pt==1?.16:pt==5?.30:.11)); sl=(gr.ba-.502)*(pt==0?.12:pt==1?.62:.42); }
      if(lz) sl=sl.yx; sl*=bump; float w=(vO.w-.5)*2., edge=smoothstep(.10,.55,w+(gr.r-.5)*.5), nook=smoothstep(.05,.6,-w+(cl.g-.5)*.4); vec4 sky=kVol(cap?kG:vA.xyz,cap?uCut.xyz:normalize(kGN)); sky=mix(sky,vec4(.8,.502,.502,.56),cap?0.:vA.w*.85);
      // dirt has its place on the part: k0.x 1 a rod or lever, with its pins; 2 a wheel, with its rim and crank pins; 0 everything that stands still
      float up=kd==2?0.:kGN.y, low=kd==0?smoothstep(1.7,.05,vA.y):kd==1?.22:.0, fn=smoothstep(.32,.68,cl.r), oil=0., black=0., brake=0.;
      if(kd>0){ vec4 k1=texelFetch(uPin,ivec2(1,nd),0),k2=texelFetch(uPin,ivec2(2,nd),0); vec2 w2=vP.xz; float dp=min(min(length(w2-k1.xy),length(w2-k1.zw)),min(length(w2-k2.xy),length(w2-k2.zw)));
        if(kd==1){ float sm=texture2D(uTile,vec2(q.x*.011,q.y*.028)+.31).r; black=smoothstep(11.,4.5,dp+(sm-.5)*9.); oil=max(black,smoothstep(.36,.70,sm)*.24); }
        else { float r=length(w2)/k0.y; vec2 dr=w2/max(1e-3,length(w2)); float s1=texture2D(uTile,dr*.55+r*.025+vF.w).r, s2=texture2D(uTile,dr*1.6+r*.05).r, ray=smoothstep(.44,.64,s1*.65+s2*.35); oil=max(ray*smoothstep(.92,.30,r),smoothstep(12.,5.,dp+(s2-.5)*8.)); black=oil*.55; brake=smoothstep(.18,.95,r)*(.42+.22*gr.r)*(1.-.45*oil); } }
      else if(pt==2||pt==4) oil=smoothstep(.40,.66,texture2D(uTile,vec2(q.x*.011,q.y*.03)).r)*.35;
      float share=clamp(.28+grime*2.,0.,1.), dust=clamp(max(low*mix(.35,1.,clamp((up+.5)/1.1,0.,1.))*mix(.12,.60,fn),smoothstep(.72,.98,up)*smoothstep(3.6,1.2,vA.y)*mix(.15,.70,fn))*share,0.,.8); if(cap){ dust=0.; oil=0.; black=0.; brake=0.; }
      vec3 col=m0.rgb*(.80+.40*mix(.5,gr.r,.7))*(.97+.06*cl.g)*(.90+.20*vF.w); col=mix(col,m3.rgb,edge*(pt==8?.55:.8)*(1.-dust*.6)*(1.-black*.8)); float rough=m0.a*(.82+.36*gr.r)-edge*.08;
      col=mix(col,vec3(.0085,.0066,.0050),max(black*.80,nook*.70*(pt==8?.4:1.))); col*=1.-.38*oil*(1.-black); rough=mix(rough,.20,oil*.45); col=mix(col,vec3(.044,.031,.022),brake*.6); col=mix(col,vec3(.045,.040,.035)*(.7+.6*gr.r),dust*.85); rough=mix(rough,.9,max(dust,brake*.7)); float metal=m1.x*(1.-max(max(dust,brake),max(black*.75,nook*.6)));
      if(pt==6) col*=.72+.56*gr.r; if(vF.w>.5&&pt!=8) col*=.93; 
      if(cap){ vec2 c2=abs(uCut.x)>.5?kG.zy:abs(uCut.y)>.5?kG.xz:kG.xy; float k=texture2D(uTile,vec2(c2.x*.9+c2.y*.25,c2.y*9.)).r; col=m2.rgb*(.86+.28*k); rough=.62; metal=0.; sl=vec2(0.); float wd=vT*.0254/max(1e-6,min(length(dFdx(kG)),length(dFdy(kG)))); col=mix(m0.rgb*.5,col,smoothstep(2.,4.,wd)); totalEmissiveRadiance+=col*.55; col*=.5; } // a cut face carries half its light itself, so every plate shows its thickness
      diffuseColor.rgb=col; float roughnessFactor=clamp(rough,.07,1.);`).replace('#include <metalnessmap_fragment>','float metalnessFactor=metal;')
    .replace('#include <normal_fragment_maps>',`if(cap){ vec3 cn=normalize(uGV*uCut.xyz); normal=dot(cn,vViewPosition)<0.?-cn:cn; } else { vec3 g3=ax==2?vec3(sl,0.):ax==0?vec3(0.,sl):vec3(sl.x,0.,sl.y); g3-=vNo*dot(g3,vNo); normal=normalize(normal-(vM*g3)*(gl_FrontFacing?1.:-1.)); }`)
    .replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\nif(!cap){ vec3 tx=dFdx(normal),ty=dFdy(normal); material.roughness=pow(pow(material.roughness,4.)+min(.5*(dot(tx,tx)+dot(ty,ty)),.18),.25); } /* where the surface turns within a pixel its light spreads: no crawling points on edges */\nif(!cap) material.specularColor=mix(vec3(mi==1?.115:mi==0?.08:.05),diffuseColor.rgb,metalnessFactor);')
    .replace('#include <lights_fragment_begin>',T.ShaderChunk.lights_fragment_begin.replace('( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ]','( directLight.visible && receiveShadow && !cap ) ? getShadow( directionalShadowMap[ i ]'))
    .replace('#include <emissivemap_fragment>',`if(m2.a>0.) totalEmissiveRadiance+=vec3(1.,.22,.035)*m2.a*uFire*(.35+1.5*gr.r*cl.g)*2.4; if(vF.y>.5){ float rim=1.-abs(dot(normalize(vViewPosition),normal)); totalEmissiveRadiance+=vec3(1.,.55,.16)*.10+vec3(1.,.93,.78)*.85*smoothstep(.55,.95,rim); }`)
    .replace('#include <aomap_fragment>',`{ mat3 VG=transpose(uGV); vec3 Vd=normalize(vViewPosition), Rr=VG*reflect(-Vd,normal), Nn=VG*normal; float dA=kSky(sky,Nn), sA=mix(kSky(sky,Rr),dA,roughnessFactor*.6); float cn=cap?1.:1.-.55*nook; float gz=cap?0.:smoothstep(1.9,1.1,vA.y)*(1.-vA.w); vec3 bnc=vec3(.40,.37,.33)*(.45+.55*(.5-.5*Nn.y)); float lit=kSky(sky,normalize(vec3(Nn.x,-.35,Nn.z))); lit*=lit; /* the ground beside a part gives light back only where the sky reaches it */ reflectedLight.indirectDiffuse*=(.06+2.12*dA)*cn; reflectedLight.indirectSpecular*=(pt==8?smoothstep(.0,.62,sA):mix(smoothstep(.0,.55,sA),1.,gz*.35)*1.15)*cn; reflectedLight.indirectDiffuse+=diffuseColor.rgb*(1.-metalnessFactor)*bnc*gz*lit*cn; reflectedLight.indirectSpecular+=material.specularColor*bnc*gz*lit*.8*cn; float fin=cap?1.:clamp(vS/12.,0.,1.); reflectedLight.directSpecular*=cn*fin; reflectedLight.indirectSpecular*=mix(.45,1.,fin); }`)
    .replace('#include <opaque_fragment>',`if(uSel>0.&&vF.y<.5) outgoingLight=mix(outgoingLight,vec3(dot(outgoingLight,vec3(.3,.6,.1)))*.30,.72*uSel);
      ${glass?`{ float fr=pow(1.-abs(dot(normalize(vViewPosition),normal)),2.); diffuseColor.a=vF.z<.99?clamp(vF.z*(.35+1.4*fr),0.,1.):mix(.18,.75,fr); }`:'diffuseColor.a=1.;'}
      gl_FragColor=vec4(outgoingLight,diffuseColor.a);`)
    .replace('void main() {','void main() {\n vec3 kGN=transpose(uGV)*normalize(vNormal);'); };
  m.customProgramCacheKey=()=>'k4s'+[flip,cut,glass,depth,joined,m.defines?.APART]; return m; }
