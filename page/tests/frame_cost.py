"""What a frame costs in each view and scene, on the software renderer:   python page/tests/frame_cost.py [phone|tablet|laptop] [words]     PAGE=file.html
Processor seconds of the browser's drawing process, so a crowded computer changes them little; the last column compares with the whole engine. No phone and no graphics card was here: this says which view is heavy, not how fast it runs."""
import os, sys, pathlib, shutil
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; PAGE = pathlib.Path(os.environ.get('PAGE', HERE.parent / 'index.html')).resolve(); SIZE = dict(phone=(390, 844), tablet=(768, 1024), laptop=(1440, 900)); a = sys.argv[1:]; size = next((x for x in a if x in SIZE), 'phone'); pick = [x for x in a if x not in SIZE]
S = [(v, f"k.go('{v}',1)") for v in ('whole', 'front', 'rods', 'under', 'fire')] + [('cut', "k.ui.cutSet('z',.02)")] + [(k, f"k.ui.follow('{k}')") for k in ('steam', 'force', 'heat')] + [(m, f"k.ctx.moments.start('{m}')") for m in 'fan lead hub crown rod early set'.split()] + [('cab', "document.querySelector('#cabb').click()"), ('apart', 'k.order.enter(0)')]
def cpu(tag):                                                                   # processor seconds of our own browser: the process with the mark on its command line and all that descend from it
    S, own = {}, set()
    for p in os.listdir('/proc'):
        if p.isdigit():
            try:
                f = open(f'/proc/{p}/stat').read().rsplit(')', 1)[1].split(); S[p] = (f[1], int(f[11]) + int(f[12]))
                if tag in open(f'/proc/{p}/cmdline').read(): own.add(p)
            except (OSError, IndexError): pass
    while True:
        new = {p for p, (q, _) in S.items() if q in own} - own
        if not new: return sum(S[p][1] for p in own if p in S) / os.sysconf('SC_CLK_TCK')
        own |= new
with sync_playwright() as pw:
    tag = f'framecost{os.getpid()}'; b = pw.chromium.launch(executable_path=shutil.which('chromium'), args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', f'--user-agent-product={tag}']); W, H = SIZE[size]; t = b.new_page(viewport=dict(width=W, height=H)); t.set_default_timeout(600000)
    t.add_init_script("{const q=requestAnimationFrame.bind(window); window.requestAnimationFrame=f=>window.stopped?(window.kept=f,0):q(f)}"); t.goto(PAGE.as_uri(), wait_until='commit'); t.wait_for_function("window.__k4&&__k4.ctx.m&&__k4.ctx.m.stats.loaded==1", polling=1000); t.evaluate("()=>{window.stopped=1; __k4.st.hold=1; __k4.R.setPixelRatio(1); __k4.size()}"); t.wait_for_timeout(1500); base = None
    for n, js in S:
        if pick and n not in pick + ['whole']: continue
        try: t.evaluate("s=>{const k=__k4,c=k.ctx; k.order?.leave?.(); k.ui.leave(); if(k.st.cut)k.ui.cutSet('z',null); if(k.st.cab) document.querySelector('#cabb').click(); c.steaming(); k.st.rate=1; new Function('k',s)(k); let q=performance.now(); const r=k.R.render; k.R.render=()=>{}; for(let i=0;i<30;i++) k.frame(q+=62); k.R.render=r; k.frame(q+=16); k.R.getContext().finish(); const g=k.R.getContext(),x=new Uint8Array(4); g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,x); window.qq=q;}", js)
        except Exception as e: print(f'{n:8} NOT TRIED: {str(e)[:120]}', flush=True); continue
        c0 = cpu(tag); r = t.evaluate("()=>{const k=__k4,g=k.R.getContext(),x=new Uint8Array(4); for(let i=0;i<1;i++){ k.frame(qq+=16); g.finish(); g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,x);} const s=k.ctx.m.stats; return [s.triangles,s.drawn,s.calls]}"); c = cpu(tag) - c0; base = base or c
        print(f'{n:8} {c:7.2f} s of processor a frame, {c / base:5.1f} x the whole engine   triangles, drawn, calls {r}', flush=True)
    b.close()
