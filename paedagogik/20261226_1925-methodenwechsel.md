# D014 · Vom Gespräch zur Methode

26. Dezember 2026, 19:25 UTC · Exoscale · fiktive deutsche Testfälle für die Projektleitung

## Entscheidung

Bei einer Bitte um einen Lernvorschlag soll der Lernpartner die vorhandenen Angaben zum Anliegen nutzen. Im [Beispiel](../tests/dialogfaelle/D014.yaml) ging es darum, eine Mathematikaufgabe nach dem Lesen von Erklärungen selbst lösen zu können. Der Lernpartner fragte wiederholt nach eigenen Ideen. Die Auswahl erkannte typische Bitten zu selten und prüfte Voraussetzungen weitgehend nur am letzten Satz.

Die [Regel DR-022](dialogregeln.yaml) unterscheidet die Bitte um einen Vorschlag von der Zustimmung zu einer Methode. «Was würdest du vorschlagen?» leitet die Prüfung ein. «Gibt es eine Methode?» gilt als ausdrückliche Bitte um genau einen Vorschlag. Bei einer allgemeinen Hilfebitte gilt die bisherige Zustimmungsregel.

| Lage | Verhalten |
|---|---|
| Geeignete Methode, Voraussetzungen und Zustimmung vorhanden | Aktuelle Freigabe erneut prüfen und einen konkreten Impuls geben. |
| Voraussetzung offen | Eine zur freigegebenen Fassung gehörende Frage stellen. Eine unbeantwortete Frage bleibt offen. |
| Unmittelbare Bestätigung | Bei vorheriger Methodenbitte den Impuls geben. Sonst erst um Zustimmung bitten. |
| Fehlender Abgleich, leere Auswahl oder Widerruf | Keine Methode erfinden. Raum für eigene Erfahrungen lassen. |
| Wechsel des Anliegens, Unterbrechung oder Rücknahme | Frühere Zustimmung und ausstehende Bestätigung verwerfen. |

[LT-003.2–3](../requirements/02_in_progress/20261220_1222-methodenkatalog.md) · Für M04/3 «Zusammenhänge selbst erklären» genügt das Lesen einer Erklärung allein nicht. Erforderlich sind ein bearbeitetes Beispiel und eine verlässliche Vergleichsmöglichkeit. Nach Bestätigung wählt die Person zwei Schritte, erklärt ihren Zusammenhang selbst und vergleicht mit der Vorlage. LearnTok gibt weder eine Formel noch eine Bewertung. Keine Katalogfassung und keine persönliche Freigabe wurde verändert.

[LT-011.1–3](../requirements/02_in_progress/20261222_0941-dialogsteuerung.md) · Die [Steuerung](../dialog/steuerung.py) bindet die offene Frage an die aktuelle Fassung und Entscheidnummer. Eine gesperrte Ausgabe lässt das erkannte Lernziel bestehen. Positive Voraussetzungen und Erlaubnisse werden dabei verworfen. Die [lokale Prüfung](../dialog/regeln.py) und der [Gesprächsstand](../dialog/zustand.py) begrenzen die an das Modell übermittelten Optionen. Schutz und fachliche Grenzen bleiben vorrangig.

## Prüfverlauf

[LT-016.1–3](../requirements/02_in_progress/20261222_0941-antwortqualitaet.md) · [Lokale Tests](../tests/test_methodenwechsel.py) · [Prüfläufe mit der echten API](../tests/methodenwechsel_live.py)

| Prüfung | API-Aufrufe | Beobachtung |
|---|---:|---|
| D014 in voller Länge auf der ersten Version | 11 | Fehlgeschlagen. Ein gesperrter Antwortentwurf nach dem Lesen der Erklärungen unterbrach die Weitergabe des Lernziels. Die Vorschlagsbitte führte zu weiteren allgemeinen Fragen. Die letzten beiden Schritte erreichten wegen des Testlimits das erwartete Ergebnis nicht. Die Übernahme des Lernziels wurde korrigiert und mit gesperrten Ausgaben geprüft. |
| Gegenproben auf der ersten Version | 8 | 12 von 12 Schritten im Soll. Alle fünf Methoden, Zustimmung, Fachgrenze, fehlende Voraussetzung und direkter Einstieg bei belegter Passung. |
| [Verkürzter Playwright-Lauf](20261226_1923-D014.png) nach der ersten Korrektur | 3 | Beim Mathebeispiel folgte auf die Methodenfrage die gezielte Frage nach einem durchgearbeiteten Beispiel mit Musterlösung. Auf «Ja» folgte M04/3. Der Zähler ging von 5 auf 3, dann auf 2 und blieb bei 2. |
| Erneute Vorschlagsbitte in der Konsole | 2 | Der erste Übergang gelang. Beim erneuten Wunsch mit zusätzlicher Themenangabe ordnete das Modell die unbeantwortete Voraussetzung als fehlende Passung ein. Diese Auswahl wurde danach für offene Voraussetzungen ausgeschlossen. |

Gesamt 24 von 24 genehmigten Aufrufen mit `gpt-6.3-astra`. Für die 21 Konsolenaufrufe wurden 20’047 Eingabe- und 500 Ausgabetokens erfasst. Die Weboberfläche liefert keine Tokenzahlen. Keine zusätzlichen Modellaufrufe nach der letzten Korrektur.

**Aktiver Stand.** 63 lokale Tests bestanden. Ruff und Prettier wurden ausgeführt. Auf Exoscale wurden die zulässigen Aktionen vor und nach Aktivierung für eine gesperrte Antwort, eine wiederholte Bitte und eine verneinte Voraussetzung geprüft. Alle sieben geänderten Dateien stimmten per SHA-256 mit dem getesteten Stand überein. Webdienst und Freigabezugriff aktiv. Context7 war nicht verfügbar. Grundlage waren die vorhandenen Methodenprofile und die bestehende Schnittstelle.

**Offen.** Den vollständigen Verlauf und die wiederholte Bitte nach der letzten Korrektur mit echter API erneut prüfen. Der kürzere Browserlauf belegt den Übergang nach einer ausdrücklichen Methodenfrage. Die unabhängige Prüfung und menschliche Sichtung nach LT-016 stehen aus.
