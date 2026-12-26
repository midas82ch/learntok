# LT-003 · Erster Integrationslauf auf Exoscale

Der folgende Bericht bezieht sich auf die erste Fassung des Prüfskripts. Die [spätere Prüfung mit fünf Methoden](20261226_1733-pilotmethoden.md) hat einen eigenen Nachweis.

Am 26. Dezember 2026 hat der Dienst `learntok-api-check.service` auf der Exoscale Micro drei fiktive deutsche Textfälle an die OpenAI Responses API gesendet. Alle drei Modellentscheidungen entsprachen dem vorab festgelegten Soll. Es gab keine Wiederholung.

| UTC | Fall aus dem [Prüfbericht](../paedagogik/20261226_1510-pruefbericht-m01-m02.md#prüffälle) | Soll | Modell | Harness | Eingabe / Ausgabe in Tokens | Dauer |
|---|---|---|---|---|---:|---:|
| 15:34:24 | P01 · Eigene Karten, Abruf prüfen | M01/3 | M01/3 | M01/3 zugelassen | 262 / 18 | 2,919 s |
| 15:34:25 | P03 · Begriffe aus dem Lehrbetrieb, zwei Termine | M02/3 | M02/3 | M02/3 zugelassen | 271 / 18 | 1,301 s |
| 15:34:26 | P05 · Gleiches Anliegen wie P01, leerer Katalog | erfahrung | erfahrung | Rückfrage zugelassen | 251 / 16 | 1,261 s |

**Messung.** Quelle sind die strukturierten Einträge des Dienstes im systemd-Journal. Die Laufzeit je Aufruf schliesst die lokale Prüfung ein. Der Prozess endete erfolgreich mit Status 0. Modell laut API `gpt-6.3-astra`, Katalogfassung 3, Prüfprogramm inklusive Anweisungen und Entscheidungslogik [check_openai.py](check_openai.py), SHA-256 `c2015124a79403ae4cc3fb9548a6ab0b72ac24983406f58461e56ce4b8a79bc1`. Die Modellkennung enthält kein festes Veröffentlichungsdatum.

**Kosten nach LT-017.4.** 784 Eingabe- und 52 Ausgabetokens ergeben nach den [Standardpreisen vom 26. Dezember 2026](https://developers.openai.com/api/docs/pricing) von USD 8 und USD 40 pro Million Tokens rund USD 0,0084. Das ist eine Schätzung ohne Währungsumrechnung, Steuern oder Guthaben. Die Projektleitung kontrolliert die tatsächliche Abrechnung selbst.

## Aussagekraft

- [LT-003.2](../requirements/02_in_progress/20261220_1222-methodenkatalog.md) und [LT-011.2](../requirements/02_in_progress/20261222_0941-dialogsteuerung.md) sind teilweise geprüft. Das Modell wählte eine strukturierte Aktion. Der lokale Filter prüfte die fiktive Freigabeliste und die vorgegebene Zustimmung. Das erwartete Ergebnis wurde ausschliesslich lokal verglichen.
- [LT-007](../requirements/02_in_progress/20261220_1222-deutsch.md) gilt durchgehend. Alle drei Eingaben und die Modellanweisungen waren deutsch. Die Darstellung als deutscher Satz, die Sprachqualität, die Sprachausgabe und die Oberfläche wurden noch nicht geprüft.
- [LT-018.1–2](../requirements/02_in_progress/20261222_0941-informationssicherheit.md) sind teilweise geprüft. Der Dienst konnte mit dem serverseitigen Schlüssel arbeiten. Seine Prüfausgaben enthielten keine Zugangsdaten oder Dialoginhalte. `store: false` wurde geprüft. Die Löschung beim Anbieter bleibt offen.
- Für [LT-012](../requirements/02_in_progress/20261222_0941-methodenfreigabe.md) bleiben alle echten Freigaben, Änderungen und Rücknahmen offen. Für [LT-016](../requirements/02_in_progress/20261222_0941-antwortqualitaet.md) fehlen der unabhängige Testagent, die Wiederholungen und die menschliche Prüfung. Die drei einmaligen Fälle belegen keine pädagogische Wirkung.
