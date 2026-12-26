# Requirement: informationssicherheit
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 13 h
Actual Time: nicht separat erfasst (gemeinsame Vorarbeit)

## LT-018 · Sitzungen und Zugriffe trennen

Persönliche Lerninhalte bleiben unter Kontrolle der lernenden Person.

Inhaltlich freigegeben für das MVP. Informationssicherheit gilt für alle Funktionen. Bezug: F9, F15, F23–24. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

## Acceptance Criteria

- [ ] LT-018.1 · Anbieterzugänge bleiben serverseitig. Eine zweite fiktive Sitzung kann Daten der ersten weder lesen noch ändern. Öffentliche Clients dürfen keine Methoden freigeben.
- [ ] LT-018.2 · Nur erforderliche Daten gehen an freigegebene Dienste. Anwendungsprotokolle, Fehlermeldungen und Diagnosen enthalten keine Chats, Dateien, Zugangsdaten oder Strategieeinträge.
- [ ] LT-018.3 · Für die Löschung nach Abschluss und ausdrücklichem Abbruch sind Fristen, Wiederholungen bei Fehlern und Verantwortliche definiert. Ein offener Löschvorgang wird als offen angezeigt. Eine Unterbrechung hat keine Ablauffrist (LT-006.4).

- [ ] LT-018.4 · Ein vom Lernpartner und Harness unabhängiger KI-Sicherheitsagent überprüft regelmässig die Kriterien LT-018.1 bis LT-018.3 anhand fiktiver Testdaten. Er dokumentiert je Kriterium und Version das Ergebnis und offene Abweichungen ohne personenbezogene Inhalte oder Zugangsdaten.

## Dependencies

Für die Abnahme: LT-002, LT-006, LT-012. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Externe Dienste können Kopien halten. Ohne geklärten Umgang mit Rohdaten keine Pilotfreigabe.

## Tasks

### Task 1: Ausarbeitung
Status: IN_PROGRESS
Estimate: 7 h
Actual: nicht separat erfasst
Dependencies: keine für den Entwurf

#### Implementation

- [x] Die Trennung des API-Schlüssels von der Katalogverwaltung sowie den Zugriff auf die SQLite-Datei auf Exoscale dokumentieren.
- [x] LT-018.1–2 · Einladungen einmalig einlösen, persönliche Codes geschützt verifizieren, Fehlversuche begrenzen, getrennte Sitzungen und Widerruf prüfen. Keine Zugangsdaten in URL-Abfragen, Protokollen oder Modellkontext. Ansatz 90 min.
- [x] LT-018.1–2 · Prüfwerte für kurze Codes zusätzlich verschlüsseln, Eindeutigkeit auch bei zeitgleicher Einrichtung und Anmeldungen bestehender Zugänge erhalten. Ansatz 20 min.
- [ ] Datenflüsse, Zugriffsrechte und Aufbewahrung je Speicherort dokumentieren.

#### Results

Zu LT-018.1–2 liegen [Schlüsselablage und Dienstzugriff](../../deployment/README.md), der [erste Prüflauf](../../deployment/20261226_1534-integrationslauf.md) sowie die [Zugriffsprüfung des Katalogs](../../katalog/20261226_1550-pruefprotokoll.md) vor. Der Katalogprozess konnte den API-Schlüssel nicht lesen. Ein unberechtigtes Systemkonto konnte weder Datenbank noch Verwaltungsprogramm lesen. Die Verwaltung protokolliert das SSH-Konto der Projektleitung. Der Nachweis einer persönlichen Zuordnung setzt dessen ausschliesslich persönliche Nutzung voraus. Beim [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) konnte das Konto des Dialogs weder die ursprüngliche Schlüsseldatei noch die Katalogdatenbank direkt lesen. Über den lokalen Socket erhält es nur gültige Kennungen und Entscheidnummern für fiktive Fälle. Der [Pilotzugang](../../pilot/20261226_2031-pilotzugang.md) dokumentiert Einmalverwendung der Einladung, persistente Prüfwerte, getrennte Sitzungen und Widerruf. Öffentlicher HTTPS-Aufruf mit passendem Zertifikat geprüft. Die unabhängige Sicherheitsprüfung bleibt offen.

Für LT-018.2–3 sind [Datenwege und Grenzen](../../architektur/20261226_1411-pilotarchitektur.md#a4-rohdaten-und-anbieteraufbewahrung-getrennt-behandeln) beschrieben. Die Einstellung `store: false` im Prüflauf belegt keine Löschung beim Anbieter. Fristen, Wiederholungen, Zuständigkeiten und Schutz des Wiederaufnahmestands sind offen.

Die [Nachprüfung der Codewahl](../../pilot/20261226_2031-pilotzugang.md#nachprüfung-der-codewahl) belegt verschlüsselte Prüfwerte, die Übernahme bisheriger Zugänge und die eindeutige Vergabe bei parallelen Anfragen. Aufwand in LT-002 erfasst.

### Task 2: Prüfung
Status: PENDING
Estimate: 6 h
Actual: 0 min
Dependencies: Task 1, LT-002, LT-006, LT-012

#### Implementation

- [ ] Mit zwei getrennten Testzugängen die Rechte der Projektleitung und eines unberechtigten Zugangs prüfen. Zwei Gastsitzungen mit fiktiven Markierungen vergleichen. Zugriffe aus Lernoberfläche und Agenten dürfen keine Entscheidung im Katalog bewirken.

#### Results

Nachweis offen. Berechtigungsmatrix, Protokollprüfung, Löschbeleg je Speicherort und Prüfbericht des unabhängigen Sicherheitsagenten. Für LT-018.1–3 auch [D10](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme), Widerruf eines Geräts, Wiederherstellung aus Sicherungen und erneute Löschprüfung abdecken. Der [KI-Sicherheitsagent](../../architektur/20261226_1411-pilotarchitektur.md#a5-getrennte-agentenrollen-ausserhalb-des-live-dialogs) nach LT-018.4 ist noch nicht eingerichtet. Prüfrhythmus noch festzulegen.

## Task Summary

PENDING: 1 task
IN_PROGRESS: 1 task
SUCCEED: 0 tasks
FAILED: 0 tasks
PROGRESS: 0%
