"""A blind set for somebody who has built nothing: photographs and our pictures under neutral numbers, the key in another place.
   python renders/judge.py PHOTOS OURS OUT KEY          PHOTOS: folder of the photographs named in judge.json (001, 018 ...); OURS: folder of finished pictures NAME.png; OUT: folder for 01.jpg ...; KEY: file, outside OUT
All get the same width, the same span of tones and middle grey, the same grain and jpeg, no numbers and no hidden data. c: in colour, otherwise black and white. The order is chance."""
import cv2, json, os, re, sys, numpy as np


def one(f, v, W, seed):
    a = cv2.imread(f, cv2.IMREAD_COLOR); assert a is not None, f; h, w = a.shape[:2]; x0, x1, y0, y1 = v.get('crop', (0, 1, 0, 1)); a = a[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; assert a.shape[1] >= W * .92, (f, a.shape); a = cv2.resize(a, (W, round(a.shape[0] * W / a.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32); H = a.shape[0]
    for u0, u1, v0, v1 in v.get('hide', ()):                  # given on the whole picture
        q = np.array([(u0 - x0) / (x1 - x0) * W, (u1 - x0) / (x1 - x0) * W, (v0 - y0) / (y1 - y0) * H, (v1 - y0) / (y1 - y0) * H]).clip(0).astype(int); m = np.zeros((H, W), np.float32); m[q[2]:q[3], q[0]:q[1]] = 1; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; a = a * (1 - m) + cv2.GaussianBlur(a, (0, 0), 14) * m
    y = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); lo, hi = np.percentile(y, (.5, 99.5)); k = lambda q: np.clip((q - lo) / (hi - lo), 0, 1); q = k(a if v.get('c') else y); g = np.clip(np.log(.40) / np.log(np.clip(np.median(k(y)), .02, .98)), .75, 1.35); q = q ** g
    r = cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, y.shape).astype(np.float32), (0, 0), .7); r *= .013 / r.std(); return (6 + 243 * np.clip(q + (r[..., None] if q.ndim == 3 else r), 0, 1)).round().astype(np.uint8)


def main(photos, ours, out, key):
    S = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/judge.json')); L = [('photograph', f'{photos}/{k[:3]}', v) for k, v in S['photo'].items()] + [('ours', f'{ours}/{re.sub(":.*", "", k)}.png', v) for k, v in S['ours'].items()]; assert not os.path.abspath(key).startswith(os.path.abspath(out) + '/'), 'the key must not lie with the pictures'
    n = int.from_bytes(os.urandom(4), 'little'); os.makedirs(out, exist_ok=True); [os.remove(f'{out}/{f}') for f in os.listdir(out)]; text = []
    for i, j in enumerate(np.random.default_rng(n).permutation(len(L))): what, f, v = L[j]; cv2.imwrite(f'{out}/{i + 1:02d}.jpg', one(f, v, S['width'], n + i), [cv2.IMWRITE_JPEG_QUALITY, 92]); text.append(f"{i + 1:02d}  {what:10}  {v.get('src', os.path.basename(f))}")
    open(key, 'w').write('\n'.join(text) + '\n'); print(len(L), 'written')


if __name__ == '__main__': main(*sys.argv[1:5])
