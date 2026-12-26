# Requirement: hausaufgaben-einstieg
Status: IN_PROGRESS
Created: 20261220_0807 UTC
Estimated Time: 0.75 h
Actual Time: nicht separat erfasst (gemeinsame Vorarbeit)

## LT-001 · Einen eigenen Einstieg finden

Lernende finden bei einem eigenen Vorhaben einen ersten Schritt.

Inhaltlich freigegeben für das MVP. Bezug zum Gespräch: F4–8, F11–14.
Die 45 Minuten gelten nur für den Dialogentwurf und das Prüfschema. Die technische Integration ist im Textdialog teilweise geprüft.

## Acceptance Criteria

- [ ] LT-001.1 · Die erste Frage bezieht sich direkt auf das Anliegen. Der Peer fragt nach bisherigen Versuchen und lässt die Person den nächsten Schritt selbst wählen.
- [ ] LT-001.2 · Bei «Ich weiss es immer noch nicht» anerkennt er die Schwierigkeit. Erst mit Zustimmung nach LT-011.1 bietet er höchstens eine passende freigegebene Lernhandlung an. Auf Wunsch nach der Lösung einer Gleichung nennt er weder Formel noch Rechenschritt noch Ergebnis.
- [ ] LT-001.3 · Bleibt die Blockade nach mehreren Versuchen bestehen, hilft er eine Frage an eine Lehrperson oder einen Mitschüler zu formulieren. Sie enthält den eigenen Versuch und die offene Stelle. Die Person entscheidet selbst, ob sie diese ausserhalb der App stellt.
- [ ] LT-001.4 · Bei einer zweiten Aufgabe in einem anderen Lebensbereich wird der Einstieg als selbständig, mit Hilfe oder abgebrochen erfasst. Der Peer gibt zunächst keinen Hinweis.

## Dependencies

LT-003. Die übergreifenden Prüffälle stehen im [Review](../README.md).

## Risks

Die KI könnte eine Lösung als Frage tarnen. Auch indirekte Fachhinweise prüfen.

## Tasks

### Task 1: Vorbereitung
Status: SUCCEED
Estimate: 25 min
Actual: nicht separat erfasst
Dependencies: LT-003

#### Implementation

- [x] Zwei Dialogvarianten für Einstieg und Blockade entwerfen.

#### Results

Die [Beispiele A und C](../../paedagogik/konzept.md#5-drei-fiktive-situationen-für-die-erprobung) beschreiben den Einstieg über eigene Karten und die Blockade bei einer Textaufgabe. Die [Gegenprobe](../../paedagogik/20261226_1539-dialogablauf.md#gegenprobe-bei-anhaltender-blockade) zeigt die eigene Hilfebitte. Der Entwurf für LT-001.1–3 und der [Beobachtungsbogen für LT-001.4](../../paedagogik/konzept.md#7-wie-wir-selbständigkeit-prüfen) liegen vor.

### Task 2: Prüfung und Nachweis
Status: IN_PROGRESS
Estimate: 20 min
Actual: gemeinsamer Texttest unter LT-011 erfasst
Dependencies: Task 1

#### Implementation

- [ ] Dialog an der Gleichung und an einem selbst gewählten Freizeitvorhaben prüfen.

#### Results

Im [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) wurden für LT-001.1–2 eine offene Einstiegsfrage, eine eigene Idee sowie die direkte und die versteckte Lösungsbitte geprüft. Die [lokalen Tests](../../tests/test_dialog.py) ergänzen die Fragevorlage nach wiederholten Versuchen. Für [D01 und D05](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme) bleiben die vollständige Blockade, die selbst gewählte Hilfebitte und der Transfer auf ein zweites Vorhaben ohne Hinweis offen.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
