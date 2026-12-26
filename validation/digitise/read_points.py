"""Snap seeds to markers/curves in the rectified charts and write the CSV + overlays. usage: read_points.py L1s_1917 figs_L1s seeds_L1s 'source line'"""
import sys,importlib,json,os,csv,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from detect import ncc
out,fm,sm,src=sys.argv[1:5]; F=importlib.import_module(fm).F; s=importlib.import_module(sm)
O=os.path.expanduser('~/src/img/rec/fig/'); rows=[]; bad=[]
for k,f in F.items():
    im=np.array(Image.open(O+fm+'_'+k+'.png')).astype(float); I=1-im/255; H,W=im.shape; info=json.load(open(O+fm+'_'+k+'.json'))
    x0,x1=f['xr'];y0,y1=f['yr']; X=lambda p:x0+p*(x1-x0)/(W-1); Y=lambda p:y1-p*(y1-y0)/(H-1); ux,uy=(x1-x0)/(W-1),(y1-y0)/(H-1)
    c=Image.fromarray(im.astype('uint8')).convert('RGB'); d=ImageDraw.Draw(c); xn,xu,yu=s.U[k]; cache={}
    for n,(kind,r,L) in s.M.get(k,{}).items():
        for (a,b) in L:
            sc=0; px,py=a,b
            if kind!='x':
                if kind not in cache: cache[kind]=ncc(I,kind,r)
                C=cache[kind]; q=5; ya,xa=max(b-q,0),max(a-q,0); w=C[ya:b+q+1,xa:a+q+1]; j,i=np.unravel_index(w.argmax(),w.shape); sc=w.max()
                if sc>.35: px,py=xa+i,ya+j
                else: bad.append((k,n,a,b,round(float(sc),2)))
            e=1.5 if sc>.5 else 3 if sc>.35 else 5      # px, one-sigma judgement
            rows.append(['L1s' if 'L1s' in out else getattr(s,'ENG','E6s'),k,'point',n,xn,X(px),xu,Y(py),yu,np.hypot(e*ux,info['grid_sd_x']),np.hypot(e*uy,info['grid_sd_y'])])
            if ':' in n: rows[-1][0],rows[-1][3]=n.split(':')
            d.line((px-9,py,px+9,py),fill=(255,0,0),width=2); d.line((px,py-9,px,py+9),fill=(255,0,0),width=2)
    from scipy.ndimage import map_coordinates
    G=gaussian_filter(I,2.2)
    for n,L in s.C.get(k,{}).items():
        xs=np.array([p[0] for p in L],float); ys=np.array([p[1] for p in L],float); m=np.gradient(ys,xs); q=[]
        for a,b,g_ in zip(xs,ys,m):
            t_=np.array([1,g_])/np.hypot(1,g_); nn=np.array([-t_[1],t_[0]]); al=np.arange(-24,25,2.); zz=np.arange(-12,12.5,.5)
            px=a+al[:,None]*t_[0]+zz*nn[0]; py=b+al[:,None]*t_[1]+zz*nn[1]; ok=((px>=0)&(px<W)).all(1)
            pr=np.mean(np.minimum(map_coordinates(G,[py[ok],px[ok]],order=1,mode='nearest'),.75),0)*(1-.012*abs(zz)); z=zz[pr.argmax()] if ok.any() and pr.max()>.3 and 0<pr.argmax()<len(zz)-1 else 0
            if a<=2 or a>=W-2: z=0
            a2,b2=a+z*nn[0],b+z*nn[1]; q.append((a2,b2)); sl=abs(g_)
            rows.append(['L1s' if 'L1s' in out else getattr(s,'ENG','E6s'),k,'curve',n,xn,X(a2),xu,Y(b2),yu,np.hypot(1.5*ux,info['grid_sd_x']),np.hypot(2.5*np.hypot(1,sl)*uy,info['grid_sd_y'])])
            if ':' in n: rows[-1][0],rows[-1][3]=n.split(':')
        d.line(q,fill=(0,150,0),width=2); [d.ellipse((a-5,b-5,a+5,b+5),outline=(0,0,255),width=2) for a,b in q]
    c.save(O+out+'_'+k+'_check.png')
g=lambda v:'%.4g'%v if abs(v)<1000 else '%.0f'%v
with open('../data/'+out+'.csv','w') as fh:
    fh.write('# MEASURED from a published chart. '+src+'\n# kind: point = plotted test marker, curve = node read on the printed curve. x_err,y_err: one-sigma reading error (marker centring + gridline fit), not the test error.\n')
    w=csv.writer(fh); w.writerow('engine figure kind series x_name x x_unit y y_unit x_err y_err'.split())
    for r in rows: w.writerow([g(v) if isinstance(v,(float,np.floating)) else v for v in r])
print(len(rows),'rows; low score:',bad)
