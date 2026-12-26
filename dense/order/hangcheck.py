#!/usr/bin/env python
"""Does anything hang in the air while the engine is put together?      python order/hangcheck.py [SECTION ...] [--jobs N] [--all]      python order/hangcheck.py --selftest
prove.py asks whether a body touches something when it arrives, and is content with any word in `held`. That lets two faults through: a piece may touch only a piece that itself hangs,
and what jacks or a crane hold may hang for five hundred steps. Here every contact between finished solids is measured once (gap under prove.TOUCH), and the order is played through:
  stands    joined by contacts to the first piece laid down in its assembly, by the end of its step
  HELD      not joined, but the step names what holds it (`held`) and the step by whose end it must carry itself (`until`, a step id), and it does
  LATE      it is joined later than `until` says, or never
  NO END    the step names what holds it, but no `until`; printed with the step that does join it, which is the one to write, if a shop would hold it so long
  HANGS     not joined and nothing is named
One assembly is the engine on its blocks and each bench. What still hangs on a bench when the bench is done must be named there (`held`), and is looked at again where the bench arrives: a bench comes in as many groups as its contacts make.
The end for what is held on a bench is the arrival of the bench; it needs no `until` there. Contact is no proof of strength: that a long pipe is held only at one end is not seen. FAR lists that: a body, or a group that came
in one step, reaching more than --far inches (36) beyond every contact it has with what stood there before, along its longest way.
Exit status 0 only if nothing HANGS, is LATE or has NO END."""
import sys, os, argparse, collections, multiprocessing as mp, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DENSE = os.path.dirname(HERE); sys.path[:0] = [DENSE, HERE]
class Join:
    def __init__(s): s.p = {}
    def root(s, a):
        s.p.setdefault(a, a)
        while s.p[a] != a: s.p[a] = s.p[s.p[a]]; a = s.p[a]
        return a
    def tie(s, a, b):
        a, b = s.root(a), s.root(b)
        if a != b: s.p[max(a, b)] = min(a, b)
def play(steps, near):
    """steps: [(id, assembly, [[pieces of a body], ...], held)] in order; near: piece -> {piece it touches}. A bench that arrives comes as the groups its contacts make.
    Gives [(step number, first piece, held, number of the step that joins it or None)]"""
    J = collections.defaultdict(Join); base = {}; here = collections.defaultdict(set); open_ = collections.defaultdict(list); out = []
    def groups(g):
        T = Join(); q = set(g)
        for i in g:
            T.root(i)
            for k in near.get(i, ()):
                if k in q: T.tie(i, k)
        o = collections.OrderedDict(); [o.setdefault(T.root(i), []).append(i) for i in g]; return list(o.values())
    for n, (sid, b, bodies, held) in enumerate(steps):
        j = J[b]; new = []; bodies = [h for g in bodies for h in (groups(g) if len(g) > 1 else [g])]
        for g in bodies:
            if b not in base: base[b] = g[0]
            for i in g:
                j.tie(g[0], i); here[b].add(i)
                for k in near.get(i, ()):
                    if k in here[b]: j.tie(i, k)
            new.append(g[0])
        r = j.root(base[b]); keep = []
        for q in open_[b]:
            if j.root(q[1]) == r: out.append((q[0], q[1], q[2], n))
            else: keep.append(q)
        open_[b] = keep + [(n, i, held) for i in new if j.root(i) != r]
    for b in open_: out += [(q[0], q[1], q[2], None) for q in open_[b]]
    return sorted(out, key=lambda q: q[:2])
def verdict(n, held, j, until, bench=''):
    "n step, held what is named, j step that joins it or None, until the step it is due by or None"
    if not held: return 'HANGS'
    if bench: return 'HELD'
    if until is None: return 'NO END'
    return 'HELD' if j is not None and n <= j <= until else 'LATE'
def selftest():
    near = {1: {0}, 0: {1}, 2: {3}, 3: {2, 4}, 4: {3, 1}}
    S = [('frame', '', [[0], [1]], ''), ('hose', '', [[2]], ''), ('cock', '', [[3]], 'jacks'), ('pipe', '', [[4]], '')]; o = play(S, near)
    assert o == [(1, 2, '', 3), (2, 3, 'jacks', 3)], o                      # the hose touches only the cock, the cock hangs too; both are joined by the pipe
    assert play([S[0], S[3], S[2], S[1]], near) == []                       # the right order
    assert play([('b', 'bench', [[2], [3]], ''), ('frame', '', [[0], [1]], ''), ('x', '', [[2, 3]], ''), ('pipe', '', [[4]], '')], near) == [(2, 2, '', 3)]      # a bench whose pieces touch hangs as one body
    assert play([('b', 'bench', [[0], [2]], 'blocks'), ('x', '', [[1]], ''), ('y', '', [[0, 2]], ''), ('z', '', [[3], [4]], '')], near) == [(0, 2, 'blocks', None), (2, 2, '', 3)]      # and one whose pieces do not, does not
    assert play([('frame', '', [[0], [1]], ''), ('pair', '', [[2], [3]], '')], {0: {1}, 1: {0}, 2: {3}, 3: {2}}) == [(1, 2, '', None), (1, 3, '', None)]      # two that touch each other and nothing else
    assert [verdict(1, '', 3, 3), verdict(2, 'jacks', 3, None), verdict(2, 'jacks', 3, 3), verdict(2, 'jacks', 3, 2), verdict(2, 'jacks', None, 9)] == ['HANGS', 'NO END', 'HELD', 'LATE', 'LATE']
    print('selftest passed: chain of hanging pieces, held piece, right order, benches')
