# Werkzeuge

`tapete.py` erzeugt `assets/img/tapete.svg` neu (Pékin-Linien mit Tieren im versetzten Rapport).
Stellschrauben oben im Skript: `COLS,ROWS,DX,DY` (Spalten/Zeilen, Linienabstand, Abstand der Tiere), `size` (Tiergröße), Farben in `svg('#D5CCBC','#DFD8CB')` (Tiere, Linien). `COLS` muss gerade sein, sonst bricht der Versatz.
Tier-Silhouetten in `tiere/`: game-icons.net (CC BY 3.0), Drache Font Awesome Free (CC BY 4.0).

Aufruf: `python3 werkzeuge/tapete.py`
