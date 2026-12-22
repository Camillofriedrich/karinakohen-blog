/* Schnee auf „Feliz Navidad mein Herz“ (Schrift Parisienne): Hauben auf den obersten Bögen jedes Buchstabens
   (aus der Schrift vermessen: [links, rechts, Höhe über der Grundlinie] in em), wachsen langsam; ab und zu rieseln Flocken. */
(function () {
  if (/nach-weihnachten/.test(document.documentElement.className)) return;
  var p = document.getElementById('gruss-titel'); if (!p) return;
  var box = p.closest('.gruss');
  var KANTE = {"F":[[0.286,0.743,0.687],[0.961,1.087,0.674]],"H":[[0.286,0.576,0.743],[0.974,1.132,0.742]],"N":[[1.168,1.395,0.784]],"a":[[0.155,0.306,0.343]],"d":[[0.494,0.543,0.65]],"e":[[0.155,0.276,0.357]],"i":[[0.162,0.218,0.458]],"l":[[0.274,0.392,0.708]],"m":[[0.285,0.384,0.369]],"n":[[0.113,0.198,0.359]],"r":[[0.092,0.117,0.345]],"v":[[0.102,0.14,0.356],[0.262,0.312,0.354]],"z":[[0.095,0.261,0.352]]};
  var z = function (a, b) { return a + Math.random() * (b - a); };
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
    var fs = parseFloat(getComputedStyle(p).fontSize);
    buchstaben.forEach(function (b) {
      var s = b[0], segs = KANTE[b[1]] || [];
      if (!segs.length) return;
      var m = document.createElement('i'); m.className = 'grundlinie'; s.appendChild(m);
      var grund = (m.getBoundingClientRect().bottom - s.getBoundingClientRect().top) / fs;   // Grundlinie unter Oberkante des Buchstabens, in em
      s.removeChild(m);
      segs.forEach(function (seg) {
        var breite = seg[1] - seg[0];
        var l = seg[0] - z(.0, Math.min(.03, breite * .2)), r = seg[1] + z(.0, Math.min(.03, breite * .2));
        var h = Math.min(.16, z(.3, .55) * (r - l) + z(.02, .04));
        var k = document.createElement('span'); k.className = 'kappe';
        k.style.left = l.toFixed(3) + 'em'; k.style.width = (r - l).toFixed(3) + 'em';
        k.style.top = (grund - seg[2] + .012 - h).toFixed(3) + 'em'; k.style.height = h.toFixed(3) + 'em';
        k.style.borderRadius = [z(40,70),z(40,70),z(10,25),z(10,25)].map(function(v){return v.toFixed(0)+'%';}).join(' ') + ' / ' + [z(90,100),z(85,100),z(18,30),z(18,30)].map(function(v){return v.toFixed(0)+'%';}).join(' ');
        k.style.setProperty('--dauer', z(25, 80).toFixed(0) + 's');
        k.style.setProperty('--verz', z(0, 12).toFixed(1) + 's');
        s.appendChild(k);
      });
    });
    var start = Date.now();
    function flocke() {
      var alter = (Date.now() - start) / 1000;
      if (alter > 6) {
        var n = Math.random() < .2 ? 3 : 1;
        var ks = p.querySelectorAll('.kappe'); if (!ks.length) return;
        var k = ks[Math.floor(Math.random() * ks.length)];
        var rk = k.getBoundingClientRect(), rx = box.getBoundingClientRect();
        for (var i = 0; i < n; i++) {
          var f = document.createElement('span'); f.className = 'flocke';
          f.style.setProperty('--f', z(2, 4.5).toFixed(1) + 'px');
          var x = rk.left - rx.left + z(.1, .9) * rk.width, y = rk.bottom - rx.top - 2;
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
  }
  var bereit = document.fonts && document.fonts.load ? document.fonts.load('400 1em Parisienne') : Promise.resolve();
  bereit.then(los, los);
})();
