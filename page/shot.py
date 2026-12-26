# python page/shot.py OUTDIR W H name1 "js1" name2 "js2" ...: one browser, many states. Inside js: k = page handles, L = locomotive. Each state is run on for 1.5 s of page time, or k.n frames of 1/16 s.
# Example: python page/shot.py /tmp/shots 1440 900 whole "" breath "k.view('rail');k.n=60" road "document.querySelector('#mode').click();L.throttle=.3;k.n=200"
# Views: whole gear fire front rail cab. L.throttle 0-1, L.setCut(per cent), L.shovel(). Buttons: #mode #beat #shopb #book #skin #rate.
import os,sys,shutil,time; from pathlib import Path; from playwright.sync_api import sync_playwright
o=Path(sys.argv[1]); o.mkdir(parents=True,exist_ok=True); W,H=int(sys.argv[2]),int(sys.argv[3]); S=list(zip(sys.argv[4::2],sys.argv[5::2])); t0=time.time()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium') or '/nix/profile/bin/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=b.new_context(viewport={'width':W,'height':H},is_mobile=W<600,has_touch=W<600,offline=True); t=c.new_page(); t.set_default_timeout(280000)
    t.on('pageerror',lambda e:print('ERR',e)); t.on('console',lambda m:m.type=='error' and print('CON',m.text[:900])); t.goto(Path(os.environ.get('PAGE',Path(__file__).parent/'index.html')).resolve().as_uri(),wait_until='commit'); t.wait_for_function("document.body.classList.contains('live')",polling=200)
    t.evaluate('()=>{const k=__k4;k.st.hold=1;k.R.setPixelRatio(1);k.size();k.clock=performance.now()}')
    for n,js in S:
        r=t.evaluate('([js])=>{const k=__k4,L=k.L,r=new Function("k","L",js)(k,L);for(let i=0;i<(k.n||24);i++){k.clock+=62;if(i<(k.n||24)-1){const q=k.R.render;k.R.render=()=>{};k.frame(k.clock);k.R.render=q}else k.frame(k.clock)}k.R.getContext().finish();return r}',[js]); t.screenshot(path=str(o/(n+'.png'))); print(n,round(time.time()-t0,1),r if r is not None else '',flush=True)
    b.close()
