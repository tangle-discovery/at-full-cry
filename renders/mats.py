# Materials at true scale for the K4s pictures (Blender 4.2, Cycles node trees). World metres throughout.
# No glitter: every mark finer than about two pixels is faded out with distance, and the reflection is carried by a smooth coat.
# Marks on metal live in each piece's own coordinates, shifted by a number of its own, so that no two copies are alike; dust, soot and water streaks live in the engine's.
# The scene calls dress(mesh, piece, vertices, faces, materials) once for each mesh: it picks the material by name, finds the axis of the lathe and sets the edge radius.
import bpy, math, re, os, atexit, hashlib, pickle, numpy as np
class N:
    """A small node-tree writer: methods return sockets."""
    # fine bump fades out where it would be smaller than about two pixels: the view layer carries 'fade' = (picture width/900)*(lens/40), set for every picture by shot.py
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.out=s.t.nodes.new('ShaderNodeOutputMaterial')
        g=s.n('NewGeometry'); s.p=g.outputs['Position']
        if N.RIDE:                              # in a film the marks stay on the moving engine: place in the engine as she was built, from the piece's own coordinates and its place at rest (ex, ey, ez, eo)
            q=s.n('CombineXYZ'); o_=s.n('TexCoord').outputs['Object']; A=lambda n: s.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs['Vector']
            for i,k in enumerate(('ex','ey','ez')): s.t.links.new(s.put(s.n('VectorMath',operation='DOT_PRODUCT'),_0=A(k),_1=o_).outputs['Value'],q.inputs[i])
            s.p=s.put(s.n('VectorMath',operation='ADD'),_0=q.outputs[0],_1=A('eo')).outputs[0]
        s.nrm=g.outputs['Normal']; s.co=s.p; s.dist=s.n('CameraData').outputs['View Distance']
    def n(s,k,**p):
        q=s.t.nodes.new('ShaderNode'+k)
        for a,v in p.items(): setattr(q,a,v)
        return q
    def put(s,q,**k):
        for a,v in k.items():
            i=q.inputs[int(a[1:])] if a[0]=='_' and a[1:].isdigit() else q.inputs[a.replace('_',' ')]
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,i)
            else: i.default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and i.type=='RGBA' else v
        return q
    def noise(s,scale,detail=4,rough=.55,stretch=None,co=None,dist=0.):
        co=co or s.co
        if stretch: m=s.n('Mapping'); s.put(m,Vector=co,Scale=stretch); co=m.outputs[0]
        return s.put(s.n('TexNoise'),Vector=co,Scale=float(scale),Detail=float(detail),Roughness=rough,Distortion=dist).outputs[0]
    def ramp(s,v,a,b,lo=0.,hi=1.): return s.put(s.n('MapRange',interpolation_type='SMOOTHSTEP'),Value=v,From_Min=a,From_Max=b,To_Min=lo,To_Max=hi).outputs[0]
    def math(s,op,a,b=0.):
        q=s.n('Math',operation=op); s.put(q,_0=a,_1=b); return q.outputs[0]
    def mul(s,a,b): return s.math('MULTIPLY',a,b)
    def add(s,a,b): return s.math('ADD',a,b)
    def inv(s,a): return s.math('SUBTRACT',1.,a)
    def big(s,a,b): return s.math('MAXIMUM',a,b)
    def mix(s,f,a,b,blend='MIX'): q=s.n('Mix',data_type='RGBA',blend_type=blend); s.put(q,_0=f,_6=a,_7=b); return q.outputs[2]
    def fmix(s,f,a,b): q=s.n('Mix',data_type='FLOAT'); s.put(q,_0=f,_2=a,_3=b); return q.outputs[0]
    def xyz(s,v): return s.put(s.n('SeparateXYZ'),Vector=v).outputs
    RIDE=TELL=False
    LIFT=0.                                       # metres added to every height: pieces laid out on a clean floor carry no road dust
    def z(s): q=s.xyz(s.p)[2]; return s.add(q,s.LIFT) if s.LIFT else q
    def up(s): return s.xyz(s.nrm)[2]
    def bevel(s,k=1.,samples=3):
        a=s.n('Attribute',attribute_type='OBJECT',attribute_name='bev'); r=s.mul(s.big(a.outputs['Fac'],.0008),k)
        return s.put(s.n('Bevel',samples=samples),Radius=r).outputs[0]
    def bump(s,h,dist,strength=1.,nrm=None,scale=None):
        if scale: strength=s.mul(s.fade(scale),strength)
        return s.put(s.n('Bump'),Height=h,Distance=dist,Strength=strength,**({'Normal':nrm} if nrm else {})).outputs[0]
    def crevice(s,d=.05,a=.92,b=.45): return s.ramp(s.put(s.n('AmbientOcclusion',samples=2),Distance=d).outputs['AO'],a,b)
    def low(s,a=1.7,b=.05): return s.mul(s.mul(s.math('POWER',s.ramp(s.z(),a,b),1.5),s.ramp(s.noise(24,6,.66),.22,.74,.35,1.)),.62)      # road dust, thicker near the rail, finer than a hand
    def grain(s):
        "coordinate of the tool marks: rings round the axis of a turned piece, strokes along a milled one (axo, axd, rv are found from the solid in scene.py)"
        A=lambda n,o='Vector': s.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs[o]; V=lambda op,a,b=None,o=0,**k: s.put(s.n('VectorMath',operation=op),**({'_0':a} if b is None else {'_0':a,'_1':b}),**k).outputs[o]
        ax=A('axd'); rel=V('SUBTRACT',s.n('TexCoord').outputs['Object'],A('axo')); hh=V('DOT_PRODUCT',rel,ax,'Value'); al=V('SCALE',ax,Scale=hh); rad=V('SUBTRACT',rel,al); rr=V('LENGTH',rad,None,'Value'); w=s.add(hh,s.mul(rr,1.37)); fl=V('ADD',rad,V('SCALE',al,Scale=.03)); return w,fl,A('rv','Fac')
    def tool(s,scale):
        w,fl,rv=s.grain(); a=s.put(s.n('TexNoise',noise_dimensions='1D'),W=w,Scale=float(scale),Detail=2.).outputs[0]; b=s.put(s.n('TexNoise'),Vector=fl,Scale=float(scale),Detail=2.).outputs[0]; return s.fmix(rv,b,a)
    def shade(s,q): s.t.links.new(q.outputs[0],s.out.inputs[0]); return s.m
    def bsdf(s,**k): return s.shade(s.put(s.n('BsdfPrincipled'),**k))
    def air(s,q,col=(.60,.655,.72),k=900.,start=30.,power=1.):
        f=s.inv(s.math('POWER',2.71828,s.mul(s.big(s.math('SUBTRACT',s.dist,start),0.),-1./k))); e=s.put(s.n('Emission'),Color=col,Strength=power); m=s.n('MixShader'); s.put(m,_0=f); s.t.links.new(q.outputs[0],m.inputs[1]); s.t.links.new(e.outputs[0],m.inputs[2]); return s.shade(m)
    # ---- a piece's own coordinates, edges and corners
    def own(s):
        "object coordinates in metres, shifted by a random amount for each copy"
        r=s.rnd=s.n('ObjectInfo').outputs['Random']; q=s.n('CombineXYZ'); s.put(q,_0=s.mul(r,37.),_1=s.mul(r,61.),_2=s.mul(r,23.)); s.co=s.put(s.n('VectorMath',operation='ADD'),_0=s.n('TexCoord').outputs['Object'],_1=q.outputs[0]).outputs[0]; return s.co
    def edges(s,k=1.,reach=.045,samples=3):
        "rounded normal, how deep in a corner (1 = deep), how far on a worn edge (1 = on the edge)"
        b=s.bevel(k,samples); ao=s.put(s.n('AmbientOcclusion',samples=2),Distance=reach).outputs['AO']; d=s.inv(s.put(s.n('VectorMath',operation='DOT_PRODUCT'),_0=b,_1=s.nrm).outputs['Value']); rag=s.add(ao,s.mul(s.math('SUBTRACT',s.noise(48,4,.62),.5),.42)); return b,s.ramp(rag,.88,.42),s.mul(s.ramp(d,.010,.16),s.ramp(ao,.50,.82))
    def fade(s,scale): f=s.n('Attribute',attribute_type='VIEW_LAYER',attribute_name='fade').outputs['Fac']; return s.ramp(s.math('DIVIDE',s.mul(s.dist,float(scale)),s.big(f,.01)),240.,620.,1.,0.)
    def dusty(s,fine):
        "road dust, 0 to 1: a thin even film that thickens toward the rail, and what lies on ledges"
        up=s.up(); z=s.z(); return s.big(s.mul(s.mul(s.ramp(z,1.7,.05),s.ramp(up,-.5,.6,.35,1.)),s.mul(s.ramp(fine,.30,.72,.08,.52),s.ramp(z,.95,.25,1.,1.75))),s.mul(s.mul(s.ramp(up,.72,.985),s.ramp(z,3.6,1.2,.25,1.)),s.ramp(fine,.30,.62,.20,.75)))
    def along(s,q,k=.45):
        "highlight drawn out across the tool marks (turned: round the axis; planed or rolled: lengthwise)"
        A=lambda n,o='Vector': s.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs[o]; V=lambda op,a,b,o=0: s.put(s.n('VectorMath',operation=op),_0=a,_1=b).outputs[o]
        tc=s.n('TexCoord'); ax=A('axd'); rv=A('rv','Fac'); ring=V('CROSS_PRODUCT',ax,V('SUBTRACT',tc.outputs['Object'],A('axo'))); ring=s.put(s.n('VectorMath',operation='NORMALIZE'),_0=ring).outputs[0]; t=s.n('Mix',data_type='VECTOR'); s.put(t,_0=rv,_4=ax,_5=ring); t=V('ADD',t.outputs[1],(.013,.021,.017)); a=V('CROSS_PRODUCT',t,tc.outputs['Normal']); w=s.put(s.n('VectorMath',operation='LENGTH'),_0=a).outputs['Value']
        w=s.ramp(w,.25,.6); vt=s.n('VectorTransform',vector_type='VECTOR',convert_from='OBJECT',convert_to='WORLD'); s.put(vt,_0=t); s.put(q,Tangent=s.put(s.n('VectorMath',operation='NORMALIZE'),_0=vt.outputs[0]).outputs[0],Anisotropic=s.mul(w,k)); q.inputs['Anisotropic Rotation'].default_value=.25; return q
    def _at(s,n,o='Vector'): return s.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs[o]
    def _v(s,op,a,b=None,o=0,**k): return s.put(s.n('VectorMath',operation=op),**({'_0':a} if b is None else {'_0':a,'_1':b}),**k).outputs[o]
    def cast_skin(s,nrm):
        """what the sand mould leaves, on pieces that were cast (cst=1, from the notes): sand grain, a slow unevenness, and the parting line, a thin low ridge
        round the piece where the two halves of the mould met, chipped off here and there by the fettler"""
        on=s._at('cst','Fac'); rel=s._v('SUBTRACT',s.n('TexCoord').outputs['Object'],s._at('pto')); h=s._v('DOT_PRODUCT',rel,s._at('ptd'),'Value'); w=s.mul(s.math('SUBTRACT',s.noise(9,3,.5),.5),.0035); flat=s.math('ABSOLUTE',s._v('DOT_PRODUCT',s.n('TexCoord').outputs['Normal'],s._at('ptd'),'Value'))
        line=s.mul(s.mul(s.ramp(s.math('ABSOLUTE',s.add(h,w)),.0030,.0012),s.ramp(flat,.75,.45)),s.ramp(s.noise(16,4,.6),.40,.52)); g=s.add(s.mul(s.noise(300,3,.65),.30),s.mul(s.noise(75,4,.6),.70))
        n=s.bump(line,.0016,on,nrm); q=s.n('Bump'); s.put(q,Height=g,Distance=.0011,Strength=s.mul(on,s.mul(s.fade(110),.85)),Normal=n); return q.outputs[0]
    def thread(s,nrm):
        "screw thread, cut from the free end of a bolt or stud and running out in the shank: thr pitch, tzr radius of the shank, tzm middle, tzh half length, tzl length of the thread, all in metres"
        A=lambda n:s._at(n,'Fac'); ax=s._at('axd'); rel=s._v('SUBTRACT',s.n('TexCoord').outputs['Object'],s._at('axo')); h=s._v('DOT_PRODUCT',rel,ax,'Value'); rad=s._v('SUBTRACT',rel,s._v('SCALE',ax,Scale=h)); r=s._v('LENGTH',rad,None,'Value'); u=s._at('axu'); v=s._v('CROSS_PRODUCT',ax,u)
        a=s.math('ARCTAN2',s._v('DOT_PRODUCT',rad,v,'Value'),s._v('DOT_PRODUCT',rad,u,'Value')); p=s.big(A('thr'),.0005); ph=s.add(s.math('DIVIDE',h,p),s.mul(a,.159155)); tri=s.mul(s.math('PINGPONG',s.add(ph,500.),.5),2.); side=s.ramp(s.math('ABSOLUTE',s.math('SUBTRACT',s.math('DIVIDE',r,s.big(A('tzr'),.001)),1.)),.10,.05); out=s.math('ABSOLUTE',s.math('SUBTRACT',h,A('tzm')))
        run=s.math('DIVIDE',s.math('SUBTRACT',out,s.math('SUBTRACT',A('tzh'),A('tzl'))),s.mul(p,2.5)); run=s.ramp(run,0.,1.); q=s.n('Bump'); s.put(q,Height=tri,Distance=s.mul(p,.55),Strength=s.mul(s.mul(side,run),s.mul(s.ramp(A('thr'),.0004,.0006),s.fade(900))),Normal=nrm); return q.outputs[0]
    def tone(s,a,b): "a grey between a and b, one for each copy"; q=s.n('CombineColor'); v=s.ramp(s.rnd,0.,1.,a,b); s.put(q,_0=v,_1=v,_2=v); return q.outputs[0]

