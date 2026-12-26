# LT-012 · Methoden persönlich prüfen und freigeben

Die Projektleitung entscheidet für jede Fassung einzeln. [LT-012](../requirements/02_in_progress/20261222_0941-methodenfreigabe.md) unterstützt das Ziel, dass 12- bis 20-Jährige die Grundlage eines Vorschlags nachvollziehen können. Die Verwaltung zeigt die Quellen und Grenzen der Methoden. Die Darstellung im Lerndialog gehört zu [LT-003](../requirements/02_in_progress/20261220_1222-methodenkatalog.md).

## Auf diesem PC öffnen

1. Im Projektordner [Methodenkatalog.cmd](../Methodenkatalog.cmd) doppelklicken. Alternativ im Projektordner `py -3 -B -m katalog.verwaltung` ausführen. Das Konsolenfenster während der Arbeit offen lassen.
2. Die gewünschte Methode aus **M01, M02, M04, M08 und M10** auswählen. Bei bereits geöffnetem Fenster zuerst **Aktualisieren** wählen. Unter **Methode** das Ziel, die Voraussetzungen, den Impuls und die Grenzen lesen.
3. Unter **Prüfbericht** Befund, Gegenbefund, Gewichtung und Unsicherheit mit den verlinkten Quellen vergleichen. Die erwartete Wirkung in LearnTok ist eine Hypothese.
4. Falls die Fassung für den nächsten Test überzeugt, unter **Fiktive Fälle** auf **Freigeben** klicken. Methode, Fassung und Bereich prüfen und mit **Jetzt freigeben** bestätigen. **Abbrechen** oder Escape verwirft den Vorgang. Im Zweifelsfall gesperrt lassen.
5. Unter **Verlauf** die Entscheidung prüfen. Zum Widerruf im betreffenden Bereich **Zurücknehmen** wählen und bestätigen. Bei Verbindungsabbruch oder konkurrierender Änderung zuerst **Aktualisieren** und den Verlauf prüfen.
6. Tab schliessen und die Verwaltung im Konsolenfenster mit Strg+C beenden.

**Einsatz mit Lernenden** ist eine eigene Entscheidung. Für die nächsten Prüfungen sind ausschliesslich fiktive Fälle vorgesehen. Eine Methodenfreigabe ersetzt keine Pilotabnahme. Der [Prüfstand für fünf Methoden](../deployment/20261226_1733-pilotmethoden.md) nennt die offenen Punkte.

## Zugang

Die [lokale Oberfläche](web/index.html) spricht mit [verwaltung.py](verwaltung.py) auf 127.0.0.1 an einem zufälligen Port. Der Start erzeugt eine für eine Stunde gültige Zugangskennung. Die Seite entfernt sie aus der Adressleiste und hält sie im Sitzungsspeicher des Tabs. Ein Neustart erzeugt einen neuen Zugang. Die Laufzeit betrifft nur die Verwaltung. Der Lernstand nach LT-006 ist davon unabhängig.

Auf dem eingerichteten Arbeitsplatz genügt der Startbefehl. Für einen neuen Arbeitsplatz werden Python 3.12 und OpenSSH benötigt. Die Pakete aus [requirements.txt](requirements.txt) mit `py -3 -m pip install -r katalog/requirements.txt` installieren.

Die IPv4-Adresse der Exoscale-Instanz als einzige Zeile in `katalog/exoscale.host` eintragen. Diese Datei bleibt lokal und ist von Git ausgeschlossen. Der SSH-Client benötigt den persönlichen Schlüssel `~/.ssh/learntok_exoscale` und einen geprüften Hosteintrag für die Instanz. Der Startbefehl öffnet den Standardbrowser. Bei fehlender Adresse, fehlender Berechtigung oder abgelaufenem Zugang erscheint kein Katalog.

Auf Exoscale führt SSH pro Anfrage ein festes Programm als Systemkonto `learntok-katalog` aus. Die Verantwortung wird aus dem aufrufenden SSH-Konto `ubuntu` abgeleitet. **Nur bei persönlicher Nutzung dieses Kontos ist die Zuordnung eindeutig.** Wer Zugriff auf dasselbe Konto oder administrative Rechte hat, kann ebenfalls Entscheidungen treffen. Für mehrere Verantwortliche wären individuelle Konten nötig. Der Projektzugang gehört weder in den Lernprozess noch in einen Rechercheagenten.

## Fassungen und Entscheidungen

