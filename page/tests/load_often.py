"""Loads the page many times, several at once, at every size, some with the processor held back, and says every error and every load that ends without parts list, notes or order.   python page/tests/load_often.py PAGE.html [times]     on the farm through farm_do.sh"""
import sys, os, time, shutil, collections; from concurrent.futures import ProcessPoolExecutor; from playwright.sync_api import sync_playwright
PAGE = os.path.abspath(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 48; S = [(390, 844), (768, 1024), (1440, 900)]
def work(w):
    out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('chromium'), args=(os.environ.get('CHROME_ARGS') or '--no-sandbox --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader').split())
        for i in range(w, N, 6):
            t0 = time.time(); W, H = S[i % 3]; c = b.new_context(viewport=dict(width=W, height=H), offline=True); t = c.new_page(); t.set_default_timeout(60000); errs = []; t.on('pageerror', lambda e: errs.append((str(e) + ' ' + (e.stack or ''))[:600])); rate = (1, 4, 1, 8)[i // 3 % 4]; c.new_cdp_session(t).send('Emulation.setCPUThrottlingRate', dict(rate=rate))
            try:
                t.goto('file://' + PAGE, wait_until='commit'); t.wait_for_function("window.__k4&&__k4.ctx.m&&__k4.ctx.m.ready", polling=20); print(f'{i:3} {W}x{H} {rate}x live {time.time() - t0:.1f} s', flush=True); t.evaluate("()=>{const s=window.SET={}; __k4.ctx.m.ready.then(()=>s.m=1,e=>s.m=String(e.stack||e)); (__k4.ctx.parts?.ready||Promise.resolve()).then(()=>s.p=1,e=>s.p=String(e.stack||e)); }"); q = None
                for _ in range(200):                                       # a promise that never settles must show as a fault, not as silence
                    q = t.evaluate('()=>({...SET,loaded:__k4.ctx.m.stats.loaded})')
                    if 'm' in q and 'p' in q: break
                    t.wait_for_timeout(250)
                if q.get('m') != 1 or q.get('p') != 1: raise Exception(f'never ready: {q}')
               
                r = t.evaluate("()=>{const k=__k4,m=k.ctx.m; for(let i=0;i<4;i++) k.frame(performance.now()+i*17); return {kinds:!!m.kinds,steps:m.steps?.length||0,order:!!k.order,notes:Object.keys(k.ctx.parts.by||{}).length}}")
            except Exception as e: r = {'failed': str(e)[:500]}
            out.append((f'{W}x{H} held back {rate}x', r, errs)); print(f'{i:3} {W}x{H} {rate}x {time.time() - t0:5.1f} s', r, errs[:1], flush=True); c.close()
        b.close()
    return out
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as x: R = [q for l in x.map(work, range(6)) for q in l]
    whole = collections.Counter(str(r) for _, r, e in R); [print(n, k) for k, n in whole.most_common()]; best = whole.most_common(1)[0][0]; bad = [q for q in R if q[2] or str(q[1]) != best or not q[1].get('steps')]
    for q in bad[:6]: print('BAD', *q)
    print(f'{len(R)} loads, {len(bad)} bad'); sys.exit(1 if bad else 0)
