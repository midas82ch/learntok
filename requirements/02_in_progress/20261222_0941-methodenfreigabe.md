# Requirement: methodenfreigabe
Status: IN_PROGRESS
Created: 20261222_0941 UTC
Estimated Time: 9 h
Actual Time: ca. 31 min

## LT-012 · Geprüfte Methoden bereitstellen

Lernende von 12 bis 20 Jahren können die Grundlage eines Vorschlags nachvollziehen.

Inhaltlich freigegeben für den Prototyp. Bezug: F25–26. Aufwand als erste Arbeitshypothese ohne externe Abklärungen.

**Entscheid vom 26. Dezember 2026.** Die Projektleitung übernimmt die Methodenfreigabe persönlich im Backend. Die Entscheidung gilt jeweils für eine konkrete Fassung. Der Lernpartner darf sie gemäss [LT-003.2](20261220_1222-methodenkatalog.md) nur bei gültiger Freigabe und passendem Lernanliegen empfehlen.

Die Projektleitung beurteilt die wissenschaftliche Grundlage im Einzelfall. Eine wissenschaftliche Quelle bleibt erforderlich. Es gibt keine feste Mindestzahl an Studien und keine Pflicht zu einer bestimmten Studienart.

## Acceptance Criteria

- [x] LT-012.1 · Jeder Eintrag besitzt ID, Fassung, Zielgruppe, Einsatzgrenzen, Quellen und Status. Fehlende Angaben sperren die Empfehlung.
- [ ] LT-012.2 · Der KI-Agent recherchiert bewährte, etablierte Methoden und bewertet je Fassung die Qualität der wissenschaftlichen Belege. Sein Prüfbericht zeigt, für welche Zielgruppe und welches Lernziel die Methode belegt ist. Er benennt widersprüchliche Befunde, Unsicherheiten und Grenzen der Übertragbarkeit auf LearnTok. Die Projektleitung sieht im geschützten Backend die Fassung mit Quellen und Prüfbericht ein und entscheidet persönlich über die Freigabe. Das Backend prüft die Berechtigung und dokumentiert Freigaben und Rücknahmen mit Methoden-ID, Fassung, Datum und verantwortlicher Person. Jede Änderung erzeugt eine gesperrte Fassung und erfordert eine erneute Prüfung und persönliche Freigabe.
- [ ] LT-012.3 · Die Rücknahme greift spätestens vor dem nächsten Vorschlag, auch bei früher gespeicherter Erfahrung. Testfreigaben gelten ausschliesslich für fiktive Fälle.

## Dependencies

Für die Abnahme: LT-003. Fiktive Fälle und Entwürfe können vorab erstellt werden.

## Risks

Veraltete Kopien können zu Empfehlungen trotz Rücknahme führen. Bei unklarem Status bleibt die Empfehlung gesperrt. Ein positives KI-Prüfergebnis allein darf die Methode ebenso wenig freischalten wie ein Zugriff aus der öffentlichen Lernoberfläche ([LT-018.1](20261222_0941-informationssicherheit.md)).

## Tasks

### Task 1: Ausarbeitung
Status: SUCCEED
Estimate: 5 h
Actual: ca. 11 min
Dependencies: keine für den Entwurf

#### Implementation

- [x] Versioniertes Katalogformat im Repository definieren und den Ablauf für Einsicht, Freigabe und Rücknahme im Backend beschreiben.
- [x] Im Prüfbericht die belegte Wirkung der Methode und die erwartete Wirkung ihrer Anwendung in LearnTok getrennt ausweisen.

#### Results

**Änderungen vom 26. Dezember 2026.** Für LT-012.1 und LT-012.2 sind [Format und Freigabeablauf](../../katalog/README.md), [Datenbankschema](../../katalog/schema.sql), [Quellen und Berichte je Fassung](../../katalog/methoden.json) und [Verwaltung](../../katalog/verwaltung.py) umgesetzt. M01 und M02 sind auf Exoscale in Fassung 3 in SQLite eingespielt. Die lokale Verwaltung verbindet sich per SSH. Als verantwortliche Person lässt sich das protokollierte Konto nur bei ausschliesslich persönlicher Nutzung eindeutig zuordnen. Der Bericht unterscheidet Studienergebnisse und die erwartete Wirkung in LearnTok. Die Projektleitung entscheidet getrennt für fiktive Fälle und den Einsatz mit Lernenden.

