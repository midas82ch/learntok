# LT-012 · Prüfprotokoll vom 26. Dezember 2026

[Anforderung und offene Abnahme](../requirements/02_in_progress/20261222_0941-methodenfreigabe.md) · [Bedienung und Betrieb](README.md) · [Erste Ansicht vor der Farbanpassung](20261226_1611-ansicht.png)

## Ziel und Änderungen

Lernende von 12 bis 20 Jahren sollen die Grundlage eines Vorschlags nachvollziehen können. Die Projektleitung kann M01 und M02 anhand der Berichte einzeln prüfen und die Freigabe je Bereich zurücknehmen. Seit diesem Arbeitsstand liegen die Fassungen und Entscheidungen getrennt in SQLite auf Exoscale. Das lokale Verwaltungsprogramm benötigt weder Lerndaten noch einen API-Schlüssel.

## Nachweise

| Kriterium | Prüfung | Ergebnis |
|---|---|---|
| LT-012.1 · Vollständigkeit | Einzelfelder entfernen, ungültige Quellen oder zusätzlichen Status mitsenden, fehlerhaften Import nach gültigem ersten Eintrag versuchen | Abgewiesen. Der letzte vollständige Stand bleibt erhalten. Unbekannte ID oder fehlende Datenbank liefert keine Empfehlung. |
| LT-012.2 · Belege | M02 im Browser, Schulstudien und Gegenbefund von Yan und Zhou, Gewichtung, Unsicherheit, erwartete Wirkung und Quellen | Bericht enthält beide Befunde und fünf Quellenlinks. Persönliche Beurteilung der Aussagekraft ist offen. Grundlage ist der [Prüfbericht aus LT-003](../paedagogik/20261226_1510-pruefbericht-m01-m02.md). |
| LT-012.2 · Berechtigung | Fiktive M99 mit positivem Befund, Rollen Agent und Gast, ungültige Herkunft, fehlender Zugang, manipulierte Verantwortlichkeit | Kein automatischer Entscheid. Unberechtigte Versuche am Katalog und an der lokalen Schnittstelle abgewiesen. |
| LT-012.2 · Version und Verlauf | Bericht, Quelle und Grenze ändern, alten Inhalt erneut einspielen, zeitgleiche Entscheidungen prüfen | Jede Änderung ergibt eine gesperrte Fassung. Gleichzeitige Anträge zum selben Stand führen zu genau einem Eintrag. Alte Fassungen bleiben lesbar. |
| LT-012.3 · Rücknahme | In einer temporären Datenbank auf M99 verweisen, freigeben, ändern, erneut freigeben und zurücknehmen | Erneutes Lesen des Verweises blockiert die alte und die zurückgezogene Fassung. Testfreigabe genügt nur für fiktive Fälle. Prüfung im laufenden Lerndialog offen. |
| LT-012.2 und LT-018.1 · Exoscale | Lokale HTTP-Anfrage über SSH an das Backend, Leserechte unter einem unberechtigten Systemkonto prüfen | HTTP 200 für die Verwaltung. M01 und M02 jeweils Fassung 3, beide Bereiche gesperrt, je null Entscheidungen. Das Testkonto konnte Programm und Datenbank nicht lesen. Das Katalogkonto konnte den OpenAI-Schlüssel nicht lesen. |

**Abgrenzung.** Alle Schreibprüfungen liefen mit temporären Datenbanken. Auf Exoscale wurden nur die Startfassungen installiert und die Zugriffe geprüft. Keine persönlichen Entscheidungen, keine Lerninhalte und keine neuen OpenAI-Aufrufe. Der [frühere API-Lauf](../deployment/20261226_1534-integrationslauf.md) prüft die Modellintegration getrennt.

## Wiederholen

Im Projektordner unter Windows mit Python 3.12 und den [Testpaketen](../tests/requirements.txt) ausführen.

```powershell
py -3 -B -m unittest -v tests.test_katalog
py -3 -m ruff check --no-cache katalog tests
py -3 -m ruff format --check --line-length 96 --no-cache katalog tests
node --check katalog/web/verwaltung.js
node --check tests/katalog.playwright.js
npm.cmd exec --yes --ignore-scripts --package=prettier@3.6.2 -- prettier --check --print-width 100 katalog/web/verwaltung.js katalog/web/stil.css katalog/web/index.html tests/katalog.playwright.js
```

Alle zwölf [Tests](../tests/test_katalog.py) bestanden. Beim ersten Start war die Registrierung der Zugriffskontrolle mit Starlette 1.3.1 inkompatibel. Nach Umstellung auf `add_middleware` liefen die Tests durch.

