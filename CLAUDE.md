# Evas Hundeschule Website Blueprint

## System Overview
Statische Website für Evas Hundeschule (Allgäu), kein Build-Schritt. Die acht HTML-Seiten im Hauptverzeichnis werden von `tools/gen.py` erzeugt; `assets/` liefert Design und Verhalten, `images/` die Fotos. Texte sind auf Deutsch, warm und einladend für Hundeneulinge. Mehr Hintergrund steht in [README.md](./README.md).

## Local Interface & Invariants
- Seiten: `index.html`, `training.html`, `ablauf.html`, `ueber-eva.html`, `stimmen.html`, `kontakt.html`, `impressum.html`, `datenschutz.html` [tools/gen.py:`__main__`].
- Die HTML-Dateien nie von Hand ändern, sie werden von `python3 tools/gen.py` überschrieben. Änderungen gehören in `tools/gen.py`.
- Bilder liegen in `images/` mit sprechenden Namen (`welpe-liegt-im-gras.jpg`) in zwei Größen: `NAME.jpg` und `NAME-600.jpg`. Jedes Bild braucht einen Alt-Text, hinterlegt in `IMG`/`LOCAL` in `tools/gen.py`.
- Ausnahme: `images/PHOTO-2026-04-18-16-56-11 2.jpg` wird in `gen.py` nicht verwendet und hat keinen sprechenden Namen [tools/gen.py:`LOCAL`].

## Subdirectories & System Boundaries
- tools: [./tools/CLAUDE.md](./tools/CLAUDE.md) - Generator `gen.py` für alle Seiten.
- assets: [./assets/CLAUDE.md](./assets/CLAUDE.md) - `style.css`, `app.js`, Schriften.
- images: keine Contract-Datei (kein Code); Fotos, vom Generator über `IMG` und `LOCAL` referenziert.

## Global Invariants
- Änderungen immer als Pull Request, nie direkt auf `main`.
- Wichtige Stände bekommen einen Tag (z. B. `v1.0-live`); zurück geht es per Tag oder Revert.
- Platzhalter sind mit `<!-- BEISPIEL: ... -->` markiert; Datenschutz ist noch Platzhalter und braucht eine rechtliche Fassung.
- Kontaktdaten (Telefon, WhatsApp) stehen einmal in `tools/gen.py` (`TEL`, `TEL_HREF`, `WA`).

## Global Side Effects
- `python3 tools/gen.py` überschreibt alle acht HTML-Seiten im Hauptverzeichnis.
- Im Browser: `sessionStorage` für die Scrollposition, `localStorage` (`welcome-seen`) fürs Willkommens-Pop-up. Externe Verbindungen nur über Links (WhatsApp, Unsplash-Bildnachweis).

## System Verification
- Run: `python3 tools/gen.py && git diff --stat`, dann `index.html` im Browser öffnen.
