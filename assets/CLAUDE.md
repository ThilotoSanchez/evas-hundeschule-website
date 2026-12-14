# assets

## Overview
Design und Verhalten der Website: `style.css`, `app.js` und selbst gehostete Schriften in `fonts/` (Figtree, Fraunces). Die Dateien werden von jeder erzeugten Seite eingebunden.

## Interface
- `app.js`: eine selbstaufrufende Funktion ohne Exporte, wird mit `defer` geladen [app.js:1].
  - Scrollposition beim Zurückgehen merken und wiederherstellen (`sessionStorage`, Schlüssel `scroll:<pfad>`).
  - Sanftes Scrollen nur bei Klick auf `a[href^="#"]` (Klasse `smooth` auf `<html>`).
  - Mobiles Menü: `.burger` schaltet `#menu` (`open`, `aria-expanded`, Escape schließt).
  - Aktiver Menüpunkt über `body[data-page]` und `a[data-page]` (`aria-current="page"`).
  - Einblenden von `.rv` per `IntersectionObserver` (Klasse `in`).
  - Leinen-Fortschritt: `#leash` wird per `scaleX` skaliert.
  - Wetter-Schalter auf der Startseite: `#b-sun`/`#b-rain` schalten `#stage`, `#p-sun`, `#p-rain`.
  - Willkommens-Pop-up `#welcome` (`<dialog>`) beim ersten Besuch per `showModal()` nach 1,5 s, nicht auf Impressum/Datenschutz; Merker `welcome-seen` in `localStorage`.
  - `.year` bekommt das aktuelle Jahr.
- `style.css`: gestaltet die Klassen, die `tools/gen.py` ins HTML schreibt.
- `fonts/`: `figtree.woff2`, `fraunces.woff2`, `fraunces-italic.woff2`; `figtree.woff2` wird per `preload` geladen.

## Invariants
- `app.js` setzt `js` auf `<html>` als Erstes; CSS darf Einblend-Zustände nur unter `.js` verstecken, sonst bleibt Inhalt ohne JavaScript unsichtbar [app.js:2].
- `prefers-reduced-motion` schaltet sanftes Scrollen und Einblenden ab [app.js:`reduce`].
- `menu`, `burger` und `#leash` müssen auf jeder Seite existieren, sonst bricht das Skript ab [app.js:`burger.addEventListener`, `onScroll`]. `#stage` ist optional.
- Zugriff auf `sessionStorage` steht in `try/catch` (privater Modus) [app.js:`savePos`].
- Zugriff auf `localStorage` (`welcome-seen`) steht ebenfalls in `try/catch`; `.welcome:not([open])` bleibt `display:none`, damit Browser ohne `<dialog>` keine feste Karte zeigen [app.js, style.css].
- Dateinamen in `fonts/` müssen zu den `@font-face`-Regeln und dem `preload` in `tools/gen.py` passen.

## Side Effects
- Schreibt und liest `sessionStorage` und `localStorage` (`welcome-seen`); setzt `history.scrollRestoration = 'manual'`; ändert Klassen und `aria`-Attribute im DOM. Keine Netzwerkzugriffe.

## Verification
- Run: `python3 -m http.server` im Repo-Hauptverzeichnis und `index.html` im Browser prüfen (Menü auf schmalem Fenster, Wetter-Schalter, Zurück-Navigation).
