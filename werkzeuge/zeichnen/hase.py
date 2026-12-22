from d import *
import sys
def oval(x,y,a,b,w=0): return poly(dreh([(a*math.cos(t),b*math.sin(t)) for t in np.linspace(0,2*math.pi,90,endpoint=False)],w,1,x,y))
def ohr(x,y,w,l=140,b=30,innen=True):
    """Ohr: Fußpunkt x,y; w=0 senkrecht nach oben, negativ nach hinten"""
    o=form(dreh([(-b*.55,14),(-b,-l*.45),(-b*.72,-l*.85),(0,-l),(b*.72,-l*.85),(b,-l*.45),(b*.55,14)],w,1,x,y))
    if innen: o=o.difference(rohr([(*dreh([(0,-l*.22)],w,1,x,y)[0],3),(*dreh([(0,-l*.5)],w,1,x,y)[0],7.5),(*dreh([(0,-l*.76)],w,1,x,y)[0],4)]))
    return o
def kopf(x,y,w=0,s=1,o=(-32,-4),l=122):
    t=lambda P:dreh(P,w,s,x,y)
    k=form(t([(-84,8),(-74,-44),(-30,-76),(24,-74),(60,-46),(78,-12),(90,4),(90,24),(78,48),(44,68),(-6,72),(-56,58)]))
    h=ohr(*t([(-34,-48)])[0],o[0]+w,l*s,30*s); v=ohr(*t([(2,-58)])[0],o[1]+w,l*s,30*s)
    g=ueber(h,v,8); g=union(g.difference(k.buffer(0)),k)
    g=g.difference(kreis(*t([(30,-10)])[0],13.5*s))
    g=g.difference(strich(t([(104,24),(84,31),(66,32),(54,22)]),7))       # Mäulchen
    return g
def flausch(x,y,r):
    return union(kreis(x,y,r*.8),*[kreis(x+r*.55*math.cos(a),y+r*.55*math.sin(a),r*.5) for a in np.linspace(0,2*math.pi,7,endpoint=False)])
def pfote(x0,x1,y,h): return form([(x0,y,1),(x0-6,y-h*.6),(x0+16,y-h),((x0+x1)/2+8,y-h),(x1-6,y-h*.7),(x1,y-h*.25),(x1-8,y,1)])
def sitzend():
    k=kopf(340,218,0,1.12)
    r=form([(112,400),(128,326),(186,272),(262,250),(330,256),(376,296),(384,360),(368,430),(362,484,1),(160,484,1),(124,456)])
    vp=pfote(318,408,484,40)
    hb=form([(144,412),(168,352),(222,334),(268,362),(276,414),(262,446,1),(298,448),(314,466),(308,484,1),(178,484,1),(150,456)])
    g=ueber(r,vp,8); g=ueber(g,hb,8)
    g=ueber(flausch(98,412,40),r.buffer(0),8).intersection(poly([(0,300),(150,300),(150,500),(0,500)])).difference(r.buffer(8)).union(g)
    return ueber(g,k,8)
def maennchen():
    k=kopf(276,212,-4,1.12,(-20,8),122)
    r=form([(180,470),(150,410),(168,330),(214,262),(300,250),(346,310),(352,380),(338,440),(320,484,1),(210,484,1)])
    arm=rohr([(290,322,24),(322,346,19),(354,330,16)])
    hb=form([(160,420),(186,366),(242,356),(282,392),(284,444,1),(340,446),(374,464),(372,484,1),(200,484,1),(166,458)])
    r=r.difference(poly([(312,280),(362,280),(362,322),(326,322)]))
    g=ueber(r,arm,8); g=ueber(g,hb,8)
    g=flausch(132,436,40).difference(r.union(hb).buffer(8)).union(g)
    return ueber(g,k,8)
def huepfend():
    k=kopf(384,220,4,1.04,(-60,-32),122)
    r=form([(96,330),(118,262),(182,220),(262,216),(340,236),(376,290),(350,340),(270,356),(190,378),(120,376)])
    vb=union(rohr([(338,300,34),(388,346,18),(424,372,14)]),oval(434,376,20,13,25))
    vh=rohr([(300,320,30),(336,372,16),(362,402,13)])
    hb=union(oval(160,322,66,58,-20),rohr([(140,358,34),(98,404,17),(52,426,14)]),oval(44,430,30,14,-22))
    g=union(r,vh); g=ueber(g,vb,8); g=ueber(g,hb,8)
    g=flausch(80,272,36).difference(r.union(hb).buffer(8)).union(g)
    return ueber(g,k,8)
if __name__=='__main__':
    for n,f in dict(h1=sitzend,h2=maennchen,h3=huepfend).items():
        if len(sys.argv)<2 or n in sys.argv[1:]: schreibe(n,f(),2)
