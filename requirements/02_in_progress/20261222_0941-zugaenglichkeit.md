# Requirement: zugaenglichkeit
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 11 h
Actual Time: nicht separat erfasst (gemeinsame Vorarbeit)

## LT-015 · Die App eigenständig bedienen

Lernende können auch mit wenig Lesesicherheit oder einem einfachen Gerät alle Funktionen selbständig nutzen. Barrierefreiheit gilt ab dem MVP als übergreifende Qualitätsanforderung für jede neue und geänderte Funktion.

Inhaltlich freigegeben für das MVP. Bezug: F1, F19–22. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-015.1 · Alle Funktionen sind per Tastatur und mit Screenreader bedienbar. Fokus ist sichtbar und neue Antworten werden für Screenreader angekündigt.
- [ ] LT-015.2 · Bei 320 CSS-Pixeln Breite und separat bei 200 Prozent Textvergrösserung bleiben alle Funktionen nutzbar, einschliesslich Sprachdialog, Abbruch und Bestätigung. Keine Information hängt allein von Farbe ab.
- [ ] LT-015.3 · Die Arbeit kann auf Deutsch ohne Installation fortgesetzt werden. Bei einer Eingabehürde lässt sich abbrechen. Im Pilot werden auch Nichtstarts getrennt ausgewertet.

## Dependencies

Für die Abnahme: LT-002, LT-007. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Neue Funktionen können zusätzliche Hürden schaffen. Vor jeder Freigabe die betroffenen Abläufe prüfen.

## Tasks

### Task 1: Ausarbeitung
Status: IN_PROGRESS
Estimate: 6 h
Actual: nicht separat erfasst
Dependencies: keine für den Entwurf

#### Implementation

- [x] Für die Methodenverwaltung Tastaturbedienung, sichtbaren Fokus sowie helle und dunkle Darstellung umsetzen.
- [ ] Alle Funktionen für kleine Bildschirme, Textvergrösserung und assistive Bedienung gestalten.

#### Results

Die [Verwaltungsansicht](../../katalog/20261226_1550-pruefprotokoll.md#farbprüfung-der-verwaltung) liefert Teilnachweise zu LT-015.1–2. Im Testkatalog wurden Tastaturfokus, Abbrechen und Kontraste geprüft. Die Zustände sind ausgeschrieben. Playwright prüfte fünf Breiten von 320 bis 1440 CSS-Pixeln in beiden Farbmodi. Der [Prüfbericht zum Webzugang](../../pilot/20261226_1809-webzugang.md) ergänzt fünf Breiten in beiden Farbmodi und eine Kontrolle mit doppelter Schriftgrösse für den geschützten Textdialog. Beim [Pilotzugang](../../pilot/20261226_2031-pilotzugang.md) wurden Anmeldung, Ersteinrichtung und Dialog in insgesamt 30 Kombinationen aus Ansicht, Breite und Farbmodus geprüft. [Farben und Bedienung](../../katalog/Gestaltung.md) sind dokumentiert.

### Task 2: Prüfung
Status: PENDING
Estimate: 5 h
Actual: 0 min
Dependencies: Task 1, LT-002, LT-007

#### Implementation

- [ ] Alle Funktionen auf Deutsch mit Tastatur, Screenreader, bei 320 CSS-Pixeln und separat bei 200 Prozent Textvergrösserung prüfen. Farbinformationen und Nutzung ohne Installation mitprüfen.

#### Results

Nachweis offen. Screenreader und 200 Prozent Textvergrösserung auch in der Verwaltung prüfen. Für die Lernoberfläche zusätzlich Sprachdialog, Gastzugang, Fortsetzung, Abbruch und Bestätigung je Gerät und Eingabeart dokumentieren. Nichtstarts im Pilot separat auswerten (LT-015.3).

## Task Summary

PENDING: 1 task
IN_PROGRESS: 1 task
SUCCEED: 0 tasks
FAILED: 0 tasks
PROGRESS: 0%
