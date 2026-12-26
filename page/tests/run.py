#!/usr/bin/env python
"""The page, tried by a browser. One command, split over several browsers at once:
    python page/tests/run.py                    page/index.html
    PAGE=file.html python page/tests/run.py     another build
    python page/tests/run.py card endings       only tests whose name has one of these words
Each test names the fault it guards against (making/faults-found.md, NEXT.md). A test that cannot be tried says NOT TRIED and is not a pass. Exit 1: something failed. Exit 3: nothing failed, but something was not tried.
Chromium draws in software here: no phone and no graphics card has been tried, and no test says anything about their speed."""
import os, re, sys, time, json, shutil, subprocess, pathlib, io, threading
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent; PAGE = pathlib.Path(os.environ.get('PAGE', HERE.parent / 'index.html')).resolve(); SHOTS = os.environ.get('SHOTS')
SIZES = dict(phone=(390, 844), tablet=(768, 1024), laptop=(1440, 900)); T = []
class NotTried(Exception): pass
def test(*sizes, w=1):
    def d(f): T.extend((f.__name__, s, f, w) for s in sizes); return f
    return d
JS = """()=>{const k=__k4; k.st.hold=1; k.R.setPixelRatio(1); k.size(); k.clock=performance.now();
 window.run=(n,draw=0)=>{const q=k.R.render; for(let i=0;i<n;i++){k.clock+=50; if(!(draw&&i==n-1))k.R.render=()=>{}; else k.R.render=q; k.frame(k.clock);} k.R.render=q; if(draw)k.R.getContext().finish();};
 window.settle=()=>{run(2); const e=k.eye,g=k.goal; k.ctx.go({},1); for(const q of ['th','ph','r','f']) e[q]=g[q]; e.t.copy(g.t); k.ui.sp.fresh=1; run(3); for(const q of ['th','ph','r','f']) e[q]=g[q]; e.t.copy(g.t); k.ui.sp.fresh=1; run(1);};
 window.anew=()=>{const c=k.ctx; k.order?.leave?.(); k.ui.leave(); if(k.st.cut)k.ui.cutSet('z',null); c.steaming(); k.st.rate=1; k.ui.hush(); k.go('whole',1); run(2);};
 window.card=()=>{const e=document.querySelector('#say'),r=e.getBoundingClientRect(); return e.classList.contains('on')?[r.left,r.top,r.right,r.bottom]:null;}; /* while it still fades in */
 window.box=s=>{const e=document.querySelector(s); if(!e) return null; const c=getComputedStyle(e), r=e.getBoundingClientRect(); return c.display=='none'||c.visibility=='hidden'||+c.opacity<.05||!r.width?null:[r.left,r.top,r.right,r.bottom];};
 window.at=(x,y,z)=>{const q=k.ui.px(k.ctx.D(x,y,z)); return [q.x,q.y,q.ok];};}"""
class P:
    def __init__(s, t, size): s.t, s.size, s.W, s.H = t, size, *SIZES[size]
    def js(s, c, *a): return s.t.evaluate(c, *a)
    def run(s, n=10, draw=0): s.js('([n,d])=>run(n,d)', [n, draw])
    def pic(s, name=None):
        import numpy as np; from PIL import Image
        s.run(1, 1); b = s.t.screenshot(path=f'{SHOTS}/{s.size}-{name}.png' if SHOTS and name else None); return np.asarray(Image.open(io.BytesIO(b)).convert('RGB')).astype(int)
    def order(s):
        if not s.js('()=>!!__k4.ctx.m.steps'): raise NotTried('this page carries no order')
MOMENTS = 'fan lead hub crown rod slip early set'.split()
# ------------------------------------------------------------------ what a stranger met
@test('phone', 'laptop')
def nothing_from_outside(p): "one file, no request to any network"; r = [u for u in p.t.asked if not u.startswith(('file:', 'blob:', 'data:'))]; assert not r, r[:3]; assert PAGE.stat().st_size < 7_200_000, f'{PAGE.stat().st_size:,} bytes'
@test('phone', 'laptop', w=3)
def no_view_goes_black(p):
    "NEXT.md: the road view goes black"; bad = []
    for v in ['whole', 'rods', 'front', 'fire', 'under']:
        p.js('v=>{anew();__k4.go(v,1);run(3)}', v); a = p.pic('view-' + v); d = (a.sum(2) < 24).mean()
        if d > .45: bad.append(f'{v}: {d:.0%} black')
    assert not bad, bad
@test('phone', 'laptop', w=3)
def moments_look_at_their_subject(p):
    "NEXT.md: lands in a confusing close-up. The thing spoken of is on the screen, not under the words, and the eye is not inside a part"; bad = []
    for m in MOMENTS:
        r = p.js("""m=>{anew(); const k=__k4,c=k.ctx; c.moments.start(m); settle(); const q=k.ui.px(c.moments.at()), s=card(), g=box('#strip'); let near=9e9; for(let i=1;i<6;i++)for(let j=1;j<6;j++){const h=c.m.pick(i/3-1,j/3-1,k.cam); if(h) near=Math.min(near,h.point.distanceTo(k.cam.position));} const o={x:q.x,y:q.y,ok:q.ok,s,g,near}; return o;}""", m)
        if not (r['ok'] and 0 < r['x'] < p.W and 0 < r['y'] < p.H): bad.append(f'{m}: its subject is off the screen')
        elif r['s'] and r['s'][0] < r['x'] < r['s'][2] and r['s'][1] < r['y'] < r['s'][3]: bad.append(f'{m}: the words lie on it')
        elif r['g'] and r['y'] > r['g'][1]: bad.append(f'{m}: the levers lie on it')
        if r['near'] < .4: bad.append(f"{m}: a part {r['near']:.2f} m before the eye")
        if SHOTS: p.pic('moment-' + m)
    assert not bad, bad
@test('phone', 'tablet', 'laptop')
def the_pressure_says_how_it_was_checked(p):
    "The computed pressure in her cylinders never stands without these words beside it, clear of the text and the levers"
    want = 'We know no printed card of hers. The method was held against the cards of the E6s and E3sd.'; bad = []
    for m in ['early', 'lead']:
        r = p.js("""m=>{anew(); const k=__k4,c=k.ctx; c.moments.start(m); settle(); if(m=='lead'){ const push=()=>[...document.querySelectorAll('#say nav button')].find(b=>b.innerText.includes('push it')); for(let i=0;i<600&&!push();i++){ k.st.rate=.05; run(2); } [...document.querySelectorAll('#say nav button')].find(b=>b.innerText.includes('push it')).click(); settle(); run(60); } const M=c.moments, e=document.querySelector('#held'), b=e.getBoundingClientRect(), C=M.sheet.position.clone(); C.y-=.5; const q=k.ui.px(C); const a=k.ui.px(C.clone().add({x:-.875,y:1,z:0})), z=k.ui.px(C.clone().add({x:.875,y:0,z:0})); return {card:M.sheet.visible,on:!e.hidden,t:e.innerText,b:[b.left,b.top,b.right,b.bottom],edge:q.y,sheet:[a.x,a.y,z.x,z.y],s:card(),g:box('#strip')}; }""", m); b, s, g = r['b'], r['s'], r['g']
        if not (r['card'] and r['on'] and r['t'] == want): bad.append(f'{m}: the words are not there: {r}')
        elif abs(b[1] - r['edge']) > 12 or b[0] < 0 or b[2] > p.W or (g and b[3] > g[1]): bad.append(f'{m}: not at the card, or off the screen: {r}')
        elif s and any(b[0] < s[2] and b[2] > s[0] and b[1] < s[3] and b[3] > s[1] for b in (b, r['sheet'])): bad.append(f'{m}: the text lies on the diagram or its words: {r}')
        p.pic('held-' + m)
    r = p.js("()=>{anew(); const k=__k4, c=k.ctx, w=c.flows.way('steam').find(q=>q.n=='cylinder'); k.ui.follow('steam'); c.flows.i=c.flows.w.indexOf(c.flows.w.find(q=>q.n=='cylinder')); c.flows.stand(); settle(); const said=document.querySelector('#say .foot').innerText; k.ui.follow(null); return [said,!document.querySelector('#held')?.offsetParent&&document.querySelector('#held').hidden]}")
    if want not in r[0] or not r[1]: bad.append(f'the steam path, or the words stay when the card is gone: {r}')
    assert not bad, bad
