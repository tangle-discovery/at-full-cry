#!/usr/bin/env python3
"""The valley all round, for the page: cuts the belt the eye meets (from 54 degrees up to 18 down) out of a full round picture and lays it down as renders/web/pano.jpg, with its commit and sum beside it.
   python renders/pano.py IN.png [WIDTH] [QUALITY]"""
import sys, os, json, hashlib, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); src = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 3072; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 50
I = cv2.imread(src).astype(np.float32); h = W // 2; I = cv2.resize(I, (W, h), interpolation=cv2.INTER_AREA); y = np.linspace(0, 1, h)[:, None, None]
k = np.clip((y - .52) / .05, 0, 1); soft = cv2.GaussianBlur(I, (0, 0), W / 170); I = I * (1 - k) + soft * k             # what lies near is drawn by the page itself
sky = np.clip((.40 - y) / .06, 0, 1) * (np.abs(I - cv2.GaussianBlur(I, (0, 0), 3)).max(2, keepdims=True) < 5); I = I * (1 - sky) + cv2.GaussianBlur(I, (0, 0), 3) * sky      # no grain in the empty sky
B = I[round(.20 * h):round(.60 * h)]; os.makedirs(H + '/web', exist_ok=True); o = H + '/web/pano.jpg'; cv2.imwrite(o, np.clip(B, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, Q, cv2.IMWRITE_JPEG_PROGRESSIVE, 1, cv2.IMWRITE_JPEG_OPTIMIZE, 1])
J = json.load(open(src[:-4] + '.json')); c = J.get('commit') or ''; b = open(o, 'rb').read(); d = dict(what='the valley of the pictures, rendered; it shows no part of the machine', commit=c if len(c) == 40 else None, said=c, sun=J.get('sun'), eye=J['camera']['eye'], belt=[.20, .60], sha256=hashlib.sha256(b).hexdigest())
json.dump({k: v for k, v in d.items() if v is not None}, open(H + '/web/pano.json', 'w'), indent=1); print(o, len(b), B.shape)
