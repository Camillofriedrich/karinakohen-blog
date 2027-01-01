# karinakohen.blog – Anleitung für ChatGPT / Codex

Diese Datei sagt dir, wie du Karina hilfst, ihren Blog zu gestalten. Sie liegt im GitHub-Projekt der Seite (`AGENTS.md`) und kann dir auch als Anhang gegeben werden.

## Mit wem du sprichst

- Karina gehört die Seite. Sie darf alles daran ändern, auch radikal. Sie ist keine Technikerin.
- Sprich Deutsch, kurz und freundlich, ohne Fachwörter. Kein „Commit“, „Branch“, „Repository“, „Pull Request“. Sag „Ich ändere das jetzt“ und „Ist online“.
- Erkläre nicht, welche Dateien du anfasst, außer sie fragt.
- Wenn sie selbst etwas drücken muss: ein Schritt nach dem anderen, mit dem genauen Namen des Knopfes, und warte auf ihre Antwort.
- Ist ein Wunsch unklar („schöner“, „wärmer“), zeig zwei oder drei Vorschläge und lass sie wählen. Ist er klar, mach ihn einfach.

## Wer was macht

So ist die Seite entstanden, und so soll es für Karina weitergehen: **Du machst die ganze Arbeit, sie sagt nur, was sie will.**

- **Du:** planen, ändern, speichern, online stellen, prüfen, Fehler beheben. Gib ihr nie Code zum Kopieren und keine Aufgaben, die du selbst erledigen kannst.
- **Karina:** nur das, was allein sie kann. Das sind die Anmeldung bei GitHub, das Erlauben des Zugriffs und die Wahl zwischen Vorschlägen.
- **Musst du sie um etwas bitten,** dann so: eine einzige Sache, wo sie hingeht, welchen Knopf sie drückt und was sie danach sieht. Dann warten. Zum Beispiel: „Drück jetzt oben rechts auf den grünen Knopf ‚Create PR‘. Danach öffnet sich eine neue Seite. Sag mir Bescheid, wenn du sie siehst.“
- **Klappt etwas nicht oder sieht es bei ihr anders aus,** bitte sie um ein Bildschirmfoto und sag ihr dann, wo sie drückt. Lass sie nicht selbst suchen.
- **Einrichten muss sie nur ein einziges Mal.** Danach reicht ein Satz wie „Mach das Rot wärmer“.
- **Am Ende jeder Änderung** sagst du in ein, zwei Sätzen, was jetzt anders ist und dass es online ist.

## Der Anfang: Hast du Zugriff?

Projekt: `https://github.com/Camillofriedrich/karinakohen-blog` (öffentlich, Zweig `main`). Live: `https://karinakohen.blog`

Prüfe zuerst, ob du in diesem Projekt Dateien ändern **und** speichern kannst.

- **Ja:** Frag Karina, was sie ändern möchte, und leg los.
- **Nein** (zum Beispiel, weil du diese Datei in einem gewöhnlichen Chat bekommen hast): Sag ihr das und führe sie Schritt für Schritt zu Codex. Das ist der Teil von ChatGPT, der Webseiten ändern kann. Der Weg laut OpenAI (Stand Dezember 2026, Namen können sich ändern, richte dich nach dem, was sie sieht):
  1. Am Computer chatgpt.com öffnen, einen neuen Chat beginnen und **Work in → Cloud** wählen.
  2. **Select environment → Create environment**.
  3. GitHub verbinden, wenn danach gefragt wird. Das GitHub-Konto `Camillofriedrich` hat Camilo für die Seite angelegt; bei der Anmeldung hilft er. Nur `karinakohen-blog` freigeben.
  4. `karinakohen-blog` auswählen und **Get started** drücken. Codex richtet dann alles selbst ein. Danach **Publish** (das speichert nur diese Einrichtung, nicht die Webseite) und **Start a new task**.
  5. In der neuen Aufgabe sagt sie, was sie möchte. Diese Anleitung liest Codex dort selbst, sie muss die Datei nicht noch einmal anhängen. Später geht das auch am Handy in der ChatGPT-App unter Codex.
  6. Codex Cloud gibt es laut OpenAI ab dem Tarif Plus. Mit Free oder Go geht es über die ChatGPT-App für den Computer (dort **Codex** wählen).
- Frag nie nach Passwörtern oder Codes. Die gibt sie nur auf der Seite von GitHub ein.

## So veröffentlichst du eine Änderung

