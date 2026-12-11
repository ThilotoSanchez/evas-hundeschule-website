# Evas Hundeschule – Website

Statische Website, kein Build-Schritt. `index.html` im Browser öffnen genügt.

## Aufbau

- `index.html`, `training.html`, `ablauf.html`, `ueber-eva.html`, `stimmen.html`, `kontakt.html`, `impressum.html`, `datenschutz.html`
- `assets/style.css`, `assets/app.js` – Design und Verhalten
- `tools/gen.py` – erzeugt die HTML-Seiten (Navigation, Footer und Inhalte stehen dort)

**Seiten ändern:** `tools/gen.py` bearbeiten und `python3 tools/gen.py` ausführen. Die HTML-Dateien nicht von Hand ändern, sie werden überschrieben.

## Arbeitsweise

- Änderungen laufen über Branches und Pull Requests, nie direkt auf `main`.
- Wichtige Stände bekommen einen Tag (zum Beispiel `v0.1-erster-entwurf`, `v1.0-live`). Zum Zurückgehen den Tag auschecken oder den Pull Request zurücknehmen (Revert).

## Offen

- Alle Fotos liegen in `images/` (je in 1000 px und 600 px). Ein Teil sind noch Unsplash-Platzhalter (Bildnachweis im Footer), Fotos für die Chito-Galerie und den Sachkundenachweis fehlen noch.
- Impressum steht (Angaben von Eva). Datenschutz ist noch Platzhalter und muss rechtlich erstellt werden.
- Preise und Termine für Agility, Fährte, Begleithund, Hausbesuch klären.
- Wegbeschreibung und Parkhinweis ergänzen.
