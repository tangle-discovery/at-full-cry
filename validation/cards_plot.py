#!/usr/bin/env python3
"""Overlay plots of validation/cards.json: one SVG per test, one panel per cylinder end, in validation/cards/. Run node validation/cards.mjs first."""
import json, os, re
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
matplotlib.rcParams.update({'svg.fonttype':'none','font.family':'sans-serif','font.sans-serif':['Helvetica','Arial','DejaVu Sans'],'font.size':9,'svg.hashsalt':'cards'})
H=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(H+'/cards.json')); INK,DIM,GRID,COMP,MEAS='#191919','#666666','#e6e6e6','#257de0','#f47230'
NAME={'head':'right cylinder, head end','crank':'right cylinder, crank end','R_head':'right, head end','R_crank':'right, crank end','L_head':'left, head end','L_crank':'left, crank end'}
runs={}
for c in D['cards']: runs.setdefault((c['engine'],c['test']),[]).append(c)
for (eng,test),L in runs.items():
    n=len(L); fig,ax=plt.subplots(1,n,figsize=(3.5*n,3.5),sharey=True,squeeze=False); top=max(max(c['measured_psig']+c['computed_psig']) for c in L)
    for a,c in zip(ax[0],L):
        s=c['stroke_pct']
        for k,col,z in (('measured_psig',MEAS,2),('computed_psig',COMP,3)): a.plot(s,c[k],color=col,lw=2,solid_joinstyle='round',zorder=z,label={'m':'measured card','c':'computed, nothing tuned'}[k[0]])
        for w,mk in (('cutoff','cut-off'),('release','release')):
            p=c['p'][w]; a.plot([p['stroke']]*2,[p['measured'],p['computed']],'o',ms=4.5,mfc='white',mec=INK,mew=1,zorder=4); a.annotate(f"{mk} {p['measured']:.0f} / {p['computed']:.0f}",(p['stroke'],max(p['measured'],p['computed'])),xytext=(7,5),textcoords='offset points',color=INK,fontsize=8)
        a.set_title(NAME[c['end']],loc='left',fontsize=9.5,color=INK); a.text(0,1.0,f"mean {c['mep']['measured']:.0f} / {c['mep']['computed']:.0f} psi ({c['mep']['error_pct']:+.0f} %)",transform=a.transAxes,va='top',fontsize=8,color=DIM)
        a.set_xlim(0,100); a.set_ylim(0,top*1.16); a.grid(color=GRID,lw=.8); a.set_axisbelow(True); a.tick_params(colors=DIM,length=0); a.set_xlabel('stroke from this end, %',color=DIM)
        for q in a.spines.values(): q.set_visible(False)
    ax[0][0].set_ylabel('gauge pressure, psi',color=DIM); h,l=ax[0][0].get_legend_handles_labels(); fig.legend(h,l,loc='upper right',ncol=2,frameon=False,fontsize=8.5,bbox_to_anchor=(.995,.995))
    c=L[0]; fig.suptitle(f"{eng} {'test ' if test[0].isdigit() else ''}{test}: {c['rpm']} rpm, cut-off {c['cutoff_pct']} %"+(' (steam state assumed)' if c['assumed_inputs'] else ''),x=.012,y=.985,ha='left',fontsize=11,color=INK)
    fig.text(.012,.012,'figures: measured / computed',fontsize=8,color=DIM); fig.tight_layout(rect=(0,.02,1,.93)); fig.savefig(f"{H}/cards/{eng}_{re.sub('[^0-9a-z]+','_',test)}.svg",facecolor='white',metadata={'Date':None}); plt.close(fig)
print(len(runs),'plots')
