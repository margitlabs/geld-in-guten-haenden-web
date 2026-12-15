# Spec: Buch-Seite „Geld in guten Händen“

**Datum:** 15.12.2026
**Status:** Freigegeben am 15.12.2026

## Worum es geht

Eine erste, einfache Seite zum Buch. Wer den Titel hört und danach sucht, sieht hier, worum es geht, wann das Buch erscheint und wer es schreibt.

## Ziele

- Eine einzige Seite, ganz zum Thema Buch.
- Auf Handy und Computer gut lesbar.
- Newsletter-Formular und Töpfe-Check lassen sich später als eigene Abschnitte einfügen.

## Nicht Teil dieser Version

- Newsletter-Formular, Töpfe-Check, Workshops, endgültiges Buchcover, Brand Guideline, Besucherstatistik, eigene Domain.

## Das darf nicht passieren

- Private Details auf der Seite: kein Wohnort, kein Arbeitgeber.
- Beige oder Orange-Gelb im Design.
- Aufrufe an fremde Server oder Cookies.

## Aufbau, von oben nach unten

1. **Einstieg** (weiß): links Titel, Untertitel und „Erscheint im Herbst 2027“, rechts das Cover. Auf dem Handy steht das Cover unter dem Text.
2. **Das Buch** (hellgelb): die zwei Absätze zum Buch.
3. **Über mich** (weiß): die drei Absätze.
4. **Kontakt** (hellgelb): „Kontakt folgt bald“.

## Texte

Wortwörtlich so übernehmen.

**Titel:** Geld in guten Händen

**Untertitel:** Wie du Finanzen ordnen und großzügig leben kannst

**Termin:** Erscheint im Herbst 2027

**Das Buch:**

Dieses Buch ist für alle, die ihr Geld bewusst gestalten wollen, vom ersten Lohn bis zur Pension. Es verbindet biblische Grundlagen mit einem System, das du sofort anwenden kannst. Mit sieben Töpfen bekommt jeder Euro und jeder Franken eine Aufgabe, vom Alltag über die Rücklagen bis zum Geben.

Am Ende weißt du, wohin dein Geld fließt, und planst jeden Monat bewusst. Geld in guten Händen heißt: in Gottes Händen und in deinen eigenen.

**Über mich:**

Ich bin Margit Lechner. Mich interessiert, wie man Finanzen einfach und übersichtlich organisiert. Am liebsten mit einem System, das von selbst läuft. In meiner Freizeit lese und lerne ich viel dazu.

Am meisten Freude macht es mir, Menschen dort weiterzuhelfen, wo sie gerade Mühe haben. Bei Geld ist das oft der Fall. Darum arbeite ich ehrenamtlich als Budgetberaterin. Ich helfe Menschen, ihre Finanzen zu ordnen und aus den Schulden herauszufinden. Ausgebildet habe ich mich dafür bei Christians Against Poverty.

Beim Lesen von Finanzratgebern und beim Zuhören bei Investoren ist mir etwas aufgefallen: Die Prinzipien, die wirklich tragen, kannte ich schon. Geduldig sparen. Nicht alles auf eine Karte setzen. Nicht mehr ausgeben, als hereinkommt. Großzügig sein. Das sind alte Prinzipien aus der Bibel, nur in neuer Sprache. Deshalb ist die Bibel die Grundlage meines Buchs.

**Kontakt:** Kontakt folgt bald

Einzige Ergänzung: „Das Buch“ als Überschrift des zweiten Abschnitts.

## Design

| Was | Wert |
|---|---|
| Hintergrund | Weiß `#FFFFFF`, abwechselnd mit Hellgelb `#FFF9D6` |
| Buchblau | `#378ADD`: Symbol im Browser-Tab, später für Flächen, nicht für kleinen Text |
| Dunkleres Blau | `#1F5FA8`: Links, Buttons, Überschriften |
| Gelb | `#F5C542`: nur Akzente wie Linien, nie als Textfarbe |
| Fließtext | Dunkelgrau `#1F2933`, Systemschrift ohne Serifen |
| Überschriften | Source Serif 4 |

**Cover:** Margits Cover-Entwurf (`images/cover.webp`), ersetzt seit 15.12.2026 den gezeichneten Buchblock. Das endgültige Cover kommt mit dem Verlag und wird dann unter demselben Namen ausgetauscht.

## Technik

- Eine Datei `index.html` mit eingebettetem CSS, kein Framework, kein JavaScript, kein Build-Schritt.
- Source Serif 4 liegt als Datei im Repo (`fonts/`) und wird nicht von Google geladen. So gehen keine Besucherdaten an Google. Die Lizenzdatei der Schrift (OFL) liegt daneben.
- Nur relative Pfade, weil GitHub Pages die Seite in einem Unterordner ausliefert.
- Seitentitel und Beschreibung für Suchmaschinen und geteilte Links.
- `noindex`, bis die Seite offiziell startet (siehe unten).

## Deploy

GitHub Pages aus dem Branch `main`, Adresse vorerst `margitlabs.github.io/geld-in-guten-haenden-web/`.

## Vor dem offiziellen Start

Bis diese Punkte erledigt sind, ist die Seite nur eine Vorschau: über den Link erreichbar, aber mit `noindex`.

- Echte Kontakt-E-Mail statt „Kontakt folgt bald“, dann als anklickbarer Link.
- Impressum und Datenschutzerklärung, fachlich geprüft.

## Fertig ist es, wenn

- [ ] alle Texte wortwörtlich mit dieser Spec übereinstimmen
- [ ] die Seite bei 375, 768 und 1280 Pixel Breite ohne seitliches Scrollen und ohne Überlappung lesbar ist
- [ ] nur die Farben aus der Tabelle vorkommen (das Cover-Bild ausgenommen)
- [ ] Text einen Kontrast von mindestens 4,5:1 hat
- [ ] die Seite keine fremden Server aufruft und keine Cookies setzt
- [ ] Wohnort und Arbeitgeber nirgends vorkommen, auch nicht im Quelltext
- [ ] die Seite mit Tastatur und Vorleseprogramm sinnvoll nutzbar ist (Überschriften in richtiger Reihenfolge, Cover mit Textbeschreibung)
