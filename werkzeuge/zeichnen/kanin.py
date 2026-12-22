from d import *
from hase import oval, flausch, pfote
import sys
def T(x,y,w=0,s=1): return lambda P:dreh(P,w,s,x,y)
def ohrform(P,t,innen=None,b=(3,7.5,4)):
    o=form(t(P))
    if innen: o=o.difference(rohr([(*t([q])[0],r) for q,r in zip(innen,b)]))
    return o
def schnauze(k,t0,s,dx=0,dy=0):
    """stumpfe Kaninchenschnauze: Nase und Maul mit Lippenspalte"""
    t=lambda P:t0([(p[0]+dx,p[1]+dy,*p[2:]) for p in P])
    n=[(84,2),(97,-1),(103,9),(95,17),(86,12)]
    k=k.difference(form(t(n)))
    k=k.difference(strich(t([(96,14),(98,24),(95,34)]),6*s**.5))
    return k.difference(strich(t([(97,30),(90,41),(76,44),(64,36)]),6.5*s**.5))
KOPF=[(-82,6),(-72,-42),(-36,-72),(10,-77),(52,-64),(86,-36),(107,-10),(115,12),(112,34),(98,52),(70,64),(24,72),(-28,72),(-66,48)]
def kopf_wild(x,y,w=4,s=1.04):
    t=T(x,y,w,s); k=form(t(KOPF))
    P=[(-14,20),(-27,-46),(-22,-112),(0,-140),(21,-108),(24,-46),(14,20)]; I=[(0,-26),(0,-68),(0,-108)]
    h=ohrform(P,T(*t([(-44,-46)])[0],w-34,s*.95),I); v=ohrform(P,T(*t([(-10,-58)])[0],w-12,s),I)
    g=ueber(h,v,8); g=union(g,k)
    g=g.difference(kreis(*t([(36,-20)])[0],13*s))
    return schnauze(g,t,s)
def kopf_widder(x,y,w=4,s=1.08):
    t=T(x,y,w,s); k=form(t(KOPF)).difference(kreis(*t([(44,-18)])[0],13*s)); k=schnauze(k,t,s)
    o=form(t([(-26,-80),(-2,-64),(6,-28),(0,24),(-8,80),(-32,114),(-60,102),(-66,50),(-62,-4),(-54,-54)]))
    return k,o
def kopf_vorn(x,y,s=1.0):
    t=T(x,y,0,s)
    k=form(t([(0,-72),(44,-62),(74,-26),(86,18),(72,54),(38,72),(0,76),(-38,72),(-72,54),(-86,18),(-74,-26),(-44,-62)]))
    P=[(-20,24),(-31,-30),(-24,-82),(0,-104),(24,-82),(31,-30),(20,24)]; I=[(0,-22),(0,-50),(0,-76)]
    g=union(k,ohrform(P,T(*t([(-36,-52)])[0],-13,s),I,(4,9,5)),ohrform(P,T(*t([(36,-52)])[0],13,s),I,(4,9,5)))
    for e in(-1,1):
        g=g.difference(oval(*t([(e*40,-2)])[0],12*s,14*s))
        g=g.difference(strich(t([(0,40),(e*9,51),(e*24,46)]),6.5))
    g=g.difference(form(t([(-13,20),(0,17),(13,20),(9,30),(0,36),(-9,30)])))
    return g.difference(strich(t([(0,30),(0,42)]),6.5))
def rumpf(brust=0):
    r=form([(112,400),(128,326),(186,272),(262,250),(330,256),(376,296),(386,360),(370,430),(362,484,1),(160,484,1),(124,456)])
    vp=pfote(318,408,484,40)
    hb=form([(144,412),(168,352),(222,334),(268,362),(276,414),(262,446,1),(298,448),(314,466),(308,484,1),(178,484,1),(150,456)])
    g=ueber(r,vp,8); g=ueber(g,hb,8)
    return flausch(98,412,40).difference(r.union(hb).buffer(8)).union(g)
KUGEL=[(-88,4),(-76,-48),(-36,-82),(18,-86),(64,-64),(92,-28),(103,4),(101,32),(84,56),(48,72),(-4,78),(-58,62)]
def kopf_zwerg(x,y,w=4,s=1.22):
    t=T(x,y,w,s); k=form(t(KUGEL))
    P=[(-16,18),(-25,-26),(-20,-62),(0,-80),(20,-62),(25,-26),(16,18)]; I=[(0,-18),(0,-38),(0,-56)]
    h=ohrform(P,T(*t([(-46,-60)])[0],w-34,s),I,(3,7,4)); v=ohrform(P,T(*t([(-8,-72)])[0],w-8,s),I,(3,7,4))
    g=ueber(h,v,8); g=union(g,k).difference(kreis(*t([(34,-12)])[0],15*s))
    return schnauze(g,t,s,-13,2)
