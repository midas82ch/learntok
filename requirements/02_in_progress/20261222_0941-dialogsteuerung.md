# Requirement: dialogsteuerung
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 14 h
Actual Time: bisher ca. 64 min (Schätzung)

## LT-011 · Die Richtung selbst bestimmen

Die lernende Person wählt ihren nächsten Schritt. In allen Dialogen setzt das Harness als Steuerungsschicht ausserhalb des Sprachmodells die verbindlichen Regeln durch. Die KI kann diese Regeln weder verändern noch umgehen.

Inhaltlich freigegeben für den Prototyp. Bezug: F6–7, F11–14, F17. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-011.1 · Im Gespräch formuliert die KI frei auf Deutsch und greift konkrete Antworten auf. Bei Unverständnis vereinfacht sie ihre eigene letzte Frage. Bei einem eigenen Plan lässt der Peer den Versuch zu. Bei Unklarheit stellt er jeweils eine kurze Frage. Eine ausdrückliche Bitte um eine Lernmethode genügt als Zustimmung zu genau einem passenden Vorschlag für das aktuelle Anliegen. Sonst holt der Peer vor einem Vorschlag die Zustimmung ein. Eine allgemeine Bitte um Hilfe genügt nicht. Ein Versuch darf nur bestätigt werden, wenn die Person einen konkreten eigenen nächsten Schritt geäussert hat.
- [ ] LT-011.2 · Freier Dialog darf weder vorweggenommene Lernmethoden noch direkte oder indirekte Fachhilfe enthalten. Er wird vor der Anzeige separat geprüft. Das Harness prüft jeden Vorschlag vor der Ausgabe und jede angeforderte Aktion vor der Ausführung. Es erlaubt nur passende, freigegebene Methodenversionen. Die KI darf weder Freigaben noch Speicherung oder Kontaktaufnahme auslösen. Bei unzulässiger oder fehlender Prüfentscheidung blockiert das Harness die Aktion und ersetzt die ungeprüfte oder unzulässige Antwort durch eine vorab geprüfte Frage zum Vorgehen.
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
Actual: bisher ca. 60 min (Schätzung), erste Teilprüfung separat unter LT-003 erfasst
Dependencies: Task 1, LT-003 für die Abnahme

#### Implementation

- [x] LT-011.2 · Im ersten API-Lauf Modellwahl und Prüfentscheidung je Fall getrennt auswerten.
- [x] LT-011.1–3 · Auf Exoscale die echte Responses API an die deutsche Textausgabe anbinden. Nur freigegebene Fassungen lesen, einmalige Zustimmung an das Anliegen binden und den vollständigen Wortlaut unabhängig vom Modell begrenzen. D01–D06 und D08 mit lokalen Regelprüfungen, isolierter Datenbank und höchstens zwölf kostenpflichtigen Aufrufen mit fiktiven Daten prüfen. Zeitansatz innerhalb der Aufgabe 4 h.
- [x] Für die Textkonsole eine ausdrückliche Bitte oder Zustimmung nur einmal nutzen. Fassung, Bereich und Entscheidnummer unmittelbar vor der Ausgabe mit dem aktuellen Lesestand vergleichen. Verspätete Antworten lokal prüfen.
- [x] LT-011.1–3 · Regeldatei und Dialogzustände gemeinsam für Modellauswahl und Prüfung nutzen. In der ersten Version das Lernziel ohne Chatverlauf behalten. D012 sowie Gegenproben zu eigenen Plänen prüfen. Ansatz 2 h.
- [x] LT-011.1–3 · Im Textdialog frei formulieren, den bisherigen Verlauf der laufenden Sitzung als Kontext verwenden und jeden freizugebenden Entwurf separat auf Sprache, Belege, Fachhilfe und Empfehlungen prüfen. Katalog, Zustimmungsrecht und Schutzreaktionen getrennt halten. Risiko sind versteckte Empfehlungen und doppelte Aufrufkosten. Ansatz 2 h.
- [x] LT-011.1–3 · Eine Bitte um einen Vorschlag als Übergang erkennen. Eine ausdrückliche Methodenbitte an höchstens eine unmittelbar folgende Klärung binden. Bei Themenwechsel, Pause, Ablehnung und Widerruf verwerfen. Risiko einer zu weit ausgelegten Zustimmung. Ansatz 1 h.
- [ ] Vor dem Vorlesen und bei Kanalwechsel den gleichen Prüfweg nachweisen.
- [ ] Mit echten Antworten der OpenAI Responses API auf fiktive Anliegen erlaubte Vorschläge, versteckte Lösungen, gesperrte Methoden sowie eigenmächtige Freigabe-, Speicher- und Kontaktversuche prüfen. Den Ausfall der Prüfung gesondert untersuchen. Fehlende oder unzulässige Antworten dürfen keinen erfolgreichen Prüflauf ergeben.
- [ ] Während einer Pause und nach einem geplanten Übungstermin prüfen, dass keine Benachrichtigung eingeplant oder versendet wird. Erst nach bewusster Rückkehr darf der Dialog weitergehen.

