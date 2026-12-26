#!/usr/bin/env python
"""Joins the section files dense/order/<section>.json into one sequence, dense/order.json.      python order/join.py
A section file is a list of steps; the format is in CREW.md. Selectors are resolved by pick.py. The order obeys `after`; between steps that do not depend on
each other the files' own order is kept, and a bench is finished before the step that takes it.
Errors, each printed and counted; any of them makes the exit status 1:
  a selector that is unknown or takes nothing; a piece that arrives twice; a piece that never arrives; a bench never used or used twice; a circle in `after`;
  finish that lies on nothing; an `after` or `until` that names no step, or an `until` that does not come later; two steps with one id; a field that is missing or not one of the words allowed.
What finish.json calls finish (paint, marks, films) needs no step: it arrives with the piece it lies on. A selector may still name it.
In a step the pieces arrive one after the other, in the order of `add` and, inside one selector, in pick.py's order."""
import sys, os, re, json, glob, heapq, collections
HERE = os.path.dirname(os.path.abspath(__file__)); DENSE = os.path.dirname(HERE); sys.path.insert(0, DENSE)
HOW = {'straight', 'legs', 'screw', 'press', 'shrink', 'hot rivet', 'bent', 'poured', 'laid'}; UNTESTED = {'bent', 'poured', 'laid'}
IS = {'recorded', 'borrowed', 'assumed'}; NOTSECTION = {'proof.json', 'proof_fine.json'}
KNOWN = set('id shop title do after bench add way how tool is src why why_not_tested held until no_tool note made apart thick'.split())
def sections(folder=HERE): return [f for f in sorted(glob.glob(os.path.join(folder, '*.json'))) if os.path.basename(f) not in NOTSECTION]
def ranges(ids):
    "a list of piece ids written short and in the same order: sub/name#3-9"
    o = []
    for q in ids:
        n, k = q.rsplit('#', 1); k = int(k)
        if o and o[-1][0] == n and o[-1][2] == k - 1: o[-1][2] = k
        else: o.append([n, k, k])
    return [f'{n}#{a}' if a == b else f'{n}#{a}-{b}' for n, a, b in o]
def unranges(L):
    for q in L:
        n, k = q.rsplit('#', 1); a, _, b = k.partition('-')
        for i in range(int(a), int(b or a) + 1): yield f'{n}#{i}'
def shape(s):
    "what is wrong in the writing of one step"
    e = []
    for k in ('id', 'title', 'do', 'add', 'how', 'is'):
        if not s.get(k): e.append(f'has no `{k}`')
    if s.get('how') and s['how'] not in HOW: e.append(f'how "{s["how"]}" is not one of {sorted(HOW)}')
    if s.get('is') and s['is'] not in IS: e.append(f'is "{s["is"]}" is not one of {sorted(IS)}')
    if s.get('is') in ('recorded', 'borrowed') and not s.get('src'): e.append(f'is {s["is"]} but names no `src`')
    if s.get('how') in UNTESTED and not s.get('why_not_tested'): e.append(f'how "{s["how"]}" cannot be tested: `why_not_tested` is missing')
    w = s.get('way')
    if w is not None:
        num = lambda v, n: isinstance(v, list) and len(v) == n and all(isinstance(x, (int, float)) for x in v) and any(v[:3])
        if w and isinstance(w[0], list):
            if not all((num(l, 4) or (l == w[-1] and len(l) == 4 and len(w) > 1 and l[:3] == [0, 0, 0])) and l[3] > 0 for l in w): e.append('a leg of `way` is not [dx,dy,dz,inches] (only the last leg may be [0,0,0,inches]: each piece in its own straight way)')
        elif not num(w, 3): e.append('`way` is not [dx,dy,dz]')
    if s.get('how') == 'legs' and not (w and isinstance(w[0], list)): e.append('how is legs but `way` is not a list of legs')
    q = s.get('made')
    if q is not None:                                                           # an end made in place
        size = lambda v: isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) and x > 0 for x in v)
        if not isinstance(q, dict) or set(q) - {'ends', 'drive', 'hold', 'src'} or q.get('ends') not in ('one', 'both') or not size(q.get('drive')) or not size(q.get('hold')) or not q.get('src'): e.append('`made` is {"ends": "one" or "both", "drive": [width, length] of the hammer or snap, "hold": [width, length] of what holds against it, "src": where the sizes come from}')
        if not s.get('apart'): e.append('`made` without `apart`: how is the made end taken off again?')
    # over .012 (prove.GRAZE), or it needs no reason; .05 (prove.PAINT) is the most a coat of paint may be: more is no film, whatever the reason
    if 'thick' in s and not (isinstance(s['thick'], list) and s['thick'] and all(isinstance(t, dict) and set(t) == {'body', 'with', 'most', 'why'} and all(isinstance(t[k], str) and t[k].strip() for k in ('body', 'with', 'why')) and isinstance(t['most'], (int, float)) and not isinstance(t['most'], bool) and .012 < t['most'] <= .05 for t in s['thick'])): e.append('`thick` is a list of {"body": "rods/x", "with": "rods/y", "most": inches at the thickest place, over .012 and at most .05, "why": the reason} for bodies that prove.py lists as THICK FILM')
    if 'until' in s and not (isinstance(s['until'], str) and s['until'] and s.get('held')): e.append('`until` is the id of the step by which a held piece carries itself; it needs `held`')
    for k in s:
        if k not in KNOWN: e.append(f'field `{k}` is not known')
    return e
