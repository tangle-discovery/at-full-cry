"""gas3d with the mended slopes against the published experiments: every run in results/gas_*.json, worst miss first, with both floors' counts and the law of entropy.   python published.py [md]"""
import glob, json, os
R = []; HERE = os.path.dirname(os.path.abspath(__file__))
for f in glob.glob(HERE + '/results/gas_*.json'):
    r = json.load(open(f)); a = os.path.basename(f)[4:-5].split('_'); fl = r['floors']; n = f"{fl['density']} and {fl['pressure']}"; low = r['entropy']['mass_most']
    if a[0] == 'orifice': c, m = f'sharp orifice (TN 1947), pressure ratio {a[1]}', [r['miss']]; ok = abs(r['trend']) < .01; w = f"swing {100 * r['wobble']:.0f} %, second half less first {100 * r['trend']:+.1f} %"; cell = .3125 * (1.41, 1, .71)[int(a[2])] / 8; lv = a[2]
    elif a[0] == 'sleeve': c = f'slot opened by a sleeve (Report 717), flow {a[1]}ward, open {a[2]} in'; m = [p['miss'] for p in r['points']]; ok = all(p['good'] for p in r['points']); w = 'settled' if ok else f"{sum(not p['good'] for p in r['points'])} of {len(m)} points not settled"; lv = a[3]; cell = r['opening'] / r['cells_across']
    else: c, m = f'ejector (CR-2251), run {a[1]}, entrained air', [r['miss_entrained']]; ok = r['windows'][-1] / r['windows'][-2] - 1; ok = abs(ok) < .01; w = f"wall pressure off by {100 * r['p_rms_share_of_depth']:.0f} % of its depth (rms)"; lv = a[2]; cell = .24 * (1.41, 1, .71)[int(lv)] / 16
    R.append((max(map(abs, m)), c, lv, cell, r['cells'], m, n, low, w))
print('| test | mesh | finest cell, in | cells | miss | density and pressure floor acted | most gas below the law of entropy | remark |\n|---|---|---|---|---|---|---|---|')
for _, c, lv, cell, n, m, fl, low, w in sorted(R, key=lambda q: -q[0]): print(f'| {c} | {lv} | {cell:.3f} | {n:,} | ' + (f'{100 * m[0]:+.1f} %' if len(m) == 1 else f'{100 * min(m):+.1f} to {100 * max(m):+.1f} %') + f' | {fl} | {low:.0e} | {w} |')
