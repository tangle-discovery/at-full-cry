#!/usr/bin/env python3
"""Run the strength scripts and gather analysis/results.json.
  collect.py          run everything, write results.json
  collect.py --check  run everything to a scratch list and fail if any stored headline has moved by more than 1 % (Monte Carlo 5 %)
  add --quick to leave out the two finite element scripts (their stored rows stay)"""
import json, os, subprocess, sys, time
H=os.path.dirname(os.path.abspath(__file__)); RUN=['rods','hammer','adhesion','boiler','running_gear','rods_fe','crown_fe','valvegear_report','../tolerances/stack']
quick='--quick' in sys.argv; check='--check' in sys.argv
if quick: RUN=[r for r in RUN if not r.endswith('_fe')]
old={r['id']:r for r in json.load(open(H+'/results.json'))['results']} if check else {}
res=[]
if subprocess.run(['node',H+'/torque_input.mjs']+(['--check'] if check else []),stdout=None if check else subprocess.DEVNULL).returncode: sys.exit('torque input failed or is stale')
def one(s): t=time.time(); return s,subprocess.run([sys.executable,os.path.join(H,s+'.py')],capture_output=True,text=True),time.time()-t
from concurrent.futures import ThreadPoolExecutor          # each script writes only its own out/ file and reads nobody else's
with ThreadPoolExecutor(int(os.environ.get('FIT_JOBS',4))) as ex: done=list(ex.map(one,RUN))
for s,p,t in done:
    print(f'{s:22s} {t:6.1f} s','ok' if p.returncode==0 else 'FAILED\n'+p.stderr[-1500:])
    if p.returncode: sys.exit(1)
    res+=json.load(open(H+'/out/'+os.path.basename(s)+'.json'))['results']
if check:
    bad=0
    for r in res:
        o=old.get(r['id']); tol=.05 if '.mc_' in r['id'] else .01
        if o is None: print('new, not stored:',r['id']); bad+=1; continue
        a,b=r['value'],o['value']
        if a!=a and b!=b: continue
        if not abs(a-b)<=tol*max(abs(b),1e-3): print(f"DRIFT {r['id']}: stored {b:.6g}, now {a:.6g} {r['unit']}"); bad+=1
    print(len(res),'checked,',bad,'moved'); sys.exit(bad>0)
if quick:          # the two finite element scripts were not run: their rows stay as they were stored, in their places
    new={r['id']:r for r in res}; keep=json.load(open(H+'/results.json'))['results']; res=[new.pop(r['id'],r) for r in keep]+list(new.values())
json.dump(dict(_note='Every number: value, unit, tag, script, inputs. error_pct is ours against the published figure. Rebuild: python analysis/collect.py',results=res),open(H+'/results.json','w'),indent=1); print(len(res),'results')
