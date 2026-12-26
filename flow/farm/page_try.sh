# the reducer for the page tried on the wrong setting of the void coarse run (old slopes, old smokebox): taken for both settings, made_up true, never shown
import numpy as np,json
for s in 'wr': d=np.load('$BIG/e40_'+s+'/series.npz'); print(s,json.loads(str(d['info'])).get('note'),d['ser'][-1,1])" 2>&1 | grep -v Warp
python to_page.py results/page $BIG/e40_w $BIG/e40_w $BIG/c40n.npz ${TURN:-2} 2>&1 | grep -v Warp; ls -la results/page
