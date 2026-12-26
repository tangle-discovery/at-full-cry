"""True frame times on a graphics card, in every view and scene.   python page/tests/frame_rate.py PAGE.html [words]     (on the farm: page/tests/farm_rate.sh)
For each view: ms a frame when frames are drawn as fast as they can be and each is waited for (card and program together), then the program's own share, plain and with the processor held back six times (Chrome's own throttle, the usual stand-in for a middling phone).
It stops with exit 4 if the browser draws in software. A desktop card says nothing about a phone's graphics; the held-back processor says something about a phone's program time only."""
import sys, json, glob, os, shutil
from playwright.sync_api import sync_playwright
PAGE = os.path.abspath(sys.argv[1]); pick = sys.argv[2:]; exe = next(iter(sorted(glob.glob('tools/browsers/chromium-*/chrome-linux*/chrome'))), None) or shutil.which('chromium')
SIZES = [('phone', 390, 844, 3, True), ('laptop', 1440, 900, 2, False), ('4K', 3840, 2160, 1, False)]
S = [(v, f"k.go('{v}',1)") for v in ('whole', 'front', 'rods', 'under', 'fire')] + [('cut', "k.ui.cutSet('z',.02)")] + [(f, f"k.ui.follow('{f}')") for f in ('steam', 'force', 'heat')] + [(m, f"k.ctx.moments.start('{m}')") for m in 'fan lead hub crown rod early set'.split()] + [('cab', "document.querySelector('#cabb').click()"), ('apart', "k.order.enter&&k.ctx.m.steps&&k.order.enter(k.ctx.m.steps.length>>1)")]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=exe, args=['--no-sandbox', '--font-render-hinting=none', '--headless=new', '--ignore-gpu-blocklist', '--enable-gpu', '--use-gl=angle', '--use-angle=' + os.environ.get('ANGLE', 'gl-egl'), '--disable-gpu-vsync', '--disable-frame-rate-limit', '--allow-file-access-from-files']); out = {}
    for name, W, H, dpr, mob in SIZES:
        c = b.new_context(viewport=dict(width=W, height=H), device_scale_factor=dpr, is_mobile=mob, has_touch=mob); t = c.new_page(); t.set_default_timeout(180000); t.on('pageerror', lambda e: print('ERR', str(e)[:300])); t.goto('file://' + PAGE, wait_until='commit')
        t.wait_for_function("window.__k4", polling=50); live = t.evaluate('()=>performance.now()'); t.wait_for_function("window.__k4.ctx.m.stats.loaded==1", polling=50); full = t.evaluate('()=>performance.now()')
        r = t.evaluate("()=>{const g=__k4.R.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER)}"); print(f'{name} {W}x{H} at {t.evaluate("()=>__k4.R.getPixelRatio()")}: {r}; first drawn {live / 1000:.2f} s, all in {full / 1000:.2f} s', flush=True)
        if any(w in r.lower() for w in ('swiftshader', 'llvmpipe', 'software')): print('software drawing: nothing measured'); sys.exit(4)
        cdp = c.new_cdp_session(t); t.evaluate("()=>{__k4.st.hold=1}"); t.wait_for_timeout(300)
        M = """([s,n])=>{const k=__k4,c=k.ctx,g=k.R.getContext(),x=new Uint8Array(4); if(s!=null){ k.order?.leave?.(); k.ui.leave(); if(k.st.cut)k.ui.cutSet('z',null); if(document.body.classList.contains('cab')) document.querySelector('#cabb').click(); c.steaming(); k.st.rate=1; new Function('k',s)(k); window.qq=performance.now(); for(let i=0;i<40;i++) k.frame(qq+=16.7); }
          const all=[],own=[]; for(let i=0;i<n;i++){ const a=performance.now(); k.frame(qq+=16.7); const b=performance.now(); g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,x); all.push(performance.now()-a); own.push(b-a); } all.sort((a,b)=>a-b); own.sort((a,b)=>a-b); const q=(L,f)=>L[Math.floor(L.length*f)], z=c.m.stats; return [q(all,.5),q(all,.95),q(own,.5),q(own,.95),z.drawn,z.calls];}"""
        for v, js in S:
            if pick and v not in pick: continue
            try: a = t.evaluate(M, [js, 90])
            except Exception as e: print(f'  {v:7} NOT TRIED {str(e)[:140]}'); continue
            cdp.send('Emulation.setCPUThrottlingRate', dict(rate=6)); d = t.evaluate(M, [None, 40]); cdp.send('Emulation.setCPUThrottlingRate', dict(rate=1)); out[f'{name}/{v}'] = a + d[2:4]
            print(f'  {v:7} {a[0]:6.1f} ms a frame, {a[1]:6.1f} for the slowest one in twenty; program alone {a[2]:5.1f}, held back six times {d[2]:5.1f} and {d[3]:5.1f}; {a[4]} triangles, {a[5]} draws', flush=True)
        t.screenshot(path=f'page-rate-{name}.png'); c.close()
    json.dump(out, open('page-rate.json', 'w')); b.close()
