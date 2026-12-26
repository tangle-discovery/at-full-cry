# what my running jobs have reached; prints no computer names
date; ls -t flow/results | head -12 | tr '\n' ' '; echo; python3 - <<'P'
import json,glob,os
for f in sorted(glob.glob('flow/results/gas_sleeve*')+glob.glob('flow/results/gas_ejector*')):
    r=json.load(open(f)); print(f.split('gas_')[1],r['cells'],'cells',r.get('seconds'),'s',[(round(p['drop_psi'],1),round(p['C'],3),round(p['C_test'],3),round(p['miss'],3),'wob',round(p['wobble'],2),'tr',round(p['trend'],3),'bal',round(p['imbalance'],3)) for p in r['points']] if 'points' in r else {k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items() if k in ('Wn','Wn_test','miss_entrained','halves','swing','p_rms_in','p_rms_share_of_depth')})
P
for d in flowrun ~/flowrun; do for c in $(ls -td $d/{tg,ej,sl,sv}*/ 2>/dev/null | head -9); do echo "$c $(grep -ah '^Time = ' $c/log.*Foam 2>/dev/null | tail -1) $(grep -ah '^ExecutionTime' $c/log.*Foam 2>/dev/null | tail -1)"; done; done; ps -eo etime,time,args | grep -E "flow/|gas3d|val_gas|engine3d" | grep -v grep | cut -c1-110 | sort | uniq | head -20
for n in 8 16 32; do l=flow/geom/s$n/log.r; [ -f $l ] && echo "scale $n: $(grep -c '^Time = ' $l) steps, $(grep '^ExecutionTime' $l | sed -n 50p) | $(grep '^ExecutionTime' $l | tail -1) | $(grep '^Time = ' $l | tail -1)"; done
ls -d /tmp/slide* flow/geom/slide* flowrun/slide* 2>/dev/null | head; for c in flowrun/slide_*12*; do echo "$c $(grep -ah '^Time = ' $c/log.*Foam | tail -1) $(grep -ah '^ExecutionTime' $c/log.*Foam | tail -1)"; done
python3 - <<'P'
import glob
try:
    import numpy as np
    for f in glob.glob('flowrun/try_*/series.npz'): z=np.load(f); print(f,'deg',z['ser'][-1][1],'cells',z['cells'])
except Exception as e: print(e)
P
