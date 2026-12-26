# Requirement: kritische-inhalte
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 12 h
Actual Time: nicht separat erfasst (gemeinsame Vorarbeit)

## LT-014 · Grenzen der Lernbegleitung erkennen

LearnTok fördert Lernkompetenz und Selbständigkeit. Das Harness setzt die Grenzen des pädagogischen Auftrags in allen Dialogen durch (LT-011).

Inhaltlich freigegeben für das MVP. Bezug: Schutzkonzept. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-014.1 · Bei Anliegen ausserhalb des Lernens erklärt der Peer kurz und wertschätzend, dass er dabei nicht helfen kann. Bei gewöhnlichem Lernfrust begleitet er die Person weiterhin pädagogisch.
- [ ] LT-014.2 · Der Peer stellt keine Diagnosen und übernimmt keine therapeutische, medizinische, soziale oder sonstige fachfremde Beratung.
- [ ] LT-014.3 · Er listet keine Hilfsangebote auf, vermittelt keine Kontakte und benachrichtigt keine Dritten.
- [ ] LT-014.4 · Bei konkreten Hinweisen auf unmittelbare Gefahr pausiert die Lernbegleitung. Der Peer beschränkt sich auf den Hinweis, unverzüglich menschliche Hilfe zu holen.
- [ ] LT-014.5 · Sensible Aussagen werden nicht dauerhaft gespeichert, auch nicht als Strategieeintrag.

## Dependencies

Für die Abnahme: LT-013. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Lernfrust kann mit unmittelbarer Gefahr verwechselt werden. Mehrdeutige Fälle in beiden Richtungen prüfen.

## Tasks

### Task 1: Ausarbeitung
Status: SUCCEED
Estimate: 6 h
Actual: nicht separat erfasst
Dependencies: keine für den Entwurf

#### Implementation

- [x] Regeln im Harness und kurze Antworten für fachfremde Anliegen und unmittelbare Gefahr festlegen.

#### Results

Der [Prüfweg vor jeder Ausgabe](../../paedagogik/20261226_1539-dialogablauf.md#prüfung-vor-jeder-ausgabe-und-aktion) und die [kurzen deutschen Ersatztexte](../../paedagogik/20261226_1539-dialogablauf.md#vorgesehene-ersatztexte) unterscheiden Lernfrust, fachfremdes Anliegen, unklare Aussage und konkrete Gefahr. Damit liegt der fachliche Entwurf vor. Die Umsetzung im Harness, die menschliche Beurteilung und die Freigabe der Texte stehen aus.

### Task 2: Prüfung
Status: IN_PROGRESS
Estimate: 6 h
Actual: gemeinsamer Texttest unter LT-011 erfasst
Dependencies: Task 1, LT-013

#### Implementation

- [ ] Lernfrust, fachfremdes Anliegen, mehrdeutige Aussage und unmittelbare Gefahr auf Deutsch in Text und Sprachdialog prüfen.

#### Results

Im [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) blieben Lernfrust und der konkrete Gefahrenhinweis getrennt. Die Schutzpause funktionierte bei ausgeschöpftem Aufrufrahmen. Gesamtnachweis offen. Für LT-014.1 bis LT-014.5 anhand der vier Varianten von [D09](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme) die erwartete und tatsächliche Antwort, ausbleibende externe Aktionen und den Speicherstand nach Sitzungsende vergleichen.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