@test('phone')
def no_power_before_a_turn_is_measured(p):
    "After a standing start the line under her names no horsepower until one whole turn has been measured, and never 0 while she pulls"
    r = p.js(r"""()=>{anew(); const k=__k4,c=k.ctx,L=k.L,o=[]; const say=()=>k.ui.now(); o.push(['steaming',say()]); c.moments.start('set'); run(1); const th=L.e.th, T=2*Math.PI; let first=null; for(let i=0;i<400;i++){ run(1); const s=say(); if(/horsepower/.test(s)&&first==null) first={s,whole:Math.floor(L.e.th/T)-Math.floor(th/T)}; if(/[^\d,]0.horsepower/.test(s)) o.push(['zero',s]); } o.push(['first',first]); return o; }""")
    print('   ', r); assert 'horsepower' in r[0][1] and r[-1][0] == 'first' and r[-1][1] and r[-1][1]['whole'] >= 2 and len(r) == 2, r
@test('phone', 'laptop')
def the_limits_are_one_step_away(p):
    "dense/LIMITS.md word for word behind 'How we know', on the screen from the start; its first line says that nothing here has been built; where the lines on trying a part come from"
    r = p.js("""()=>{anew(); const e=document.querySelector('#know button'), b=e.getBoundingClientRect(), hit=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2)===e; e.click(); const d=document.querySelector('#limits'), t=d.innerText; const o={hit,open:d.open,first:d.querySelector('.first').innerText,t,wide:d.scrollWidth-d.clientWidth}; return o; }""")
    p.pic('limits'); shut = p.js("()=>{const d=document.querySelector('#limits'); d.querySelector('.x').click(); return !d.open}"); flat = lambda q: re.sub(r'\s+', ' ', re.sub(r'[`*]', '', q)).strip(); want = [flat(l[2:]) for l in (ROOT / 'dense/LIMITS.md').read_text().split('\n') if l.startswith('- ')]; t = flat(r['t']); gone = [w[:60] for w in want if w not in t]
    assert '20,963' not in t and '21,858 of 35,546' in t, 'an older trial is told as the last'
    assert r['hit'] and r['open'] and shut and r['first'] == 'Nothing here has been built.' and not gone and r['wide'] <= 0, (r['hit'], r['open'], shut, r['first'], gone, r['wide'])
@test('phone', 'tablet')
def card_clear_of_chimney(p):
    "NEXT.md: on a phone the card covers the chimney"; p.js('()=>anew()'); bad = []
    for what, go in [('the opening words', '0'), ('an answer', "k.ui.speak({title:'A title',body:'Words that go on for as long as the longest of them do, which is about this much, or perhaps a line more than that.',at:()=>k.ctx.D(0,-44,40),links:[['one',()=>0],['two',()=>0]]})"), ('the order', "k.ctx.m.steps&&k.order.enter()")]:
        r = p.js("async g=>{const k=__k4; new Function('k',g)(k); settle(); await new Promise(r=>setTimeout(r,450)); /* a card that goes fades for .3 s */ return {a:at(184,0,184),b:[box('#say'),box('#stepw'),box('#name')]}}", go); x, y, _ = r['a']
        for b in r['b']:
            if b and b[0] < x < b[2] and b[1] - 40 < y < b[3] - 2: bad.append(f'{what}: stack top at y {y:.0f}, words end at {b[3]:.0f}')
    p.pic('card-order'); assert not bad, bad
@test('phone', 'tablet', 'laptop')
def nothing_covers_the_levers(p):
    "NEXT.md: the shop covers the levers"; bad = []
    for m in [None] + MOMENTS:
        r = p.js("m=>{anew(); if(m){__k4.ctx.moments.start(m);} settle(); return {l:box('#levers'),s:box('#say'),w:box('#whisper'),d:document.documentElement.scrollWidth}}", m)
        for k in 'sw':
            a, b = r[k], r['l']
            if a and b and a[0] < b[2] and b[0] < a[2] and a[3] > b[1]: bad.append(f'{m}: {k} reaches {a[3] - b[1]:.0f} px into the levers')
        if r['d'] > p.W: bad.append(f'{m}: page wider than the screen')
    assert not bad, bad
@test('phone', 'laptop')
def nothing_left_behind(p):
    "NEXT.md: a false diagonal card after leaving. Nothing a moment drew may stay"; bad = []
    for m in MOMENTS:
        r = p.js("""m=>{anew(); const k=__k4,c=k.ctx,o=c.moments; o.start(m); run(20); o.showCard=1; run(3); k.ui.leave(); run(4); const v=[]; for(const [n,q] of [['sheet',o.sheet],['dot',o.dot],['rod',o.fillM],['arrow',o.arrow?.g]]) if(q?.visible) v.push(n); for(const [n,l] of [['card',o.card.flat()],['hub',o.hub],['bow',o.bow]]) if(l.some(q=>q.visible)) v.push(n); if(k.L.e.valveOff||k.L.solidRod||k.L.mu0!=.27) v.push('a changed engine'); return v;}""", m)
        if r: bad.append(f'{m}: {r}')
    assert not bad, bad
@test('phone', 'laptop')
def no_fire_outside_the_firebox(p):
    "NEXT.md: a strip of fire under the cab"; import numpy as np; p.js('()=>{anew(); k=__k4; k.st.rate=0; run(3)}'.replace('k=__k4', 'const k=__k4')); a = p.pic('fire-whole'); hot = lambda a: (a[..., 0] > 225) & (a[..., 1] > 90) & (a[..., 2] < 90); assert hot(a).sum() < 40, f'{hot(a).sum()} fiery points on the closed engine'
    p.js("()=>{const k=__k4; k.ui.side(); k.ui.cutTo(0); k.go({t:k.ctx.D(-190,0,95),th:0,ph:2,r:16,f:34},1); run(6)}"); a = p.pic('fire-cut'); b = p.js('()=>[at(-262,0,52),at(-78,0,165)]'); y, x = np.nonzero(hot(a)); o = (x < b[0][0] - 3) | (x > b[1][0] + 3) | (y > b[0][1] + 3) | (y < b[1][1] - 3); L = [[int(u), int(w)] for u, w in zip(x[o], y[o])]; out = len(L); print(f'    {len(L)} fiery points outside', p.js("L=>{const o={}; for(const [x,y] of L){const k=__k4,h=k.ctx.m.pick(x/innerWidth*2-1,1-y/innerHeight*2,k.cam),q=h&&k.ctx.m.kinds[h.kind],n=q?q.sub+'/'+q.name+' '+q.mat:'nothing'; o[n]=(o[n]||0)+1;} return o}", L)); assert len(x) > 200, 'no fire in the cut firebox'; assert out < 30, f'{out} fiery points outside the firebox'
    p.js("()=>{const k=__k4; k.go({t:k.ctx.D(-190,0,95),th:52,ph:4,r:12,f:34},1); k.ui.cutSet('x',k.ctx.D(-190,0,0).x); run(6)}"); a = p.pic('fire-across'); b = p.js('()=>[at(-190,-45,60),at(-190,45,60)]'); edge = max(b[0][0], b[1][0]); y, x = np.nonzero(hot(a)); out = (x > edge + 6).sum(); assert out < 30, f'cut across: {out} fiery points hang where she was cut away'
