"""Small drafting engine: hidden-line views and hatched sections of build123d solids, dimensions with stacked fractions, and a check that no lettering touches other lettering or linework.
Paper unit is the inch.  Lettering is stored as glyph outlines, so a sheet looks the same everywhere."""
import math, re, os, sys, subprocess, html
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/src')
from kit import *
from build123d import GeomType, Compound
from fractions import Fraction
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.geometry import box as sbox, LineString
from shapely.strtree import STRtree
import matplotlib
FP = {k: FontProperties(fname=f'{matplotlib.get_data_path()}/fonts/ttf/{v}.ttf') for k, v in dict(n='DejaVuSans', b='DejaVuSans-Bold', i='DejaVuSans-Oblique').items()}
_adv = {}
def glyph(ch, st):
    k = (ch, st)
    if k not in _adv:
        a = TextPath((0, 0), ch + '|', size=100, prop=FP[st]); b = TextPath((0, 0), '|', size=100, prop=FP[st]); adv = a.vertices[:, 0].max() - b.vertices[:, 0].max()
        t = TextPath((0, 0), ch, size=100, prop=FP[st]) if ch != ' ' else None; d = ''
        if t is not None:
            i = 0; V, C = t.vertices, t.codes
            while i < len(C):
                n = {1: 1, 2: 1, 3: 2, 4: 3, 79: 1}[C[i]]; d += {1: 'M', 2: 'L', 3: 'Q', 4: 'C', 79: 'Z'}[C[i]] + ('' if C[i] == 79 else ' '.join(f'{x:.1f} {-y:.1f}' for x, y in V[i:i + n])); i += n
        _adv[k] = (adv / 100, d)
    return _adv[k]
def layout(s, h, st='n'):
    """[(char, x, y, size)], width.  {a/b} is set as a stacked fraction."""
    out = []; x = 0
    for part in re.split(r'(\{\d+/\d+\})', s):
        m = re.fullmatch(r'\{(\d+)/(\d+)\}', part)
        if m:
            x += .06 * h; q = .62 * h
            for t, dy in ((m[1], .5 * h), ('/', .12 * h), (m[2], -.12 * h)):
                z = q if t != '/' else .95 * h
                if t == '/': x -= .05 * h
                for c in t: out.append((c, x, dy if t != '/' else 0, z)); x += glyph(c, st)[0] * z
                if t == '/': x -= .05 * h
            x += .04 * h
        else:
            for c in part: out.append((c, x, 0, h)); x += glyph(c, st)[0] * h
    return out, x
def fr(v, plus=''):
    """Inches as shop fraction when v is a multiple of 1/64, otherwise decimal."""
    f = Fraction(round(v * 64), 64)
    if abs(float(f) - v) > 2e-4: return f'{v:.3f}'.rstrip('0').rstrip('.') + plus
    n, r = divmod(f.numerator, f.denominator); return (str(n) if n or not r else '') + (f'{{{r}/{f.denominator}}}' if r else '') + plus

