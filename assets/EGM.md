# assets

## Overview
Design und Verhalten der Website: ein Stylesheet, ein kleines Skript und die selbst gehosteten Schriften. Keine Build-Schritte, jede Seite lädt `style.css` und `app.js` direkt (erzeugt von [`tools/gen.py`](../tools/EGM.md)).

## Interface
- `style.css`: Design-Tokens in `:root`, `@font-face` für Figtree und Fraunces (normal und kursiv), Layout und Komponenten, Breakpoints bei `48rem`, `56rem`, `72rem`, Regeln für `prefers-reduced-motion` [style.css:`:root`, `@font-face`, `@media`].
- `app.js`: eine selbstaufrufende Funktion ohne Exporte [app.js:IIFE]. Sie erledigt, in dieser Reihenfolge:
  - Scrollposition pro Seite merken und beim Zurück/Neuladen wiederherstellen (`sessionStorage`-Schlüssel `scroll:<pfad>`).
  - Sanftes Scrollen nur nach Klick auf `a[href^="#"]` (Klasse `smooth` für 1,2 s).
  - Mobiles Menü: `.burger` schaltet `#menu` (`open`, `aria-expanded`, `aria-label`); Escape und Klick auf einen Link schließen es.
  - Aktiver Menüpunkt über `aria-current="page"` anhand `body[data-page]`.
  - Einblenden von `.rv`-Elementen per `IntersectionObserver` (Klasse `in`).
  - Leinen-Fortschritt: `#leash` bekommt `scaleX` nach Scrollanteil.
  - Wetter-Schalter auf der Startseite: `#b-sun`, `#b-rain`, `#stage`, `#p-sun`, `#p-rain`.
  - `.year` bekommt das aktuelle Jahr.
- `fonts/`: `figtree.woff2`, `fraunces.woff2`, `fraunces-italic.woff2`.

## Invariants
- `app.js` setzt `html.js` als Erstes; CSS darf Einblend-Zustände nur hinter `.js` verstecken, sonst bleibt Inhalt ohne Skript unsichtbar [app.js:`root.classList.add('js')`].
- Ohne `IntersectionObserver` oder bei `prefers-reduced-motion` werden alle `.rv`-Elemente sofort sichtbar und das sanfte Scrollen entfällt [app.js:`reduce`, `items`].
- `#menu`, `.burger` und `#leash` müssen auf jeder Seite existieren, sonst bricht das Skript beim Start ab [app.js:`burger`, `menu`, `leash`]. Nur der Wetter-Block ist optional (`if(stage)`).
- Schriften werden mit `font-display:swap` geladen; der Preload in `head()` zeigt auf `fonts/figtree.woff2` [style.css:`@font-face`].
- Pfade in `style.css` sind relativ zu `assets/` (`url(fonts/…)`).

## Side Effects
- Schreibt `scroll:<pfad>` in `sessionStorage` bei `pagehide` und beim Verbergen des Tabs; Fehler werden still verschluckt [app.js:`savePos`].
- Setzt `history.scrollRestoration='manual'` [app.js:`scrollRestoration`].
- Setzt Texte und Klassen im DOM (`.year`, `aria-*`, `.rain`, `.in`). Kein Netzwerkzugriff, keine Cookies.

## Verification
- Run: `python3 tools/gen.py`, dann `index.html` im Browser öffnen und prüfen: Menü auf schmalem Fenster, Sonne/Regen-Schalter, Zurück-Navigation behält die Scrollposition. (Es gibt keine automatischen Tests.)
