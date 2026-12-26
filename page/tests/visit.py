#!/usr/bin/env python3
"""Look at a page as a visitor does: by eye and by hand only. Every command ends with a picture and prints where it lies. Give each command up to three minutes.

  visit.py open phone [ADDRESS]     390 x 844, by finger      (ADDRESS as printed by page/serve.sh; http://127.0.0.1:8741/ if left out)
  visit.py open laptop [ADDRESS]    1440 x 900, by mouse
  visit.py tap X Y                  touch or click there; X from the left, Y from the top, in points of the picture
  visit.py drag X1 Y1 X2 Y2 [SECONDS]
  visit.py scroll X Y AMOUNT        laptop: wheel, down is positive.   phone: the finger moves up by AMOUNT
  visit.py pinch X Y FACTOR         phone: two fingers, 2 comes twice as close, 0.5 goes back
  visit.py key NAME                 laptop: ArrowRight, Tab, Enter, Escape ...
  visit.py wait SECONDS             only look on, 1 to 5 seconds of her time
  visit.py shot                     a picture, nothing else
  visit.py close
Phone and laptop can be open side by side: put the name first, e.g.  visit.py phone tap 200 400  (else the one opened last is meant).
Pictures: folder VISIT_OUT, or ~/render/visit . This computer has no graphics chip: the page moves here much more slowly than on a real phone or laptop. That is the computer, not the page. Between two commands she is held still, to spare the computer."""
import json, os, pathlib, shutil, socket, subprocess, sys, time
OUT = pathlib.Path(os.environ.get('VISIT_OUT', pathlib.Path.home() / 'render/visit')); OUT.mkdir(parents=True, exist_ok=True); SIZE = dict(phone=(390, 844), laptop=(1440, 900)); door = lambda n: OUT / f'.{n}.sock'

# between two commands the picture is held, so that drawing it does not take this computer from everybody else
STILL = "(()=>{const r=window.requestAnimationFrame.bind(window);let on=1,q=[];window.requestAnimationFrame=f=>on?r(f):(q.push(f),0);window.__let=v=>{on=v;if(v){const p=q;q=[];p.forEach(f=>r(f))}}})()"

