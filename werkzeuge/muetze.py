"""Zeichnet die Weihnachtsmütze auf das Wackelbild.

Aufruf:  python3 werkzeuge/muetze.py assets/uploads/camilo.webp assets/uploads/camilo-weihnachten.webp
Braucht Playwright/Chromium zum Zeichnen. P = Platz oben; Form der Mütze im SVG unten.
"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
from PIL import Image
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
P = 72  # Platz oben für die Mütze
W, H = 476, 560 + P
b64 = base64.b64encode(SRC.read_bytes()).decode()
def y(v): return v + P
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="rot" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#E0393B"/><stop offset=".55" stop-color="#C4161C"/><stop offset="1" stop-color="#8E0F14"/>
  </linearGradient>
  <linearGradient id="fell" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#F4F1EC"/><stop offset="1" stop-color="#DAD4CB"/>
  </linearGradient>
  <radialGradient id="bommel" cx=".4" cy=".35" r=".7">
    <stop offset="0" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#F1EDE6"/><stop offset="1" stop-color="#D6CFC4"/>
  </radialGradient>
  <filter id="flausch" x="-20%" y="-40%" width="140%" height="180%">
    <feTurbulence type="fractalNoise" baseFrequency=".22" numOctaves="2" seed="3"/>
    <feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="weich"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<image href="data:image/webp;base64,{b64}" x="0" y="{P}" width="476" height="560"/>
<g transform="rotate(-6 160 {y(30)})">
  <ellipse cx="160" cy="{y(58)}" rx="60" ry="9" fill="#000" opacity=".28" filter="url(#weich)"/>
  <path d="M102,{y(26)} C100,{y(-14)} 128,{y(-56)} 186,{y(-60)} C222,{y(-62)} 248,{y(-46)} 260,{y(-20)}
           C248,{y(-34)} 230,{y(-38)} 220,{y(-28)} C212,{y(-18)} 220,{y(4)} 222,{y(26)} Z" fill="url(#rot)"/>
  <path d="M136,{y(-26)} C150,{y(-42)} 168,{y(-50)} 192,{y(-50)}" fill="none" stroke="#F0585A" stroke-width="5" stroke-linecap="round" opacity=".55"/>
  <path d="M202,{y(2)} C204,{y(-14)} 212,{y(-26)} 226,{y(-32)}" fill="none" stroke="#7A0B10" stroke-width="4" stroke-linecap="round" opacity=".35"/>
  <path d="M92,{y(22)} C120,{y(11)} 198,{y(9)} 228,{y(20)} C234,{y(32)} 234,{y(46)} 228,{y(56)}
           C194,{y(45)} 126,{y(47)} 94,{y(58)} C86,{y(47)} 86,{y(32)} 92,{y(22)} Z" fill="url(#fell)" filter="url(#flausch)"/>
  <circle cx="263" cy="{y(-14)}" r="16" fill="url(#bommel)" filter="url(#flausch)"/>
</g>
</svg>'''
html = f'<html><body style="margin:0;background:transparent">{svg}</body></html>'
t = OUT.with_suffix('.html'); t.write_text(html)
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(viewport={'width': W, 'height': H})
    pg.goto('file://' + str(t.resolve())); pg.wait_for_timeout(200)
    png = OUT.with_suffix('.png'); pg.screenshot(path=str(png), omit_background=True, clip={'x':0,'y':0,'width':W,'height':H}); br.close()
Image.open(png).save(OUT, 'WEBP', quality=90, method=6)
