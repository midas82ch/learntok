# Projektkontext

LearnTok richtet sich in allen Phasen an **12- bis 20-Jährige**. Das gilt für
Anforderungen, Methodenrecherche, Prototyp, MVP, Pilot und Abnahme. Berücksichtige
Jugendliche und junge Erwachsene von Anfang an. Weise engere Altersbereiche
einzelner Studien als Grenzen der jeweiligen Befunde aus.
LearnTok verwendet in allen Projektphasen ausschliesslich Deutsch (LT-007).
Das gilt auch für Text- und Sprachdialog, Oberfläche und fiktive Prüffälle.

Der Kern von LearnTok ist die Befähigung zur Selbständigkeit in allen Lebensbereichen.
Prüfe bei jeder Anforderung, was die Lernenden dadurch künftig selbst tun können.
Berücksichtige auch Alltag, Freizeit und Beruf sowie den Zugang unabhängig von
Einkommen und verfügbarer Hilfe zu Hause.
Beziehe die Perspektiven von Jugendlichen, jungen Erwachsenen, Eltern und Lehrpersonen ein.
Arbeite mit fiktiven Beispielen. Halte vermutete Wirkungen und Beobachtungen auseinander.
Der [Anforderungsstand](requirements/README.md) trennt erledigte Entwurfsaufgaben, Teilnachweise und technische Abnahme. Für den Ablauf gilt llm-prompts/rdd.md.
Nach [LT-011.1](requirements/02_in_progress/20261222_0941-dialogsteuerung.md) genügt eine
explizite Methodenbitte für genau einen passenden, freigegebenen Vorschlag.
Bei allgemeiner Hilfebitte vor einer Methode erst nachfragen.
Eine Vorschlagsbitte leitet die Methodenauswahl ein. «Gibt es eine Methode?»
gilt als Methodenbitte. Eine offene Voraussetzung gezielt klären. Ein Ja dazu
bestätigt die Voraussetzung. Ohne vorausgehende ausdrückliche Methodenbitte
die Zustimmung zum Vorschlag separat einholen. Unbekannt und verneint
unterscheiden. Nach einer gesperrten Ausgabe das Lernziel erhalten, dabei
keine Rechte oder positiven Voraussetzungen übernehmen.
[Nachweis D014](paedagogik/20261226_1925-methodenwechsel.md)
Eine unterbrochene Sitzung bleibt ohne Zeitlimit für die berechtigte Person
fortsetzbar (LT-006.4). Keine proaktiven Erinnerungen (LT-011.4). Erst Abschluss
oder ausdrücklicher Abbruch beendet die Sitzung und löst die Löschung aus.

