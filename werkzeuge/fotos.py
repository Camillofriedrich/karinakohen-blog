"""Verkleinert hochgeladene Fotos in assets/uploads und entfernt alle Zusatzdaten (auch den Aufnahmeort).
Läuft automatisch nach jedem Hochladen (.github/workflows/fotos.yml). Name und Format bleiben gleich."""
import os, sys
from PIL import Image, ImageOps

ORDNER = 'assets/uploads'
MAX = 2000            # längste Seite in Pixeln
FORMAT = {'.jpg': 'JPEG', '.jpeg': 'JPEG', '.png': 'PNG', '.webp': 'WEBP'}

def bearbeiten(pfad):
    endung = os.path.splitext(pfad)[1].lower()
    if endung not in FORMAT:
        return False
    with Image.open(pfad) as bild:
        if getattr(bild, 'is_animated', False):
            return False
        zusatz = bool(bild.getexif()) or any(k in bild.info for k in ('exif', 'xmp', 'XML:com.adobe.xmp', 'photoshop', 'comment'))
        if not zusatz and max(bild.size) <= MAX:
            return False
        profil = bild.info.get('icc_profile')      # Farben bleiben, wie sie sind
        neu = ImageOps.exif_transpose(bild)        # Drehung fest übernehmen
        neu.thumbnail((MAX, MAX), Image.LANCZOS)
        if FORMAT[endung] == 'JPEG' and neu.mode not in ('RGB', 'L'):
            neu, profil = neu.convert('RGB'), None
        sauber = Image.new(neu.mode, neu.size)     # frische Fläche: keine Zusatzdaten
        if neu.mode == 'P':
            sauber = neu.convert('RGBA'); sauber.info = {}
        else:
            sauber.paste(neu)
    wahl = {'JPEG': dict(quality=86, optimize=True, progressive=True), 'WEBP': dict(quality=86), 'PNG': dict(optimize=True)}[FORMAT[endung]]
    if profil:
        wahl['icc_profile'] = profil
    sauber.save(pfad, FORMAT[endung], **wahl)
    return True

if __name__ == '__main__':
    ordner = sys.argv[1] if len(sys.argv) > 1 else ORDNER
    for wurzel, _, dateien in os.walk(ordner):
        for d in sorted(dateien):
            p = os.path.join(wurzel, d)
            try:
                if bearbeiten(p):
                    print('bearbeitet:', p, os.path.getsize(p) // 1024, 'KB')
            except Exception as fehler:            # ein kaputtes Bild darf die anderen nicht aufhalten
                print('übersprungen:', p, fehler)
