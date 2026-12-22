import math, numpy as np, cv2
from skimage import measure
S=6; R=80; N=(512+2*R)*S
def _px(P): return np.round((np.array(P,float)+R)*S*16).astype(np.int32).reshape(-1,1,2)
class G:
    def __init__(s,m): s.m=m
    def union(s,o): return G(s.m|o.m)
    def difference(s,o): return G(s.m&~o.m)
    def intersection(s,o): return G(s.m&o.m)
    def buffer(s,r):
        if r==0: return s
        if r>0: return G(cv2.distanceTransform((~s.m).astype(np.uint8),cv2.DIST_L2,5)<=r*S)
        return G(cv2.distanceTransform(s.m.astype(np.uint8),cv2.DIST_L2,5)>-r*S)
def leer(): return G(np.zeros((N,N),bool))
def poly(P):
    m=np.zeros((N,N),np.uint8); cv2.fillPoly(m,[_px(P)],1,cv2.LINE_8,4); return G(m>0)
def kreis(x,y,r):
    return poly([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*math.pi,72,endpoint=False)])
def union(*g):
    o=g[0]
    for a in g[1:]: o=o.union(a)
    return o
def cr(P,closed=False,n=14):
    P=[np.array(p[:2],float) for p in P]; out=[]
    M=len(P)
    if M==2 and not closed: return [tuple(P[0]),tuple(P[1])]
    for i in range(M if closed else M-1):
        p1,p2=P[i],P[(i+1)%M]
        p0=P[i-1] if (closed or i>0) else 2*p1-p2
        p3=P[(i+2)%M] if (closed or i+2<M) else 2*p2-p1
        d=[max(np.linalg.norm(b-a)**.5,1e-3) for a,b in((p0,p1),(p1,p2),(p2,p3))]
        m1=(p1-p0)/d[0]-(p2-p0)/(d[0]+d[1])+(p2-p1)/d[1]
        m2=(p2-p1)/d[1]-(p3-p1)/(d[1]+d[2])+(p3-p2)/d[2]
        m1*=d[1];m2*=d[1]
        for k in range(n):
            t=k/n
            out.append(tuple((2*t**3-3*t*t+1)*p1+(t**3-2*t*t+t)*m1+(-2*t**3+3*t*t)*p2+(t**3-t*t)*m2))
    if not closed: out.append(tuple(P[-1]))
    return out
def form(P):
    """geschlossene Form; Punkt mit drittem Wert = Ecke"""
    ec=[i for i,p in enumerate(P) if len(p)>2]
    if not ec: return poly(cr(P,True))
    P=P[ec[0]:]+P[:ec[0]]+[P[ec[0]]]; out=[]; s=[P[0]]
    for p in P[1:]:
        s.append(p)
        if len(p)>2: out+=cr(s)[:-1]; s=[p]
    return poly(out)
def rohr(P):
    """Linie mit veränderlicher Dicke: (x,y,radius)"""
    c=cr([p[:2] for p in P]); r=np.interp(np.linspace(0,len(P)-1,len(c)),range(len(P)),[p[2] for p in P])
    r=np.convolve(np.pad(r,6,mode='edge'),np.ones(13)/13,'valid')
    m=np.zeros((N,N),np.uint8); ks=[]
    for a,b in zip(c,r):
        ks.append(np.array([(a[0]+max(b,.4)*math.cos(w),a[1]+max(b,.4)*math.sin(w)) for w in np.linspace(0,2*math.pi,48,endpoint=False)]))
    for a,b in zip(ks,ks[1:]):
        cv2.fillConvexPoly(m,cv2.convexHull(_px(np.vstack([a,b]))),1,cv2.LINE_8,4)
    return G(m>0)
def strich(P,w): return rohr([(x,y,w/2) for x,y in P])
def ueber(hinten,vorn,luecke): return hinten.difference(vorn.buffer(luecke)).union(vorn)
def dreh(P,w,s=1,x=0,y=0):
    a=math.radians(w); return [(x+s*(p[0]*math.cos(a)-p[1]*math.sin(a)),y+s*(p[0]*math.sin(a)+p[1]*math.cos(a)),*p[2:]) for p in P]
def schreibe(name,g,weich=1.6):
    f=cv2.GaussianBlur(np.pad(g.m,4).astype(np.float32),(0,0),weich*S)
    ys,xs=np.nonzero(f>.5); s=max(np.ptp(xs),np.ptp(ys)); k=488/s
    ox,oy=256-k*(xs.min()+xs.max())/2,256-k*(ys.min()+ys.max())/2
    T=[]
    for c in measure.find_contours(f,.5):
        c=np.array([(q[1]*k+ox,q[0]*k+oy) for q in c])
        a=.5*np.sum(c[:-1,0]*c[1:,1]-c[1:,0]*c[:-1,1])
        if abs(a)<30: continue
        c=measure.approximate_polygon(c,.15)
        T.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in c[:-1])+'Z')
    p=''.join(T)
    open(name+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="{p}"/></svg>')
    print(name,len(p),'Zeichen')
    # Umrechnung Zeichen-Koordinaten -> Bild: x*k+ox
    e=k*S; v=k*(R*S+4)
    return e, v+ox, v+oy
