"""Weihnachts-Tiere: Kopien der Tapeten-Tiere mit Mini-Weihnachtsmütze (rot-weiß).

Schreibt assets/img/weihnachten/<tier>.svg. Die Tapete selbst bleibt unverändert.
Die Tiere fliegen per assets/js/flieger.js hin und wieder über die Seite
(nur wenn in _config.yml `weihnachten: true` steht).

Aufruf aus dem Repo-Ordner:  python3 werkzeuge/weihnachten.py
"""
import math
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parent.parent
# Seit 22.12. ~15:50 fliegen eigene Fassungen im Sprung/Lauf (tiere/sprung/, gezeichnet von zeichnen/sprung.py, Köpfe unverändert);
# die Tapete behält die ruhigen Tiere.
TIERE = {'elefant': 'sprung/elefant', 'affe': 'sprung/affe', 'kamel': 'sprung/kamel', 'drache': 'Drache',
         'fuchs': 'sprung/fuchs', 'hase': 'sprung/hase', 'schildkroete': 'GiTortoise'}
FARBE_TIER = '#7D7364'

# Sitz der Mütze je Tier (in Koordinaten des Tier-Bildes): Mitte der Krempe x, y, Drehung, Größe
SITZ = {
    'elefant': (416, 109, 6, 1.26),
    'affe': (157, 66, -6, 1.42),
    'kamel': (405, 56, -12, 0.80),
    'drache':       (370, 138, 8, .74),    # 22.12.: eigener fliegender Drache
    'fuchs': (370, 143, 0, 0.91),
    'hase': (402, 210, 0, 1.00),
    'schildkroete': (450, 208, 10, 1.008),  # 1,8× größer
}

# Seitlich leeren Rand abschneiden (links, rechts): hochkant gezeichnete Tiere fliegen dadurch etwas größer
ENGER = {}

# Mütze in eigenen Koordinaten: Krempe mittig um (0, 0), Spitze kippt nach rechts
KEGEL = ('M-58,-4 C-60,-62 -24,-114 46,-110 C80,-106 100,-84 108,-48 '
         'C96,-70 72,-78 58,-62 C46,-48 44,-24 46,-4 Z')
KREMPE = ('M-68,-8 C-36,-20 36,-22 58,-10 C63,0 63,13 58,22 '
          'C24,12 -34,14 -66,24 C-73,14 -73,2 -68,-8 Z')
BOMMEL = (110, -44, 18)
MUETZE_BOX = (-74, -114, 130, 26)  # x0, y0, x1, y1 (inkl. Bommel)


def muetze(x, y, drehung, groesse):
    return (f'<g transform="translate({x} {y}) rotate({drehung}) scale({groesse})">'
            f'<path d="{KEGEL}" fill="#C4161C"/>'
            f'<path d="M-30,-56 C-12,-86 14,-98 44,-98" fill="none" stroke="#E8494B" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="{KREMPE}" fill="#FFFFFF" stroke="#C9BFB1" stroke-width="4"/>'
            f'<circle cx="{BOMMEL[0]}" cy="{BOMMEL[1]}" r="{BOMMEL[2]}" fill="#FFFFFF" stroke="#C9BFB1" stroke-width="4"/>'
            '</g>')


def ecken(x, y, drehung, groesse):
    a = math.radians(drehung)
    x0, y0, x1, y1 = MUETZE_BOX
    for px, py in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        px, py = px * groesse, py * groesse
        yield x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)


def main():
    ziel = REPO / 'assets/img/weihnachten'
    ziel.mkdir(parents=True, exist_ok=True)
    for name, datei in TIERE.items():
        s = (REPO / 'werkzeuge/tiere' / f'{datei}.svg').read_text()
        vx, vy, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', s).group(1).split())
        li, re_ = ENGER.get(name, (0, 0))
        vx, vw = vx + li, vw - li - re_
        pfade = ''.join(f'<path d="{d}"/>' for d in re.findall(r'<path[^>]*\sd="([^"]+)"', s))
        sitz = SITZ[name]
        xs, ys = zip(*ecken(*sitz))
        rand = vw * .008
        bx0, by0 = min(vx, *xs) - rand, min(vy, *ys) - rand
        bx1, by1 = max(vx + vw, *xs) + rand, max(vy + vh, *ys) + rand
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx0:.2f} {by0:.2f} {bx1 - bx0:.2f} {by1 - by0:.2f}">'
               '<!-- Tier: game-icons.net (CC BY 3.0); Drache und Kaninchen: eigene Zeichnung; Affe: Microsoft Fluent Emoji (MIT); Mütze ergänzt -->'
               f'<g fill="{FARBE_TIER}">{pfade}</g>{muetze(*sitz)}</svg>')
        (ziel / f'{name}.svg').write_text(svg)


if __name__ == '__main__':
    main()
