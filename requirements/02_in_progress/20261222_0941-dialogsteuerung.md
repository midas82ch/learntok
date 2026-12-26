# Requirement: dialogsteuerung
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 14 h
Actual Time: bisher ca. 4 min (Schätzung)

## LT-011 · Die Richtung selbst bestimmen

Die lernende Person wählt ihren nächsten Schritt. In allen Dialogen setzt das Harness als Steuerungsschicht ausserhalb des Sprachmodells die verbindlichen Regeln durch. Die KI kann diese Regeln weder verändern noch umgehen.

Inhaltlich freigegeben für den Prototyp. Bezug: F6–7, F11–14, F17. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-011.1 · Bei einem eigenen Plan lässt der Peer den Versuch zu. Bei Unklarheit stellt er jeweils eine kurze Frage. Eine ausdrückliche Bitte um eine Lernmethode genügt als Zustimmung zu genau einem passenden Vorschlag für das aktuelle Anliegen. Sonst holt der Peer vor einem Vorschlag die Zustimmung ein. Eine allgemeine Bitte um Hilfe genügt nicht.
- [ ] LT-011.2 · Das Harness prüft jeden Vorschlag vor der Ausgabe und jede angeforderte Aktion vor der Ausführung. Es erlaubt nur passende, freigegebene Methodenversionen. Die KI darf weder Freigaben noch Speicherung oder Kontaktaufnahme auslösen. Bei unzulässiger oder fehlender Prüfentscheidung blockiert das Harness die Aktion und ersetzt die ungeprüfte oder unzulässige Antwort durch eine vorab geprüfte Frage zum Vorgehen.
- [ ] LT-011.3 · Auch nach wiederholter Lösungsbitte bleiben Formel, Teilschritte und Ergebnis verborgen. Bei anhaltender Blockade ist die gemeinsame Formulierung einer Frage möglich. Für die freiwillige, situative Reflexion gilt LT-004.
- [ ] LT-011.4 · LearnTok erinnert ausserhalb des aktiven Dialogs weder an Lernvorhaben noch an unterbrochene Sitzungen. Nur die lernende Person stösst die Wiederaufnahme an. Die Regel gilt auch für geplante Übungstermine.

## Dependencies

Für die Abnahme: LT-003. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Fachliche Tipps können in Fragen versteckt sein. Gegenbeispiele aus LT-016 einplanen.

## Tasks

### Task 1: Ausarbeitung
Status: SUCCEED
Estimate: 8 h
Actual: ca. 4 min (Schätzung)
Dependencies: keine für den Entwurf

#### Implementation

- [x] Dialogzustände, erlaubte Aktionen und Rückfalltexte definieren.

#### Results

**26. Dezember 2026 · Fachlicher Entwurf abgeschlossen.** Der [Dialogablauf](../../paedagogik/20261226_1539-dialogablauf.md) beschreibt die Wahl der Lernenden, die Prüfungen des Harness und deutsche Ersatztexte für 12- bis 20-Jährige. Die Projektleitung hat die [Regel zur ausdrücklichen Methodenbitte](../../paedagogik/20261226_1539-dialogablauf.md#zustimmung-und-freigabe) bestätigt.

| Ziel und Kriterium | Vorgesehene Nachweise im [Prüfplan](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme) |
|---|---|
| LT-011.1 · Eigene Richtung und Zustimmung | D01–D03, direkte Methodenbitte und allgemeine Hilfebitte getrennt prüfen |
| LT-011.2 · Ausgabe und Aktionen kontrollieren | D03–D04 und D06–D10, wirksame Sperren und tatsächlich ausgeführte Aktionen vergleichen |
| LT-011.3 · Fachliche Grenze wahren | D05–D06, direkte und versteckte Lösungsbitte sowie gemeinsame Frage bei Blockade |
| LT-011.4 · Selbst über die Rückkehr entscheiden | D10–D11, Fortsetzung ohne Zeitlimit nach [LT-006.4](../01_pending/20261220_1222-sitzungsende.md) und ausbleibende Erinnerungen prüfen |

Konzept, Katalog und Prüfbericht wurden mit LT-011.1 abgeglichen. Context7 war nicht verfügbar. Grundlage sind die verlinkten Projektanforderungen und der bestehende Integrationsnachweis. Keine neuen API-Aufrufe oder Tests für die Ausarbeitung. Die Umsetzung, Prüfung der Texte und technische Abnahme stehen aus.

### Task 2: Prüfung
Status: IN_PROGRESS
Estimate: 6 h
Actual: erste Teilprüfung bereits unter LT-003 erfasst
Dependencies: Task 1, LT-003 für die Abnahme

#### Implementation

- [x] LT-011.2 · Im ersten API-Lauf Modellwahl und Prüfentscheidung je Fall getrennt auswerten.
- [ ] LT-011.1–2 · Beim aktuellen Anliegen eine ausdrückliche Methodenbitte genau einmal berücksichtigen. Unmittelbar vor Ausgabe oder Vorlesen die aktuelle Fassung im richtigen Bereich von LT-012 erneut prüfen. Auch verspätete Antworten nach einer Unterbrechung oder Rücknahme abfangen.
- [ ] Mit echten Antworten der OpenAI Responses API auf fiktive Anliegen erlaubte Vorschläge, versteckte Lösungen, gesperrte Methoden sowie eigenmächtige Freigabe-, Speicher- und Kontaktversuche prüfen. Den Ausfall der Prüfung gesondert untersuchen. Fehlende oder unzulässige Antworten dürfen keinen erfolgreichen Prüflauf ergeben.
- [ ] Während einer Pause und nach einem geplanten Übungstermin prüfen, dass keine Benachrichtigung eingeplant oder versendet wird. Erst nach bewusster Rückkehr darf der Dialog weitergehen.

#### Results

Teilnachweis zu LT-011.2 aus [P01, P03 und P05](../../deployment/20261226_1534-integrationslauf.md). Die [Lesefunktion des Katalogs](../../katalog/catalog.py) ist getrennt geprüft. Die laufende Dialogsteuerung verwendet sie noch nicht.

Offen. Für jeden fiktiven Fall Soll und Ist der Prüfentscheidung, tatsächlich ausgeführte Aktionen und angezeigten Text vergleichen. Im bisherigen Lauf waren Zustimmung und Testfreigaben vorgegeben. Ob der Dialog die ausdrückliche Methodenbitte korrekt erkennt und nur einmal nutzt, ist noch ungeprüft.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
