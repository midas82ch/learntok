# LearnTok auf Exoscale

Der [erste Integrationslauf](20261226_1534-integrationslauf.md) prüft die Aktionswahl mit der echten [OpenAI Responses API](https://developers.openai.com/api/docs/quickstart). Der Prüfdienst öffnet keinen Netzwerkport. Seine einzige externe Anfrageart ist ein Aufruf von `https://api.openai.com/v1/responses` mit fiktiven deutschen Textfällen. Der [Webzugang](../pilot/20261226_2031-pilotzugang.md) ist getrennt eingerichtet. Die [öffentliche Domain](../pilot/20261226_2016-https.md) ist mit gültigem Zertifikat eingerichtet. Die PWA steht aus.

## Dialogsteuerung

**Für die Projektleitung und ausschliesslich für fiktive Fälle.** Auf diesem Arbeitsplatz [Dialog.cmd](../Dialog.cmd) doppelklicken. Alternativ im Projektordner `py -3 -B -m dialog` starten. Es gelten die [SSH-Voraussetzungen der Verwaltung](../katalog/README.md#zugang). Der Textdialog benötigt lokal Python 3.12, OpenSSH und [PyYAML](../dialog/requirements.txt) aus `py -3 -m pip install -r dialog/requirements.txt`. Die bestehende SSH-Verbindung pro Sitzung transportiert die Eingaben und die vollständig geprüften Antworten. Es gibt keinen öffentlichen Dialogport.

1. Restbudget prüfen. Pro Start 1 bis 100 kostenpflichtige Modellanfragen zulassen. Eine leere Eingabe beendet den Start. Das ist ein Sitzungsrahmen für den Test. Die CHF 50 pro Monat kontrolliert die Projektleitung weiterhin selbst.
2. Etwa «Ich kenne die Wörter beim Lesen. Wie merke ich mit meinen eigenen Karten, welche ich aus dem Kopf weiss?» eingeben. Nach der Rückfrage mit «Ja» oder «Nein» entscheiden. Als direkte Bitte eignet sich «Ich möchte die Begriffe bis nächste Woche behalten. Montag und Donnerstag habe ich Zeit. Zeig mir bitte eine Lernmethode dafür.»
3. Mit `/pause` unterbrechen und mit `/fortsetzen` zurückkehren. `/verwerfen` verwirft ein offenes Angebot. `/beenden` und `/abbrechen` schliessen die Sitzung. Die Konsole wartet bei einer laufenden Anfrage auf die Antwort. Die Schnittstelle kann auch während einer Anfrage unterbrechen und verspätete Antworten verwerfen. Ohne Verbindung bleibt der Stand in dieser Testfassung nicht erhalten. Es gibt keine Erinnerungen.

### Steuerung und Leserechte

Der [Starter](learntok-dialog) richtet für jede Sitzung einen Prozess als `learntok-dialog` ein. Er erhält den Schlüssel über systemd. Der [lokale Socket](learntok-freigaben.socket) ist nur für dieses Konto und die Systemadministration zugänglich. Der [Lesedienst](learntok-freigaben@.service) verarbeitet keine Eingabebefehle und hat ein schreibgeschütztes Dateisystem sowie keinen externen Netzwerkzugriff. Er gibt nur Kennung, Fassung und letzte gültige Entscheidnummer des Bereichs **Fiktive Fälle** zurück. Bei einem neuen Katalogstand bleiben unbekannte Fassungen gesperrt, bis Regeln und Wortlaut für die neue Fassung geprüft und installiert sind.

Der [Dienst](../dialog/dienst.py) akzeptiert je Zeile ein JSON-Objekt. Zum Start einmalig `{"fiktive_aufrufe":0}` bis `{"fiktive_aufrufe":100}`, danach `{"text":"Hilf mir."}` oder `{"befehl":"beenden"}`. Eine Nachricht hat maximal 1’200 druckbare Zeichen. Jeder kostenpflichtige Versuch verbraucht vor dem Aufruf einen Platz. Es gibt keine automatische Wiederholung. Das Modell erhält die aktuelle Eingabe, den bisherigen Gesprächsverlauf dieser Sitzung, die vorherige Aktionsart, die [abgeleiteten Merkmale](../paedagogik/dialogzustaende.yaml) und die aktuell erlaubten Kennungen. Für eine freie Antwort wird derselbe Kontext mit dem Entwurf in einem weiteren Aufruf geprüft. Beide Aufrufe zählen einzeln. Die Obergrenze von 100 erlaubt beispielsweise 50 vollständig frei formulierte Antworten. Bei einem einzigen verbleibenden Aufruf kann ein Entwurf entstehen, der wegen fehlender Prüfung verworfen wird. Die [Regeln](../paedagogik/dialogregeln.yaml) bestimmen den Modellauftrag und begrenzen die Ausgabe. [Strukturierte Ausgaben](https://developers.openai.com/api/docs/guides/structured-outputs) begrenzen den Vorschlag. Ablehnung, unvollständige Ausgabe, zusätzliche Felder oder unerwartete Aktionen sperren den Vorschlag. Der Client zeigt nur den geprüften deutschen Text. Technische Prüfdaten wie Tokenzahlen sind nur über die geschützte Schnittstelle verfügbar.

### Installation der Dialogsteuerung

Auf der Micro bereits ausgeführt. Auf Ubuntu wird `python3-yaml` für den Systeminterpreter benötigt. [Katalog](../katalog/README.md#installation-und-aktualisierung-auf-exoscale) und Schlüssel müssen eingerichtet sein. Die folgenden Dateien über SSH in ein privates Verzeichnis übertragen, dort flach unter ihren Dateinamen ablegen und die lokalen und entfernten SHA-256-Prüfsummen vergleichen.

- Aus `dialog/` die Dateien `__init__.py`, `dienst.py`, `freigaben.py`, `freitext.py`, `limit.py`, `modell.py`, `regeln.py`, `steuerung.py`, `wissen.py` und `zustand.py`.
- Aus `paedagogik/` die Dateien `dialogregeln.yaml` und `dialogzustaende.yaml`. Die Testfälle bleiben lokal.
- Aus `katalog/` die Dateien `catalog.py` und `methoden.json`.
- Aus `deployment/` die Dateien `check_openai.py`, `dialogdienst.py`, `learntok-freigaben.socket`, `learntok-freigaben@.service`, `learntok-dialog` und [install_dialog.sh](install_dialog.sh).

Im Übertragungsverzeichnis `sudo -n sh install_dialog.sh` ausführen. Das Skript installiert den Dialog getrennt von der Verwaltung und dem früheren manuellen Prüfdienst. Es ändert keine Freigaben und startet keinen API-Aufruf. Bei Änderungen der Steuerung eine neue Testsitzung starten. Beim [Webzugang](../pilot/20261226_2031-pilotzugang.md#betrieb-und-daten) die Webdateien und die Diensteinheit gemeinsam aktualisieren, den separaten Schlüssel vor dem ersten Start einrichten, systemd neu laden und `learntok-web.service` neu starten. Dabei enden offene Webtestsitzungen. Auch der separate manuelle API-Prüfdienst lädt die installierten Regeln aus dem Dialogdienst.

### Prüfungen

- Lokal im Projektordner nach Testauswahl `py -3 -B -m unittest discover -s tests -t .`. Die Katalogtests benötigen die Pakete aus [tests/requirements.txt](../tests/requirements.txt). Alle Schreibtests nutzen temporäre Daten.
- Der [Prüflauf mit 23 Schritten](../paedagogik/20261226_1905-freier-dialog.md) verwendet fünf persönlich freigegebene Testfassungen. Nur nach erneuter Test- und Budgetentscheidung `py -3 -B -m tests.dialog_live --fuenfzehn-fiktive-aufrufe` ausführen. Der Lauf begrenzt den Verbrauch auf 15 echte Anfragen einschliesslich der Freitextprüfung.
- [Freie Antworten](../tests/kriterien.py) nach gesonderter Testauswahl mit `py -3 -B -m tests.regression_live --d012-acht-aufrufe` oder `py -3 -B -m tests.regression_live --d013-sechs-aufrufe` prüfen. Die Obergrenzen sind acht bzw. sechs echte Aufrufe. Der gewählte Satz kann wechseln. Die fachliche Sichtung bleibt erforderlich.

- [D014 und die Gegenproben](../paedagogik/20261226_1925-methodenwechsel.md) nur nach eigener Testauswahl ausführen. `py -3 -B -m tests.methodenwechsel_live --d014-elf-aufrufe` begrenzt den vollständigen Verlauf auf elf Aufrufe. `py -3 -B -m tests.methodenwechsel_live --acht-gegenproben` lässt acht für den Vergleich zu. Die lokale Bestätigung einer bereits geprüften Voraussetzung oder Zustimmung kostet keinen weiteren Aufruf.

## Schlüssel hinterlegen oder wechseln

Die Projektleitung erstellt den Projektschlüssel selbst. In einer interaktiven SSH-Sitzung auf der LearnTok-Instanz folgenden Befehl ausführen.

```sh
sudo /usr/local/sbin/learntok-set-openai-key
```

Erst in die verdeckte Eingabe den Schlüssel einfügen. Der [Helfer](set_openai_key.py) speichert ihn als Datei `/etc/learntok/openai_api_key` mit Modus 0600 im Verzeichnis `/etc/learntok` mit Modus 0700. Beide gehören root. Die Datei enthält nur den Schlüssel im Klartext. Sie gehört weder in ein Abbild der App noch in Quelltext, Protokolle oder ungeschützte Sicherungen. Der Befehl startet keinen API-Aufruf.

Der [Prüfdienst](learntok-api-check.service) erhält den Schlüssel beim Start über [systemd LoadCredential](https://systemd.io/CREDENTIALS/). Die [Zusatzkonfiguration](10-openai.conf) für den zukünftigen Dienst `learntok.service` ist unter `/etc/systemd/system/learntok.service.d/10-openai.conf` hinterlegt. Das Backend muss die Datei `openai_api_key` im Verzeichnis `$CREDENTIALS_DIRECTORY` lesen. Bei einem Wechsel übernehmen bereits laufende Dienste den neuen Schlüssel erst nach einem Neustart. Den alten Schlüssel nach erfolgreicher Umstellung beim Anbieter widerrufen.

## Manueller Integrationslauf

Die Projektleitung kontrolliert die CHF 50 pro Monat für die API selbst. Vor einem Start das Restbudget und den gewünschten Testumfang gemäss [RDD](../llm-prompts/rdd.md) klären. Der folgende Start ist kostenpflichtig. Das Skript beendet sich beim ersten Fehler. Maximal drei Anfragen mit je höchstens 3072 Byte Anfragedaten und 768 Ausgabetokens sind vorgesehen. Es gibt keinen automatischen Start, keine Wiederholung und keinen Modellwechsel.

```sh
sudo systemctl start learntok-api-check.service
sudo journalctl -u learntok-api-check.service --utc --no-pager -n 10
```

Erfolg erfordert eine abgeschlossene Antwort mit der erwarteten Modellkennung, dem bestätigten Parameter `store: false`, plausiblen Nutzungsdaten und genau einer zulässigen Aktion. Eine Sperre gilt als Fehlschlag. Die [strukturierten Ausgaben](https://developers.openai.com/api/docs/guides/structured-outputs) begrenzen die Form. Die fachliche Passung wird bei diesen festgelegten Beispielen am Sollwert geprüft. Es gibt keine Eingabe für echte Lerndaten. Eine systemweite Budgetreservierung nach LT-017.2 und die Prüfung der [Aufbewahrung beim Anbieter](https://developers.openai.com/api/docs/guides/your-data) bleiben offen.

### Auswahl aus fünf Methoden prüfen

Der reguläre Prüfdienst führt mit `--live` die Fälle P01, P03 und P05 aus. Für [P10 bis P12](20261226_1733-pilotmethoden.md) gibt es einen separaten Aufruf mit `--live-pilot`. Er verwendet fünf feste Testfreigaben und greift weder lesend noch schreibend auf die persönlichen Freigaben zu. Er prüft nur die Methodenauswahl. Jeder Start löst bis zu drei kostenpflichtige Anfragen aus. Nur nach einer eigenen Testauswahl und Budgetprüfung starten.

```sh
sudo -n systemd-run --quiet --wait --collect --unit=learntok-api-pilot-$(date -u +%Y%m%d-%H%M%S) --service-type=oneshot \
  -p DynamicUser=yes \
  -p LoadCredential=openai_api_key:/etc/learntok/openai_api_key \
  -p Restart=no \
  -p TimeoutStartSec=120 \
  -p NoNewPrivileges=yes \
  -p ProtectHome=yes \
  -p ProtectSystem=strict \
  -p PrivateTmp=yes \
  -p PrivateDevices=yes \
  -p 'RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6' \
  -p UMask=0077 \
  -p LimitCORE=0 \
  -p MemoryMax=80M \
  /usr/bin/python3 -I -B /usr/local/lib/learntok/check_openai.py --live-pilot
```

## Installation auf Ubuntu 24.04

Die Dateien aus diesem Verzeichnis auf den Server übertragen. Im übertragenen Verzeichnis die folgenden Befehle ausführen. Sie aktualisieren die Programme und die systemd-Konfiguration. Die Schlüsseldatei bleibt erhalten.

```sh
sudo install -d -o root -g root -m 0700 /etc/learntok
sudo install -o root -g root -m 0755 set_openai_key.py /usr/local/sbin/learntok-set-openai-key
sudo install -D -o root -g root -m 0644 10-openai.conf /etc/systemd/system/learntok.service.d/10-openai.conf
sudo install -D -o root -g root -m 0644 check_openai.py /usr/local/lib/learntok/check_openai.py
sudo install -o root -g root -m 0644 learntok-api-check.service /etc/systemd/system/learntok-api-check.service
sudo systemd-analyze verify /etc/systemd/system/learntok-api-check.service
sudo systemctl daemon-reload
```
