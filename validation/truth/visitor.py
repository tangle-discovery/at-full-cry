"""Loads the served trial page in one browser, touches what a visitor touches, and writes down every sentence that appears, in order of meeting.
   . ~/shop/env.sh; python dense/slot.py page python validation/truth/visitor.py OUTFOLDER"""
import sys, json, shutil, time
from playwright.sync_api import sync_playwright
out = sys.argv[1]; url = 'http://127.0.0.1:8741/'; log = []
TXT = """()=>{const v=e=>{if(!e)return '';const s=getComputedStyle(e);return s.display=='none'||s.visibility=='hidden'||s.opacity=='0'?'':e.innerText.trim()};
 const o={};for(const q of ['#name','#top','#say','#whisper','#now','#levers','#stepw','#stepn','#held'])o[q]=v(document.querySelector(q));
 o.world=[...document.querySelectorAll('#world *')].filter(e=>e.children.length==0||e.tagName=='BUTTON').map(e=>e.innerText&&e.innerText.trim()).filter(Boolean);
 o.dialog=[...document.querySelectorAll('dialog[open]')].map(d=>d.innerText).join('\\n');return o}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=shutil.which('chromium'), args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    t = b.new_context(viewport=dict(width=1440, height=900)).new_page(); t.set_default_timeout(60000)
    t.on('pageerror', lambda e: log.append(dict(act='PAGE ERROR', text=str(e)[:300])))
    n = [0]
    def note(act, wait=4000):
        t.wait_for_timeout(wait); r = t.evaluate(TXT); log.append(dict(act=act, **r)); n[0] += 1
        try: t.screenshot(path=f'{out}/{n[0]:02d}.png')
        except Exception as e: pass
        json.dump(log, open(out + '/visitor.json', 'w'), indent=1, ensure_ascii=False); print('==', act); [print('  ', k, '|', v) for k, v in r.items() if v]; sys.stdout.flush()
    def js(act, code, wait=4000):
        try: t.evaluate(code)
        except Exception as e: print('!!', act, str(e)[:200]); return
        note(act, wait)
    t.goto(url, wait_until='commit')
    try: t.wait_for_selector('body.full', state='attached', timeout=240000)
    except Exception: print('not full after 240 s')
    note('first sight', 6000)
    for f in ('steam', 'force', 'heat'): js('follow ' + f, f"document.querySelector('#name [data-f={f}]').click()", 6000)
    js('home', "document.querySelector('#home').click()")
    marks = t.evaluate("[...document.querySelectorAll('#world button')].map((e,i)=>[i,e.className,e.innerText])"); print('MARKS', marks)
    for i, c, x in marks:
        js(f'mark {i} {x!r}', f"document.querySelectorAll('#world button')[{i}].click()", 7000)
        for k in range(t.evaluate("document.querySelectorAll('#say nav:not([hidden]) button').length")):
            js(f'  answer {k}', f"(()=>{{const q=document.querySelectorAll('#say nav:not([hidden]) button')[{k}]; if(q&&!q.dataset.limits) q.click()}})()", 5000)
        js('home', "document.querySelector('#home').click()", 1500)
    js('how we know', "document.querySelector('#know [data-limits]').click()", 1500)
    t.evaluate("document.querySelectorAll('dialog').forEach(d=>d.close())")
    js('book', "document.querySelector('#book').showModal()", 1500)
    t.evaluate("document.querySelectorAll('dialog').forEach(d=>d.close())")
    js('cab', "document.querySelector('#cabb').click()", 8000)
    b.close()
