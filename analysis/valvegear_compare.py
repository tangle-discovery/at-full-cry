#!/usr/bin/env python3
"""Two valve gear codes, same published sizes and the same reading of the foot: physics/valvegear.mjs (lead) against analysis/valvegear_check.py (independent).
The sizes are shared, so this tests the solving and not the sizes."""
import subprocess, json, os, numpy as np
import valvegear_check as v
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lead(cuts):
    js="import {Gear} from './physics/valvegear.mjs'; const g=new Gear(); const o=[]; for(const c of %s){const a=c==='full'?g.armFor(g.G.uMax):g.armForCutoff(c); o.push({c,f:g.events(a,'f',1440),b:g.events(a,'b',1440)});} console.log(JSON.stringify({G:g.G,o}))"%json.dumps(cuts)
    return json.loads(subprocess.run(['node','--input-type=module','-e',js],cwd=R,capture_output=True,text=True,check=True).stdout)
def ours(G,cuts):
    z=v.events(G,v.travel_arm(G))['zero']; return [v.events(G,v.arm_for(G,c,z),1440,z) for c in cuts]
if __name__=='__main__':
    cuts=[60,50,40,30,25]; L=lead(cuts); g=L['G']; print({k:g[k] for k in('trX','trZ','valveZ','valveX')}); print(list(L['o'][0]['f'].items()))
    A=ours(v.printed(v.G0),cuts)
    json.dump(dict(cuts=cuts,lead=L['o'],ours=A),open(R+'/analysis/out/valvegear_compare.json','w'))
    for i,c in enumerate(cuts):
        for e,k in(('front','f'),('back','b')):
            w=lambda d:' '.join(f"{n[:4]} {d.get(n,float('nan')):6.2f}" for n in('cutoff','release','compression'))
            print(c,e,'| lead:',w(L['o'][i][k]),'| ours:',w(A[i][e]))
