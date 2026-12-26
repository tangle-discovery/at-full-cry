"""Look up every quotation in knowledge.json and frontier.jsonl in the archive's own page text, on the leaf that its link names.
python3 sources/check_quotes.py   (standard library only; downloads page text from archive.org into a temporary folder)
Rows from railarchive.net are page pictures without text, so they are listed as read by eye."""
import html,json,re,gzip,os,time,tempfile,urllib.parse,urllib.request
here=os.path.dirname(os.path.abspath(__file__)); K=json.load(open(os.path.join(here,'..','knowledge.json')))
for l in open(os.path.join(here,'..','frontier.jsonl')):
    r=json.loads(l); K+=[dict(id=r['id'],url=s['url'],quote=s['words']) for s in [r['source']]+r.get('also',[])]
tmp=os.path.join(tempfile.gettempdir(),'leaftext'); os.makedirs(tmp,exist_ok=True); C={}
def fetch(name,u):
    p=os.path.join(tmp,name)
    if not os.path.exists(p):
        for k in range(4):
            try: b=urllib.request.urlopen(u,timeout=90).read(); break
            except OSError as e:
                if k==3 or getattr(e,'code',0) in (400,403,404): raise
                time.sleep(5)
        open(p,'wb').write(b)
    return open(p,'rb').read()
def get(i):   # the text of each leaf, and the name the files go by inside the item
    if i not in C:
        q=urllib.parse.quote; f=[x['name'] for x in json.loads(fetch(i+'_meta.json','https://archive.org/metadata/'+i))['files']]; stem=next(x for x in f if x.endswith('_scandata.xml') or x.endswith('_hocr_searchtext.txt.gz')); stem=re.sub('_scandata.xml$|_hocr_searchtext.txt.gz$','',stem); at=f'https://archive.org/download/{i}/{q(stem)}'
        if stem+'_hocr_searchtext.txt.gz' in f:
            t=gzip.decompress(fetch(i+'_hocr_searchtext.txt.gz',at+'_hocr_searchtext.txt.gz')).decode(); L=[t[a[0]:a[1]] for a in json.loads(gzip.decompress(fetch(i+'_hocr_pageindex.json.gz',at+'_hocr_pageindex.json.gz')))]
        else:   # older scans keep their text word by word
            OLD.add(i)
            P={int(re.search(r'usemap="[^"]*?_(\d+)\.djvu"',o)[1]):' '.join(html.unescape(w) for w in re.findall(r'<WORD[^>]*>([^<]*)</WORD>',o)) for o in re.split('<OBJECT ',fetch(i+'_djvu.xml',at+'_djvu.xml').decode('utf-8','replace'))[1:]}; L=[P.get(k,'') for k in range(max(P)+1)]
        if stem+'_scandata.xml' in f: fetch(i+'_scandata.xml',at+'_scandata.xml')
        C[i]=L
    return C[i]
def text_leaf(i,shown):   # links count only the leaves the archive shows; the page text counts all of them, from the first scanned leaf, which is 0 in some books and 1 in others
    p=os.path.join(tmp,i+'_scandata.xml')
    if not os.path.exists(p): return shown+NOSCAN.get(i,0)
    q=[(int(m[1]),bool(re.search(r'addToAccessFormats>\s*false',m[0]))) for m in re.finditer(r'<page leafNum="(\d+)".*?</page>',open(p,encoding='utf-8').read(),re.S)]
    v=[(k,leaf) for k,(leaf,hid) in enumerate(q) if not hid]; k,leaf=v[shown]; return leaf if i in OLD else k
OLD=set()   # books whose text file carries its own leaf numbers
NOSCAN={}   # books without a leaf list: how far the text runs ahead of the reader
n=lambda t:''.join(c.lower() for c in t if c.isalnum())
ok=bad=eye=0
for e in K:
    m=re.match(r'https://archive.org/details/([^/]+)/page/n(\d+)',e['url'])
    if not m: eye+=1; continue
    L=get(m[1])
    if n(e['quote']) in n(L[text_leaf(m[1],int(m[2]))]): ok+=1
    else: bad+=1; print('NOT FOUND',e['id'],e['url'],'| elsewhere in the book:',any(n(e['quote']) in n(x) for x in L))
print(f'{ok} found on the linked page, {bad} not found, {eye} read by eye from page pictures')
