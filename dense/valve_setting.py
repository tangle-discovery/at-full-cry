#!/usr/bin/env python
"""Setting the valves by the shop's own method, on the solids.   . ~/shop/env.sh; python valve_setting.py [--quiet]      (--drawn: no faults, only the leads of the gear as drawn)      writes valve_setting.json, valve_replay.json (every act with its pose) and valve_motion.json (valve against crank, wrong and right); exit 1 if the gear does not come right
Method: Machinery's Reference Series No. 84, pp. 21 to 27 (leaves n222 to n228), Juniata shops, on an Atlantic engine. Nothing here has been built in metal.
  class Engine holds the solids and three hidden faults a side: return crank clamped wrong, eccentric rod of wrong length, valve stem of wrong length. It also has play in the pins of the main rod.
  class Setter may only: roll the drivers, throw the reverse, slide a valve while its gear is off, scribe marks, look along a ray at the solids, and change the three things. It never reads an angle, a fault or a formula.
Every distance is a ray cast on the posed solids of dense/raw: crosshead to guide bar, valve crosshead to the cover, ring edge to port edge.
ASSUMED: the faults, the play (1/32 in), the feeler (.003 in). INFERRED: the target. No printed K4s lead was found; the shop wants the four leads of a side equal, and that is the target here. Its size follows from the combination lever.
Not modelled: play in the pins of the valve gear, spring of the parts."""
import os, sys, json, math, subprocess, tempfile, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import pick, manifold3d as m3
ROD, ECC, YV = 53., 7.5, -50.5          # drawn length of the eccentric rod, throw of the return crank, line of the valve: checked against the gear and the solids at the start
FAULT = {'right': dict(adv=math.radians(2.0), rod=53.16, stem=.19), 'left': dict(adv=math.radians(-1.5), rod=52.88, stem=-.14)}; PLAY, FEELER = 1 / 32, .003
def load(sub, want):
    t = tempfile.mkdtemp(); os.symlink(os.path.join(HERE, 'raw', sub + '.npz'), f'{t}/{sub}.npz'); S = pick.Pieces(None, t); o = []
    for i, q in enumerate(S.id):
        n = q.split('/')[1].split('#')[0]
        if n in want: V, F = S.mesh(i); o.append((n, 'right' if S.mid[i][1] < 0 else 'left', S.node[i], m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(F, np.uint32)))))
    return o
