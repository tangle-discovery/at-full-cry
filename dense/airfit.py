"""Air fittings that brakes.py and tendertrucks.py both use, bored right through, so that a line can be followed from end to end (lines.py does that).
Forms after the Locomotive Dictionary 1916, p. 590 (cut-out cock, fig. 1464) and the piping print on p. 573 (fig. 1410); the sizes follow the pipe. od is the outside of the pipe; the bore is .28 less."""
from kit import *; import kit
_hex=kit._hex; c_=math.cos; s_=math.sin
U=lambda a:M.batch_boolean(list(a),m3.OpType.Add); H=lambda a:M.batch_hull(list(a))
def ring2(q,k): return [(q*c_(a),q*s_(a)) for a in np.linspace(0,2*PI,k,endpoint=False)]
def tubing(pts,od,wall=.14,r=None,n=None):
    "a hollow pipe along points, open at its ends"
    p=path(pts,3*od if r is None else r); k=n or int(np.clip(6+5*math.sqrt(od),8,20)); a,b=np.array(p[0]),np.array(p[-1]); u=a-np.array(p[1]); u/=np.linalg.norm(u); v=b-np.array(p[-2]); v/=np.linalg.norm(v); return sweep(ring2(od/2,k),p)-sweep(ring2(od/2-wall,k),[a+u*.2]+list(p[1:-1])+[b+v*.2])
def cut_out_cock(od,e=None,shut=False):
    "pipe along local x, let in at each end to e-od from the middle; open the handle lies across the pipe, shut along it (Air Brake Catechism, 1910, p. 133, question 70)"
    b=od-.28; h=1.25*od; e=e or 2.*od; ko=lambda z:1.40*od+.16*od*z/h-.006; hb=min(.85*od,e-1.2*od)
    d={'body':('cast',cyl(1.9*od,2*e-.4,'x')+U(turn(_hex(1.85*od,hb),'x').translate((s*(e-.2-hb/2)-hb/2,0,0)) for s in(1,-1))+cyl(2.3*od,2*h)-cyl(b,9*od,'x',c=0)-U(cyl(od,2*od,'x',c=0).translate((s*e,0,0)) for s in(1,-1))-cone(1.24*od,1.56*od,2*h+.01)-cyl(1.4*od,.6*od,c=0).translate((0,0,-h))),
        'key':('brass',cone(ko(-.72*h),ko(h),1.72*h).translate((0,0,.14*h))+box(.7*od,.7*od,.9*od,.03).translate((0,0,h+.4*od))-box(3*od,.62*b,1.0*b,.02)),'spring':('steel',coil(.62*od,.07*od,2.5,.25*od,10).translate((0,0,-h+.1*od))),
        'cap':('brass',cyl(1.395*od,.24*od,c=.02).translate((0,0,-h-.02*od))+_hex(1.8*od,.35*od).translate((0,0,-h-.36*od))),'handle':('steel',ext(bar((0,0),(0,4.4*od if od<2 else 2.9*od),.62*od,.36*od),.3*od).translate((0,0,h+.45*od))-box(.712*od,.712*od,3*od,0).translate((0,0,h+.45*od)))}
    if shut: d.update({k:(d[k][0],d[k][1].rotate((0,0,-90))) for k in('key','handle')})
    return d