DUST=(.076,.0695,.0610); GREASE=(.0085,.0066,.0050)
def paint(name,col,coat=1.,coat_rough=.035,rough=.40,wave=.0013,streaks=.6,dust=.8,grime=.8,soot=.6,chips=.5,high=(2.6,3.9),runs=0.,dead=.5,weep=0.,flung=0.,grub=.35,film_=(.0150,.0122,.0096)):
    """Varnished paint in service: a clear coat over a dark ground that mirrors sky and woods; each sheet waves a little; a thin film of road dust, heavier toward the rail and on ledges; soot blown back from the stack; paler water runs; a little bare metal and rust where an edge was knocked."""
    s=N(name); s.own(); b,crev,edge=s.edges(1.,.05); x,y,z=s.xyz(s.p)[:3]; up=s.up(); fine=s.noise(26,6,.62); side=s.ramp(s.math('ABSOLUTE',up),.97,.75); run=s.noise(1.,4,.55,stretch=(26,26,.9),co=s.p)
    pale=s.mul(s.mul(s.ramp(run,.58,.76),side),.30*streaks); dark=s.mul(s.mul(s.ramp(run,.46,.33),side),.80*streaks); d=s.mul(s.dusty(fine),dust); crev=s.mul(crev,grime)
    blown=s.mul(s.mul(s.ramp(up,.05,.95),s.mul(s.ramp(z,*high),s.ramp(x,-15.,4.5,.35,1.))),s.mul(s.ramp(s.noise(1.,5,.6,stretch=(1.1,20,20),co=s.p),.28,.68,.45,1.),soot))
    c=s.mix(dark,col,tuple(v*.45 for v in col)); c=s.mix(s.mul(pale,.45),c,(.115,.113,.102)); c=s.mix(s.mul(blown,.85),c,(.0095,.009,.0085)); c=s.mix(s.mul(crev,.9),c,GREASE); c=s.mix(s.mul(d,.62),c,DUST)
    if runs: ol=s.mul(s.mul(s.ramp(s.noise(1.,4,.6,stretch=(19,19,.55),co=s.p),.53,.64),s.ramp(s.noise(1.,3,.5,stretch=(5,5,2.),co=s.p),.40,.62)),s.mul(side,runs)); c=s.mix(s.mul(ol,.85),c,(.0075,.0058,.0042)); low=s.mul(s.ramp(z,1.40,.50),s.ramp(s.add(s.mul(fine,.6),s.mul(run,.4)),.36,.62,.20,.70)); c=s.mix(s.mul(low,.66),c,DUST); d=s.big(d,low)
    grb=s.mul(s.ramp(s.add(s.add(s.mul(s.noise(1.5,7,.70,co=s.p),.50),s.mul(run,.28)),s.mul(fine,.22)),.43,.62,.06,1.),grub); c=s.mix(s.mul(grb,.80),c,s.mix(s.ramp(fine,.35,.65),tuple(v*.55 for v in film_),film_))
    ooz=0.
    if weep or flung:
        import wear; li,wa,ol_=wear.ask(s,up); brk=s.ramp(fine,.26,.58,.35,1.)
        if weep: li=s.mul(s.mul(li,brk),weep); wa=s.mul(wa,weep); c=s.mix(s.mul(wa,.60),c,(.0105,.0088,.0072)); c=s.mix(s.mul(li,.80),c,(.27,.262,.238)); ooz=s.big(li,s.mul(wa,.6))
        if flung: fl=s.mul(ol_,flung); c=s.mix(s.mul(fl,.85),c,GREASE)
    chip=s.mul(edge,s.ramp(s.noise(85,4,.65),.52,.62)); c=s.mix(s.mul(chip,chips),c,(.050,.028,.017)); patch=s.mul(s.ramp(s.add(s.mul(s.noise(2.3,7,.70),.7),s.mul(run,.3)),.47,.64),dead); film=s.math('MINIMUM',s.big(s.big(s.big(s.big(s.mul(crev,.55),s.mul(patch,.8)),s.mul(blown,.8)),s.big(d,pale)),s.big(ooz,s.mul(grb,.85))),1.); c=s.mix(s.mul(patch,.30),c,(.022,.0212,.0200))
    n=s.cast_skin(s.bump(s.noise(3.4,1,.4),wave,1.,b)); return s.bsdf(Base_Color=c,Roughness=s.add(s.mul(film,.35),rough),Coat_Weight=s.mul(s.mul(s.inv(s.mul(film,.88)),s.inv(chip)),coat),Coat_Roughness=s.add(s.add(coat_rough,s.mul(s.noise(110,3,.6),.02)),s.mul(film,.30)),Normal=n,Coat_Normal=n,Specular_IOR_Level=s.fmix(film,.35,.12))
def wheel(name,col=(.0046,.0092,.0068),primer=(.105,.040,.024)):
    """Painted wheel centre in service: gloss worn dull, oil flung outward from hub and crank pin in long radial streaks, brake dust stuck in it and thickest at the rim, primer and iron showing where rim and spoke edges are knocked. The pattern turns with the wheel."""
    s=N(name); s.own(); b,crev,edge=s.edges(1.4,.07); A=lambda n,o='Vector': s.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs[o]; ax=A('axd'); R=A('rv','Fac'); V=lambda op,a,b=None,o=0,**k: s.put(s.n('VectorMath',operation=op),**({'_0':a} if b is None else {'_0':a,'_1':b}),**k).outputs[o]
    rel=V('SUBTRACT',s.n('TexCoord').outputs['Object'],A('axo')); rad=V('SUBTRACT',rel,V('SCALE',ax,Scale=V('DOT_PRODUCT',rel,ax,'Value'))); r=s.math('DIVIDE',V('LENGTH',rad,None,'Value'),s.big(R,.05)); ray=V('ADD',V('NORMALIZE',rad),V('SCALE',ax,Scale=s.add(s.mul(r,.5),s.mul(s.rnd,9.))))
    s1=s.noise(7.,5,.66,co=ray); s2=s.noise(26.,4,.62,co=ray); fine=s.noise(34,6,.66); m=s.noise(30,4,.55); oil=s.mul(s.ramp(s.add(s.mul(s1,.65),s.mul(s2,.35)),.49,.60),s.ramp(r,1.02,.30,.45,1.)); d=s.mul(s.ramp(r,.22,.95,.30,.95),s.ramp(s.add(s.mul(fine,.5),s.mul(s2,.5)),.34,.62,.22,1.)); d=s.mul(d,s.fmix(oil,1.,.18))
    c=s.mix(s.ramp(m,.3,.7),col,tuple(v*1.35 for v in col)); import wear; fl=wear.ask(s,s.up())[2]; oil=s.big(oil,s.mul(fl,.9)); up_=s.mul(s.ramp(s.up(),.35,.9),s.ramp(fine,.30,.55)); c=s.mix(s.mul(up_,.45),c,(.050,.040,.030)); c=s.mix(s.mul(d,.92),c,s.mix(s.ramp(s.add(s.mul(s1,.6),s.mul(fine,.4)),.38,.60),(.0125,.0078,.0050),(.0440,.0285,.0185))); c=s.mix(s.mul(s.mul(s.ramp(s.noise(19,7,.72),.54,.70),s.ramp(r,.50,.95)),.60),c,(.050,.0270,.0165)); c=s.mix(s.mul(oil,.86),c,(.0085,.0068,.0052)); c=s.mix(s.mul(crev,.80),c,GREASE); k=s.noise(70,5,.68); chip=s.mul(edge,s.ramp(k,.44,.54)); c=s.mix(chip,c,s.mix(s.ramp(k,.55,.62),primer,(.115,.100,.088)))
    # grease leaves the pin: long rays outward over boss, spokes and counterweight, thick near the pin, broken into drops farther out; dust sticks along their edges
    rp=V('SUBTRACT',s.n('TexCoord').outputs['Object'],A('pin')); rp=V('SUBTRACT',rp,V('SCALE',ax,Scale=V('DOT_PRODUCT',rp,ax,'Value'))); far=V('LENGTH',rp,None,'Value'); on=A('pin','Fac'); dirn=V('ADD',V('NORMALIZE',rp),V('SCALE',ax,Scale=s.add(s.mul(far,.35),s.mul(s.rnd,7.)))); k1=s.noise(5.5,3,.6,co=dirn); k2=s.noise(17.,4,.62,co=V('ADD',V('NORMALIZE',rp),V('SCALE',ax,Scale=s.mul(far,2.2)))); q=s.add(s.mul(k1,.55),s.mul(k2,.45)); reach_=s.ramp(far,.12,.85); th=s.add(.40,s.mul(reach_,.13)); ray=s.ramp(s.math('SUBTRACT',q,th),0.,.045); ray=s.mul(ray,s.ramp(far,1.15,.55)); pool=s.ramp(s.add(far,s.mul(s.math('SUBTRACT',fine,.5),.10)),.235,.165); ray=s.mul(s.big(ray,pool),s.math('GREATER_THAN',V('LENGTH',A('pin'),None,'Value'),.001)); rim=s.mul(s.ramp(s.math('SUBTRACT',q,th),-.05,-.005),s.ramp(far,1.2,.4))
    c=s.mix(s.mul(rim,.45),c,(.030,.0255,.020)); c=s.mix(s.mul(ray,.90),c,s.mix(fine,(.0065,.0050,.0038),(.017,.0130,.0095))); oil=s.big(oil,ray)
    n=s.cast_skin(s.bump(m,.0013,.6,b,30)); return s.bsdf(Base_Color=c,Roughness=s.add(s.fmix(oil,.46,.30),s.mul(d,.30)),Coat_Weight=s.mul(s.mul(s.inv(s.mul(d,.96)),s.inv(chip)),.55),Coat_Roughness=s.fmix(oil,.16,.09),Normal=n,Coat_Normal=n,Specular_IOR_Level=s.fmix(s.big(oil,s.inv(s.ramp(d,.10,.55))),.07,.38))
