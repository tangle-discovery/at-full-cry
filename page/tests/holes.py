# Does a drawing ever lose part of her?   holes.py WORKER VIEWS REPEATS   (PAGE=file, a real graphics card; CTL=1 the bare control beside it)
# The very same frame is drawn again and again from the same data and every point compared. Any picture that differs from the rest is a fault; the pieces under the difference are named.
import os,sys,json,random; from pathlib import Path; from playwright.sync_api import sync_playwright
w,views,reps=map(int,sys.argv[1:4]); random.seed(w); tries=bad=few=most=deep=0
JS="""()=>{const k=__k4,R=k.R,gl=R.getContext(),m=k.ctx.m; k.st.hold=1; R.setPixelRatio(1); k.size(); k.clock=performance.now(); const W=gl.drawingBufferWidth,H=gl.drawingBufferHeight;
 const px=()=>{const b=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,b);return new Uint32Array(b.buffer)};
 window.look=(v,reps)=>{ k.go(v,1); const r=R.render; R.render=()=>{}; for(let i=0;i<30;i++){k.clock+=62;k.frame(k.clock)} R.render=r; const seen=new Map(), order=[]; const hash=a=>{let h=0;for(let i=0;i<a.length;i+=1)h=(h*31+a[i])|0;return h}; let store={};
  for(let i=0;i<reps;i++){ R.render(k.ctx.scene,k.cam); const a=px(),h=hash(a); seen.set(h,(seen.get(h)||0)+1); order.push(h); store[h]||=a; }
  const good=[...seen].sort((a,b)=>b[1]-a[1])[0][0], out=[]; for(const [h,n] of seen){ if(h==good) continue; const A=store[good],B=store[h], P={}; let c=0; const D=[]; for(let i=0;i<A.length;i++) if(A[i]!=B[i]) D.push(i); for(let s=0;s<60;s++){ const i=D[Math.floor(Math.random()*D.length)], x=(i%W+.5)/W*2-1, y=((i/W|0)+.5)/H*2-1, q=m.pick(x,y,k.cam); if(!q) {P.none=(P.none||0)+1;continue;} const id=m.id(q); if(!P[id]) P[id]=m.drawnBy(q); P[id].hits=(P[id].hits||0)+1; } let deep=0; for(const i of D){const a=A[i],b=B[i];deep=Math.max(deep,Math.abs((a&255)-(b&255)),Math.abs((a>>8&255)-(b>>8&255)))} out.push({n,points:D.length,deep,px:D.length/A.length,when:order.indexOf(h),P}); }
  return {kinds:seen.size,out}; }; return m.ready.then(()=>1); }"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--headless=new','--ignore-gpu-blocklist','--use-gl=angle','--use-angle=gl-egl'])
    c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,offline=True); t=c.new_page(); t.set_default_timeout(280000); os.environ.get('NOAA') and t.add_init_script("const f=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(n,o){return f.call(this,n,o&&o.antialias?{...o,antialias:false}:o)}"); t.goto(Path(os.environ['PAGE']).resolve().as_uri(),wait_until='commit'); t.wait_for_function("window.__k4&&document.body.classList.contains('live')",polling=200); t.evaluate(JS)
    for q in range(views):
        v=random.choice(['rods','whole','front','fire','under']); x=t.evaluate("([v,r])=>look(v,r)",[v,reps]); tries+=reps
        for o in x['out']:
            if o['points']<=20: few+=o['n']; most=max(most,o['points']); deep=max(deep,o['deep']); continue          # a handful of points on an edge: no piece is that small
            bad+=o['n']; print('MISS',w,v,'times',o['n'],'share',round(o['px'],4),'at',o['when'],json.dumps(sorted(o['P'].items(),key=lambda z:-(z[1]['hits'] if isinstance(z[1],dict) else z[1]))[:9]),flush=True)
    print('HOLES worker',w,tries,'drawings,',bad,'wrong,',few,'with at most',most,'points of',390*844,'different, by at most',deep,'of 255; own smoothing',t.evaluate('()=>__k4.R.smoothed||0'),flush=True)
    if os.environ.get('CTL'):
        for name,a in [('browser smoothing',[True,True,False]),('own smoothing',[False,True,True])]: t.goto((Path(__file__).parent/'smooth_control.html').resolve().as_uri()); print('CONTROL',w,name,json.dumps(t.evaluate('([a,t,o])=>make(a,t,o)(4000)',a)),flush=True)
    b.close()
sys.exit(1 if bad else 0)
