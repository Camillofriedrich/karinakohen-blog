/* Weihnachten: kleine Tiere mit Weihnachtsmütze fliegen in zufälliger Richtung über die Seite –
   das erste nach etwa 5 Sekunden, danach etwa alle 4 Sekunden eins; selten zwei, die sich kreuzen.
   Eingebunden nur, wenn _config.yml `weihnachten: true` hat. */
(function () {
  if (/nach-weihnachten/.test(document.documentElement.className)) return;  // ab 6.1.2027 keine Tiere mehr
  var skript = document.currentScript;
  var pfad = (skript && skript.getAttribute('data-pfad')) || '/assets/img/weihnachten/';
  var version = skript && skript.getAttribute('data-version');
  var versionsteil = version ? '?v=' + version : '';
  var tiere = ['elefant', 'affe', 'kamel', 'drache', 'fuchs', 'hase', 'schildkroete'];
  var unterwegs = 0;
  // Größe je Tier, damit alle etwa gleich groß wirken
  var MASS = { elefant: 1.2, affe: .95, kamel: 1.12, drache: 1, fuchs: 1.12, hase: .98, schildkroete: 1.17 };

  function zufall(a, b) { return a + Math.random() * (b - a); }
  function eins(liste) { return liste[Math.floor(Math.random() * liste.length)]; }

  // Abstand von Punkt (px, py) in Richtung (dx, dy) bis zum Rand des (um rand vergrößerten) Fensters
  function bisRand(px, py, dx, dy, b, h, rand) {
    var t = Infinity;
    if (dx > 0) t = Math.min(t, (b + rand - px) / dx);
    if (dx < 0) t = Math.min(t, (-rand - px) / dx);
    if (dy > 0) t = Math.min(t, (h + rand - py) / dy);
    if (dy < 0) t = Math.min(t, (-rand - py) / dy);
    return t;
  }

  // ankunft (ms, optional): wann das Tier den Punkt (px, py) erreichen soll – damit sich zwei Tiere dort kreuzen
  function flieg(tier, px, py, winkel, tempo, ankunft) {
    if (!document.body || !document.body.animate) return;
    var groesse = Math.round(zufall(26, 34) * MASS[tier]);
    var b = window.innerWidth, h = window.innerHeight, rand = groesse * 2;
    var dx = Math.cos(winkel), dy = Math.sin(winkel);
    var hin = bisRand(px, py, dx, dy, b, h, rand);
    var zurueck = bisRand(px, py, -dx, -dy, b, h, rand);
    var sx = px - dx * zurueck, sy = py - dy * zurueck;
    var strecke = hin + zurueck;

    var bild = document.createElement('img');
    bild.src = pfad + tier + '.svg' + versionsteil;
    bild.alt = '';
    bild.setAttribute('aria-hidden', 'true');
    bild.className = 'flieger';
    bild.style.width = groesse + 'px';
    document.body.appendChild(bild);
    unterwegs++;

    var seite = dx >= 0 ? 1 : -1;                       // nach links fliegende Tiere schauen nach links
    var neigung = Math.atan2(dy, Math.abs(dx)) * 180 / Math.PI * 0.5 * seite;
    var welle = zufall(6, 22), wellen = zufall(1.5, 3.5);
    // Der Affe schaut im Bild nach links, alle anderen nach rechts → beim Affen umgekehrt spiegeln
    var spiegeln = (seite < 0) !== (tier === 'affe') ? ' scaleX(-1)' : '';
    var schritte = [];
    for (var i = 0; i <= 40; i++) {
      var t = i / 40;
      var aus = Math.sin(t * Math.PI * 2 * wellen) * welle;
      var x = sx + dx * strecke * t - dy * aus;
      var y = sy + dy * strecke * t + dx * aus;
      var kippen = neigung + Math.cos(t * Math.PI * 2 * wellen) * 8;
      schritte.push({ transform: 'translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px) rotate(' + kippen.toFixed(1) + 'deg)' + spiegeln });
    }
    var warten = ankunft ? Math.max(0, ankunft - zurueck / tempo * 1000) : 0;
    var flug = bild.animate(schritte, { duration: strecke / tempo * 1000, delay: warten, easing: 'linear', fill: 'backwards' });
    flug.onfinish = flug.oncancel = function () { bild.remove(); unterwegs--; };
  }

  function start() {
    if (!document.hidden && unterwegs < 4) {
      var b = window.innerWidth, h = window.innerHeight;
      var px = zufall(0.2, 0.8) * b, py = zufall(0.15, 0.85) * h;
      var winkel = zufall(0, Math.PI * 2);              // ganz zufällige Richtung
      var tempo = zufall(140, 210);                     // Pixel pro Sekunde
      if (Math.random() < 0.15) {
        // selten zwei: das zweite kommt von der Gegenseite, beide sind gleichzeitig am Punkt und kreuzen sich
        var w2 = winkel + Math.PI + zufall(-0.25, 0.25);
        var ankunft = Math.max(bisRand(px, py, -Math.cos(winkel), -Math.sin(winkel), b, h, 56),
                               bisRand(px, py, -Math.cos(w2), -Math.sin(w2), b, h, 56)) / tempo * 1000;
        flieg(eins(tiere), px, py, winkel, tempo, ankunft);
        flieg(eins(tiere), px, py, w2, tempo, ankunft);
      } else {
        flieg(eins(tiere), px, py, winkel, tempo);
      }
    }
    setTimeout(start, zufall(3500, 4500));
  }

  setTimeout(start, zufall(4500, 5500));
})();
