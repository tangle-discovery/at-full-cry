"""Error of the gas models used here against real steam (IAPWS-95, CoolProp).  python gasmodel.py
CFD: steam as a perfect gas of gamma 1.30 (port) or as the front end's one gas of gamma 1.31, started at the true p and v. Engine: Callendar (physics/steam.mjs), whose sound speed is the same with p(v-b)^1.3."""
import json, numpy as np, CoolProp.CoolProp as C
psi = 6894.757
def real(p, T, p2):
    h, s = C.PropsSI('H', 'P', p, 'T', T, 'Water'), C.PropsSI('S', 'P', p, 'T', T, 'Water'); b = (0, 0)
    for q in np.linspace(p, p2, 400)[1:]:
        h2, r = C.PropsSI('H', 'P', q, 'S', s, 'Water'), C.PropsSI('D', 'P', q, 'S', s, 'Water'); g = r * np.sqrt(2 * (h - h2)); 
        if g > b[0]: b = (g, q)
    return b[0]
def ideal(p, v, p2, g): r = max(p2 / p, (2 / (g + 1)) ** (g / (g - 1))); return np.sqrt(2 * g / (g - 1) * p / v * (r ** (2 / g) - r ** ((g + 1) / g)))
def cal(p, T): return 461.5 * T / p - .0263 * (373.15 / T) ** (10 / 3) + .001
out = []
for n, p, F, p2, g in (('admission, 200 to 190 lb', 200, 590, 190, 1.30), ('admission, 200 to 150 lb', 200, 590, 150, 1.30), ('release, 70 to 20 lb', 70, 400, 20, 1.30), ('release, 40 to 20 lb', 40, 330, 20, 1.30), ('nozzle, test 4054', 33.8, 343, 14.0, 1.31), ('nozzle, test 4059', 21.6, 246, 14.4, 1.31)):
    T = (F - 32) / 1.8 + 273.15; v = 1 / C.PropsSI('D', 'P', p * psi, 'T', T, 'Water'); r = real(p * psi, T, p2 * psi); o = dict(case=n, p_psia=p, T_F=F, v_real=v, callendar_v_error=cal(p * psi, T) / v - 1, flux_real=r, cfd_flux_error=ideal(p * psi, v, p2 * psi, g) / r - 1, callendar_flux_error=ideal(p * psi, cal(p * psi, T) - .001, p2 * psi, 1.3) / r - 1); out.append(o); print(f"{n:28s} v {100*o['callendar_v_error']:+.2f} %   flux: perfect gas {100*o['cfd_flux_error']:+.2f} %, Callendar {100*o['callendar_flux_error']:+.2f} %")
json.dump(out, open(__file__.replace('gasmodel.py', 'results/gasmodel.json'), 'w'), indent=0)
