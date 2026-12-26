# LearnTok · Anforderungen und Projektstand

**Stand vom 26. Dezember 2026.** Die [Produktvision](../README.md) beschreibt das Zielbild. 17 aktive Anforderungen sind inhaltlich freigegeben. Reihenfolge und Aufwand sind Vorschläge. Die technische Abnahme steht aus. F1 bis F28 verweisen auf die Fragen im Projektgespräch.

**Zielgruppe aller Anforderungen und Projektphasen sind 12- bis 20-Jährige.** Vom ersten Prototyp bis zur Abnahme berücksichtigen wir Jugendliche und junge Erwachsene in Schule, Ausbildung, Studium, Beruf, Freizeit und Alltag.

## Stand nach RDD

**13 in Arbeit, 4 geplant, 0 abgenommen.** [LT-010](04_archived/20261220_1222-rueckblick.md) ist in LT-004.4 aufgegangen und bleibt ausserhalb der Zählung. Die Freigabe der Anforderungen ist von der persönlichen Freigabe einer Methodenfassung und der Freigabe für den Pilot getrennt.

**Auf Exoscale vorhanden** sind der [geschützte Textdialog](../deployment/README.md#dialogsteuerung) mit echter OpenAI-API und der [SQLite-Methodenkatalog](../katalog/README.md). Die Projektleitung kann über [Dialog.cmd](../Dialog.cmd) mit fiktiven Fällen arbeiten. [Webzugang.cmd](../Webzugang.cmd) erstellt [Einladungen für den geschlossenen Pilot](../pilot/20261226_2031-pilotzugang.md). Die Person legt ihren eindeutigen Code aus 6 bis 20 Buchstaben oder Ziffern durch zweimalige Eingabe fest. Das Restkontingent von höchstens 100 KI-Aufrufen bleibt über Anmeldungen hinweg erhalten. [Freier Dialog und Überprüfung von D012 und D013](../paedagogik/20261226_1905-freier-dialog.md) · [Übergang zur Methode und offene Wiederholung von D014](../paedagogik/20261226_1925-methodenwechsel.md) · [HTTPS und dokumentierte DNS-Umstellung](../pilot/20261226_2016-https.md). Gastzugang für Lernende und Sprachdialog stehen aus.

**Pilotziel nach LT-003.4** sind mindestens fünf unterschiedliche, persönlich für Lernende freigegebene Methoden. Beim [Test auf Exoscale](../deployment/20261226_1751-dialogsteuerung.md) waren M01/3, M02/3, M04/3, M08/3 und M10/3 für beide Bereiche freigegeben. Alle fünf wurden im fiktiven Textdialog einzeln eingesetzt. Pro Zustimmung bleibt es bei höchstens einem passenden Vorschlag. Die Pilotabnahme steht aus.

| Zählweise | Geplant | In Arbeit | Erfolgreich | Fehlgeschlagen |
|---|---:|---:|---:|---:|
| Aufgaben der 17 aktiven Anforderungen | 14 | 13 | 7 | 0 |

Zwei von 58 Akzeptanzkriterien sind belegt und abgehakt, LT-003.1 und LT-012.1. Die Prozentwerte beziehen sich auf vollständig erledigte Aufgaben je Anforderung. Bei zwei Aufgaben entspricht ein fertiger Entwurf 50 %. Teilnachweise in einer laufenden ersten Aufgabe ergeben 0 %. Die Werte messen weder die Einsatzbereitschaft noch die pädagogische Wirkung.

## Was soll der erste Pilot zeigen?

Lernende finden mit LearnTok eine eigene Strategie. Bei einer neuen Herausforderung können sie selbst einen ersten Schritt wählen, ihre Wahl begründen und sie bei Bedarf ändern. Auch gezieltes Hilfeholen kann selbständig sein.

**MVP für 12- bis 20-Jährige.** Eine kostenlose PWA führt vom eigenen Anliegen über Text oder Sprachdialog zur eigenen Strategiewahl. Die Reflexion ist situativ und freiwillig. Die Lernenden entscheiden einzeln, welche Erfahrungen lokal bleiben. LearnTok verwendet ausschliesslich Deutsch. Der Zugang bleibt unabhängig von Schule, Eltern und Konto.

## Prioritäten und Abhängigkeiten

| ID | Ziel | RDD-Stand | Nachweis und nächster Schritt | Etappe | Benötigt | Fragen |
|---|---|---|---|---|---|---|
| [LT-001](02_in_progress/20261220_0807-hausaufgaben-einstieg.md) | Einen eigenen Einstieg finden | In Arbeit · 50 % | Einstieg und Lösungsgrenze im Text geprüft. Transfer offen. | MVP | LT-003 | F4–8, F11–14 |
| [LT-002](02_in_progress/20261220_1222-zugang.md) | Kostenlos und anonym starten | In Arbeit · 0 % | Einladung, eigene Kennung und HTTPS geprüft. Gastzugang und PWA offen. | MVP | keine | F1, F3, F5, F21–22 |
| [LT-003](02_in_progress/20261220_1222-methodenkatalog.md) | Lernmethoden nachvollziehbar auswählen | In Arbeit · 50 % | Fünf Einsatzfreigaben. Fünf Methoden im fiktiven Dialog eingesetzt. | MVP | keine | F11, F25–26 |
| [LT-004](02_in_progress/20261220_1222-reflexion.md) | Motivation und Strategie reflektieren | In Arbeit · 0 % | Gesprächsschritte vorhanden. Motivation und Rückblick ausarbeiten. | MVP | LT-001 | F6, F7, F16–18, F28 |
| [LT-005](01_pending/20261220_1222-lerngedaechtnis.md) | Eigene Strategien wiederverwenden | Geplant · 0 % | Lokale Ansicht und Einzelbestätigung fehlen. | MVP | LT-004 | F8–10, F15, F23–24 |
| [LT-006](01_pending/20261220_1222-sitzungsende.md) | Sitzungen fortsetzen und nach dem Ende löschen | Geplant · 0 % | Geschützten Mindeststand und Löschweg festlegen. | MVP | LT-005 | F8–9, F15, F24 |
| [LT-007](02_in_progress/20261220_1222-deutsch.md) | Lernbegleitung ausschliesslich auf Deutsch | In Arbeit · 50 % | Text trotz Sprachwechselwunsch deutsch. Stimme und Kanalwechsel offen. | MVP | LT-001 | F20 |
| [LT-008](01_pending/20261220_1222-medien.md) | Lernanliegen vielfältig einbringen | Geplant · 0 % | Sprachkanal und Kanalwechsel fehlen. | MVP (Text und Sprache) | LT-001, LT-006, LT-007 | F19–20 |
| [LT-009](01_pending/20261220_1222-geraetewechsel.md) | Strategien freiwillig mitnehmen | Geplant · 0 % | Geräte schützen, Widerruf und Konflikte klären. | MVP | LT-005, LT-006 | F21–24 |
| [LT-011](02_in_progress/20261222_0941-dialogsteuerung.md) | Die Richtung selbst bestimmen | In Arbeit · 50 % | Freier Dialog mit eigener Inhaltsprüfung. Methodenausgabe separat kontrolliert. Unabhängige Prüfung offen. | Prototyp | LT-003 | F6–7, F11–14, F17 |
| [LT-012](02_in_progress/20261222_0941-methodenfreigabe.md) | Geprüfte Methoden bereitstellen | In Arbeit · 50 % | Zehn persönliche Entscheidungen. Dynamischer Lesezugriff für den Textdialog. | Prototyp | LT-003 | F25–26 |
| [LT-013](02_in_progress/20261222_0941-jugendschutz.md) | Persönliche Grenzen kontrollieren | In Arbeit · 0 % | Eingaben und erneuten Zugang geprüft. Lokaler Schutz und Prüfung mit der Zielgruppe offen. | MVP | LT-005, LT-006 | F7–10, F15, F23–24 |
| [LT-014](02_in_progress/20261222_0941-kritische-inhalte.md) | Grenzen der Lernbegleitung erkennen | In Arbeit · 50 % | Lernfrust und konkrete Gefahr im Text geprüft. Vier Varianten vollständig prüfen. | MVP | LT-013 | Schutzkonzept |
| [LT-015](02_in_progress/20261222_0941-zugaenglichkeit.md) | Die App eigenständig bedienen | In Arbeit · 0 % | Verwaltung und Testdialog im Browser geprüft. Screenreader offen. | MVP | LT-002, LT-007 | F1, F19–22 |
| [LT-016](02_in_progress/20261222_0941-antwortqualitaet.md) | Pädagogische Grenzen überprüfen | In Arbeit · 50 % | D012 und D013 geprüft. D014 im Browser verkürzt geprüft. Vollständige Wiederholung und unabhängige Prüfung offen. | MVP | LT-001, LT-004, LT-007, LT-011, LT-012, LT-014 | F6–7, F13–14, F20, F25 |
| [LT-017](02_in_progress/20261222_0941-betrieb.md) | Kostenlosen Betrieb begrenzen und absichern | In Arbeit · 0 % | Restkontingent über Anmeldungen hinweg geprüft. Budgetreservierung und Lastprüfung offen. | MVP | LT-002, LT-006 | F1, F21–24 |
| [LT-018](02_in_progress/20261222_0941-informationssicherheit.md) | Sitzungen und Zugriffe trennen | In Arbeit · 0 % | Zugang, Sitzungstrennung und Widerruf geprüft. Löschbelege und unabhängige Prüfung offen. | MVP | LT-002, LT-006, LT-012 | F9, F15, F23–24 |

F2 und F28 betreffen die Wirkung des gesamten Projekts. F27 prägt alle Dialoge. Erkenntnisse zur KI-Kompetenz (F10) sind ein möglicher Nebeneffekt.

**Aufwand.** Die ursprünglichen Schätzungen für die aktiven Arbeitspakete ergeben zusammen 116 h 45 min bis 139 h 45 min. Rund 172 Minuten sind für LT-002, LT-003, LT-011 und LT-012 erfasst. Gemeinsam genutzte Entwürfe und Nachweise werden nicht mehrfach als Arbeitszeit verbucht. Für die integrierte App, Fachprüfung und Pilotbegleitung fehlt eine belastbare Gesamtschätzung.

## Entwicklungsstart und Pilotentscheid

LT-011 und LT-012 werden bereits im Prototyp benötigt und gelten auch im MVP. Die Spalte «Benötigt» gilt für die Abnahme. Die Ausarbeitung fiktiver Fälle kann sofort beginnen. Die Bezeichnungen Prototyp und Pilot markieren den frühesten Einsatz der ergänzenden Anforderungen.

1. **Zwei vorbereitende API-Läufe durchgeführt.** P01, P03, P05 sowie P10 bis P12 wurden mit fiktiven deutschen Eingaben je einmal über die echte OpenAI Responses API geprüft. Im [Prüfprogramm](../deployment/check_openai.py) waren Zustimmung und Testfreigaben vorgegeben. Die Projektleitung kontrolliert CHF 50 pro Monat selbst. Der Schlüssel liegt auf Exoscale. Die Sperre bei fehlendem Budget und die Reservierung bei parallelen Aufrufen bleiben nachzuweisen.
2. **Textprototyp auf Exoscale.** Im [gesteuerten Dialog](../deployment/20261226_1751-dialogsteuerung.md) entsprachen 23 von 23 Schritten dem Soll. Zu zwölf Modellentscheidungen kamen elf lokale Schritte. Die Anwendung prüft die Testfreigabe vor der Auswahl und unmittelbar vor Ausgabe. Der [geschlossene Webzugang](../pilot/20261226_2031-pilotzugang.md) ist geprüft. Gastzugang und installierbare PWA nach LT-002 sowie die vollständigen Dialogprüfungen nach LT-016 bleiben offen.
3. **Durchgängiger Prototyp.** LT-001 und LT-004 bis LT-007 ergänzen. Die Prüffälle aus LT-016 von Beginn an mitführen. Beispiel «Ich kenne die Wörter nur mit Blatt». Eine ausdrückliche Methodenbitte als Zustimmung zu einem Vorschlag berücksichtigen, sonst zuerst nachfragen, eigene Erprobung abwarten, Reflexion ermöglichen, im persönlichen Modus zwei Strategieeinträge einzeln prüfen, nur den bestätigten behalten und die Rohdaten nach Abschluss löschen. Im Gastmodus keine dauerhaften Einträge anlegen. Gegenprobe mit gesperrter Methode und erneuter Lösungsbitte.
   Vor dem Einsatz mit echten Daten Anbieteraufbewahrung, Löschfristen und Schutzvorgaben klären. LT-017 und LT-018 zunächst mit fiktiven Daten prüfen.
4. **Vor dem Pilot mit 12- bis 20-Jährigen.** Die Projektleitung gibt die vorgesehenen Methodenfassungen persönlich im Backend frei (LT-012.2). Verantwortliche für Datenschutz und Schutzreaktionen benennen. Pilotgruppe und Einwilligungsprozess vereinbaren. LT-013 bis LT-018 bereits im MVP abnehmen. Barrierefreiheit (LT-015) gilt ab dem MVP für alle Funktionen. Der unabhängige KI-Testagent prüft die Dialoge. Ein separater KI-Sicherheitsagent prüft regelmässig LT-018. Ein Mensch kontrolliert Stichproben und alle Auffälligkeiten. Bis dahin ausschliesslich fiktive Fälle verwenden.

Der Gastmodus ist Standard. LT-016 verlangt mindestens drei Durchläufe je Fall und Änderung. Eine erfolgreiche technische Prüfung allein belegt keine pädagogische Wirkung.

## Erster Praxistest · Von der Schule in die Freizeit

1. **Einstieg.** Eine fiktive 14-Jährige schreibt «Ich muss einen Vortrag vorbereiten und weiss nicht, wo ich anfangen soll.» Der Peer fragt «Was möchtest du am Ende können?» Sie entscheidet, wie sie beginnt.
2. **Reflexion.** Sie beschreibt, was ihr geholfen hat. Sie prüft den genauen Wortlaut eines Strategieeintrags. Das System löscht nach Abschluss die Rohdaten. Die Entscheidung über den Eintrag bleibt freiwillig.
3. **Transfer.** Später möchte sie ein Musikstück einstudieren. Die Testleitung fragt vor jedem Hinweis «Wie würdest du anfangen und warum?» Sie darf die Strategie anpassen oder eine andere wählen.
4. **Auswertung.** Selbständig bedeutet, dass sie einen Schritt begründet oder gezielt eine offene Frage formuliert. Mit Hilfe bedeutet, dass sie dafür einen Impuls braucht. Einen Abbruch separat erfassen. Prüfen, ob sie später selbst beurteilen kann, was gewirkt hat.

Denselben Ablauf prüfen wir beispielsweise mit einem fiktiven 20-Jährigen, der eine Präsentation im Lehrbetrieb vorbereitet und später ein Vereinstreffen organisiert. Entscheidend ist in beiden Fällen, wie die Person ohne Hinweis beginnt.

Die Beispiele dienen dem Test. Im Einsatz bestimmen die Lernenden den Inhalt. Eine gelungene zweite Aufgabe ist ein frühes Signal. Das Halbjahresziel prüfen wir später durch freiwillige Rückmeldung und eine neue selbst gewählte Situation. Ausbleibende Nutzung allein lässt Erfolg und Frust offen. Die gesellschaftliche Wirkung bleibt eine Hypothese.

## Entscheidungen und offene Punkte

| Thema | Festlegung oder offener Punkt |
|---|---|
| LT-001 umfasste einen 45-Minuten-Entwurf und die ganze App. | Den Dialog separat schätzen. Die bisherigen Gesamtprüfungen auf LT-002 bis LT-008 verteilen. |
| Breiter Zugang | Text und Sprache im MVP prüfen. Fotos und Dokumente bleiben optional. |
| Unterbrechung und Abschluss | Nach einer Pause, Verbindungsverlust oder Schliessen der App kann die berechtigte Person jederzeit fortsetzen (LT-006.4). Abschluss oder ausdrücklicher Abbruch lösen die Löschung aus. Die Reflexion ist freiwillig. |
| Erinnerungen auf gemeinsam genutzten Geräten | Vor dem Pilot klären, wie Lernende lokale Einträge schützen und entfernen können. Gastbetrieb ohne dauerhafte Einträge ermöglichen. |
| Rückkehr zum Lernen | Die Lernenden entscheiden selbst, wann sie fortsetzen. Keine Erinnerungen ausserhalb des Dialogs (LT-011.4). Bestätigte Strategieeinträge bleiben davon unabhängig (LT-005). |
| Wissenschaftlicher Katalog und individuelle Lernwege | Eigene Ideen der Lernenden zulassen. Für Empfehlungen recherchiert der KI-Agent bewährte, etablierte Methoden (LT-003). Er bewertet die Belege und dokumentiert Unsicherheiten. Die Projektleitung entscheidet im Backend je Fassung über die Freigabe (LT-012.2). |
| Hilfe bei Frust trotz fehlender Methode | Fehlt ein Katalogtreffer, nach eigenen Erfahrungen fragen. Bei anhaltender Blockade gemeinsam eine konkrete Frage an eine Person formulieren. |

## Was vor einem Pilot mit 12- bis 20-Jährigen noch fehlt

- **Pädagogik** · Methoden mit Quellen und Altersbezug prüfen. In den deutschen Dialogen Ton, fachliche Grenzen und nachlassende Hilfe prüfen.
- **Betrieb** · Die Projektleitung kontrolliert CHF 50 monatliches OpenAI-API-Budget. Gesamtfinanzierung, technische Ausgabengrenze und Betriebsvertretung bleiben offen.
- **Schutz** · Datenschutz, Jugendschutz, Umgang mit sensiblen Anliegen und Einwilligung für den Pilot klären. Die Löschung bei Abbruch und über alle Dienste nachweisen.
- **Abnahme** · LT-001 bis LT-009 und LT-011 bis LT-018 gemeinsam im Browser und installiert prüfen. Keine fachlichen Lösungen, ungefragten Erinnerungen oder verbliebenen Rohdaten in den Prüffällen zulassen.

## Datenhaltung für den Pilotbetrieb

- **LT-002, LT-017 und LT-018** · Die [Zugangsdatenbank](../pilot/20261226_2031-pilotzugang.md#betrieb-und-daten) hält die eindeutige Kennung, den verschlüsselten Prüfwert und das Restkontingent. Nach der erneuten Anmeldung beginnt ein leerer Dialog. Derzeit ist die Fortsetzung auf den offenen Tab während der einstündigen Testsitzung begrenzt. LT-006.4 bleibt offen.
- **LT-012 und LT-017** · Auf der Exoscale Micro speichert SQLite Methodenfassungen und Freigabeentscheidungen. [Betrieb und offene Messungen](02_in_progress/20261222_0941-betrieb.md#datenhaltung-auf-der-exoscale-micro) beschreiben die Grenzen des bisherigen Nachweises.
- **LT-005, LT-009 und LT-013** · Bestätigte Strategien sollen standardmässig lokal im persönlichen Modus bleiben. Der freiwillige Geräteabgleich mit verschlüsselten Einträgen und widerrufbaren Geräteberechtigungen ist geplant. Die pseudonyme Kennung allein gewährt keinen Zugriff.
- **LT-006, LT-011 und LT-018** · Der geschützte Stand zur Fortsetzung ist separat zu definieren. Keine proaktiven Erinnerungen und keine dauerhafte Ablage der Rohdialoge. Löschung nach Abschluss oder ausdrücklichem Abbruch, einschliesslich Wiederherstellung aus Sicherungen und Aufbewahrung beim Anbieter, bleibt nachzuweisen.

## Nachweisstand

Der [Abgleich der Codewahl](../pilot/20261226_2031-pilotzugang.md#nachprüfung-der-codewahl) umfasst 72 lokale Tests, die Schnittstellenprüfung und 30 Browseransichten. Bei [D014](../paedagogik/20261226_1925-methodenwechsel.md) steht die vollständige Wiederholung mit dem Modell noch aus.

Der [Architekturentwurf für den Exoscale-Pilot](../architektur/20261226_1411-pilotarchitektur.md) ordnet das Harness, den verschlüsselten Sync und die getrennten Prüfungen den LT-Kriterien zu. Die [erste Prüfung der echten API](../deployment/20261226_1534-integrationslauf.md) bestätigt drei Aktionsentscheidungen. Anbieteraufbewahrung, Sprachdialog, Geräteberechtigungen und vollständige Abnahme bleiben offen.

Für [LT-003](02_in_progress/20261220_1222-methodenkatalog.md) liegen die Prüfberichte für [M01 und M02](../paedagogik/20261226_1510-pruefbericht-m01-m02.md) sowie [M04, M08 und M10](../paedagogik/20261226_1727-pilotmethoden.md) vor. Der [zweite API-Prüflauf](../deployment/20261226_1733-pilotmethoden.md) bestätigte die erwartete Auswahl der drei Ergänzungen unter fünf fiktiv freigegebenen Methoden. Die Wirkung der Dialoge ist ungeprüft.

Für [LT-012](02_in_progress/20261222_0941-methodenfreigabe.md) sind fünf Einträge in Fassung 3 auf Exoscale eingerichtet. Der [Abgleich nach der Erweiterung](../deployment/20261226_1733-pilotmethoden.md) bestätigt die erhaltenen Freigaben für M01 und M02. Für die aktuelle Entscheidung zählt die [Verwaltung](../katalog/README.md). Der [neue Lesezugang](../dialog/freigaben.py) verbindet die persönlichen Testfreigaben aller fünf Methoden mit dem Textdialog.

**Früherer Statusabgleich vor der Erweiterung.** Die Entwürfe zu Einstieg, Sprache, Schutzantworten und Qualitätsprüfung sind als erste Aufgabe von LT-001, LT-007, LT-014 und LT-016 verknüpft. Vorarbeiten zu Reflexion, persönlichen Grenzen, Zugänglichkeit, Betrieb und Zugriffsschutz sind als Teilstände erfasst. Die [Dialogbeispiele D01–D11](../paedagogik/20261226_1539-dialogablauf.md#nachweise-für-die-abnahme) und [Methodenfälle P01–P09](../paedagogik/20261226_1510-pruefbericht-m01-m02.md#prüffälle) beschreiben Erwartungen. Für den Statusabgleich wurden vorhandene Nachweise ausgewertet. Context7 war nicht verfügbar. Es wurden keine neuen Modellaufrufe, Freigaben oder Produkttests durchgeführt.
