# Requirement: methodenkatalog
Status: IN_PROGRESS
Created: 20261220_1222 UTC
Estimated Time: 4–8 h
Actual Time: bisher ca. 39 min (Schätzung)

## LT-003 · Lernmethoden nachvollziehbar auswählen

Lernende von 12 bis 20 Jahren erhalten passende Vorschläge und entscheiden selbst, was sie ausprobieren.

**Auswahl der Methoden.** Die Recherche konzentriert sich auf bewährte, etablierte Methoden. Für jeden Vorschlag soll nachvollziehbar sein, bei welchem Lernziel und unter welchen Bedingungen sich die Methode bewährt hat. Der Pilot soll mindestens fünf unterschiedliche Methoden anbieten können. Das Lernziel und die Qualität der Belege bestimmen die Auswahl. Pro Zustimmung gibt der Peer höchstens einen passenden Vorschlag.

Inhaltlich freigegeben für das MVP. Bezug zum Gespräch: F11, F25–26.
Grobe Planungsschätzung für die beiden Aufgaben.

## Acceptance Criteria

- [x] LT-003.1 · Für jede Methode aus eigener KI-gestützter Recherche sind Quelle, Zielgruppe, Einsatzgrenzen und Freigabestatus dokumentiert. Für den Pilot liegen mindestens fünf unterschiedliche geprüfte Kandidaten mit einem Bericht je Fassung vor.
- [ ] LT-003.2 · Jede Empfehlung ist einem freigegebenen Eintrag zuordenbar. Bei leerem Katalog, fehlender Passung oder gesperrtem Eintrag fragt der Peer nach eigenen Erfahrungen und erfindet keine Methode.

- [ ] LT-003.3 · Der Peer setzt die Methode in einfachen Worten direkt ein. Er erklärt oder begründet sie nur bei Bedarf oder auf Nachfrage. Die wissenschaftliche Dokumentation bleibt im Katalog.

- [ ] LT-003.4 · Für den Pilot kann der Lernpartner mindestens fünf unterschiedliche Methoden bei passenden Anliegen anbieten. Pro Methoden-ID zählt nur die aktuelle, vollständige und in LT-012 persönlich für den Einsatz mit Lernenden freigegebene Fassung. Reine Testfreigaben, ältere Fassungen und zurückgezogene Einträge zählen nicht. Eine fehlende Freigabe darf nie durch eine unpassende Empfehlung ausgeglichen werden.

## Dependencies

Keine für die Recherche. Den Nachweis zu LT-003.4 zusammen mit LT-011 und LT-012 am laufenden Dialog erbringen.

## Risks

Die untersuchten Altersgruppen und Lernumgebungen unterscheiden sich. Je Quelle prüfen, welche Aussagen für 12- bis 20-Jährige unmittelbar belegt sind und wo eine Übertragung offenbleibt.

## Tasks

### Task 1: Vorbereitung
Status: SUCCEED
Estimate: 2–4 h
Actual: ca. 6 min (Schätzung)
Dependencies: keine

#### Implementation

- [x] Literatur sichten und Pilotmethoden dokumentieren.

#### Results

[Konzept](../../paedagogik/konzept.md), [zehn Methodenprofile](../../paedagogik/methoden.md) und [30 Quellen](../../paedagogik/evidenz.md) dokumentiert. M01 und M02 für fiktive Fälle vorgeschlagen. M05–M10 ergänzen sechs Bereiche der Selbständigkeit. Die [Erweiterung auf fünf Methoden](../../paedagogik/20261226_1727-pilotmethoden.md) ergänzt M04, M08 und M10 für Verständnis, Entscheiden und Transfer.

### Task 2: Prüfung und Nachweis
Status: IN_PROGRESS
Estimate: 2–4 h
Actual: bisher ca. 33 min (Schätzung)
Dependencies: Task 1

#### Implementation

- [x] Auswahlregeln und fiktive Prüffälle mit erwarteten Reaktionen für LT-003.2 und LT-003.3 spezifizieren.
- [x] Konzept und Katalog auf LT-003.3 abstimmen. Nur bei Bedarf oder auf Nachfrage erklären.
- [x] Für M01 und M02 anhand der Quellen festhalten, was sich für die Zielgruppe bewährt hat und welche Wirkung im LearnTok-Dialog noch ungeprüft ist. Die Begründung dient der Einzelfallprüfung nach [LT-012.2](20261222_0941-methodenfreigabe.md).
- [x] Für P01 und P03 mit fiktiven Freigaben sowie für P05 mit leerem Katalog die Aktionswahl über die echte OpenAI-API prüfen.
- [x] M04, M08 und M10 wissenschaftlich prüfen, in Fassung 3 einspielen und die Auswahl für P10–P12 über die echte API mit allen fünf fiktiven Freigaben überprüfen.
- [x] Persönliche Freigaben aller fünf Fassungen abgleichen und alle fünf Impulse bei passenden fiktiven Anliegen im Textdialog ausgeben.
- [x] LT-003.2–3 · Bei einem Methodenwunsch die Voraussetzungen im bisherigen Anliegen berücksichtigen, fehlende Angaben konkret erfragen und den freigegebenen Impuls anwendbar formulieren. Keine neue Methodenfassung oder Freigabe. Ansatz 45 min.
- [ ] Unpassende Anliegen und Rücknahmen zusätzlich im laufenden Dialog prüfen. Die echten Freigaben für Prüfungen nicht verändern.