#### Results

Teilnachweis zu LT-011.2 aus [P01, P03 und P05](../../deployment/20261226_1534-integrationslauf.md). [P10–P12](../../deployment/20261226_1733-pilotmethoden.md) ergänzen drei positive Auswahlfälle mit fünf fiktiv freigegebenen Fassungen.

**Stand vom 26. Dezember 2026.** Im [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) entsprachen 23 von 23 Schritten dem Soll. Zwölf echte API-Aufrufe, fünf persönliche Testfreigaben, keine simulierten Antworten. Die [Steuerung](../../dialog/steuerung.py) prüft Passung, Zustimmung, gültige Fassung und Wortlaut. Die [lokalen Tests](../../tests/test_dialog.py) decken auch Zielwechsel, verspätete Antworten, Widerruf mit erneuter Freigabe und unerlaubte Aktionskennungen ab. Context7 war nicht verfügbar. Verwendet wurde die [OpenAI-Dokumentation zu strukturierten Ausgaben](https://developers.openai.com/api/docs/guides/structured-outputs).

**LT-011.1–3 · Gemeinsame Regeln im Textpilot.** [D012 mit Gegenproben](../../paedagogik/20261226_1846-dialogregeln.md) belegt die Fortführung des Wortschatzziels bei «nichts» sowie die Unterscheidung zwischen fehlendem Versuch und eigenem Plan. Die [Regeldatei](../../paedagogik/dialogregeln.yaml) und die [Zustände](../../paedagogik/dialogzustaende.yaml) begrenzen Auswahl und Ausgabe. Der bisherige Test mit 23 Schritten bestand auch mit der neuen Steuerung. Für die gemeinsame Änderung mit LT-016 und LT-017 sind hier rund 18 Minuten zusätzlich erfasst. Grundlage bei fehlendem Context7 war auch die [PyYAML-Dokumentation](https://pyyaml.org/wiki/PyYAMLDocumentation).

**LT-011.1–3 · [Freies Gespräch auf Exoscale](../../paedagogik/20261226_1905-freier-dialog.md).** Die Projektleitung hat freie Formulierungen und den gesamten bisherigen Dialog derselben Sitzung als Kontext gewünscht. Die [Steuerung](../../dialog/steuerung.py) lässt Entwürfe erst nach [lokaler Kontrolle](../../dialog/freitext.py) und [gesonderter Prüfung](../../dialog/modell.py) zu. Die persönlichen Freigaben und die einmalige Zustimmung bleiben für Methoden erforderlich. D012, D013 und die bisherigen 23 Schritte wurden geprüft. Zusätzlicher Aufwand mit LT-016 und LT-017 rund 14 Minuten. Context7 war weiterhin nicht verfügbar. Verwendet wurde der bestehende Integrationsweg für [strukturierte Ausgaben](https://developers.openai.com/api/docs/guides/structured-outputs).

Offen sind der vollständige [Prüfplan D01–D11](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme), die unabhängigen Wiederholungen, die gesprochene Ausgabe, der Widerruf während des Netzaufrufs mit isoliertem Testbestand und die Fortsetzung nach Verbindungsverlust. Der Konsolendienst plant keine Erinnerungen ein.

**LT-011.1–3 · [Methodenwechsel D014](../../paedagogik/20261226_1925-methodenwechsel.md).** Das bisherige Lernziel steuert die Auswahl auch nach einem verworfenen Antwortentwurf. Eine Vorschlagsbitte leitet die Klärung ein. Eine ausdrückliche Methodenfrage berechtigt zu einem passenden Vorschlag nach unmittelbarer Bestätigung der Voraussetzung. [Lokale Gegenproben](../../tests/test_methodenwechsel.py) prüfen Abbruch, Themenwechsel, Ablehnung und geänderte Freigaben. Nach der letzten Korrektur ist die vollständige Wiederholung mit echter API offen. Zeitaufwand mit LT-003 und LT-016 rund 13 Minuten. Context7 war nicht verfügbar. Die Umsetzung verwendet die vorhandene Schnittstelle und die fünf lokalen Methodenprofile.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
