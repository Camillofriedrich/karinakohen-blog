"""Logo: rechtes Auge aus Karinas Farbfoto (Rollkragen-Selfie, 1011x1540 px), kreisrund, Schwarz-Weiß.

Das Originalfoto liegt bewusst NICHT im (öffentlichen) Repo; Camilo hat es.
Aufruf:  python3 werkzeuge/logo.py PFAD/ZUM/FOTO.jpg [Variante ...]
Schreibt logo-<Variante>.webp in den aktuellen Ordner. Live ist „B-film“ → assets/img/logo-auge.webp.
Bearbeitung nur fotografisch: Kanalmischung, Tonwertkurve, etwas lokaler Kontrast,
leichte Randabdunklung, feines Filmkorn. Nichts dazugezeichnet, nichts verformt.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter

SRC = sys.argv[1] if len(sys.argv) > 1 else 'original.jpg'
OUT = 340
rgb = np.asarray(Image.open(SRC).convert('RGB')).astype(np.float32) / 255

def kurve(punkte):
    xs, ys = zip(*punkte)
    return PchipInterpolator(np.array(xs) / 255, np.array(ys) / 255)

def mache(name, box, mix, lokal, punkte, vignette, korn, seed=7):
    x0, y0, x1, y1 = box
    a = rgb[y0:y1, x0:x1]
    g = a[..., 0] * mix[0] + a[..., 1] * mix[1] + a[..., 2] * mix[2]
    if lokal:  # Tiefe: Unscharf maskieren mit großem Radius
        r, staerke = lokal
        g = np.clip(g + staerke * (g - gaussian_filter(g, r)), 0, 1)
    g = np.clip(kurve(punkte)(g), 0, 1)
    img = Image.fromarray((g * 255).round().astype(np.uint8), 'L').resize((OUT, OUT), Image.LANCZOS)
    g = np.asarray(img).astype(np.float32) / 255
    yy, xx = np.mgrid[0:OUT, 0:OUT]
    d = np.hypot(xx - OUT / 2 + .5, yy - OUT / 2 + .5) / (OUT / 2)
    if vignette:
        g = g * (1 - vignette * np.clip((d - .55) / .45, 0, 1) ** 2)
    if korn:
        rng = np.random.default_rng(seed)
        n = gaussian_filter(rng.normal(0, 1, (OUT, OUT)), .6)
        n /= n.std()
        g = g + korn * n * (0.35 + 0.65 * 4 * g * (1 - g))  # Korn v. a. in den Mitteltönen
    g = np.clip(g, 0, 1)
    L = Image.fromarray((g * 255).round().astype(np.uint8), 'L')
    m = Image.new('L', (OUT * 4, OUT * 4), 0)
    ImageDraw.Draw(m).ellipse([0, 0, OUT * 4 - 1, OUT * 4 - 1], fill=255)
    m = m.resize((OUT, OUT), Image.LANCZOS)
    out = Image.merge('RGBA', (L, L, L, m))
    out.save(f'logo-{name}.webp', 'WEBP', quality=92, method=6)
    return out

BOX = (320, 140, 640, 460)
V = {
  'A-klassisch': dict(box=BOX, mix=(.2, .5, .3), lokal=(12, .3),
                      punkte=[(0, 0), (25, 10), (45, 28), (70, 52), (130, 118), (190, 190), (228, 234), (255, 252)],
                      vignette=.10, korn=0),
  'B-film':      dict(box=BOX, mix=(.2, .5, .3), lokal=(12, .4),
                      punkte=[(0, 0), (25, 8), (45, 24), (70, 48), (130, 112), (190, 192), (228, 238), (255, 253)],
                      vignette=.20, korn=.02),
  'C-dunkel':    dict(box=BOX, mix=(.2, .5, .3), lokal=(14, .45),
                      punkte=[(0, 0), (25, 7), (45, 20), (70, 40), (130, 95), (190, 168), (228, 218), (255, 245)],
                      vignette=.30, korn=.016),
}
if __name__ == '__main__':
    namen = sys.argv[2:] or list(V)
    for n in namen:
        mache(n, **V[n])