def oily(name,col=(.0135,.0133,.0136),sand=.00055,rough=.40,oil=.75,dust=.85,scale=420,rust=.30,metal=0.,worn=(.060,.050,.043),lump=.0016):
    """Black iron: the skin the foundry or the hammer left (fine sand grain, slow unevenness under it) below old black paint soaked with oil. One dark tone; the changes are in the shine. Corners packed with grease, edges rubbed to brown iron."""
    s=N(name); s.own(); b,crev,edge=s.edges(1.6,.055); g=s.noise(scale,3,.62); m=s.noise(38,4,.55); w=s.noise(11,5,.62); wet=s.mul(s.ramp(w,.36,.62),oil); d=s.mul(s.dusty(s.noise(30,6,.66)),dust)
    import wear; wet=s.big(wet,wear.ask(s,s.up())[2])
    c=s.mix(s.ramp(m,.3,.7),tuple(v*.85 for v in col),tuple(v*1.25 for v in col)); c=s.mix(s.mul(wet,.45),c,(.0075,.0068,.0062)); r_=s.mul(s.ramp(s.noise(19,7,.74),.585,.70),rust); c=s.mix(r_,c,(.052,.026,.0145)); c=s.mix(d,c,DUST); c=s.mix(s.mul(crev,.85),c,GREASE); e=s.mul(edge,s.ramp(s.noise(60,4,.6),.36,.60)); c=s.mix(s.mul(e,.75),c,worn)
    r=s.add(s.fmix(wet,s.add(s.mul(m,.16),rough-.04),.25),s.add(s.mul(d,.35),s.mul(r_,.25))); n=s.bump(m,lump,.6,b,38); n=s.thread(s.cast_skin(s.bump(g,sand,.75,n,scale)))
    return s.bsdf(Base_Color=c,Roughness=r,Metallic=s.big(s.mul(e,.7),metal),Normal=n,Coat_Weight=s.mul(s.mul(s.add(wet,.22),s.inv(d)),.75),Coat_Roughness=s.fmix(wet,.22,.09),Coat_Normal=s.bump(m,lump*.7,.5,b,38),Specular_IOR_Level=.42)
def metal(name,col,rough=.24,film=.6,grime=.9,marks=1.,bright=None,patina=None,pat=.0,rust=0.,dust=.55,aniso=.5,tint=(.93,.80,.58),scale=900,runs=0.,reach=.045,black=.30,solid=1.,flutes=0.):
    """Bare metal that is oiled and wiped: tool marks from the piece's own axis at three sizes, a thin brown oil film lying in smears along them, black grease in the corners, edges rubbed bright. patina: the colour it goes where nobody rubs it, over the share pat of it."""
    s=N(name); s.own(); b,crev,edge=s.edges(1.,reach); bright=bright or tuple(min(1,v*1.35) for v in col); edge=s.mul(edge,s.ramp(s.add(s.mul(s.noise(7.,5,.66),.6),s.mul(s.noise(55,4,.62),.4)),.44,.58,.06,1.)); t1=s.tool(scale); t2=s.tool(scale/5); t3=s.tool(scale/26); sm=s.noise(12,6,.62); oil=s.mul(s.ramp(s.add(s.mul(sm,.7),s.mul(t3,.3)),.40,.64),film); d=s.mul(s.dusty(s.noise(30,6,.66)),dust)
    c=s.mix(s.ramp(t3,.30,.70),tuple(v*(1-.13*marks) for v in col),col); c=s.mix(s.mul(s.ramp(t2,.50,.72),.10*marks),c,bright); c=s.mix(1.,c,s.tone(.86,1.08),'MULTIPLY')
    pt=0.
    if patina: pt=s.mul(s.ramp(s.add(s.mul(s.noise(16,6,.66),.45),s.mul(s.noise(5.,5,.6),.55)),.58-.42*pat,.90-.42*pat),s.inv(s.mul(edge,.9))); c=s.mix(s.mul(pt,.92),c,patina)
    c=s.mix(s.mul(oil,black),c,tuple(v*.45 for v in col) if black<.5 else (.016,.0115,.0075)); c=s.mix(s.mul(edge,.8),c,bright)
    if runs: ru=s.mul(s.ramp(s.noise(1.,3,.55,stretch=(34,34,2.2)),.64,.70),runs); c=s.mix(s.mul(ru,.75),c,(.060,.040,.022)); oil=s.big(oil,ru)
    if rust: rr=s.mul(s.ramp(s.noise(26,6,.7),.56,.68),rust); c=s.mix(rr,c,(.075,.036,.019))
    old=0.
    if flutes:                                  # a wiper reaches the flats; in the flute lies old oil with dust in it, thickest at the root, thin where a rag went through; round the pins it is wet
        import wear; fl=1. if flutes>1 else s.ramp(s.n('Attribute',attribute_type='GEOMETRY',attribute_name='flute').outputs['Fac'],.005,.012); rag=s.ramp(s.add(s.mul(sm,.55),s.mul(s.noise(1.,4,.6,stretch=(5,40,60)),.45)),.50,.76,1.,.86); old=s.mul(s.mul(fl,rag),min(flutes,1.)); drop=s.mul(wear.ask(s,s.up())[2],.8); old=s.big(old,drop); c=s.mix(s.mul(old,.98),c,s.mix(s.ramp(s.noise(34,5,.66),.42,.72),(.0052,.0040,.0030),(.0135,.0106,.0080)))
    g=s.math('MINIMUM',s.big(s.big(s.mul(crev,grime),old),s.big(d,s.mul(rr,.8) if rust else 0.)),1.); c=s.mix(s.mul(crev,grime),c,GREASE); c=s.mix(s.mul(d,s.inv(s.mul(old,.7))) if flutes else d,c,DUST)
    r=s.add(s.add(s.add(rough,s.mul(s.math('SUBTRACT',sm,.5),.30)),s.mul(s.math('SUBTRACT',s.add(t2,t3),1.),.16*marks)),s.add(s.mul(g,.20),s.mul(oil,.05))); 
    if patina: r=s.add(r,s.mul(pt,.14))
    r=s.math('SUBTRACT',r,s.mul(edge,rough*.25)); n=s.bump(t2,.00005*marks,.6,b,scale/5); n=s.thread(s.bump(t1,.000022*marks,.6,n,scale)); q=s.put(s.n('BsdfPrincipled'),Base_Color=c,Metallic=s.mul(s.mul(s.inv(s.mul(g,.9)),s.inv(old)) if flutes else s.inv(s.mul(g,.9)),solid),**({'Specular_IOR_Level':s.fmix(old,.5,.14)} if flutes else {}),Roughness=s.add(r,s.mul(old,.16)) if flutes else r,Normal=n,Coat_Weight=s.mul(s.mul(s.big(oil,s.mul(crev,.6)),s.inv(s.big(d,s.mul(old,.9)) if flutes else d)),.65),Coat_Roughness=.085,Coat_Tint=tint,Coat_Normal=b)
    if aniso: s.along(q,aniso)
    return s.shade(q)
def wheel_line():
    "the thin pale circle at the tyre joint and round the hub: plain in the photograph of No. 1737 in Engineering, 4 August 1916, p. 98, and on a sister in the number of 15 September, p. 256. Both are black and white, and a bright turned edge would look the same: that it is paint, and a grey white, is assumed. In service it is half gone under dirt and grease"
    s=N('wheel line, pale, dirty'); s.own(); a=s.noise(11,6,.68); f=s.noise(70,5,.68); g=s.ramp(s.add(s.mul(a,.65),s.mul(f,.35)),.40,.58); c=s.mix(g,(.105,.098,.088),(.0165,.0135,.0105)); return s.bsdf(Base_Color=c,Roughness=.55,Normal=s.bevel())
