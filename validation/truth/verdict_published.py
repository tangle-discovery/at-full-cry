"""My reading of the 40 sampled 'published' notes, each source page opened. python3 validation/truth/verdict_published.py  -> published_86d3030.csv and the rates.
overall: says = the cited page carries what the note claims in size, does, why, made, learned (or the note itself marks the field assumed); part = a claim there is not on the cited page and not marked; no = page says nothing of it; shut = cannot be opened.
fails: S = the 'fails' field is on the cited page, N = it is not and the note does not say so."""
import json, csv, math, subprocess, collections
R = {1:('part','size','N','Size "published in fig. 369": link opens p. 305, figs 376-382. Fig. 369 is on p. 302, leaf n309, and shows the hole only as a circle; no flange, cover or chain'),
2:('says','','N','Allowance .002-.004, screw and air motor, second measurement: pp. 36-37. Ports 2 1/8 and 2 1/16: Engineering p. 99'),
3:('part','does','N','Rule (one chain at each front corner) is there; that they stop the truck slewing, and must hang slack, is not'),
4:('says','','N','7.7 minutes and 1/32 in: p. 348. 75-100 tons is printed for an 8 in pin'),
5:('part','does, size','N','p. 90 says a marker lamp tells the CLASS of the train; no bracket and no form on that page. Lamps are in figs 1708-1718'),
6:('says','','N','2 lb and 3 lb steps and caps for the water test: p. 108. It is the Master Mechanics\' standard of 1912, not a "builders\' rule"'),
7:('part','does','N','Plate gives shape only. "Jerks at it twice in each turn" stands nowhere there'),
8:('says','','S',''),
9:('part','made','N','Ball, cup, 6 in radius, flat slide are printed; bronze is not (p. 701, plate XLIV)'),
10:('says','','N',''), 11:('says','','N',''), 12:('says','','N',''),
13:('says','','S','Engine No. 1056 was a ten-wheeler and its failure was put down to bad machining, p. 650; the note does not say that'),
14:('says','','N',''),
15:('part','does','N','Four tubes: true (Engineering, 18 Aug. 1916, p. 147) but not on any page cited'),
16:('part','does','N','Fall and "oil floats up" are there; five pipes and where they go are not'),
17:('part','does, size','N','Hammer test is there; nothing printed about the size, which the note itself calls computed'),
18:('part','size','S','FALSE: "outside sizes; the print does not say so". July 1914 p. 343 says 78 1/2 in is the INSIDE diameter; Engineering p. 147 says 6 ft 6 1/2 in OUTSIDE and p. 99 gives 6 ft 4 5/8 in least inside, which is 78 1/2 less two plates of 15/16. The prints speak, and disagree; the outside reading is the right one'),
19:('says','','N',''),
20:('part','learned','N','71 of 350 and the lost pin are there, but the writer was assistant superintendent of shops of the C.B.&Q., not "one inspector", and the list was one western railroad\'s, not his'),
21:('says','','N',''), 22:('says','','S',''), 23:('says','','S',''),
24:('part','why','N','Size printed. The reason is our own logic, not marked'),
25:('says','','N','24 bolts, six countersunk: plate XXII, fig. 97'),
26:('says','','S',''),
27:('part','why','N','A reason ("tube because it has to push") for a tube the note itself says is assumed. Fig. 2 shows a line, not a section'),
28:('says','','N','The Dictionary p. 123 says perforated brass; note assumes copper and marks it'),
29:('part','does','N','Fig. 1 is a piping diagram; what the two heads weigh is not at the place cited'),
30:('says','','S',''), 31:('says','','N',''), 32:('says','','S',''),
33:('part','does, why, learned','N','Studs are printed. Two nuts are assumed, then given a reason; ringing and thudding has no source'),
34:('part','size','N','"Printed for this road": figs 143-146 are marked "For L1S Class"; the April 1915 table shows the two patterns differ'),
35:('says','','N',''), 36:('says','','N',''), 37:('says','','N',''), 38:('says','','N',''), 39:('says','','N',''), 40:('says','','S','')}
def wilson(k, n, z=1.96): p=k/n; c=p+z*z/2/n; h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n); d=1+z*z/n; return f'{k}/{n} = {100*p:.0f} % (95 %: {100*(c-h)/d:.0f} to {100*(c+h)/d:.0f})'
if __name__ == '__main__':
    d = json.load(open('validation/truth/sample_published_86d3030.json')); sec = collections.defaultdict(list); F = collections.Counter()
    with open('validation/truth/published_86d3030.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow('nr file line title verdict field_failed fails_field remark'.split())
        for i, s in enumerate(d['notes'], 1):
            v, fl, x, r = R[i]; txt = subprocess.check_output(['git', 'show', f"{d['commit']}:{s['file']}"], text=True).split('\n')
            line = next((n for n, l in enumerate(txt, 1) if json.dumps(s['title'], ensure_ascii=False) in l and '"title"' in l), '')
            w.writerow([i, s['file'], line, s['title'], v, fl, x, r]); sec[s['file'].split('/')[-1][:-5]].append(v)
            for a in filter(None, fl.split(', ')): F[a] += 1
            if v != 'says': print(f"{s['file']}:{line} {s['title']} [{fl}] {r}")
    for k in ('says', 'part', 'no', 'shut'): print(k, wilson(sum(v[0] == k for v in R.values()), 40))
    print('without 3, 17, 24 (plain sense, only unmarked):', wilson(12, 40)); print("'fails' not on the page and not marked:", wilson(sum(v[2] == 'N' for v in R.values()), 40)); print('fields', dict(F)); print({k: f"{sum(a!='says' for a in v)}/{len(v)}" for k, v in sec.items()})
