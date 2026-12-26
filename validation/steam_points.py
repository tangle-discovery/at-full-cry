# Writes IAPWS-95 points from CoolProp for steam_check.mjs. Only needed once.
from CoolProp.CoolProp import PropsSI as P; import json
json.dump([[p,T,1/P('D','P',p*1e5,'T',T,'Water'),P('H','P',p*1e5,'T',T,'Water')] for p in (1.05,2,4,8,12,15) for T in (P('T','P',p*1e5,'Q',1,'Water')+d for d in (3,40,90,140))],open('validation/data/steam_points.json','w'))