def cab_iron(name='cab iron under oil and coal dust',col=(.0105,.0103,.0104),bare=0.):
    """What nobody polishes in the cab: black paint under a film of oil that has caught coal dust. Shiny where a rag or hot oil went, dead black where dust lies, on every ledge and more toward the floor; brown runs below fittings."""
    s=N(name); s.own(); b,crev,edge=s.edges(1.2,.05); x,y,z=s.xyz(s.p)[:3]; up=s.up(); a=s.noise(4.2,6,.64,co=s.p); f=s.noise(38,6,.7,co=s.p); g=s.noise(210,3,.7); side=s.ramp(s.math('ABSOLUTE',up),.95,.7); run=s.mul(s.ramp(s.noise(1.,5,.6,stretch=(30,30,1.3),co=s.p),.55,.68),side); wet=s.ramp(a,.46,.62); dust=s.math('MINIMUM',s.add(s.mul(s.ramp(up,.30,.9),s.ramp(f,.25,.55,.45,1.)),s.mul(s.ramp(z,3.4,2.1,.10,.75),s.ramp(f,.36,.66))),1.)
    c=s.mix(s.ramp(f,.3,.7),tuple(v*.8 for v in col),tuple(v*1.35 for v in col)); c=s.mix(s.mul(run,.6),c,(.026,.0165,.0095)); c=s.mix(s.mul(wet,.35),c,(.0085,.0068,.0052)); c=s.mix(s.mul(dust,.85),c,s.mix(s.ramp(g,.55,.75),(.0125,.0118,.0112),(.050,.047,.044))); c=s.mix(s.mul(crev,.85),c,(.0055,.0046,.0040)); c=s.mix(s.mul(edge,s.ramp(f,.45,.6,.1,.7)),c,(.070,.062,.055)); r=s.add(s.fmix(wet,.60,.46),s.add(s.mul(f,.14),s.mul(dust,.22)))
    return s.bsdf(Base_Color=c,Roughness=r,Normal=s.bump(g,.00022,s.mul(dust,.9),s.bump(f,.0007,.5,b,38),210),Coat_Weight=s.mul(s.mul(s.big(s.mul(wet,.5),run),s.inv(dust)),.28),Coat_Roughness=.28,Specular_IOR_Level=.30)
def cab_floor():
    "the deck: plate trodden to a dull shine where the men stand, coal dust and small coal ground in everywhere else, wet patches where the hose was"
    s=N('cab floor, coal dust trodden in'); s.own(); b,crev,edge=s.edges(1.); x,y,z=s.xyz(s.p)[:3]; a=s.noise(3.2,6,.66,co=s.p); f=s.noise(60,6,.72,co=s.p); g=s.noise(260,3,.7,co=s.p); path=s.mul(s.ramp(s.math('ABSOLUTE',y),.62,.18),s.ramp(a,.36,.58)); wet=s.ramp(s.noise(1.7,5,.6,co=s.p),.56,.66); du=s.mul(s.inv(s.mul(path,.85)),s.ramp(f,.24,.56,.35,1.)); c=s.mix(s.ramp(f,.35,.7),(.085,.079,.072),(.17,.160,.148)); c=s.mix(s.mul(du,.95),c,s.mix(s.ramp(g,.58,.74),(.0105,.0100,.0096),(.045,.042,.040))); c=s.mix(s.mul(wet,.5),c,(.0085,.0080,.0078)); return s.bsdf(Base_Color=c,Metallic=s.mul(s.inv(du),.8),Roughness=s.fmix(wet,s.add(.36,s.mul(du,.45)),.16),Normal=s.bump(g,.0009,s.mul(du,.9),b,260))
def handled(name,bare=.55,paint_=(.0088,.0086,.0088)):
    "black paint worn through where hands or boots go: bright on the corners and in patches, brown at the border of the paint, dull black where nobody reaches"
    s=N(name); s.own(); b,crev,edge=s.edges(1.6,.04); a=s.noise(5.5,5,.62); f=s.noise(48,6,.7); w=s.ramp(s.add(s.add(s.mul(a,.72),s.mul(f,.28)),s.mul(edge,.22)),.72-.35*bare,.78-.35*bare); w=s.mul(w,s.inv(s.mul(crev,.9))); bord=s.mul(s.ramp(w,.02,.4),s.ramp(w,.98,.5)); d=s.mul(s.dusty(f),.6); c=s.mix(w,paint_,(.235,.226,.212)); c=s.mix(s.mul(bord,.8),c,(.055,.034,.022)); c=s.mix(s.mul(crev,.8),c,GREASE); c=s.mix(s.mul(d,s.inv(s.mul(w,.7))),c,DUST)
    return s.bsdf(Base_Color=c,Metallic=s.mul(w,.92),Roughness=s.fmix(w,.36,s.add(.24,s.mul(f,.16))),Normal=s.bump(w,.00012,.7,b),Coat_Weight=s.mul(s.inv(w),.5),Coat_Roughness=.12)
def leather():
    "seat leather: near black in the folds, brown and rubbed pale on the crown and along the welt, fine cracks across, coal dust in them"
    s=N('leather, sat on'); s.own(); b,crev,edge=s.edges(2.,.05); a=s.noise(9,6,.66); f=s.noise(60,6,.7); v=s.n('TexVoronoi',feature='DISTANCE_TO_EDGE'); s.put(v,Vector=s.co,Scale=170.); ck=s.mul(s.ramp(v.outputs['Distance'],.10,.015),s.ramp(a,.38,.62)); up=s.ramp(s.up(),.55,.97); sat=s.mul(up,s.ramp(a,.33,.62)); c=s.mix(a,(.018,.0095,.0065),(.034,.017,.0105)); c=s.mix(s.mul(sat,.65),c,(.082,.047,.030)); c=s.mix(s.mul(edge,.7),c,(.135,.088,.058)); c=s.mix(s.mul(ck,.75),c,(.0085,.0065,.0055)); c=s.mix(s.mul(crev,.85),c,(.008,.0065,.0055)); cd=s.mul(s.ramp(f,.40,.62),s.ramp(s.noise(3.,5,.65,co=s.p),.34,.60,.25,1.)); c=s.mix(s.mul(cd,.72),c,(.0145,.0135,.0128)); f=s.big(f,s.mul(cd,.9))
    return s.bsdf(Base_Color=c,Roughness=s.add(s.fmix(sat,.52,.36),s.mul(f,.18)),Normal=s.bump(ck,.0004,-.8,s.bump(a,.0035,.6,s.bump(f,.0006,.5,b,60))),Specular_IOR_Level=.42)
def matt(name,col,col2,rough=.8,scale=14,bump=.002,own=True,**k):
    s=N(name); own and s.own(); a=s.noise(scale,7,.68); f=s.noise(scale*9,3,.6); b,crev,edge=s.edges(1.5); c=s.mix(s.ramp(a,.3,.7),col,col2); c=s.mix(s.mul(crev,.6),c,tuple(v*.3 for v in col)); return s.bsdf(Base_Color=c,Roughness=rough,Normal=s.bump(f,bump*.35,.7,s.bump(a,bump,.7,b,scale*3),scale*9),**k)
def plain(name,**k): s=N(name); return s.bsdf(Normal=s.bevel(),**k)
def smokebox():
    """graphite and oil brushed on hot plate, a season old: satin in one place and dead in the next, the brush seen in it; rain has run down it and left pale and brown runs under
    every seam and fitting; bare grey-brown where it runs hottest, along the top and round the steam pipe; soot on what lies flat"""
    s=N('smokebox graphite'); s.own(); b,crev,edge=s.edges(1.,.05); z=s.z(); up=s.up(); side=s.ramp(s.math('ABSOLUTE',up),.985,.80); a=s.noise(24,7,.68); big=s.noise(2.1,7,.68,co=s.p); br=s.noise(1.,4,.65,stretch=(120,120,8)); run=s.noise(1.,6,.62,stretch=(34,34,1.1),co=s.p); fine=s.noise(1.,4,.6,stretch=(110,110,3.),co=s.p); hot=s.mul(s.ramp(z,2.7,4.1),s.ramp(big,.30,.62,.35,1.))
    c=s.mix(s.ramp(a,.30,.70),(.0165,.0160,.0155),(.0290,.0280,.0268)); c=s.mix(s.ramp(big,.42,.60),c,(.0095,.0090,.0086)); c=s.mix(s.mul(hot,.45),c,(.052,.045,.039)); c=s.mix(s.mul(s.ramp(br,.52,.74),.22),c,(.050,.048,.045))
    dark=s.mul(s.mul(s.ramp(run,.46,.33),side),.75); pale=s.mul(s.mul(s.ramp(run,.57,.70),side),s.ramp(fine,.35,.60)); c=s.mix(dark,c,(.0125,.0118,.0112)); c=s.mix(s.mul(pale,.40),c,(.105,.097,.085)); rr=s.mul(s.mul(s.ramp(s.noise(1.,6,.68,stretch=(22,22,1.6),co=s.p),.56,.72),side),s.ramp(big,.62,.40)); c=s.mix(s.mul(rr,.55),c,(.075,.041,.024))
    ru=s.mul(s.ramp(s.noise(17,7,.72),.60,.72),s.ramp(z,3.7,2.1,.10,.65)); c=s.mix(ru,c,(.056,.030,.018)); st=s.mul(s.ramp(up,.35,.95),.70); c=s.mix(st,c,(.0135,.0128,.012)); c=s.mix(s.mul(crev,.85),c,(.0085,.0070,.0058)); d=s.mul(s.dusty(a),.55); c=s.mix(d,c,DUST); c=s.mix(s.mul(edge,.6),c,(.13,.122,.112))
    dead=s.math('MINIMUM',s.big(s.big(s.big(ru,d),s.big(st,crev)),s.big(s.mul(pale,.8),s.mul(rr,.8))),1.); n=s.bump(a,.0008,.6,b,30); n=s.cast_skin(s.bump(s.noise(330,2,.6),.00016,.6,n,330)); return s.bsdf(Base_Color=c,Metallic=s.mul(s.inv(dead),.26),Roughness=s.add(s.add(s.add(.38,s.mul(big,.26)),s.mul(br,.10)),s.mul(dead,.24)),Specular_IOR_Level=.40,Normal=n)
def rusted(name,col=(.0145,.0125,.0110),rust=(.050,.0265,.0155),much=.30,wear=.6,sand=.0006):
    "iron nobody paints any more: brown-black with old paint and oil, rust where edges rub, in runs down the sides and in thin patches, grey metal on the faces that touch"
    s=N(name); s.own(); b,crev,edge=s.edges(1.5,.05); a=s.noise(24,7,.68); f=s.noise(380,3,.62); side=s.ramp(s.math('ABSOLUTE',s.up()),.97,.7); run=s.mul(s.ramp(s.noise(1.,5,.6,stretch=(46,46,2.4),co=s.p),.52,.70),side); q=s.ramp(s.noise(15,7,.72),.62-.3*much,.86-.3*much); m=s.math('MINIMUM',s.big(s.big(s.mul(run,.75),s.mul(q,.8)),s.mul(edge,.9)),1.)
    c=s.mix(s.ramp(a,.32,.68),tuple(v*.8 for v in col),tuple(v*1.3 for v in col)); c=s.mix(s.mul(m,.85),c,s.mix(a,tuple(v*.6 for v in rust),rust)); c=s.mix(s.mul(crev,.88),c,GREASE); d=s.mul(s.dusty(a),.8); c=s.mix(d,c,DUST); w=s.mul(s.mul(edge,s.ramp(a,.40,.60)),wear); c=s.mix(w,c,(.15,.140,.128))
    return s.bsdf(Base_Color=c,Metallic=s.mul(w,.9),Roughness=s.fmix(w,s.add(.46,s.mul(m,.26)),.36),Normal=s.bump(f,sand,.8,s.bump(a,.0014,.7,b,24),380),Specular_IOR_Level=.38)