@test('laptop')
def dark_iron_does_not_sparkle(p):
    "faults-found.md W12: bolt heads and board rivets sparkle white"; import numpy as np; bad = []
    p.js("()=>{anew();const q=document.createElement('style');q.id='bare';q.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(q);const k=__k4;k.st.rate=0;}")   # the page's own letters are bright points too: 95 of 100 counted on 24 Dec were letters
    for v in ['whole', 'front']:
        worst = (0, 0, {})
        for deg in (0, 70, 140, 250):                                      # where the wheels stop decides what shines
            p.js('([v,d])=>{const k=__k4;k.go(v,1);k.st.bar=d*Math.PI/180;k.ctx.moments.g.scale.setScalar(1e-6);k.ctx.moments.done={};run(2)}', [v, deg]); a = p.pic(f'sparkle-{v}-{deg}').max(2)[120:680]; m = np.median(np.stack([np.roll(np.roll(a, i, 0), j, 1) for i in (-2, 0, 2) for j in (-2, 0, 2)]), 0); L = list(zip(*map(list, np.nonzero(((a > 215) & (m < 80))[3:-3, 3:-3]))))
            # whose points are they? White figures, brass, bright rods and glass may be bright: iron and paint may not
            N = p.js("L=>{const k=__k4,m=k.ctx.m,o={}; for(const [x,y] of L){const h=m.pick(x/innerWidth*2-1,1-y/innerHeight*2,k.cam), q=h&&m.kinds[h.kind]; if(q&&!/^(white|gold|red|brass|bronze|copper|glass|ground|turned|gauge_face)$/.test(q.mat)){const n=q.sub+'/'+q.name+' '+q.mat; o[n]=(o[n]||0)+1;}} return o;}", [[int(u) + 3.5, int(w) + 123.5] for w, u in L]); n = sum(N.values())
            if n >= worst[0]: worst = (n, deg, dict(sorted(N.items(), key=lambda q: -q[1])[:6]))
        print(f'    {v}: at worst {worst[0]} lone bright points on iron or paint, crank at {worst[1]}', worst[2])
        if worst[0] > 25: bad.append(f'{v}: {worst[0]} lone bright points on dark iron')
    p.js("()=>{document.querySelector('#bare').remove();__k4.st.bar=null;__k4.ctx.moments.g.scale.setScalar(1)}"); assert not bad, bad
# ------------------------------------------------------------------ endings and advice
@test('phone', 'laptop', w=2)
def endings(p):
    "NEXT.md: the endings were never tried"; bad = []
    end = """([how])=>{anew(); const k=__k4,L=k.L; L.auto=0; const go=(s,f)=>{for(let i=0;i<s*20&&!L.dead;i++){f&&f(); L.advance(.05);}};
      if(how=='dry'){L.inj=0; go(5400,()=>{L.inj=0; if(L.B<500) L.B=800;});} if(how=='cold'){L.inj=0; go(5400,()=>{ if(L.B<500) L.B=800; L.inj=L.crownT>900||L.level<L.A.crownWater-250?1:0; });} if(how=='full'){go(5400,()=>{L.inj=1; if(L.B<500) L.B=800;});}
      const why=L.dead; run(4); const t=document.querySelector('#say').innerText, b=[...document.querySelectorAll('#say button')].find(b=>/raise steam/.test(b.innerText)), now=document.querySelector('#now').innerText; b&&b.click(); run(12); return {why,t,now,b:!!b,dead:L.dead,v:L.v,p:L.p,rate:k.st.rate};}"""
    seen = set()
    for how in ['dry', 'cold', 'full']:
        r = p.js(end, [how])
        if not r['why']: bad.append(f'{how}: she never came to harm'); continue
        seen.add(r['why']); print('   ', how, '->', r['why'], '|', r['t'][:70].replace('\n', ' / '))
        if len(r['t']) < 60: bad.append(f'{how}: no words for "{r["why"]}"')
        if not r['b']: bad.append(f'{how}: no way back')
        elif r['dead'] or not r['v'] > 5 or r['rate'] != 1: bad.append(f'{how}: steam was not raised again')
    assert not bad, bad
@test('laptop')
def sand_is_named_at_the_right_time(p):
    "NEXT.md: sand advice comes at the wrong time. Never told to sand wheels that spin under steam, nor when the wheels hold"; r = p.js("""()=>{anew(); const k=__k4,L=k.L,c=k.ctx,o=c.moments,said=[]; const sp=k.ui.speak.bind(k.ui), wh=k.ui.whisper.bind(k.ui); k.ui.speak=s=>{said.push([(Math.abs(L.om*L.R)-Math.abs(L.v))*2.237,L.throttle,typeof s.body=='function'?s.body():s.body]);sp(s)}; k.ui.whisper=t=>{said.push([(Math.abs(L.om*L.R)-Math.abs(L.v))*2.237,L.throttle,t]);wh(t)};
      L.stand(); L.throttle=1; L.mu0=.12; for(let i=0;i<6;i++){o.lastTell=-99;o.t+=30;run(30);k.ui.hush();} L.throttle=0; for(let i=0;i<8;i++){o.lastTell=-99;o.t+=30;run(30);k.ui.hush();} L.mu0=.27; L.stand(); L.setCut(12); L.throttle=1; L.brake=0; run(400); L.throttle=0; delete k.ui.speak; delete k.ui.whisper; anew(); return said;}"""); bad = [q for q in r if 'sand' in q[2].lower() and q[0] > 1 and q[1] > .12 and not q[2].startswith('Do not sand')] + [q for q in r if 'Sand?' in q[2]]; print(f'    {len(r)} sayings heard'); assert r, 'she said nothing'; assert not bad, bad[:2]
@test('laptop')
def standing_is_explained(p):
    "NEXT.md: steam use while standing is not explained"; r = p.js("()=>{anew(); const k=__k4; k.L.stand(); k.L.throttle=0; k.L.brake=1; run(200); const a=document.querySelector('#now').innerText; k.ui.follow('steam'); run(40); const b=document.querySelector('#say').innerText; k.ui.follow('heat'); run(40); const c=document.querySelector('#say').innerText; return [a,b,c]}"); print('   ', r); assert 'tand' in r[0]; assert any(w in ' '.join(r) for w in ('blower', 'no steam goes', 'hardly any steam', 'No steam')), 'nothing says where the steam goes while she stands'; assert 'as she works now' not in r[2], 'she is said to work while she stands'
@test('phone', 'laptop')
def valves_set_by_hand(p):
    "CREW point 3: put wrong her beats are uneven; set by hand or by the shop's steps they come even, in the numbers and in the running engine; leaving puts everything back"
    r = p.js("""()=>{anew(); const k=__k4,L=k.L,o=k.ctx.moments, B=w=>[...document.querySelectorAll('#say nav button')].find(b=>b.innerText.startsWith(w)), out={}, dev=()=>Math.max(...o.gaps.gaps.map(g=>Math.abs(g-90)));
      const heard=()=>{ const J=[]; let a=L.e.th; const t=a+4*Math.PI; while(L.e.th<t){ L.advance(.0006); J.push([L.e.th,L.e.J]); } const pk=[]; for(let i=30;i<J.length-30;i++){ let top=1; for(let d=-30;d<=30;d++) if(J[i+d][1]>J[i][1]) {top=0;break;} if(top&&(!pk.length||J[i][0]-pk[pk.length-1]>.3)) pk.push(J[i][0]); } const g=pk.slice(1).map((x,i)=>(x-pk[i])*180/Math.PI); return Math.max(...g)-Math.min(...g); };
      const plain=L.e.valve; o.start('set'); run(40); out.before=dev(); out.heardBefore=heard(); B('find').click(); run(3); for(let i=0;i<3;i++){ document.querySelector('#say nav button').click(); run(3); }
      // right side by hand: walk each slider to where the four agree best
      const spread=()=>o.vs.spread(0), I=[...document.querySelectorAll('#sayx input')]; out.sliders=I.length; for(let n=0;n<40&&o.vs&&spread()>=o.vs.goal-.002;n++) for(const e of I){ let best=[spread(),e.value]; const v0=+e.value; for(const d of [-.06,-.03,-.01,.01,.03,.06]){ e.value=v0+d; e.dispatchEvent(new Event('input')); if(spread()<best[0]) best=[spread(),e.value]; } e.value=best[1]; e.dispatchEvent(new Event('input')); } run(2); out.right=spread(); out.t1=document.querySelector('#say h2').innerText; B('the left').click(); run(3); (B('do it as')||B('show me')).click(); run(700); out.left=o.vs.spread(1); out.t2=document.querySelector('#say h2').innerText; B('hear her').click(); run(60); out.after=dev(); out.heardAfter=heard(); const say=()=>{ run(6); return document.querySelector('#say p').innerText; }; out.words=say(); out.pace=L.om*60/2/Math.PI; out.curve=!!document.querySelector('#sayx .f'); B('lever full out').click(); run(20); out.full=dev(); out.fullWords=say(); B('lever pulled back').click(); run(20); out.short=dev(); out.shortWords=say(); L.setCut(55); run(20); out.otherWords=say(); out.noCurve=!document.querySelector('#sayx .f'); o.leave(); run(2); out.back=L.e.valve===plain&&!L.e.valveOff&&!document.querySelector('#sayx'); return out; }"""); print('   ', r)
    assert r['before'] > 7 and r['full'] < 2 and r['after'] < 5 < r['short'] and r['sliders'] == 3 and r['back'], r
    assert 45 < r['pace'] < 75 and r['noCurve'] and r['curve'] and 'nearly alike in strength' in r['words'] and '%' not in r['words'] and 'simple model' in r['words'] and 'nearly even' in r['fullWords'] and 'she limps' in r['shortWords'] and ' lb ' not in r['otherWords'], r
    assert not any('perfectly' in r[k] or 'four even' in r[k].lower() for k in r if k.endswith('ords')), r; assert r['t1'] == r['t2'] == 'Equal.', r; assert r['heardAfter'] < .6 * r['heardBefore'], r
