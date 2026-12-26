#!/usr/bin/env python3
"""What a lens and a plate do to light, laid over a finished render: a little glow round what is brightest, darker corners, a slight softness at the edges, fine grain. Nothing is painted, moved or taken out.
   python renders/finish.py IN.png OUT.png [OUT.jpg WIDTH]"""
import sys, numpy as np, cv2


def finish(I, seed=1, grain=1., curve=.62, colour=1.22, warm=(.978, 1., 1.008), fill=0.):
    H, W = I.shape[:2]; y, x = np.mgrid[0:H, 0:W].astype(np.float32); r2 = ((x / W - .5) ** 2 + ((y / H - .5) * H / W) ** 2) / .32; I = I.astype(np.float32)
    # the edges of the picture: blue and red not quite the same size, by a pixel in 3840 at the corners
    k = .00022
    for c, s in ((0, 1 + k), (2, 1 - k)): I[..., c] = cv2.remap(I[..., c], (x - W / 2) * s + W / 2, (y - H / 2) * s + H / 2, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    lin = np.clip(I, 0, 1) ** 2.2; glow = np.clip(lin - .72, 0, None); lin = lin + .10 * cv2.GaussianBlur(glow, (0, 0), W * .0016) + .05 * cv2.GaussianBlur(glow, (0, 0), W * .010) + .012 * (cv2.GaussianBlur(cv2.resize(lin, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), W * .0062).repeat(8, 0).repeat(8, 1)[:H, :W] if not (H % 8 or W % 8) else cv2.GaussianBlur(lin, (0, 0), W * .05))
    lin *= (1 - .13 * np.clip(r2, 0, 1) ** 1.3)[..., None]; I = np.clip(lin, 0, None) ** (1 / 2.2)
    I = I * np.array(warm); m = I.mean(2, keepdims=True); I = m + (I - m) * colour; J = np.clip(I, 0, 1); I = I + curve * (J * J * (3 - 2 * J) - J)       # a plate's steeper middle, blacks that close, a little more colour
    # fill: shadows opened as a camera's own curve does (photographs of 3750 and 460 have 13 and 1-6 at the first percentile, medians 44 and 19 on the wheels; ours had 3 and 15), with a trace of light strayed in the lens
    if fill: J = np.clip(I, 0, 1); I = I + fill * (1.45 * J * (1 - J) ** 5 + .045 * (1 - J) ** 8)
    soft = cv2.GaussianBlur(I, (0, 0), max(.6, W / 3840 * .9)); I = I + .35 * (I - soft)                 # the camera's own sharpening
    g = np.random.default_rng(seed).normal(size=(H, W, 3)).astype(np.float32); g = g.mean(2, keepdims=True) * 1.4 + g * .35; g = cv2.GaussianBlur(g, (0, 0), max(.45, W / 3840 * .62)); g /= g.std(); lum = np.clip(I.mean(2, keepdims=True), 0, 1)
    return np.clip(I + g * .0085 * grain * (.45 + 1.2 * np.sqrt(lum) * (1 - lum)), 0, 1)


if __name__ == '__main__':
    i = cv2.imread(sys.argv[1], cv2.IMREAD_UNCHANGED)[..., :3]; import json, os, glob; j = sys.argv[1][:-4] + '.json'; n = os.path.basename(sys.argv[1])[:-4]; film = n.isdigit() and glob.glob(os.path.dirname(sys.argv[1]) + '/film-*.json'); j = film[0] if film else j; seed = int(n) + 1 if n.isdigit() else 1; js = json.load(open(j)) if os.path.exists(j) else {}; c = js.get('curve', .62); o = finish(i / (65535. if i.dtype == np.uint16 else 255.), curve=c, seed=seed, fill=js.get('fill', 0.)); o8 = (o * 255).round().astype(np.uint8); cv2.imwrite(sys.argv[2], o8, [cv2.IMWRITE_JPEG_QUALITY, 93] if sys.argv[2].endswith('jpg') else [])
    if len(sys.argv) > 4: w = int(sys.argv[4]); cv2.imwrite(sys.argv[3], cv2.resize(o8, (w, round(o8.shape[0] * w / o8.shape[1])), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])
