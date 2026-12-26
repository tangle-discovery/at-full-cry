"""Keep the notes on the pieces after a builder has renamed or added some.
python dense/notes/attach.py rods trucks          says what it would do
python dense/notes/attach.py rods trucks --write  does it
Names that no longer exist leave their note. A new name goes to the note whose pieces it is most like (shared words, rare words
count more, the first word counts double); anything doubtful is only listed. A note left without a piece is listed and kept out. The words of a note are not touched."""
import sys,json,re,math,collections,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from check import names
H=pathlib.Path(__file__).parent; STOP={'of','the','for','and','a','in','on','to','at','with','under','over','inner','outer','front','back','left','right','upper','lower','nut','bolt','screw','pin','washer','cotter','rivet','stud','lock'}
tok=lambda n:[t for t in re.split(r'[^a-z0-9]+',n.lower()) if t]
def one(s,write):
    f=H/f'{s}.json'; d=json.load(open(f,encoding='utf-8')); have=list(names(s)); hs=set(have); df=collections.Counter(t for n in have for t in set(tok(n))); N=len(have)
    idf=lambda t:math.log(1+N/df[t])*(.35 if t in STOP else 1) if t in df else math.log(1+N)
    old={id(e):list(e['names']) for e in d}; used=set(); ch=0
    for e in d:
        gone=[n for n in e['names'] if n not in hs]; ch+=len(gone)
        if gone: print(f'{s}: [{e["title"]}] gone: '+', '.join(gone))
        e['names']=[n for n in e['names'] if n in hs]; used|=set(e['names'])
    for n in have:
        if n in used: continue
        a=tok(n); best=[]
        for e in d:
            v=0
            for m in old[id(e)]:
                b=tok(m); c=sum(idf(t) for t in set(a)&set(b))+(idf(a[0]) if b and a[0]==b[0] else 0); q=c/(sum(idf(t) for t in set(a)|set(b))+idf(a[0])); v=max(v,q)
            best.append((v,e))
        best.sort(key=lambda x:-x[0]); v,e=best[0]
        if v>=.34 and v>best[1][0]*1.02: e['names'].append(n); ch+=1; print(f'{s}: {n} -> [{e["title"]}] {v:.2f}')
        else: print(f'{s}: ?? {n}   nearest: [{e["title"]}] {v:.2f}')
    for e in d:
        if not e['names']: print(f'{s}: [{e["title"]}] has no piece any more, kept out')
    if write and ch: json.dump([e for e in d if e['names']],open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[0]!='-']
    for s in a: one(s,'--write' in sys.argv)
