"""Shared constants, dimensions from machine.json, and the results writer. Units: inch, pound force, psi, second."""
import json, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); OUT=os.path.join(HERE,'out'); os.makedirs(OUT,exist_ok=True)
M=json.load(open(os.path.join(ROOT,'machine.json')))
g=386.09; RHO=0.2836; E_STEEL=29.5e6; NU=0.29
P=M['boiler']['pressure']; BORE=M['cylinder']['bore']; ROD=M['cylinder']['rod_d']; TAIL=M['cylinder']['tail_rod_d']
R=M['rods']['crank_r']; L=M['rods']['main_len']; LS=M['rods']['side_len']; KN=M['rods']['knuckle_from_main']; RW=M['wheels']['driver_d']/2
AP=np.pi/4*BORE**2; A_F=AP-np.pi/4*TAIL**2; A_B=AP-np.pi/4*ROD**2
W=dict(piston=520.,xhd=480.,comb=11.,rod_front=365.,rod_back=565.,rod_total=930.,side_front=136.,side_back=162.5,side_main=534.5) # published, RAG Mar 1915 p111 Table VI
RECIP=W['piston']+W['xhd']+W['comb']+W['rod_front']
STATIC=M['weights']['on_drivers']/6
CZ=1.0  # cylinder centreline above the driving axle, in (E6s print Feb 1914 p68, Mikado truck print July 1914 p347)
om=lambda mph: mph*17.6/RW
def save(name,results,data=None):
    """results: list of dict(id,value,unit,tag,inputs,note,[published]). Published values are outside checks: error is computed here."""
    for r in results:
        r['value']=float(r['value']); r['script']=f'analysis/{name}.py' if '/' not in name else name
        if r.get('published'): r['error_pct']=round(100*(r['value']/r['published']-1),2)
    json.dump(dict(results=results,data=data),open(os.path.join(OUT,os.path.basename(name).replace('.py','')+'.json'),'w'),indent=1,default=float)
    for r in results: print(f"{r['id']:46s} {r['value']:12.4g} {r['unit']:10s} {r['tag']:9s} {('pub %g (%+.1f%%)'%(r['published'],r['error_pct'])) if r.get('published') else ''}")
