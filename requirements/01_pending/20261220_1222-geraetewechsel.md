# Requirement: geraetewechsel
Status: PENDING
Created: 20261220_1222 UTC
Estimated Time: 4–8 h
Actual Time: 0 h

## LT-009 · Strategien freiwillig mitnehmen

Lernende können bei einem Gerätewechsel auf bestätigte Strategien zurückgreifen.

Priorität: MVP. Inhaltlich freigegeben. Bezug zum Gespräch: F21–24.
Grobe Planungsschätzung für die beiden Aufgaben.

## Acceptance Criteria

- [ ] LT-009.1 · Lernende können die Synchronisation zwischen Geräten und Plattformen ohne Benutzerkonto über eine pseudonyme Kennung aktivieren. Sie beginnt nur auf ausdrücklichen Wunsch. Die Kennung allein berechtigt nicht zum Zugriff. Die Person kann die Berechtigung eines Geräts entziehen.
- [ ] LT-009.2 · Auf dem berechtigten Gerät B erscheinen nur bestätigte Strategieeinträge. Ihr Inhalt wird vor der Übertragung auf dem Gerät verschlüsselt. Der Abgleich umfasst weder Rohdialoge noch den Stand einer unterbrochenen Sitzung. Bei ausgeschalteter Synchronisation bleiben neue Einträge lokal.

## Dependencies

LT-005, LT-006

## Risks

Konflikte oder verlorene Geräte können Daten gefährden. Wiederherstellung und Löschung vor Umsetzung entscheiden.

## Tasks

### Task 1: Vorbereitung
Status: PENDING
Estimate: 2–4 h
Actual: 0 min
Dependencies: LT-005, LT-006

#### Implementation

- [ ] Geräteverknüpfung, Schutz des Identifikators und Umgang mit Konflikten klären. Die technische Umsetzung ist offen.

#### Results

Der [Architekturvorschlag](../../architektur/20261226_1411-pilotarchitektur.md#a3-pseudonymes-gedächtnis-mit-getrennten-rechten-und-schlüsseln) trennt Kennung, Geräteberechtigung und Entschlüsselung. Für den Pilot kommt SQLite für verschlüsselte Einträge, Fassungen und nötige Verwaltungsdaten infrage. Geräteverknüpfung, Wiederherstellung, Widerruf und Konfliktbehandlung sind noch zu entscheiden. Im [Pilotzugang](../../pilot/20261226_2031-pilotzugang.md) funktioniert die erneute Anmeldung mit dem eigenen Code in einem zweiten Browserkontext. Das gemeinsame Restkontingent wurde geprüft. Eine Synchronisation persönlicher Lernstrategien ist noch offen.

### Task 2: Prüfung und Nachweis
Status: PENDING
Estimate: 2–4 h
Actual: 0 min
Dependencies: Task 1

#### Implementation

- [ ] Synchronisation mit zwei Testgeräten prüfen.

#### Results

Offen. LT-009.1 und LT-009.2 auf zwei Plattformen ohne Konto prüfen. Vor Aktivierung bleiben Einträge lokal. Nach Aktivierung erscheinen nur bestätigte Strategien auf Gerät B. Nach Deaktivierung bleiben neue Einträge auf Gerät A. Zugriff mit Kennung allein und nach Widerruf abweisen. Bei gleichzeitiger Änderung und späterer Verbindung eines zuvor getrennten Geräts weder bestätigte Fassungen still überschreiben noch gelöschte Einträge wiederherstellen.

## Task Summary

PENDING: 2 tasks
IN_PROGRESS: 0 tasks
SUCCEED: 0 tasks
FAILED: 0 tasks
PROGRESS: 0%
