#!/usr/bin/env python3
"""Proves parts.csv and build.json hold together.   python3 build_check.py [--write] [--quotes]    (standard library only)
  parts.csv    ids unique, no blank cell, every solid of cad/volumes.json named exactly once, mass = volume x density
  fit_check    a row that says NOTHING holds the part agrees with fit_check.json, and the reverse
  build.json   every part made once and then used, nothing used before it is made, no id unknown on either side, no loop,
               total time from the graph, every source used and every one named defined; the same for live_steam and its files
  --write      refresh volumes, masses and the computed times first
  --quotes     look every quotation up in the archive's own page text, on the leaf its link names (needs archive.org)"""
import csv, json, os, re, sys, collections
H = os.path.dirname(os.path.abspath(__file__)); at = lambda *p: os.path.join(H, *p); write = '--write' in sys.argv; bad = []
def fail(*m): bad.append(' '.join(map(str, m)))
SKIP = {'cylinder_R_section', 'fine_tube_ends'}                      # drawings of parts that are already there
SHIFT = 10                                                         # working hours in a day, assumed

# ---- parts
rows = list(csv.DictReader(open(at('parts.csv'), encoding='utf-8', newline=''))); parts = {r['id']: r for r in rows}; cols = list(rows[0])
if len(parts) != len(rows): fail('repeated id:', [k for k, c in collections.Counter(r['id'] for r in rows).items() if c > 1])
def names(spec):
    """'mainrod_{R,L}/fit#0-1,4'  ->  every solid it stands for"""
    for one in spec.split():
        m = re.fullmatch(r'([^{/]*)(?:\{([^}]*)\})?([^/]*)/([^#]+)#([\d,-]+)', one)
        for side in (m[2] or '').split(','):
            for q in m[5].split(','):
                a, _, b = q.partition('-')
                for i in range(int(a), int(b or a) + 1): yield f'{m[1]}{side}{m[3]}/{m[4]}#{i}'
cad = {}; twice = set()
for n, d in json.load(open(at('cad', 'volumes.json'))).items():
    if n in SKIP: continue
    c = collections.Counter()
    for s, v in d['mass']: k = f'{n}/{s}#{c[s]}'; c[s] += 1; cad[k] = v * (2 if d['both'] else 1); twice |= {k} if d['both'] else set()
claimed = collections.Counter(); total = 0; env = 0
for r in rows:
    if None in r or any(not (v or '').strip() for v in r.values()): fail('blank cell:', r['id'], [k for k, v in r.items() if not (v or '').strip()])
    if r['solids'] == 'none': continue
    L = list(names(r['solids'])); claimed.update(L); gone = [k for k in L if k not in cad]
    if gone: fail(r['id'], 'names solids that cad/volumes.json does not have:', *gone[:4]); continue
    v = sum(cad[k] for k in L); new = {'volume_in3': f'{v:.1f}'}
    try: m = v * float(r['density_lb_in3']); new.update(mass_each_lb=f"{m / int(r['count']):.2f}", mass_total_lb=f'{m:.1f}'); total += m
    except ValueError: env += 1
    if write: r.update(new)
    for k, x in new.items():
        if abs(float(r[k]) - float(x)) > max(.02, .002 * float(x)): fail(r['id'], k, r[k], 'but the CAD gives', x)
for k, c in claimed.items():
    if c > 1: fail('solid claimed by', c, 'rows:', k)
miss = [k for k in cad if k not in claimed]
if miss: fail(len(miss), 'CAD solids have no row:', *miss[:12])
if write:
    with open(at('parts.csv'), 'w', encoding='utf-8', newline='') as f: w = csv.DictWriter(f, cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)

# ---- what the table says is loose against what fit_check.py measured
if os.path.exists(at('fit_check.json')):
    loose = [{re.sub(r"['@].*", '', k) for k in g['solids']} for f in [json.load(open(at('fit_check.json')))] for g in f['loose'] + f['held_only_by_moving_parts']]; owner = {k: r for r in rows if r['solids'] != 'none' for k in names(r['solids'])}
    says = lambda r: 'NOTHING' in r['located_by'] + r['held_by']
    for r in rows:
        if says(r) and r['solids'] != 'none' and not any(k in g for g in loose for k in names(r['solids'])): fail(r['id'], 'is said to be loose, but fit_check.json finds it touching the engine')
    for g in loose:
        if not any('CAD' in owner[k]['located_by'] + owner[k]['held_by'] + owner[k]['what_is_assumed'] for k in g if k in owner): fail('fit_check.json finds this loose and no row says so:', *sorted(g)[:5])

