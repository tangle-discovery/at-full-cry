#!/usr/bin/env python
"""~/render/fit/OWNERS.txt: what each owner has to mend, largest first. strict.py writes it at its end and fitloop.py again when the loose pieces are judged, so every round renews it.
    . ~/shop/env.sh; python owners.py        writes it again from the last strict.json and fit.json"""
import os, json, time, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.expanduser('~/render/fit')
OWN = collections.OrderedDict([('chassis', 'frame drivers trucks'), ('rods and valve gear', 'cylinders rods valvegear'), ('boiler', 'boiler firebox smokebox'), ('cab and backhead (joints)', 'cab backhead'), ('fittings, front end, tender', 'mountings frontend tender'), ('brakes and tender trucks', 'brakes tendertrucks')])          # who keeps which file; change it here
def kind(why):
    k, y = why or ('', 'no rule was tried')
    if 'they move' in y: return 'they move against each other'
    if 'head stands' in y: return 'head in the metal; ' + y.split(', but ')[-1].split(':')[0]
    if k == 'spot face': return 'nut or head in the metal; ' + y.split(', the')[0]
    if 'not round' in y or 'of its section' in y or 'no axis' in y: return 'fastening off its hole or over an edge; ' + y.split(';')[0]
    if y.startswith('it would'): return 'cut refused; ' + y
    return 'two bodies in one place; ' + y.split(', the')[0]
def clock(t): return time.strftime('%d %b %H:%M:%S', time.gmtime(t)) + ' UTC'
def write():
    s = json.load(open(D + '/strict.json')); ts = os.path.getmtime(D + '/strict.json'); fit = os.path.join(HERE, 'out', 'joined.json'); tf = os.path.getmtime(fit) if os.path.exists(fit) else ts; vol = lambda q: q.get('sum', q['n'] * q['most'])
    F, tl = [], 0
    try: F = json.load(open(HERE + '/fit.json'))['floats']; tl = os.path.getmtime(HERE + '/fit.json')
    except Exception: pass
    late = [os.path.basename(f)[:-4] for f in sorted(glob.glob(HERE + '/raw/*.npz')) if '.tmp' not in f and os.path.getmtime(f) > tf]
    o = [f"ROUND: fit-up of {clock(tf)}, shared space judged {clock(ts)}, loose pieces judged {clock(tl) if tl else 'never'}" + ('' if tl > ts else ' (from the round before; this round renews them in some minutes)'),
         'Redrawn since that fit-up, so their lines may be old: ' + (', '.join(late) or 'nothing'), f"In all {sum(q['n'] for q in s)} pairs, {len(s)} kinds, {sum(map(vol, s)):.1f} cu in; {sum(f['n'] * f['times'] for f in F)} loose pieces. A pair between two owners stands under both.",
         'What is printed stands, what is assumed gives way; whose bolt it is clears the head; nobody widens a rule. If a pair really is a joint, tell the owner of joints.json.', 'pairs    cu in  pieces | what is wrong | one place, inches, engine frame']
    names = {x for q in s for x in (q['a'].split('/')[0], q['b'].split('/')[0])} | {f['sub'] for f in F}; own = dict(OWN); rest = names - set(' '.join(OWN.values()).split())
    if rest: own['no owner named in owners.py'] = ' '.join(sorted(rest))
    for w, subs in own.items():
        S = set(subs.split()); L = sorted((q for q in s if S & {q['a'].split('/')[0], q['b'].split('/')[0]}), key=lambda q: (-vol(q), q['a'], q['b'])); M = [f for f in F if f['sub'] in S]
        o += ['', f"======== {w.upper()} ({', '.join(subs.split())}): {sum(q['n'] for q in L)} pairs, {sum(map(vol, L)):.1f} cu in; {sum(f['n'] * f['times'] for f in M)} loose pieces"]
        o += [f"{q['n']:5d} {vol(q):8.3f}  {q['a']} | {q['b']} | {kind(q['why'])} | {q['at']}" for q in L]
        o += [f"loose: {f['sub']}/{f['name']}" + (f" with {f['n'] - 1} pieces on it" if f['n'] > 1 else '') + (f", {f['times']} times" if f['times'] > 1 else '') + f": {f['gap']} in from {f['nearest']} | {f['at']}" for f in M]
    p = D + '/OWNERS.txt'; open(p + '.part', 'w').write('\n'.join(o) + '\n'); os.replace(p + '.part', p); return o
if __name__ == '__main__': print('\n'.join(l for l in write() if l.startswith(('ROUND', 'Redrawn', 'In all', '===='))))