class View:
    def __init__(s, sheet, at, scale, org=(0, 0)): s.sh, s.at, s.k, s.o = sheet, at, scale, org; s.bb = [9e9, 9e9, -9e9, -9e9]
    def P(s, u, v): return (s.at[0] + (u - s.o[0]) * s.k, s.at[1] + (v - s.o[1]) * s.k)
    def grow(s, pts):
        a = np.array(pts); s.bb = [min(s.bb[0], a[:, 0].min()), min(s.bb[1], a[:, 1].min()), max(s.bb[2], a[:, 0].max()), max(s.bb[3], a[:, 1].max())]
    def h(s, u0, u1, row=0, side='bot', v0=None, v1=None, text=None, est=False, tol='', shift=0):
        """Horizontal dimension; row counts outward from the view."""
        b = s.bb; y = b[1] - .32 - .3 * row if side == 'bot' else b[3] + .32 + .3 * row; e = -1 if side == 'bot' else 1
        A = s.P(u0, v0 if v0 is not None else 0); B = s.P(u1, v1 if v1 is not None else 0); g = .06 * e
        for q in (A, B): s.sh.line([(q[0], q[1] + g), (q[0], y + .08 * e)], 'thin')
        s.sh.dimline((A[0], y), (B[0], y), (text or fr(abs(u1 - u0))) + tol + ('*' if est else ''), shift)
    def v(s, v0, v1, col=0, side='left', u0=None, u1=None, text=None, est=False, tol='', shift=0):
        b = s.bb; x = b[0] - .32 - .34 * col if side == 'left' else b[2] + .32 + .34 * col; e = -1 if side == 'left' else 1
        A = s.P(u0 if u0 is not None else 0, v0); B = s.P(u1 if u1 is not None else 0, v1); g = .06 * e
        for q in (A, B): s.sh.line([(q[0] + g, q[1]), (x + .08 * e, q[1])], 'thin')
        s.sh.dimline((x, A[1]), (x, B[1]), (text or fr(abs(v1 - v0))) + tol + ('*' if est else ''), shift, vert=True)
    def note(s, u, v, text, to, anchor=None, dot=False):
        """Leader from model point (u, v) to paper offset `to`, then text lines."""
        p = s.P(u, v); q = (p[0] + to[0], p[1] + to[1]); r = 1 if to[0] >= 0 else -1; e = (q[0] + .12 * r, q[1]); s.sh.line([p, q, e], 'thin')
        s.sh.dot(p) if dot else s.sh.arrow(p, q); L = text.split('\n')
        for i, t in enumerate(L): s.sh.text((e[0] + .05 * r, e[1] - .05 - .165 * i), t, .12, 'start' if r > 0 else 'end')
    def rad(s, c, r, ang, to, text): a = math.radians(ang); s.note(c[0] + r * math.cos(a), c[1] + r * math.sin(a), text, to)
    def cl(s, a, b): s.sh.line([s.P(*a), s.P(*b)], 'centre')
    def cross(s, u, v, r): s.cl((u - r, v), (u + r, v)); s.cl((u, v - r), (u, v + r))
    def arc(s, c, r, a0, a1, kind='centre'):
        t = np.radians(np.linspace(a0, a1, 40)); s.sh.line([s.P(c[0] + r * math.cos(x), c[1] + r * math.sin(x)) for x in t], kind)
    def cap(s, text, dy=.0, sub=''):
        x = (s.bb[0] + s.bb[2]) / 2; s.sh.text((x, s.bb[1] - dy), text, .13, 'middle', 'b'); s.sh.rule((x, s.bb[1] - dy - .05), layout(text, .13, 'b')[1])
        if sub: s.sh.text((x, s.bb[1] - dy - .24), sub, .105, 'middle')

