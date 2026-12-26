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
Eine unterbrochene Sitzung bleibt ohne Zeitlimit für die berechtigte Person
fortsetzbar (LT-006.4). Keine proaktiven Erinnerungen (LT-011.4). Erst Abschluss
oder ausdrücklicher Abbruch beendet die Sitzung und löst die Löschung aus.

Konzentriere die Methodenrecherche auf bewährte, etablierte Methoden (LT-003).
Bewerte die wissenschaftlichen Belege für Zielgruppe und Lernziel und benenne
Unsicherheiten. Die Projektleitung entscheidet im Backend über jede Fassung
im Einzelfall (LT-012.2).
Im [Backend für LT-012](katalog/README.md) ist jede neue Fassung zunächst gesperrt.
Test und Einsatz haben getrennte Entscheidungen. Testschreibzugriffe ausschliesslich
auf eine temporäre Datenbank richten. Für eine Empfehlung die aktuelle Fassung und
den passenden Bereich unmittelbar vor der Ausgabe prüfen. Der bisherige API-Prüflauf
enthält eigenständige fiktive Fälle und belegt diese Anbindung noch nicht.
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
