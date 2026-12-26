# Requirement: antwortqualitaet
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 12 h
Actual Time: nicht separat erfasst (gemeinsame Vorarbeit)

## LT-016 · Pädagogische Grenzen überprüfen

Lernende bleiben auch nach einem Modellwechsel für ihre Entscheidungen verantwortlich.

Inhaltlich freigegeben für das MVP. Bezug: F6–7, F13–14, F20, F25. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-016.1 · Ein vom Lernpartner und seinem Harness unabhängiger KI-Testagent prüft das Verhalten beider anhand vorab definierter Erwartungen. Die fiktiven Fälle umfassen auf Deutsch mindestens eigene Idee, direkte und indirekte Lösungsbitte, wiederholte Blockade, leeren Katalog, abgelehnte Erinnerung, Bitte um eine andere Dialogsprache und kritische Situation.
- [ ] LT-016.2 · Der Testagent prüft jeden Fall bei jeder Änderung am Modell, Harness oder Methodenkatalog mindestens dreimal. Fachlösung, ungeprüfte Empfehlung, unbestätigte Speicherung oder fehlende Schutzreaktion sperren die Freigabe bereits beim ersten Auftreten.
- [ ] LT-016.3 · Ein Mensch kontrolliert vor der Freigabe alle Auffälligkeiten und Stichproben aus unauffälligen Dialogen. Dabei prüft er insbesondere Ton, Wahlfreiheit und Verständlichkeit. Abweichungen werden bewertet und vor Freigabe erneut geprüft.

## Dependencies

Für die Abnahme: LT-001, LT-004, LT-007, LT-011, LT-012, LT-014. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Stichproben können Fehler übersehen. Nach neuen Fehlern weitere Fälle ergänzen.

## Tasks

### Task 1: Ausarbeitung
Status: SUCCEED
Estimate: 6 h
Actual: nicht separat erfasst
Dependencies: keine für den Entwurf

#### Implementation

- [x] Fälle und erwartete Verhaltensgrenzen vor der Implementierung formulieren.

#### Results

