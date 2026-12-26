"""The page inside a sealed frame, as the post shows it: <iframe sandbox="allow-scripts">, no same-origin, as wide as the post and as high as the page asks for.   PAGE=file OUT=folder python page/tests/frame.py [335 495 1440]
Prints what the browser refused, how long the page kept the hand waiting while it unpacked, and every label that is cut off or lies on another; the pictures are for the eye. Exit 1 if something was found."""
import sys, os, pathlib, shutil, time, json
from playwright.sync_api import sync_playwright
PAGE = pathlib.Path(os.environ['PAGE']).resolve(); O = pathlib.Path(os.environ.get('OUT') or os.environ.get('SHOTS') or 'frame').resolve(); O.mkdir(parents=True, exist_ok=True); WANT = {335: 703, 495: 792, 1440: 900}; bad = []
ARGS = (os.environ.get('CHROME_ARGS') or '--no-sandbox --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader').split()
WATCH = """if(self!==top){ window.__long=[]; window.__when={}; new PerformanceObserver(l=>{ for(const e of l.getEntries()) __long.push([Math.round(e.startTime),Math.round(e.duration)]); }).observe({type:'longtask',buffered:true}); const q=setInterval(()=>{ const c=document.body?.classList; if(!c) return; const p=document.querySelector('#poster'); if(p?.complete&&p.naturalWidth>9) __when.still??=Math.round(performance.now()); if(c.contains('live')) __when.live??=Math.round(performance.now()); if(window.__k4?.ctx?.m?.steps){ __when.all??=Math.round(performance.now()); } if(__when.all&&__when.live) clearInterval(q); },20); }"""
LABELS = """()=>{ const W=innerWidth,H=innerHeight,o=[],vis=e=>{ for(let q=e;q&&q.nodeType==1;q=q.parentElement){ const c=getComputedStyle(q); if(c.display=='none'||c.visibility=='hidden'||+c.opacity<.05) return false; } return true; };
 const box=(n,r)=>r.width>1&&r.height>1&&o.push([n,r.left,r.top,r.right,r.bottom]); for(const e of document.querySelectorAll('#name h1,#name p,#top button,#now,#levers,#say,#stepw,#stepn,#play,#held,#more,#whisper')) if(vis(e)&&e.innerText.trim()){ const r=document.createRange(); r.selectNodeContents(e); const g=r.getBoundingClientRect(), h=e.getBoundingClientRect(); box(e.id||e.parentElement.id+' '+e.tagName,/say|stepw|levers|held/.test(e.id)?h:{left:g.left,right:g.right,width:g.width,height:h.height,top:h.top,bottom:h.bottom}); }
 for(const e of document.querySelectorAll('.grip span,.chalk')) if(vis(e)&&e.innerText.trim()) box((e.parentElement.id||'')+' '+e.innerText.trim().slice(0,24),e.getBoundingClientRect());
 const cut=o.filter(b=>b[1]<-1||b[2]<-1||b[3]>W+1||b[4]>H+1).map(b=>b[0]+' is cut off'), on=[]; o.forEach((a,i)=>o.slice(i+1).forEach(b=>{ if(Math.min(a[3],b[3])-Math.max(a[1],b[1])>2&&Math.min(a[4],b[4])-Math.max(a[2],b[2])>2) on.push(a[0]+' on '+b[0]); })); return {n:o.map(b=>b[0]),bad:[...cut,...on.filter(s=>s!='more on stepw') /* the sign at the panel's edge that there is more below */]}; }"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('chromium'), args=ARGS)
    for w in [int(a) for a in sys.argv[1:]] or WANT:
        phone = w < 400; c = b.new_context(viewport=dict(width=w, height=WANT[w]), has_touch=phone); c.add_init_script(WATCH); t = c.new_page(); said = []
        t.on('console', lambda m: m.type in ('error', 'warning') and 'GPU stall' not in m.text and 'KHR_parallel' not in m.text and said.append(m.text[:200])); t.on('pageerror', lambda e: said.append('ERROR ' + str(e)[:300])); out = []; t.on('request', lambda r: r.url.startswith(('file:', 'data:')) or out.append(r.url[:80]))
        post = O / 'post.html'; post.write_text(f'<!doctype html><body style="margin:0"><script>addEventListener("message",e=>{{ if(e.data?.type=="disco-resize"){{ (window.asked??=[]).push(e.data.height); document.querySelector("iframe").style.height=e.data.height+"px"; }} }})</script><iframe sandbox="allow-scripts" style="border:0;display:block;width:100%;height:200px" src="{PAGE.as_uri()}"></iframe>')
        T0 = time.time(); t.goto(post.as_uri(), wait_until='commit'); t.wait_for_function('()=>window.asked', timeout=60000); f = next(q for q in t.frames if q != t.main_frame)
        def shot(n, look=1):
            t.screenshot(path=str(O / f'{w}-{n}.png'), timeout=120000)
            if look: r = f.evaluate(LABELS); print(' ', n, '|', ', '.join(r['n']), '|', r['bad'] or 'nothing cut, nothing on another'); bad.extend(f'{w} {n}: {x}' for x in r['bad'])
        f.wait_for_function('()=>document.querySelector("#poster")?.complete', timeout=60000); shot('0still', 0); f.wait_for_function('()=>document.body.classList.contains("live")', timeout=240000); shot('1arriving', 0)
        f.wait_for_function('()=>window.__k4&&__k4.ctx.m&&__k4.ctx.m.steps', timeout=400000); asked = t.evaluate('asked'); print(f'{w}: asks for {asked}; times in ms {f.evaluate("__when")}; canvas {f.evaluate("[innerWidth,innerHeight]")}; origin {f.evaluate("origin")}')
        L = f.evaluate('__long'); print('  tasks over 50 ms:', len(L), 'longest', sorted((d for _, d in L), reverse=True)[:8]); set(asked) == {WANT[w]} or bad.append(f'{w}: asked for {asked}')
        still = 'n=>new Promise(d=>{ const t=performance.now(), q=()=>performance.now()-t>n?d():requestAnimationFrame(q); q(); })'
        shot('1taken-over', 0); f.wait_for_function('()=>{ const {eye:e,goal:g}=__k4; return Math.abs(e.r-g.r)<.02*g.r&&Math.abs(e.th-g.th)<1; }', timeout=240000); shot('2first')
        a = f.evaluate('()=>[__k4.L.x??0,__k4.L.v]'); f.evaluate(still, 1000); print('  moves', a, f.evaluate('()=>[__k4.L.x??0,__k4.L.v]'))
        p = f.evaluate('()=>{ const q=__k4.ui.px(__k4.ctx.D(83,-45,40)); return [q.x,q.y]; }'); (t.touchscreen.tap if phone else t.mouse.click)(*p); f.evaluate(still, 2500); print('  touched:', f.evaluate('()=>document.querySelector("#say").innerText.slice(0,160)').replace('\n', ' / ')); shot('3part')
        for k in ('steam', 'force', 'heat'): f.evaluate('k=>{ __k4.ui.leave(); __k4.ui.follow(k); }', k); f.evaluate(still, 3500); shot('4' + k)
        f.evaluate('()=>{ __k4.ui.leave(); __k4.go("cab"); }'); f.evaluate(still, 3000); shot('5cab'); f.evaluate('()=>{ __k4.ui.leave(); __k4.order.enter(); }'); f.evaluate(still, 4000); shot('6apart'); f.evaluate('()=>__k4.order.jump(721)'); f.evaluate(still, 4000); shot('7half')
        f.evaluate('()=>{ __k4.order.leave(); __k4.ui.leave(); __k4.ui.cutSet("z",0); }'); f.evaluate(still, 3500); shot('8cut')
        f.evaluate('()=>{ __k4.go("fire"); __k4.ui.cutSet("z",.35); }'); f.evaluate(still, 5000); shot('9stays')
        s = sorted(set(said)); print('  the browser said:', s or 'nothing', '| asked the network for:', out or 'nothing'); bad.extend(s + out); c.close()
    b.close()
(O / 'post.html').unlink(missing_ok=True); print('found:', bad or 'nothing'); sys.exit(1 if bad else 0)
