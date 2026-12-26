#!/usr/bin/env python3
"""physics/steam.mjs against IAPWS-95 (CoolProp): saturation temperature, 0.7 to 25 bar, then volume and enthalpy of superheated steam up to 16 bar. Exits 1 if Tsat is out by more than 0.5 K or volume by more than 2.5 %."""
import json, os, subprocess, sys
import CoolProp.CoolProp as C
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
js="const S=await import(process.argv[1]);const o={t:[],s:[]};for(const p of [.7,1,2,4,7,10,12,14,15,16,18,20,25]){const T=S.Tsat(p*1e5);o.t.push([p,T]);for(const d of [10,60,120,200])o.s.push([p,T+d,S.vOf(p*1e5,T+d),S.hOf(p*1e5,T+d)]);}console.log(JSON.stringify(o));"
o=json.loads(subprocess.run(['node','--input-type=module','-e',js,R+'/physics/steam.mjs'],capture_output=True,text=True,check=True).stdout); worst=0; wv=0; wh=0
for p,t in o['t']:
    e=t-C.PropsSI('T','P',p*1e5,'Q',1,'Water'); worst=max(worst,abs(e)); print(f"{p:5.1f} bar  Tsat {t:.2f} K  error {e:+.2f} K")
for p,T,v,h in o['s']:
    if p>16 or T<C.PropsSI('T','P',p*1e5,'Q',1,'Water')+.5: continue
    wv=max(wv,abs(v*C.PropsSI('D','P',p*1e5,'T',T,'Water')-1)); wh=max(wh,abs(h-C.PropsSI('H','P',p*1e5,'T',T,'Water')))
print(f"worst: Tsat {worst:.2f} K, volume {100*wv:.2f} %, enthalpy {wh/1e3:.1f} kJ/kg"); sys.exit(worst>.5 or wv>.025)
