# tools

## Overview
Der Generator der Website. Alle acht HTML-Seiten im Repo-Hauptverzeichnis entstehen hier, damit Navigation, Footer und Bildbehandlung überall gleich sind. Die HTML-Dateien werden nie von Hand gepflegt.

## Interface
- Aufruf: `python3 tools/gen.py` (kein Argument). Schreibt `index.html`, `training.html`, `ablauf.html`, `ueber-eva.html`, `stimmen.html`, `kontakt.html`, `impressum.html`, `datenschutz.html` [gen.py:`__main__`, `write`].
- Seiten-Funktionen, je eine pro Datei: `index`, `training`, `ablauf`, `ueber_eva`, `stimmen`, `kontakt`, `impressum`, `datenschutz` [gen.py:`index` … `datenschutz`].
- Layout-Bausteine: `head(page, title, desc, og_title)`, `foot()`, `cta_band(dark, title)`, `voice_card(text, name)`, `wave()`, `stage_html()` [gen.py:`head`, `foot`, `cta_band`, `voice_card`, `wave`, `stage_html`].
- Bild-Bausteine: `img` und `photo` für Unsplash-Bilder (`IMG`), `limg` und `lphoto` für Evas eigene Fotos (`LOCAL`), `ph` für Platzhalter-Figuren, `avatar` [gen.py:`img`, `limg`, `photo`, `lphoto`, `ph`, `avatar`].
- Inhaltsdaten: `NAV` (Menü und Fußzeile), `VOICES` und `HOME_VOICES` (Kundenstimmen), `TEL`, `TEL_HREF`, `WA`, `WA_HELLO` (Kontaktwege), `JSONLD` (Schema.org-Block, nur Startseite) [gen.py:`NAV`, `VOICES`, `HOME_VOICES`, `TEL`, `WA_HELLO`, `JSONLD`].

## Invariants
- Jede Seite wird über `head(page, …)` erzeugt, und `page` ist zugleich `<body data-page>`. [`assets/app.js`](../assets/EGM.md) markiert damit den aktiven Menüpunkt; der Wert muss ein Schlüssel aus `NAV` sein [gen.py:`head`, `NAV`].
- Jedes `IMG`- und `LOCAL`-Bild braucht `images/<name>.jpg` (1000 px) und `images/<name>-600.jpg` (600 px); `srcset` verweist auf beide. Zum Stand dieses Vertrags sind alle vorhanden [gen.py:`img`, `limg`].
- Die Element-IDs `stage`, `b-sun`, `b-rain`, `p-sun`, `p-rain`, `leash`, `menu` und die Klassen `burger`, `rv`, `year` sind der Vertrag mit `assets/app.js`; wer sie hier umbenennt, bricht dort das Verhalten [gen.py:`stage_html`, `head`, `foot`].
- Anker-Ziele `kontakt.html#anmelden`, `kontakt.html#anfahrt`, `training.html#welpen`, `#gruppe`, `#einzel` müssen als `id` auf den Zielseiten bleiben [gen.py:`index`, `training`, `kontakt`].
- Platzhalter sind mit `<!-- BEISPIEL: … -->` markiert (`ph`, `avatar`, `og:url`/`og:image` in `head`); sie sind bewusst sichtbar, bis echte Inhalte da sind [gen.py:`ph`, `avatar`, `head`].
- Kundenstimmen in `HOME_VOICES` sind wörtliche Einträge aus `VOICES`, nicht umformuliert [gen.py:`HOME_VOICES`].

## Side Effects
- Schreibt (überschreibt) die acht HTML-Dateien im Repo-Hauptverzeichnis, ermittelt aus `OUT` (Elternordner von `tools/`) [gen.py:`OUT`, `write`].
- Kein Netzwerkzugriff, keine Abhängigkeiten außerhalb der Python-Standardbibliothek (`os`, `html`) [gen.py:Imports].
- Von Hand geänderte HTML-Dateien gehen beim nächsten Lauf verloren.

## Verification
- Run: `python3 tools/gen.py && git diff --stat` (es gibt keine Testsuite; sauber ist, wenn nur gewollte Seiten Änderungen zeigen).
