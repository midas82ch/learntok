# LearnTok auf Exoscale

Der [erste Integrationslauf](20261226_1534-integrationslauf.md) prüft die Aktionswahl mit der echten [OpenAI Responses API](https://developers.openai.com/api/docs/quickstart). Der Prüfdienst öffnet keinen Netzwerkport. Seine einzige externe Anfrageart ist ein Aufruf von `https://api.openai.com/v1/responses` mit fiktiven deutschen Textfällen. Ein öffentliches Backend und eine PWA sind noch nicht eingerichtet.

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