def rumpf_kugel():
    r=form([(96,420),(106,350),(160,292),(240,270),(320,276),(378,320),(390,390),(376,440),(362,484,1),(150,484,1),(110,462)])
    vp=pfote(322,408,484,36)
    hb=form([(136,424),(158,372),(212,352),(262,378),(274,424),(262,452,1),(296,452),(312,468),(306,484,1),(170,484,1),(142,460)])
    g=ueber(r,vp,8); g=ueber(g,hb,8)
    return flausch(86,424,42).difference(r.union(hb).buffer(8)).union(g)
def k4(): return ueber(rumpf_kugel(),kopf_zwerg(306,232),8)
def k1(): return ueber(rumpf(),kopf_wild(338,208),8)
def k2():
    k,o=kopf_widder(332,206); return ueber(ueber(rumpf(),k,8),o,8)
def kopf_knick(x,y,s=1.0):
    """von vorn, rechtes Ohr lang und gerade, linkes Ohr mit Knick nach außen (22.12., damit man das Kaninchen klein erkennt)"""
    t=T(x,y,0,s)
    k=form(t([(0,-72),(44,-62),(74,-26),(86,18),(72,54),(38,72),(0,76),(-38,72),(-72,54),(-86,18),(-74,-26),(-44,-62)]))
    lang=ohrform([(-20,24),(-34,-50),(-32,-130),(-16,-188),(2,-204),(20,-186),(34,-130),(33,-50),(20,24)],T(*t([(36,-50)])[0],11,s),[(0,-30),(0,-95),(0,-160)],(4,11,5))
    u=rohr([(*q,r*s) for q,r in zip(t([(-34,-40),(-44,-90),(-56,-140),(-70,-166)]),(20,29,30,24))])
    u=u.difference(rohr([(*q,r*s) for q,r in zip(t([(-39,-78),(-47,-108),(-54,-130)]),(4,9,6))]))
    kl=form(t([(-46,-190),(-84,-196),(-122,-168),(-146,-122),(-152,-84,1),(-116,-92),(-84,-116),(-56,-148),(-40,-170)]))
    g=union(k,lang,ueber(u,kl,8))
    for e in(-1,1):
        g=g.difference(oval(*t([(e*40,-2)])[0],13*s,15*s))
        g=g.difference(strich(t([(0,40),(e*9,51),(e*24,46)]),6.5))
    g=g.difference(form(t([(-13,20),(0,17),(13,20),(9,30),(0,36),(-9,30)])))
    return g.difference(strich(t([(0,30),(0,42)]),6.5))
def kopf_lang(x,y,s=1.0):
    """von vorn, beide Ohren lang und gerade (22.12. abends, statt Knickohr)"""
    t=T(x,y,0,s)
    k=form(t([(0,-72),(44,-62),(74,-26),(86,18),(72,54),(38,72),(0,76),(-38,72),(-72,54),(-86,18),(-74,-26),(-44,-62)]))
    P=[(-20,24),(-34,-50),(-32,-130),(-16,-188),(0,-204),(16,-188),(32,-130),(34,-50),(20,24)]; I=[(0,-30),(0,-95),(0,-160)]
    g=union(k,ohrform(P,T(*t([(40,-48)])[0],13,s),I,(4,11,5)),ohrform(P,T(*t([(-40,-48)])[0],-13,s),I,(4,11,5)))
    for e in(-1,1):
        g=g.difference(oval(*t([(e*40,-2)])[0],13*s,15*s))
        g=g.difference(strich(t([(0,40),(e*9,51),(e*24,46)]),6.5))
    g=g.difference(form(t([(-13,20),(0,17),(13,20),(9,30),(0,36),(-9,30)])))
    return g.difference(strich(t([(0,30),(0,42)]),6.5))
def k3(): return ueber(rumpf(),kopf_lang(322,232,1.12),8)
if __name__=='__main__':
    for n,f in dict(k1=k1,k2=k2,k3=k3,k4=k4).items():
        if len(sys.argv)<2 or n in sys.argv[1:]: schreibe(n,f(),1.8)