def flute(V,F):
    "for a rod or link: how far each corner lies below the outer face at the same place along it, metres (0 on the flats, the depth of the flute in the flute). Thickness is across, y. The outer face is taken from the edges, every 2 cm, since a long flat has corners only at its ends; an eye thicker than the rod does not make a flute of the rod"
    e=np.ptp(V,axis=0); a=0 if e[0]>e[2] else 2; y=V[:,1]-(V[:,1].max()+V[:,1].min())/2; x=V[:,a]; out=np.zeros(len(V)); E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0); x0=x.min(); n=int(np.ptp(x)/.02)+2; ks=np.maximum(2,(np.abs(x[E[:,0]]-x[E[:,1]])/.01).astype(int)+2); w=np.repeat(np.arange(len(E)),ks); t=(np.arange(len(w))-np.repeat(np.cumsum(ks)-ks,ks))/(np.repeat(ks,ks)-1); X=x[E[w,0]]*(1-t)+x[E[w,1]]*t; Y=y[E[w,0]]*(1-t)+y[E[w,1]]*t; b=((X-x0)/.02).astype(int); at=((x-x0)/.02).astype(int)
    for side in (-1,1):
        top=np.zeros(n); np.maximum.at(top,b,Y*side); pad=np.pad(top,2,mode='edge'); top=np.maximum.reduce([pad[q:q+n] for q in range(5)]); top=np.minimum(top,np.median(top)); k=y*side>0; out[k]=np.maximum(0.,top[at[k]]-y[k]*side)
    return out
def tread(V,o,d):
    """Where a tyre is run bright, read from its own profile (o a point on the axle, d its direction, metres): radius of the tread, and from where to where along the axle. With a flange: from the root of the flange to an inch short of the outer edge. A plain tyre, as on the middle drivers, has no flange to be rubbed and shines over nearly its whole width."""
    h=(V-o)@d; r=np.linalg.norm(V-o-h[:,None]*d,axis=1); lo,hi=h.min(),h.max(); n=max(6,int((hi-lo)/.0127)); b=np.clip(((h-lo)/(hi-lo)*n).astype(int),0,n-1); at=np.array([r[b==k].max() if (b==k).any() else np.nan for k in range(n)]); top=np.nanmax(at); at=np.interp(np.arange(n),np.flatnonzero(~np.isnan(at)),at[~np.isnan(at)]); base=np.median(at[at>top-.05]); w=(hi-lo)/n
    if top-base<.010: return float(base),lo+.008,hi-.008,False
    k=int(np.argmax(at)); first=k<n/2; root=[q for q in range(n) if at[q]>base+.006]; return (float(base),lo+(max(root)+1)*w,hi-.0254,True) if first else (float(base),lo+.0254,lo+min(root)*w,True)
def tyre():
    "a tyre: its sides rolled steel gone brown-black with road dirt and shoe dust, a thin rubbed line at the corner; its tread run bright by the rail as far as tread() found it, fine lines round it, a brown border"
    s=N('tyre'); s.own(); b,crev,edge=s.edges(1.); a=s.noise(28,6,.66); t=s.tool(160); c=s.mix(s.ramp(a,.3,.7),(.0115,.0098,.0086),(.0225,.0185,.0155)); c=s.mix(s.mul(s.ramp(s.noise(15,6,.7),.58,.72),.4),c,(.060,.033,.020)); c=s.mix(s.mul(crev,.8),c,GREASE); c=s.mix(s.mul(edge,.8),c,(.24,.232,.22))
    rel=s._v('SUBTRACT',s.n('TexCoord').outputs['Object'],s._at('axo')); h=s._v('DOT_PRODUCT',rel,s._at('axd'),'Value'); out=s._v('LENGTH',s._v('SUBTRACT',rel,s._v('SCALE',s._at('axd'),Scale=h)),None,'Value'); face=s.ramp(s.math('ABSOLUTE',s._v('DOT_PRODUCT',s.n('TexCoord').outputs['Normal'],s._at('axd'),'Value')),.35,.18); T=s._at('trd'); q=s.xyz(T); wob=s.mul(s.math('SUBTRACT',a,.5),.006); in_=s.mul(s.ramp(s.math('SUBTRACT',s.add(h,wob),q[1]),-.003,.003),s.ramp(s.math('SUBTRACT',q[2],s.add(h,wob)),-.003,.003)); run=s.mul(s.mul(face,in_),s.mul(s.ramp(s.math('SUBTRACT',out,q[0]),-.012,-.006),s.ramp(q[0],.05,.10))); bord=s.mul(s.mul(run,s.inv(run)),4.)
    side=s.inv(face); bd=s.mul(side,s.ramp(s.add(s.mul(a,.65),s.mul(s.noise(5,4,.6),.35)),.32,.60,.35,1.)); c=s.mix(s.mul(bd,.80),c,s.mix(a,(.0145,.0094,.0064),(.0330,.0218,.0146))); gr=s.mul(s.ramp(s.noise(9.,4,.62),.58,.68),side); c=s.mix(s.mul(gr,.75),c,GREASE); c=s.mix(run,c,s.mix(t,(.36,.35,.335),(.47,.46,.445))); c=s.mix(s.mul(bord,.7),c,(.060,.036,.022)); return s.bsdf(Base_Color=c,Metallic=s.big(s.mul(edge,.8),s.mul(run,.96)),Roughness=s.fmix(run,s.fmix(edge,s.add(.50,s.mul(t,.16)),.32),s.add(.20,s.mul(t,.12))),Specular_IOR_Level=s.fmix(s.big(bd,.2),.42,.08),Normal=s.bump(t,.0001,.6,b,160))
def ember(power=14.,name='fire bed',alight=1.):
    """A lump in the fire. White-hot only where lumps close on each other and air comes up between them; red to orange on their sides; what lies open to the firebox above carries a dark crust, cracked, with pale ash settled on top. Cooler toward the door, where the last coal went in. alight: 1 burning through, .5 only just caught, .3 black with fire under it."""
    s=N(name); s.own(); a=s.noise(17,5,.66); ao=s.put(s.n('AmbientOcclusion',samples=6),Distance=.075).outputs['AO']; x=s.xyz(s.p)[0]; g=s.noise(70,7,.72); w=s.noise(7,5,.62,co=s.p); up=s.ramp(s.up(),-.2,.8); crack=s.ramp(s.math('ABSOLUTE',s.math('SUBTRACT',s.noise(34,5,.6,dist=.4),.5)),.045,.006)
    gap=s.ramp(s.add(ao,s.mul(s.math('SUBTRACT',a,.5),.30)),.62,.10); crust=s.mul(s.mul(s.ramp(ao,.12,.46),s.ramp(s.add(a,s.mul(up,.16)),.34,.54)),s.inv(s.mul(crack,.75)))
    t=s.add(s.mul(gap,.80),s.add(s.mul(s.ramp(w,.30,.70),.30),s.mul(s.math('SUBTRACT',s.rnd,.5),.22))); t=s.mul(t,s.inv(s.mul(crust,.90))); t=s.mul(t,s.ramp(g,.36,.66,1.10,.62)); t=s.mul(s.mul(t,s.ramp(x,-6.35,-5.3,.62,1.)),alight)
    c=s.mix(s.ramp(t,.08,.42),(1.,.022,.001),(1.,.120,.010)); c=s.mix(s.ramp(t,.42,.72),c,(1.,.36,.070)); c=s.mix(s.ramp(t,.74,1.),c,(1.,.66,.30)); e=s.mul(s.math('POWER',s.ramp(t,.03,1.05),2.3),power*1.7); ash=s.mul(s.mul(s.ramp(up,.45,.95),s.ramp(ao,.30,.75)),s.ramp(s.noise(45,6,.7),.40,.62)); b=s.mix(s.ramp(g,.35,.65),(.0085,.0078,.0075),(.034,.030,.028)); b=s.mix(s.mul(ash,.8),b,(.13,.118,.105))
    return s.bsdf(Base_Color=b,Roughness=.9,Emission_Color=c,Emission_Strength=s.mul(e,s.inv(s.mul(ash,.7))),Normal=s.bump(g,.003,.8,s.bump(a,.008,.8,None,17),70))
def crumble(me,seed):
    "a lump of coal as the fire leaves it: the flat sides of the solid rounded and roughened (up to about a tenth of its size). For the picture only; the solid stays as it is"
    import bmesh; from mathutils import noise,Vector; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.triangulate(bm,faces=bm.faces)
    for _ in range(2): bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=1,use_grid_fill=True); bmesh.ops.triangulate(bm,faces=bm.faces); bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update(); o=Vector((seed*1.37,seed*.71,seed*2.13)); m=sum((v.co for v in bm.verts),Vector())/len(bm.verts); r=sum((v.co-m).length for v in bm.verts)/len(bm.verts)
    for v in bm.verts: q=(v.co-m)/r; n=noise.hetero_terrain(q*1.1+o,.9,2.1,4,.6)-.6; k=abs(noise.noise(q*2.6+o)); v.co+=v.normal*r*(.10*n-.10*(max(0,.16-k)/.16)**2+.06)
    bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update()
def flame(power=9.,x0=-6.3,x1=-3.4,z0=2.0,high=1.0):
    "flame over the fire: a glowing gas in a box (world metres), torn sheets that rise from the bed and lean forward toward the tubes, bright at the root, red and thin at the tips"
    s=N('flame'); s.co=s.p; x,y,z=s.xyz(s.p)[:3]; h=s.math('DIVIDE',s.math('SUBTRACT',z,z0),high); q=s.n('CombineXYZ'); s.put(q,_0=s.mul(s.math('SUBTRACT',x,s.mul(z,.55)),3.4),_1=s.mul(y,4.6),_2=s.mul(z,1.35)); n=s.noise(1.,6,.56,co=q.outputs[0],dist=1.1); w=s.noise(.8,2,.5,co=s.p)
    d=s.ramp(s.add(n,s.mul(s.math('SUBTRACT',w,.5),.35)),s.add(.47,s.mul(h,.17)),s.add(.60,s.mul(h,.17))); d=s.mul(d,s.mul(s.ramp(h,1.,.35),s.ramp(h,-.02,.06))); d=s.mul(d,s.mul(s.ramp(x,x0,x0+.5,.35,1.),s.ramp(x,x1,x1-.25)))
    e=s.put(s.n('Emission'),Color=s.mix(s.ramp(s.mul(d,s.inv(h)),.15,.85),(1.,.115,.010),(1.,.40,.085)),Strength=s.mul(d,power)); s.t.links.new(e.outputs[0],s.out.inputs['Volume']); s.m.cycles.volume_step_rate=.5; return s.m