def plug_cock(s=.4,spig=None,mat='brass'):
    "small drain cock, pipe along local x, outlet at +x; the plug goes right through the bore and is drawn up by its nut.  It stands shut: port across, handle along the pipe.  spig: a thread (diameter, length) at -x"
    b=.45*s; co=lambda z:(1.0+.1*z)*s; kp=lambda g:cone(co(-1.01)-g,co(1.01)-g,2.02*s)
    o={'cock body':(mat,cyl(1.6*s,2.0*s)+cyl(1.35*s,3.4*s,'x')+turn(_hex(1.7*s,.5*s),'x').translate((1.2*s,0,0))+turn(_hex(1.7*s,.5*s),'-x').translate((-1.2*s,0,0))+(cyl(spig[0],spig[1]+.2*s,'x').translate((-1.7*s-spig[1]/2+.1*s,0,0)) if spig else M())-cyl(b,12*s,'x',c=0)-kp(0)),
        'cock plug':(mat,kp(.008)+cyl(.6*s,.6*s).translate((0,0,1.3*s))+box(.42*s,.42*s,.5*s,.01).translate((0,0,1.75*s))+cyl(.445*s,.75*s).translate((0,0,-1.35*s))-cyl(b,3*s,'y',c=0)),
        'cock handle':('steel',ext(bar((0,0),(3.6*s,0),.45*s,.28*s),.22*s).translate((0,0,1.75*s))-box(.43*s,.43*s,s,0).translate((0,0,1.75*s))),'cock nut':(mat,nut(.45*s).translate((0,0,-1.47*s)))}
    return o
def angle_cock(od,shut=0):
    "end of a train pipe: the pipe comes in along local x from behind, the hose nipple screws in from below at x 1.2 od.  Open the handle lies along the pipe, shut across it; shut: 90 or -90, the side the handle is turned to"
    d=od/1.66; b=od-.28; way=cyl(b,9,'x',c=0).translate((-4.5+.7*d,0,0))+sweep(ring2(.45*b,18),[(-.2*d,0,0),(.65*d,0,0),(2*d,0,-1.2*d),(2*d,0,-4*d)]); port=U([cyl(b,9,'x',c=0).translate((-4.5+.7*d,0,0))^box(4*d,4*d,4*d,0),way])
    s=cyl(2.5*d,2.6*d)+cyl(2.1*d,3.6*d,'x').translate((-1.3*d,0,0))+turn(_hex(2.5*d,.8*d),'-x').translate((-2.4*d,0,0))+H([cyl(2.1*d,.2,'x').translate((.6*d,0,0)),cyl(2.1*d,.75*d).translate((2.*d,0,-1.33*d))])+_hex(2.5*d,.7*d).translate((2*d,0,-2.*d-.35*d))
    c_={'body':('cast',s-way-cyl(od,3*d,'x',c=0).translate((-3.5*d,0,0))-cyl(1.9*d+.004,8*d,c=0).translate((0,0,4*d-1.301*d))-cyl(1.385*d,1.2*d,c=0).translate((2*d,0,-2.5*d))),'key':('brass',cyl(1.9*d,3.2*d).translate((0,0,.305*d))+box(.8*d,.8*d,.8*d,.05).translate((0,0,2.25*d))-(port^box(9*d,.66*b,9*d,0))),
        'handle':('steel',ext(bar((0,0),(-5*d,0),.75*d,.4*d),.4*d).translate((0,0,2.4*d))-box(.82*d,.82*d,3*d,0).translate((0,0,2.4*d))),'bottom cap':('brass',_hex(1.45*d,.5*d).translate((0,0,-1.8*d)))}
    c_['key']=(c_['key'][0],c_['key'][1].scale((.988,.988,1.)))          # ground to run free in its seat
    if shut: c_.update({k:(c_[k][0],c_[k][1].rotate((0,0,shut))) for k in('key','handle')})
    return c_
def hose_nipple(ho,od=None,tl=1.5):
    "local x into the hose: thread (od, tl long) behind x -1.6, hexagon to -.4, shoulder at .25 where the hose butts, tail to 1.9"
    return cyl(.66*ho,2.5,'x').translate((.65,0,0))+turn(_hex(1.55*ho+.1 if ho<2 else 1.35*ho,1.2),'x').rotate((30,0,0)).translate((-1.6,0,0))+cyl(1.15*ho,.9,'x').translate((-.2,0,0))+(cyl(od,tl,'x').translate((-1.55-tl/2,0,0)) if od else M())-cyl(.46*ho,12,'x',c=0)
def kit_into(S,d,T,nm,**k):
    for n,(m_,s) in d.items(): S.add(nm+' '+n,m_,s,T,**k)
