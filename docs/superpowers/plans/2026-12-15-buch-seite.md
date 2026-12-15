# Buch-Seite Implementation Plan

**Goal:** Eine einzelne, statische Seite zum Buch „Geld in guten Händen“.
**Architecture:** Eine `index.html` mit eingebettetem CSS und dem Cover als Bilddatei. Kein JavaScript, kein Build-Schritt.
**Tech Stack:** HTML, CSS, Python 3 (nur Standardbibliothek) für den Check.
**Spec:** `docs/superpowers/specs/2026-12-15-buch-seite-design.md`
**Ausführung:** direkt in einer Sitzung, auf dem Branch `feat/buch-seite`.

## Global Constraints

- Texte wortwörtlich aus der Spec.
- Nur diese Farben: `#FFFFFF`, `#FFF9D6`, `#378ADD`, `#1F5FA8`, `#F5C542`, `#1F2933`.
- Keine fremden Server, keine Cookies, kein Skript, nur relative Pfade.
- `noindex` bis zum offiziellen Start.

## Review Focus

- Sehr schmale Handys (320 px): kein seitliches Scrollen.
- Schrift lädt nicht: Seite bleibt mit Georgia lesbar.
- Auslieferung im Unterordner: Schrift wird trotzdem gefunden.
- Stark vergrößerter Text (200 %): nichts wird abgeschnitten.
- Geteilter Link: Titel und Beschreibung sind vorhanden.

### Task 1: Seite

**Files:** Create `index.html`, `images/cover.webp`, `.nojekyll`; Test `tests/check.py`

- [ ] `tests/check.py` schreiben: Texte, Reihenfolge der Überschriften, Farben, keine fremden Adressen, kein Skript, `noindex`, Beschreibung
- [ ] `python3 tests/check.py` schlägt fehl, weil `index.html` fehlt
- [ ] `index.html` bauen, Check läuft durch (außer Schrift)

### Task 2: Schrift

**Files:** Create `fonts/SourceSerif4-Semibold.woff2`, `fonts/OFL.txt`

- [ ] Nach Margits Okay aus dem offiziellen Adobe-Repo laden
- [ ] `python3 tests/check.py` läuft vollständig durch

### Task 3: Prüfung und Deploy

- [ ] Browser bei 320, 375, 768 und 1280 px: kein seitliches Scrollen, keine Überlappung
- [ ] Review des ganzen Branches
- [ ] Nach Margits Okay: auf `main` bringen, GitHub Pages einschalten, Live-Adresse prüfen
