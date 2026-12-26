#!/usr/bin/env python
"""One finished set of part files, small enough to keep in the repository:   python packset.py [from=out] [to=out]
The same files as kit.py writes, compressed, corners rounded to 1/1024 in.  kit.load_all() reads them like any others."""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); a, b = [os.path.join(HERE, x) for x in (sys.argv[1:] + ['out', 'out'][len(sys.argv) - 1:])[:2]]; os.makedirs(b, exist_ok=True); tot = [0, 0, 0]
for f in sorted(os.listdir(a)):
    if not f.endswith('.npz') or '.tmp' in f: continue
    z = np.load(os.path.join(a, f)); d = {k: np.round(z[k] * 1024) / np.float32(1024) if k[0] == 'V' else z[k] for k in z.files}; n = sum(m['n'] for m in json.loads(str(z['meta']))); g = os.path.join(b, f); s0 = os.path.getsize(os.path.join(a, f)); t = os.stat(os.path.join(a, f)); np.savez_compressed(g + '.tmp.npz', **d); os.replace(g + '.tmp.npz', g); os.utime(g, (t.st_atime, t.st_mtime)); s1 = os.path.getsize(g); tot = [tot[0] + n, tot[1] + s0, tot[2] + s1]; print(f'{f:20s}{n:7,d} pieces  {s0 / 1e6:6.1f} -> {s1 / 1e6:5.1f} MB')
print(f'{tot[0]:,} pieces, {tot[1] / 1e6:.1f} -> {tot[2] / 1e6:.1f} MB')