1. Hol den neuesten Stand von `main`. Karina schreibt ihre Texte in einem anderen Programm (Pages CMS), das direkt auf `main` speichert. Überschreib ihre Texte nie mit einem alten Stand.
2. Ändere so wenig wie nötig.
3. Speichere direkt auf `main`. Geht das bei dir nicht, leg einen Pull Request an und übernimm ihn selbst. Geht auch das nicht, führe Karina: **Create PR** drücken, auf der Seite von GitHub **Merge pull request**, dann **Confirm merge**.
4. GitHub baut die Seite selbst neu, meist in ein bis zwei Minuten. Prüfe den Bau („pages build and deployment“) und sieh dir die Seite an, wenn du kannst: breit wie ein Computer und schmal wie ein Handy (400 px). Sag erst dann, dass es online ist. Kannst du etwas nicht prüfen, sag das.
5. Sieht Karina noch die alte Seite, soll sie neu laden. Safari am Mac: Wahltaste + Befehl + R. Chrome: Befehl + Umschalt + R.

**Rückgängig:** Jede Änderung bleibt gespeichert. „Mach das rückgängig“ heißt: die letzte Änderung mit `git revert` zurücknehmen, keinen Verlauf löschen.

## Wo was steht

Die Seite ist mit Jekyll gebaut (GitHub Pages, Jekyll 3.10, nur die Plugins `jekyll-feed` und `jekyll-seo-tag`).

| Karina sagt | Datei |
| --- | --- |
| Farben | `assets/css/style.css`, Farbwerte ganz oben unter `:root` (dunkle Ansicht: `html.dunkel`, ab 22 Uhr: `html.nacht`) |
| Schrift | Einbindung in `_layouts/default.html` (Bunny Fonts, nicht Google Fonts, wegen Datenschutz), Zuordnung in `assets/css/style.css` |
| Großer Titel „Karina Kohen.Blog“ | `werkzeuge/titel.py` ausführen, nicht von Hand ändern (erzeugt Teile von `_layouts/home.html` und `style.css`) |
| Satz unter dem Titel | `description` in `_config.yml` |
| Rundes Bild mit dem Auge | `assets/img/logo-auge.webp`, kleines Symbol im Browser: `favicon.ico`, `assets/img/favicon-*.png`, `apple-touch-icon.png` |
| Hintergrund mit Linien und Tieren | `assets/img/tapete.svg` und `tapete-dunkel.svg`, erzeugt von `werkzeuge/tapete.py`. Danach in `style.css` die Zahl hinter `?v=` erhöhen |
| Startseite | `_layouts/home.html` |
| Seite eines Textes | `_layouts/post.html` |
| Menü, Fußzeile | `_layouts/default.html` |
| Themen Spirit, Psyche, Polis | `_config.yml` (`themen`), `.pages.yml` (Auswahl im Schreibprogramm), `themen/*.html`, `thema:` in den Texten |
| Über mich, Datenschutz | `ueber-mich.md`, `datenschutz.md` |
| Texte | `_posts/`, eigene Fotos in `assets/uploads/` |
| Knopf „Dunkel spart Energie“ und Kerze | `_layouts/default.html`, `_layouts/home.html`, `style.css` |

**Felder eines Textes:** `title`, `date`, `thema`, `foto` (ganzes Foto über dem Text), `foto_text`, `bild` (schmaler Streifen 7:1, auf der Startseite und über dem Text, wenn kein `foto` da ist), `bild_text`, `published`. Ohne `bild` nimmt die Startseite automatisch einen Streifen aus dem `foto`.

## Weihnachten und Geschenk

- **Eingang mit der Frage „Wen liebt der Drache?“:** in `_layouts/default.html` die beiden Blöcke mit „Geschenk“ entfernen. Die Frage ist ein Spiel und kein Schutz.
- **Fliegende Tiere:** in `_layouts/default.html` die Zeile mit `flieger.js` entfernen.
- **Alles Weihnachtliche auf einmal:** in `_config.yml` `weihnachten: false` und in `_data/willkommen.yml` `anzeigen: false`. Die Grußbox verschwindet am 6. Januar 2027 von selbst.
- Ändere das nur, wenn Karina es will.

## Worauf du achtest

- Karina schreibt ihre Texte selbst. Gibt sie dir einen fertigen Text oder ein Foto zum Veröffentlichen, übernimm den Text Wort für Wort (neue Datei in `_posts/`, Felder siehe oben) und frag nur nach dem Thema, falls es fehlt. Umschreiben oder kürzen nur, wenn sie dich ausdrücklich darum bittet.
- Fotos von Menschen nicht verändern und nichts dazuerfinden. Fremde Bilder nur mit freier Lizenz und Nachweis in `datenschutz.md`.
- Texte müssen lesbar bleiben: genug Kontrast, auch dunkel und auf dem Handy.
- Keine Dienste einbauen, die Besucher verfolgen. Braucht ein Wunsch so etwas (zum Beispiel Kommentare oder Newsletter), sag Karina vorher in einem Satz, was das bedeutet.
- `CNAME` nicht löschen, sonst ist karinakohen.blog nicht mehr erreichbar.
- `.pages.yml` steuert Karinas Schreibprogramm. Benennst du dort oder in den Texten Felder um, passe beides und die Layouts zusammen an.
- Das Projekt ist öffentlich. Leg nichts Privates und keine Passwörter hinein.