Für die Browserprüfung separat `py -3 -B -m tests.ansicht` starten. In Playwright die lokale Adresse `http://127.0.0.1:18731/#fiktiv` öffnen und den [Prüfablauf](../tests/katalog.playwright.js) als asynchrone Funktion mit dem Parameter `page` ausführen. Der Start über [tests/ansicht.py](../tests/ansicht.py) verwendet ausschliesslich die temporäre Datenbank. Danach den Testserver mit Strg+C beenden.

- Die HTTP-Prüfung über Playwright bestätigte 200 beim Lesen, 403 ohne Zugang oder bei fremder Herkunft, 400 bei zusätzlichem Rollenfeld und 409 für eine veraltete Fassung. Der lokale Schnittstellentest prüfte zusätzlich Umfang und Inhaltstyp.
- Die Browserprüfung bestätigte die Testfreigabe, erneutes Laden, Rücknahme und Verlauf. Der Dialog für den Einsatz mit Lernenden wurde per Escape verlassen. Der Fokus lag zunächst auf «Abbrechen» und kehrte zur auslösenden Schaltfläche zurück. Meldungen zur vorherigen Methode verschwinden beim Wechsel.
- Bei 320, 375, 768, 1024 und 1440 CSS-Pixeln im hellen und dunklen Modus keine horizontale Überbreite im geprüften Bericht. Sichtbare Schaltflächen und Auswahlfelder waren mindestens 44 × 44 CSS-Pixel gross. [Gestaltung](Gestaltung.md) anhand der certaid-Skills für Design, Weboberflächen und Textreduktion sowie der Vorgaben für mobile und barrierearme Bedienung. Screenreader, echte Mobilgeräte und vollständige Abnahme nach LT-015 stehen aus.

## Farbprüfung der Verwaltung

26. Dezember 2026, 16.17 Uhr UTC · LT-012.2 mit Blick auf LT-015.1–2. Die [helle](20261226_1617-terracotta-hell.png) und [dunkle Ansicht](20261226_1617-terracotta-dunkel.png) zeigen M02 in der lokalen Testumgebung. Die Umstellung der [Palette](Gestaltung.md#rotbraune-farbpalette) betrifft Oberfläche und Browser-Symbol. Entscheidungen, Texte und Serverstand bleiben unverändert.

Die zusätzliche Messung in Playwright umfasste je Modus 15 Elemente der Methodenansicht und des Bestätigungsdialogs. Die niedrigsten gemessenen Textkontraste lagen gerundet bei 6,25 zu 1 im hellen und 7,27 zu 1 im dunklen Modus. Der Fokusrahmen um «Abbrechen» erreichte 9,11 bzw. 9,63 zu 1. Als Massstab dienten die W3C-Kriterien für [Text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) und [Bedienelemente](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

Beim Moduswechsel überstimmte die normale Schaltflächenregel die Einstellung für reduzierte Bewegung. Nach der Korrektur ist der Farbwechsel bei dieser Einstellung unmittelbar. Der [wiederholbare Browser-Test](../tests/katalog.playwright.js) prüft jetzt zusätzlich Kontrast und Übergangsdauer für Auswahl, aktiven Reiter, Status und primäre Schaltfläche. Beide Modi und fünf Breiten sowie die Schnittstellenprüfung bestanden erneut. Die vollständige Abnahme von LT-015 bleibt offen.

## Technische Grundlage und offene Abnahme

Context7 war nicht verfügbar. Für die Schreibvorgänge sind [SQLite-Transaktionen](https://www.sqlite.org/lang_transaction.html) und für getrennte Lesezugriffe die [Python-Schnittstelle zu SQLite](https://docs.python.org/3.12/library/sqlite3.html) massgeblich. Die lokale Zugriffskontrolle verwendet [Starlette Middleware](https://starlette.dev/middleware/), die Bindung an den Arbeitsplatz [Uvicorn](https://uvicorn.dev/settings/). Der Ursprung von Schreibanfragen wird zusätzlich zur Zugangskennung geprüft, siehe [OWASP zur Herkunftsprüfung](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).

Für LT-012.2 bleiben die persönliche Beurteilung und der Nachweis im Zusammenspiel der tatsächlichen Agenten und der Lernoberfläche offen. Für LT-012.3 die vor und nach einer Rücknahme tatsächlich ausgegebenen Vorschläge in einem durchgängigen Dialog mit LT-003 und LT-011 vergleichen. Die Berechtigung ist momentan an ein einziges SSH-Konto gebunden. Die Belastbarkeit des Protokolls bei gemeinsamem oder administrativem Zugriff wurde nicht nachgewiesen.
