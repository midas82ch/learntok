# LearnTok · Review der Anforderungen

**Entscheidungsentwurf vom 22. Dezember 2026.** Die [Produktvision](../README.md) beschreibt das Zielbild. Umfang, Reihenfolge und Aufwand sind Vorschläge. F1 bis F28 verweisen auf die Fragen im Projektgespräch.

## Was soll der erste Pilot zeigen?

Ein Jugendlicher findet mit LearnTok eine eigene Strategie. Bei einer neuen Herausforderung kann er selbst einen ersten Schritt wählen, seine Wahl begründen und sie bei Bedarf ändern. Auch gezieltes Hilfeholen kann selbständig sein.

**Vorgeschlagener MVP** für 12- bis 16-Jährige innerhalb der Zielgruppe 12–20. Eine kostenlose PWA führt vom eigenen Anliegen über einen kurzen Textdialog und die Wahl einer geprüften Methode zur Reflexion. Die Lernenden entscheiden einzeln, welche Erfahrungen lokal bleiben. Wir prüfen den Sprachwechsel zunächst an Deutsch und Albanisch. Der Zugang bleibt unabhängig von Schule, Eltern und Konto.

**Reihenfolge** zuerst zwei Methoden recherchieren und den Dialog auf Papier prüfen. Danach die PWA mit Sprachwechsel, Reflexion, Gedächtnis und Löschung zusammensetzen. Erst nach den unten genannten Prüfungen folgt ein Pilot mit Jugendlichen.

## Prioritäten und Abhängigkeiten

| ID | Was die Lernenden können sollen | Etappe | Benötigt | Fragen |
|---|---|---|---|---|
| [LT-001](01_pending/20261220_0807-hausaufgaben-einstieg.md) | Einen eigenen Einstieg finden | MVP | LT-003 | F4–8, F11–14 |
| [LT-002](01_pending/20261220_1222-zugang.md) | Kostenlos und anonym starten | MVP | keine | F1, F3, F5, F21–22 |
| [LT-003](02_in_progress/20261220_1222-methodenkatalog.md) | Lernmethoden nachvollziehbar auswählen | MVP | keine | F11, F25–26 |
| [LT-004](01_pending/20261220_1222-reflexion.md) | Motivation und Strategie reflektieren | MVP | LT-001 | F6, F7, F16–17, F28 |
| [LT-005](01_pending/20261220_1222-lerngedaechtnis.md) | Eigene Strategien wiederverwenden | MVP | LT-004 | F8–10, F15, F23–24 |
| [LT-006](01_pending/20261220_1222-sitzungsende.md) | Sitzungsdaten löschen | MVP | LT-005 | F8–9, F15, F24 |
| [LT-007](01_pending/20261220_1222-sprachwechsel.md) | Sprache frei wechseln | MVP | LT-001 | F20 |
| [LT-008](01_pending/20261220_1222-medien.md) | Lernanliegen vielfältig einbringen | Ausbau | LT-001, LT-006, LT-007 | F19–20 |
| [LT-009](01_pending/20261220_1222-geraetewechsel.md) | Strategien freiwillig mitnehmen | Später | LT-005, LT-006 | F21–24 |
| [LT-010](01_pending/20261220_1222-rueckblick.md) | Fortschritt gelegentlich reflektieren | Später | LT-004, LT-005 | F6, F18 |
| [LT-011](01_pending/20261222_0941-dialogsteuerung.md) | Die Richtung selbst bestimmen | Prototyp | LT-003 | F6–7, F11–14, F17 |
| [LT-012](01_pending/20261222_0941-methodenfreigabe.md) | Geprüfte Methoden bereitstellen | Prototyp | LT-003 | F25–26 |
| [LT-013](01_pending/20261222_0941-jugendschutz.md) | Persönliche Grenzen kontrollieren | Pilot | LT-005, LT-006 | F7–10, F15, F23–24 |
| [LT-014](01_pending/20261222_0941-kritische-inhalte.md) | Hilfe bei kritischen Situationen finden | Pilot | LT-013 | Schutzkonzept |
| [LT-015](01_pending/20261222_0941-zugaenglichkeit.md) | Die App eigenständig bedienen | Pilot | LT-002, LT-007 | F1, F19–22 |
| [LT-016](01_pending/20261222_0941-antwortqualitaet.md) | Pädagogische Grenzen überprüfen | Pilot | LT-001, LT-004, LT-007, LT-011, LT-012, LT-014 | F6–7, F13–14, F20, F25 |
| [LT-017](01_pending/20261222_0941-betrieb.md) | Kostenlosen Betrieb begrenzen und absichern | Pilot | LT-002, LT-006 | F1, F21–24 |
| [LT-018](01_pending/20261222_0941-informationssicherheit.md) | Sitzungen und Zugriffe trennen | Pilot | LT-002, LT-006, LT-012 | F9, F15, F23–24 |

