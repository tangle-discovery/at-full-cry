"""No secret, personal name, account or computer address in the files, their hidden data or the history.
Reads every stored file of every commit once (text, pictures, films, solids alike), every message and every author, and the files as they lie now.
Prints what it finds; ends with 0 only when nothing is found.      python names.py"""
import re, subprocess, sys, os
from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = re.compile(rb'@[A-Za-z0-9-]{2,40}(?:\.[A-Za-z0-9-]{2,40}){0,3}\.(?:com|org|net|edu|io|dev|me|gov|de|uk|invalid)\b')
R = [re.compile(p) for p in (rb'BEGIN [A-Z ]{0,20}PRIVATE KEY', rb'gh[pousr]_[A-Za-z0-9]{30}', rb'github_pat_[A-Za-z0-9]{10}', rb'sk-ant-[A-Za-z0-9_-]{20}', rb'sk-[A-Za-z0-9]{32}', rb'hf_[A-Za-z0-9]{30}', rb'(?<![A-Za-z0-9+/=])AKIA[A-Z2-7]{16}(?![A-Za-z0-9+/])', rb'xox[abp]-[0-9]{6}', rb'AIza[0-9A-Za-z_-]{35}',
     rb'/home/[A-Za-z0-9_.-]{2,30}/', rb'/Users/[A-Za-z0-9_.-]{2,30}/', rb'192\.168\.[0-9]{1,3}\.[0-9]{1,3}')]
OK = (b'noreply@anthropic.com', b'machinist@users.noreply.invalid')
def look(b):
    o = set()
    for m in A.finditer(b):
        n = re.search(rb'[A-Za-z0-9._%+-]{2,40}$', b[max(0, m.start()-40):m.start()])
        if n: o.add(n.group() + m.group())
    for r in R: o |= {m.group() for m in r.finditer(b)}
    return {x for x in o if x not in OK}
def blobs(ids):
    p = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE); o = {}; n = 0
    for i in ids:
        p.stdin.write(i + b'\n'); p.stdin.flush(); k = int(p.stdout.readline().split()[2]); b = p.stdout.read(k); p.stdout.read(1); n += k
        for x in look(b): o.setdefault(x, i)
    p.stdin.close(); return o, n
def git(*a): return subprocess.run(('git',) + a, capture_output=True, check=True).stdout
if __name__ == '__main__':
    ids = git('cat-file', '--batch-all-objects', '--batch-check=%(objecttype) %(objectname) %(objectsize)').split(b'\n')
    ids = sorted((l.split() for l in ids if l.startswith(b'blob')), key=lambda l: -int(l[2])); ids = [l[1] for l in ids]; found = {}; size = 0
    with Pool(4) as P:
        for o, n in P.imap_unordered(blobs, [ids[k::64] for k in range(64)]):
            size += n
            for x, i in o.items(): found.setdefault(x, 'stored file ' + i.decode()[:12])
    for x in look(git('log', '--all', '--format=%an <%ae> %cn <%ce>%n%B')): found.setdefault(x, 'a commit')
    who = set(git('log', '--all', '--format=%an%n%cn').split(b'\n')) - {b'', b'Machinist'}
    for x in who: found.setdefault(x, 'an author')
    now = git('ls-files', '-z').split(b'\0')[:-1]
    for f in now:
        if os.path.isfile(f):
            for x in look(open(f, 'rb').read()): found[x] = f.decode()
    # the work folder every such computer has; it names nobody. Told, not counted.
    w = found.pop(b'/home/agent/', None)
    if w: print('the work folder /home/agent, which names nobody, stands in', w)
    for x, i in sorted(found.items()): print('FOUND', x.decode(errors='replace'), 'in', i)
    print(f"looked at {len(now)} files, {len(ids)} stored files ({size/1e9:.1f} GB) and {len(git('rev-list','--all').split())} commits: {len(found)} found"); sys.exit(bool(found))