def coal():
    "bituminous lumps: black, with bright flat cleavage faces beside dull ones and grey dust on top"
    s=N('coal'); s.own(); a=s.noise(24,5,.6); i=s.rnd; v=s.put(s.n('TexVoronoi'),Vector=s.co,Scale=42.).outputs['Color']; k=s.xyz(v)[0]; d=s.mul(s.ramp(s.up(),.55,.98),s.ramp(a,.35,.65,.10,.40)); return s.bsdf(Base_Color=s.mix(d,s.mix(i,(.0065,.0065,.007),(.014,.0135,.0135)),(.060,.056,.050)),Roughness=s.add(s.fmix(s.ramp(k,.72,.78),.50,.24),s.mul(d,.4)),Normal=s.bump(a,.010,.6,s.bevel(),24),Specular_IOR_Level=.30)
def hose():
    "wrapped rubber hose: the weave of the cloth it was cured in still printed on it, chalky with age"
    s=N('wrapped hose'); s.own(); b,crev,edge=s.edges(1.); w=[s.put(s.n('TexWave',wave_type='BANDS',bands_direction='DIAGONAL'),Vector=s.put(s.n('Mapping'),Vector=s.co,Scale=k).outputs[0],Scale=90.).outputs[0] for k in((1,1,1),(1,-1,-1))]; h=s.mul(s.big(*w),s.fade(300)); a=s.noise(26,6,.66); c=s.mix(s.ramp(a,.35,.7),(.0125,.0120,.0115),(.032,.030,.0275)); c=s.mix(s.mul(s.dusty(a),.8),c,DUST); c=s.mix(s.mul(crev,.7),c,(.008,.007,.006)); return s.bsdf(Base_Color=c,Roughness=s.add(.50,s.mul(a,.2)),Normal=s.bump(h,.0007,.7,b),Specular_IOR_Level=.4)
def rubber():
    s=N('rubber'); s.own(); b,crev,edge=s.edges(1.); a=s.noise(30,5,.62); return s.bsdf(Base_Color=s.mix(s.mul(s.dusty(a),.8),s.mix(a,(.011,.011,.011),(.026,.025,.024)),DUST),Roughness=.55,Normal=b)
def glass():
    "a thin pane: light goes straight through, a little of it is mirrored, more at a flat angle. A solid refracting slab kept lamps from the dials behind it"
    s=N('glass'); f=s.n('Fresnel'); s.put(f,IOR=1.45); g=s.put(s.n('BsdfGlossy'),Color=(1.,1.,1.),Roughness=.012); t=s.put(s.n('BsdfTransparent'),Color=(.95,.97,.96)); m=s.n('MixShader'); s.put(m,_0=s.mul(f.outputs[0],s.inv(s.n('LightPath').outputs['Is Shadow Ray']))); s.t.links.new(t.outputs[0],m.inputs[1]); s.t.links.new(g.outputs[0],m.inputs[2]); return s.shade(m)

def wood(name='wood, varnished and handled',a=(.105,.054,.025),b=(.046,.022,.0105),rough=.42,coat=.45,coal=0.):
    "boards with the grain along their long side, brown varnish worn thin, coal smoke in the joints"
    s=N(name); s.own(); n,crev,edge=s.edges(1.2,.04); _,fl,_=s.grain(); q=s.n('CombineXYZ'); s.put(q,_0=s.mul(s.rnd,3.1),_1=s.mul(s.rnd,5.3),_2=s.mul(s.rnd,7.7)); fl=s.put(s.n('VectorMath',operation='ADD'),_0=fl,_1=q.outputs[0]).outputs[0]; w=s.noise(38,5,.62,co=fl,dist=.7); p=s.noise(260,3,.6,co=fl); m=s.noise(9,5,.6)
    c=s.mix(s.ramp(w,.32,.68),a,b); c=s.mix(1.,c,s.tone(.72,1.12),'MULTIPLY'); c=s.mix(s.mul(s.ramp(p,.55,.70),.5),c,tuple(v*.45 for v in b)); c=s.mix(s.mul(s.ramp(m,.45,.70),.45),c,(.022,.0125,.0075)); c=s.mix(s.mul(edge,.55),c,(.17,.105,.056)); c=s.mix(s.mul(crev,.85),c,(.010,.0068,.0048)); z=s.z(); smoke=s.mul(s.ramp(z,3.2,4.1,.12,.80),s.ramp(s.noise(3.5,6,.62,co=s.p),.25,.62,.45,1.)); c=s.mix(smoke,c,(.0105,.0088,.0074)); hand=s.mul(s.mul(s.ramp(s.noise(4.,4,.6,co=s.p),.50,.64),s.ramp(z,3.7,3.2)),s.ramp(p,.36,.6)); c=s.mix(s.mul(hand,.55),c,(.155,.098,.055)); scr=s.mul(s.ramp(s.noise(1.,3,.6,stretch=(240,16,90)),.70,.74),s.ramp(m,.42,.6)); c=s.mix(s.mul(scr,.6),c,(.21,.145,.09))
    if coal: cd=s.mul(s.big(s.mul(s.ramp(s.up(),.25,.9),.9),s.mul(s.ramp(z,3.7,2.2,.25,1.),s.ramp(s.noise(5.,6,.66,co=s.p),.36,.62))),s.mul(s.ramp(s.noise(60,5,.7,co=s.p),.28,.6,.45,1.),coal)); c=s.mix(cd,c,(.0165,.0145,.0128)); smoke=s.big(smoke,cd)
    return s.bsdf(Base_Color=c,Roughness=s.add(s.add(rough,s.mul(s.big(smoke,hand),.22)),s.mul(m,.15)),Coat_Weight=s.mul(s.mul(s.ramp(m,.70,.35),coat),s.inv(s.big(smoke,hand))),Coat_Roughness=.16,Normal=s.bump(p,.0003,.5,s.bump(w,.0006,.4,n,38),260))
def tube():
    s=N('scaled tube'); s.own(); a=s.noise(17,7,.7); f=s.noise(60,5,.65); b,crev,edge=s.edges(1.); c=s.mix(s.ramp(a,.35,.62),(.120,.082,.060),(.27,.235,.195)); c=s.mix(s.ramp(f,.58,.72),c,(.46,.43,.38)); c=s.mix(s.mul(crev,.8),c,(.045,.030,.022)); return s.bsdf(Base_Color=c,Metallic=.15,Roughness=.62,Normal=s.bump(f,.0010,.6,b,60))
def section(name='section, red oxide',col=(.105,.0145,.0100)):
    "the cut face of a museum engine: one coat of matt red oxide on a sawn and filed face, soft corners, no pattern"
    s=N(name); s.own(); a=s.noise(7,4,.55); f=s.noise(500,2,.6); return s.bsdf(Base_Color=s.mix(a,tuple(v*.90 for v in col),tuple(v*1.06 for v in col)),Roughness=.52,Specular_IOR_Level=.35,Normal=s.bump(f,.00012,.5,s.bevel(.7),500))
def gold():
    "gold leaf on size: warm, a little dull, faint overlaps of the leaves, thin at the edges"
    s=N('gold leaf'); s.own(); a=s.noise(26,5,.6); return s.bsdf(Base_Color=s.mix(s.ramp(a,.60,.76),s.mix(a,(.50,.315,.095),(.62,.41,.14)),(.20,.13,.055)),Metallic=.85,Roughness=s.add(.30,s.mul(a,.14)),Normal=s.bump(a,.0003,.5,s.bevel(),26))
# ---------------------------------------------------------------- which piece wears what
RUST=re.compile(r'coupler (head|knuckle|lock)|brake shoe|\bshoe\b(?!.*(crosshead|wedge|pilot|cross-head))|ash ?pan|ash hole',re.I)
def pick(p,cut=False):
    "material name for a piece (a dict with sub, name, mat): what the builder said, but for what weather and use do to it"
    m,n,u=p['mat'],p['name'].lower(),p['sub']
    if m in('cast','forged','steel','paint_black','rubber') and RUST.search(n) and 'key' not in n and 'crosshead' not in n: return 'rust_shoe' if 'shoe' in n else 'rust'
    if n=='tyre' or n.endswith(' tyre') or 'wheel tyre' in n: return 'tyre'
    if m=='paint_green' and u in('tender','tendertrucks'): return 'paint_tender'
    if m in('cast','paint_black') and u=='smokebox' and 'stack' in n: return 'smokebox'
    if "builder's plate" in n and m=='brass': return 'number' if 'border' in n or 'lettering' in n else 'paint_black'
    if m=='brass' and ('whistle' in n or 'bell' in n): return 'bronze'
    if 'coal' in n and 'red' in n: return 'ember_dull'
    if u=='firebox' and m=='coal' or u=='firebox' and n=='clinker': return 'ember_dark'
    if re.search(r'(hand rail|grab iron|grab rail|hand rail sleeve)(, \w+)?$',n) and m in('paint_black','ground'): return 'handled'
    if re.search(r'step.* (tread|foot plate|tread plate)$|^casing step plate$|ladder rung$|^step tread rib$|tread plate$',n) and m!='wood': return 'trodden'
    if m=='steel' and u=='cab' and re.search(r'deck plate|apron|tread|nosing',n): return 'cab_floor'
    if 'flag' in n and m in('red','white'): return 'flag_'+m
    if m in('gold','brass','bronze') and u=='smokebox' and 'number plate' in n: return 'number'
    if m=='gold' and u in('drivers','trucks') or 'painted line' in n: return 'wheel_line' if u in('drivers','trucks','tendertrucks') else 'lining'
    if m=='paint_green' and u=='cylinders': return 'paint_casing'
    if m=='paint_green' and u=='boiler': return 'paint_jacket'
    if u=='drivers' and re.search(r'^(hub step ring|date stamped on the rim|crank boss face)',n): return 'paint_wheel'
    if re.search(r'^oiled skin of',n): return 'flute_oil'        # the shops draw the oil in the flutes as a thin skin
    if u=='frontend' and m in('paint_black','cast','forged'): return 'paint_front'
    if u=='trucks' and m=='forged' and 'rolled wheel' in n: return 'rust'
    if m=='leather' and re.search(r'^(oil (film|thrown|drop)|grease (stick|charge|cake))',n): return 'grease'
    if m=='ground' and u in('rods','valvegear') and re.search(r'^(main rod|front side rod|rear side rod|eccentric rod|return crank|radius bar|union link|combination lever|link body|lifting link|lifting arm)(?!.*\bpin\b)',n): return 'rod'
    if m=='ground' and re.search(r'piston rod|valve stem|valve spindle|valve rod|crank pin|journal|axle|tread|tail rod',n): return 'polished'
    if m=='paint_green' and u=='drivers': return 'paint_wheel'
    if m=='paint_black' and u in('trucks','tendertrucks') and 'wheel' in n: return 'paint_wheel_black'
    if m=='brass' and u in('boiler','mountings','smokebox','cylinders','brakes','frame','frontend','tender','tendertrucks','trucks','valvegear') and 'cup' not in n: return 'brass_out' if u!='valvegear' else 'bearing'
    if m in('brass','bronze') and u in('rods','valvegear','drivers') and 'cup' not in n: return 'bearing'
    # bright is only what a hand is on: grips, levers, wheels, rims that are wiped to be read. All else has the colour of years of oil and coal dust
    if u in('backhead','cab'):
        hand=re.search(r'handle\b(?!.*(nut|pin|boss))|hand ?wheel\b(?!.*(nut|boss))|\blever\b(?!.*(pin|nut|fulcrum|link|bracket|cotter))|grip|latch\b|feed regulating wheel|cord|pull\b',n)
        if m in('brass','bronze','copper'): return ('brass_cab' if m!='copper' else 'copper_cab') if hand or re.search(r'\brim$|bezel',n) else 'brass_in' if m!='copper' else 'copper_in'
        if re.search(r'deck plate|apron|side floor flashing|floor flange',n): return 'cab_floor'
        if m=='wood' and 'grip' not in n: return 'cab_wood'
        if m in('steel','turned') : return 'cab_steel'
        if m in('ground','polished'): return 'cab_grip'
        if m in('paint_black','cast','smokebox','forged') and not hand: return 'cab_iron'
    if u=='firebox' and re.search(r'^(staybolt|flexible stay (cap|sleeve|body)|feed pipe flange stud)$',n) and m in('steel','forged'): return 'cab_steel' if m=='steel' else 'cab_iron'   # their heads are the studding of the back head; nobody wipes them
    if u=='firebox' and re.search(r'^(back head sheet|flexible stay washer, painted|washout (plug|sleeve)|washout seat bushing, painted)',n) and m=='paint_black': return 'cab_iron' if 'sheet' in n else m
    if cut and u in('firebox','boiler') and m=='forged': return 'scale_plate'
    return m