F2 und F28 betreffen die Wirkung des gesamten Projekts. F27 prägt alle Dialoge. Erkenntnisse zur KI-Kompetenz (F10) sind ein möglicher Nebeneffekt. LT-003 ist in Arbeit. Die [pädagogische Grundlage](../paedagogik/konzept.md) liegt vor. Die übrigen 17 Einträge sind geplant. Die Aufwände beziehen sich auf einzelne Arbeitspakete. Für die integrierte App, Fachprüfung und Pilotbegleitung fehlt noch eine belastbare Schätzung.

## Entwicklungsstart und Pilotentscheid

LT-011 bis LT-018 sind Vorschläge aus der Lückenanalyse. Die Spalte «Benötigt» gilt für die Abnahme. Die Ausarbeitung fiktiver Fälle kann sofort beginnen. Die Bezeichnungen Prototyp und Pilot markieren den frühesten Einsatz der ergänzenden Anforderungen.

1. **Erster Durchlauf mit Testdaten.** LT-002, LT-003, LT-011 und LT-012 zusammen vorbereiten. Wie bei Vesta liegt die Entscheidung über erlaubte Aktionen in prüfbaren Regeln. Die erste Version simuliert die KI lokal. Testfreigaben für M01 und M02 bleiben auf fiktive Fälle beschränkt.
2. **Durchgängiger Prototyp.** LT-001 und LT-004 bis LT-007 ergänzen. Die Prüffälle aus LT-016 von Beginn an mitführen. Beispiel «Ich kenne die Wörter nur mit Blatt». Eine Strategie erst nach Zustimmung anbieten, eigene Erprobung abwarten, Reflexion ermöglichen, zwei Erinnerungen einzeln prüfen, nur die bestätigte behalten und die Rohdaten löschen. Gegenprobe mit gesperrter Methode und erneuter Lösungsbitte.
3. **Vor externer KI.** Anbieter, Datenwege, Löschfristen, Budget und Betriebsverantwortung klären. LT-017 und LT-018 zunächst mit Testdaten prüfen.
4. **Vor dem Jugendpilot.** Verantwortliche für Methodenfreigabe, Datenschutz und Schutzreaktionen benennen. Pilotgruppe, Sprachen und Einwilligungsprozess vereinbaren. LT-013 bis LT-016 einschliesslich Hilfswegen und barrierearmer Bedienung abnehmen. Bis dahin ausschliesslich fiktive Fälle verwenden.

Die Wahl des persönlichen Gerätemodus, die Zahl der Prüfläufe und die Aufwandsschätzungen sind Vorschläge für das Review. Eine erfolgreiche technische Prüfung allein belegt keine pädagogische Wirkung.

## Erster Praxistest · Von der Schule in die Freizeit

