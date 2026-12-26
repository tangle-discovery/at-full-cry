"""Right-cylinder indicator cards of E6s No. 51 (Bulletin 27, Figs 24 and 26) read from the page scans.
Nodes were placed by eye on the enlarged page; between nodes each point is moved to the centre of the nearest printed line within 8 px.
Scale: printed 200 lb tick and zero line; stroke = extreme width of the two loops. -> data/E6s_cards.csv, checks/E6s_cards.png"""
import numpy as np,os,csv
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator as PC
D=os.path.expanduser('~/src/img/rec/mm/')
C=[
('d275','(no number) 60 rpm',60,14.0,82,'','','','',1173.3,795,1318,416,711,
 dict(cf=[(797,415),(808,430),(815,423),(890,416),(960,420),(1010,418),(1050,420),(1070,430),(1140,428),(1205,434),(1240,452),(1265,475),(1280,550),(1302,655)],
  hf=[(1312,440),(1305,422),(1200,421),(1050,418),(1010,420),(990,429),(885,428),(850,455),(833,490),(820,530),(808,600),(800,650)],
  cb=[(1304,672),(1300,692),(1270,706),(1190,706),(1040,698),(930,703),(830,697),(808,675),(798,640)],
  hb=[(799,655),(808,682),(830,697),(930,703),(1040,698),(1190,705),(1275,703),(1300,660),(1312,610)])),
('d275','(no number) 120 rpm',120,28.1,63,'','','','',1876.2,803,1326,922,1216,
 dict(cf=[(806,965),(822,941),(885,937),(1000,943),(1053,953),(1095,975),(1130,1005),(1215,1055),(1258,1105),(1293,1160),(1320,1192)],
  hf=[(1323,960),(1318,945),(1260,938),(1130,945),(1053,953),(1000,975),(983,1002),(885,1055),(845,1105),(815,1155),(804,1170)],
  cb=[(1318,1193),(1290,1203),(1230,1206),(1050,1205),(890,1210),(850,1180),(812,1155),(806,1100)],
  hb=[(805,1172),(830,1192),(870,1199),(950,1205),(1050,1203),(1200,1205),(1250,1195),(1293,1160),(1320,1120),(1325,1060)])),
('d275','3847',120,28.1,35,38.1,205.9,199.7,4.6,1256.9,808,1321,1413,1706,
 dict(cf=[(809,1440),(816,1425),(876,1421),(890,1432),(940,1450),(990,1492),(1010,1520),(1072,1567),(1120,1595),(1170,1618),(1210,1650),(1260,1674),(1319,1698)],
  hf=[(1319,1440),(1312,1421),(1265,1430),(1200,1455),(1150,1495),(1110,1543),(1072,1567),(1000,1600),(910,1643),(852,1675),(811,1698)],
  cb=[(1318,1701),(1100,1700),(950,1702),(885,1692),(852,1675),(825,1650),(815,1610),(809,1530)],
  hb=[(812,1700),(950,1702),(1100,1700),(1190,1695),(1230,1685),(1260,1674),(1290,1640),(1318,1605),(1320,1530)])),
('d277','3842',280,65.6,35,43.1,205.6,195.4,5.9,2209.3,680,1216,437,733,
 dict(cf=[(683,490),(690,464),(708,454),(730,463),(760,490),(800,520),(860,548),(895,570),(922,600),(955,618),(1000,640),(1060,660),(1130,686),(1170,697),(1212,712)],
  hf=[(1214,480),(1200,468),(1180,474),(1150,490),(1115,525),(1060,560),(1000,583),(955,618),(900,645),(840,660),(755,690),(700,705),(683,712)],
  cb=[(1210,714),(1180,718),(1060,722),(950,718),(860,716),(800,706),(755,690),(720,660),(694,615),(683,545)],
  hb=[(684,714),(700,718),(850,718),(960,716),(1080,710),(1138,690),(1185,655),(1205,610),(1213,545)])),
('d277','3838',320,75.0,35,41.5,206.0,195.0,11.4,2357.2,678,1217,947,1246,
 dict(cf=[(680,1000),(684,990),(725,991),(760,1010),(810,1041),(860,1068),(900,1097),(953,1133),(1000,1155),(1060,1172),(1130,1198),(1180,1215),(1214,1226)],
  hf=[(1216,984),(1200,995),(1150,1016),(1100,1048),(1060,1070),(1000,1103),(953,1133),(900,1160),(840,1178),(755,1200),(700,1218),(680,1226)],
  cb=[(1214,1227),(1180,1229),(1060,1228),(950,1226),(850,1223),(800,1218),(755,1200),(715,1165),(692,1130),(683,1060)],
  hb=[(680,1227),(700,1231),(850,1229),(960,1226),(1080,1220),(1132,1198),(1160,1170),(1190,1120),(1207,1085),(1213,1030)])),
('d277','3843',360,84.4,35,42.1,195.4,185.0,8.3,2252.7,680,1224,1456,1752,
 dict(cf=[(683,1470),(688,1492),(740,1515),(760,1530),(850,1570),(905,1603),(957,1640),(1000,1660),(1060,1677),(1125,1697),(1180,1714),(1221,1728)],
  hf=[(1218,1468),(1203,1512),(1180,1525),(1100,1565),(1050,1596),(957,1640),(900,1660),(850,1680),(800,1690),(760,1700),(684,1727)],
  cb=[(1222,1733),(1150,1731),(1060,1730),(985,1728),(900,1720),(800,1708),(760,1700),(725,1665),(705,1610),(688,1560),(684,1510)],
  hb=[(684,1730),(720,1732),(850,1731),(985,1728),(1060,1717),(1125,1697),(1165,1670),(1195,1620),(1208,1560),(1214,1500)]))]
