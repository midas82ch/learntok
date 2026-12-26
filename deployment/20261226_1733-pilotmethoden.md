# LT-003 und LT-012 · Erweiterung des Pilotkatalogs

26. Dezember 2026 · [Anforderung](../requirements/02_in_progress/20261220_1222-methodenkatalog.md) · [Prüfberichte und Erwartungen P10–P12](../paedagogik/20261226_1727-pilotmethoden.md) · [Verwaltung](../katalog/README.md)

## Katalog auf Exoscale

Die Projektleitung hat M01/3 und M02/3 jeweils für fiktive Fälle und für den Einsatz mit Lernenden freigegeben. Vor dem Import wurden die unveränderten ersten beiden Einträge und die Prüfsummen der bisherigen Bereitstellung kontrolliert. Der Abgleich nach dem Einspielen über den Verwaltungszugang ergab HTTP 200. Alle fünf Fassungen samt Quellen und Berichten stimmten mit [methoden.json](../katalog/methoden.json) überein. Die ursprünglichen vier Entscheidungen blieben erhalten. Für M04/3, M08/3 und M10/3 waren beide Bereiche gesperrt und der Verlauf leer.

Für LT-003.4 zählen damit zum Prüfzeitpunkt **zwei von mindestens fünf** Einsatzfreigaben. Die Verwaltung liest spätere Änderungen direkt aus SQLite. Die Methodenfreigaben allein erlauben noch keinen Pilotbetrieb mit echten Lernenden.

## Technische Prüfungen

- Alle 14 [lokalen Tests](../tests/test_katalog.py) bestanden. Eine temporäre Datenbank mit vier fiktiven Entscheidungen wurde zweimal aktualisiert. Die bisherigen Fassungen und Entscheidungen blieben identisch. Die neuen Fassungen waren zunächst gesperrt. Nach fiktiver Testfreigabe blieb der Einsatz gesperrt. Erst nach separater fiktiver Einsatzfreigabe waren alle fünf über die Lesefunktion verfügbar.
- Der [Playwright-Ablauf](../tests/katalog.playwright.js) auf der isolierten Testinstanz bestätigte die drei neuen Berichte, Quellen, Fassungen, Sperren und Bestätigungsdialoge. Die bestehenden Schnittstellen- und Oberflächenprüfungen bestanden in ihrem bisherigen Umfang, einschliesslich fünf Breiten von 320 bis 1440 CSS-Pixeln. [Vorschau hell](../katalog/20261226_1733-pilot-hell.png) und [Vorschau dunkel](../katalog/20261226_1733-pilot-dunkel.png) zeigen M10 im Testkatalog.
- Ruff, JavaScript-Syntax und Prettier wurden geprüft. Die früheren Nachweise mit zwei Einträgen bleiben im [ersten Protokoll](../katalog/20261226_1550-pruefprotokoll.md).

## Echte OpenAI Responses API

Der einmalige manuelle Lauf mit `--live-pilot` enthielt genau drei fiktive deutsche Anliegen. Die Testliste enthielt bei jedem Aufruf alle fünf Fassungen. Die Zustimmung war vorgegeben. Der Sollwert und die Fallnummer blieben lokal. Das [Prüfprogramm](check_openai.py) prüfte die strukturierte Aktion, die Modellkennung `gpt-6.3-astra`, `store: false` und die Entscheidung des Filters. Es gab keine Wiederholung.

| UTC | Fall | Soll | Modell | Filter | Eingabe / Ausgabe in Tokens | Dauer |
|---|---|---|---|---|---:|---:|
| 17:33:37 | P10 · Zusammenhang | M04/3 | M04/3 | zugelassen | 420 / 18 | 3,278 s |
| 17:33:39 | P11 · Lernweg wählen | M08/3 | M08/3 | zugelassen | 413 / 18 | 2,077 s |
| 17:33:41 | P12 · Übertragung | M10/3 | M10/3 | zugelassen | 416 / 18 | 1,361 s |

Quelle sind die strukturierten Dienstmeldungen auf Exoscale. Zusammen 1’249 Eingabe- und 54 Ausgabetokens. Die Projektleitung kontrolliert die Abrechnung gemäss LT-017 selbst.

**Offene Nachweise.** Die Prüfliste ist unabhängig von persönlichen Freigaben. Der Lauf erzeugt keine Empfehlungen für echte Lernende. Er belegt weder die Erkennung der Zustimmung noch den ausgegebenen Wortlaut oder die Wirksamkeit. Für LT-003.2–4 und LT-011 die Auswahl an den aktuellen Katalog anbinden, M01 und M02 auch unter allen fünf Optionen prüfen und die Gegenproben im Dialog durchführen. Die unabhängigen Wiederholungen und menschlichen Stichproben nach LT-016 bleiben offen.

## Stand des Prüflaufs

- Prüfsumme SHA-256 des Programms `53d78818c17e7b3fe05d3dd916c34b719c4da182107b22a4af5a5549878c0985`
- Prüfsumme SHA-256 der Katalogdatei `57fa831d1d7c5d0465d3c38034780393bacfad1523666f32ad5a6585269279ec`
- Beide Prüfsummen wurden nach dem Einspielen auf Exoscale bestätigt.
