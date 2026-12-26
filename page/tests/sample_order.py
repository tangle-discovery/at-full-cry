#!/usr/bin/env python
"""A SAMPLE order for trying the page while dense/order.json is being written. It is not the order of the machine and nothing in it is proven; it is marked `sample` and page/build.mjs refuses it for the real page.
    python page/tests/sample_order.py ROOT OUT.json"""
import sys, json, collections; root, out = sys.argv[1:3]; sys.path[:0] = [root + '/dense']
import pick
S = pick.Pieces(folder=root + '/dense/out'); P = []; came = set()
def st(id, title, do, add, bench='', way=None, how='straight', is_='assumed', src='', why='', **k): P.append(dict(id=id, shop='sample', title=title, do=do, bench=bench, add=add, how=how, src=src, why=why, **{'is': is_}, **({'way': way} if way else {}), **k))
st('s_frame.stand', 'Stand the two frames up', 'The two main frames are stood up on blocks, side by side.', ['frame/main frame'], way=[0, 0, -1], is_='borrowed', src='a made-up source, sample only')
st('s_frame.ties', 'Lower in the cross-ties', 'The castings that hold the frames apart are lowered between them.', ['frame/driving frame cross-tie', 'frame/front driving frame cross-tie', 'frame/rear driving frame cross-tie'], way=[0, 0, -1], why='Once the wheels are under her nobody can reach here with a hammer.')
B = 'driver set 1'; w = ' x>40'
st('s_wheel.axle', 'Lay the axle in the press', 'The axle lies in the wheel press.', ['drivers/driving axle' + w], B, how='laid', why_not_tested='it is laid in the machine tool')
st('s_wheel.press', 'Press the wheel centres on', 'Each wheel centre is pressed on the end of the axle, over its key.', ['drivers/axle key' + w, 'drivers/wheel centre, cast steel' + w + ' y<0', 'drivers/wheel centre, cast steel' + w + ' y>0'], B, how='press', is_='recorded', src='a made-up source, sample only')
P[-1]['way'] = [0, 1, 0]
st('s_wheel.tyre', 'Shrink on the tyres', 'The tyre is heated until it is large enough, slipped on, and left to cool.', ['drivers/tyre' + w + ' y<0'], B, way=[0, 1, 0], how='shrink')
st('s_wheel.tyre_l', 'Shrink on the other tyre', 'The same on the left wheel.', ['drivers/tyre' + w + ' y>0'], B, way=[0, -1, 0], how='shrink')
st('s_wheel.pin', 'Press in the crank pins', 'The pin for the side rod goes into the wheel.', ['drivers/side rod crank pin' + w + ' y<0'], B, way=[0, 1, 0], how='press')
st('s_wheel.seg', 'Put in the retaining segments', 'Eight short pieces behind each tyre keep it from walking off.', ['drivers/tyre retaining segment' + w], B)
st('s_floor.wheels', 'Bring the front wheels under her', 'The finished pair rolls in from the front, then comes up between the frames.', ['bench:' + B], way=[[-1, 0, 0, 60], [0, 0, 1, 30]], how='legs')
st('s_floor.rod', 'Hang the main rods', 'The main rod goes on from the side.', ['rods/main rod y<0', 'rods/main rod back brass y<0'], way=[0, 1, 0])
st('s_floor.bolts', 'Drive the binder bolts', 'Forty-eight bolts, each driven up from below.', ['frame/binder bolt'], way=[0, 0, 1], how='screw')
steps = []
for n, s in enumerate(P):
    mv = []
    for a in s['add']:
        if a.startswith('bench:'): mv.append(dict(bench=a[6:])); continue
        L = [i for i in S.take(a) if i not in came]; assert L, a; came.update(L); mv.append(dict(sel=a, pieces=[S.id[i] for i in L]))
    steps.append(dict(s, section='sample', n=n + 1, moves=mv))
left = collections.OrderedDict()
for i, q in enumerate(S.id):
    if i not in came: left.setdefault(S.sub[i], collections.OrderedDict()).setdefault(S.name[i], []).append(q)
for sub in 'frame drivers cylinders valvegear rods trucks boiler firebox smokebox brakes frontend mountings backhead cab tendertrucks tender'.split():
    N = list(left[sub].items()); c = max(1, len(N) // 12)
    for a in range(0, len(N), c):
        g = N[a:a + c]; steps.append(dict(id=f's_{sub}.{a}', section=sub, title=f'{g[0][0][0].upper()}{g[0][0][1:]} and what goes with it', do='Sample step, made up by a program to try the page.', bench='', add=[x[0] for x in g], how='laid', why_not_tested='sample', n=len(steps) + 1, moves=[dict(sel=x[0], pieces=x[1]) for x in g], **{'is': 'assumed'}))
json.dump(dict(_='sample', sample='made by page/tests/sample_order.py to try the page; not the order of the machine', pieces=len(S.id), arriving=len(S.id), errors=0, steps=steps), open(out, 'w')); print(len(steps), 'sample steps,', len(S.id), 'pieces')
