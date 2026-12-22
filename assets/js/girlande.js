/* Goldene Perlengirlande am oberen Rand der Grußbox (seit 22.12.2026). Zeichnet echte runde Perlen in Bildschirmpunkten,
   Computer: 8 Bögen, Handy: 4. Die Kugeln (home.html) hängen in gleichem Abstand an den Knoten und in der Mitte der Bögen.
   Tiefe der Bögen: CSS-Variable --bogen an .kugeln. */
(function () {
  var halter = document.querySelector('.kugeln'); if (!halter) return;
  var NS = 'http://www.w3.org/2000/svg', svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('class', 'girlande'); svg.setAttribute('aria-hidden', 'true');
  halter.appendChild(svg);
  var alt = 0;
  function zeichnen() {
    var b = halter.offsetWidth; if (!b || b === alt) return; alt = b;
    var handy = window.matchMedia && matchMedia('(max-width:600px)').matches;
    var boegen = handy ? 4 : 8, tief = parseFloat(getComputedStyle(halter).getPropertyValue('--bogen')) || 30;
    var r = handy ? 1.7 : 2.2, breite = b / boegen, teile = [], i, k;
    // Länge eines Bogens messen und Perlen gleichmäßig darauf verteilen
    var n = 200, punkte = [[0, 0]], laenge = [0];
    for (i = 1; i <= n; i++) {
      var t = i / n, x = t * breite, y = tief * (1 - Math.pow(2 * t - 1, 2));
      laenge.push(laenge[i - 1] + Math.hypot(x - punkte[i - 1][0], y - punkte[i - 1][1])); punkte.push([x, y]);
    }
    var zahl = Math.round(laenge[n] / (r * 2.25)), auf = [], j = 0;
    for (i = 1; i < zahl; i++) { while (laenge[j] < laenge[n] * i / zahl) j++; auf.push(punkte[j]); }
    for (k = 0; k < boegen; k++) auf.forEach(function (q) { teile.push('<circle cx="' + (k * breite + q[0]).toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="' + r + '"/>'); });
    for (k = 0; k <= boegen; k++) teile.push('<circle cx="' + (k * breite).toFixed(1) + '" cy="0" r="' + r * 1.75 + '"/>');
    svg.setAttribute('width', b); svg.setAttribute('height', tief + 10);
    svg.innerHTML = '<defs><radialGradient id="perle" cx=".36" cy=".3" r=".75"><stop offset="0" stop-color="#FFF6D2"/><stop offset=".35" stop-color="#F2CD62"/><stop offset=".7" stop-color="#D3A02E"/><stop offset="1" stop-color="#8A6214"/></radialGradient></defs><g fill="url(#perle)">' + teile.join('') + '</g>';
  }
  zeichnen();
  window.addEventListener('resize', zeichnen);
  window.addEventListener('load', zeichnen);
})();
