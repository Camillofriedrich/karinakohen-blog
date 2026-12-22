import re, random, math
names={'elefant':'ElefantOhneStosszahn','affe':'FluentMonkey','kamel':'GiCamel','drache':'Drache','fuchs':'GiFox','hase':'Kaninchen','schildkroete':'GiTortoise'}
sym=[]
for k,f in names.items():
    s=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'tiere',f+'.svg')).read()
    vb=re.search(r'viewBox="([^"]+)"',s).group(1)
    paths=''.join('<path d="%s"/>'%d for d in re.findall(r'<path[^>]*\sd="([^"]+)"',s))
    paths=re.sub(r'\s(stroke|fill)="[^"]*"','',paths)
    sym.append(f'<symbol id="{k}" viewBox="{vb}">{paths}</symbol>')
COLS,ROWS,DX,DY=16,8,54,125  # seit 20.12. abends: Linienabstand x1,5 (36->54), Tierabstand x1,2 (104->125)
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
# Goldene Raute um jedes Tier (seit 20.12., Camilos Wahl): Spitzen oben/unten, darüber und darunter
# je ein goldener Punkt mit Abstand zur Raute und zur Linie; die Linie endet vor dem Punkt.
GOLD='#B8913A'; GOLD_DECKUNG=.3
RAUTE_H, RAUTE_B = 10.5, 8.5      # halbe Höhe / halbe Breite der Raute
PUNKT_R, ABSTAND = .9, 2.2        # Punkt-Radius, Abstand Raute–Punkt und Punkt–Linie
PUNKT_Y = RAUTE_H + ABSTAND + PUNKT_R
LINIE_AB = PUNKT_Y + PUNKT_R + ABSTAND   # Abstand Tiermitte – Linienende
uses=[];trail=[];leaves=[];rauten=[];punkte=[]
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
        ranke(cx,y+LINIE_AB,y+DY-LINIE_AB,phase=0)
        rauten.append(f'M{cx:.1f} {y-RAUTE_H:.1f}L{cx+RAUTE_B:.1f} {y:.1f}L{cx:.1f} {y+RAUTE_H:.1f}L{cx-RAUTE_B:.1f} {y:.1f}Z')
        punkte += [f'<circle cx="{cx:.1f}" cy="{y-PUNKT_Y:.1f}" r="{PUNKT_R}"/>', f'<circle cx="{cx:.1f}" cy="{y+PUNKT_Y:.1f}" r="{PUNKT_R}"/>']
RAUTE_DECKUNG=.22  # seit 22.12.: Rauten und Punkte rostrot, Linien gold (vorher umgekehrt)
def svg(animal_col,trail_col,deckung=1,dunkel=False):
    if dunkel:  # dunkle Ansicht/Nacht: wie bis 22.12. – Linien rostrot, Rauten und Punkte gold
        LF,LD,RF,RD=trail_col,deckung,GOLD,GOLD_DECKUNG
    else:
        LF,LD,RF,RD=GOLD,GOLD_DECKUNG,trail_col,RAUTE_DECKUNG
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
      f'<!-- Tiermotive: game-icons.net (CC BY 3.0); Drache und Kaninchen: eigene Zeichnung; Affe: Microsoft Fluent Emoji (MIT) -->'
      f'<defs>{"".join(sym)}</defs>'
      f'<g opacity="{LD}"><g fill="none" stroke="{LF}" stroke-width=".6"><path d="{" ".join(trail)}"/></g>'
      f'<g fill="{LF}">{"".join(leaves)}</g></g>'
      f'<g opacity="{deckung}"><g fill="{animal_col}">{"".join(uses)}</g></g>'
      f'<g opacity="{RD}"><path fill="none" stroke="{RF}" stroke-width=".6" d="{" ".join(rauten)}"/>'
      f'<g fill="{RF}">{"".join(punkte)}</g></g></svg>')
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','assets','img','tapete.svg'),'w').write(svg('#A8432A','#A8432A',.2))  # seit 20.12.: Rostrot, 20 % Deckung (60 % zu intensiv, dann 40, 30, 20 %) (vorher blass #D5CCBC/#DFD8CB)
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','assets','img','tapete-dunkel.svg'),'w').write(svg('#A8432A','#A8432A',.2,dunkel=True))  # seit 22.12. für html.dunkel/html.nacht
print(W,H)