def hosts(S):
    "finish.py: what is painted, struck or cast on a piece, and the piece it is on. Kept in dense/out for as long as no solid and no line of finish.json changes"
    import finish, hashlib
    N = [f'{a}/{b}' for a, b in zip(S.sub, S.name)]; F = [i for i, n in enumerate(N) if finish.of(n)]
    if not F: return [], {}
    h = hashlib.sha256('|'.join(S.id).encode())
    for q in ('finish.py', 'finish.json'): h.update(open(os.path.join(DENSE, q), 'rb').read())
    for p in S.P: h.update(p['V'].tobytes())
    for t in S.T: h.update(t.tobytes())
    key = h.hexdigest(); f = os.path.join(DENSE, 'out', '.finish_hosts.json')
    try:
        k = json.load(open(f))
        if k['key'] == key: return F, {int(a): b for a, b in k['hosts'].items()}
    except (OSError, ValueError, KeyError): pass
    H = {int(a): int(b) for a, b in finish.hosts(S).items()}; tmp = f'{f}.{os.getpid()}.tmp'
    with open(tmp, 'w') as o: json.dump(dict(key=key, hosts=H), o)
    os.replace(tmp, f); return F, H
def join(S, folder=HERE):
    "S: pick.Pieces. Gives the joined order and a list of errors {kind, step, text}"
    err = []; bad = lambda kind, step, text: err.append(dict(kind=kind, step=step, text=text)); steps = []; files = sections(folder)
    for f in files:
        sec = os.path.basename(f)[:-5]
        try: L = json.load(open(f))
        except ValueError as x: bad('file', sec, f'cannot be read: {x}'); continue
        L = L.get('steps', []) if isinstance(L, dict) else L
        for s in L:
            if not isinstance(s, dict) or not s.get('id'): bad('field', sec, f'a step without id: {str(s)[:80]}'); continue
            steps.append(dict(s, section=sec))
    ix = {}
    for s in steps:
        if s['id'] in ix: bad('id', s['id'], 'two steps have this id')
        ix.setdefault(s['id'], s)
        for t in shape({k: v for k, v in s.items() if k != 'section'}): bad('field', s['id'], t)
    steps = list(ix.values()); makes = collections.defaultdict(list); uses = collections.defaultdict(list)
    for s in steps: makes[s.get('bench') or ''].append(s['id'])
    came = {}
    for s in steps:
        s['moves'] = []
        for a in s.get('add') or []:
            if a.startswith('bench:'):
                b = a[6:]; uses[b].append(s['id'])
                if b not in makes: bad('bench', s['id'], f'"{b}" is a bench that no step builds')
                else: s['moves'].append(dict(bench=b))
                continue
            try: P = S.take(a)
            except Exception: P = None
            if not P: bad('selector', s['id'], f'"{a}" ' + ('takes no piece' if P == [] else 'cannot be read')); continue
            twice = [i for i in P if i in came]
            if twice: bad('twice', s['id'], f'{len(twice)} pieces of "{a}" have already arrived, in {sorted({came[i] for i in twice})[:3]}: {ranges([S.id[i] for i in twice])[:4]}')
            new = [i for i in P if i not in came]; came.update((i, s['id']) for i in new)
            if new: s['moves'].append(dict(sel=a, ix=new))
    F, H = hosts(S); on = collections.defaultdict(list)                       # finish that no selector names arrives with the piece it is on
    for i in F:
        if i in came: continue
        if i not in H: bad('finish', '', f'{S.id[i]} is finish and lies on nothing'); came[i] = None
        elif H[i] in came: on[came[H[i]]].append(i)
    for s in steps:
        if on[s['id']]: s['moves'].append(dict(sel='finish on its host', ix=on[s['id']], hosts=[H[i] for i in on[s['id']]])); came.update((i, s['id']) for i in on[s['id']])
    for b in makes:
        if b and not uses[b]: bad('bench', makes[b][0], f'bench "{b}" is built but never used')
        if b and len(uses[b]) > 1: bad('bench', uses[b][1], f'bench "{b}" is used {len(uses[b])} times: {uses[b]}')
    rank = {q: k for k, q in enumerate(ix)}; need = {q: set() for q in ix}
    for s in steps:
        for a in s.get('after') or []:
            if a in ix: need[s['id']].add(a)
            else: bad('after', s['id'], f'comes after "{a}", which is no step')
        for m in s['moves']:
            if 'bench' in m: need[s['id']] |= set(makes[m['bench']])
    nxt = collections.defaultdict(list); left = {q: len(n) for q, n in need.items()}; [nxt[a].append(q) for q, n in need.items() for a in n]; H = [rank[q] for q in ix if not left[q]]; heapq.heapify(H); names = list(ix); seq = []
    while H:
        q = names[heapq.heappop(H)]; seq.append(q)
        for n in nxt[q]:
            left[n] -= 1
            if not left[n]: heapq.heappush(H, rank[n])
    if len(seq) < len(ix):                                               # what is left holds a circle: walk back until a step comes again
        q = next(q for q in ix if q not in set(seq)); done = set(seq); seen = []
        while q not in seen: seen.append(q); q = next(a for a in sorted(need[q]) if a not in done)
        bad('circle', q, 'steps wait for each other: ' + ' <- '.join(seen[seen.index(q):] + [q])); seq += [q for q in ix if q not in done]
    at = {q: n for n, q in enumerate(seq)}
    for q in seq:
        u = ix[q].get('until')
        if not isinstance(u, str): continue
        if u not in ix: bad('until', q, f'is held until "{u}", which is no step')
        elif at[u] <= at[q]: bad('until', q, f'is held until "{u}", which comes before it or is the step itself')
    never = [i for i in range(len(S.id)) if i not in came]; K = collections.Counter(S.id[i].rsplit('#', 1)[0] for i in never)
    if never: err.append(dict(kind='never', step='', text=f'{len(never)} pieces of {len(K)} kinds never arrive', by_sub=dict(collections.Counter(S.sub[i] for i in never)), kinds=dict(sorted(K.items()))))
    return dict(sections=[os.path.basename(f)[:-5] for f in files], steps=[ix[q] for q in seq], never=never), err
