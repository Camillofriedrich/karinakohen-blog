/* Schnee auf dem Gruß: Hauben nur auf den flachen Oberkanten der Buchstaben (aus IBM Plex Mono gemessen),
   wachsen langsam; ab und zu rieseln Flocken. */
(function () {
  if (/nach-weihnachten/.test(document.documentElement.className)) return;
  var p = document.getElementById('gruss-titel'); if (!p) return;
  var box = p.closest('.gruss');
  var KANTE = {"F":[[0.086,0.534]],"E":[[0.086,0.522]],"L":[[0.108,0.219]],"I":[[0.08,0.519]],"Z":[[0.062,0.537]],"N":[[0.072,0.223],[0.43,0.527]],"A":[[0.218,0.382]],"V":[[0.025,0.15],[0.454,0.574]],"D":[[0.082,0.402]],"M":[[0.056,0.2],[0.407,0.543]],"H":[[0.072,0.183],[0.416,0.527]],"R":[[0.084,0.448]]};          // je Buchstabe: flache Oberkanten [von, bis] in em
  var OBEN = .243;           // Oberkante der Großbuchstaben unter der Zeilenoberkante (em)
  var text = p.textContent.trim();
  p.setAttribute('aria-label', text); p.textContent = '';
  var z = function (a, b) { return a + Math.random() * (b - a); };
  var buchstaben = [];
  text.split(/\s+/).forEach(function (wort, i, alle) {
    var w = document.createElement('span'); w.style.whiteSpace = 'nowrap'; w.setAttribute('aria-hidden', 'true');
    wort.split('').forEach(function (ch) {
      var s = document.createElement('span'); s.className = 'b'; s.textContent = ch;
      (KANTE[ch.toUpperCase()] || []).forEach(function (seg) {
        var breite = seg[1] - seg[0];
        var ueber = Math.min(.05, breite * .25);
        var l = seg[0] - z(.005, ueber), r = seg[1] + z(.005, ueber);
        var h = Math.min(.2, z(.35, .6) * (r - l) + z(.02, .05));
        var k = document.createElement('span'); k.className = 'kappe';
        k.style.left = l.toFixed(3) + 'em'; k.style.width = (r - l).toFixed(3) + 'em';
        k.style.top = (OBEN + .012 - h).toFixed(3) + 'em'; k.style.height = h.toFixed(3) + 'em';
        k.style.borderRadius = [z(40,70),z(40,70),z(8,18),z(8,18)].map(function(v){return v.toFixed(0)+'%';}).join(' ') + ' / ' + [z(90,100),z(85,100),z(14,24),z(14,24)].map(function(v){return v.toFixed(0)+'%';}).join(' ');
        k.style.setProperty('--dauer', z(25, 80).toFixed(0) + 's');
        k.style.setProperty('--verz', z(0, 12).toFixed(1) + 's');
        s.appendChild(k);
      });
      w.appendChild(s); buchstaben.push(s);
    });
    p.appendChild(w);
    if (i < alle.length - 1) p.appendChild(document.createTextNode(' '));
  });
  var start = Date.now();
  function flocke() {
    var alter = (Date.now() - start) / 1000;
    if (alter > 6) {
      var n = Math.random() < .2 ? 3 : 1;
      var b = buchstaben[Math.floor(Math.random() * buchstaben.length)];
      var rb = b.getBoundingClientRect(), rx = box.getBoundingClientRect();
      var em = parseFloat(getComputedStyle(p).fontSize);
      for (var i = 0; i < n; i++) {
        var f = document.createElement('span'); f.className = 'flocke';
        f.style.setProperty('--f', z(2, 4.5).toFixed(1) + 'px');
        var x = rb.left - rx.left + z(.1, .9) * rb.width, y = rb.top - rx.top + OBEN * em;
        f.style.left = x + 'px'; f.style.top = y + 'px';
        box.appendChild(f);
        var fall = rx.height - y + z(-10, 30), drift = z(-22, 22), d = z(2600, 5200);
        var a = f.animate([{ transform: 'translate(0,0)', opacity: 1 },
                           { transform: 'translate(' + drift * .4 + 'px,' + fall * .5 + 'px)', opacity: 1, offset: .5 },
                           { transform: 'translate(' + drift + 'px,' + fall + 'px)', opacity: 0 }],
                          { duration: d, easing: 'ease-in', delay: i * z(80, 260) });
        a.onfinish = (function (el) { return function () { el.remove(); }; })(f);
      }
    }
    setTimeout(flocke, z(700, 2000) * (alter < 40 ? 1.4 : 1));
  }
  setTimeout(flocke, 3000);
})();