class Engine:
    def __init__(s, fault=FAULT, play=PLAY):
        import layout as L; s.js = subprocess.Popen(['node', os.path.join(HERE, 'valve_setting.mjs')], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); s.arms = s.ask(ask='arms', cut=[25, 38, 50]); assert (s.arms['ecc'], s.arms['rod'], L.pose('valve_R')[1, 3]) == (ECC, ROD, YV), 'the gear has changed: look at ROD, ECC, YV'
        s._f = {k: dict(v) for k, v in fault.items()}; s._th = math.radians(-31.); s._arm = s.arms['forward']; s._play = play; s._free = {}; s.x0 = {}; s._lag = dict(right=0., left=0.); s.B = {}
        for sub, want in (('cylinders', ('valve chest bushing', 'valve packing ring')), ('valvegear', ('valve crosshead',)), ('rods', ('crosshead body', 'upper guide bar')), ('drivers', ('tyre',))):
            for n, side, node, m in load(sub, want):
                if sub == 'drivers' and node != 'wheels_drv2': continue
                s.B.setdefault((n, side), []).append(m); s.x0[n, side] = L.pose(node)[0, 3] if node else 0.
        for side in s._f: s._lag[side] = 0.
    def ask(s, **k): s.js.stdin.write(json.dumps(k) + '\n'); return json.loads(s.js.stdout.readline())
    def _side(s, side): return s._th + (0 if side == 'right' else math.pi / 2)          # the right crank leads by a quarter (turn.mjs)
    def _gear(s, side): f = s._f[side]; return s.ask(rod=f['rod'], adv=f['adv'], th=s._side(side), arm=s._arm)
    # ---- what the men can do
    def roll(s, d):
        "turn the drivers on the rollers; the crosshead follows when the play is used up"
        for _ in range(max(1, math.ceil(abs(d) / .02))):
            a = {k: s._gear(k)['wx'] for k in s._f}; s._th += d / max(1, math.ceil(abs(d) / .02))
            for k in s._f: s._lag[k] = max(-s._play / 2, min(s._play / 2, s._lag[k] - (s._gear(k)['wx'] - a[k])))
    def reverse(s, arm): s._arm = arm
    def slide(s, side, x): s._free[side] = x          # radius bar and combination lever off: the valve stands where it is pushed
    def couple(s, side): s._free.pop(side, None)
    def stem(s, side, d): s._f[side]['stem'] += d
    def rod(s, side, d): s._f[side]['rod'] += d
    def crank(s, side, d): s._f[side]['adv'] += d / ECC          # inches moved at the eccentric pin
    def wheel(s): return s._th          # used only to draw the wheel and to keep marks on it, see mark()
    def pose(s):
        "where everything stands now, for page and film: engine angle, reverse arm, the faults, and the places of the moving nodes of both sides"
        o = dict(crank_deg=round(math.degrees(s._th), 3), reverse_arm=round(s._arm, 5), sides={})
        for k, f in s._f.items():
            n = s.ask(rod=f['rod'], adv=f['adv'], th=s._side(k), arm=s._arm, lag=s._lag[k], nodes=1)['nodes']
            if k in s._free: n['valve'][0] = round(183.875 + s._free[k], 4)
            o['sides'][k] = dict(gear_off=k in s._free, stem_in=round(f['stem'], 4), eccentric_rod_in=round(f['rod'], 4), return_crank_deg=round(math.degrees(f['adv']), 4), nodes=n)
        return o
    # ---- what they can see
    def shift(s, n, side):
        if n in ('valve packing ring', 'valve crosshead'):
            x = 183.875 + (s._free[side] if side in s._free else s._gear(side)['v']) + (s._f[side]['stem'] if n == 'valve packing ring' else 0.); return x - s.x0[n, side]
        if n == 'crosshead body': return s._gear(side)['wx'] + s._lag[side] - s.x0[n, side]
        return 0.
    def ray(s, n, side, p, q):
        "all places in x where the line from p to q, along x, goes in or out of the pieces called n"
        d = s.shift(n, side); y = -1 if side == 'left' else 1; o = []
        for m in s.B[n, side]: o += [h.position[0] + d for h in m.ray_cast((p[0] - d, p[1] * y, p[2]), (q[0] - d, q[1] * y, q[2]))]
        return sorted(o)
