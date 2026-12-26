"""Writes the moving nodes of the running gear into pose.json: python posemake.py
Places in x and z come from turn.mjs (physics/valvegear.mjs), planes in y from machine.json. Wheels are left as they stand.
rest: right crank on front centre, reverse full forward. photo: the 1914 photograph, crank at 68 degrees, reverse as in RIG.photo of valvegear.mjs."""
import json, math, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(H + '/../machine.json')); L = J['layout_K4s']; f = H + '/pose.json'; P = json.load(open(f))
main, side = L['cyl_y']['v'], L['siderod_y']['v']; valve = main + L['valve_outboard']['v']; gear = valve + L['gear_outboard']['v']; union = valve + L['union_outboard']['v']; REACH = 48.625          # jaw on top of the reach arm: 4 ft 0 5/8, Engineering, 4 Aug 1916, p. 98 fig. 4
Y = dict(mainrod=main, piston=main, siderod_front=side, siderod_rear=side, valve=valve, comb_lever=valve, ecc_crank=0, ecc_rod=gear, link=gear, die=gear, radius_bar=gear, lift_link=gear, union_link=union)
js = "import {Gear,RIG} from '%s/../physics/valvegear.mjs'; const g=new Gear(), S=RIG.spring; console.log(JSON.stringify([g.armFor(g.G.uMax),RIG.photo,[g.G.shaftX+S.x,S.seat]]))" % H
fwd, photo, seat = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', js]))
O = json.loads(subprocess.check_output(['node', H + '/turn.mjs', '0', 'a%r' % fwd, '68', 'a%r' % photo]))
for o, k in zip(O, ('rest', 'photo')):
    w = lambda n, x, y, z, a: P[n].__setitem__(k, [round(x, 4), y, round(z, 4), round(a, 6)])
    for n, y in Y.items():
        for s, g in (('_R', -1), ('_L', 1)): x, z, a = o[n + s]; w(n + s, x, g * y + 0., z, a)
    w('reverse_shaft', o['reverse_shaft'][0], 0., o['reverse_shaft'][1], o['reverse_shaft'][2]); x, z, a = o['reach_rod']; w('reach_rod', x, -REACH, z, a); x, z, a = o['reverse_nut']; w('reverse_nut', x, -49., z, 0)
    x, z, a = o['spring_rod']; w('spring_rod', x, 0., z, a); w('counter_spring', seat[0], 0., 40 + seat[1], -math.pi / 2)
for n in ('ecc_crank_R', 'ecc_crank_L'): P[n]['rest'][0] = P[n]['photo'][0] = 0.
for n in ('reach_rod_rear', 'reverse_lever', 'reverse_link'): P.pop(n, None)          # gone: the reach rod goes straight to the nut (drawn since 24 Dec 2026)
json.dump(P, open(f, 'w'), indent=0); print('pose.json: arm %.4f and %.4f; planes' % (fwd, photo), dict(main=main, side=side, valve=valve, gear=gear, union=union))
