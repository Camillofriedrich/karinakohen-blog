"""Erzeugt den getippten Titel „Karina Kohen Blog“ (Schreibmaschinen-Anschläge).

Schreibt
  - die <h1>-Zeile in _layouts/home.html (Buchstaben mit Anschlagszeit, Druck, Höhe)
  - den Block zwischen /* TITEL-ANFANG */ und /* TITEL-ENDE */ in assets/css/style.css

Aufruf aus dem Repo-Ordner:  python3 werkzeuge/titel.py
"""
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parent.parent

# (Buchstabe, Anschlagszeit in s, Druck = Deckkraft der Tinte, Höhe in em)
WOERTER = [
    ("", [("K", .30, .94, 0), ("a", .42, 1, -.008), ("r", .52, .9, .006),
          ("i", .66, .97, 0), ("n", .75, .93, .01), ("a", .88, .99, -.004)]),
    ("", [("K", 1.10, 1, -.006), ("o", 1.21, .91, .004), ("h", 1.34, .96, 0),
          ("e", 1.43, .9, .008), ("n", 1.56, .98, -.01)]),
    ("akzent", [("B", 1.80, 1, .004), ("l", 1.92, .93, 0), ("o", 2.03, .9, -.008),
                ("g", 2.17, .97, .006)]),
]
CURSOR_AB = 2.3      # Cursor erscheint nach dem letzten Buchstaben
WALZE_HUB = .02     # wie weit Papier/Walze bei jedem Anschlag nachgibt (em)
WALZE_ZURUECK = .05  # Sekunden, bis die Walze wieder ruht


def zahl(x):
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return s.replace("0.", ".", 1) if s.startswith("0.") else s.replace("-0.", "-.", 1)


def h1():
    teile = []
    for klasse, buchstaben in WOERTER:
        spans = "".join(
            f'<span style="animation-delay:{t:.2f}s;--druck:{zahl(d)};--hoehe:{zahl(h)}em">{b}</span>'
            for b, t, d, h in buchstaben)
        if klasse == "akzent":
            spans += '<span class="cursor"></span>'
        k = "wort akzent" if klasse else "wort"
        teile.append(f'<span class="{k}" aria-hidden="true">{spans}</span>')
    return '<h1 class="tippen" aria-label="Karina Kohen Blog">' + "".join(teile) + "</h1>"


def walze():
    zeiten = [t for _, bs in WOERTER for _, t, _, _ in bs]
    dauer = CURSOR_AB
    punkte = ["0%{transform:none}"]
    for t in zeiten:
        a = (t - .001) / dauer * 100
        b = t / dauer * 100
        c = min(t + WALZE_ZURUECK, dauer) / dauer * 100
        punkte += [f"{a:.2f}%{{transform:none}}",
                   f"{b:.2f}%{{transform:translateY({zahl(WALZE_HUB)}em)}}",
                   f"{c:.2f}%{{transform:none}}"]
    punkte.append("100%{transform:none}")
    return "@keyframes walze{" + "".join(punkte) + "}"


CSS = """/* TITEL-ANFANG (erzeugt von werkzeuge/titel.py) */
.tippen{margin:0;font-family:var(--mono);font-weight:500;font-size:clamp(34px,6vw,74px);line-height:1.1;letter-spacing:-.02em;display:flex;flex-wrap:wrap;column-gap:.6em;align-items:baseline;animation:walze %(dauer)ss linear both}
.tippen .wort{white-space:nowrap}
.tippen .akzent{color:var(--akzent)}
.tippen .wort>span{display:inline-block;opacity:var(--druck,1);translate:0 var(--hoehe,0);animation:anschlag .18s linear both}
.tippen .wort>.cursor{display:inline-block;width:.55em;height:.08em;margin-left:.08em;background:var(--tinte);opacity:0;translate:none;animation:blinken 2.4s steps(1) %(cursor)ss 1 forwards}
@keyframes anschlag{
  0%%{opacity:0;transform:none;filter:none;text-shadow:none}
  1%%{opacity:1;transform:translateY(.025em) scale(1.09);filter:blur(.5px);text-shadow:0 0 1px currentColor,0 0 2px currentColor}
  22%%{opacity:1;transform:scale(.985);filter:none;text-shadow:0 0 .6px currentColor}
  45%%{opacity:1;transform:scale(1.005)}
  100%%{transform:none;filter:none;text-shadow:none}
}
@keyframes blinken{0%%,32%%{opacity:1}33%%,65%%{opacity:0}66%%,100%%{opacity:1}}
%(walze)s
/* TITEL-ENDE */"""


def main():
    home = REPO / "_layouts/home.html"
    s = home.read_text()
    s, n = re.subn(r'<h1 class="tippen".*?</h1>', h1(), s, flags=re.S)
    assert n == 1
    home.write_text(s)

    css = REPO / "assets/css/style.css"
    c = css.read_text()
    block = CSS % {"dauer": zahl(CURSOR_AB), "cursor": zahl(CURSOR_AB), "walze": walze()}
    c, n = re.subn(r"/\* TITEL-ANFANG.*?/\* TITEL-ENDE \*/", lambda m: block, c, flags=re.S)
    assert n == 1, "Marker im CSS fehlen"
    css.write_text(c)


if __name__ == "__main__":
    main()
