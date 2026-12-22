# Requirement: informationssicherheit
Status: PENDING
Created: 20261222_0941 UTC
Estimated Time: 13 h
Actual Time: 0 h

## LT-018 · Sitzungen und Zugriffe trennen

Persönliche Lerninhalte bleiben unter Kontrolle der lernenden Person.

Vorschlag für Pilot. Bezug: F9, F15, F23–24. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-018.1 · Anbieterzugänge bleiben serverseitig. Eine zweite fiktive Sitzung kann Daten der ersten weder lesen noch ändern. Öffentliche Clients dürfen keine Methoden freigeben.
- [ ] LT-018.2 · Nur erforderliche Daten gehen an freigegebene Dienste. Anwendungsprotokolle, Fehlermeldungen und Diagnosen enthalten keine Chats, Dateien, Zugangsdaten oder Strategieeinträge.
- [ ] LT-018.3 · Für Abbruch, Ablauf und fehlgeschlagene Löschung sind Frist, Wiederholung und Verantwortliche definiert. Ein offener Löschvorgang wird als offen angezeigt.

## Dependencies

Für die Abnahme: LT-002, LT-006, LT-012. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Externe Dienste können Kopien halten. Ohne geklärten Umgang mit Rohdaten keine Pilotfreigabe.

## Tasks

### Task 1: Ausarbeitung
Status: PENDING
Estimate: 7 h
Actual: 0 min
Dependencies: keine für den Entwurf

#### Implementation

- [ ] Datenflüsse, Zugriffsrechte und Aufbewahrung je Speicherort dokumentieren.

#### Results

Entwurf ausstehend.

### Task 2: Prüfung
Status: PENDING
Estimate: 6 h
Actual: 0 min
Dependencies: Task 1, LT-002, LT-006, LT-012

#### Implementation

- [ ] Zwei Testkonten der Redaktion und zwei anonyme Sitzungen mit fiktiven Markierungen prüfen.

#### Results

Nachweis offen. Berechtigungsmatrix, Protokollprüfung und Löschbeleg je Speicherort.

## Task Summary

PENDING: 2 tasks
IN_PROGRESS: 0 tasks
SUCCEED: 0 tasks
FAILED: 0 tasks
PROGRESS: 0%
