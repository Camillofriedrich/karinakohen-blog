"""Fliegende Weihnachtstiere in Bewegung (22.12.2026): Köpfe unverändert aus den Tapeten-Tieren, Körper neu im Sprung/Lauf.
Elefant, Kamel, Fuchs nach game-icons.net (CC BY 3.0, bearbeitet), Affe nach Microsoft Fluent Emoji (MIT, bearbeitet), Kaninchen eigene Zeichnung.
Aufruf im Ordner werkzeuge/zeichnen: python3 sprung.py  -> schreibt ../tiere/sprung/<tier>.svg und druckt die Mützen-Werte."""
import pathlib, re, subprocess, sys
from d import *
import d as D
from hase import oval, flausch
from kanin import kopf_knick
TIERE = pathlib.Path(__file__).resolve().parent.parent / 'tiere'
def lade(name):
    s = (TIERE / f'{name}.svg').read_text(); vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    p = ''.join(f'<path d="{q}"/>' for q in re.findall(r'<path[^>]*\sd="([^"]+)"', s)); k = 512 / vb[2]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="{-R} {-R} {512+2*R} {512+2*R}"><rect x="{-R}" y="{-R}" width="900" height="900" fill="#fff"/><g transform="scale({k})">{p}</g></svg>'
    png = subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True, check=True).stdout
    return G(cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_GRAYSCALE) < 128)
def bein(*P): return rohr(P)
def kamel():
    m = lade('GiCamel')
    k = m.difference(poly([(-80,262),(400,262),(400,600),(-80,600)])).difference(poly([(-80,225),(24,225),(24,400),(-80,400)]))
    bauch = form([(18,200),(60,240),(150,276),(250,272),(330,240,1),(330,180,1),(20,180,1)])
    huf = lambda x,y,w,s=1: form(dreh([(-13,-12,1),(12,-14),(40,2),(46,14,1),(-14,14,1)],w,s,x,y))
    hn = union(bein((78,215,58),(48,290,30),(18,338,15)),kreis(12,346,19),bein((12,346,13),(-24,392,11),(-46,424,11)),huf(-50,428,62))
    hf = union(bein((120,250,34),(104,315,20),(78,362,13)),kreis(74,370,18),bein((74,370,12),(46,418,10),(26,452,10)),huf(22,456,58))
    vn = union(bein((296,215,44),(352,276,22),(392,300,14)),kreis(400,304,19),bein((400,304,13),(446,330,11),(482,346,11)),huf(486,348,12))
    vf = union(bein((262,250,32),(306,318,18),(344,346,13)),kreis(350,350,18),bein((350,350,12),(388,384,10),(420,404,10)),huf(424,406,20))
    schw = union(bein((30,196,13),(-10,196,9),(-42,222,8)),form([(-36,212,1),(-62,232),(-74,270,1),(-44,250),(-26,226,1)]))
    k = union(k,bauch)
    g = ueber(union(vf,hf,schw),k,0)
    g = ueber(ueber(g,hn,7),vn,7)
    return union(g,k.buffer(-9),k.intersection(poly([(330,-80),(600,-80),(600,262),(330,262)]))), (410,18,-12,.99)
def ohne_stosszahn(m):
    """Stoßzahn weg, Rüssel geht ohne Lücke vom Kopf bis zur Spitze durch (22.12.)"""
    n, teile = cv2.connectedComponents(m.m.astype(np.uint8))
    m = G(m.m & (teile != teile[int((230+R)*S), int((400+R)*S)]))
    return m.union(form([(350,215,1),(356,172,1),(384,166,1),(405,184,1),(478,238,1),(480,270),(477,304,1),(439,292,1),(437,268),(425,247),(404,236),(380,236),(364,246,1)]))
def elefant():
    m = ohne_stosszahn(lade('GiElephant'))
    k = m.difference(poly([(-80,296),(346,296),(346,600),(-80,600)])).difference(poly([(-80,250),(45,250),(45,400),(-80,400)]))
    bauch = form([(28,190),(60,290),(140,322),(230,322),(318,290,1),(262,200,1)])
    fuss = lambda P: union(rohr(P))
    hn = bein((82,250,54),(48,330,40),(14,384,33)).union(form(dreh([(-36,-4,1),(36,-4,1),(38,30),(0,36),(-38,30)],34,1,4,394)))
    hf = bein((160,285,40),(156,345,32),(128,392,29)).union(form(dreh([(-31,-4,1),(31,-4,1),(33,24),(0,30),(-33,24)],34,1,120,400)))
    vn = bein((280,250,46),(318,328,36),(300,388,31)).union(form(dreh([(-33,-4,1),(33,-4,1),(35,26),(0,32),(-35,26)],18,1,297,396)))
    vf = bein((230,290,36),(246,350,29),(216,392,27)).union(form(dreh([(-29,-4,1),(29,-4,1),(31,22),(0,28),(-31,22)],30,1,210,398)))
    schw = union(bein((38,176,10),(-2,178,7),(-32,206,6)),form([(-28,198,1),(-50,214),(-58,246,1),(-34,232),(-18,208,1)]))
    k = union(k,bauch.difference(m.buffer(0)).intersection(poly([(0,190),(330,190),(330,330),(0,330)])))
    kopf = m.intersection(poly([(345,60),(345,86),(276,121),(263,142),(267,182),(281,229),(301,251),(345,274),(345,420),(560,420),(560,60)]))
    # Spalt zwischen Kopf und Rumpf freihalten
    k = k.difference(kopf.buffer(10)).union(kopf)
    g = union(vf,hf,schw).difference(kopf.buffer(10))
    g = ueber(g,k,0); hn=hn.difference(kopf.buffer(10)); vn=vn.difference(kopf.buffer(10))
    g = ueber(ueber(g,hn,8),vn,8)
    oben = k.intersection(poly([(-80,-80),(600,-80),(600,270),(-80,270)]))
    return union(g,oben), (392,96,6,1.4)