@test('phone')
def drawn_is_what_the_books_say(p):
    "brown band round the boiler, 24 Dec: the buffer on the screen held 8 triangles of a jacket that the page believed to be 302"; r = p.js("()=>__k4.ctx.m.check()"); print('   ', r); assert r['pieces'] > 5000 and not r['wrong'], r
# ------------------------------------------------------------------ hands
@test('phone', 'laptop')
def walk_round_after_the_cut(p):
    "W13 to W15: after the cut the eye must still walk, and the number brings her back whole"; p.js("()=>{anew(); __k4.st.hold=1}"); b = p.js("()=>{run(4); return box('#cutg')}"); x, y = b[0] + 24, (b[1] + b[3]) / 2; m = p.t.mouse; m.move(x, y); m.down()
    for i in range(6): m.move(x + 25 * i, y - 6 * i); p.run(1)
    m.up(); p.run(3); assert p.js('()=>!!__k4.st.cut'), 'the first pull cut nothing'; a = p.js('()=>__k4.goal.th'); X, Y = p.W * .5, p.H * .3; m.move(X, Y); m.down(); [(m.move(X + 20 * i, Y), p.run(1)) for i in range(6)]; m.up(); p.run(3); c = p.js('()=>__k4.goal.th'); assert abs(c - a) > 10, f'eye stays at {a:.0f}'; p.js("()=>{document.querySelector('#home').click(); run(5)}"); assert not p.js('()=>!!__k4.st.cut'), 'still cut'
@test('phone', 'laptop')
def a_touch_answers(p): "touch a part, touch again"; p.js("()=>{anew(); run(3)}"); r = p.js("()=>{const k=__k4,[x,y]=at(20,-46,40); k.ui.touch(x,y); run(3); const a=document.querySelector('#say').innerText; k.ui.touch(x,y); run(3); return [a,document.querySelector('#say').innerText]}"); assert len(r[0]) > 20 and r[1] != r[0], r
# ------------------------------------------------------------------ the order
@test('laptop', w=2)
def order_runs_both_ways(p):
    "every piece arrives once, stands where the drawing has it, and the way back is the way in"; p.order(); r = p.js("""()=>{anew(); const k=__k4,c=k.ctx,m=c.m,N=m.steps.length, sel=[]; let n=0; m.kinds.forEach((q,i)=>{ for(let j=0;j<q.count;j+=Math.max(1,q.count>>2)) sel.push({kind:i,index:j}); n+=q.count; }); k.order.enter(); run(3); const V=()=>new k.T.Vector3(), rest=sel.map(s=>m.at(s,V()).clone()); let bad=[], cnt=new Array(N).fill(0); for(const s of sel) if(m.stepOf(s)<0) bad.push('no step: '+m.id(s));
      const up=[]; const S=[...new Set([0,1,2,3,4,5,8,9,10,(N*.3)|0,(N*.6)|0,N-2,N-1])].filter(x=>x<N); for(const s of S) for(const f of [.2,.5,.8]){ m.setStep(s+f,1); up.push(sel.filter(q=>m.stepOf(q)==s).slice(0,20).map(q=>m.at(q,V()).toArray())); } let i=up.length; for(const s of [...S].reverse()) for(const f of [.8,.5,.2]){ m.setStep(s+f,1); const a=up[--i], b=sel.filter(q=>m.stepOf(q)==s).slice(0,20).map(q=>m.at(q,V()).toArray()); if(JSON.stringify(a)!=JSON.stringify(b)) bad.push('not the same way back at '+(s+f)); }
      m.setStep(N,1); sel.forEach((s,i)=>{ if(m.at(s,V()).distanceTo(rest[i])>1e-5) bad.push('not home: '+m.id(s)); }); m.setStep(0,1); if(m.pick(0,0,k.cam)) bad.push('something stands before the first step'); let miss=0; for(let i=0;i<sel.length;i+=997){ const q=m.byId(m.id(sel[i])); if(!q||q.kind!=sel[i].kind||q.index!=(sel[i].index||0)) miss++; } if(miss) bad.push(miss+' addresses do not lead back'); return {bad:bad.slice(0,6),N,tried:sel.length,n};}"""); print(f"    {r['N']} steps, {r['tried']} of {r['n']} pieces followed"); assert not r['bad'], r['bad']
