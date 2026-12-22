/* Schnee (Weihnachten 2026): Auf der Schrift des Grußes wächst weicher, runder Schnee. Das Skript zeichnet die Buchstaben
   unsichtbar nach, sucht alle nach oben offenen Flächen, legt kleine Schneekugeln darauf, verschmilzt sie und beleuchtet sie
   von links oben (gleiche Machart wie werkzeuge/schnee_wackelbild.py). Drei Stufen (wenig, mittel, viel) blenden nacheinander ein.
   Funktioniert mit jedem Text und jeder Schrift; Größen in Anteilen der Schriftgröße (R_MIN, R_MAX).
   Dazu schneit es von oben über die ganze Box, und von den Buchstaben rieseln ab und zu Flocken. */
(function () {
  if (/nach-weihnachten/.test(document.documentElement.className)) return;
  var p = document.getElementById('gruss-titel'); if (!p) return;
  var box = p.closest('.gruss');
  var R_MIN = .017, R_MAX = .036, STUFEN = [.5, .78, 1], RAND = .35;
  var z = function (a, b) { return a + Math.random() * (b - a); };
  var stellen = [];                                    // Schneestellen in % des Absatzes, von dort rieselt es

  // Weichzeichnen: drei Durchgänge gleitender Mittelwert (nahe an einer Gauß-Kurve)
  function weich(q, w, h, r) {
    r = Math.max(1, Math.round(r));
    var t = new Float32Array(q.length), n = 2 * r + 1, x, y, i, s, d;
    for (d = 0; d < 3; d++) {
      for (y = 0; y < h; y++) {
        i = y * w; s = 0;
        for (x = -r; x <= r; x++) s += x >= 0 && x < w ? q[i + x] : 0;
        for (x = 0; x < w; x++) { t[i + x] = s / n; s += (x + r + 1 < w ? q[i + x + r + 1] : 0) - (x - r >= 0 ? q[i + x - r] : 0); }
      }
      for (x = 0; x < w; x++) {
        s = 0;
        for (y = -r; y <= r; y++) s += y >= 0 && y < h ? t[y * w + x] : 0;
        for (y = 0; y < h; y++) { q[y * w + x] = s / n; s += (y + r + 1 < h ? t[(y + r + 1) * w + x] : 0) - (y - r >= 0 ? t[(y - r) * w + x] : 0); }
      }
    }
    return q;
  }

  // Lage aller Buchstaben im Absatz – ändert sie sich, muss neu gezeichnet werden
  function lage(buchstaben) {
    var o = p.getBoundingClientRect();
    return buchstaben.map(function (b) { var q = b[0].getBoundingClientRect(); return Math.round(q.left - o.left) + ',' + Math.round(q.top - o.top); }).join(' ');
  }

  var lauf = 0;
  function zeichnen(buchstaben, sofort) {
    var dieser = ++lauf;
    [].forEach.call(p.querySelectorAll('canvas.schnee'), function (c) { c.remove(); });
    var stil = getComputedStyle(p), fs = parseFloat(stil.fontSize), pr = p.getBoundingClientRect();
    var m = Math.min(2, Math.max(1, window.devicePixelRatio || 1)), rand = RAND * fs, F = fs * m;
    var w = Math.ceil((pr.width + 2 * rand) * m), h = Math.ceil((pr.height + 2 * rand) * m);
    if (!pr.width || w * h > 6e6) return;
    var c = document.createElement('canvas'); c.width = w; c.height = h;
    var g = c.getContext('2d', { willReadFrequently: true });
    g.font = stil.fontWeight + ' ' + F + 'px ' + stil.fontFamily; g.textBaseline = 'alphabetic';
    // Beim Messen nichts in den Text einfügen: das ließ Safari vermutlich kurz anders umbrechen, und der Schnee hing neben den Buchstaben in der Luft
    var maass = g.measureText('H'), auf = maass.fontBoundingBoxAscent || F * .92, ab_ = maass.fontBoundingBoxDescent || F * .28;
    buchstaben.forEach(function (b) {
      var sr = b[0].getBoundingClientRect(), bs = getComputedStyle(b[0]);
      var pl = parseFloat(bs.paddingLeft) || 0, po = parseFloat(bs.paddingTop) || 0, pu = parseFloat(bs.paddingBottom) || 0;
      var grund = sr.top + po + (sr.height - po - pu) * auf / (auf + ab_);
      g.fillText(b[1], (sr.left + pl - pr.left + rand) * m, (grund - pr.top + rand) * m);
    });
    var d = g.getImageData(0, 0, w, h).data, a = new Float32Array(w * h), i, x, y;
    for (i = 0; i < a.length; i++) a[i] = d[i * 4 + 3] / 255;
    var glatt = weich(a.slice(), w, h, F * .008);

    // Oberkanten suchen: darüber muss Luft sein, und die Fläche darf nicht zu steil sein
    var kugeln = [], frei = Math.round(F * .05), schritt = Math.max(1, Math.round(F * .009));
    stellen = [];
    for (x = 2; x < w - 2; x += schritt) {
      var luft = frei;
      for (y = 2; y < h - 2; y++) {
        if (a[y * w + x] < .5) { luft++; continue; }
        if (luft >= frei) {
          i = y * w + x;
          var gx = glatt[i + 1] - glatt[i - 1], gy = glatt[i + w] - glatt[i - w], l = Math.hypot(gx, gy) || 1;
          var halt = Math.min(1, Math.max(0, (gy / l - .5) / .38));
          if (halt > .12) {
            var gross = Math.min(1, .55 + luft / (F * .45));      // in engen Schlaufen weniger Schnee
            for (var k = 0; k < 2; k++) {
              var r = z(R_MIN, R_MAX) * F * Math.pow(halt, .7) * gross;
              kugeln.push([x + z(-.012, .012) * F, y - r * z(.05, .5) + .008 * F, r]);
            }
            if (halt > .7) stellen.push([(x / m - rand) / pr.width * 100, (y / m - rand) / pr.height * 100]);
          }
        }
        luft = 0;
      }
    }

    STUFEN.forEach(function (st, nr) {
      setTimeout(function () {
        if (dieser !== lauf) return;                       // inzwischen neu gezeichnet
        var H = new Float32Array(w * h);
        kugeln.forEach(function (q) {
          var r = q[2] * st, r2 = r * r, x1 = Math.min(w - 1, Math.ceil(q[0] + r)), y1 = Math.min(h - 1, Math.ceil(q[1] + r));
          for (var y = Math.max(0, Math.floor(q[1] - r)); y <= y1; y++) for (var x = Math.max(0, Math.floor(q[0] - r)); x <= x1; x++) {
            var t = r2 - (x - q[0]) * (x - q[0]) - (y - q[1]) * (y - q[1]);
            if (t > 0) { t = Math.sqrt(t); if (t > H[y * w + x]) H[y * w + x] = t; }
          }
        });
        weich(H, w, h, F * .006);
        var e = document.createElement('canvas'); e.width = w; e.height = h; e.className = 'schnee s' + (nr + 1) + (sofort ? ' da' : '');
        e.setAttribute('aria-hidden', 'true');
        var eg = e.getContext('2d'), bild = eg.createImageData(w, h), o = bild.data, ab = F * .0045, weite = F * .009;
        for (var y = 1; y < h - 1; y++) for (var x = 1; x < w - 1; x++) {
          var i = y * w + x, al = (H[i] - ab) / weite;
          if (al <= 0) continue;
          var gx = (H[i + 1] - H[i - 1]) / 2, gy = (H[i + w] - H[i - w]) / 2;
          var li = (.35 * gx + .75 * gy + .62) / Math.sqrt(gx * gx + gy * gy + 1);
          li = Math.min(1, Math.max(0, .52 + .62 * li + (Math.random() - .5) * .03));
          i *= 4;
          o[i] = 158 + 97 * li; o[i + 1] = 178 + 77 * li; o[i + 2] = 212 + 43 * li; o[i + 3] = 255 * Math.min(1, al);
        }
        eg.putImageData(bild, 0, 0);
        e.style.left = -rand / pr.width * 100 + '%'; e.style.top = -rand / pr.height * 100 + '%';
        e.style.width = w / m / pr.width * 100 + '%'; e.style.height = h / m / pr.height * 100 + '%';
        p.appendChild(e);
      }, sofort ? 0 : nr * 400);
    });
  }

  function los() {
    var text = p.textContent.trim();
    p.setAttribute('aria-label', text); p.textContent = '';
    var buchstaben = [];
    text.split(/\s+/).forEach(function (wort, i, alle) {
      var w = document.createElement('span'); w.style.whiteSpace = 'nowrap'; w.setAttribute('aria-hidden', 'true');
      wort.split('').forEach(function (ch) {
        var s = document.createElement('span'); s.className = 'b'; s.textContent = ch;
        w.appendChild(s); buchstaben.push([s, ch]);
      });
      p.appendChild(w);
      if (i < alle.length - 1) p.appendChild(document.createTextNode(' '));
    });
    var start = Date.now(), stand = lage(buchstaben), warten;
    zeichnen(buchstaben, false);
    // Rutscht der Text (Fensterbreite, Schrift später geladen, anderer Umbruch), Schnee passend neu zeichnen
    function pruefen() {
      clearTimeout(warten);
      warten = setTimeout(function () {
        var neu = lage(buchstaben);
        if (neu === stand) return;
        stand = neu; zeichnen(buchstaben, Date.now() - start > 20000);
      }, 250);
    }
    window.addEventListener('resize', pruefen);
    window.addEventListener('load', pruefen);
    if (window.ResizeObserver) new ResizeObserver(pruefen).observe(p);
    [1000, 3000, 8000].forEach(function (t) { setTimeout(pruefen, t); });

    function fallen(x, y, fall, d, vorne, groesse, verz) {
      var f = document.createElement('span'); f.className = 'flocke' + (vorne ? '' : ' hinten');
      f.style.setProperty('--f', groesse.toFixed(1) + 'px');
      f.style.left = x + 'px'; f.style.top = y + 'px';
      box.appendChild(f);
      var a = z(-18, 18), b = z(-18, 18);
      var anim = f.animate([{ transform: 'translate(0,0)', opacity: 0 },
                            { transform: 'translate(' + a + 'px,' + fall * .12 + 'px)', opacity: 1, offset: .12 },
                            { transform: 'translate(' + b + 'px,' + fall * .6 + 'px)', opacity: 1, offset: .6 },
                            { transform: 'translate(' + (a + b) / 2 + 'px,' + fall + 'px)', opacity: 0 }],
                           { duration: d, easing: 'linear', delay: verz || 0 });
      anim.onfinish = function () { f.remove(); };
    }
    // von den Buchstaben
    (function rieseln() {
      var alter = (Date.now() - start) / 1000;
      if (alter > 6 && stellen.length) {
        var s = stellen[Math.floor(Math.random() * stellen.length)];
        var rp = p.getBoundingClientRect(), rx = box.getBoundingClientRect();
        var n = Math.random() < .2 ? 3 : 1;
        for (var i = 0; i < n; i++) {
          var y = rp.top - rx.top + s[1] / 100 * rp.height;
          fallen(rp.left - rx.left + s[0] / 100 * rp.width + z(-5, 5), y, rx.height - y + z(-10, 30), z(2600, 5200), true, z(2, 4.5), i * z(80, 260));
        }
      }
      setTimeout(rieseln, z(700, 2000) * (alter < 40 ? 1.4 : 1));
    })();
    // von oben über die ganze Box
    (function schneien() {
      var rx = box.getBoundingClientRect();
      fallen(z(0, rx.width), -6, rx.height + 12, z(7000, 12000), Math.random() < .55, z(1.8, 4.2));
      setTimeout(schneien, z(250, 650));
    })();
  }
  var bereit = document.fonts && document.fonts.load ? document.fonts.load('700 1em "Dancing Script"') : Promise.resolve();
  bereit.then(los, los);
})();
