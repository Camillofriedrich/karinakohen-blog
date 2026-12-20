import re, random, math
names={'elefant':'GiElephant','affe':'FluentMonkey','kamel':'GiCamel','drache':'FaDragon','fuchs':'GiFox','hase':'GiRabbit','schildkroete':'GiTortoise'}
sym=[]
for k,f in names.items():
    s=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'tiere',f+'.svg')).read()
    vb=re.search(r'viewBox="([^"]+)"',s).group(1)
    paths=''.join('<path d="%s"/>'%d for d in re.findall(r'<path[^>]*\sd="([^"]+)"',s))
    paths=re.sub(r'\s(stroke|fill)="[^"]*"','',paths)
    sym.append(f'<symbol id="{k}" viewBox="{vb}">{paths}</symbol>')
COLS,ROWS,DX,DY=16,8,36,104
W,H=COLS*DX,ROWS*DY
random.seed(7)
animals=list(names)
# Zufällige, aber nicht benachbart gleiche Anordnung
grid={}
def ok(c,r,a):
    for dc in (-2,-1,1,2):
        if grid.get(((c+dc)%COLS,r))==a: return False
    for dc in (-1,0,1):
        for dr in (-1,1):
            if grid.get(((c+dc)%COLS,(r+dr)%ROWS))==a: return False
    return True
for attempt in range(2000):
    grid={}; fail=False
    for r in range(ROWS):
        for c in range(COLS):
            opts=[a for a in animals if ok(c,r,a)]
            if not opts: fail=True; break
            grid[(c,r)]=random.choice(opts)
        if fail: break
    if not fail: break
print('attempts',attempt)
size=9
uses=[];trail=[];leaves=[]
def ranke(cx,y0,y1,phase):
    # Pékin: drei gerade Haarlinien, unterbrochen vom Motiv
    trail.append(f'M{cx:.1f} {y0:.1f}V{y1:.1f}')
for (c,r),a in grid.items():
    cx=c*DX+DX/2; cy=r*DY+(DY/2 if c%2 else 0)+DY/4
    flip=random.random()<.5
    for oy in (-H,0,H):
        y=cy+oy
        if y+DY < 0 or y-DY > H: continue
        if flip:
            uses.append(f'<use href="#{a}" width="{size}" height="{size}" transform="translate({cx+size/2:.1f} {y-size/2:.1f}) scale(-1 1)"/>')
        else:
            uses.append(f'<use href="#{a}" x="{cx-size/2:.1f}" y="{y-size/2:.1f}" width="{size}" height="{size}"/>')
        ranke(cx,y+size/2+6,y+DY-size/2-6,phase=0)
def svg(animal_col,trail_col,deckung=1):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
      f'<!-- Tiermotive: game-icons.net (CC BY 3.0); Drache: Font Awesome Free (CC BY 4.0); Affe: Microsoft Fluent Emoji (MIT) -->'
      f'<defs>{"".join(sym)}</defs>'
      +
      f'<g opacity="{deckung}">'
      f'<g fill="none" stroke="{trail_col}" stroke-width=".6"><path d="{" ".join(trail)}"/></g>'
      f'<g fill="{trail_col}">{"".join(leaves)}</g>'
      f'<g fill="{animal_col}">{"".join(uses)}</g></g></svg>')
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','assets','img','tapete.svg'),'w').write(svg('#A8432A','#A8432A',.4))  # seit 20.12.: Rostrot, 40 % Deckung (60 % war Camilo zu intensiv) (vorher blass #D5CCBC/#DFD8CB)
open('/tmp/tapete_dunkel.svg','w').write(svg('#1A1A1A','#555'))
print(W,H)