G = {}
def gaps(c):
    import prove as pv
    m = G['m']; o = []
    for i in c:
        J = np.where((m.lo <= m.hi[i] + pv.TOUCH).all(1) & (m.hi >= m.lo[i] - pv.TOUCH).all(1))[0]
        for j in J[J > i]:
            j = int(j); lo, hi = np.maximum(m.lo[i], m.lo[j]) - .06, np.minimum(m.hi[i], m.hi[j]) + .06; import manifold3d as m3
            box = m3.Manifold.cube(tuple(hi - lo)).translate(tuple(lo)); a, b = pv.solid(m, i), pv.solid(m, j)
            a = a ^ box if a.num_tri() > 400 else a; b = b ^ box if b.num_tri() > 400 else b          # only the metal near the other piece matters
            if a.is_empty() or b.is_empty(): continue
            if a.min_gap(b, pv.TOUCH * 1.01) < pv.TOUCH: o.append((i, j))
    return o
def main():
    A = argparse.ArgumentParser(); A.add_argument('section', nargs='*'); A.add_argument('--jobs', type=int, default=int(os.environ.get('FARM_CPUS') or os.environ.get('FIT_JOBS', 4))); A.add_argument('--all', action='store_true'); A.add_argument('--far', type=float, default=36.); A.add_argument('--selftest', action='store_true'); a = A.parse_args()
    selftest()
    if a.selftest: return 0
    os.chdir(DENSE); import pick, prove as pv, join as jn
    S = pick.Pieces(); O, err = jn.join(S); m = pv.Machine(S); film = pv.films(m, O); M, B = pv.moves(O, film); G['m'] = m; use = sorted({i for q in M for i in q['I']}); C = [use[k:k + 60] for k in range(0, len(use), 60)]; near = collections.defaultdict(set)
    with mp.get_context('fork').Pool(a.jobs) as P:
        for o in P.imap_unordered(gaps, C):
            for i, j in o: near[i].add(j); near[j].add(i)
    print(f'{len(use)} pieces, {sum(map(len, near.values())) // 2} contacts, {len(err)} errors in the order files')
    st = O['steps']; by = collections.defaultdict(list); [by[q['n']].append(list(q['I'])) for q in M]; steps = [(s['id'], s.get('bench') or '', by[n], s.get('held') or '') for n, s in enumerate(st)]; H = play(steps, near); R = collections.OrderedDict(); sec = lambda n: st[n].get('section', '')
    for n, i, held, j in H:
        if not a.section or sec(n) in a.section: R.setdefault((n, held, j, S.id[i].rsplit('#', 1)[0]), []).append(i)
    num = {q['id']: n for n, q in enumerate(st)}; bad = collections.Counter()
    for (n, held, j, nm), I in R.items():
        u = st[n].get('until'); w = verdict(n, held, j, num.get(u) if u else None, st[n].get('bench') or ''); bad[w] += 1; t = f'joined {j - n} steps later by {st[j]["id"]}' if j is not None else 'NEVER joined'
        if w != 'HELD' or a.all: print(f'{w:6} {sec(n)} {st[n]["id"]} | {nm} x{len(I)} | {held + ", " if held else ""}{t}' + (f', due by {u}' if u else ''))
    here = collections.defaultdict(set); own = {i: q['n'] for q in M for i in q['I'] if not q['bench']}; far = 0
    for n, (sid, b, bodies, held) in enumerate(steps):
        now = {i for g in bodies for i in g}
        if here[b] and now and (not a.section or sec(n) in a.section):
            seen = set()
            for i in now:
                if i in seen: continue
                L, todo = [], [i]; seen.add(i)
                while todo:
                    k = todo.pop(); L.append(k); more = [q for q in near[k] if q in now and q not in seen]; seen.update(more); todo += more
                T = [k for k in L if near[k] & here[b]]
                if not T: continue
                lo, hi = m.lo[L].min(0), m.hi[L].max(0); x = int(np.argmax(hi - lo)); P_ = [(max(m.lo[k][x], m.lo[q][x]), min(m.hi[k][x], m.hi[q][x])) for k in T for q in near[k] & here[b]]; reach = max(min(p[0] for p in P_) - lo[x], hi[x] - max(p[1] for p in P_))
                if reach > a.far and reach > .4 * (hi[x] - lo[x]): far += 1; print(f'FAR   {sec(n)} {sid} | {S.id[L[0]]} and {len(L) - 1} more | {reach:.0f} of {hi[x] - lo[x]:.0f} in along {"xyz"[x]} stick out beyond the last hold')
        here[b] |= now
    print(f'{bad["HANGS"]} kinds HANG, {bad["LATE"]} LATE, {bad["NO END"]} held with NO END named, {bad["HELD"]} HELD to their end, {far} groups reach FAR'); return 1 if bad['HANGS'] + bad['LATE'] + bad['NO END'] else 0
if __name__ == '__main__': sys.exit(main())
