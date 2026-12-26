"""Ten figures by another route; methods fixed in METHODS_B.md.  python3 validation/truth/headline.py"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../data/'
def solve(A, y):                                  # least squares by normal equations
    n = len(A[0]); M = [[sum(r[i]*r[j] for r in A) for j in range(n)] + [sum(r[i]*t for r, t in zip(A, y))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i: f = M[k][i]/M[i][i]; M[k] = [a - f*b for a, b in zip(M[k], M[i])]
    c = [M[i][n]/M[i][i] for i in range(n)]; r = [t - sum(a*b for a, b in zip(q, c)) for q, t in zip(A, y)]
    return c, math.sqrt(sum(x*x for x in r)/max(1, len(y)-n))
E6 = [r for r in csv.DictReader(l for l in open(D+'E6s_bulletin27_runs.csv') if l[0] != '#')]
def num(v):
    try: return float(v)
    except ValueError: return None
E6 = [{k: num(v) for k, v in r.items()} for r in E6]
def tsat(p):                                      # F, from psia; Wagner-type fit replaced by Antoine for water, 100 to 374 C
    mm = p*51.715; return (1810.94/(8.14019-math.log10(mm)) - 244.485)*1.8+32
def rho(p, sh):                                   # lb/ft3: v = 4.555 T/P + B, B = 1.89 - 2641.62/T x 10^(80870/T^2), first terms of Keyes 1936 (cm3/g, K, atm)
    T = (tsat(p)+sh-32)/1.8+273.15; return 62.428/(4.555*T/(p/14.696) + 1.89-2641.62/T*10**(80870/T**2))
def hs(p, sh): return 1197 + .52*sh + (0 if p > 150 else -8)     # Btu/lb, rounded steam table at 215 psia (1199.6 saturated); good to 1 %
def ideal(pb, r, c=.104, n=1.2, pa=14.7):
    p = pb+14.7; return p*(r+(r+c)*(1-((r+c)/(1+c))**(n-1))/(n-1)) - pa
full = [r for r in E6 if r['mep_from_ihp_psi_COMPUTED'] and r['cutoff_pct'] and r['branch_pipe_psig'] and r['steam_to_engines_lb_h'] and r['superheat_F']]
print('E6s runs used', len(full), 'cut-off', min(r['cutoff_pct'] for r in full), 'to', max(r['cutoff_pct'] for r in full), 'rpm to', max(r['rpm'] for r in full))
cf, s1 = solve([[1, r['cutoff_pct'], r['rpm']] for r in full], [r['mep_from_ihp_psi_COMPUTED']/ideal(r['boiler_psig'], r['cutoff_pct']/100) for r in full])
vE = math.pi/4*23.5**2*26*.975/1728
ff, s2 = solve([[1, r['cutoff_pct'], r['rpm']] for r in full], [r['steam_to_engines_lb_h']/60/r['rpm']/4/vE/rho(r['branch_pipe_psig']+14.7, r['superheat_F']) for r in full])
g = 55.13; full2 = [r for r in E6 if r['dry_coal_lb_h'] and r['draft_front_diaphragm_inH2O'] and r['boiler_eff_pct'] and r['superheat_F']]
x = [r['dry_coal_lb_h']/g for r in full2]
dr, s3 = solve([[1, math.log(a)] for a in x], [math.log(r['draft_front_diaphragm_inH2O']) for r in full2])
ef, s4 = solve([[1, a] for a in x], [r['boiler_eff_pct'] for r in full2]); sh, s5 = solve([[1, math.log(a)] for a in x], [r['superheat_F'] for r in full2])
hv = sum(r['equiv_evap_lb_per_lb_coal']*970.3/r['boiler_eff_pct']*100 for r in full2)/len(full2)
A = math.pi/4*(27**2 - (4.5**2+4**2)/2); L = 28; vK = A*L/1728
def k4s(mph, cut, pb):
    rpm = mph*5280/60/(math.pi*80/12); mep = ideal(pb, cut/100)*(cf[0]+cf[1]*cut+cf[2]*rpm); ihp = mep*A*(L/12)*rpm*4/33000
    q = 100.
    for _ in range(200):
        S = sh[0]+sh[1]*math.log(q); W = (ff[0]+ff[1]*cut+ff[2]*rpm)*4*vK*rho(pb*.96+14.7, S)*rpm*60
        need = W*(hs(pb+14.7, S)-28)/hv/70; lo, hi = 5., -ef[0]/ef[1]/2
        if need > (ef[0]+ef[1]*hi)*hi/100: q = float('nan'); break
        for _ in range(60):
            m = (lo+hi)/2; lo, hi = (m, hi) if (ef[0]+ef[1]*m)*m/100 < need else (lo, m)
        q = lo
    return dict(rpm=rpm, ihp=ihp, steam=W, per_turn=W/60/rpm, coal=q, superheat=sh[0]+sh[1]*math.log(q) if q == q else float('nan'), draught=math.exp(dr[0]+dr[1]*math.log(q)) if q == q else float('nan'), pull=ihp*375/mph)
def lead(a=40., b=295.7): return 14*a/(a+b)-1.3125
def cutoff(ld, lap=1.3125, r=3.5, rod=129.):
    d = math.asin((lap+ld)/r); th = math.pi-d-math.asin(lap/r); f = lambda t, s: (14*(1-math.cos(t))+s*(rod-math.sqrt(rod**2-(14*math.sin(t))**2)))/28
    return (f(th, 1)+f(th, -1))/2
if __name__ == '__main__':
    print('spread: card factor %.3f, filling %.3f, ln draught %.3f, efficiency %.1f points, superheat %.0f F; coal %.0f Btu/lb' % (s1, s2, s3, s4, s5, hv))
    for run in ((47.3, 60.3, 201.3), (37.8, 46.4, 202.2)): print(run, {k: round(v, 3 if v < 10 else 1) for k, v in k4s(*run).items()})
    l = lead(); e = 14*max(abs(a/(a+b)-40/335.7) for a in (38.5, 41.5) for b in (294.2, 297.2)); print('lead %.2f +/- %.2f in; longest cut-off %.1f %%' % (l, e, 100*cutoff(l)))
    print('pull by the rule %.0f lb' % (.85*205*27**2*28/80)); w = (53640, 67550, 67630, 66650, 53420); print('weight', sum(w), 'on drivers', sum(w[1:4]))
    P = list(csv.DictReader(open(H+'/../../parts-dense.csv'))); print('parts-dense: pieces %d, kinds %d, lb %.0f' % (sum(int(p['count']) for p in P), len(P), sum(float(p['weight_total_lb']) for p in P)))