def fuchs():
    m = lade('GiFox')
    kopf = m.intersection(union(poly([(190,0),(470,0),(470,229),(190,229)]).difference(poly([(230,212),(296,212),(306,240),(230,240)])).difference(poly([(366,212),(440,212),(440,240),(362,240)])),poly([(303,215),(361,215),(361,260),(303,260)])))
    hell = form([(226,200,1),(262,212),(300,262),(332,272),(372,272),(450,268,1),(450,200,1)])
    r = rohr([(330,250,62),(250,276,66),(160,296,56),(100,306,52)])
    pf = lambda x,y,w,s=1: oval(x,y,23*s,12*s,w)
    vn = union(bein((330,282,36),(396,332,20),(452,346,14)),pf(462,350,12))
    vf = union(bein((292,300,34),(346,372,18),(398,394,13)),pf(408,398,14))
    hn = union(bein((104,306,50),(64,358,28),(14,392,16),(-26,420,12)),pf(-32,424,-34))
    hf = union(bein((140,320,40),(118,384,20),(74,424,13)),pf(66,430,-32))
    schw = form([(84,262,1),(40,216),(-10,186),(-52,150),(-74,108,1),(-78,170),(-62,226),(-22,264),(40,284),(80,300,1)])
    schw = schw.difference(rohr([(-90,196,4.5),(-62,186,4.5),(-44,200,4.5),(-30,180,4.5),(-10,196,4.5),(-14,150,4.5)]))
    g = union(vf,hf); g = ueber(g,r,0); g = ueber(schw,g,9)
    g = ueber(ueber(g,hn,9),vn,9)
    g = g.difference(hell.buffer(2)).difference(kopf.buffer(10)).union(kopf)
    return g, (334,104,0,1.05)
def affe():
    m = lade('FluentMonkey')
    kopf = m.intersection(union(kreis(160,182,95),poly([(20,110),(76,110),(76,240),(20,240)]),poly([(0,0,),(1,0),(1,1)])))
    links = m.intersection(poly([(20,110),(76,110),(76,240),(20,240)])).m; c = 2*int(round((159.5+R)*S))   # rechtes Ohr = gespiegeltes linkes
    recht = np.zeros_like(links); xs = np.arange(N); q = c - xs; gut = (q >= 0) & (q < N); recht[:, gut] = links[:, q[gut]]
    kopf = kopf.union(G(recht))
    # Hüpfend mit geknickten Knien und Ellbogen (gestreckt sah er klein aus wie eine Krake)
    r = rohr([(206,250,52),(258,296,60),(318,338,64)])
    an = union(bein((200,286,33),(122,352,25),(58,312,19)),oval(46,300,25,21,40))
    bn = union(bein((322,342,66),(262,398,42),(222,420,31)),bein((222,420,30),(278,452,22),(318,476,18)),oval(296,488,44,16,8))
    bf = union(bein((352,352,48),(388,418,26),(420,452,17)),oval(404,464,36,14,14))
    schw = rohr([(362,322,20),(430,300,18),(462,244,18),(440,186,18),(414,140,18),(436,98,18),(474,106,17)])
    g = union(schw,r); g = ueber(bf,g,9)
    g = ueber(g,bn,9)
    g = ueber(g,an,9)
    voll = union(kreis(160,182,95),kreis(82,180,50),kreis(236,180,50))
    return g.difference(voll.buffer(9)).union(kopf), (157,95,-6,1.47)
def hase():
    # kleiner Hopser: runder Rücken, Hinterbein unter dem Körper geknickt, Vorderpfoten angezogen
    k = kopf_knick(372,232,1.04)
    r = form([(100,350),(112,276),(166,222),(246,208),(326,232),(372,290),(362,346),(300,376),(210,392),(136,392)])
    vb = union(rohr([(338,316,34),(384,362,20),(424,356,15)]),oval(434,353,20,14,-8))
    vh = union(rohr([(308,336,30),(338,392,18),(378,394,14)]),oval(386,393,18,13,0))
    hb = union(oval(184,326,74,68,-14),rohr([(214,360,42),(196,404,24),(136,418,18)]),rohr([(128,416,18),(184,446,17),(244,462,14)]))
    g = union(r,vh); g = ueber(g,vb,8); g = ueber(g,hb,8)
    g = flausch(82,290,38).difference(r.union(hb).buffer(8)).union(g)
    return ueber(g,k,8), (378,172,0,.96)
if __name__ == '__main__':
    ziel = TIERE / 'sprung'; ziel.mkdir(exist_ok=True)
    # ruhiger Elefant für die Tapete, ebenfalls ohne Stoßzahn
    if len(sys.argv) == 1 or 'elefant' in sys.argv[1:]: schreibe(str(TIERE / 'ElefantOhneStosszahn'), ohne_stosszahn(lade('GiElephant')), .8)
    for n, f in dict(elefant=elefant, kamel=kamel, fuchs=fuchs, affe=affe, hase=hase).items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        g, (x, y, w, s) = f()
        k, ox, oy = schreibe(str(ziel / n), g, 1.4)
        print(f"    '{n}': ({x*k+ox:.0f}, {y*k+oy:.0f}, {w}, {s*k:.2f}),")
