"""What the cited page really says.  Marks in dense/notes/said/<section>.json, one file a section, kept apart from the notes.
A sentence of a note counts as sourced only if somebody opened the page and set a mark here. No mark: "our reasoning, not tested" (a size: "called published, not read again yet").
Each mark carries a fingerprint of the words that were read: if the sentence changes afterwards, the mark is void until it is read again.

    python dense/notes/said.py set SECTION "TITLE" FIELD yes "p. 90, leaf n97: what the page says, in few words"      the page carries all of this field
    python dense/notes/said.py set SECTION "TITLE" FIELD no  "p. 90: says only ..."                                    read, and the page does not say it (or not all): mend, mark or cut the sentence, then read again
    python dense/notes/said.py set SECTION "TITLE" FIELD ours "why the sentence itself says it is ours"                it says assumed, our sum or our reasoning in its own words
    python dense/notes/said.py [SECTION ...]      the count; with -l what is still unread; ends with 1 while a mark is void or a "no" stands
FIELD: surprise does why made fails learned size_from"""
import json, os, sys, glob, hashlib, collections
H = os.path.dirname(os.path.abspath(__file__)); FIELDS = ('surprise', 'does', 'why', 'made', 'fails', 'learned', 'size_from'); WORD = ('yes', 'no', 'ours')
def print_of(t): return hashlib.sha256(t.encode()).hexdigest()[:12]
def notes(sub): return json.load(open(f'{H}/{sub}.json', encoding='utf-8'))
def marks(sub): f = f'{H}/said/{sub}.json'; return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
def state(e, m, x):
    "of one field of note e with the marks m of its section: yes, no, ours, void (the words changed since), unread"
    q = m.get(e['title'], {}).get(x)
    return 'unread' if not q else 'void' if q['of'] != print_of(e[x]) else q['is']
def put(sub, title, x, word, at):
    if x not in FIELDS or word not in WORD: sys.exit(__doc__)
    if len(at.split()) < 2: sys.exit('say where on the page it stands, or why it is ours')
    e = [n for n in notes(sub) if n['title'] == title]
    if len(e) != 1: sys.exit(f'{len(e)} notes with this title in {sub}')
    if not e[0].get(x): sys.exit(f'this note has no {x}')
    if word == 'yes' and not e[0].get('src'): sys.exit('no source is named in this note: name it first')
    m = marks(sub); m.setdefault(title, {})[x] = {'is': word, 'at': at, 'of': print_of(e[0][x])}; os.makedirs(H + '/said', exist_ok=True); f = f'{H}/said/{sub}.json'
    with open(f + '.new', 'w', encoding='utf-8') as h: json.dump(m, h, indent=1, ensure_ascii=False, sort_keys=True); h.write('\n')
    os.replace(f + '.new', f); print(sub, '|', title, '|', x, word)
def count(subs, show):
    T = collections.Counter(); bad = 0
    for s in subs:
        m = marks(s); C = collections.Counter(); N = notes(s); names = {e['title'] for e in N}
        for t in m:
            if t not in names: print(f'  {s}: a mark for a note that is not there: {t}'); bad += 1
        for e in N:
            for x in FIELDS:
                if not e.get(x): continue
                q = state(e, m, x); C[q] += 1; bad += q in ('void', 'no')
                if q in ('void', 'no') or show and q == 'unread' and e.get('basis') == 'published': print(f'  {q:6s} {s} | {e["title"]} | {x}')
        T += C; print(f'{s:14s}', ', '.join(f'{k} {C[k]}' for k in ('yes', 'ours', 'no', 'void', 'unread')))
    print('all fields    ', ', '.join(f'{k} {T[k]}' for k in ('yes', 'ours', 'no', 'void', 'unread'))); return bad
if __name__ == '__main__':
    a = [v for v in sys.argv[1:] if v != '-l']
    if a[:1] == ['set']:
        if len(a) != 6: sys.exit(__doc__)
        put(*a[1:]); sys.exit(0)
    if any(v.startswith('-') for v in a): sys.exit(__doc__)
    sys.exit(bool(count(a or sorted(os.path.basename(f)[:-5] for f in glob.glob(H + '/*.json') if not f.endswith('inspection.json')), '-l' in sys.argv)))
