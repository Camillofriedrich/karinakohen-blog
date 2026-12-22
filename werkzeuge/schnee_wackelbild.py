"""Schnee auf dem Wackelbild: weiche, runde Schneepolster auf Mütze, Bommel, Schultern und Armen.

Misst die Oberkante der Figur aus dem Alphakanal, legt viele kleine Schneekugeln darauf, verschmilzt sie
und beleuchtet sie von links oben. Schreibt drei Stufen (wenig, mittel, viel), die auf der Seite
nacheinander eingeblendet werden: assets/img/weihnachten/schnee-1|2|3.webp.
Die Bilder sind oben um RAND Pixel höher als das Wackelbild (Schnee ragt über die Mütze hinaus).

Aufruf aus dem Repo-Ordner:  python3 werkzeuge/schnee_wackelbild.py
"""
import pathlib
import numpy as np
import cv2
from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
RAND = 40
STUFEN = (.5, .78, 1.0)
bild = np.array(Image.open(REPO / 'assets/uploads/camilo-weihnachten.webp').convert('RGBA'))
H, B = bild.shape[:2]
fig = np.vstack([np.zeros((RAND, B), bool), bild[..., 3] > 128])
H += RAND

# Oberkante je Spalte, in zusammenhängende Stücke zerlegt
oben = np.where(fig.any(0), fig.argmax(0), -1)
stuecke, s = [], []
for x in range(B):
    if oben[x] < 0 or (s and abs(oben[x] - oben[s[-1]]) > 14):
        if len(s) > 12: stuecke.append(s)
        s = []
    if oben[x] >= 0: s.append(x)
if len(s) > 12: stuecke.append(s)

rng = np.random.default_rng(5)
kugeln = []   # x, y, r (bei voller Stufe), Schwelle ab welcher Stufe
for s in stuecke:
    y = np.convolve(np.pad(oben[s].astype(float), 6, mode='edge'), np.ones(13) / 13, 'valid')
    steigung = np.abs(np.gradient(y))
    halt = np.clip(1.25 - steigung * .55, 0, 1)           # steile Flächen halten keinen Schnee
    n = len(s)
    for i in range(0, n, 3):
        ende = min(1, (min(i, n - 1 - i) + 6) / 18)       # zu den Enden hin dünner auslaufen
        k = halt[i] * ende ** .6
        if k < .16: continue
        for _ in range(2):
            r = k * rng.uniform(7, 13.5)
            kugeln.append((s[i] + rng.uniform(-3, 3), y[i] - r * rng.uniform(.05, .5) + 2, r))

yy, xx = np.mgrid[0:H, 0:B].astype(np.float32)
korn = cv2.GaussianBlur(rng.normal(size=(H, B)).astype(np.float32), (0, 0), .8)
wolke = cv2.GaussianBlur(rng.normal(size=(H, B)).astype(np.float32), (0, 0), 4); wolke /= wolke.std()
for nr, st in enumerate(STUFEN, 1):
    h = np.zeros((H, B), np.float32)
    for x, y, r in kugeln:
        r = r * st
        y0, y1, x0, x1 = int(max(0, y - r - 1)), int(y + r + 2), int(max(0, x - r - 1)), int(x + r + 2)
        d = r * r - (xx[y0:y1, x0:x1] - x) ** 2 - (yy[y0:y1, x0:x1] - y) ** 2
        h[y0:y1, x0:x1] = np.maximum(h[y0:y1, x0:x1], np.sqrt(np.maximum(d, 0)))
    h = cv2.GaussianBlur(h, (0, 0), 2.0) + .18 * wolke * (h > 0)
    alpha = np.clip((h - .9) / 2.2, 0, 1)
    alpha = cv2.GaussianBlur(alpha, (0, 0), .7)
    weich = cv2.GaussianBlur(h, (0, 0), 1.6)
    gx, gy = cv2.Sobel(weich, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(weich, cv2.CV_32F, 0, 1, ksize=3) / 8
    nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    licht = (-gx * -.35 + -gy * -.75 + .62) * nz           # Licht von links oben
    licht = np.clip(.5 + .62 * licht + .015 * korn, 0, 1)[..., None]
    schatten, hell = np.array([150, 172, 208], np.float32), np.array([255, 255, 255], np.float32)
    rgb = schatten + (hell - schatten) * np.clip(licht, 0, 1) ** .9
    aus = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8)
    Image.fromarray(aus).save(REPO / f'assets/img/weihnachten/schnee-{nr}.webp', quality=88, method=6)
print('Kugeln', len(kugeln), 'Bild', B, H, 'top %', round(-RAND / (H - RAND) * 100, 3))
