# Evas Hundeschule Blueprint

## System Overview
Statische Website einer Hundeschule im Allgäu, ohne Build-Schritt: `index.html` im Browser öffnen genügt. Die acht HTML-Seiten entstehen aus [`tools/gen.py`](./tools/EGM.md); Design und Verhalten liegen in [`assets/`](./assets/EGM.md); Fotos in `images/`. Menschenlesbare Projektnotizen stehen in [`README.md`](./README.md), diese Datei ist der Code-Vertrag.

## Subdirectories & System Boundaries
- tools: [./tools/EGM.md](./tools/EGM.md) - Generator, schreibt alle HTML-Seiten (`python3 tools/gen.py`).
- assets: [./assets/EGM.md](./assets/EGM.md) - `style.css`, `app.js`, Schriften.
- images: kein Code, keine eigene Datei. Enthält je Foto `<name>.jpg` (1000 px) und `<name>-600.jpg` (600 px); `gen.py` verweist auf beide.

## Global Invariants
- HTML nie von Hand ändern, sondern in `tools/gen.py` und neu generieren; Handänderungen werden überschrieben.
- Änderungen laufen über Branch und Pull Request, nie direkt auf `main`.
- Neue Bilder: sprechender Dateiname in `images/`, beide Größen, sinnvoller Alt-Text im Generator.
- Die Seiten teilen sich ein Skript und ein Stylesheet; IDs und Klassen zwischen `gen.py` und `app.js` sind ein gemeinsamer Vertrag (Details in [tools](./tools/EGM.md) und [assets](./assets/EGM.md)).

## Global Side Effects
- Läuft der Generator, werden `index.html`, `training.html`, `ablauf.html`, `ueber-eva.html`, `stimmen.html`, `kontakt.html`, `impressum.html`, `datenschutz.html` überschrieben.
- Im Browser: nur `sessionStorage` für die Scrollposition. Externe Verbindungen entstehen nur durch Nutzerklicks auf Links (`tel:`, WhatsApp, Unsplash).

## System Verification
- Run: `python3 tools/gen.py && git diff --stat` (keine Testsuite vorhanden).
