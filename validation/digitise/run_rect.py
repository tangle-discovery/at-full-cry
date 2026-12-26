import sys,importlib,json,os
from rectify import rectify
from PIL import Image
F=importlib.import_module(sys.argv[1]).F; O=os.path.expanduser('~/src/img/rec/fig/')
for k,f in F.items():
    R,i=rectify(f); Image.fromarray(R).save(O+sys.argv[1]+'_'+k+'.png'); json.dump(i,open(O+sys.argv[1]+'_'+k+'.json','w')); print(k,{a:(round(b,4) if isinstance(b,float) else b) for a,b in i.items()})