def bev(size,mat=''): "edge radius in metres from the piece's second smallest side (about .03 to .2 in)"; return float(np.clip((.016 if mat in('cast','forged') else .010)*size,.0006,.0055 if mat in('cast','forged') else .0035))
_AX={}; _AF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tmp','axis2.pkl'); os.makedirs(os.path.dirname(_AF),exist_ok=True)
def keep():
    if _AX.get(0): d=dict(_AX); d[0]=0; pickle.dump(d,open(f'{_AF}.{os.getpid()}','wb')); os.replace(f'{_AF}.{os.getpid()}',_AF); _AX[0]=0
def axis(v,f):
    "the lathe axis of a piece, remembered between runs: finding it for eight thousand pieces takes a minute and a half"
    if not _AX:
        _AX[0]=0
        try: _AX.update(pickle.load(open(_AF,'rb')))
        except Exception: pass
        atexit.register(keep)
    k=hashlib.md5(v.astype(np.float32).tobytes()).digest()
    if k not in _AX: q=axis_(v,f); _AX[k]=(np.array(q[0],np.float32),np.array(q[1],np.float32),float(q[2])); _AX[0]+=1; _AX[0]>=500 and keep()
    return _AX[k]
def long_side(v,f,e):
    "the way the metal runs: for a long piece that lies aslant, such as a rod, its own direction and not the engine's"
    t=v[f]; a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)+1e-15; c=t.mean(1); c=c-(c*a[:,None]).sum(0)/a.sum(); w,u=np.linalg.eigh((c*a[:,None]).T@c); return u[:,2] if w[2]>5*w[1] else np.eye(3)[int(np.argmax(e))]
def axis_(v,f):
    "axis of revolution from the face normals (every normal of a turned face meets the axis): origin, direction, 1 if turned; otherwise the long side and 0"
    t=v[f]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); ar=np.linalg.norm(n,axis=1); ok=ar>1e-12; o=(v.min(0)+v.max(0))/2; e=np.ptp(v,axis=0); L=e.max()/2+1e-9; d=(o,long_side(v,f,e),0.)
    if ok.sum()<8: return d
    n=n[ok]/ar[ok,None]; p=(t[ok].mean(1)-o)/L; ar=ar[ok]
    if len(n)>3000: k=np.random.default_rng(0).choice(len(n),3000,p=ar/ar.sum()); n,p,ar=n[k],p[k],np.ones(3000)
    J=np.c_[n,np.cross(p,n)]; w=ar/ar.sum()
    for _ in range(6): Q=(J*w[:,None]).T@J; B=np.linalg.pinv(Q[:3,:3],rcond=1e-6); K=Q[3:,3:]-Q[3:,:3]@B@Q[:3,3:]; U=np.linalg.eigh((K+K.T)/2)[1]; q=U[:,0]; b=-B@Q[:3,3:]@q; r=np.abs(J@np.r_[b,q]); w=ar/(1e-3+r); w/=w.sum()
    side=np.abs(n@q)<.985; good=r<.02
    return d if ar[side].sum()<1e-9 or (ar*good)[side].sum()/ar[side].sum()<.55 else (o+np.cross(q,b)*L,q,1.)
def lathe(V,F,q):
    "really turned: as wide one way as the other across its axis. A rod with round eyes is not; its marks run lengthwise"
    if q[2]<.5: return q
    a=np.asarray(q[1],float); u=np.cross(a,(0,0,1.) if abs(a[2])<.9 else (1.,0,0)); u/=np.linalg.norm(u); v=np.cross(a,u); W=[np.ptp(V@(u*math.cos(k)+v*math.sin(k))) for k in np.arange(8)*math.pi/8]
    return q if max(W)<1.35*min(W) else ((V.max(0)+V.min(0))/2,long_side(V,F,np.ptp(V,axis=0)),0.)
WHEELS=('Brunswick green, wheel','black, wheel')
METALS=set('rod turned ground steel brass bronze copper brass_cab copper_cab bearing number deck_steel polished brass_out rail_dirty tyre wood'.split())
SCREW=re.compile(r'stud|bolt|screw|\btap\b|eye ?rod|turnbuckle',re.I); NOSCREW=re.compile(r'\bnuts?\b|washer|rivet|cotter|split pin|stay|cap\b|ring|sleeve|plate|guide|wheel|gear',re.I)
def threads(n):
    "threads to the inch of the United States standard, by the diameter in inches"
    return float(np.interp(n,(.25,.3125,.375,.5,.625,.75,.875,1.,1.125,1.25,1.5,1.75,2.,2.5,3.,3.5,4.),(20,18,16,13,11,10,9,8,7,7,6,5,4.5,4,3.5,3.25,3)))
def screw(me,p,V,F,q):
    "where the thread of a bolt or stud lies: on the smallest round part, from every end that is free, twice the diameter and a quarter inch long"
    if q[2]<.5: return
    o,ax=np.asarray(q[0],float),np.asarray(q[1],float); rel=V-o; h=rel@ax; r=np.linalg.norm(rel-np.outer(h,ax),axis=1); t=V[F]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); ar=np.linalg.norm(n,axis=1)+1e-15; side=np.abs(n@ax)/ar<.12; rf=r[F].mean(1)
    if not side.any(): return
    b=np.histogram(rf[side],40,(0,r.max()*1.001),weights=ar[side]); k=np.flatnonzero(b[0]>.12*b[0].sum()); 
    if not len(k): return
    R=b[1][k[0]+1]; on=side&(rf<=R*1.02)&(rf>R*.9); R=float(r[F[on]].max()) if on.any() else 0
    if not .003<R<.055: return
    hs=h[F[on]]; h0,h1=float(hs.min()),float(hs.max()); d=2*R; big=r>R*1.12; low=not (h[big]<h0+.15*(h1-h0)).any() if big.any() else True; top=not (h[big]>h1-.15*(h1-h0)).any() if big.any() else True
    if h1-h0<d*.6 or not(low or top): return
    m,H=((h0+h1)/2,(h1-h0)/2) if low and top else ((h1,h1-h0) if low else (h0,h1-h0)); u=np.cross(ax,(0,0,1.) if abs(ax[2])<.9 else (1.,0,0)); u/=np.linalg.norm(u)
    me['thr']=.0254/threads(d/.0254); me['tzr']=R; me['tzm']=m; me['tzh']=H; me['tzl']=min(2*d+.00635,H*(.8 if low and top else .9)); me['axu']=u.tolist()
def dress(me,p,V,F,M,cut=False):
    "material, tool axis, thread, parting line and smooth faces for the mesh me of piece p (vertices V in metres, triangles F). Returns the edge radius to put on every object that shows it: o['bev']=..."
    if p['sub']=='firebox' and p['mat'] in('fire','brick','coal','soot') and ('coal' in p['name'] or p['name']=='clinker') and len(V)<120: crumble(me,float(np.abs(V).sum()*31%97)); V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); F=np.array([q.vertices[:] for q in me.polygons])
    k=pick(p,cut); me.materials.append(M.get(k) or M['cast']); me.set_sharp_from_angle(angle=.55); e=np.ptp(V,axis=0); mid=(V.max(0)+V.min(0))/2; n=p['name']
    if p.get('how')=='cast' or p['mat']=='cast': me['cst']=1.; me['pto'],me['ptd']=mid.tolist(),np.eye(3)[int(np.argmin(e))].tolist()
    if k.startswith('paint_wheel'): a=int(np.argmin(e)); me['axo'],me['axd'],me['rv']=mid.tolist(),np.eye(3)[a].tolist(),float(e.max()/2)
    bolt=SCREW.search(n) and not NOSCREW.search(n) and e.max()<1.5
    if k in METALS or bolt:
        q=lathe(V,F,axis(V,F)); me['axo'],me['axd'],me['rv']=q[0].tolist(),q[1].tolist(),q[2]
        if k=='rod': me.attributes.new('flute','FLOAT','POINT').data.foreach_set('value',flute(V,F).astype(np.float32))
        if k=='tyre': me['trd']=[float(v) for v in tread(V,q[0],np.asarray(q[1]))[:3]]
        if bolt: screw(me,p,V,F,q)
    return bev(sorted(e)[1],p['mat'])
