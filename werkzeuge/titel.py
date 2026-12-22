"""Erzeugt den Titel „Karina Kohen.Blog“ im Schreibmaschinen-Look (ohne Animation).

Jeder Buchstabe sieht aus wie einzeln angeschlagen: ungleich viel Tinte (Druck),
leicht verrutscht (Höhe, seitlich), minimal schief, manche etwas verschmiert,
zwei mit leichtem Doppelanschlag. Dazu eine fleckige Farbband-Struktur als Maske.

Schreibt
  - die <h1>-Zeile in _layouts/home.html
  - den Block zwischen /* TITEL-ANFANG */ und /* TITEL-ENDE */ in assets/css/style.css
  (die Farbband-Struktur steckt als data:-Bild direkt im CSS – eine fehlende Maskendatei würde die Buchstaben unsichtbar machen)

Aufruf aus dem Repo-Ordner:  python3 werkzeuge/titel.py
"""
import base64
import io
import pathlib
import re

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

REPO = pathlib.Path(__file__).resolve().parent.parent

# Buchstabe, Druck (Deckkraft), Höhe (em), seitlich (em), Drehung (Grad), Art ("" | "fett" | "doppelt")
WOERTER = [
    ("", [("K", .93, -.012, 0, -.8, "fett"), ("a", 1, .018, .006, .6, ""), ("r", .74, -.006, -.004, 1.3, ""),
          ("i", .95, .022, 0, -.5, "fett"), ("n", .82, -.018, .005, .9, ""), ("a", 1, .008, -.006, -1.3, "doppelt")]),
    ("", [("K", .86, .02, 0, .6, ""), ("o", .72, -.014, .006, -1.1, ""), ("h", 1, .01, -.004, .8, "fett"),
          ("e", .8, -.022, .004, -.6, ""), ("n", .95, .014, -.005, 1.4, "fett")]),
    ("akzent", [(".", .95, .01, 0, 0, ""), ("B", 1, -.016, 0, -.9, "doppelt"), ("l", .78, .02, .005, .8, ""), ("o", .9, -.008, -.004, -1.4, ""),
                ("g", .85, .016, .004, 1, "fett")]),
]
# Wie stark die Buchstaben verrutscht/schief sind (Höhe, seitlich, Drehung). Druck und Farbe bleiben.
# 20.12.: auf Camilos Wunsch 40 % weniger Unregelmäßigkeit in der Lage → 0.6
LAGE = 0.6
# Wörter ohne Abstand an das vorige hängen (seit 20.12.: „Kohen.Blog“ ohne Leerzeichen)
DRAN = {2}
# Versatz der Farbband-Struktur je Buchstabe, damit keiner gleich aussieht
MASKE = [(0, 0), (37, 61), (71, 13), (19, 83), (53, 29), (89, 47), (11, 37), (63, 71),
         (29, 7), (79, 59), (43, 91), (31, 17), (5, 53), (67, 23), (23, 67), (97, 41)]


def zahl(x):
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    if s.startswith("0."):
        return s[1:]
    if s.startswith("-0."):
        return "-" + s[2:]
    return s


def h1():
    teile, i = [], 0
    for nr, (klasse, buchstaben) in enumerate(WOERTER):
        spans = ""
        for b, d, y, x, r, art in buchstaben:
            mx, my = MASKE[i]
            i += 1
            k = f' class="{art}"' if art else ""
            spans += (f'<span{k} style="--druck:{zahl(d)};--y:{zahl(y * LAGE)}em;--x:{zahl(x * LAGE)}em;'
                      f'--r:{zahl(r * LAGE)}deg;--mx:{mx}%;--my:{my}%">{b}</span>')
        if klasse == "akzent":
            spans += '<span class="cursor"></span>'
        k = "wort akzent" if klasse else "wort"
        wort = f'<span class="{k}" aria-hidden="true">{spans}</span>'
        if nr in DRAN:
            vorher = teile.pop()
            if not vorher.startswith('<span class="gruppe">'):
                vorher = f'<span class="gruppe">{vorher}</span>'
            wort = vorher[:-len("</span>")] + wort + "</span>"
        teile.append(wort)
    return '<h1 class="tippen" aria-label="Karina Kohen.Blog">' + "".join(teile) + "</h1>"


def farbband(n=96, seed=11):
    """Kachelbare Struktur: weiß, Deckkraft schwankt fleckig zwischen ca. 55 % und 100 %."""
    rng = np.random.default_rng(seed)
    fein = gaussian_filter(rng.normal(size=(n, n)), .7, mode="wrap")
    flecken = gaussian_filter(rng.normal(size=(n, n)), 5, mode="wrap")
    fein /= fein.std()
    flecken /= flecken.std()
    t = .55 * flecken + .45 * fein
    a = 1 - .45 * np.clip((t + .3) / 2.4, 0, 1) ** 1.3
    a = np.clip(a, .55, 1)
    la = np.zeros((n, n, 2), np.uint8)
    la[..., 0] = 255
    la[..., 1] = (a * 255).round().astype(np.uint8)
    puffer = io.BytesIO()
    Image.fromarray(la, "LA").save(puffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(puffer.getvalue()).decode()


CSS = """/* TITEL-ANFANG (erzeugt von werkzeuge/titel.py) */
.tippen{margin:0;font-family:var(--mono);font-weight:500;font-size:clamp(34px,6vw,74px);line-height:1.1;letter-spacing:-.02em;display:flex;flex-wrap:wrap;column-gap:.6em;align-items:baseline}
.tippen .wort,.tippen .gruppe{white-space:nowrap}
.tippen .akzent{color:var(--akzent)}
.tippen .wort>span{display:inline-block;opacity:var(--druck,1);transform:translate(var(--x,0),var(--y,0)) rotate(var(--r,0deg));-webkit-mask-image:url(%(maske)s);mask-image:url(%(maske)s);-webkit-mask-size:1.4em;mask-size:1.4em;-webkit-mask-position:var(--mx,0) var(--my,0);mask-position:var(--mx,0) var(--my,0)}
.tippen .fett{text-shadow:0 0 .7px currentColor}
.tippen .doppelt{text-shadow:.035em .012em 0 color-mix(in srgb,currentColor 22%,transparent),0 0 .6px currentColor}
.tippen .wort>.cursor{width:.55em;height:.08em;margin-left:.08em;background:var(--tinte);opacity:.88;transform:translateY(.01em);-webkit-mask-position:61% 37%;mask-position:61% 37%}
/* TITEL-ENDE */"""


def main():
    home = REPO / "_layouts/home.html"
    s = home.read_text()
    s, n = re.subn(r'<h1 class="tippen".*?</h1>', h1(), s, flags=re.S)
    assert n == 1
    home.write_text(s)

    css = REPO / "assets/css/style.css"
    c = css.read_text()
    block = CSS.replace("%(maske)s", farbband())
    c, n = re.subn(r"/\* TITEL-ANFANG.*?/\* TITEL-ENDE \*/", lambda m: block, c, flags=re.S)
    assert n == 1, "Marker im CSS fehlen"
    css.write_text(c)


if __name__ == "__main__":
    main()