# view name -> rotation taking the model so that paper right = +X, paper up = +Y, viewer on +Z
VIEWS = dict(right=lambda s: Rot(-90, 0, 0) * s, top=lambda s: s, back=lambda s: Rot(0, 0, 90) * (Rot(0, 90, 0) * s) if False else Rot(-90, 0, 0) * (Rot(0, 0, 90) * s), front=lambda s: Rot(-90, 0, 0) * (Rot(0, 0, -90) * s))
# right: u=x v=z seen from -y;  top: u=x v=y seen from +z;  front: u=y v=z seen from +x;  back: u=-y v=z seen from -x
CSS = dict(vis=(.028, ''), hid=(.013, '.09 .045'), thin=(.009, ''), centre=(.009, '.28 .05 .06 .05'), cut=(.032, ''), frame=(.03, ''), ph=(.011, '.2 .04 .04 .04 .04 .04'))
class Sheet:
    def __init__(s, no, title, W=22, H=17): s.no, s.title, s.W, s.H = no, title, W, H; s.L = []; s.T = []; s.F = []; s.A = []; s.own = 0; s.views = []
    def line(s, p, kind='vis', own=None): s.L.append((kind, [(float(x), float(y)) for x, y in p], own))
    def rule(s, c, w): s.L.append(('thin', [(c[0] - w / 2, c[1]), (c[0] + w / 2, c[1])], 'rule'))
    def dot(s, p): s.A.append([(p[0] + .025 * math.cos(t), p[1] + .025 * math.sin(t)) for t in np.linspace(0, 6.2, 10)])
    def arrow(s, tip, frm):
        d = np.subtract(frm, tip).astype(float); d /= np.linalg.norm(d) or 1; n = np.array([-d[1], d[0]]); t = np.array(tip); s.A.append([tuple(t), tuple(t + d * .13 + n * .024), tuple(t + d * .13 - n * .024)])
    def text(s, p, t, h=.12, anchor='start', st='n', rot=0, clear=False): s.T.append(dict(p=p, t=t, h=h, a=anchor, st=st, rot=rot, clear=clear, w=layout(t, h, st)[1]))
    def box(s, t):
        w, h = t['w'], t['h'] * (1.02 if '{' in t['t'] else .76); x = -{'start': 0, 'middle': .5, 'end': 1}[t['a']] * w; a = math.radians(t['rot']); c = [(x, -.02 * t['h']), (x + w, -.02 * t['h']), (x + w, h), (x, h)]
        q = [(t['p'][0] + u * math.cos(a) - v * math.sin(a), t['p'][1] + u * math.sin(a) + v * math.cos(a)) for u, v in c]; X, Y = zip(*q); return sbox(min(X), min(Y), max(X), max(Y))
    def dimline(s, a, b, t, shift=0, vert=False, h=.12):
        i = 1 if vert else 0
        if a[i] > b[i]: a, b = b, a
        w = layout(t, h)[1] + .08; g = b[i] - a[i]; k = len(s.L); pt = (lambda q: (a[0], q)) if vert else (lambda q: (q, a[1])); rot = 90 if vert else 0
        off = (lambda q: (a[0] + .045, q)) if vert else (lambda q: (q, a[1] - .045))
        if shift == 0 and g > w + .34:
            m = (a[i] + b[i]) / 2; s.line([a, pt(m - w / 2)], 'thin'); s.line([pt(m + w / 2), b], 'thin'); s.arrow(a, b); s.arrow(b, a); s.text(off(m), t, h, 'middle', rot=rot)
        else:
            e = 1 if shift >= 0 else -1; s.line([pt(a[i] - .28), a], 'thin'); s.line([b, pt(b[i] + .28)], 'thin'); s.arrow(a, pt(a[i] - .3)); s.arrow(b, pt(b[i] + .3)); s.text(off((b[i] + .31) if e > 0 else (a[i] - .31)), t, h, 'start' if e > 0 else 'end', rot=rot)
            if g > .12: s.line([a, b], 'thin')
    # ---- geometry
    def view(s, shapes, name, at, scale, org=(0, 0), hidden=True, cutx=None):
        """Outline view of one shape or a list; org is the model point placed at `at`."""
        v = View(s, at, scale, org); shp = shapes if isinstance(shapes, (list, tuple)) else [shapes]; c = VIEWS[name](Compound(children=[Part(x.wrapped) for x in shp]) if len(shp) > 1 else shp[0])
        vis, hid = c.project_to_viewport((0, 0, 3000), (0, 1, 0), (0, 0, 0)); s.edges(v, vis, 'vis'); s.edges(v, hid, 'hid') if hidden else None; s.views.append(v); return v
    def edges(s, v, es, kind):
        seen = set()
        for e in es:
            n = 2 if e.geom_type == GeomType.LINE else max(10, min(160, int(e.length * v.k * 26))); p = [v.P(q.X, q.Y) for q in e.positions(np.linspace(0, 1, n))]
            key = tuple(sorted([tuple(round(c, 3) for c in p[0]), tuple(round(c, 3) for c in p[-1]), ])) + tuple(round(c, 3) for c in p[len(p) // 2])
            if key in seen or sum(math.dist(a, b) for a, b in zip(p, p[1:])) < .004: continue
            seen.add(key); v.grow(p); s.line(p, kind)
    def section(s, shapes, name, plane, at, scale, org=(0, 0), beyond=True, clip=None):
        """Hatched section: name gives the viewing direction, plane = position along the line of sight in model units. shapes: [(shape, hatch angle), ...]."""
        v = View(s, at, scale, org); B = 4000; ax = {'right': 1, 'top': 2, 'front': 0, 'back': 0}[name]; sg = {'right': 1, 'top': -1, 'front': -1, 'back': 1}[name]
        lo, hi = [-B] * 3, [B] * 3; (lo if sg > 0 else hi)[ax] = plane; keep = box(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2]); K = []
        for sh, ang in shapes:
            c = common(sh, keep)
            if clip: c = common(c, clip)
            if not len(c.solids()): continue
            m = VIEWS[name](c); K.append(m); z = {'right': -plane, 'top': plane, 'front': plane, 'back': -plane}[name]
            for f in m.faces():
                n = f.normal_at(); q = f.center()
                if f.geom_type == GeomType.PLANE and n.Z > .999 and abs(q.Z - z) < 2e-3:
                    W = []
                    for w in [f.outer_wire()] + list(f.inner_wires()):
                        pts = []
                        for e in w.order_edges():
                            k = 2 if e.geom_type == GeomType.LINE else 24; r = [v.P(p.X, p.Y) for p in e.positions(np.linspace(0, 1, k))]
                            if pts and math.dist(pts[-1], r[0]) > math.dist(pts[-1], r[-1]) + 1e-9: r = r[::-1]
                            if len(pts) == len(r) and len(W) >= 0 and math.dist(pts[-1], r[0]) > 1e-3 and math.dist(pts[0], r[0]) < 1e-3: pts = pts[::-1]
                            pts += r
                        W.append(pts); v.grow(pts); s.line(pts + pts[:1], 'cut')
                    s.F.append((W, ang))
        if beyond:
            c = Compound(children=[Part(x.wrapped) for x in K]) if len(K) > 1 else K[0]; vis, _ = c.project_to_viewport((0, 0, 3000), (0, 1, 0), (0, 0, 0)); s.edges(v, vis, 'vis')
        s.views.append(v); return v
    def table(s, x, y, rows, widths, h=.115, head=True, lh=.215):
        """Ruled table, (x, y) = top left."""
        W = sum(widths); s.line([(x, y), (x + W, y)], 'thin', 'rule')
        for i, r in enumerate(rows):
            yy = y - lh * (i + 1); s.line([(x, yy), (x + W, yy)], 'thin', 'rule'); xx = x
            for c, w in zip(r, widths): s.text((xx + .06, yy + .065), str(c), h, 'start', 'b' if head and i == 0 else 'n'); xx += w
        xx = x
        for w in [0] + list(widths): xx += w; s.line([(xx, y), (xx, y - lh * len(rows))], 'thin', 'rule')
        return y - lh * len(rows)
    def notes(s, x, y, rows, head='NOTES', h=.12, width=8.5):
        s.text((x, y), head, .14, 'start', 'b'); y -= .24; k = 0
        for r in rows:
            k += 1; words = r.split(' '); cur = ''; first = True
            def put(t):
                nonlocal y, first
                if first: s.text((x, y), f'{k}.', h)
                s.text((x + .3, y), t, h); y -= .185; first = False
            for w in words:
                if layout(cur + ' ' + w, h)[1] > width: put(cur); cur = w
                else: cur = (cur + ' ' + w).strip()
            put(cur)
        return y
    def block(s, info, legend=True):
        W, H = s.W, s.H; m = .5; s.line([(m, m), (W - m, m), (W - m, H - m), (m, H - m), (m, m)], 'frame', 'rule'); x0, y0, w, h = W - m - 8.6, m, 8.6, 2.5
        s.line([(x0, y0), (x0, y0 + h), (W - m, y0 + h)], 'frame', 'rule')
        s.text((x0 + .15, y0 + 2.12), s.title, .24, 'start', 'b'); s.text((W - m - .15, y0 + 2.12), s.no, .24, 'end', 'b'); s.text((x0 + .15, y0 + 1.86), 'Pennsylvania Railroad class K4s 4-6-2, No. 1737 (1914)', .125)
        s.line([(x0, y0 + 1.74), (W - m, y0 + 1.74)], 'thin', 'rule'); y = y0 + 1.54
        for a, b in info: s.text((x0 + .15, y), a, .105, 'start', 'b'); s.text((x0 + 1.5, y), b, .105); y -= .19
        if y < y0 + .03: print('title block overflow', s.no, y)
        if legend: s.text((m + .15, m + .12), 'Dimensions in inches. Plain figures are read from the 1914-15 prints. An asterisk marks a figure scaled from the print or chosen here. All tolerances and fits are chosen here unless a note says printed.', .105, 'start', 'i')
    # ---- checks and output
    def gaps(s):
        """Centre and extension lines stop short of lettering."""
        from shapely.ops import unary_union
        U = unary_union([s.box(t).buffer(.035) for t in s.T]); out = []
        for kind, p, own in s.L:
            if kind not in ('centre', 'thin') or own == 'rule' or not LineString(p).intersects(U): out.append((kind, p, own)); continue
            g = LineString(p).difference(U); out += [(kind, list(q.coords), own) for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.length > .03]
        s.L = out
    def check(s):
        B = [s.box(t) for t in s.T]; bad = []; tr = STRtree(B)
        for i, b in enumerate(B):
            for j in tr.query(b):
                if j > i and b.intersection(B[j]).area > 1e-4: bad.append(('text/text', s.T[i]['t'], s.T[j]['t'], [round(c, 2) for c in b.centroid.coords[0]]))
            if b.bounds[0] < .5 or b.bounds[1] < .5 or b.bounds[2] > s.W - .5 or b.bounds[3] > s.H - .5: bad.append(('outside frame', s.T[i]['t']))
        for kind, p, own in s.L:
            if len(p) < 2: continue
            if min(q[0] for q in p) < .49 or min(q[1] for q in p) < .49 or max(q[0] for q in p) > s.W - .49 or max(q[1] for q in p) > s.H - .49: bad.append((kind + ' line outside frame', [round(c, 2) for c in p[0]]))
            g = LineString(p)
            for j in tr.query(g):
                q = B[j].buffer(-.012)
                if not q.is_empty and g.intersects(q): bad.append((kind + ' line through text', s.T[j]['t'], [round(c, 2) for c in B[j].centroid.coords[0]]))
        for a, b in {(x[0], x[1]) for x in bad if len(x) == 3 and 'line' in x[0]}: pass
        return bad
    def svg(s):
        H = s.H; o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{s.W}in" height="{s.H}in" viewBox="0 0 {s.W} {s.H}"><title>{html.escape(s.no + " " + s.title)}</title>']
        ang = sorted({a for _, a in s.F}); used = {(c, t['st']) for t in s.T for c, *_ in layout(t['t'], t['h'], t['st'])[0] if c != ' '}; ids = {k: f'g{k[1]}{ord(k[0]):x}' for k in used}
        o.append('<defs>' + ''.join(f'<pattern id="h{i}" width=".085" height=".085" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><path d="M0 .04H.1" stroke="#1a1a1a" stroke-width=".008"/></pattern>' for i, a in enumerate(ang)) + ''.join(f'<path id="{ids[k]}" d="{glyph(*k)[1]}"/>' for k in sorted(used)) + '</defs>')
        o.append(f'<rect width="{s.W}" height="{s.H}" fill="#fbfaf5"/>'); f = lambda p: ' '.join(f'{x:.3f},{H - y:.3f}' for x, y in p)
        for W, a in s.F: o.append(f'<path fill="url(#h{ang.index(a)})" fill-rule="evenodd" d="' + ''.join('M' + f(w).replace(' ', 'L') + 'Z' for w in W) + '"/>')
        for k, (w, d) in CSS.items():
            q = [p for kk, p, _ in s.L if kk == k]
            if q: o.append(f'<path fill="none" stroke="#1a1a1a" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{d}"' if d else '') + ' d="' + ''.join('M' + f(p).replace(' ', 'L') for p in q) + '"/>')
        o.append('<path fill="#1a1a1a" d="' + ''.join('M' + f(p).replace(' ', 'L') + 'Z' for p in s.A) + '"/><g fill="#1a1a1a">')
        for t in s.T:
            L, w = layout(t['t'], t['h'], t['st']); x = -{'start': 0, 'middle': .5, 'end': 1}[t['a']] * w; plain = re.sub(r'\{(\d+/\d+)\}', r' \1', t['t'])
            o.append(f'<g transform="translate({t["p"][0]:.3f} {H - t["p"][1]:.3f})' + (f' rotate({-t["rot"]})' if t['rot'] else '') + f'" aria-label="{html.escape(plain, True)}">' + ''.join(f'<use xlink:href="#{ids[(c, t["st"])]}" transform="translate({x + cx:.3f} {-cy:.3f}) scale({z / 100:.5f})"/>' for c, cx, cy, z in L if c != ' ') + '</g>')
        return '\n'.join(o) + '</g></svg>\n'
    def save(s, out):
        n = f'{out}/{s.no}_{s.title.lower().replace(" ", "_").replace(",", "").replace("/", "-")}'; s.gaps(); open(n + '.svg', 'w').write(s.svg()); subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', n + '.pdf', n + '.svg'], check=True); bad = s.check()
        print(f'{s.no} {s.title}: {len(s.T)} texts, {len(bad)} clashes'); [print('   ', b) for b in bad[:14]]; return bad