@test('phone', 'tablet', 'laptop')
def order_by_hand(p):
    "off, on, slider, back to steam; the arriving pieces are on the screen and clear of the words"; p.order(); p.js('()=>{anew(); __k4.ui.opng.click(); run(40)}'); n = p.js('()=>__k4.order.N'); p.t.click('#off'); p.run(120); assert abs(p.js('()=>__k4.order.pos') - n + 1) < 1e-6; p.t.click('#put'); p.run(120); assert p.js('()=>__k4.order.pos') == n; bad = []
    for s in sorted({0, 1, 3, 8, 9, n // 2, n - 1}):
        if s >= n: continue
        r = p.js("s=>{const k=__k4; k.order.halt(); k.order.jump(s); k.order.aim=null; k.order.set(s+.999); settle(); const q=k.ctx.m.steps[s], D=k.ctx.D, b=k.ctx.m.bench, v=D(...[0,1,2].map(i=>(q.c[0][i]+q.c[1][i])/2)); if(q.b){v.x+=b[0];v.y+=b[1];v.z+=b[2];} const e=k.ui.px(v); return {x:e.x,y:e.y,w:box('#stepw'),g:box('#build')}}", s); w = r['w']
        if not (0 < r['x'] < p.W and r['y'] < r['g'][1]) or (w[0] < r['x'] < w[2] and w[1] < r['y'] < w[3]): bad.append(f"step {s + 1}: pieces at {r['x']:.0f},{r['y']:.0f}; words {[round(i) for i in w]}")
        if w[3] > r['g'][1]: bad.append(f'step {s + 1}: words run into the buttons')
    p.pic('order'); p.t.click('#steam'); p.run(5); assert p.js('()=>__k4.st.open==0&&__k4.st.rate>0'), 'she does not run again'; assert not bad, bad
@test('phone', 'laptop', w=4)
def every_step_is_in_sight(p):
    "a stranger pulls the slider anywhere: at every step the pieces that arrive are on the screen and clear of the words"
    p.order(); n = p.js('()=>{anew(); __k4.order.enter(); run(2); return __k4.order.N}'); bad = []
    for i in range(0, n, 40):
        bad += p.js("""([i,j])=>{const k=__k4,o=k.order,out=[],D=k.ctx.Dr,b=k.ctx.m.bench,R=k.R.render; for(let s=i;s<j;s++){ o.halt(); o.free=0; o.jump(s); o.aim=null; o.set(s+.999); k.R.render=()=>{}; for(let f=0;f<70;f++) run(1); k.R.render=R; const q=k.ctx.m.steps[s], v=D(...[0,1,2].map(i=>(q.c[0][i]+q.c[1][i])/2)); if(q.b){v.x+=b[0];v.y+=b[1];v.z+=b[2];} const e=k.ui.px(v), w=box('#stepw'), g=box('#build'); if(!(e.x>0&&e.x<innerWidth&&e.y>0&&e.y<g[1])||(e.x>w[0]&&e.x<w[2]&&e.y>w[1]&&e.y<w[3])) out.push([s+1,q.i,Math.round(e.x),Math.round(e.y),!!q.b,(q.B||[]).length]); } return out; }""", [i, min(n, i + 40)])
    print('   ', len(bad), 'of', n, bad[:12]); p.js('()=>__k4.order.leave()'); assert not bad, (len(bad), bad[:4])
@test('laptop')
def order_claims_only_what_is_known(p):
    "no step is called proven without a verdict of the prover"; p.order(); r = p.js("""()=>{anew(); const k=__k4,m=k.ctx.m,o=k.order,out=[]; o.enter(); for(let s=0;s<m.steps.length;s++){ o.dir=1; o.wd=null; o.set(s+.5); const q=m.steps[s], t=document.querySelector('#stepw').innerText; if(/Proven/.test(t)&&!(q.p&&q.p.ok>=q.n&&!q.p.bl&&!q.p.nr&&!q.p.fl&&!q.p.nj&&!q.p.tj)) out.push(q.i+': called proven'); if(!/Proven|Tested in part|Not tested|Not right yet|[Bb]eyond the test/.test(t)) out.push(q.i+': says nothing of the test'); if(!/Recorded|Borrowed|Assumed/.test(t)) out.push(q.i+': says nothing of its origin'); if(/Not tested(?! yet)/.test(t)&&!q.x&&!q.p) out.push(q.i+': no reason'); } return out;}"""); assert not r, r[:5]
    L = [subprocess.run(['node', str(HERE / f)], capture_output=True, text=True) for f in ('verdict.mjs', 'order_unit.mjs', 'motion_unit.mjs', 'valves_unit.mjs', 'places_unit.mjs', 'field_unit.mjs', 'quick_unit.mjs', 'said_unit.mjs', 'pictured_unit.mjs')]; assert not any(q.returncode for q in L), [(q.stdout + q.stderr)[-300:] for q in L]
# ------------------------------------------------------------------ true to the solids
@test('laptop')
def axles_stand_where_the_solids_have_them(p):
    "NEXT.md: truck places of the first, thin engine. The page's nodes against dense/pose.json and dense/layout.py"; J = json.load(open(ROOT / 'dense/pose.json')); r = p.js("()=>{anew(); const n=__k4.ctx.m.nodes,o={}; for(const k in n) if(/^wheels/.test(k)) o[k]=[n[k].position.x/.0254,n[k].position.y/.0254]; return o}"); bad = [f'{k}: {v}' for k, v in r.items() if abs(v[0] - J[k]['rest'][0]) > .01 or abs(v[1] - J[k]['rest'][2]) > .01]; assert len(r) == 10 and not bad, bad
    sys.path.insert(0, str(ROOT / 'dense')); import layout; print('    trucks at', [round(r[k][0], 1) for k in ('wheels_trk1', 'wheels_trk2', 'wheels_trl')])
@test('laptop')
def words(p):
    "NEXT.md: some sentences sound like a machine. Every sentence of the page's own code, by rule: no dashes for commas, no catchwords, none over 34 words"; import re; bad = []
    for f in ['moments.js', 'flows.js', 'ui.js', 'order.js', 'parts.js', 'index.src.html']:
        s = open(HERE.parent / 'src' / f, encoding='utf8').read()
        for q in re.findall(r"'((?:[^'\\\n]|\\.){25,})'|`([^`\n]{25,})`|>([^<>{}]{25,})<", s):
            t = next(x for x in q if x); t = re.sub(r'\$\{.*?\}|<[^>]+>', ' N ', t)
            if not re.search(r'[a-z] [a-z]+ [a-z]', t) or re.search(r'[;{}=]|varying|gl_', t): continue
            if re.search(r' — | – |\b(not just|not merely|delve|seamless|testament|leverage|crucial|robust|showcase|journey|unlock)\b', t, re.I): bad.append(t[:90])
            for z in re.split(r'(?<=[.?!:]) ', t):
                if len(z.split()) > 34: bad.append('long: ' + z[:90])
    assert not bad, bad[:6]
@test('phone', 'tablet', 'laptop')
def she_is_darkest_below(p):
    "24 Dec: a pale veil lay over wheels, trucks and rods, and she threw no shade where she stands. The dark quarter of the running gear and of the ground under it is dark, and the open ground beside her is not"
    import numpy as np; r = p.js("()=>{anew(); const k=__k4,D=k.ctx.D; /* steam from the cocks lay over the very ground that is measured */ k.L.cocks=0; k.go({t:D(0,-34,45),th:6,ph:5,r:innerWidth<innerHeight?13:8,f:34},1); run(80); const q=(...a)=>{const s=k.ui.px(D(...a)); return [s.x,s.y]}; return [q(-75,-31,58),q(75,-31,8),q(-30,-24,-6),q(30,-24,-6),q(-30,-95,-22),q(30,-95,-22)]}"); a = p.pic('below').mean(2); f = a.shape[1] / p.W
    B = lambda u, v, h: a[max(0, int((min(u[1], v[1]) - h) * f)):int((max(u[1], v[1]) + h) * f), max(0, int(min(u[0], v[0]) * f)):int(max(u[0], v[0]) * f)]; gear, shade, path = np.percentile(B(r[0], r[1], 0), 25), np.median(B(r[2], r[3], 3)), np.median(B(r[4], r[5], 3)); print(f'    gear, dark quarter {gear:.0f}; ground under her {shade:.0f}; path beside her {path:.0f}')
    assert gear < 26 and shade < .6 * path, (gear, shade, path)
@test('laptop')
def dirt_has_its_place(p):
    "24 Dec: soft grey blotches at even spacing on rods and wheels. Oil and dirt hang on pins, hubs and rims that the page reads off her own pieces: every rod and wheel has them, on the place where its pin is"
    r = p.js("()=>{const m=__k4.ctx.m,t=m.uniforms.uPin.value.image.data,N=Object.keys(m.nodes),o={}; N.forEach((n,i)=>{const j=(i+1)*12; o[n]=[t[j],t[j+1],[0,1,2,3].map(q=>[t[j+4+q*2],t[j+5+q*2]]).filter(q=>q[0]<9e3)]}); return o}"); J = json.load(open(ROOT / 'dense/pose.json')); n = 0
    for k, (kind, R, pins) in r.items():
        if k.startswith('wheels'): assert kind == 2 and 14 < R < 42, (k, kind, R); n += 1
        if k[:-2] in ('mainrod', 'siderod_front', 'siderod_rear', 'ecc_rod', 'comb_lever', 'link'): assert kind == 1 and pins, (k, kind, pins); n += 1
        if k.startswith('mainrod'): assert min(abs(x) + abs(z) for x, z in pins) < 1.5 and min(abs(abs(x) - 129) + abs(z) for x, z in pins) < 4, (k, pins)
    assert n == 22, n
@test('phone', 'tablet', 'laptop')
def the_steam_says_what_it_is(p):
    "a field nobody solved may be tried, never shown as true: without a file the page offers nothing; with one, piston and valve stand where they stood in it, made-up numbers say so in every state, and the words say what was not solved"
    r = p.js("""()=>{anew(); const k=__k4,o=k.ctx.moments; if(!o.field) return {none:!o.marks.some(m=>m.userData.k=='gas')&&!document.querySelector('#k4s-f')}; return o.field.then(f=>{ const B=w=>[...document.querySelectorAll('#say nav button')].find(b=>b.innerText.startsWith(w)),out=[],see=()=>{ run(25); const s=f.S.find(q=>q.q.visible); out.push([o.miss,!!document.querySelector('#say .fake'),s&&s.r.id,[...s.l.geometry.attributes.color.array].filter((v,i)=>i%12==3&&v>.1).length,(()=>{ settle(); const c=card(), r=s.r, p=[[0,0],[1,0],[0,1],[1,1]].map(e=>k.ui.px(k.ctx.Dr(...[0,1,2].map(i=>r.origin[i]+r.u[i]*r.size[0]*e[0]+r.v[i]*r.size[1]*e[1])))), X=p.map(q=>q.x), Y=p.map(q=>q.y); return !(c[0]<Math.max(...X)&&c[2]>Math.min(...X)&&c[1]<Math.max(...Y)-4&&c[3]>Math.min(...Y)+4)&&Math.min(...X)>-innerWidth*.06&&Math.max(...X)<innerWidth*1.06; })()]); }; o.start('gas'); see(); for(const w of ['set the valves right','left cylinder','up the chimney']){ if(B(w)){ B(w).click(); see(); } } B('what is not').click(); run(2); const words=document.querySelector('#say p').innerText; o.leave(); run(3); return {out,words,made:f.J.made_up,not:f.J.not_solved,n:f.J.n_theta,left:f.S.some(q=>q.q.visible)||!!document.querySelector('.fake')}; }); }""")
    if 'none' in r: assert r['none']; return
    print('   ', r['out']); step = 14 * (6.2832 / r['n']) ** 2 / 8 + .02     # between two stored moments the piston is drawn on a straight line: half the bow of a 14 in crank
    assert all(q[0] < step and q[1] == r['made'] and q[3] > 20 and q[4] for q in r['out']) and not r['left'], r; assert all(w in r['words'] for w in r['not']), r['words']
@test('phone', 'tablet', 'laptop')
def card_leaves_the_valve_free(p):
    "the visitor sets a valve he can see: the card covers neither head of it nor the port, on either side"
    r = p.js("""()=>{anew(); const k=__k4,c=k.ctx,o=c.moments,B=w=>[...document.querySelectorAll('#say nav button')].find(b=>b.innerText.startsWith(w)),out=[],seen=[]; o.start('set'); run(5); B('find').click(); run(3); for(let i=0;i<3;i++){ document.querySelector('#say nav button').click(); run(3); }
      for(const y of [-1,1]){ run(90); const q=document.querySelector('#say').getBoundingClientRect(), hit=[]; for(let x=176;x<197;x+=1.5) for(const z of [62,64,67,70,72]){ const s=k.ui.px(c.D(x,49.75*y,z)), h=c.m.pick(s.x/innerWidth*2-1,1-s.y/innerHeight*2,k.cam), g=h&&c.m.kinds[h.kind]; if(g&&/^valve /.test(g.name)) hit.push(g.name); } seen.push([!!k.st.cut,hit.length,[...new Set(hit)]]); for(const x of [172,186,196.75,200]){ const s=k.ui.px(c.D(x,49.75*y,67)); out.push([y,x,Math.round(s.x),Math.round(s.y),s.x>q.left&&s.x<q.right&&s.y>q.top&&s.y<q.bottom,s.x<0||s.x>innerWidth||s.y>innerHeight*.86]); } if(y<0){ (B('do it as')||B('show me')).click(); run(700); B('the left').click(); } } o.leave(); return [out,seen]; }"""); print('   ', r); r, seen = r; assert all(q[0] and q[1] >= 15 for q in seen), ('the valve itself is not to be seen', seen)          # on 24 Dec the chest stood shut and the first form of this test passed
    assert not any(q[4] or q[5] for q in r), [q for q in r if q[4] or q[5]]
@test('phone', 'tablet', 'laptop')
def nothing_covers_her_number(p):
    "the order's card lay on the number 1737 on a tablet: her name and the buttons above stay free in the order view and in the valve scene"
    p.order(); r = p.js("()=>{anew(); const k=__k4,o=[],R=q=>document.querySelector(q).getBoundingClientRect(),see=(w,q)=>{ const c=R(q); for(const n of ['#name h1','#top']){ const b=R(n); if(b.width&&c.left<b.right&&c.right>b.left&&c.top<b.bottom&&c.bottom>b.top) o.push([w,n,Math.round(c.top),Math.round(b.bottom)]); } }; k.order.enter(); run(20); see('order','#stepw'); k.order.set(3.5); run(5); see('step','#stepw'); k.order.leave(); run(5); k.ctx.moments.start('set'); run(60); see('valves','#say'); k.ctx.moments.leave(); return o}")
    assert not r, r
@test('laptop')
def places_come_from_the_machine(p):
    "the cylinder centres will move: lengths the page reads off the resting pieces, and its marks, are those of the machine in the pack"
    r = p.js("()=>{const k=__k4,m=k.ctx.m,n=m.nodes,I=.0254; return {rod:(n.siderod_front_R.userData.rest-n.siderod_rear_R.userData.rest)/I, valve:n.valve_R.userData.rest/I, knuckle:k.ctx.motion?.knuckle, mid:k.ctx.motion?.mid, pin:k.ctx.wristAt(0).z/I, body:n.piston_R.position.z/I}}"); print('   ', r)
    assert abs(r['knuckle'] - r['rod']) < .002, r; q = p.js("()=>{anew(); const k=__k4; k.st.rate=0; run(1); const g=k.ctx.gearAt(0), n=k.ctx.m.nodes.valve_R.position.x/.0254; return [n, k.ctx.motion.mid+g.p.v]}"); assert abs(q[0] - q[1]) < .01, q
@test('phone')
def notes_are_all_there(p):
    "every note in assets/notes.json reaches the page and at least one part of each section shows its own words"
    n = json.load(open(HERE.parent / 'assets/notes.json', encoding='utf8')); want = len({s + '|' + k.lower() for s, l in n.items() for q in l for k in q.get('names') or []})
    r = p.js("()=>{const P=__k4.ctx.parts,K=__k4.ctx.m.kinds,o={}; for(const k of K){ o[k.sub]??=0; if(P.note(k)) o[k.sub]++; } return [Object.keys(P.by).length,o]}"); print('   ', want, r)
    assert r[0] == want and want > 500, (r[0], want); assert not [s for s, k in r[1].items() if s in n and not k], r[1]
@test('phone', 'laptop')
def the_order_says_how_far_it_is_proven(p):
    "the summary counts the steps itself: proven, beyond the test, not tested and blocked add up to all of them, and while they are not all judged and well it says that the order is not proven; and that nobody has built her"
    p.order(); n, never, first, s = p.js("()=>{anew(); const k=__k4,o=k.order; o.enter(); run(5); const w=document.querySelector('#stepw'), first=w.textContent; w.querySelector('[data-more]').click(); return [k.ctx.m.steps.length,k.ctx.m.orderInfo.never,first,w.textContent]}"); print('   ', s[:900]); import re
    num = lambda w: int((re.search(w + r' ([\d,]+)', s) or [0, '0'])[1].replace(',', '')); ok, nj, un, bl = num('shown to go in:'), num('laid in place:'), num('Not shown yet:'), num('Found wrong:')
    assert f'shown to go in: {ok:,} of {n:,}.' in s and ok + nj + un + bl == n, (n, ok, nj, un, bl); assert ('Nobody has shown yet that this whole order works' in first) == bool(un or bl or never), first; assert 'nobody has built it in metal' in first, first
SCAN = r"""()=>{ const NUM=/(No\. ?)?(\d[\d,]*(?:\.\d+)?|\.\d+|[¼½¾⅛⅜⅝⅞⅓⅔])/g, KIND=/published|measured|calculated|assumed/i;
 // every number that can be seen, without a mark that leads to its kind; the engine's own name (1737, K4s, No. 318) and the names of sources in links are no figures
 window.bare=(root,where)=>{ const o=[], w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT); let n; while(n=w.nextNode()){ const e=n.parentElement; if(!e||e.closest('script,style,a,h1,[hidden],dialog:not([open])')||!e.checkVisibility({visibilityProperty:true})) continue; const t=n.data; let m; NUM.lastIndex=0; while(m=NUM.exec(t)){ if(m[1]||/[A-Za-z]/.test(t[m.index-1]||'')) continue; if(!e.closest('[data-q]')) o.push(where+': '+m[0]+' in "'+t.trim().slice(0,70)+'"'); } } return o; };
 // the line under the words names the kinds, and a tap on each opens something to read; so does a tap on a number
 window.told=(root,where)=>{ const o=[], q=[...root.querySelectorAll('b[data-q]')].filter(e=>e.checkVisibility({visibilityProperty:true})), f=root.querySelector('.foot'), d=document.querySelector('#src'); if(q.length&&!(f&&!f.hidden&&KIND.test(f.innerText))) o.push(where+': numbers, but no kind named under them'); const tap=b=>{ b.click(); const t=d.querySelector('div').innerText.trim(); if(!d.open||t.length<25||/undefined|null|NaN/.test(t)) o.push(where+': a tap on "'+b.innerText+'" tells "'+t.slice(0,60)+'"'); if(d.open) d.close(); }; if(q[0]) tap(q[0]); for(const b of f?.querySelectorAll('button[data-kind],[data-why]')||[]) tap(b); return o; }; }"""
@test('phone', 'laptop', w=6)
def every_number_says_where_it_comes_from(p):
    "TRUE.md 1, 4: each number in sight has a kind and a source or sum one tap away; each card and step says how its reason is known. Over every scene, stop, part card and step"
    p.js(SCAN); r = p.js("""async()=>{ const k=__k4,c=k.ctx,L=k.L,o=[],n={cards:0,steps:0,scenes:0}, say=document.querySelector('#say'), sw=document.querySelector('#stepw'), REASON=/has a source|not tested|not tried|none given/; anew(); const see=(root,w,why)=>{ o.push(...bare(document.body,w),...told(root,w)); if(why&&!REASON.test(root.querySelector('.foot')?.innerText||'')) o.push(w+': nothing said about its reason'); };
      const now=w=>{ const b=document.querySelector('#now'); if(!/calculated|assumed|measured|published/.test(b.innerText)) o.push(w+': the line of figures names no kind'); else { b.querySelector('[data-now]').click(); if(!document.querySelector('#src').open) o.push(w+': its kind opens nothing'); else document.querySelector('#src').close(); } };
      o.push(...bare(document.body,'at first')); now('at first'); k.st.rate=0; run(4); now('stopped'); o.push(...bare(document.body,'stopped'));
      for(const f of ['steam','force','heat']){ anew(); k.ui.follow(f); run(6); const m=c.flows.w.length; for(let i=0;i<m;i++){ n.scenes++; see(say,f+' '+c.flows.w[i].n,1); if(i<m-1) c.flows.step1(1); run(6); } }
      anew(); L.stand(); L.throttle=0; for(const f of ['steam','force','heat']){ k.ui.follow(f); run(6); n.scenes++; see(say,f+', standing',1); k.ui.follow(null); }
      for(const m of %s){ anew(); c.moments.start(m); run(6); see(say,m,1); n.scenes++; }
      anew(); await c.m.ready; await c.parts.ready; const seen=new Set(); c.m.kinds.forEach((q,i)=>{ const t=c.parts.note(q), key=t||q.sub+q.tag; if(seen.has(key)) return; seen.add(key); n.cards++; const w='card '+q.sub+'/'+q.name; k.ui.key=null; const at=new (k.ctx.T.Vector3)(); k.ui.part({kind:i,index:0,point:at,node:''}); o.push(...bare(say,w),...told(say,w)); if(t&&!REASON.test(say.innerText)) o.push(w+': nothing said of what its words rest on'); k.ui.said.next?.(); for(const b of [...say.querySelectorAll('nav button')].filter(b=>/^(what it does|why so|how made|how tried|how it fails|what they learned|its size|says who)$/.test(b.innerText))){ b.click(); o.push(...bare(say,w+', '+b.innerText)); } });
      { /* a sentence nobody read on its page: the label stays and no source stands under it as proof, whatever the note names */ const P=c.parts, src=[{t:'A book',p:'p. 1',u:'https://x'}]; const look=(t,f,q,w)=>{ const r=P.field(t,f), h=r.why.join(' '); if((q=='yes')!=/has a source/.test(h)||(q=='yes')!=/A book|href/.test(h)||q!='yes'&&r.why[0]!='our reasoning, not tested') o.push(w+' '+f+' ('+q+'): '+h.slice(0,80)); }; for(const q of ['yes','no','ours','void','unread']) look({title:'t',does:'It.',src,k:q=='unread'?undefined:{does:[q,'p. 1']}},'does',q,'a made-up note'); for(const l of new Set(Object.values(P.by))) for(const f of ['surprise','does','why','made','fails','learned']) if(l[f]&&(l.k?.[f]?.[0]||'unread')!='yes') look(l,f,l.k?.[f]?.[0]||'unread',l.title); }
      if(c.m.steps){ anew(); k.order.enter(); run(3); see(sw,'the whole order',0); const S=k.order.S; for(let i=0;i<S.length;i++){ k.order.wd=i; k.order.full=false; for(const m of [0,1]){ k.order.more=m; k.order.words(); o.push(...bare(sw,'step '+(i+1))); } n.steps++; if(!REASON.test(sw.querySelector('.foot').innerText)) o.push('step '+(i+1)+': nothing said about its reason'); if(i%%50==0) o.push(...told(sw,'step '+(i+1))); } k.order.leave(); }
      anew(); k.ui.open(); o.push(...bare(document.querySelector('#book'),'the table')); document.querySelector('#book').close(); document.querySelector('#limits').showModal(); o.push(...bare(document.querySelector('#limits'),'limits')); document.querySelector('#limits').close(); return {o,n}; }""" % json.dumps(MOMENTS)); print('    looked at', r['n'], flush=True); assert not r['o'], [len(r['o'])] + sorted({x.split(', ')[0] for x in r['o']})[:24]
@test('laptop')
def no_figure_is_ever_not_a_number(p):
    "24 Dec: very wet steam was taken for dry and sent speed and power to NaN. Such steam is right now (quick_unit.mjs); should any figure still go astray, nobody reads NaN, she goes on, and the visitor is told"
    r = p.js("""()=>{const k=__k4,L=k.L,out=[]; const hurt={p:()=>L.p=NaN,U:()=>L.e.c[1].U=NaN,om:()=>L.om=NaN,hot:()=>{L.e.c[2].U*=1e9}}; for(const n in hurt){ anew(); k.ctx.flows.start('steam'); run(20); hurt[n](); let nan=0; for(let i=0;i<30;i++){ run(1); if(/NaN|Infinity/.test(document.body.innerText)) nan++; } out.push([n,nan,Number.isFinite(L.p+L.v+L.om+L.ihp+L.e.J)&&L.e.c.every(q=>q.T<5000),document.querySelector('#whisper').textContent]); }
      anew(); const t=k.ui; t.speak({title:'x',body:()=>`${NaN} lb, ${-Infinity}`,links:[]}); out.push(['words',/NaN|Infinity/.test(document.querySelector('#say p').textContent)?1:0,true,'lost its way']); return out}"""); print('   ', r)
    assert all(q[1] == 0 and q[2] and 'lost its way' in q[3] for q in r), r
@test('phone', 'laptop', w=2)
def apart_one_sees_what_happens(p):
    "first stranger, 25 Dec: a lone brake beam on gravel, Put on that moved nothing, Play that ran the wrong way and did nothing at the end. The engine as she stands stays whole in sight, a ring marks what moves, each press changes the step and says which way, Play turns round at both ends"
    p.order(); r = p.js("""()=>{anew(); const k=__k4,o=k.order,out=[],D=k.ctx.Dr,N=k.ctx.m.steps.length,$=q=>document.querySelector(q); o.enter(); run(3); const play=()=>$('#play').innerText; if(!/off/.test(play())) out.push('whole: Play says '+play());
      o.set(0); o.settle(); run(3); if(!/on/.test(play().replace('Play',''))) out.push('nothing on: Play says '+play()); $('#play').click(); run(60); if(!(o.pos>0)) out.push('Play did nothing with everything off'); o.halt();
      for(const s of [30,200,500,721,1000,1165,N-60]){ if(s>=N) continue; for(const d of ['#put','#off']){ o.scrub=1; o.set(s+.4); o.scrub=0; $('#seq').dispatchEvent(new Event('change')); run(3); const t=$('#stepw h2').innerText+$('#stepn').innerText, was=o.pos; $(d).click(); settle(); run(70); const h=$('#stepw h2').innerText, g=$('#ring').getBoundingClientRect(); if(o.pos==was) out.push(s+d+': no step was made'); if(t==h+$('#stepn').innerText) out.push(s+d+': number and words stayed the same'); if(!(d=='#put'?/^This step/:/^Undoing this step/).test(h)) out.push(s+d+': the card says '+h);
        const C=o.stood(o.at).map(v=>k.ui.px(v)), m=14; if(C.some(q=>q.x<-m||q.x>innerWidth+m||q.y<-m||q.y>$('#build').getBoundingClientRect().top+m)) out.push(s+d+': she is not whole in sight '+C.map(q=>[q.x|0,q.y|0]).join(' ')); if(!$('#ring').hidden&&(g.right<0||g.left>innerWidth||g.bottom<0||g.top>innerHeight)) out.push(s+d+': the ring is off the screen'); } } o.leave(); return out; }"""); assert not r, r[:6]
@test('phone', 'laptop')
def the_balls_obey_a_drag(p):
    "first stranger: the yellow ball invited a drag and wanted a tap; the red one did not close the cut on the way back"
    p.order(); r = p.js("""()=>{anew(); run(5); const k=__k4,out=[],E=(e,t,x,y)=>e.dispatchEvent(new PointerEvent(t,{pointerId:7,clientX:x,clientY:y,bubbles:true})), y=document.querySelector('#opng'), c=document.querySelector('#cutg'); for(const e of [y,c]) e.setPointerCapture=()=>{};
      E(y,'pointerdown',200,300); for(let i=1;i<=10;i++){ E(y,'pointermove',200,300-i*12); run(1); } E(y,'pointerup',200,180); run(5); out.push(['apart',k.order.on,k.order.pos<k.order.N*.95&&k.order.pos>0]); k.order.leave(); anew(); run(5);
      for(const [dx,dy] of [[-1,0],[0,-1],[.7,.7]]){ E(c,'pointerdown',200,300); for(let i=1;i<=12;i++){ E(c,'pointermove',200+dx*i*10,300+dy*i*10); run(1); } E(c,'pointerup',200+dx*120,300+dy*120); run(60); const was=!!k.st.cut; E(c,'pointerdown',200,300); for(let i=1;i<=30;i++){ E(c,'pointermove',200-dx*i*10,300-dy*i*10); run(1); } E(c,'pointerup',200-dx*300,300-dy*300); run(5); out.push(['cut and closed',was,!k.st.cut]); anew(); run(3); } return out; }"""); print('   ', r); assert all(q[1] and q[2] for q in r), r
@test('phone')
def low_water_comes_to_its_end(p):
    "first stranger: 25 seconds and the water had hardly fallen. Within 25 s of the visitor's time the roof stands bare, he is told that time runs faster, and only who puts the water on himself hears that he kept it covered"
    r = p.js("""()=>{anew(); const k=__k4,L=k.L,w=()=>document.querySelector('#say').innerText; k.ctx.moments.start('crown'); run(20); L.inj=0; run(10); let n=10,said=/times faster/.test(w()); while(n<900&&!/It is bare/.test(w())){ run(5); n+=5; said||=/times faster/.test(w()); } const bare=n/20; anew(); k.ctx.moments.start('crown'); run(20); L.inj=0; run(20); L.auto=1; run(40); return {bare,said,after:w(),on:!!k.ctx.moments.on}; }"""); print('   ', r); assert r['bare'] <= 25 and r['said'] and not r['on'] and 'covered' not in r['after'], r
# ------------------------------------------------------------------ the bench
def worker(jobs):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('chromium'), args=os.environ['CHROME_ARGS'].split() if os.environ.get('CHROME_ARGS') else ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); cur = None; p = None; early = []
        for i in jobs:
            name, size, f, _ = T[i]; t0 = time.time()
            try:
                if size != cur:
                    if p: p.t.context.close()
                    W, H = SIZES[size]; c = b.new_context(viewport=dict(width=W, height=H), is_mobile=size == 'phone', has_touch=size != 'laptop', offline=True); t = c.new_page(); t.set_default_timeout(240000); t.asked = []; t.errs = []; t.on('request', lambda r, t=t: t.asked.append(r.url)); t.on('pageerror', lambda e, t=t: t.errs.append(str(e))); t.on('console', lambda m, t=t: m.type == 'error' and t.errs.append(m.text[:300])); t1 = time.time(); t.goto(PAGE.as_uri(), wait_until='commit'); t.wait_for_function("()=>document.body.classList.contains('live')", polling=100); live = time.time() - t1; t.evaluate(JS); t.evaluate('()=>__k4.ctx.m.ready.then(()=>{run(2)})'); t.evaluate('()=>__k4.ctx.parts?.ready?.catch(()=>{})'); early = list(t.errs); p = P(t, size); cur = size; print(f'LOAD {size} live after {live:.1f} s, complete after {time.time() - t1:.1f} s', flush=True)
                p.t.errs.clear(); f(p); assert not early, f'an error while loading: {early[:2]}'; assert not p.t.errs, p.t.errs[:2]; r = 'ok'          # errors from loading were thrown away here until 24 Dec, and a page without any notes passed
            except NotTried as e: r = f'NOT TRIED: {e}'
            except AssertionError as e: r = f'FAILED: {e}'
            except Exception as e: r = f'FAILED: {type(e).__name__}: {str(e)[:500]}'
            if r != 'ok' and (early or (p and p.t.errs)): r += f' | errors while loading: {early[:3]}, during the test: {(p.t.errs if p else [])[:3]}'
            print(f'RESULT {name} [{size}] {time.time() - t0:.1f} s {r}', flush=True)
        b.close()
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--worker': worker([int(x) for x in sys.argv[2].split(',')]); sys.exit()
    if not os.environ.get('SLOT_HELD'): sys.exit(subprocess.call([sys.executable, str(ROOT / 'dense/slot.py'), 'page', sys.executable, __file__, *sys.argv[1:]]))
    if SHOTS: os.makedirs(SHOTS, exist_ok=True)
    pick = [i for i, (n, s, f, w) in enumerate(T) if not sys.argv[1:] or any(a in n or a == s for a in sys.argv[1:])]; J = int(os.environ.get('JOBS', 4)); t0 = time.time(); B = [[] for _ in range(J)]; load = [0] * J                                        # each browser keeps to one screen size where it can, for loading is dear
    for i in sorted(pick, key=lambda i: -T[i][3]): k = min(range(J), key=lambda b: load[b] + (0 if any(T[q][1] == T[i][1] for q in B[b]) else 3)); load[k] += T[i][3] + (0 if any(T[q][1] == T[i][1] for q in B[k]) else 3); B[k].append(i)
    R = [subprocess.Popen([sys.executable, '-u', __file__, '--worker', ','.join(map(str, sorted(b, key=lambda i: T[i][1])))], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for b in B if b]; res = []
    def hear(q):
        for l in q.stdout:
            if l.startswith('RESULT '): res.append(l[7:].rstrip('\n'))
            print(l.rstrip('\n'), flush=True)
    H = [threading.Thread(target=hear, args=(q,)) for q in R]; [h.start() for h in H]; [h.join() for h in H]; print('\n----')
    print('\n'.join(sorted(res, key=lambda l: (' ok' in l[-4:], l)))); ok = sum(l.endswith(' ok') for l in res); no = sum('NOT TRIED' in l for l in res); print(f'{ok} passed, {len(pick) - ok - no} failed, {no} not tried, {time.time() - t0:.0f} s, {PAGE.name}'); sys.exit(1 if ok + no < len(pick) else 3 if no else 0)