def hold(name, url):
    from playwright.sync_api import sync_playwright
    W, H = SIZE[name]; phone = name == 'phone'; n = 0; errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('chromium'), args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'])
        c = b.new_context(viewport=dict(width=W, height=H), is_mobile=phone, has_touch=phone); t = c.new_page(); t.set_default_timeout(150000); t.on('pageerror', lambda e: errs.append(str(e)[:200])); s = c.new_cdp_session(t); t.add_init_script(STILL); t.goto(url, wait_until='commit'); t.wait_for_timeout(3000); t.screenshot(path=str(OUT / f'{name}-000-after-3-seconds.png'))
        try: t.wait_for_selector('body.full', state='attached', timeout=110000)          # all of her has arrived; on this computer that takes much longer than on a phone
        except Exception: pass
        touch = lambda kind, pts: s.send('Input.dispatchTouchEvent', dict(type=kind, touchPoints=[dict(x=x, y=y, id=i) for i, (x, y) in enumerate(pts)]))
        def path(f, secs):          # f(0..1) -> the fingers' places
            touch('touchStart', f(0)); k = max(4, int(secs * 5))
            for i in range(1, k + 1): touch('touchMove', f(i / k)); t.wait_for_timeout(secs * 1000 / k)
            touch('touchEnd', [])
        k = socket.socket(socket.AF_UNIX); door(name).unlink(missing_ok=True); k.bind(str(door(name))); k.listen(1)
        def look(frames, most):          # let her run until so many pictures have been drawn
            t.evaluate("([n,s])=>new Promise(d=>{const t0=performance.now();const f=()=>{n-->0&&performance.now()-t0<s*1000?requestAnimationFrame(f):d()};requestAnimationFrame(f)})", [frames, most])
        look(4, 60); t.evaluate('__let(0)')
        while True:
            g, _ = k.accept(); a = json.loads(g.makefile().readline()); what, v = a[0], a[1:]; say = ''
            try:
                t.evaluate('__let(1)')
                if what == 'tap': x, y = map(float, v); t.touchscreen.tap(x, y) if phone else t.mouse.click(x, y); t.wait_for_timeout(200)
                elif what == 'drag':
                    x, y, X, Y = map(float, v[:4]); secs = float(v[4]) if len(v) > 4 else .8
                    if phone: path(lambda q: [(x + (X - x) * q, y + (Y - y) * q)], secs)
                    else:
                        t.mouse.move(x, y); t.mouse.down()
                        for i in range(1, 7): t.mouse.move(x + (X - x) * i / 6, y + (Y - y) * i / 6); t.wait_for_timeout(secs * 1000 / 6)
                        t.mouse.up()
                    t.wait_for_timeout(200)
                elif what == 'scroll':
                    x, y, d = map(float, v)
                    if phone: path(lambda q: [(x, y - d * q)], .6)
                    else: t.mouse.move(x, y); [(t.mouse.wheel(0, d / 5), t.wait_for_timeout(60)) for _ in range(5)]
                    t.wait_for_timeout(200)
                elif what == 'pinch':
                    x, y, f = map(float, v); r = 130 if f < 1 else 130 / min(f, 6)
                    if phone: path(lambda q: [(x - r * f ** q, y), (x + r * f ** q, y)], .8); t.wait_for_timeout(200)
                    else: say = 'pinch is for the phone; use scroll'
                elif what == 'key': t.keyboard.press(v[0]); t.wait_for_timeout(1000)
                elif what == 'wait': look(max(1, int(float(v[0]) * 5)), 100)
                elif what not in ('shot', 'close'): say = 'unknown command; visit.py alone prints the list'
                n += 1; look(3 if what == 'shot' else 6, 45); t.evaluate('__let(0)'); f = OUT / f'{name}-{n:03d}-{what}.png'; t.screenshot(path=str(f)); say += (' ' if say else '') + str(f)
                if errs: say += '\nthe page reported an error: ' + '; '.join(errs); errs.clear()
            except Exception as e: say = 'did not work: ' + str(e)[:300]
            try: g.sendall(say.encode()); g.close()
            except OSError: pass          # whoever asked did not wait for the answer
            if what == 'close': break
        b.close(); door(name).unlink(missing_ok=True)

def ask(name, a):
    k = socket.socket(socket.AF_UNIX); k.settimeout(400); k.connect(str(door(name))); k.sendall((json.dumps(a) + '\n').encode()); r = b''
    while d := k.recv(4096): r += d
    return r.decode()

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == '_hold': hold(a[1], a[2]); sys.exit()
    last = OUT / '.last'; name = a.pop(0) if a[0] in SIZE else last.read_text() if last.exists() else 'phone'
    if a and a[0] == 'open':
        name = a[1] if len(a) > 1 and a[1] in SIZE else name; url = a[2] if len(a) > 2 else 'http://127.0.0.1:8741/'
        if door(name).exists():
            try:
                ask(name, ['close']); t0 = time.time()
                while door(name).exists() and time.time() - t0 < 60: time.sleep(.3)
            except OSError: pass
            door(name).unlink(missing_ok=True)
        q = subprocess.Popen([sys.executable, __file__, '_hold', name, url], stdout=open(OUT / f'{name}.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True); last.write_text(name); t0 = time.time()
        while not door(name).exists() and time.time() - t0 < 170 and q.poll() is None: time.sleep(.5)
        if q.poll() is not None: sys.exit('the browser did not start: ' + (OUT / f'{name}.log').read_text()[-400:] + '\n(in this workshop first do:  . ~/shop/env.sh)')
        a = ['shot']
    if not a: print(__doc__); sys.exit(2)
    last.write_text(name)
    try: r = ask(name, a)
    except OSError: r = f'the {name} is not open: visit.py open {name}'
    print(r); sys.exit(0 if '.png' in r else 1)
