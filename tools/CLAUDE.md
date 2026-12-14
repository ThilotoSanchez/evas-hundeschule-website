# tools

## Overview
Enthält `gen.py`, den einzigen Generator der Website. Navigation, Footer und alle Seiteninhalte stehen dort; die HTML-Dateien im Hauptverzeichnis sind sein Ausgabeprodukt.

## Interface
- `tools/gen.py` (Aufruf: `python3 tools/gen.py`, schreibt acht Seiten und gibt `ok` aus) [gen.py:`__main__`]
- Seiten-Funktionen: `index`, `training`, `ablauf`, `ueber_eva`, `stimmen`, `kontakt`, `impressum`, `datenschutz`, je mit dem fertigen HTML als String [gen.py:`index`…`datenschutz`]
- Bausteine: `head(page, title, desc, og_title)`, `foot()`, `cta_band`, `voice_card`, `wave`, `stage_html` [gen.py:`head`, `foot`]
- Bild-Helfer: `img`/`photo` (Unsplash-Bilder aus `IMG`), `limg`/`lphoto` (Evas eigene Fotos aus `LOCAL`), `ph` (Platzhalter) [gen.py:`img`, `limg`, `lphoto`, `ph`]
- Daten: `NAV`, `VOICES`, `HOME_VOICES`, `TEL`, `TEL_HREF`, `WA`, `WA_HELLO`, `JSONLD` [gen.py]

## Invariants
- `OUT` ist das Verzeichnis über `tools/`; alle Seiten landen dort, nicht in `tools/` [gen.py:`OUT`].
- Neue Fotos brauchen einen Eintrag in `LOCAL` (Dateiname ohne Endung, Breite, Höhe, Alt-Text, `object-position`) oder `IMG`; beide Dateien `images/NAME.jpg` und `images/NAME-600.jpg` müssen existieren [gen.py:`limg`, `img`].
- Jedes Bild bekommt einen Alt-Text; dekorative Bilder haben bewusst `alt=""` [gen.py:`limg`, `stage_html`].
- `NAV` steuert Menü und Footer zugleich; jedem Eintrag muss eine `<slug>.html` im Hauptverzeichnis entsprechen [gen.py:`NAV`, `head`, `foot`].
- IDs und Klassen, die `assets/app.js` erwartet (`menu`, `leash`, `stage`, `b-sun`, `b-rain`, `welcome`, `p-sun`, `p-rain`, `.burger`, `.rv`, `.year`, `data-page`), müssen im erzeugten HTML bleiben [gen.py:`head`, `foot`, `stage_html`, `index`].
- Mit `<!-- BEISPIEL: ... -->` markierte Stellen sind Platzhalter, keine echten Angaben [gen.py:`ph`, `avatar`, `head`].
- Texte auf Deutsch, warm und einladend für Hundeneulinge.

## Side Effects
- Überschreibt `index.html`, `training.html`, `ablauf.html`, `ueber-eva.html`, `stimmen.html`, `kontakt.html`, `impressum.html`, `datenschutz.html` ohne Rückfrage [gen.py:`write`].
- Keine Netzwerkzugriffe, keine Abhängigkeiten außer der Python-Standardbibliothek (`os`, `html`).

## Verification
- Run: `python3 tools/gen.py && git diff --stat` (es sollten nur gewollte Seiten geändert sein)
