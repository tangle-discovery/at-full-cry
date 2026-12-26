"""What a verdict was given on, by content. One definition for the prover (Python) and the page (page/pack/read.mjs, page/agree.mjs).
    python page/tests/fingerprint.py DENSE_FOLDER"""
import sys, os, json, hashlib, numpy as np
def fingerprint(dense):
    h = hashlib.sha256(); D = os.path.join(dense, 'out'); one = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16] if os.path.exists(p) else ''
    for f in sorted(f for f in os.listdir(D) if f.endswith('.npz') and '.tmp' not in f):
        z = np.load(os.path.join(D, f)); h.update((f[:-4] + '\n').encode())
        for i, m in enumerate(json.loads(str(z['meta']))):
            h.update(f"{m['name']}\n{m.get('node') or ''}\n".encode())
            for k in 'VFTK':
                if f'{k}{i}' in z.files: h.update(np.ascontiguousarray(z[f'{k}{i}']).tobytes())
    return dict(solids=h.hexdigest()[:16], order=one(os.path.join(dense, 'order.json')), joints=one(os.path.join(dense, 'joints.json')))
if __name__ == '__main__': print(json.dumps(fingerprint(sys.argv[1])))