def cyl(r, deg): a = math.radians(deg); return YV + r * math.cos(a), 67 + r * math.sin(a)
class Setter:
    ANG = None
    def __init__(s, e): s.e = e; s.say = []; s.film = None
    def keep(s, act, **k):
        "one thing done or read, with the pose at that moment"
        if s.film is not None: s.film.append(dict(n=len(s.film), act=act, **k, pose=s.e.pose()))
    # -- looking
    def crosshead(s, side): "tram g: from the back end of the guide bar to the crosshead"; e = s.e; a = min(e.ray('upper guide bar', side, (95, -46, 53), (115, -46, 53))); b = min(x for x in e.ray('crosshead body', side, (90, -49, 51), (170, -49, 51))); return b - a
    def ports(s, side):
        "clock places where a line just outside the bore runs through an open slot at both ends"
        o = []
        for d in range(0, 360, 5):
            y, z = cyl(6.15, d); h = s.e.ray('valve chest bushing', side, (184, y, z), (206, y, z)); k = s.e.ray('valve chest bushing', side, (184, y, z), (162, y, z))
            if len(h) >= 3 and len(k) >= 3: o.append(d)
        return o
    def edges(s, side):
        "both edges of the port and of the rings at each end, mean of three clock places: {end: (port in, port out, ring in, ring out)}, inches from the middle of the chest"
        if s.ANG is None: a = s.ports(side); Setter.ANG = [a[len(a) // 6], a[len(a) // 2], a[5 * len(a) // 6]]; Setter.PE = {}
        o = {}
        for end, g in (('front', 1), ('back', -1)):
            if (side, end) not in s.PE:
                q = []
                for d in s.ANG: y, z = cyl(6.15, d); h = sorted(abs(x - 184) for x in s.e.ray('valve chest bushing', side, (184, y, z), (184 + g * 22, y, z))); gap = [(a, b) for a, b in zip(h, h[1:]) if 1.5 < b - a < 2.6]; q.append(gap[0])
                s.PE[side, end] = np.mean(q, 0)
            r = []
            for d in s.ANG: y, z = cyl(5.93, d); h = [g * (x - 184) for x in s.e.ray('valve packing ring', side, (184, y, z), (184 + g * 26, y, z))]; r.append((min(h), max(h)))
            o[end] = (*s.PE[side, end], *np.mean(r, 0))
        return o
    def steam(s, side, end): "how far the steam edge of the ring has left the edge of the port (inside admission)"; a = s.edges(side)[end]; return a[2] - a[0]
    def exhaust(s, side, end): "how far the port is open to the exhaust, past the outer edge of the ring"; a = s.edges(side)[end]; return a[1] - a[3]
    def button(s, side): "valve tram: from the back chest cover to the front end of the valve crosshead"; h = s.e.ray('valve crosshead', side, (170, YV, 68.25), (120, YV, 68.25)); return max(h)
    # -- marks on the tyre. Tram h stands on a fixed point of the frame; its other end always meets the arc on the tyre at the same place in space, so a mark is a place on the tyre
    def mark(s): return -s.e.wheel()
    def bring(s, m): s.e.roll(-(m - s.mark()) - .0)          # roll till the mark stands under the tram
    def onto(s, side, want, way):
        "roll one way until tram g fits the mark again, never past it"
        far = s.crosshead(side) - want; k = None
        for _ in range(200):
            a = s.crosshead(side) - want
            if abs(a) < 2e-4 or a * far < 0: return
            st = min(.03, max(2e-5, .6 * abs(a) / k)) if k else .004; s.e.roll(way * st); b = s.crosshead(side) - want
            if abs(b - a) > 1e-6: k = abs(b - a) / st
    def dead_centre(s, side, end, lazy=False):
        "p. 21-22, Fig. 19. The drivers are rolled till the crosshead is near the end of its stroke"
        g = 1 if end == 'front' else -1; x = s.crosshead(side)
        while True:          # first wait till it moves towards that end
            s.e.roll(.05); y = s.crosshead(side); go = (y - x) * g > 1e-3; x = y
            if go: break
        while True:          # follow the crosshead to the end of the stroke
            s.e.roll(.05); y = s.crosshead(side)
            if (y - x) * g < -1e-4: break
            x = y
        s.e.roll(-.45); s.e.roll(.05)          # back again, then towards the centre, play taken up
        while abs(s.crosshead(side) - x) > .27: s.e.roll(.01)
        want = s.crosshead(side); b = s.mark(); s.keep('tram the crosshead, first mark on the tyre', side=side, end=end, mark_deg=round(math.degrees(b), 3), tram_in=round(want, 4))
        if lazy: s.e.roll(.12); s.onto(side, want, 1)          # the mistake: going on past the centre without coming back
        else: s.e.roll(.5); s.onto(side, want, -1)
        d = s.mark(); s.keep('crosshead meets the tram again past the centre, second mark', side=side, end=end, mark_deg=round(math.degrees(d), 3), tram_in=round(want, 4))
        if s.film is not None: s.bring((b + d) / 2); s.keep('dead centre: halfway between the two marks', side=side, end=end, mark_deg=round(math.degrees((b + d) / 2), 3)); s.bring(d)
        return dict(b=b, d=d, e=(b + d) / 2, tram=want)
    # -- the valve
    def admission(s, side):
        "p. 22-23, Fig. 22: gear off, the valve is tapped along till the feeler just enters at either port; a mark is scribed each time on the valve crosshead"
        o = {}
        for end, g in (('front', 1), ('back', -1)):
            x = 0.; s.e.slide(side, x)
            for _ in range(60):
                a = s.steam(side, end) - FEELER
                if abs(a) < 1e-4: break
                x -= g * a * .9; s.e.slide(side, x)
            o[end] = s.button(side); s.keep('gear off: valve tapped along till the feeler just enters, mark on the valve crosshead', side=side, end=end, tram_in=round(o[end], 4), port_open_in=round(s.steam(side, end), 4))
        s.e.couple(side); return o
    def leads(s, side, dc, adm):
        "p. 23: the engine on each dead centre, the reverse thrown over; distance between the marks"
        o = {}
        for end, g in (('front', 1), ('back', -1)):
            s.bring(dc[end]['e'])
            for gear in ('forward', 'back'): s.e.reverse(s.e.arms[gear]); o[end, gear] = g * (s.button(side) - adm[end]) + FEELER; s.keep('lead read between the marks', side=side, end=end, gear=gear, lead_in=round(o[end, gear], 4), port_open_in=round(s.steam(side, end), 4))
        s.e.reverse(s.e.arms['forward']); return o
    def beats(s, arm):
        "crank turn, in degrees from the front dead centre mark of the right side, at which each cylinder end opens to exhaust, engine running forward"
        e = s.e; e.reverse(arm); s.bring(s.dc['right']['front']['e']); m0 = s.mark(); n = 72; o = {}; K = [(a, b) for a in ('right', 'left') for b in ('front', 'back')]; last = {k: s.exhaust(*k) for k in K}
        for i in range(n + 12):
            e.roll(2 * math.pi / n); now = {k: s.exhaust(*k) for k in K}
            for k in K:
                if last[k] <= 0 < now[k] and k not in o:
                    lo, hi = -2 * math.pi / n, 0.; m = s.mark()
                    for _ in range(12):
                        c = (lo + hi) / 2; s.bring(m - c)
                        if s.exhaust(*k) > 0: hi = c
                        else: lo = c
                    s.bring(m); o[k] = math.degrees(m0 - m + (lo + hi) / 2) % 360
            last = now
        t = sorted((v, k) for k, v in o.items()); return dict(events=[dict(side=k[0], end=k[1], deg=round(v, 2)) for v, k in t], gaps=[round((t[(i + 1) % len(t)][0] - t[i][0]) % 360, 2) for i in range(len(t))])
def parts(L):
    f = L['front', 'forward'], L['front', 'back'], L['back', 'forward'], L['back', 'back']
    return dict(stem=(f[0] + f[1] - f[2] - f[3]) / 4, rod=((f[0] - f[1]) - (f[2] - f[3])) / 4, crank=((f[0] - f[1]) + (f[2] - f[3])) / 4)
def tidy(L): return {f'{a} port, {b} gear': round(v, 3) for (a, b), v in L.items()}
HOW = {
 'crank_deg': 'angle of the right crank as in turn.mjs: 0 when the crank points forward along the engine, growing as she runs forward. The left side is at crank_deg + 90. Set, not measured.',
 'front_mark_deg': 'crank_deg at which the right side stands on its front dead centre, found with tram and two marks on the tyre (p. 21, 22): halfway between two places where the crosshead stands at the same distance from the back end of the guide bar',
 'piston_in': 'distance from the back end of the guide bar to the crosshead, less its least value over the turn. A ray at y 49, z 51 in on the solids of raw/rods.npz',
 'valve_in': 'middle between the two inner ring edges, from the middle of the chest, forward positive. Rays along x at r 5.93 in, three clock places, on the ring solids of raw/cylinders.npz',
 'steam_open_in': 'inner (steam) edge of the ring past the inner edge of the port. Port edges: rays at r 6.15 in through the slots of the chest bushing, three clock places. Above 0 the port is open to live steam, below 0 it is closed by so much',
 'exhaust_open_in': 'outer edge of the port past the outer edge of the ring, same rays. Above 0 the port is open to the exhaust',
 'motion': 'between two readings the solids are moved by the linkage of physics/valvegear.mjs, with the faults or the corrections in it. Play in the main rod, 1/32 in, is in piston_in. Play and spring of the valve gear are not modelled',
 'full back': 'taken with the engine running back, then put in the order of growing crank_deg'}
GEARS = (('full forward', 'forward'), ('cut-off 50 %', '50'), ('cut-off 38 %', '38'), ('cut-off 25 %', '25'), ('full back', 'back'))
def turned(o):
    "a list taken running back, put in the order of growing crank angle"
    return {k: turned(v) if isinstance(v, dict) else [v[0]] + v[:0:-1] for k, v in o.items()}
def doc():
    "the rows of the table in MOTION.md are written from valve_setting.json, never by hand; the page reads the same file"
    J = json.load(open(os.path.join(HERE, 'valve_setting.json'))); f = os.path.join(HERE, 'MOTION.md'); T = open(f).read().split('\n'); row = {}; num = lambda v: f'{v:.3f}'.replace('0.', '.', 1)
    for q in J['stages']:
        if 'leads' in q: L_ = q['leads']; k = f"{q['side']} side " + ('as put up wrong' if q['stage'].startswith('admission') else 'set'); row[k] = f'| {k} | ' + ' | '.join(num(L_[n]) for n in ('front port, forward gear', 'front port, back gear', 'back port, forward gear', 'back port, back gear')) + ' |'
    B = {q['stage']: q['beats'] for q in J['stages'] if 'beats' in q}; g = lambda w, k: ', '.join(f'{x:.1f}' for x in B['beats ' + w][k]['gaps']); w = '- **Beats**, degrees between them, even = 90. ' + ' '.join(f"{n} {g('before', k)} before and {g('after', k)} after." for n, k in (('Full gear', 'full gear'), ('Half cut-off', 'cut-off half'), ('A quarter', 'cut-off quarter'))); n = 0
    for i, l in enumerate(T):
        for k, r in row.items():
            if l.startswith(f'| {k} |'): T[i] = r; n += 1
        if l.startswith('- **Beats**'): T[i] = w; n += 1
    assert n == 5, 'the table of the leads in MOTION.md has other rows'; open(f, 'w').write('\n'.join(T))
def table(right, dc, say, step=2):
    "valve against crank for flow and for the page, wrong and right: valve_motion.json"
    T = {}
    for name, f in (('wrong', FAULT), ('right', right)):
        e = Engine(f); s = Setter(e); T[name] = dict(faults={k: dict(return_crank_deg=round(math.degrees(v['adv']), 3), eccentric_rod_in=round(v['rod'], 3), stem_in=round(v['stem'], 3)) for k, v in f.items()}, gears={})
        for g, arm in GEARS:
            w = -1 if g == 'full back' else 1; e.reverse(e.arms[arm] if arm in e.arms else e.arms['cut'][arm]); e.roll(-w * .2 - e._th)          # the play is taken up in the way she runs
            G = {k: dict(piston_in=[], valve_in=[], front=dict(steam_open_in=[], exhaust_open_in=[]), back=dict(steam_open_in=[], exhaust_open_in=[])) for k in FAULT}
            for i in range(0, 360, step):
                e.roll(math.radians(w * i) - e._th)
                for k, o in G.items():
                    a = s.edges(k); o['piston_in'].append(s.crosshead(k)); o['valve_in'].append(round((a['front'][2] - a['back'][2]) / 2, 4))
                    for end in ('front', 'back'): o[end]['steam_open_in'].append(round(a[end][2] - a[end][0], 4)); o[end]['exhaust_open_in'].append(round(a[end][1] - a[end][3], 4))
            for o in G.values(): m = min(o['piston_in']); o['piston_in'] = [round(x - m, 4) for x in o['piston_in']]
            if w < 0: G = {k: turned(v) for k, v in G.items()}
            T[name]['gears'][g] = dict(reverse_arm=round(e._arm, 5), sides=G, most_open_in={f'{k} {n}': max(o[n]['steam_open_in']) for k, o in G.items() for n in ('front', 'back')})
    json.dump(dict(about='Valve position and port openings against crank angle for all four cylinder ends, before the setting (wrong) and after it (right). Made by dense/valve_setting.py, read on the solids. Not built in metal.', how=HOW, crank_deg=list(range(0, 360, step)), front_mark_deg=round(-math.degrees(dc['right']['front']['e']), 3), settings=T), open(os.path.join(HERE, 'valve_motion.json'), 'w'), separators=(',', ':')); say('valve_motion.json: ' + ', '.join(g for g, _ in GEARS) + '; wrong and right')
def replay(F):
    json.dump(dict(about='Every mark, reading and change of the valve setting in the order it was done, with the pose at that moment. Made by dense/valve_setting.py. Not built in metal.', pose='nodes: [x, z, turn about y] in inches and radians, engine frame, as in turn.mjs, but with the gear as wrong as it was at that moment. The eccentric rod is eccentric_rod_in between centres (drawn: 53). The spool stands stem_in further forward on its spindle than drawn. gear_off: the valve is pushed by hand. Reverse shaft and reach rod follow from reverse_arm (turn.mjs).', steps=F), open(os.path.join(HERE, 'valve_replay.json'), 'w'), separators=(',', ':'))
def main(quiet=False, drawn=False):
    say = (lambda *a: None) if quiet else (lambda *a: print(*a, flush=True)); e = Engine({k: dict(adv=0., rod=ROD, stem=0.) for k in FAULT}) if drawn else Engine(); s = Setter(e); st = []; ok = True; line = lambda L: '  '.join(f'{k} {v:+.3f}' for k, v in tidy(L).items())
    if drawn:
        s.dc = {side: {end: s.dead_centre(side, end) for end in ('front', 'back')} for side in ('right', 'left')}
        for side in s.dc: say(f'{side}, gear exactly as drawn: ' + line(s.leads(side, s.dc[side], s.admission(side))))
        return 0
    s.film = []; s.dc = {side: {end: s.dead_centre(side, end) for end in ('front', 'back')} for side in ('right', 'left')}
    for side in s.dc:
        t = [math.degrees(s.dc[side][k]['e']) for k in ('front', 'back')]; h = (t[0] - t[1]) % 360; say(f'{side}: dead centres trammed; between the two marks {h:.2f} degrees of tyre'); ok &= abs(h - 180) < .3
    st.append(dict(stage='dead centres', leaf='n222, n223', marks={a: {b: {k: round(math.degrees(v) if k != 'tram' else v, 3) for k, v in m.items()} for b, m in d.items()} for a, d in s.dc.items()}))
    ed = s.edges('right'); say('read on the solids, right side, inches from the middle of the chest: ' + '; '.join(f'{k} port {v[0]:.4f} to {v[1]:.4f}' for k, v in ed.items()))
    before = {a: s.beats(e.arms[b] if b in e.arms else e.arms['cut'][b]) for a, b in (('full gear', 'forward'), ('cut-off half', '50'), ('cut-off quarter', '25'))}; st.append(dict(stage='beats before', beats=before)); [say(f'beats before, {k}: gaps {v["gaps"]} degrees') for k, v in before.items()]
    for side in ('right', 'left'):
        adm = s.admission(side); L = s.leads(side, s.dc[side], adm); say(f'{side}, as put up: ' + line(L)); st.append(dict(stage='admission points and first leads', side=side, leaf='n223 to n225', leads=tidy(L), marks={k: round(v, 4) for k, v in adm.items()}))
        for turn in range(3):
            p = parts(L)
            if abs(p['stem']) > .004:
                d = -round(p['stem'] / .005) * .005; e.stem(side, d); s.keep('valve stem', side=side, change_in=round(d, 4)); adm = s.admission(side); L = s.leads(side, s.dc[side], adm); what = f'washer {d:.3f} in behind the shoulder of the stem' if d > 0 else f'{-d:.3f} in faced off the shoulder of the stem'
                say(f'  {what}: ' + line(L)); st.append(dict(stage='valve stem', side=side, leaf='n226', change=round(d, 4), do=what, leads=tidy(L)))
            for key, act, trial, step, word in (('rod', e.rod, .05, .01, 'eccentric rod'), ('crank', e.crank, .05, .01, 'return crank, measured at its pin')):
                p = parts(L)
                if abs(p[key]) > .004:
                    act(side, trial); s.keep('trial of ' + ('eccentric rod' if key == 'rod' else 'return crank'), side=side, change_in=trial); q = parts(s.leads(side, s.dc[side], adm)); k = (q[key] - p[key]) / trial; full = -round(p[key] / k / step) * step; act(side, full - trial); s.keep('eccentric rod' if key == 'rod' else 'return crank', side=side, change_in=round(full, 3)); L = s.leads(side, s.dc[side], adm)
                    do = f'{word} {"longer" if full > 0 else "shorter"} by {abs(full):.2f} in' if key == 'rod' else f'{word}, swung {"forward" if full > 0 else "back"} by {abs(full):.2f} in'; say(f'  tried {trial} in, found {k:+.3f} in of lead to the inch; {do}: ' + line(L)); st.append(dict(stage=word.split(',')[0], side=side, leaf='n226, n227', change=round(full, 3), trial=trial, lead_per_inch=round(k, 3), do=do, leads=tidy(L)))
            if max(L.values()) - min(L.values()) < .016: break
        spread = max(L.values()) - min(L.values()); see = {}
        for end in ('front', 'back'): s.bring(s.dc[side][end]['e']); see[end] = round(s.steam(side, end), 4)
        ok &= spread < 1 / 32; say(f'{side}: spread of the four leads {spread:.3f} in; port seen open on the dead centres, full forward: front {see["front"]:.3f}, back {see["back"]:.3f}'); st.append(dict(stage='check', side=side, leads=tidy(L), spread=round(spread, 4), seen_open=see))
    after = {a: s.beats(e.arms[b] if b in e.arms else e.arms['cut'][b]) for a, b in (('full gear', 'forward'), ('cut-off half', '50'), ('cut-off quarter', '25'))}; st.append(dict(stage='beats after', beats=after)); [say(f'beats after, {k}: gaps {v["gaps"]} degrees') for k, v in after.items()]
    worst = lambda B: {k: round(max(abs(g - 90) for g in v['gaps']), 2) for k, v in B.items()}; ok &= all(len(v['gaps']) == 4 for v in after.values()) and all(worst(after)[k] < worst(before)[k] for k in after)
    left = {k: dict(return_crank_deg=round(math.degrees(v['adv']), 3), eccentric_rod_in=round(v['rod'] - ROD, 3), stem_in=round(v['stem'], 3)) for k, v in e._f.items()}; put = {k: dict(return_crank_deg=round(math.degrees(v['adv']), 3), eccentric_rod_in=round(v['rod'] - ROD, 3), stem_in=round(v['stem'], 3)) for k, v in FAULT.items()}
    say(f'opened afterwards: faults put in {put}\n                   left over      {left}'); bad = Setter(e).dead_centre('right', 'front', lazy=True); miss = math.degrees(abs((bad['e'] - s.dc['right']['front']['e'] + math.pi) % (2 * math.pi) - math.pi)); say(f'planted mistake: second mark made without coming back past the centre, so that the play lies on the other side: dead centre {miss:.2f} degrees wrong'); ok &= miss > .1
    replay(s.film); table({k: dict(v) for k, v in e._f.items()}, s.dc, say)
    json.dump(dict(about='Valves set by the shop method on the solids. Made by dense/valve_setting.py. Not built in metal.', source="Machinery's Reference Series No. 84, pp. 21 to 27, leaves n222 to n228, https://archive.org/details/locomotivebuildi00flanrich", target='inferred: the four leads of a side equal, as the shop text of 1911-12 wants them on another class (No. 84 p. 23, leaf n224); no printed K4s lead was found', assumed=dict(play_in=PLAY, feeler_in=FEELER, faults=put), left=left, worst_beat_deg=dict(before=worst(before), after=worst(after)), forgot_the_play_deg=round(miss, 2), stages=st, ok=bool(ok)), open(os.path.join(HERE, 'valve_setting.json'), 'w'), indent=1)
    doc()
    print('valves set: ' + ('all four leads equal, beats more even' if ok else 'NOT RIGHT')); return 0 if ok else 1
if __name__ == '__main__': sys.exit(main('--quiet' in sys.argv, '--drawn' in sys.argv))
