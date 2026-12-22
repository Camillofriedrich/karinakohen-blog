from d import *
import sys
def kopf(x=370,y=150,w=0,s=1):
    t=lambda P:dreh([(p[0]-370,p[1]-150,*p[2:]) for p in P],w,s,x,y)
    k=form(t([(268,170),(284,118),(324,88),(364,90),(394,112),(428,106),(458,116),(475,144),(460,172),(432,192),(392,208),(344,220),(296,214)]))
    h1=form(t([(292,136,1),(258,100),(214,58,1),(276,62),(334,96,1)]))
    h2=form(t([(322,98,1),(308,66),(286,28,1),(336,50),(364,96,1)]))
    ohr=form(t([(292,172,1),(262,172),(224,156,1),(240,196),(296,218,1)]))
    k=union(k,ohr,h1,h2)
    k=k.difference(strich(t([(495,164),(446,170),(408,168),(376,154)]),9*s**.3))
    k=k.difference(form(t([(334,134,1),(354,124),(374,140,1),(352,146)])))
    return k.difference(kreis(*dreh([(449-370,135-150)],w,s,x,y)[0],5.5))
def fluegel(vorn,hg,f,hinten=None,tiefe=.24,br=8):
    """vorn: Vorderkante Schulter->Handgelenk; hg Handgelenk; f Fingerspitzen; letzte = Ansatz am Rücken"""
    P=[(*vorn[0],1),*vorn[1:],(*hg,1)]
    a=f[0]; P+=[((hg[0]+a[0])/2,(hg[1]+a[1])/2-16),(*a,1)]
    for a,b in zip(f,f[1:]):
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        P+=[(mx+(hg[0]-mx)*tiefe,my+(hg[1]-my)*tiefe),(*b,1)]
    P[-1]=(*f[-1],1)
    if hinten: P+=hinten
    g=form(P)
    u=np.array(hg)
    g=g.union(form([(u[0]-14,u[1]+12,1),(u[0]-4,u[1]-6),(u[0]+10,u[1]-34,1),(u[0]+14,u[1]-4),(u[0]+12,u[1]+24,1)]))
    for q in f[1:-1]:
        a=u*.80+np.array(q)*.20; b=u*.12+np.array(q)*.88
        g=g.difference(strich([tuple(a),tuple((a+b)/2-5),tuple(b)],br))
    return g
PF=[(0,14,1),(-36,22,1),(-15,-14),(0,-54,1),(15,-14),(36,22,1)]
def pfeil(x,y,w,s=1): return form(dreh(PF,w,s,x,y))
def fuss(x,y,s=1,h=30):  # flache Sohle bei y, Zehen nach rechts
    return form([(x-18*s,y,1),(x-19*s,y-h*s),(x+14*s,y-h*s-6*s),(x+44*s,y-20*s),(x+56*s,y,1)])
def glatt(g,x0,y0,x1,y1,r=12):
    """kleine Kerben in einem Bereich schließen"""
    k=poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    return g.union(g.buffer(r).buffer(-r).intersection(k))
def kopfdran(g,fl,k,l=9):
    """Flügel über den Körper, mit Abstand zum Kopf; dann Kopf"""
    fl=fl.difference(k.buffer(l+2))
    return union(ueber(g,fl,l),k)
def sitzend():
    rumpf=rohr([(314,186,42),(316,240,37),(312,300,54),(286,384,72),(240,424,66)])
    vb=union(rohr([(322,340,36),(340,404,23),(338,464,18)]),fuss(340,486))
    hb=form([(168,424),(190,366),(244,350),(288,390),(284,440),(262,460,1),(306,456),(330,486,1),(206,486,1)])
    schw=rohr([(220,440,46),(152,464,30),(84,452,22),(40,404,16),(42,356,11),(56,338,8)])
    fl=fluegel([(284,300),(248,226),(200,150)],(160,72),[(4,128),(26,228),(100,304),(206,346)],[(250,340)])
    g=union(schw,pfeil(62,330,34,1.05),rumpf,vb)
    g=ueber(g,hb,9)
    return kopfdran(g,fl,kopf(374,150))
def laufend():
    rumpf=rohr([(356,176,40),(350,236,37),(318,302,56),(240,322,60),(168,328,54)])
    b=lambda x0,y0,r0,x1,x2,xf:union(rohr([(x0,y0,r0),(x1,404,21),(x2,462,17)]),fuss(xf,484,.92))
    vv,vh=b(326,330,36,350,350,352),b(300,336,30,286,272,274)
    hv,hh=b(168,338,46,176,150,152),b(146,336,34,104,82,84)
    schw=rohr([(166,322,50),(100,326,30),(34,302,20),(-2,256,14),(2,216,10),(12,200,8)])
    fl=fluegel([(298,290),(272,212),(236,140)],(204,56),[(52,82),(66,178),(130,238),(212,306)],[(258,314)])
    g=union(schw,pfeil(18,192,36,1),vh,hh,rumpf)
    g=union(ueber(g,union(vv,hv),9),rumpf.buffer(-8))
    g=glatt(glatt(g,358,270,400,370,16),196,350,240,400)
    return kopfdran(g,fl,kopf(414,140))
def fliegend():
    rumpf=rohr([(352,232,38),(332,280,40),(290,314,54),(222,334,50),(166,350,36)])
    schw=rohr([(214,342,46),(136,364,31),(78,364,19),(34,336,13),(8,318,9)])
    hb=union(rohr([(200,362,38),(212,408,23),(172,434,15),(142,440,12)]),form([(168,418,1),(140,422),(102,424,1),(122,440),(106,464,1),(150,458),(184,446,1)]))
    vb=union(rohr([(304,330,32),(338,378,17),(318,406,13)]),form([(330,388,1),(306,390),(276,390,1),(294,404),(280,424,1),(312,422),(336,410,1)]))
    fl=fluegel([(300,286),(282,200),(246,112)],(216,24),[(24,22),(38,146),(96,236),(196,318)],[(250,320)],tiefe=.26)
    g=union(schw,pfeil(-2,312,-62,1.1),vb,rumpf)
    g=ueber(g,hb,9)
    return kopfdran(g,fl,kopf(420,180,4,1.08))
if __name__=='__main__':
    for n,f in dict(a=sitzend,b=laufend,c=fliegend).items():
        if len(sys.argv)<2 or n in sys.argv[1]: schreibe(n,f())
