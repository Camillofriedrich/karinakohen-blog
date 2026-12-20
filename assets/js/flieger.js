/* Weihnachten: hin und wieder fliegt ein kleines Tier mit Weihnachtsmütze über die Seite,
   selten zwei, die sich unterwegs kreuzen. Eingebunden nur, wenn _config.yml `weihnachten: true` hat. */
(function () {
  var skript = document.currentScript;
  var pfad = (skript && skript.getAttribute('data-pfad')) || '/assets/img/weihnachten/';
  var tiere = ['elefant', 'affe', 'kamel', 'drache', 'fuchs', 'hase', 'schildkroete'];
  var unterwegs = 0;

  function zufall(a, b) { return a + Math.random() * (b - a); }
  function eins(liste) { return liste[Math.floor(Math.random() * liste.length)]; }

  function flieg(tier, vonLinks, y, dauer) {
    if (!document.body || !document.body.animate) return;
    var groesse = Math.round(zufall(22, 28));
    var bild = document.createElement('img');
    bild.src = pfad + tier + '.svg';
    bild.alt = '';
    bild.setAttribute('aria-hidden', 'true');
    bild.className = 'flieger';
    bild.style.width = groesse + 'px';
    document.body.appendChild(bild);
    unterwegs++;

    var breite = window.innerWidth;
    var hoehe = window.innerHeight;
    var start = vonLinks ? -groesse * 2 : breite + groesse;
    var ende = vonLinks ? breite + groesse : -groesse * 2;
    var steigen = zufall(-0.12, 0.12) * hoehe;
    var welle = zufall(8, 26);
    var wellen = zufall(1.5, 3.5);
    var spiegeln = vonLinks ? '' : ' scaleX(-1)';
    var schritte = [];
    for (var i = 0; i <= 40; i++) {
      var t = i / 40;
      var x = start + (ende - start) * t;
      var yy = y + steigen * t + Math.sin(t * Math.PI * 2 * wellen) * welle;
      var kippen = Math.cos(t * Math.PI * 2 * wellen) * 10;
      schritte.push({ transform: 'translate(' + x.toFixed(1) + 'px,' + yy.toFixed(1) + 'px) rotate(' + kippen.toFixed(1) + 'deg)' + spiegeln });
    }
    var flug = bild.animate(schritte, { duration: dauer, easing: 'linear' });
    flug.onfinish = flug.oncancel = function () { bild.remove(); unterwegs--; };
  }

  function start() {
    if (!document.hidden && unterwegs === 0) {
      var hoehe = window.innerHeight;
      var y = zufall(0.12, 0.8) * hoehe;
      var dauer = zufall(9000, 14000);
      var links = Math.random() < 0.5;
      flieg(eins(tiere), links, y, dauer);
      if (Math.random() < 0.2) {
        // selten zwei: eins von der anderen Seite, ungefähr auf gleicher Höhe – sie kreuzen sich in der Mitte
        var anderes = eins(tiere);
        flieg(anderes, !links, y + zufall(-18, 18), dauer * zufall(0.9, 1.1));
      }
    }
    setTimeout(start, zufall(20000, 45000));
  }

  setTimeout(start, zufall(4000, 8000));
})();