Konzentriere die Methodenrecherche auf bewährte, etablierte Methoden (LT-003).
Bewerte die wissenschaftlichen Belege für Zielgruppe und Lernziel und benenne
Unsicherheiten. Die Projektleitung entscheidet im Backend über jede Fassung
im Einzelfall (LT-012.2).
Für den Pilot zählen nach LT-003.4 mindestens fünf unterschiedliche aktuelle
Methoden mit persönlicher Einsatzfreigabe. Die [fünf Kandidaten](paedagogik/20261226_1727-pilotmethoden.md)
bleiben bei der Auswahl an Passung und einmalige Zustimmung gebunden.
Im [Backend für LT-012](katalog/README.md) ist jede neue Fassung zunächst gesperrt.
Test und Einsatz haben getrennte Entscheidungen. Testschreibzugriffe ausschliesslich
auf eine temporäre Datenbank richten. Für eine Empfehlung die aktuelle Fassung und
den passenden Bereich unmittelbar vor der Ausgabe prüfen.
Der [geschlossene Pilot](pilot/20261226_2031-pilotzugang.md) dient Tests mit fiktiven Fällen. Die Projektleitung vergibt einmalige Einladungen. Die interne Vorgabe für Testfälle erscheint nicht in der Oberfläche. Hinweise zum Schutz persönlicher Daten und zur Weitergabe an OpenAI bleiben zugänglich. Die Person gibt ihren eigenen Code zweimal ein. 6 bis 20 Buchstaben oder Ziffern sind zulässig, auch ausschliesslich Buchstaben oder ausschliesslich Ziffern. Vor dem Speichern auf Duplikate prüfen. Der Code bleibt als verschlüsselter Prüfwert zusammen mit dem Restkontingent in einer getrennten Datenbank erhalten. DNS ändert sie selbst. Für HTTPS die [CAA-Bindung an das Caddy-Konto](pilot/20261226_2016-https.md) und HTTP-01 beachten. Keine Einladungen, Codes oder Sitzungskennungen protokollieren. Der [Textdialog](deployment/README.md#dialogsteuerung)
liest über den Systemdienst nur Testfreigaben. Neue Fassungen bleiben ohne Prüfung
der lokalen Regeln und Wortlaute gesperrt. Die [Steuerung](dialog/steuerung.py)
lässt freien deutschen Dialog nach lokaler und separater inhaltlicher Prüfung zu.
Nur die Anwendung darf mit einmaliger Zustimmung geprüfte Methoden ausgeben.
Keine externen Zustimmungsfelder, Werkzeuge oder fachlichen Lösungen zulassen.
Der vollständige bisherige Gesprächsverlauf derselben offenen Testsitzung kann
als Daten an OpenAI gehen. Keine andere Sitzung, keine Schlüssel, Prüffälle,
verworfenen Entwürfe oder Kontrollbefehle in den Modellkontext aufnehmen.
Nach Abschluss oder Abbruch die Sitzung verwerfen.

## Aus Dialogen lernen

Ordne jede Auffälligkeit einem LT-Kriterium zu. Prüfe zuerst, ob der ermittelte
Stand, eine vorhandene Regel oder der Wortlaut die Ursache ist. Halte das
allgemeine Prinzip genau einmal in [dialogregeln.yaml](paedagogik/dialogregeln.yaml)
fest. Nutze [dialogzustaende.yaml](paedagogik/dialogzustaende.yaml) für erlaubte
Zustandswerte. Modellauftrag und Ausgabeprüfung verwenden dieselben Regeln.
Ein eigener Plan braucht einen konkreten aktuellen Beleg. Lass bei unklaren
Angaben Raum für eine passende Rückfrage. Nutze die Fallbeschreibungen nur für
Tests. Übernimm keine echten Chatverläufe und keine Einzelfälle in den Modellauftrag.
Ergänze vor der Korrektur einen fiktiven Fall mit Regelnummer, LT-Kriterium,
Erwartung und Gegenprobe wie [D012](tests/dialogfaelle/D012.yaml) und
[D013](tests/dialogfaelle/D013.yaml). Für freie Antworten gelten [allgemeine
Prüfkriterien](tests/kriterien.py) und eine Sichtung im Kontext. Erlaube
sinngleiche Varianten. Wortlautvergleiche nur für verbindliche Ausgaben.
Prüfe nach RDD-Auswahl auch frühere Fälle. [Nachweise](paedagogik/20261226_1905-freier-dialog.md)

## Prüfbetrieb

Die [Dialogtests](tests/test_dialog.py) und [Regressionstests](tests/test_dialogregeln.py) prüfen die Regeln ohne Modellnachbildung.
Der [Live-Test](tests/dialog_live.py) und [D012 und D013 über die API](tests/regression_live.py)
benötigen eine eigene Test- und Budgetauswahl. Bis zu 100 Aufrufe pro manuell
eröffneter Testsitzung sind möglich. Freier Dialog braucht zwei Aufrufe pro Antwort. Daraus folgt keine Erlaubnis für automatische Prüfläufe.
[Stand auf Exoscale](paedagogik/20261226_1905-freier-dialog.md) · Nur fiktive
Daten verwenden. Die Testkonsole hält den Stand nur während der offenen Verbindung.
Der SQLite-Katalog auf Exoscale enthält Methoden und Entscheidungen. Die Ablage
für bestätigte Strategien, Geräte, Wiederaufnahme und Betriebsdaten ist separat
zu planen ([LT-017](requirements/02_in_progress/20261222_0941-betrieb.md#datenhaltung-auf-der-exoscale-micro)).
Die [Farbpalette der Verwaltung](katalog/Gestaltung.md#rotbraune-farbpalette) nutzt
rotbraune Akzente in beiden Modi. Bei Änderungen an den Farben auch den Wechsel
mit reduzierter Bewegung und den sichtbaren Tastaturfokus prüfen.

Ab dem ersten Integrationsversuch verwendet LearnTok die echte OpenAI Responses API
mit fiktiven Fällen. Keine simulierten Modellantworten. Die Projektleitung erstellt
und hinterlegt den Schlüssel auf Exoscale und kontrolliert das API-Budget von CHF 50
pro Monat (LT-017). [Schlüsseleingabe und Prüflauf](deployment/README.md) sowie der
[Architekturentwurf](architektur/20261226_1411-pilotarchitektur.md) beschreiben den Ablauf.
Der Schlüssel bleibt ausserhalb von Quelltext, Build und Protokollen. `store: false` allein weist die
geforderte Löschung beim Anbieter nicht nach. Retention und besondere Vorgaben für
Minderjährige sind vor der Verarbeitung echter Daten von Lernenden zu klären.
