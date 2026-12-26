# The first picture, shown while the model unpacks: renders/hero.png, whole, made small. Run by build.mjs, so a new hero goes in with the next build.
# One picture for every screen: a phone held upright shows it uncut across its width on the page's plain ground, words above and below. Nothing is painted on.
import io, os; from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); h = Image.open(D + '/../renders/hero.png').convert('RGB'); W, H = h.size
for w in range(min(W, 1200), 599, -60):          # too many bytes: fewer pixels, not worse ones
    i = h.resize((w, round(H * w / W)), Image.LANCZOS) if w < W else h; done = False
    for q in (80, 74, 68, 62):
        b = io.BytesIO(); i.save(b, 'WEBP', quality=q, method=6); done = b.tell() < 90000
        if done: break
    if done: break
else: raise SystemExit('the first picture does not fit into 90 kB')
open(f'{D}/assets/poster-wide.webp', 'wb').write(b.getvalue()); print('wide', i.size, b.tell() // 1000, 'kB, quality', q)
