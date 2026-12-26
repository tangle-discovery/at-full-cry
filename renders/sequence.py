"""The machine as far as it has got at one moment of the building order (dense/order.json), read as it is written there."""
import json, os
DENSE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/dense'
O = json.load(open(DENSE + '/order.json')); STEPS = {s['id']: s for s in O['steps']}; FLOOR = [s for s in O['steps'] if not s['bench']]      # the steps on the erecting floor, in order


def spread(q):
    "sub/name#3-9 -> each piece"
    n, k = q.rsplit('#', 1); a, _, b = k.partition('-'); return [f'{n}#{i}' for i in range(int(a), int(b or a) + 1)]


def bench(name, seen=()):
    "every piece of an assembly built apart, with the smaller assemblies it took in"
    out = []
    for i in O['benches'][name]['steps']: out += brings(STEPS[i])
    return out


def brings(s):
    "every piece that arrives by one step"
    out = []
    for m in s['moves']: out += bench(m['bench']) if 'bench' in m else [p for q in m['pieces'] for p in spread(q)]
    return out


def until(step):
    "pieces standing on the floor just before this step, and the pieces this step is bringing"
    done = set()
    for s in FLOOR:
        if s['id'] == step: return done, set(brings(s))
        done.update(brings(s))
    raise KeyError(step)


PROOF = {}


def proof(dense=None):
    "dense/order/proof.json, but only if it was given on the very solids, order and joints that are drawn here (the hashes of page/tests/fingerprint.py, as the page reads them): (proof or None, why)"
    import sys; dense = dense or DENSE; f = dense + '/order/proof.json'
    if not os.path.exists(f): return None, 'none: there is no proof.json'
    J = json.load(open(f)); sys.path.insert(0, os.path.join(DENSE, '..', 'page', 'tests'))
    try: from fingerprint import fingerprint
    except ImportError: return None, 'none: page/tests/fingerprint.py is not here, so the hashes cannot be compared'
    if J.get('draft'): return None, 'none: the proof is marked as a draft'
    now, was = fingerprint(dense), J.get('hash') or {}; d = [k for k in ('solids', 'order', 'joints') if not was.get(k) or was[k] != now[k]]
    return (None, 'none: it was given on other ' + ', '.join(d)) if d else (J, 'its hashes fit the solids, the order and the joints drawn')


def ways():
    "the straight end of the way in of every piece and bench for which dense/order/prove.py found one that is free: id -> (x, y, z). The rest has none proven"
    out = {}; J, why = proof(); PROOF['why'] = why; print('## proof of the order:', why)
    if J is None: return out
    for legs, names in J['ways']:
        v = legs[-1][:3] if isinstance(legs[0], list) else legs[:3]
        if any(v):
            for n in names:
                for i in spread(n) if '#' in n else [n]: out[i] = tuple(v)
    return out


def timetable(seconds, present, size, gap=.0):
    """when each piece comes, for a film of the whole order that lasts so many seconds: id -> (second it sets off, second it is home, way or None).
    Steps follow one another as in the order; a step with much to see gets longer. Inside a step the pieces come one after the other."""
    import math; W = ways(); rows = []; when = {}; steps = []
    for s in FLOOR:
        bodies = []
        for m in s['moves']:
            if 'bench' in m: bodies.append(([i for i in bench(m['bench']) if i in present], W.get('bench:' + m['bench'])))
            else: bodies += [([i], W.get(i)) for r in m['pieces'] for i in spread(r) if i in present]
        bodies = [b for b in bodies if b[0]]
        if bodies: rows.append((s, bodies, .35 + min(2.2, 1.1 * sum(size[i] for b, _ in bodies for i in b) ** .33) + .12 * math.log1p(len(bodies))))
    k = (seconds - 1.) / sum(r[2] for r in rows); t = .5
    for s, bodies, w in rows:
        T = w * k; go = min(.8, max(.30, T * .8)); n = len(bodies); steps.append((round(t, 3), s['id'], s['title']))
        for j, (ids, way) in enumerate(bodies):
            a = t + (T * .9) * j / max(1, n)
            for i in ids: when[i] = (a, a + go, way)
        t += T
    return when, steps
