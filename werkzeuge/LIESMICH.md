# Werkzeuge

`tapete.py` erzeugt `assets/img/tapete.svg` neu (Pékin-Linien mit Tieren im versetzten Rapport).
Stellschrauben oben im Skript: `COLS,ROWS,DX,DY` (Spalten/Zeilen, Linienabstand, Abstand der Tiere), `size` (Tiergröße, seit 20.12. 9 px statt 13, 16 Linien im Abstand 36 px statt 8 × 72), Farben in `svg('#D5CCBC','#DFD8CB')` (Tiere, Linien). `COLS` muss gerade sein, sonst bricht der Versatz.
Tier-Silhouetten in `tiere/`: game-icons.net (CC BY 3.0), Drache und Kaninchen selbst gezeichnet (`Drache.svg`, `Kaninchen.svg`, Skripte in `zeichnen/`), Affe (sitzend) Microsoft Fluent Emoji „High Contrast“ (MIT, github.com/microsoft/fluentui-emoji). `GiMonkey.svg` (Affenkopf) wird nicht mehr benutzt – wirkte wie ein Totenkopf.

Aufruf: `python3 werkzeuge/tapete.py`

`schnee_wackelbild.py` erzeugt die drei Schneestufen auf dem Wackelbild aus dessen Umriss (bei neuem Wackelbild neu ausführen).

## Titel „Karina Kohen Blog“ (Schreibmaschinen-Anschläge)

`python3 werkzeuge/titel.py` (aus dem Repo-Ordner) schreibt die `<h1>` in `_layouts/home.html` und den CSS-Block zwischen `/* TITEL-ANFANG */` und `/* TITEL-ENDE */` in `assets/css/style.css` neu. Oben im Skript stehen je Buchstabe Anschlagszeit, Druck (Deckkraft der Tinte) und Höhe; dazu Stärke und Dauer des Walzen-Rucks. Nicht von Hand in der `<h1>` oder im Titel-Block ändern, sonst passt der Walzen-Ruck nicht mehr zu den Anschlägen.

## Logo (Auge)

`python3 werkzeuge/logo.py PFAD/ZUM/FOTO.jpg B-film` erzeugt das Logo aus Karinas Farbfoto (liegt nicht im Repo). Varianten und Werte (Ausschnitt, Kanalmischung, Kurve, Randabdunklung, Korn) stehen oben im Skript. Ergebnis nach `assets/img/logo-auge.webp` kopieren.

## Weihnachten

`python3 werkzeuge/weihnachten.py` erzeugt `assets/img/weihnachten/<tier>.svg`: Kopien der Tapeten-Tiere mit Mini-Weihnachtsmütze (Sitz der Mütze je Tier oben im Skript). Die Tapete bleibt unverändert. `assets/js/flieger.js` lässt sie in zufälliger Richtung über die Seite fliegen: erstes nach ca. 5 s, dann ca. alle 4 s eins (höchstens 4 gleichzeitig), in 15 % der Fälle zwei, die sich kreuzen. An/aus: `weihnachten: true/false` in `_config.yml`. Wackelbild mit Mütze: `assets/uploads/camilo-weihnachten.webp` (in `_data/willkommen.yml` eingetragen; Original `camilo.webp` liegt daneben).

Wackelbild-Mütze: `python3 werkzeuge/muetze.py assets/uploads/camilo.webp assets/uploads/camilo-weihnachten.webp` (Form und Platz oben im Skript).

## Kali-Yantra (Schlusszeichen)

`python3 werkzeuge/yantra.py` schreibt `assets/img/yantra.svg` (Rostrot). Erscheint per CSS (`.text-ende>p:last-child::after`) am Ende des letzten Absatzes jedes Artikels, nicht auf normalen Seiten.