- [methoden.json](methoden.json) enthält im Format 1 fünf der [zehn Methodenprofile](../paedagogik/methoden.md). Die Erstfassung 3 entspricht dem Stand der Prüfberichte für [M01 und M02](../paedagogik/20261226_1510-pruefbericht-m01-m02.md) sowie [M04, M08 und M10](../paedagogik/20261226_1727-pilotmethoden.md). Für LT-003.4 zählen unterschiedliche aktuell für Lernende freigegebene Methoden. M03, M05, M06, M07 und M09 bleiben fachliche Entwürfe.
- [catalog.py](catalog.py) prüft Pflichtfelder, Zielgruppe, eindeutige IDs, Bericht und Quellen. Die wissenschaftliche Eignung einer Quelle ist Gegenstand der fachlichen Prüfung. Ein Import kann keine Freigabe enthalten.
- [schema.sql](schema.sql) trennt unveränderliche Fassungen von Entscheidungen. Beim Einspielen eines geänderten Eintrags entsteht die nächste fortlaufende Fassung, auch bei Änderungen am Bericht oder an Quellen. Die Erstfassung bleibt unverändert. Die neue Fassung ist in beiden Bereichen gesperrt. Eine archivierte Fassung kann eingesehen und für neue Vorschläge nicht mehr verwendet werden.
- Die Entscheidung enthält Methoden-ID, Fassung, Bereich, Freigabe oder Rücknahme, Konto und UTC-Zeit. Eine laufende Nummer sichert den geprüften Stand je Fassung und Bereich ab. Für einen veralteten Stand liefert die Verwaltung HTTP 409. Die Anwendung protokolliert Änderungen fortlaufend. Systemadministratoren können die Datenbank technisch verändern.
- Ein identischer Import behält den bisherigen Stand bei. Ein ungültiger Import wird vollständig verworfen, der vorherige Stand bleibt wirksam. Soll eine Fassung sofort gesperrt werden, zuerst im Backend zurücknehmen. Änderungen allein an den Markdown-Dokumenten ändern den Serverstand nicht.

## Installation und Aktualisierung auf Exoscale

Die Erstinstallation ist erfolgt. Es läuft kein dauerhafter Verwaltungsdienst auf Exoscale. Daten liegen in `/var/lib/learntok-katalog/katalog.sqlite3` mit Modus 0600. Das Verzeichnis gehört dem Systemkonto und hat Modus 0700. Der OpenAI-Schlüssel wird für den Katalog nicht benötigt.

Bei einer neuen Instanz einmalig als `ubuntu` das Konto und die Verzeichnisse anlegen.

```sh
sudo useradd --system --user-group --no-create-home --home-dir /var/lib/learntok-katalog --shell /usr/sbin/nologin learntok-katalog
sudo install -d -o learntok-katalog -g learntok-katalog -m 0700 /var/lib/learntok-katalog
sudo install -d -o root -g learntok-katalog -m 0750 /usr/local/lib/learntok/katalog
```

Für die erste oder eine geänderte Fassung die drei unten genannten Dateien aus diesem Ordner per SSH in ein privates Verzeichnis übertragen. Prüfsummen vergleichen und dort ausführen. Die Datenbank bleibt auf dem Server.

```sh
sudo install -o root -g learntok-katalog -m 0640 catalog.py schema.sql methoden.json /usr/local/lib/learntok/katalog/
sudo -n -u learntok-katalog /usr/bin/python3 -I -B /usr/local/lib/learntok/katalog/catalog.py einspielen
```

Nach erfolgreichem Import **Aktualisieren**, Fassung und beide Bereiche kontrollieren und den Bericht neu prüfen.

## Anschluss an den Lerndialog

Die Lesefunktion `released(path, mid, version, fictional=False)` prüft die aktuelle Fassung und den letzten Entscheid für den konkreten Bereich. Nur der serverseitig bestimmte Testbetrieb darf `fictional=True` setzen. Fehlende, veraltete oder zurückgezogene Fassungen und Lesefehler ergeben keine Methode. Eine gespeicherte Erfahrung ist keine Freigabe.

Für LT-003 und LT-011 verwendet der [Textdialog](../deployment/README.md#dialogsteuerung) einen getrennten [Leseweg](../dialog/freigaben.py) über einen lokalen Unix-Socket. Die Funktion `approved` prüft die aktuelle Fassung und den Entscheid in einem gemeinsamen Lesestand. Vor der Ausgabe werden auch die Entscheidnummer und der unveränderte Eintrag verglichen. Eine erneute Freigabe nach Rücknahme macht ältere Angebote ungültig. Der Dialog liest ausschliesslich den Bereich **Fiktive Fälle**. Der [Prüflauf](../deployment/20261226_1751-dialogsteuerung.md) bestätigt die fünf persönlichen Testfreigaben. Die beiden früheren API-Läufe verwendeten separate fiktive Freigaben.