def runs(c):
    d=np.flatnonzero(np.diff(np.r_[0,c.astype(int),0])); return [(a,b-1) for a,b in zip(d[::2],d[1::2])]
rows=[];tiles=[];sm=[]
for f,t,rpm,mph,cn,ca,pb,pbr,pe,ihp,x0,x1,y2,y0,N in C:
    rgb=Image.open(D+f+'.png').convert('RGB'); bw=np.array(rgb.convert('L'))<128; dr=ImageDraw.Draw(rgb); L=x1-x0; w=6; g={}; res=[]
    for k,n in N.items():
        n=sorted(n); x=np.array([a for a,b in n],float); y=np.array([b for a,b in n],float); xs=np.arange(x[0],x[-1]+1); g0=PC(x,y)(xs); Y=g0.copy()
        for i,(a,p) in enumerate(zip(xs,g0)):
            sl=abs(np.gradient(g0)[i]) if len(g0)>2 else 0
            if sl>2.5: continue                              # near-vertical: keep the node line
            best=None
            for u,v in runs(bw[int(p)-16:int(p)+17,int(a)]):
                u+=int(p)-16; v+=int(p)-16; h=w*np.hypot(1,sl)/2; c=(u+v)/2 if v-u<3.2*h else min(max(p,u+h),v-h)
                if best is None or abs(c-p)<abs(best-p): best=c
            if best is not None and abs(best-p)<=8: Y[i]=best; res.append(best-p)
        Y=np.convolve(np.pad(Y,2,'edge'),np.ones(5)/5,'valid'); g[k]=(xs,Y)
        dr.line(list(zip(xs,Y)),fill=(230,0,0) if k[0]=='c' else (0,90,255),width=2)
    psi=lambda y:(y0-y)*200/(y0-y2); m=[]
    s=np.r_[1,np.arange(2,99,2),99]
    for e in 'ch':
        X=x0+s/100*L if e=='c' else x1-s/100*L
        F=psi(np.interp(X,*g[e+'f'])); B=psi(np.interp(X,*g[e+'b'])); m.append(np.trapezoid(F-B,s)/98)
        for a,b,c in zip(s,F,B): rows.append([t,rpm,mph,cn,ca,pb,pbr,pe,'crank' if e=='c' else 'head',a,'%.1f'%b,'%.1f'%c])
    q=ihp*33000/(4*.975*np.pi/4*23.5**2*26/12*rpm); sm.append(f'{t}: card mep {np.mean(m):.1f} (crank {m[0]:.1f}, head {m[1]:.1f}) psi against {q:.1f} from the printed ihp'); print(sm[-1])
    tiles.append(rgb.crop((x0-90,y2-40,x1+40,y0+30)))
W=max(a.width for a in tiles);H=max(a.height for a in tiles); s=Image.new('RGB',(W*2,H*3),'white')
for i,a in enumerate(tiles): s.paste(a,((i//3)*W,(i%3)*H))
s.save('checks/E6s_cards.png')
with open('../data/E6s_cards.csv','w') as fh:
    fh.write("# MEASURED from published indicator cards. E6s No. 51, right cylinder, PRR Bulletin 27 Figs 24 and 26, in 1915 Master Mechanics proceedings pp 229 and 231; https://archive.org/details/reportproceedin32unkngoog/page/n275 and /n277\n# stroke_pct from that end's own dead centre; gauge pressure above the printed zero line. forward = admission and expansion, back = exhaust and compression, at the same piston position. The first and last 2 per cent are near-vertical lines and are weak. Reading error about 3 psi and 1 % of stroke. These are one cylinder's cards; printed ihp is the mean of both cylinders over the run.\n")
    for a in sm: fh.write('# check, '+a+'\n')
    w=csv.writer(fh); w.writerow('test rpm mph cutoff_nominal_pct cutoff_actual_pct boiler_psig branch_pipe_psig exhaust_passage_psig end stroke_pct forward_psig back_psig'.split()); w.writerows(rows)