def make(new=False):
    "new: as she leaves the shop, for the erecting floor: fresh paint, bright steel, no dust, lime, soot or rust"
    M=dict(
     paint_green=paint('Brunswick green, varnished, worn',(.0031,.0052,.0040),coat=.62,coat_rough=.11,rough=.46,grub=.55,soot=.8), paint_black=paint('black, oil and soot',(.0072,.0068,.0066),coat=.50,coat_rough=.16,rough=.48,wave=.0006,streaks=.6,dust=.8,weep=.6,flung=1.,grub=.75), paint_front=paint('black, pilot and beam, soot and road dirt',(.0062,.0057,.0054),coat=.22,coat_rough=.30,rough=.58,wave=.0006,streaks=.8,dust=.30,grub=1.,film_=(.0135,.0105,.0080),chips=.7),
     paint_tender=paint('Brunswick green, tender, road worn',(.0032,.0052,.0041),coat=.55,coat_rough=.14,rough=.48,dust=1.,soot=.9,streaks=.9,grub=.70),
     # the photograph of 1737 in Engineering, 4 August 1916, p. 98: the jacket shows no mirror image, only a broad soft gradient, the seams hardly visible; cab and tender are darker and closer to gloss
     paint_jacket=paint('Brunswick green, boiler jacket, dulled by heat',(.0031,.0052,.0040),coat=.36,coat_rough=.23,rough=.52,wave=.0010,streaks=.8,dead=.75,weep=1.,soot=.9,grub=.70),
     paint_casing=paint('Brunswick green, cylinder casing, oil and soot',(.0032,.0050,.0040),coat=.48,coat_rough=.19,rough=.50,wave=.0016,streaks=1.1,dust=1.1,soot=1.,chips=.9,high=(.8,1.5),runs=1.,flung=1.,weep=.8,grub=.80), smokebox=smokebox(), cast=oily('sand-cast, black, oily'), forged=oily('forged, mill skin',(.020,.0193,.0190),sand=.00016,rough=.38,scale=520,rust=.22,metal=.30,worn=(.16,.15,.14),lump=.0011),
     rod=metal('rods, flats rubbed, flutes full of old oil',(.265,.254,.238),.35,.85,1.,1.,patina=(.088,.078,.066),pat=.55,bright=(.40,.39,.37),aniso=.40,dust=.30,solid=.94,reach=.07,black=.62,flutes=1.),
     flute_oil=metal('old oil and dust in the flutes',(.40,.392,.380),.28,.55,1.,1.,aniso=0.,dust=.12,solid=.94,reach=.07,black=.42,flutes=2.), grease=matt('grease, black, wet',(.0060,.0046,.0034),(.0150,.0112,.0078),.30,40,.0008),
     turned=metal('turned steel',(.24,.232,.22),.33,.7,marks=1.3,patina=(.075,.062,.049),pat=.50,bright=(.36,.35,.335)), ground=metal('rods and motion, forged and finished, oiled',(.265,.254,.238),.35,.80,1.,1.,patina=(.082,.073,.062),pat=.55,bright=(.42,.41,.39),aniso=.40,runs=0.,dust=.35,solid=.94,reach=.07,black=.42), polished=metal('polished steel under oil',(.50,.492,.480),.17,.6,.95,.7,aniso=.55,dust=.4), steel=metal('worked steel, dull',(.105,.099,.092),.40,.5,1.,.6,bright=(.33,.32,.305),rust=.30,aniso=.25),
     rail_dirty=metal('grab iron, handled',(.15,.145,.138),.32,.4,marks=.4,bright=(.30,.29,.28),rust=.2),
     brass=metal('brass, browned',(.300,.190,.076),.27,.55,1.,patina=(.070,.043,.021),pat=.72,bright=(.58,.40,.165)), brass_out=metal('brass in the weather, near black',(.125,.083,.040),.36,.5,1.,patina=(.030,.0215,.0145),pat=.80,bright=(.34,.235,.105),aniso=.2,marks=.6), bronze=metal('bronze, browned',(.215,.122,.060),.31,.55,1.,patina=(.062,.037,.021),pat=.66,bright=(.44,.27,.135)), copper=metal('copper, black and brown',(.090,.045,.029),.38,.4,patina=(.022,.0155,.0125),pat=.90,bright=(.24,.115,.068),marks=.4),
     bearing=metal('bearing bronze, oil black',(.215,.140,.063),.29,.9,1.,patina=(.040,.027,.016),pat=.72,bright=(.46,.32,.14),runs=.9,reach=.13,black=.62), paint_wheel=wheel('Brunswick green, wheel in service',(.0034,.0048,.0040)), lining=paint('buff lining, varnished over',(.205,.165,.100),coat=.5,coat_rough=.15,wave=.0003,dust=1.,chips=.2), paint_wheel_black=wheel('black, wheel in service',(.0088,.0086,.0086)),
     brass_cab=metal('brass, rubbed by the crew',(.36,.240,.095),.27,.45,1.,patina=(.085,.054,.025),pat=.60,bright=(.74,.55,.25)), copper_cab=metal('copper, rubbed by the crew',(.27,.120,.070),.31,.45,patina=(.060,.030,.019),pat=.66,bright=(.68,.35,.21),marks=.4),
     lagging=matt('magnesia lagging',(.42,.395,.345),(.56,.535,.475),.92,18,.003), brick=matt('fire brick, burnt',(.13,.060,.035),(.25,.140,.085),.75,22,.004), firebrick=matt('fire brick',(.36,.235,.135),(.50,.36,.23),.88,22,.003),
     fire=ember(), ember_dull=ember(14.,'coal just caught',.62), ember_dark=ember(14.,'coal, black, fire under it',.42), deck_steel=metal('deck steel, polished by boots',(.27,.262,.250),.34,.35,1.,patina=(.034,.028,.022),pat=.55,bright=(.46,.45,.43),aniso=0.,marks=.5,dust=.4), coal=coal(), rubber=rubber(), hose=hose(), wood=wood(), glass=glass(), gauge_face=plain('gauge enamel',Base_Color=(.70,.68,.62),Roughness=.22,Coat_Weight=.5,Coat_Roughness=.04), leather=leather(), wheel_line=wheel_line(), cab_iron=cab_iron(), cab_wood=wood('cab wood, varnish worn, coal dust and oily hands',(.080,.041,.0195),(.034,.0165,.0083),.50,.28,coal=.78), cab_floor=cab_floor(), cab_steel=metal('steel pipe and bolts in the cab, brown with oil and coal dust',(.120,.108,.094),.46,.8,1.,.7,patina=(.030,.0245,.0195),pat=.78,bright=(.22,.205,.185),dust=.9,aniso=.2), cab_grip=metal('lever steel, bright where the glove is, dark elsewhere',(.235,.225,.21),.33,.7,1.,.7,patina=(.060,.050,.041),pat=.55,bright=(.36,.35,.33),dust=.4,aniso=.3), brass_in=metal('brass nobody rubs, cab',(.150,.098,.044),.40,.7,1.,patina=(.036,.0245,.0145),pat=.80,bright=(.30,.205,.090),marks=.5,dust=.9,aniso=.2), copper_in=metal('copper pipe, gone brown and black, cab',(.105,.050,.031),.44,.6,1.,patina=(.028,.0170,.0125),pat=.86,bright=(.22,.105,.062),marks=.4,dust=.9,aniso=.2), handled=handled('paint worn by gloves'), trodden=handled('step, trodden',.85),
     gold=gold(), red=paint('enamel, dark red',(.085,.0075,.0055),coat=.7,coat_rough=.08,dust=.5,streaks=.4,chips=.4), white=paint('white, weathered',(.55,.54,.50),coat=.2,coat_rough=.3,dust=.6), soot=matt('soot',(.0055,.0052,.005),(.012,.011,.0105),.95,20,.002), lime=matt('limescale',(.60,.585,.53),(.34,.31,.26),.85,30,.003),
     flag_red=matt('bunting, red',(.16,.014,.010),(.10,.010,.008),.9,60,.0006), flag_white=matt('bunting, grey white',(.42,.40,.35),(.28,.26,.22),.9,60,.0006),
     rust=rusted('rust and oil'), rust_shoe=rusted('brake shoe iron',(.021,.0165,.0140),(.075,.041,.024),.75,.4), number=metal('figures and rim, brass rubbed bright',(.52,.385,.175),.33,.25,1.,patina=(.20,.145,.070),pat=.30,bright=(.70,.54,.28),aniso=0.,marks=.3), face=section(), tube=tube(), tyre=tyre(), mirror=plain('mirror',Base_Color=(.9,.88,.82),Metallic=1.,Roughness=.06), scale_plate=matt('boiler plate, scaled',(.085,.058,.044),(.21,.175,.145),.7,9,.002,Metallic=.2))
    if new:
        clean=dict(streaks=0.,dust=.06,grime=.18,soot=0.,chips=0.,dead=0.); green=(.0034,.0054,.0043); steel=dict(film=.22,grime=.35,dust=.05)
        for k,n in (('paint_green','Brunswick green'),('paint_tender','Brunswick green, tender'),('paint_jacket','Brunswick green, jacket'),('paint_casing','Brunswick green, casing'),('paint_wheel','Brunswick green, wheel')): M[k]=paint(n+', new',green,wave=.0010 if k!='paint_wheel' else .0005,**clean)
        for k,n in (('paint_black','black'),('paint_wheel_black','black, wheel'),('handled','black, rails'),('trodden','black, steps'),('cab_iron','black, cab'),('paint_front','black, front'),('rust','black, shop coat'),('rust_shoe','iron, shoes')): M[k]=paint(n+', new',(.0085,.0085,.0090),coat=.8,coat_rough=.09,wave=.0004,**clean)
        M['smokebox']=paint('graphite and oil, new',(.026,.0258,.0255),coat=.25,coat_rough=.30,rough=.42,wave=.0005,**clean); M['tyre']=metal('tyre, new, turned',(.30,.292,.28),.30,marks=1.3,dust=.05,grime=.4)
        M['cast']=oily('casting, shop coat',(.0140,.0138,.0140),oil=.15,dust=.05,rust=0.); M['forged']=oily('forging, shop coat',(.021,.0203,.0200),sand=.00016,rough=.40,scale=520,oil=.20,dust=.05,rust=0.,metal=.25,lump=.0011)
        M['rod']=metal('rods, new',(.46,.452,.44),.22,marks=1.,aniso=.45,solid=.97,**steel); M['ground']=metal('ground steel, new',(.48,.472,.46),.20,marks=.9,aniso=.45,**steel); M['turned']=metal('turned steel, new',(.40,.392,.38),.25,marks=1.3,**steel); M['polished']=metal('polished steel, new',(.55,.542,.53),.13,marks=.6,aniso=.5,**steel); M['steel']=metal('worked steel, new',(.26,.254,.246),.36,marks=1.,aniso=.25,**steel); M['rail_dirty']=M['turned']; M['flute_oil']=M['rod']; M['cab_wood']=M['wood']; M['cab_floor']=M['deck_steel']=M['steel']
        for k,c in (('brass',(.47,.31,.125)),('brass_out',(.47,.31,.125)),('brass_cab',(.52,.35,.14)),('brass_in',(.47,.31,.125)),('cab_steel',(.30,.292,.28)),('cab_grip',(.48,.472,.46)),('bronze',(.36,.21,.10)),('bearing',(.36,.23,.10)),('copper',(.42,.19,.105)),('copper_cab',(.42,.19,.105)),('copper_in',(.42,.19,.105))): M[k]=metal(k+', new',c,.24,marks=.8,aniso=.25,**steel)
        M['wheel_line']=plain('wheel line, new',Base_Color=(.42,.40,.36),Roughness=.4)
    return M
