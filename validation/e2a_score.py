# Scores the committed E2a prediction against the sealed runs. Written and committed before the sealed file was opened. python validation/e2a_score.py
import csv,statistics as st,json,os
D=os.path.dirname(os.path.abspath(__file__)); rd=lambda f:list(csv.DictReader(l for l in open(D+'/'+f) if l[0]!='#'))
num=lambda r,c:float(r[c]) if r.get(c) not in (None,'') else None
P=rd('E2a_prediction.csv'); H={r['run']:r for r in rd('data/E2a_heldback.csv')}; out=[]
for p in P:
    h=H[p['run']]; i,ds,lost,rate=(num(h,c) for c in ('ihp','dry_steam_lb_h','steam_lost_from_boiler_lb_h','steam_lb_ihp_h')); w=ds-(lost or 0) if ds else None
    o=dict(run=p['run'],rpm=num(p,'rpm'),cut=num(p,'cutoff_actual_pct'),ihp=i,ihp_pred=num(p,'ihp_pred'),steam=w,steam_pred=num(p,'steam_lb_h_pred'),steam_by_printed_rate=round(rate*i) if rate and i else None,sh=num(h,'superheat_branch_pipe_F'),sh_assumed=num(p,'superheat_F_assumed'),branch=num(h,'branch_pipe_psig'),branch_assumed=num(p,'branch_pipe_psig_assumed'))
    for k in ('ihp_noleak','ihp_plain'): o[k]=num(p,k)
    for k in ('steam_lb_h_noleak','steam_lb_h_plain'): o[k]=num(p,k)
    o['ihp_err_pct']=100*(o['ihp_pred']/i-1); o['steam_err_pct']=100*(o['steam_pred']/w-1) if w else None; o['steam_short_without_leak_lb_h']=w-o['steam_lb_h_noleak'] if w else None
    out.append(o); print(f"{o['run']} {o['rpm']:.0f} rpm {o['cut']}%  ihp {i} -> {o['ihp_pred']:.0f} ({o['ihp_err_pct']:+.1f}%)  steam {w} -> {o['steam_pred']:.0f} ({'%+.1f%%'%o['steam_err_pct'] if w else '-'})  short without leak {o['steam_short_without_leak_lb_h']}  superheat {o['sh']} (assumed {o['sh_assumed']:.0f})  printed rate x ihp {o['steam_by_printed_rate']}")
S={}
def stat(n,a,b):
    e=[100*(o[a]/o[b]-1) for o in out if o[a] and o[b]]; S[n]=dict(n=len(e),mean=round(st.mean(e),2),scatter=round(st.pstdev(e),2),worst=round(max(e,key=abs),2)); print(n,S[n])
stat('power','ihp_pred','ihp'); stat('steam','steam_pred','steam')
stat('power, leak off','ihp_noleak','ihp'); stat('steam, leak off','steam_lb_h_noleak','steam'); stat('power, plain fit','ihp_plain','ihp'); stat('steam, plain fit','steam_lb_h_plain','steam')
json.dump(dict(summary=S,runs=out),open(D+'/E2a_score.json','w'),indent=1)