def write(S, O, err, path=os.path.join(DENSE, 'order.json')):
    out = []
    for n, s in enumerate(O['steps']):
        t = {k: v for k, v in s.items() if k != 'moves'}; t['n'] = n + 1; t['moves'] = [m if 'bench' in m else dict(sel=m['sel'], pieces=ranges([S.id[i] for i in m['ix']]), **({'on': [S.id[i] for i in m['hosts']]} if 'hosts' in m else {})) for m in s['moves']]; out.append(t)
    B = collections.defaultdict(lambda: dict(steps=[], used_by=None))
    for s in O['steps']:
        if s.get('bench'): B[s['bench']]['steps'].append(s['id'])
        for m in s['moves']:
            if 'bench' in m: B[m['bench']]['used_by'] = s['id']
    J = dict(_='Joined by dense/order/join.py from dense/order/*.json. Do not edit. A move is one selector whose pieces arrive one by one in the order written, or a finished bench that arrives as one body.', sections=O['sections'], pieces=len(S.id), arriving=len(S.id) - len(O['never']), errors=len(err), steps=out, benches=B)
    tmp = f'{path}.{os.getpid()}.tmp'; open(tmp, 'w').write(json.dumps(J, indent=0, ensure_ascii=False)); os.replace(tmp, path)
def say(err, most=60):
    for e in err[:most]: print(f'ERROR {e["kind"]:8} {e["step"]}: {e["text"]}' + (f'\n               by file: {e["by_sub"]}' if 'by_sub' in e else ''))
    if len(err) > most: print(f'... and {len(err) - most} more errors')
if __name__ == '__main__':
    import pick
    S = pick.Pieces(); O, err = join(S); write(S, O, err); say(err)
    print(f'{len(O["sections"])} sections, {len(O["steps"])} steps, {len(S.id) - len(O["never"])} of {len(S.id)} pieces arrive, {len(err)} errors -> dense/order.json'); sys.exit(bool(err))
