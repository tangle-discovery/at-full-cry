"""When does somebody first see her?   python page/tests/first_picture.py PAGE.html     (on the farm: farm_do.sh tests/first_picture.py PAGE.html)
Three moments, in seconds from the opening of the file: the still picture painted (the browser's own paint record), the live engine drawn, everything in. Each with the processor as it is, held back 4 and 8 times.
Then the still picture over a line of 1.6 Mbit/s with 150 ms delay and one of 9 Mbit/s, from a small server that sends the file as it is, unpacked. The still picture must be there within three seconds in every case: exit 1 if not.
Every case five times in a fresh browser window; the middle one and the worst are told. A held-back desktop is not a phone."""
import sys, os, glob, shutil, threading, functools, http.server, statistics as st
from playwright.sync_api import sync_playwright
PAGE = os.path.abspath(sys.argv[1]); N = int(os.environ.get('TIMES', 5)); exe = os.environ.get('CHROME') or next(iter(sorted(glob.glob('tools/browsers/chromium-*/chrome-linux*/chrome'))), None) or shutil.which('chromium')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Srv(http.server.ThreadingHTTPServer):
    def handle_error(self, *a): pass          # the browser hangs up once the still picture is there
srv = Srv(('127.0.0.1', 0), functools.partial(Q, directory=os.path.dirname(PAGE))); threading.Thread(target=srv.serve_forever, daemon=True).start()
SEEN = "window.__paint={};new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.identifier=='still'&&!__paint.still)__paint.still=e.renderTime||e.loadTime}).observe({type:'element',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.name=='first-contentful-paint')__paint.first=e.startTime}).observe({type:'paint',buffered:true});"  # element timing: Chrome leaves a picture that fills the window out of "largest paint"
bad = 0
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=exe, args=['--no-sandbox', '--headless=new', '--ignore-gpu-blocklist', '--enable-gpu', '--use-gl=angle', '--use-angle=' + os.environ.get('ANGLE', 'gl-egl')])
    for name, W, H, dpr, mob in (('phone', 390, 844, 3, True), ('laptop', 1440, 900, 2, False)):
        for what, rate, line in (('as it is', 1, None), ('held back 4 times', 4, None), ('held back 8 times', 8, None), ('line of 9 Mbit/s, held back 4 times', 4, 9), ('line of 1.6 Mbit/s, held back 4 times', 4, 1.6)):
            R = []
            for i in range(N):
                c = b.new_context(viewport=dict(width=W, height=H), device_scale_factor=dpr, is_mobile=mob, has_touch=mob); t = c.new_page(); t.set_default_timeout(240000); t.add_init_script(SEEN); d = c.new_cdp_session(t)
                if rate > 1: d.send('Emulation.setCPUThrottlingRate', dict(rate=rate))
                if line: d.send('Network.enable'); d.send('Network.emulateNetworkConditions', dict(offline=False, latency=150, downloadThroughput=line * 125000, uploadThroughput=line * 125000))
                t.goto(f'http://127.0.0.1:{srv.server_port}/{os.path.basename(PAGE)}' if line else 'file://' + PAGE, wait_until='commit')
                t.wait_for_function('window.__paint&&__paint.still&&__paint.first', polling=50); s = t.evaluate('()=>[__paint.first,__paint.still]')
                if not line: t.wait_for_function('window.__k4', polling=50); s.append(t.evaluate('()=>performance.now()')); t.wait_for_function('__k4.ctx.m.stats.loaded==1', polling=100); s.append(t.evaluate('()=>performance.now()'))
                if not i and not line and rate == 1: print(name, W, 'x', H, t.evaluate("()=>{const g=__k4.R.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):''}"), flush=True)
                R.append([x / 1000 for x in s]); c.close()
            z = list(zip(*R)); m = [f'{st.median(q):.2f} (worst {max(q):.2f})' for q in z]; late = max(z[1]) > 3; bad += late
            print(f'  {what}: still picture {m[1]}' + (f', live engine {m[2]}, all in {m[3]}' if not line else '') + ('   TOO LATE' if late else ''), flush=True)
    b.close()
sys.exit(1 if bad else 0)
