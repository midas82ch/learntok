# LearnTok · Review der Anforderungen

**Entscheidungsentwurf vom 20. Dezember 2026.** Die [Produktvision](../README.md) beschreibt das Zielbild. Umfang, Reihenfolge und Aufwand sind Vorschläge. F1 bis F28 verweisen auf die Fragen im Projektgespräch.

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

F2 und F28 betreffen die Wirkung des gesamten Projekts. F27 prägt alle Dialoge. Erkenntnisse zur KI-Kompetenz (F10) sind ein möglicher Nebeneffekt. LT-003 ist in Arbeit. Die [pädagogische Grundlage](../paedagogik/konzept.md) liegt vor. Die übrigen neun Einträge sind geplant. Die Aufwände beziehen sich auf einzelne Arbeitspakete. Für die integrierte App, Fachprüfung und Pilotbegleitung fehlt noch eine belastbare Schätzung.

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
- **Abnahme** · LT-001 bis LT-007 gemeinsam im Browser und installiert prüfen. Keine fachlichen Lösungen, ungefragten Erinnerungen oder verbliebenen Rohdaten in den Prüffällen zulassen.

## Nachweisstand

Die bisherigen Dialog-, Sprach-, Medien-, Katalog- und Löschkriterien sind auf die verlinkten Anforderungen verteilt. Die Nachweise unter Task 2 sind geplant. Produktprüfungen und Wirkungsmessung stehen aus. Es gibt bisher nur Projektdokumente. Context7 und Playwright MCP standen für diese Erhebung nicht zur Verfügung.
