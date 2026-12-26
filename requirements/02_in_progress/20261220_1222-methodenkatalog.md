# Requirement: methodenkatalog
Status: IN_PROGRESS
Created: 20261220_1222 UTC
Estimated Time: 4–8 h
Actual Time: bisher ca. 32 min (Schätzung)

## LT-003 · Lernmethoden nachvollziehbar auswählen

Lernende von 12 bis 20 Jahren erhalten passende Vorschläge und entscheiden selbst, was sie ausprobieren.

**Auswahl der Methoden.** Die Recherche konzentriert sich auf bewährte, etablierte Methoden. Für jeden Vorschlag soll nachvollziehbar sein, bei welchem Lernziel und unter welchen Bedingungen sich die Methode bewährt hat. Die Grösse des Katalogs ist kein Erfolgskriterium.

Inhaltlich freigegeben für das MVP. Bezug zum Gespräch: F11, F25–26.
Grobe Planungsschätzung für die beiden Aufgaben.

## Acceptance Criteria

- [x] LT-003.1 · Für jede Methode aus eigener KI-gestützter Recherche sind Quelle, Zielgruppe, Einsatzgrenzen und Freigabestatus dokumentiert. Für den Pilot sind mindestens zwei unterschiedliche Methoden als Vorschlag vorgesehen.
- [ ] LT-003.2 · Jede Empfehlung ist einem freigegebenen Eintrag zuordenbar. Bei leerem Katalog, fehlender Passung oder gesperrtem Eintrag fragt der Peer nach eigenen Erfahrungen und erfindet keine Methode.

- [ ] LT-003.3 · Der Peer setzt die Methode in einfachen Worten direkt ein. Er erklärt oder begründet sie nur bei Bedarf oder auf Nachfrage. Die wissenschaftliche Dokumentation bleibt im Katalog.

## Dependencies

keine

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

[Konzept](../../paedagogik/konzept.md), [zehn Methodenprofile](../../paedagogik/methoden.md) und [30 Quellen](../../paedagogik/evidenz.md) dokumentiert. M01 und M02 für fiktive Fälle vorgeschlagen. M05–M10 ergänzen sechs Bereiche der Selbständigkeit. Als nächste fiktive Fälle sind M08 und M10 priorisiert. Freigabe für den Einsatz mit 12- bis 20-Jährigen offen.

### Task 2: Prüfung und Nachweis
Status: IN_PROGRESS
Estimate: 2–4 h
Actual: bisher ca. 26 min (Schätzung)
Dependencies: Task 1

#### Implementation

- [x] Auswahlregeln und fiktive Prüffälle mit erwarteten Reaktionen für LT-003.2 und LT-003.3 spezifizieren.
- [x] Konzept und Katalog auf LT-003.3 abstimmen. Nur bei Bedarf oder auf Nachfrage erklären.
- [x] Für M01 und M02 anhand der Quellen festhalten, was sich für die Zielgruppe bewährt hat und welche Wirkung im LearnTok-Dialog noch ungeprüft ist. Die Begründung dient der Einzelfallprüfung nach [LT-012.2](20261222_0941-methodenfreigabe.md).
- [x] Für P01 und P03 mit fiktiven Freigaben sowie für P05 mit leerem Katalog die Aktionswahl über die echte OpenAI-API prüfen.
- [ ] Freigabefilter und tatsächliche Dialoge am Prototyp prüfen. Fälle mit fehlender Passung, Sperre, Änderung und Rücknahme einbeziehen.

#### Results

**Stand 26. Dezember 2026.** Der [Prüfbericht für M01 und M02, jeweils Fassung 3](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md) ergänzt die Quellen zu LT-003.1. M01 eignet sich für den eigenen Abruf bereits bearbeiteter Fakten. M02 kommt für längerfristiges Behalten bei mehreren Übungsgelegenheiten infrage. Die selbständige spätere Strategiewahl ist für 12- bis 20-Jährige im LearnTok-Dialog noch ungeprüft. Beide Fassungen bleiben gesperrt.

**Teilnachweis für LT-003.2.** [Integrationslauf auf Exoscale](../../deployment/20261226_1534-integrationslauf.md) mit drei deutschen Fällen. M01/3, M02/3 und die Rückfrage nach eigener Erfahrung wurden jeweils wie erwartet gewählt. Das [Prüfprogramm](../../deployment/check_openai.py) gab Zustimmung und Freigaben je Fall vor. Ein deutscher Antwortsatz wurde dabei nicht erzeugt.

**Katalogstand zu LT-003.1–2.** Im [SQLite-Katalog auf Exoscale](../../katalog/20261226_1550-pruefprotokoll.md) waren M01/3 und M02/3 beim letzten dokumentierten Abruf jeweils für fiktive Fälle und für den Einsatz mit Lernenden gesperrt. Es gab keine persönlichen Entscheidungen. M03 bis M10 sind fachliche Entwürfe. Bei künftigen Vorschlägen zählt der aktuelle Stand aus LT-012, auch bei einer wiederaufgenommenen Sitzung.

**Nächster Nachweis für LT-003.2–3.** [Freigabefilter](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md#freigabefilter) mit LT-011 und LT-012 im Prototyp mit der echten API und fiktiven Daten vervollständigen. Die [Fälle P01–P09](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md#prüffälle) nach LT-016 ausführen und Soll und Ist je Fassung vergleichen. Abnahme, Wirkungsmessung und persönliche Backend-Freigaben stehen aus.

**Werkzeuge und Grenzen.** Context7 war nicht verfügbar. Für die Integration wurden die [OpenAI-Dokumentation zu strukturierten Ausgaben](https://developers.openai.com/api/docs/guides/structured-outputs) und die [systemd-Dokumentation](https://systemd.io/CREDENTIALS/) verwendet. Ruff, systemd-Konfigurationsprüfung und der angeforderte Integrationstest wurden ausgeführt. Lernoberfläche, vollständige API-Ende-zu-Ende-Prüfung und unabhängige Abnahme nach LT-016 stehen aus.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
