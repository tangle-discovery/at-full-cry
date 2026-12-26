#!/usr/bin/env python
"""Does the gear assemble and clear itself?  Solves all crank angles against physics/valvegear.mjs, then measures solid interference at 12 angles in full gear, 25 per cent and mid gear."""
import sys, os, json, math, subprocess, itertools, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/src')
import params, assembly, gear, kit; from kit import *
OV = {k: json.loads(v) for k, v in (a.split('=') for a in sys.argv[1:] if '=' in a)}          # python check_gear.py cylinder.stroke=30 --quick : the same check on a changed engine
P = assembly.setup(params.load(overrides=OV)); g = P.g
js = """import {Gear} from '%s/../physics/valvegear.mjs'; const g=new Gear(), o=[]; for(const u of [-9.2,-4,0,6]){const a=g.armFor(u); for(let k=0;k<72;k++){g.reset(a,k*Math.PI/36); const p=g.pose(k*Math.PI/36,a); o.push([k*Math.PI/36,a,p.u,p.be,p.v+g.off,p.ph,p.wx,...p.D,...p.T,...p.F]);}} console.log(JSON.stringify(o))""" % HERE
R = json.loads(subprocess.run(['node', '--input-type=module', '-e', js], capture_output=True, text=True, check=True).stdout); m = 0
for r in R:
    p = gear.pose(g, r[0], r[1]); m = max(m, *(abs(a - b) for a, b in zip(r[2:], (p.u, p.be, p.v, p.ph, p.wx, *p.D, *p.T, *p.F))))
if not OV: print(f'{len(R)} poses agree with valvegear.mjs to {m:.1e} in')
bad = not OV and m > 1e-6
keep = {}
for f in (assembly.n_gear, assembly.n_rods, assembly.n_piston, assembly.n_valve):
    for n in f(P):
        if n.name.endswith('_R'): keep[n.name] = n
import frame; st = {'guides': frame.guides(P), 'link_bracket': frame.link_bracket(P)}
S = {k: [(p['mat'], p['shape'], p['shape'].bounding_box()) for p in n.parts] for k, n in keep.items()}
for k, d in st.items(): S[k] = [(a, s, s.bounding_box()) for a, v in d.items() for s in v if s.bounding_box().max.Y < 0]
def placed(k, th, arm):
    if k in st: return [(a, s) for a, s, _ in S[k]]
    at = assembly.place_right(P, k, th, arm); return [(m_, assembly.at_pose(s, at)) for m_, s, _ in S[k]]
# pins, bushes and mating fits legitimately share faces; report anything over 0.05 cu in between bodies
hits = {}
names = list(S); quick = '--quick' in sys.argv
for u, tag in ((g.fullFwd, 'full'), (-3.0, 'short'), (0, 'mid'), (gear.stops(g)[1], 'back')):
    arm = gear.arm_for(g, u)
    for i in range(0, 12, 3 if quick else 1):
        th = i * math.pi / 6; Q = {k: [(m_, s, s.bounding_box()) for m_, s in placed(k, th, arm)] for k in names}
        for a, b in itertools.combinations(names, 2):
            if a in st and b in st: continue
            for ma, sa, ba in Q[a]:
                for mb, sb, bb in Q[b]:
                    if ba.min.X > bb.max.X or bb.min.X > ba.max.X or ba.min.Y > bb.max.Y or bb.min.Y > ba.max.Y or ba.min.Z > bb.max.Z or bb.min.Z > ba.max.Z: continue
                    q_ = common(sa, sb); v = volume(q_)
                    if v > .05: k = (a, ma, b, mb); w = hits.get(k, (0, '')); hits[k] = max(w, (v, f'{tag} {i * 30} deg at ' + ' '.join(f'{c:.1f}' for c in (q_.center() if hasattr(q_, 'center') else (0, 0, 0)))))
for k, v in sorted(hits.items(), key=lambda t: -t[1][0]): print(f'{v[0]:8.2f} cu in  {".".join(k[:2]):28s} x {".".join(k[2:]):28s} worst {v[1]}')
print(len(hits), 'interfering pairs'); OV or json.dump({'max_pose_error_in': m, 'interference': [[*k, *v] for k, v in hits.items()]}, open(HERE + '/gear_check.json', 'w'), indent=0)
sys.exit(1 if bad or hits else 0)
