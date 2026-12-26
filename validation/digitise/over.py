import sys,numpy as np,json,os
from PIL import Image,ImageDraw
from detect import find
O=os.path.expanduser('~/src/img/rec/fig/'); k,kind,r,th=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
im=np.array(Image.open(O+k+'.png')); L=find(im,kind,r,th); c=Image.fromarray(im).convert('RGB'); d=ImageDraw.Draw(c)
for i,(x,y,s) in enumerate(L): d.ellipse((x-4,y-4,x+4,y+4),fill=(255,0,0)); d.text((x+9,y-16),str(i),fill=(0,0,255),font_size=20)
c.save(O+k+'_ov.png'); print(k,len(L),[(i,x,y,round(s,2)) for i,(x,y,s) in enumerate(L)])
