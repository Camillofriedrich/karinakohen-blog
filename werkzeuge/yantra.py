"""Kali-Yantra als Schlusszeichen am Ende jedes Textes (assets/img/yantra.svg).

Quadrat mit vier Toren (Bhupura), zwei Kreise, acht Lotusblätter, fünf nach unten
zeigende Dreiecke, Punkt in der Mitte (Bindu). Strichstärke ist für die Anzeige
in ca. 18 px Größe gewählt.

Aufruf aus dem Repo-Ordner:  python3 werkzeuge/yantra.py
"""
import math
import pathlib

def kali_yantra(groesse=200, farbe='#1A1A1A', strich=1.0, deck=1):
    c = groesse / 2; S = groesse
    teile = []
    # Bhupura: Quadrat mit vier Toren
    m, g, t = S * .04, S * .11, S * .045   # Rand, halbe Torbreite, Tortiefe
    def bhupura(o):
        a, b = m + o, S - m - o
        pts = [(a + t, a + t)]
        return (f'M{a+t},{c-g} H{a} V{c+g} H{a+t} V{b-t} H{c-g} V{b} H{c+g} V{b-t} H{b-t} V{c+g} H{b} V{c-g} H{b-t} V{a+t} '
                f'H{c+g} V{a} H{c-g} V{a+t} H{a+t} Z')
    teile.append(f'<path d="{bhupura(0)}"/>')
    teile.append(f'<path d="{bhupura(S*.025)}" stroke-opacity=".5"/>')
    teile.append(f'<circle cx="{c}" cy="{c}" r="{S*.36}"/>')
    teile.append(f'<circle cx="{c}" cy="{c}" r="{S*.335}"/>')
    # acht Lotusblätter
    r0, r1 = S * .235, S * .335
    for i in range(8):
        w = math.radians(i * 45 - 90)
        w1, w2 = w - math.radians(22.5), w + math.radians(22.5)
        x0, y0 = c + r0 * math.cos(w1), c + r0 * math.sin(w1)
        x2, y2 = c + r0 * math.cos(w2), c + r0 * math.sin(w2)
        xs, ys = c + r1 * math.cos(w), c + r1 * math.sin(w)
        k = r1 * .97
        q1 = (c + k * math.cos(w1 + .05), c + k * math.sin(w1 + .05))
        q2 = (c + k * math.cos(w2 - .05), c + k * math.sin(w2 - .05))
        teile.append(f'<path d="M{x0:.1f},{y0:.1f} Q{q1[0]:.1f},{q1[1]:.1f} {xs:.1f},{ys:.1f} Q{q2[0]:.1f},{q2[1]:.1f} {x2:.1f},{y2:.1f}"/>')
    teile.append(f'<circle cx="{c}" cy="{c}" r="{r0}"/>')
    # fünf ineinanderliegende, nach unten zeigende Dreiecke
    for k in range(5):
        r = S * (.215 - k * .036)
        p = [(c + r * math.cos(math.radians(a)), c + r * math.sin(math.radians(a))) for a in (90, 210, 330)]
        teile.append('<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p) + ' Z"/>')
    teile.append(f'<circle cx="{c}" cy="{c}" r="{S*.012}" fill="{farbe}" stroke="none"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}" fill="none" stroke="{farbe}" '
            f'stroke-width="{strich}" stroke-opacity="{deck}" stroke-linejoin="round">' + ''.join(teile) + '</svg>')

if __name__ == '__main__':
    ziel = pathlib.Path(__file__).resolve().parent.parent / 'assets/img/yantra.svg'
    ziel.write_text(kali_yantra(240, '#A8432A', 6, .9))