# ---- build order
B = json.load(open(at('build.json'), encoding='utf-8')); src = B['sources']; cited = set()
def order(steps, name):
    ids = [s['id'] for s in steps]; by = {s['id']: s for s in steps}
    if len(by) != len(ids): fail(name, 'repeated step')
    for s in steps:
        for a in s['after']:
            if a not in by: fail(name, s['id'], 'waits for unknown step', a)
        cited.update(s['who']); [fail(name, s['id'], 'cites unknown source', w) for w in s['who'] if w not in src]
        [fail(name, s['id'], 'is blank at', k) for k, v in s.items() if v in ('', None)]
    left = {i: {a for a in by[i]['after'] if a in by} for i in by}; out = []
    while left:
        go = [i for i in ids if i in left and not left[i]]
        if not go: fail(name, 'loop among', sorted(left)); return by, out, {}
        for i in go: del left[i]; out.append(i)
        for w in left.values(): w.difference_update(go)
    before = {}
    for i in out: before[i] = set(by[i]['after']).union(*(before[a] for a in by[i]['after']))
    return by, out, before
by, seq, before = order(B['build'], 'build'); made = {}; used = collections.defaultdict(list); begun = {}
for s in B['build']:
    for k in ('starts', 'makes', 'uses'):
        for p in s[k]:
            if p not in parts: fail('step', s['id'], k, 'a part that is not in parts.csv:', p)
    for p in s['makes']:
        if p in made: fail(p, 'is made twice:', made[p], s['id'])
        made[p] = s['id']
    for p in s['starts']: begun[p] = s['id']
    for p in s['uses']: used[p].append(s['id'])
if before:
    for p in parts:
        if p not in made: fail('no step makes', p); continue
        if p not in used: fail('no step uses', p)
        for u in used[p]:
            if u != made[p] and made[p] not in before[u]: fail(p, 'is used in', u, 'before', made[p], 'has made it')
        if p in begun and begun[p] != made[p] and begun[p] not in before[made[p]]: fail(p, 'is finished in', made[p], 'before', begun[p], 'has begun it')
def path(by, seq, stop=None):
    """longest chain of work and waiting, hours; nobody is short of men, tools or floor"""
    end, prev = {}, {}
    for i in seq:
        a = max(by[i]['after'], key=lambda x: end[x], default=None); prev[i] = a; end[i] = (end[a] if a else 0) + by[i]['hours'] + by[i]['wait_hours']
    i = max(end, key=end.get); t = end[i]; chain = []
    while i: chain.append(i); i = prev[i]
    return t, chain[::-1], end
def days(by, seq):
    """the same with work only in the shift; furnaces, water and varnish run through the night"""
    end = {}
    for i in seq:
        t = max((end[a] for a in by[i]['after']), default=0); left = by[i]['hours']
        while left > 1e-9:
            h = t % 24
            if h >= SHIFT: t += 24 - h; continue
            d = min(left, SHIFT - h); t += d; left -= d
        end[i] = t + by[i]['wait_hours']
    return max(end.values()) / 24
if before:
    t, chain, _ = path(by, seq); work = sum(s['hours'] for s in B['build'])
    floor = [i for i in seq if by[i]['shop'] in ('frame gang', 'boiler mounting gang', 'erecting gang', 'valve setters', 'pipe gang', 'jacket gang')]
    sub = {i: dict(by[i], after=[a for a in by[i]['after'] if a in floor]) for i in floor}; tf, cf, _ = path(sub, floor)
    got = {'elapsed_hours': t, 'elapsed_days_at_%d_h' % SHIFT: round(days(by, seq), 1), 'sum_of_step_hours': work, 'critical_path': chain, 'erecting_floor_hours': tf, 'erecting_floor_path': cf,
           'frame_gang_hours': sum(s['hours'] for s in B['build'] if s['shop'] == 'frame gang')}
    if write: B['computed'] = {'_': 'written by build_check.py --write; hours, no shortage of men or tools', **got}
    for k, v in got.items():
        if B.get('computed', {}).get(k) != v: fail('build.json computed.' + k, 'is stale; run --write')

