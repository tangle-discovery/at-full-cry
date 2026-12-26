"""One command from the solids to the pictures.   python renders/make.py [SHOT ...] [--w 3840] [--spp 512]        (no shot named: all of ALL)
Sends the shots to the cards (one job for each scene, one after the other; --together sends all at once), waits, checks that every picture shows the set that stands in dense/out now, finishes it and lays it in renders/ as NAME.png, NAME-1600.jpg and NAME.json.
The fingerprint of the set is worked out here, on the files in this folder, and compared with the one the picture was made from. A picture of another set is refused.   --solids FOLDER: the fitted solids, if not dense/out.   --commit HASH: for the finals, sends the scripts of that commit, not those that lie here, and --check asks for it too.   --check: only that comparison, for the pictures that lie here."""
import hashlib, json, os, re, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); DONE = os.path.expanduser('~/lane/farm/done')
JOBS = dict(hero=['quarter'], line=['side1914', 'front'], gear=['gear', 'linkage'], cab=['cab'], cut=['cutaway', 'cylinder']); ALL = [s for v in JOBS.values() for s in v]
SAME = dict(hero='quarter')          # hero.png is the quarter view under the name page/poster.py reads (it cuts the wide and the tall first picture from it)


def digest(folder):
    "engine.digest without Blender"
    code = open(HERE + '/engine.py').read(); part = code[code.index('def digest(P):'):code.index('def commit():')]; scope = {}; exec('import hashlib, numpy as np\n' + part, scope); sys.path.insert(0, TOP + '/dense'); import kit; return scope['digest'](kit.load_all(folder=folder))


def lay(src, n, d, names):
    """finishes one picture and lays it here under each of its names; the PNG and the JPEG carry the commit as a comment. For page/pack/pictured.mjs the PNG has a field 'commit' with the full hash alone, the JPEG a NAME-1600.json with the hash and the sha256 of the file.
    A picture sent with uncommitted changes or with a trial's solids gets no such field: the page then says that it does not know"""
    from PIL import Image, PngImagePlugin
    subprocess.run([sys.executable, HERE + '/finish.py', src, f'{HERE}/{n}.png', f'{HERE}/{n}-1600.jpg', '1600'], check=True); say = f"K4s No. 1737, rendered, not a photograph. Commit {d.get('commit')}. Set {(d.get('cut_from') or d['machine'])['sha256']}"
    i = Image.open(f'{HERE}/{n}.png'); i.load(); q = PngImagePlugin.PngInfo(); q.add_text('Comment', say); clean = re.fullmatch('[0-9a-f]{40}', d.get('commit') or ''); clean and q.add_text('commit', d['commit']); i.save(f'{HERE}/{n}.png', pnginfo=q); j = Image.open(f'{HERE}/{n}-1600.jpg'); j.load(); j.save(f'{HERE}/{n}-1600.jpg', quality=90, comment=say.encode()); json.dump(d, open(f'{HERE}/{n}.json', 'w'), indent=1)
    json.dump(dict(**(dict(commit=d['commit']) if clean else {}), sha256=hashlib.sha256(open(f'{HERE}/{n}-1600.jpg', 'rb').read()).hexdigest()), open(f'{HERE}/{n}-1600.json', 'w'))
    for m in names:
        for e in ('.png', '-1600.jpg', '-1600.json', '.json'): shutil.copy(f'{HERE}/{n}{e}', f'{HERE}/{m}{e}')


def main():
    a = sys.argv[1:]; opt = {'--w': '3840', '--spp': '512'}; names = []
    while a:
        k = a.pop(0)
        if k in ('--check', '--together'): opt[k] = 1
        elif k.startswith('--'): opt[k] = a.pop(0)
        else: names.append(k)
    if '--commit' in opt: os.environ['FINAL'] = opt['--commit']
    check = names or ALL + list(SAME); names = [SAME.get(n, n) for n in names]
    solids = os.path.abspath(os.path.expanduser(opt['--solids'])) if '--solids' in opt else TOP + '/dense/out'
    if '--solids' in opt: os.environ['OUT'] = solids
    now = digest(solids); print('the solids:', now); bad = 0
    if '--check' in opt:
        for n in check:
            j = f'{HERE}/{n}.json'
            if not os.path.exists(j): print('missing  ', n); bad += 1; continue
            d = json.load(open(j)); src = d.get('cut_from') or d['machine']; ok = src['sha256'] == now['sha256'] and ('--commit' not in opt or d.get('commit') == opt['--commit']); bad += not ok; print('this set ' if ok else 'OTHER SET', n, src['pieces'], src['sha256'][:16], 'commit', d.get('commit'))
        return bad
    tag = time.strftime('m%d%H%M'); jobs = []; sends = []
    for job, shots in JOBS.items():
        want = [s for s in shots if s in (names or ALL)]
        if not want: continue
        env = dict(os.environ); jobs.append((f'{tag}{job}', want)); send = lambda env=env, job=job, want=want: subprocess.run([HERE + '/send.sh', f'{tag}{job}', '3', ','.join(want), '--w', opt['--w'], '--spp', opt['--spp']], env=env, check=True); sends.append(send)
        if '--together' in opt: send()
    for (job, want), send in zip(jobs, sends):
        if '--together' not in opt: send()
        subprocess.run([os.path.expanduser('~/shop/bin/farm'), 'wait', 'pictures-' + job], stdout=subprocess.DEVNULL); src = f'{DONE}/pictures-{job}/pictures-{job}/renders/out/{job}'
        for n in want:
            if not os.path.exists(f'{src}/{n}.json'): print('NOT MADE', n, 'see: farm log pictures-' + job); bad += 1; continue
            d = json.load(open(f'{src}/{n}.json')); machine = d.get('cut_from') or d['machine']
            if machine['sha256'] != now['sha256']: print('REFUSED ', n, 'shows', machine['sha256'][:16]); bad += 1; continue
            lay(f'{src}/{n}.png', n, d, [k for k, v in SAME.items() if v == n]); print('made', n, d['width'], 'x', d['height'], machine['pieces'], machine['sha256'][:16])
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)
