"""the line a film carries: what in it is proven and what is not.   python renders/says.py film-NNNNN.json        python renders/says.py film-NNNNN.json FONT FOLDER: as a filter for ffmpeg"""
import json, os, sys
d = json.load(open(sys.argv[1])); o = d.get('order')


def lines():
    "(from second, to second, words); None: all through"
    if d.get('valves'):
        a, b = d['valves']; T = d['seconds'] / 2; f = a['faults']['right']; m = ' Computed; she stands, the drivers turn.'
        return [(0, T, f"Gear put up wrong on purpose (the errors are ours). On the dead centres the port stands open {a['lead_in']['front']:.2f} in at the front, {a['lead_in']['back']:.2f} in at the back." + m), (T, 2 * T, f"The same gear after the shop's method of setting: {b['lead_in']['front']:.2f} in at the front, {b['lead_in']['back']:.2f} in at the back." + m)]
    tools = ' Blocks and jacks are shop tools, not hers.' if d.get('shop_tools') else ''
    if o and not o['by_a_proven_way']: return [(None, None, 'Order still under proof. No way in is proven for this set: every piece appears when its turn comes.' + tools)]
    if o: return [(None, None, f"Order still under proof. {o['by_a_proven_way']:,} of {o['pieces'] - o['not_in_the_order']:,} pieces come in by a way found free; the others only appear when their turn comes." + tools)]
    if d.get('painted'): return [(None, None, 'Motion and exhaust beats computed. Shape of steam and smoke painted.' if 'motion.json' in d['painted'] else 'Motion computed. Steam and smoke painted.')]
    return []


if len(sys.argv) < 4: print('\n'.join(w for _, _, w in lines()), end='')
else:
    out = []
    for i, (a, b, w) in enumerate(lines()):
        f = f'{sys.argv[3]}/says-{i}'; open(f, 'w').write(w); out.append(f"drawtext=fontfile={sys.argv[2]}:textfile={f}:x=w*0.03:y=h-h*0.055:fontsize=h*0.022:fontcolor=white@0.85:shadowcolor=black@0.7:shadowx=1:shadowy=1" + (f":enable='gte(t,{a})*lt(t,{b})'" if a is not None else ''))
    print(','.join(out) or 'null', end='')