# ---- live steam
L = B['live_steam']; lby, lseq, lbefore = order(L['steps'], 'live_steam'); have = {}
for s in L['steps']:
    for f in s['files']:
        if not os.path.exists(at(f)): fail('live_steam', s['id'], 'file is not there:', f)
    for p in s['parts']:
        if p not in parts: fail('live_steam', s['id'], 'unknown part', p)
listed = {u for r in rows for u in re.findall(r'https://\S+', r['source'])}; known = {s['url'] for s in src.values()}
for u in listed - known: fail('parts.csv links a page that build.json sources does not list:', u)
for w in src:
    if w not in cited and src[w]['url'] not in listed: fail('source never cited:', w)
if write: json.dump(B, open(at('build.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

if '--quotes' in sys.argv:
    import gzip, html, tempfile, time, urllib.request
    tmp = os.path.join(tempfile.gettempdir(), 'leaftext'); os.makedirs(tmp, exist_ok=True); C = {}; flat = lambda t: ''.join(c.lower() for c in t if c.isalnum())
    def get(i, *tails):
        for q in tails:
            p = os.path.join(tmp, i + q.replace('/', '_'))
            for k in range(4):
                if os.path.exists(p): return open(p, 'rb').read()
                try: b = urllib.request.urlopen(f'https://archive.org/download/{i}/{q.lstrip("/") if q[0] == "/" else i + q}', timeout=90).read(); open(p, 'wb').write(b)
                except urllib.error.HTTPError: break
                except OSError: time.sleep(4)
        raise SystemExit('cannot fetch ' + i)
    def leaves(i):                                     # text of each leaf a reader can turn to; links count only those
        if 'goog' in i:
            x = get(i, '_djvu.xml').decode('utf-8', 'replace'); T = [html.unescape(' '.join(re.findall(r'<WORD[^>]*>([^<]*)</WORD>', o))) for o in re.findall(r'<OBJECT.*?</OBJECT>', x, re.S)]
        else: t = gzip.decompress(get(i, '_hocr_searchtext.txt.gz')).decode(); T = [t[a[0]:a[1]] for a in json.loads(gzip.decompress(get(i, '_hocr_pageindex.json.gz')))]
        x = get(i, '_scandata.xml', '/scandata.zip/scandata.xml').decode('utf-8', 'replace'); hid = {int(m[1]) for m in re.finditer(r'<page leafNum="(\d+)".*?</page>', x, re.S) if re.search(r'addToAccessFormats>\s*false', m[0])}
        return [flat(t) for k, t in enumerate(T) if k not in hid]
    ok = eye = 0
    for k, s in src.items():
        if not s['quote']: eye += 1; continue
        i, n = re.match(r'https://archive.org/details/([^/]+)/page/n(\d+)', s['url']).groups(); C[i] = C.get(i) or leaves(i)
        if flat(s['quote']) in C[i][int(n)]: ok += 1
        else: fail('quotation not on its page:', k, 'n' + n, '| found on', [a for a, q in enumerate(C[i]) if flat(s['quote']) in q][:5])
    print(f'{ok} quotations on the page their link names; {eye} pages read by eye, not checked here')

nc = sum(r['solids'] != 'none' for r in rows)
print(f"{len(rows)} rows: {nc} for {len(cad)} CAD solids, {len(rows) - nc} for parts the engine needs and the CAD lacks; {total:,.0f} lb by volume, {env} rows drawn as envelopes and not weighed")
if before: print(f"{len(seq)} steps, no loop; {t:g} h end to end, {got['elapsed_days_at_%d_h' % SHIFT]} days at {SHIFT} h a day; erecting floor {tf:g} h\n  longest chain: " + ' > '.join(chain))
print(f"live steam: {len(lseq)} steps, no loop, {sum(s['hours'] for s in L['steps']):g} h of work" if lbefore else 'live steam: not ordered')
for m in bad: print('FAULT', m)
print('all checks pass' if not bad else f'{len(bad)} faults'); sys.exit(bool(bad))