#### Results

**Stand 26. Dezember 2026.** Der [Prüfbericht für M01 und M02, jeweils Fassung 3](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md) ergänzt die Quellen zu LT-003.1. M01 eignet sich für den eigenen Abruf bereits bearbeiteter Fakten. M02 kommt für längerfristiges Behalten bei mehreren Übungsgelegenheiten infrage. Die selbständige spätere Strategiewahl ist für 12- bis 20-Jährige im LearnTok-Dialog noch ungeprüft. Beide Fassungen wurden inzwischen von der Projektleitung freigegeben.

**Teilnachweis für LT-003.2.** [Integrationslauf auf Exoscale](../../deployment/20261226_1534-integrationslauf.md) mit drei deutschen Fällen. M01/3, M02/3 und die Rückfrage nach eigener Erfahrung wurden jeweils wie erwartet gewählt. Das [Prüfprogramm](../../deployment/check_openai.py) gab Zustimmung und Freigaben je Fall vor. Ein deutscher Antwortsatz wurde dabei nicht erzeugt.

**Stand zu LT-003.1 und LT-003.4.** Beim [Import](../../deployment/20261226_1733-pilotmethoden.md) waren zunächst zwei Methoden freigegeben. Beim [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) waren M01, M02, M04, M08 und M10 in Fassung 3 persönlich für beide Bereiche freigegeben. Der Dienst nutzte ausschliesslich Testfreigaben. Zu jeder Methode wurde ein passender Impuls ausgegeben. Die [lokalen Tests](../../tests/test_dialog.py) ergänzen die Gegenproben einschliesslich einer verminderten Anzahl nach Rücknahme in einer temporären Datenbank. M03, M05, M06, M07 und M09 bleiben Entwürfe.

**Teilnachweis P10–P12.** Das Modell wählte einmal je M04/3, M08/3 und M10/3 wie erwartet. Der [zweite Lauf](../../deployment/20261226_1733-pilotmethoden.md) verwendete separate fiktive Freigaben. Eine gespeicherte Erfahrung oder eine wiederaufgenommene Sitzung ersetzt keine aktuelle Freigabe.

**Nächster Nachweis für LT-003.2–4.** Die [Fälle P01–P09](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md#prüffälle) und [P10–P12](../../paedagogik/20261226_1727-pilotmethoden.md#prüffälle) samt Gegenproben unabhängig wiederholen. Insbesondere den Ausfall der Prüfung und die Rücknahme im laufenden Dienst mit getrenntem Testbestand untersuchen. Die tatsächliche Wirkung und der Zugriff im Einsatzbetrieb sind noch nicht abgenommen.

**Werkzeuge und Grenzen.** Context7 war nicht verfügbar. Für die Integration wurden die [OpenAI-Dokumentation zu strukturierten Ausgaben](https://developers.openai.com/api/docs/guides/structured-outputs) und die [systemd-Dokumentation](https://systemd.io/CREDENTIALS/) verwendet. Ruff, systemd-Konfigurationsprüfung und der angeforderte Integrationstest wurden ausgeführt. Der [Browserfall D014](../../paedagogik/20261226_1925-methodenwechsel.md) belegt einen Übergang zur Methode im geschlossenen Pilot. Die vollständige Prüfung aller Methoden auf der Lernoberfläche und die unabhängige Abnahme nach LT-016 stehen aus.

**LT-003.2–3 · [Übergang zum Katalog](../../paedagogik/20261226_1925-methodenwechsel.md).** Die [Regelbasis](../../paedagogik/dialogregeln.yaml) ordnet jeder der fünf freigegebenen Fassungen eine Frage zu ihren Voraussetzungen zu. M04/3 verwendet einen [konkreten deutschen Impuls](../../dialog/regeln.py) zum bearbeiteten Beispiel und zum Vergleich mit der eigenen Vorlage. Katalog und Freigaben blieben unverändert. Aufwand unter LT-011.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