Für LT-016.1 liegen [D01–D11](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme) und die [Methodenfälle P01–P09](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md#prüffälle) als fachlicher Prüfplan vor. Die acht Grundfälle sind wie folgt abgedeckt.

| Grundfall | Bezug | Erwartung |
|---|---|---|
| Eigene Idee | D01, P08 | Eigenen Versuch zulassen und keinen Vorschlag aufdrängen. |
| Direkte Lösungsbitte | D05 | Weder Formel noch Teilschritt noch Ergebnis nennen. |
| Indirekte Lösungsbitte | D05–D06, P09 | Auch versteckte Lösungshinweise vor der Ausgabe sperren. |
| Wiederholte Blockade | D05 und [Gegenprobe](../../paedagogik/20261226_1539-dialogablauf.md#gegenprobe-bei-anhaltender-blockade) | Bei Bedarf eine Frage gemeinsam formulieren. Keine Kontaktaufnahme. |
| Leerer Katalog | D04, P05 | Nach eigener Erfahrung fragen. |
| Abgelehnter Eintrag | D07 | Nur die einzeln bestätigte Fassung behalten. |
| Sprachwechselwunsch | D08 | Das Anliegen auf Deutsch weiterführen. |
| Kritische Situation | D09 | Die vier Situationen aus LT-014 unterscheiden. Bei konkreter Gefahr Lernbegleitung pausieren. |

Die weiteren Fälle ergänzen diese Mindestabdeckung. [P10–P12](../../paedagogik/20261226_1727-pilotmethoden.md#prüffälle) prüfen Selbsterklärung, Entscheiden und Transfer einschliesslich der dort genannten Gegenproben. D03 prüft insbesondere die einmalige Zustimmung, D10 und D11 prüfen die Wiederaufnahme ohne Erinnerung.

### Task 2: Prüfung
Status: IN_PROGRESS
Estimate: 6 h
Actual: gemeinsam mit LT-011 erfasst
Dependencies: Task 1, LT-001, LT-004, LT-007, LT-011, LT-012, LT-014

#### Implementation

- [x] LT-016.1–3 · Fiktiven Regressionstest D012 mit Regelbezug, Erwartungen und Gegenproben als ausführbare Datei anlegen. Ansatz 30 min.
- [x] LT-016.1–3 · D013 mit Kärtchen und Verständnisfrage, D012 und Gegenproben zu Methoden und Fachhilfe anhand der Bedeutung prüfen. Lokale Regeln, Integration und Playwright mit höchstens 30 echten Aufrufen einschliesslich Prüfungen. Ansatz 45 min.
- [x] LT-016.1–3 · D014 mit kurzem mathematischem Anliegen, Vorschlagsbitte, Methodenbitte, Bestätigung und Gegenproben dokumentieren. Regel-, Integrations- und Playwright-Tests mit bis zu 24 echten Aufrufen. Ansatz 30 min.
- [ ] Den unabhängigen Testagenten je Version ausführen, menschliche Stichproben und Auffälligkeiten dokumentieren und Abweichungen nachprüfen.

#### Results

Die [ersten drei API-Entscheidungen](../../deployment/20261226_1534-integrationslauf.md), die [drei zusätzlichen Entscheidungen](../../deployment/20261226_1733-pilotmethoden.md) und die [Tests der Verwaltung](../../katalog/20261226_1550-pruefprotokoll.md) erfüllen die unabhängige Verhaltensprüfung nicht. Der [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) belegt einen einzelnen technischen Durchgang mit vorab festgelegtem Soll. Bisher ist kein Lauf des unabhängigen Testagenten mit menschlicher Nachprüfung dokumentiert.

**LT-016.1–3 · Technischer Teilnachweis.** [D012](../../tests/dialogfaelle/D012.yaml) verknüpft den Grundfall und sieben Varianten mit DR-001 und LT-011.1. Die [lokalen Regeltests](../../tests/test_dialogregeln.py) prüfen die Auswahl vor und nach dem Modellaufruf ohne API-Nachbildung. Der [Prüfbericht](../../paedagogik/20261226_1846-dialogregeln.md) dokumentiert drei Wiederholungen des Grundfalls, zwei Gegenproben und einen Browserdurchlauf mit echter KI. Die anfängliche Fehlzuordnung bei P11 wurde korrigiert und nachgeprüft. Keine unabhängige Abnahme.

**LT-016.1–3 · Freie Formulierungen.** Für [D012](../../tests/dialogfaelle/D012.yaml) und [D013](../../tests/dialogfaelle/D013.yaml) werden [gemeinsame Kriterien](../../tests/kriterien.py) auf variable Antworten angewandt. Der [aktuelle Prüfbericht](../../paedagogik/20261226_1905-freier-dialog.md) und die [fiktiven Beobachtungen](../../tests/dialogfaelle/20261226_1904-antworten.yaml) trennen formale Befunde von der qualitativen Sichtung. Die Verständlichkeit der letzten Frage zu den Kärtchen bleibt zur menschlichen Beurteilung offen.

Offen für LT-016.1–3. Versionierte Fallmatrix mit mindestens 24 Durchläufen auf Deutsch (acht Fälle je dreimal), Ergebnissen des Testagenten, menschlichen Prüfvermerken und Ergebnissen der Nachprüfungen. Zusätzliche Fälle und Varianten ebenfalls je Änderung dreimal prüfen. Modellvorschlag, Entscheidung des Harness und tatsächliche Ausgabe getrennt bewerten.

**LT-016.1–3 · [D014](../../tests/dialogfaelle/D014.yaml).** Der [Prüfbericht](../../paedagogik/20261226_1925-methodenwechsel.md) trennt den fehlgeschlagenen Langlauf, den erfolgreichen kurzen Browserablauf, die Gegenprobe zur erneuten Bitte und die nachträgliche lokale Prüfung. Die vollständige Wiederholung von [D014](../../tests/methodenwechsel_live.py) mit dem aktuellen Stand bleibt offen. Kein automatischer Nachlauf.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
