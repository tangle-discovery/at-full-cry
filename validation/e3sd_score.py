# Scores the committed prediction against the sealed runs. python validation/e3sd_score.py
import csv,statistics as st,json,os
D=os.path.dirname(os.path.abspath(__file__)); rd=lambda f:list(csv.DictReader(l for l in open(D+'/'+f) if l[0]!='#'))
P={r['run']:r for r in rd('E3sd_prediction.csv')}; H={r['run']:r for r in rd('data/E3sd_heldback.csv')}
try:
    for e in rd('data/E3sd_heldback_errata.csv'):
        k=e.get('column') or e.get('field'); v=e.get('corrected') or e.get('corrected_value') or e.get('value')
        if e.get('run') in H and k in H[e['run']] and v: H[e['run']][k]=v
except FileNotFoundError: pass
out=[]
for k,p in P.items():
    h=H[k]; f=lambda c:float(h[c]) if h.get(c) else None; i,w,s,x=f('ihp'),f('steam_to_engines_lb_h'),f('superheat_branch_pipe_F'),f('exhaust_passage_psig'); I,Wp=float(p['ihp_pred']),float(p['steam_lb_h_pred'])
    out.append(dict(run=k,valve=p['valve_in'],rpm=p['rpm'],cut=p['cutoff_actual_pct'],ihp=i,ihpC=I,w=w,wC=Wp,sh=s,shC=float(p['superheat_F_assumed']),pe=x,peC=float(p['exhaust_passage_psig_pred']))); print(f"{k} {p['valve_in']:>3} in {p['rpm']:>4} rpm {p['cutoff_actual_pct']:>5}%  ihp {i} -> {I:.0f} ({100*(I/i-1):+.1f}%)  steam {w} -> {Wp:.0f} ({100*(Wp/w-1) if w else float('nan'):+.1f}%)  superheat {s} -> {p['superheat_F_assumed']}  exhaust {x} -> {p['exhaust_passage_psig_pred']}")
for n,q in (('all',out),('14 in',[o for o in out if o['valve']=='14']),('10 and 7 in',[o for o in out if o['valve']!='14'])):
    e=[o['ihpC']/o['ihp']-1 for o in q]; g=[o['wC']/o['w']-1 for o in q if o['w']]; print(f"{n}: n={len(q)} ihp mean {100*st.mean(e):+.1f}% scatter {100*st.pstdev(e):.1f}%, worst {100*max(e,key=abs):+.1f}% | steam mean {100*st.mean(g):+.1f}% scatter {100*st.pstdev(g):.1f}%")
json.dump(out,open(D+'/E3sd_score.json','w'))
