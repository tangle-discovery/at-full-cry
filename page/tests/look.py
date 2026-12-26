"""Pictures of the scenes, to look at with one's own eyes, and what the cards say.   PAGE=file OUT=folder python page/tests/look.py [phone laptop]"""
import sys,os,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import run as R, shutil
from playwright.sync_api import sync_playwright
O=pathlib.Path(os.environ.get('OUT') or os.environ.get('SHOTS') or 'look'); O.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('chromium'),args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for size in (sys.argv[1:] or ['phone','laptop']):
        w,h=R.SIZES[size]; t=b.new_context(viewport=dict(width=w,height=h)).new_page(); t.on('pageerror',lambda e:print('ERROR',str(e)[:300])); t.goto('file://'+str(R.PAGE)); t.wait_for_function('()=>window.__k4&&__k4.ctx.m&&__k4.ctx.m.steps',timeout=120000); t.evaluate(R.JS)
        def shot(n,js):
            r=t.evaluate(js); t.evaluate('()=>run(1,1)'); t.screenshot(path=str(O/f'{size}-{n}.png')); print(size,n,r)
        shot('0whole','()=>{anew();run(40)}')
        shot('1part','()=>{const k=__k4,m=k.ctx.m,i=m.kinds.findIndex(q=>q.name=="crown sheet"); k.go("fire",1); run(3); k.ui.part({kind:i,index:0,point:k.ctx.D(-170,0,139),node:""}); settle(); return document.querySelector("#say").innerText}')
        shot('2steam','()=>{anew();__k4.ui.follow("steam");settle();return document.querySelector("#say").innerText}')
        shot('2unsolved','()=>{const f=__k4.ctx.flows;f.i=f.w.findIndex(q=>q.n=="unsolved");f.stand();settle();return document.querySelector("#say").innerText}')
        shot('3cab','()=>{anew();__k4.go("cab",1);run(5)}')
        shot('4all','()=>{anew();__k4.order.enter();settle();return document.querySelector("#stepw").innerText}')
        for s in (40,721,1165): shot(f'5s{s}',f'()=>{{const o=__k4.order;o.enter();o.jump({s});run(80);settle();return document.querySelector("#stepw").innerText+"|"+document.querySelector("#play").innerText}}')
        shot('6crown','()=>{anew();__k4.ctx.moments.start("crown");run(20);__k4.L.inj=0;__k4.L.auto=0;let n=0,o=[];const L=__k4.L;while(!L.dead&&n<1500){run(10);n+=10;const s=document.querySelector("#say").innerText.split("\\n")[0]; if(o.at(-1)?.[1]!=s)o.push([n/20,s,__k4.st.rate]);}return o}')