Context7 war nicht verfügbar. Für konkurrierende Entscheidungen werden [SQLite-Schreibtransaktionen](https://www.sqlite.org/lang_transaction.html) mit einer Prüfung des angezeigten Stands verwendet. Die [technischen Grundlagen und Prüfergebnisse](../../katalog/20261226_1550-pruefprotokoll.md) sind dokumentiert.

### Task 2: Prüfung
Status: IN_PROGRESS
Estimate: 4 h
Actual: ca. 20 min
Dependencies: Task 1, LT-003 für die Abnahme

#### Implementation

- [x] LT-012.2 · Anzeige beider Befunde, Gewichtung, Unsicherheit und fünf Quellen bei M02 im Testkatalog technisch prüfen.
- [x] LT-012.2 · Rotbraune [Farbpalette](../../katalog/Gestaltung.md#rotbraune-farbpalette) auf Wunsch der Projektleitung umsetzen. Auswahl, Status, Fokus und Dialog in beiden Modi [auf Kontrast prüfen](../../katalog/20261226_1550-pruefprotokoll.md#farbprüfung-der-verwaltung).
- [x] LT-012.2–3 · Freigabeversuche ohne Berechtigung, getrennte Bereiche, Versionswechsel und Rücknahme mit fiktiven Daten am Katalog prüfen.
- [x] Den Import der drei weiteren Methoden bei bestehenden Entscheidungen und die Trennung beider Bereiche für alle fünf Einträge prüfen.
- [ ] In einem fiktiven Fall mit widersprüchlichen Befunden prüfen, ob die Projektleitung im Backend beide Befunde, deren Gewichtung und die verbleibende Unsicherheit anhand der Quellen nachvollziehen kann.
- [x] Mit der fiktiven Methode M99 in einer separaten Datenbank nachweisen, dass ein positiver Befund oder eine Agentenrolle keine Freigabe bewirken. Freigabe, Änderung und Rücknahme am gespeicherten Verweis prüfen.
- [ ] Mit dem tatsächlichen Agenten und der Lernoberfläche abgewiesene Freigabeversuche nachweisen. Die vorhandene persönliche Testfreigabe mit der tatsächlichen Ausgabe abgleichen. In einer laufenden Sitzung Ausgabe und Freigabehistorie vor und nach Änderung oder Rücknahme vergleichen, einschliesslich [P06–P07](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md#prüffälle) und [D04](../../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme).

#### Results

[Prüfprotokoll mit Kriterien und Nachweisen](../../katalog/20261226_1550-pruefprotokoll.md) · 12 lokale Tests, Schnittstellen- und Browserprüfung mit Playwright sowie Leseprüfung auf Exoscale bestanden. Der [Prüfbericht zu M01 und M02](../../paedagogik/20261226_1510-pruefbericht-m01-m02.md) bildet die inhaltliche Grundlage. Bei der Erstinstallation waren beide Bereiche gesperrt und die Verläufe leer.

**Aktualisierung vom 26. Dezember 2026.** Die Projektleitung hat M01/3 und M02/3 für beide Bereiche freigegeben. Der [zweite Nachweis](../../deployment/20261226_1733-pilotmethoden.md) bestätigt fünf Einträge, vier erhaltene Entscheidungen, 14 bestandene lokale Tests und die zusätzliche Browserprüfung. Beim späteren [Textdialog auf Exoscale](../../deployment/20261226_1751-dialogsteuerung.md) waren alle fünf Methoden in beiden Bereichen freigegeben. Alle zehn Entscheidungen waren vor und nach dem Lauf identisch. Der schreibgeschützte Dienst lieferte die aktuellen fünf Testfreigaben. Für jede dieser Fassungen wurde ein Impuls ausgegeben.

Die [lokalen Tests](../../tests/test_dialog.py) vergleichen Rücknahme und Wechsel vor Ausgabe mit einem getrennten SQLite-Bestand. Offen sind die fachliche Prüfung widersprüchlicher Befunde mit der Projektleitung, die vollständigen Agenten- und Lernzugriffe sowie die Gegenproben mit laufendem Dienst und Sprachkanal.

## Task Summary

PENDING: 0 tasks
IN_PROGRESS: 1 task
SUCCEED: 1 task
FAILED: 0 tasks
PROGRESS: 50%
