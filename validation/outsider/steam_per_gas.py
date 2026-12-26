"""Same coal, more steam: is it beyond any boiler model? Steam per unit of measured gas flow, plain rows of the 1938 table. python validation/outsider/steam_per_gas.py"""
import csv, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'analysis', 'vincent1938_altoona.csv')
rows = [r for r in csv.DictReader(l for l in open(R) if l[0] != '#') if r['group'] in ('B', 'B3', 'B4') and r['gas_lb_ft2_h'] and r['test'] != '416A']
for r in sorted(rows, key=lambda r: float(r['coal_lb_ft2_h'])):
    s, g, c = (float(r[k]) for k in ('evap_lb_h', 'gas_lb_ft2_h', 'coal_lb_ft2_h')); print(f"{r['class']} {r['test']:5s} coal {c:6.1f}  steam {s:7.0f}  gas {g:7.1f}  steam/coal {s / c:6.0f}  steam/gas {s / g:5.1f}  gas/coal {g / c:5.1f}")