1. **Einstieg.** Eine fiktive 14-Jährige schreibt «Ich muss einen Vortrag vorbereiten und weiss nicht, wo ich anfangen soll.» Der Peer fragt «Was möchtest du am Ende können?» Sie entscheidet, wie sie beginnt.
2. **Reflexion.** Sie beschreibt, was ihr geholfen hat. Sie prüft den genauen Wortlaut eines Strategieeintrags. Das System löscht nach Abschluss die Rohdaten. Die Entscheidung über den Eintrag bleibt freiwillig.
3. **Transfer.** Später möchte sie ein Musikstück einstudieren. Die Testleitung fragt vor jedem Hinweis «Wie würdest du anfangen und warum?» Sie darf die Strategie anpassen oder eine andere wählen.
4. **Auswertung.** Selbständig bedeutet, dass sie einen Schritt begründet oder gezielt eine offene Frage formuliert. Mit Hilfe bedeutet, dass sie dafür einen Impuls braucht. Einen Abbruch separat erfassen. Prüfen, ob sie später selbst beurteilen kann, was gewirkt hat.

Die Beispiele dienen dem Test. Im Einsatz bestimmen die Lernenden den Inhalt. Eine gelungene zweite Aufgabe ist ein frühes Signal. Das Halbjahresziel prüfen wir später durch freiwillige Rückmeldung und eine neue selbst gewählte Situation. Ausbleibende Nutzung allein lässt Erfolg und Frust offen. Die gesellschaftliche Wirkung bleibt eine Hypothese.

## Widersprüche und offene Entscheidungen

| Spannungsfeld | Vorschlag zur Klärung |
|---|---|
| LT-001 umfasste einen 45-Minuten-Entwurf und die ganze App. | Den Dialog separat schätzen. Die bisherigen Gesamtprüfungen auf LT-002 bis LT-008 verteilen. |
| Breiter Zugang und Start mit Text | Mit Jugendlichen prüfen, wer beim Tippen ausgeschlossen wird. Bei relevanter Hürde Sprachdialog aus LT-008 vorziehen. |
| Verbindliche Abschlussreflexion und Selbstbestimmung | Der Peer fragt immer. Die Antwort bleibt freiwillig. Für unerwartetes Schliessen müssen wir eine Löschfrist festlegen. |
| Erinnerungen auf gemeinsam genutzten Geräten | Vor dem Pilot klären, wie Jugendliche lokale Einträge schützen und entfernen können. Gastbetrieb ohne dauerhafte Einträge ermöglichen. |
| Proaktiver Peer und Führung durch Lernende | Im Pilot nur im laufenden Dialog reagieren und Impulse geben. Auslöser für spätere Erinnerungen offenlassen. |
| Wissenschaftlicher Katalog und individuelle Lernwege | Eigene Ideen der Jugendlichen zulassen. Empfehlungen des Peers brauchen Quelle und Freigabe. Wer freigibt und welche Belege genügen, ist offen. |
| Hilfe bei Frust trotz fehlender Methode | Fehlt ein Katalogtreffer, nach eigenen Erfahrungen fragen. Bei anhaltender Blockade gemeinsam eine konkrete Frage an eine Person formulieren. |

## Was vor einem Pilot mit Jugendlichen noch fehlt

- **Pädagogik** · Methoden mit Quellen und Altersbezug prüfen. Dialoge in beiden Sprachen auf Augenhöhe, fachliche Grenzen und nachlassende Hilfe prüfen.
- **Betrieb** · Verantwortliche, Kostenrahmen, KI-Anbieter und Finanzierung des kostenlosen Zugangs festlegen.
- **Schutz** · Datenschutz, Jugendschutz, Umgang mit sensiblen Anliegen und Einwilligung für den Pilot klären. Die Löschung bei Abbruch und über alle Dienste nachweisen.
- **Abnahme** · LT-001 bis LT-007 und LT-011 bis LT-018 gemeinsam im Browser und installiert prüfen. Keine fachlichen Lösungen, ungefragten Erinnerungen oder verbliebenen Rohdaten in den Prüffällen zulassen.

## Nachweisstand

Die bisherigen Dialog-, Sprach-, Medien-, Katalog- und Löschkriterien sind auf die verlinkten Anforderungen verteilt. Die Nachweise unter Task 2 sind geplant. Produktprüfungen und Wirkungsmessung stehen aus. Es gibt bisher nur Projektdokumente. Context7 und Playwright MCP standen für diese Erhebung nicht zur Verfügung.
