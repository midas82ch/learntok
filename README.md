# LearnTok

[Anforderungen, Umsetzungsstand und offene Nachweise](requirements/README.md)

[Pädagogisches Konzept](paedagogik/konzept.md) · [Methodenkatalog](paedagogik/methoden.md) · [Forschungsgrundlage](paedagogik/evidenz.md)

[Exoscale-Deployment](deployment/README.md) · [Erster Integrationslauf mit der OpenAI-API](deployment/20261226_1534-integrationslauf.md)

**Freier Dialog** · LearnTok formuliert Antworten auf Deutsch mit dem bisherigen Gespräch derselben Testsitzung. Lernmethoden kommen aus dem freigegebenen Katalog. [Regeln](paedagogik/dialogregeln.yaml) · [Prüfkriterien und Beispieldialog](paedagogik/20261226_1905-freier-dialog.md) · [Ansicht im Browser](paedagogik/20261226_1904-D013.png) · [Übergang zur Methode](paedagogik/20261226_1925-methodenwechsel.md)

**Geschlossener Pilot** · [Lernraum öffnen](https://learntok.ma-pi.ch/) · [Einladung und eigener Code](pilot/20261226_2031-pilotzugang.md) · [Vorschau](pilot/20261226_2043-code.png). Die Projektleitung erstellt Einladungen über [Webzugang.cmd](Webzugang.cmd).

**Textdialog auf Exoscale** · [Dialog.cmd](Dialog.cmd) öffnet den geschützten Test für die Projektleitung. Nur fiktive Fälle verwenden. [Anleitung](deployment/README.md#dialogsteuerung) · [23 geprüfte Schritte mit allen fünf Methoden](deployment/20261226_1751-dialogsteuerung.md)

**Stand der Umsetzung** · Die folgenden Abschnitte beschreiben das Zielbild. Im geschlossenen Pilot bleiben Code und Restkontingent beim Gerätewechsel erhalten. Eine neue Anmeldung startet einen leeren Dialog. Der Gastzugang, die dauerhafte Fortsetzung nach einer Unterbrechung, das persönliche Lerngedächtnis und die installierbare PWA sind noch offen. Die [Anforderungsübersicht](requirements/README.md) nennt die Nachweise und ausstehenden Prüfungen.

## Leitprinzip

**Der Kern von LearnTok ist die Befähigung zur Selbständigkeit.**

Das gilt für alle Lebensbereiche. In der Schule, in der Ausbildung, im Beruf,
in der Freizeit und im Alltag sollen Menschen eigene Ziele setzen, ihren Weg
wählen, aus Erfahrungen lernen und bei Bedarf gezielt Hilfe holen können.

Bei jeder Produktentscheidung fragen wir uns, was die Lernenden danach
eigenständig tun können.

## Ziel

Auch Menschen mit geringem oder ohne Einkommen sollen Lernunterstützung erhalten.
Der Zugang soll unabhängig von Organisationen sein und keine finanziellen Verpflichtungen mit sich bringen.

## Erfolg aus Sicht der Lernenden

Das Ziel nach einem halben Jahr ist, dass Lernende diesen Satz aus eigener Erfahrung sagen können.

> «Ich brauche LearnTok nicht mehr, weil ich meine eigene Lernstrategie gefunden habe.»

Das zeigt sich zum Beispiel, wenn sie bei einer neuen Aufgabe selbst eine
Strategie wählen, sie bei Bedarf anpassen oder gezielt um Hilfe bitten.

## Wirkungshypothese

Wenn Menschen lernen, wie sie selbständig lernen können, könnte der Bildungsstand
der Bevölkerung steigen. Wie sich der Beitrag von LearnTok dazu messen lässt, ist offen.

## Lernen lernen an selbst gewählten Inhalten

Die Lernenden bestimmen selbst, woran sie üben. Sie können eine Hausaufgabe
mitbringen oder sich zum Beispiel vornehmen, ein Musikstück einzustudieren.
Der Lernpartner hilft ihnen, eine Strategie auszuprobieren und selbst zu
beurteilen, ob sie ihrem Ziel näherkommen.

## Zielgruppe

Die Zielgruppe von LearnTok sind **12- bis 20-Jährige**. Das gilt für das gesamte
Vorhaben einschliesslich Prototyp, MVP, Pilot und Abnahme.
Wir berücksichtigen Lernanliegen aus Schule, Lehre, Studium, Beruf, Freizeit und Alltag.

Offen ist, welche Fähigkeiten die Lernenden für die selbständige Nutzung brauchen.

## Plattform

LearnTok startet als installierbare Web-App (PWA). Die Lernbegleitung ist
direkt im Browser nutzbar (LT-002). Eine native App kommt später bei Bedarf
infrage.

## Zugang und Gerätewechsel

Lernende können sofort anonym und ohne Registrierung eine ganze Lerneinheit
abschliessen (LT-002). LearnTok speichert ausdrücklich bestätigte Erinnerungen
zu Lernstrategien standardmässig nur auf dem Gerät. Bereits im MVP können
Lernende diese Einträge über einen pseudonymen Identifikator ohne Benutzerkonto
zwischen Geräten und Plattformen synchronisieren (LT-009).

## Erster Kontakt

Die Lernenden starten direkt mit ihrem aktuellen Lernanliegen.
Der Lernpartner fragt im Gespräch nach bisherigen Erfahrungen, soweit
sie für dieses Anliegen hilfreich sind.

## Pädagogische Wissensgrundlage

Für den Methodenkatalog suchen wir gezielt nach bewährten, etablierten Lernmethoden.
Ein KI-Agent bewertet die wissenschaftlichen Belege für die jeweilige Zielgruppe und
das Lernziel. Er hält fest, welche Fragen offenbleiben. Die Projektleitung entscheidet
im Backend über die Freigabe jeder Fassung.

Für den Pilot sollen mindestens fünf unterschiedliche Methoden verfügbar sein.
[Stand der fünf Methoden und ihrer Freigaben](paedagogik/20261226_1727-pilotmethoden.md)

Die [Methodenverwaltung](katalog/README.md) ist auf diesem
Arbeitsplatz über [Methodenkatalog.cmd](Methodenkatalog.cmd) erreichbar.
Das Backend auf Exoscale trennt Freigaben für fiktive Fälle und für den Einsatz
mit Lernenden. Vorschau im [hellen Modus](katalog/20261226_1733-pilot-hell.png) und
im [dunklen Modus](katalog/20261226_1733-pilot-dunkel.png).

Der Lernpartner bezieht sein Wissen über Lernstrategien ausschliesslich aus
einem kuratierten, wissenschaftlich fundierten Methodenkatalog. Jede Empfehlung
muss auf einen freigegebenen Eintrag mit wissenschaftlicher Quelle zurückgehen.
Fehlt eine passende Methode, gibt der Lernpartner keine Methodenempfehlung ab.

## Rolle des Lerncoaches

Der Coach verhält sich wie ein Peer, also ein gleichwertiger Lernpartner.
Auch die Gestaltung und Bedienung der App sollen sich für die Lernenden
wie ein Gespräch auf Augenhöhe anfühlen.
Um passende Lernstrategien zu finden, stellt er zu Beginn gezielte Fragen.
Die Lernenden beschreiben, was sie erreichen möchten und was ihnen bisher
geholfen hat. Ihre Antworten geben die Richtung für Vorschläge des Coaches vor.
Eine ausdrückliche Bitte um eine Lernmethode genügt für genau einen passenden,
freigegebenen Vorschlag. Bei «Hilf mir» fragt der Peer erst nach.
Die Lernenden entscheiden selbst, was sie ausprobieren möchten.
Der Umgang bleibt in jeder Situation auf Augenhöhe.

[Dialogablauf und Beispiele](paedagogik/20261226_1539-dialogablauf.md)

Der Coach reagiert im laufenden Gespräch auf das Anliegen und passt
seine Unterstützung dem Lernfortschritt an.
Wenn die Lernenden selbständiger werden, kann er seine Hilfe schrittweise reduzieren.

Ausserhalb des Dialogs verschickt LearnTok keine Erinnerungen an Lernvorhaben,
Übungstermine oder unterbrochene Sitzungen. Die Lernenden entscheiden selbst,
wann sie zurückkehren.

## Fehlende Motivation

Wenn die Motivation fehlt, erkundet der Lernpartner zuerst gemeinsam mit den
Lernenden, was ihnen das Lernen gerade schwer macht. Mit der Zeit sollen
sie solche Hindernisse selbst erkennen und einen passenden nächsten Schritt
wählen können.

## Kommunikation

Das MVP unterstützt Text und Sprachdialog. Fotos und Dokumente bleiben optional.

### Deutsch als einzige Sprache (LT-007)

LearnTok verwendet durchgehend Deutsch für die Bedienung, den Textdialog und
die gesprochene Lernbegleitung. Die Sprache des Lernmaterials ändert daran
nichts. Das gilt vom ersten Prototyp bis zum Pilot und für den weiteren Betrieb.

## Grenzen der Unterstützung

Auch bei Fachfragen begleitet der Lernpartner ausschliesslich die Lernstrategie.
Er gibt keine fachlichen Hinweise, Lösungswege oder Ergebnisse vor.
Bei Frust erkennt er die Schwierigkeit an und bietet einen überschaubaren
nächsten Schritt an, etwa die unklare Stelle im Auftrag zu markieren.

Bleiben Lernende nach mehreren Versuchen fachlich stecken, hilft der Lernpartner
ihnen, eine konkrete Frage an eine Lehrperson oder an jemanden aus der Klasse
zu formulieren. Die Frage beschreibt den bisherigen Versuch und die offene Stelle.

## Abschluss jeder Lerneinheit

Der Lernpartner lädt situativ zu einer kurzen, freiwilligen Reflexion ein.
Er fragt zum Beispiel, was geholfen hat, was schwierig war oder was die
Lernenden beim nächsten Mal anders machen möchten.

## Langfristiger Lernfortschritt

Eine gelegentliche Frage zur Entwicklung über mehrere Lerneinheiten hinweg
hat geringe Priorität. Sie kann Teil der Abschlussreflexion sein, etwa
«Was fällt dir beim Lernen heute leichter als vor ein paar Wochen?»

## Gedächtnis des Lernpartners

Der Lernpartner merkt sich über Sitzungen hinweg ausschliesslich, welche
Lernstrategien die Lernenden ausprobiert haben und wie hilfreich diese für sie
waren. In späteren Sitzungen greift er diese Erfahrungen wieder auf.

Vor jeder dauerhaften Speicherung zeigt der Lernpartner den genauen Wortlaut
der vorgeschlagenen Erinnerung. Nur wenn die Lernenden diesen einzelnen
Eintrag ausdrücklich bestätigen, übernimmt er ihn in sein Gedächtnis.
Bei Ablehnung oder ausbleibender Antwort speichert er den Vorschlag nicht.

Das zentrale Lernziel bleibt «Lernen lernen». Wenn Lernende die Vorschläge
der KI mit ihrer eigenen Erfahrung abgleichen, kann sich als Nebeneffekt
ihre KI-Kompetenz entwickeln.

Sie können jederzeit alle gespeicherten Einträge in verständlicher Sprache einsehen.

### Lerngedächtnis und Löschung am Sitzungsende (LT-005, LT-006)

Eine unterbrochene Sitzung kann die berechtigte Person jederzeit am letzten
gültigen Stand fortsetzen. Auch nach dem Schliessen der App läuft keine Frist.

Bei einem regulären Abschluss prüfen die Lernenden mit dem Lernpartner, was sie
festhalten möchten. Ein Eintrag beschreibt die Strategie, die Bedingungen
und die eigene Einschätzung ihrer Wirkung. Jede Änderung erfordert eine
einzelne Bestätigung.

Nach Abschluss oder ausdrücklichem Abbruch löscht LearnTok den gesamten Gesprächsverlauf und alle hochgeladenen
Dateien der Sitzung, auch wenn niemand einen Eintrag bestätigt hat.
Für spätere Sitzungen bleiben nur bestätigte Strategieeinträge erhalten.

## Eltern und Lehrpersonen

Eltern und Lehrpersonen erhalten keinen eigenen Zugang zur Lernbegleitung.
Die Lernenden entscheiden selbst, ob und welche einzelnen Erkenntnisse sie
ausserhalb der App mit ihnen teilen. LearnTok bietet dafür keine integrierte
Freigabefunktion.

## Erster Anwendungsfall (LT-001)

Wie finden Lernende bei den Hausaufgaben selbst einen Einstieg, wenn zu Hause
gerade niemand helfen kann? LearnTok soll kostenlose Lernbegleitung ermöglichen.

## Arbeiten mit Codex

Schreibe im Projektchat `RDD list` für den Überblick oder
`RDD review hausaufgaben-einstieg` für die erste Anforderung.
Das sind Anweisungen an den Assistenten. Der Ablauf ist in [AGENTS.md](AGENTS.md) hinterlegt.

Quelle des [Originalprompts](llm-prompts/rdd.md) ist
[ccl-abacus/requirement-driven-development](https://github.com/ccl-abacus/requirement-driven-development).
Git-Blob: `d470d7626cb9dd748271060c720adf6f2a007c1a`.
