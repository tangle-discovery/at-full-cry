from kit import *
import time; t=time.time()
S=Sub('test'); S.kit(globe(1.),[P(0,0,0)]); S.kit(cock(),[P(10,0,0)]); S.kit(clip(1.),[P(20,0,0)]); S.kit(oilcup(),[P(24,0,0)]); S.kit(washout(),[P(28,0,0)]); S.kit(union(1.),[P(32,0,0)]); S.bolts('b',1.,[P(36,0,0)],2); S.studs('s',1.,[P(40,0,0)]); S.add('castle','steel',castle(1.),P(44,0,0)); S.add('cotter','steel',cotter(),P(47,0,0)); S.add('rivet','steel',rivet(.875),P(50,0,0)); S.add('coil','steel',coil(5,1,6,9),P(56,0,0)); S.add('t','gold',text('PENNSYLVANIA 1737',8,.1),P(100,0,0)); S.add('pipe','copper',pipe([(0,0,0),(10,0,0),(10,0,10),(10,8,10)],1.5),P(0,0,20)); S.add('box','cast',box(4,3,2),P(20,0,20)); S.add('fl','cast',flange(9,3,1,6,7),P(30,0,20)); S.add('bar','steel',ext(bar((0,0),(12,2),2,1),1,'y',[(0,0,2),(12,2,1)]),P(40,0,20)); S.add('dome','steel',dome(6,2),P(60,0,20)); S.add('chain','steel',chainlink(),chain((70,0,20),(90,0,20)))
S.add('rounded','steel',ext(outline([(0,0),(8,0),(8,4),(0,4)],1),1,'x',c=.1),P(94,0,20))
S.save(); print(time.time()-t)
for p in S.p:
    m=M(m3.Mesh(vert_properties=p['V'],tri_verts=p['F'].astype(np.uint32))); print(p['name'],p['mat'],round(m.volume(),2),[round(v,2) for v in m.bounding_box()],m.status()==m3.Error.NoError)
