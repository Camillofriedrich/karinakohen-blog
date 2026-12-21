/* Schnee auf „FELIZ NAVIDAD MEIN HERZ“ (Weihnachten 2026): Schneehauben wachsen langsam auf den Buchstaben,
   ab und zu rieseln Flocken herunter. Nur auf der Startseite, nur solange site.weihnachten. */
(function () {
  if (/nach-weihnachten/.test(document.documentElement.className)) return;
  var p = document.getElementById('gruss-titel'); if (!p) return;
  var box = p.closest('.gruss');
  var text = p.textContent.trim();
  p.setAttribute('aria-label', text);
  p.textContent = '';
  var z = function (a, b) { return a + Math.random() * (b - a); };
  var woerter = text.split(/\s+/), buchstaben = [];
  woerter.forEach(function (wort, i) {
    var w = document.createElement('span'); w.style.whiteSpace = 'nowrap'; w.setAttribute('aria-hidden', 'true');
    wort.split('').forEach(function (ch) {
      var s = document.createElement('span'); s.className = 'b'; s.textContent = ch;
      var spitz = /[AVMW]/i.test(ch);
      s.style.setProperty('--sl', (spitz ? z(18, 26) : z(-10, 10)).toFixed(1) + '%');
      s.style.setProperty('--sr', (spitz ? z(18, 26) : z(-10, 10)).toFixed(1) + '%');
      s.style.setProperty('--sh', z(.07, .17).toFixed(3) + 'em');
      s.style.setProperty('--st', z(.17, .21).toFixed(3) + 'em');
      s.style.setProperty('--br', [z(30,60),z(30,60),z(15,35),z(15,35)].map(function(v){return v.toFixed(0)+'%';}).join(' ') + ' / ' + [z(70,100),z(60,100),z(20,40),z(20,40)].map(function(v){return v.toFixed(0)+'%';}).join(' '));
      s.style.setProperty('--dauer', z(25, 80).toFixed(0) + 's');
      s.style.setProperty('--verz', z(0, 12).toFixed(1) + 's');
      w.appendChild(s); buchstaben.push(s);
    });
    p.appendChild(w);
    if (i < woerter.length - 1) p.appendChild(document.createTextNode(' '));
  });
  var start = Date.now();
  function flocke() {
    var alter = (Date.now() - start) / 1000;
    if (alter > 6) {
      var n = Math.random() < .2 ? 3 : 1;
      var b = buchstaben[Math.floor(Math.random() * buchstaben.length)];
      var rb = b.getBoundingClientRect(), rx = box.getBoundingClientRect();
      for (var i = 0; i < n; i++) {
        var f = document.createElement('span'); f.className = 'flocke';
        var g = z(2, 4.5); f.style.setProperty('--f', g.toFixed(1) + 'px');
        var x = rb.left - rx.left + z(.15, .85) * rb.width, y = rb.top - rx.top + rb.height * .2;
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
