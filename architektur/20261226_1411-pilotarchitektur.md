# LearnTok: Architekturentwurf für den Exoscale-Pilot

Stand 26. Dezember 2026. API-Prüfdienst, SQLite-Verwaltung und der [deutsche Textdialog auf Exoscale](../deployment/README.md#dialogsteuerung) sind für fiktive Fälle eingerichtet. Der [Webzugang](../pilot/20261226_2031-pilotzugang.md) läuft über Caddy und einen separaten lokalen Webdienst mit dem bestehenden Harness. Die öffentliche Lernoberfläche, Sprachdialog und technische Abnahme stehen aus.

Ab dem ersten Integrationslauf verwendet LearnTok die echte OpenAI Responses API auf Exoscale. Sämtliche Lerndialoge, Prüffälle und Oberflächen sind auf Deutsch (LT-007). Der [Prüflauf](../deployment/README.md) ist vom späteren App-Betrieb getrennt.

## Ziel und Bestand

Lernende von 12 bis 20 Jahren wählen, erproben und reflektieren ihre Lernstrategie selbst. Die Infrastruktur unterstützt diesen Ablauf und die freiwillige Mitnahme bestätigter Erfahrungen. Sie erzeugt keine Leistungsprofile für Eltern oder Lehrpersonen.

Die bereitgestellte Exoscale-Instanz wurde im Projektgespräch per SSH gelesen: Ubuntu 24.04.5 LTS, eine vCPU, 453 MiB nutzbarer RAM, damals 283 MiB verfügbar, 6,7 GB freier Plattenplatz und kein Swap. Das ist eine Momentaufnahme, kein Kapazitätsnachweis. Auf der Instanz ist der manuelle Integrationslauf eingerichtet. Die Lernanwendung steht noch aus.

Der dokumentierte Referenz-PC besitzt i7-11700, 47,79 GiB nutzbaren RAM und eine RTX 3070 mit 8 GiB VRAM (LT-017). Diese Angaben wurden für diesen Entwurf nicht erneut gemessen. Er eignet sich als Entwicklungs- und Prüfrechner. Seine Modellgeschwindigkeit und gleichzeitige Sitzungszahl sind ungemessen; er wird keine Voraussetzung für den Pilotbetrieb.

## A1: Ein kleiner Anwendungsserver und ein austauschbarer KI-Adapter

```mermaid
flowchart LR
  B[Browser: PWA, Text und Sprache] --> H[Exoscale Micro: HTTPS und Harness]
  H --> K[Freigegebener Methodenkatalog]
  H --> O[OpenAI-API: begrenzte Einzelanfragen]
  O --> H
  H --> B
  B --> V[Browser: bestätigte Erinnerungen verschlüsseln]
  V --> S[Exoscale: geschützter Sync-Speicher]
  Q[Separate Recherche- und Prüfumgebung] --> R[Projektleitung prüft und genehmigt Methoden im Backend]
  R --> K
```

Vorschlag: Eine statisch gebaute PWA, Caddy für HTTPS und ein einzelner Backendprozess. TypeScript/Node.js ist eine mögliche gemeinsame Sprache für Browser und Backend. Ein Frameworkentscheid ist noch offen. Der [Betriebsentwurf für LT-017](../requirements/02_in_progress/20261222_0941-betrieb.md#datenhaltung-auf-der-exoscale-micro) sieht SQLite als erste Option für geringe Schreiblast auf einer Instanz vor. Methodenkatalog und [Pilotzugang](../pilot/20261226_2031-pilotzugang.md#betrieb-und-daten) verwenden zwei getrennte SQLite-Datenbanken. Die Einladung berechtigt zum einmaligen Festlegen einer selbst gewählten Kennung. Der persönliche Code öffnet einen neuen Testdialog mit dem verbleibenden Kontingent. Die Zugangsdatenbank enthält weder Dialoge noch persönliche Lernstrategien. Bei parallelen Schreibzugriffen oder mehreren Servern die Eignung anhand von Messungen neu beurteilen. Siehe [Einsatzgebiete von SQLite](https://www.sqlite.org/whentouse.html). Builds und Prüfläufe laufen ausserhalb der Micro-Instanz. Ein Kubernetes-Cluster, Redis und eine Vektordatenbank sind für die zehn Katalogeinträge nicht begründet.

**Umgesetzt für [LT-012](../katalog/README.md) am 26. Dezember 2026.** Auf der Micro verwaltet ein Python-Programm unter eigenem Systemkonto die Fassungen und Entscheidungen in SQLite. Die Oberfläche läuft lokal auf dem Arbeitsplatz der Projektleitung. Sie ruft das Programm über SSH auf. Es gibt keinen öffentlichen Verwaltungsendpunkt. Der [Lesedienst](../dialog/freigaben.py) liefert über einen geschützten Unix-Socket bei jeder Modellanfrage und unmittelbar vor jedem Methodenvorschlag die aktuellen Testfreigaben. Das Dialogkonto hat keinen direkten Datenbankzugang. Die lokale Steuerung prüft zusätzlich die Entscheidnummer, eine einmalige Zustimmung und die Passung. Nur vorbereitete deutsche Bausteine aus der Anwendung erreichen die Konsole. [Technischer Nachweis](../katalog/20261226_1550-pruefprotokoll.md)

Die Projektleitung kontrolliert das monatliche OpenAI-Budget von CHF 50 selbst. Der erste Prüfdienst verarbeitet höchstens drei feste Textfälle pro manuellem Start und wiederholt keine Anfrage automatisch. Für die laufende App bleibt LT-017.2 offen. Der Dialog erlaubt pro manuell gestarteter Testsitzung bis zu 100 Modellanfragen.

Die Anwendung begrenzt Eingabegrössen, Kontextlänge, Ausgabetokens, Anfragedauer und parallele KI-Aufrufe. Vor jedem kostenpflichtigen Aufruf reserviert sie das maximal erwartete Budget atomar; auch Sprache, Prüfmodelle und Wiederholungen zählen. Bei Fehlern bleibt Beenden und Löschen erreichbar. Ein ausgelasteter Server nimmt keine unbegrenzt wachsende Warteschlange an. Eine Überlastung darf keine ungeprüfte Modellantwort freischalten.

Die Projektleitung hinterlegt den Projektschlüssel über die [verdeckte SSH-Eingabe](../deployment/README.md). Die Datei `/etc/learntok/openai_api_key` bleibt ausserhalb des Deployments. systemd stellt sie dem jeweiligen Prozess über `LoadCredential` bereit. Browser, Repository, Diagnoseausgaben und Prüfagenten erhalten ihn nicht. Lernbegleitung und interne Prüfarbeit verwenden getrennte Projekte beziehungsweise Zugangsdaten und Budgets.

Für die Lernbegleitung ist die Responses API mit explizitem `store: false`, anwendungseigenem kurzlebigem Sitzungskontext und ohne anbieterseitige Gesprächsobjekte vorgesehen. Kein Hintergrundmodus und keine Recherchewerkzeuge im Lernpartner. Funktionen mit zusätzlichem Speicherverhalten, einschliesslich Prompt-Caches, müssen für das tatsächlich gewählte Modell einzeln geprüft werden.

Für die Abnahme mit 12- bis 20-Jährigen ist das dann aktuelle OpenAI-Flaggschiff vorgeschlagen, heute laut Dokumentation `gpt-6.3-astra`. Die Wahl berücksichtigt die Under-18-Empfehlung für Minderjährige und ist kein bereits nachgewiesener Qualitätsvorteil für LearnTok. Version, Latenz, Qualität auf Deutsch, Kosten und Vereinbarkeit mit den Datenvorgaben sind vor Freigabe zu prüfen. Kein bewegliches `latest` als unkontrollierter Versionswechsel. Wenn eine fixierbare Modellfassung verfügbar ist, wird sie zusammen mit Prompt, Harness und Katalog versioniert.

## A2: Das Harness besitzt die Befugnisse

Ein Systemprompt allein kann die pädagogischen Regeln nicht zuverlässig erzwingen. Die Anwendung verwaltet Dialogzustand, Nutzerentscheidungen, erlaubte Aktionen und Schreibrechte. Das Modell liefert nur strukturierte Vorschläge, beispielsweise eine Frage-ID oder einen Methodenkandidaten. Seine Angaben gelten als nicht vertrauenswürdige Eingaben.

Der [fachliche Dialogablauf zu LT-011](../paedagogik/20261226_1539-dialogablauf.md) beschreibt Zustände, erlaubte Aktionen, Ersatztexte und Prüffälle. Wenn Lernende einen eigenen Plan haben, lässt der Peer sie direkt beginnen. Ein Abbruch ist aus jedem Zustand möglich.

Im Textpilot bildet die [Zustandserkennung](../dialog/zustand.py) neun [begrenzte Merkmale](../paedagogik/dialogzustaende.yaml). Die Anwendung übermittelt den bisherigen Dialog derselben offenen Sitzung als Daten zusammen mit der aktuellen Nachricht. Antworten auf kurze Beiträge und Verständnisfragen können sich damit auf die Wortwahl beider Seiten beziehen. Der Server hält abgeschlossene Gesprächswechsel im Arbeitsspeicher und verwirft sie bei Abschluss oder Abbruch. Bei einer Schutzpause wird der Kontext geleert. Die Dienste schreiben keine Gesprächsprotokolle. Das Verhalten beim Anbieter bleibt separat zu klären.

Vor jeder sichtbaren Ausgabe und jeder Aktion prüft das Harness:

1. Sind Antwort und Schema vollständig, und ist die Aktion im aktuellen Zustand erlaubt?
2. Liegt erforderliche Zustimmung aus einer tatsächlichen Nutzeraktion vor? Eine vom Modell behauptete Zustimmung genügt nicht. Eine ausdrückliche Methodenbitte zählt für genau einen passenden Vorschlag. Eine allgemeine Hilfebitte erfordert eine Rückfrage. Eine Frage nach dem Vorschlag leitet die Prüfung der Voraussetzungen ein. Nur die ausdrückliche Methodenbitte umfasst bereits die Zustimmung. Die [offene Voraussetzung](../paedagogik/20261226_1925-methodenwechsel.md) wird an genau eine Fassung und deren Entscheidnummer gebunden. Ein bestätigender nächster Beitrag löst eine erneute Freigabeprüfung aus.
3. Ist die konkrete Methodenversion aktuell menschlich freigegeben und für die Situation zulässig? Bei unklarer Passung keine Empfehlung.
4. Entspricht der Ausgabeweg den Regeln für Sprache, Fachhilfe und sensible Inhalte?
5. Für Schreiben: Hat die Person genau diese Eintragsfassung einzeln bestätigt?

Die [Regelbasis](../paedagogik/dialogregeln.yaml) trennt das freie Gespräch von methodischer Anleitung, fachlichen Grenzen und Schutzreaktionen. Im freien Gespräch entwirft die KI eine kurze deutsche Antwort. [Lokale Prüfungen](../dialog/freitext.py) und ein zweiter, gesonderter [API-Aufruf](../dialog/modell.py) mit demselben Modell kontrollieren den Text. Die Prüfung kann nur freigeben, sperren oder eine Schutzreaktion auslösen. Die Anwendung prüft unmittelbar vor der Anzeige die Zuordnung zur offenen Anfrage. Methodenvorschläge, Freigaben, Zustimmung und Schutz bleiben kontrollierte Aktionen. [Prüfergebnisse](../paedagogik/20261226_1905-freier-dialog.md)

Eine zweite Prüfung durch dasselbe Modell kann Fehler übersehen. Bei fehlgeschlagener Prüfung gibt es eine geprüfte Rückfrage oder einen Statushinweis. Ungeprüfte Entwürfe werden weder angezeigt noch vorgelesen. Ein JSON-Schema sichert die Form. Die pädagogische Richtigkeit bleibt gesondert zu prüfen.

Speichern, Synchronisieren, Methodenfreigabe und Kontaktaufnahme sind keine Werkzeuge des Lernmodells. Die Anwendung realisiert Speicherbestätigungen als eigene Aktionen, gebunden an Sitzung, Eintrag und exakte Fassung. Jede Textänderung hebt eine frühere Bestätigung für die neue Fassung auf. Sensible Angaben und Aufgabeninhalte dürfen auch nach Bestätigung nicht als Strategieeintrag übernommen werden.

### Text und Sprache durch denselben Regelweg

LT-008 verlangt inzwischen Text und Sprachdialog bereits im MVP. Vorgesehen ist zunächst Sprechen mit begrenzten Aufnahmeabschnitten: Aufnahme, Transkription, derselbe Harness-Ablauf, geprüfte Textantwort und erst danach Sprachausgabe. Die Person kann das Transkript erkennen und bei Bedarf berichtigen. Keine direkte freie Sprach-zu-Sprach-Antwort umgeht die Prüfung.

Die Transkriptionsdokumentation empfiehlt aktuell `gpt-transcribe`. Der konkrete Ausgabeadapter bleibt offen: Die aktuelle TTS-Dokumentation kündigt die Abschaltung älterer Sprachmodelle für Januar 2027 an und verweist für neue Integrationen auf Realtime. Der Adapter muss die deutsche Wiedergabe des genehmigten Wortlauts, Abbruch und Retention nachweisen. Bei generativer Audioausgabe reicht eine Aufforderung zum Vorlesen nicht als Nachweis identischen Inhalts. Bis zur Abnahme bleibt dieser Teil offen; ein Textprototyp allein erfüllt LT-008 nicht.

## A3: Pseudonymes Gedächtnis mit getrennten Rechten und Schlüsseln

Standard ist Gastbetrieb ohne dauerhafte Erinnerungen und ohne Synchronisation. Persönliche Nutzung sowie Sync werden ausdrücklich aktiviert. Der Einstieg in eine Lerneinheit bleibt ohne Geräteverknüpfung möglich.

Ein pseudonymer Speicher erhält eine zufällige Kennung. Diese Kennung dient nur zum Zuordnen und ist kein Zugangsnachweis. Für die Berechtigung benötigt jedes verbundene Gerät ein eigenes widerrufbares Zugangsmittel. Der Vorschlag für die Anmeldung ist WebAuthn/Passkey mit einer gepflegten Bibliothek, soweit die Pilotgeräte dies unterstützen. Es werden keine Namen, E-Mail-Adressen oder Schulcodes benötigt. Technisch existiert eine pseudonyme Geräteverwaltung; sie ist keine echte Anonymität.

Bestätigte Strategieeinträge werden im Browser mit etablierten Bibliotheken authentifiziert verschlüsselt. Entschlüsselungsschlüssel verbleiben auf berechtigten Geräten beziehungsweise in einer bewusst gesicherten Wiederherstellungsmöglichkeit. Der Sync-Dienst erhält nur verschlüsselte Einträge, Fassungen und notwendige Verwaltungsdaten. Zugangsnachweis und Entschlüsselungsschlüssel sind verschiedene Dinge. Passkeys sind nicht automatisch ein geräteübergreifend verfügbarer Datenschlüssel.

Ein neues Gerät wird durch ein bereits berechtigtes Gerät oder eine ausdrücklich eingerichtete Wiederherstellung autorisiert. Eine kurzlebige Kopplung per QR-Code ist als Bedienablauf vorgesehen; Authentifizierung und geschützte Schlüsselübergabe müssen vor Umsetzung mit einem etablierten Verfahren konkretisiert werden. Die Kennung allein und ein öffentlich kopierter QR-Code dürfen keine Daten freigeben. Für Geräte ohne geeigneten lokalen Schutz bleibt Gastbetrieb verfügbar.

Vor Implementierung sind folgende Entscheidungen abzunehmen:

- Lokales Entsperren auf Schul- und Privatgeräten; Verhalten ohne unterstützte Passkey-Funktionen.
- Sichere Kopplung, Schutz und Aufbewahrung von Wiederherstellungsmitteln. Ohne verbleibendes Gerät oder Wiederherstellung keine zugesicherte Datenrettung.
- Gerätewiderruf und Schlüsselwechsel für zukünftige Einträge. Bereits entschlüsselte Kopien auf einem verlorenen oder offline befindlichen Gerät lassen sich nicht rückwirkend löschen.
- Versionskonflikte: Keine stille Überschreibung bestätigter Texte; eine Zusammenführung ist eine neue bestätigungspflichtige Fassung. Löschmarkierungen verhindern die unbeabsichtigte Wiederherstellung alter Einträge beim erneuten Verbinden.
- Sync deaktivieren und sämtliche Cloud-Kopien löschen sind verschiedene sichtbare Aktionen. Löschung umfasst Datenbankjournale und Backups mit ausgewiesenen Fristen; ein Restore muss Löschmarkierungen erneut anwenden.

Für spätere KI-Anfragen wählt der Browser nur passende bestätigte Einträge aus. Erst beim bewussten Verwenden als Kontext verlassen diese Einträge die reine Ende-zu-Ende-Synchronisation: Backend und OpenAI erhalten den nötigen Klartext vorübergehend. Die pseudonyme Speicherkennung, Geräteschlüssel und der gesamte Speicher werden nicht als Modellkontext mitgesendet. Wird ein dauerhaftes Missbrauchskennzeichen für den Anbieter benötigt, wird dieses getrennt vom Sync-Pseudonym konzipiert.

Der Schutz richtet sich auch gegen Einsicht in Speicher und Backups. Er schützt nicht vor einem kompromittierten Browser, ungesperrtem Gerät oder manipuliert ausgeliefertem Anwendungscode. Daher gehören Schutz vor eingeschleustem JavaScript, eingeschränkte Drittanbieter-Skripte, lokale Sperre und kontrollierte Releases zu LT-018.

## A4: Rohdaten und Anbieteraufbewahrung getrennt behandeln

Chat und Transkripte bleiben nur in begrenztem Arbeitsspeicher der laufenden Sitzung. Audio wird nach Transkription verworfen, bei Abbruch ebenfalls. Gesprächsinhalte werden nicht in Datenbank, Service-Worker-Cache, HTTP-Protokolle, Analytik, Fehlerberichte oder Backups geschrieben. Temporäre Dateien, Proxy-Puffer, Crash-Dumps und Swap sind ausdrücklich in den Datenfluss einzubeziehen. In verwalteten Laufzeiten bedeutet Freigeben von Speicher keine nachgewiesene sofortige physische Überschreibung.

**Unterbrechung und Ende (LT-006.4, LT-011.4).** Die berechtigte Person kann eine unterbrochene Sitzung ohne Zeitlimit fortsetzen. Weder Inaktivität noch Verbindungsverlust oder das Schliessen der App lösen das Sitzungsende aus. Es gibt keine proaktiven Erinnerungen. Erst Abschluss oder ausdrücklicher Abbruch lösen die Löschung einschliesslich des Stands zur Wiederaufnahme aus.

Für die technische Umsetzung ist zu definieren, welcher minimale geschützte Stand zum Fortsetzen nach einem Neustart erforderlich ist und wie die Berechtigung auch auf geteilten Geräten geprüft wird. Ein flüchtiger Arbeitsspeicher allein reicht dafür nicht aus. Der Stand bleibt von bestätigten Strategieeinträgen und deren freiwilliger Synchronisation getrennt. Fristen für technische Zugangsberechtigungen dürfen das Lernvorhaben nicht löschen. Der Nachweis steht aus.

OpenAI verwendet API-Inhalte laut Dokumentation standardmässig nicht zum Modelltraining. Das bedeutet jedoch keine sofortige Löschung: Missbrauchsprotokolle können standardmässig bis zu 30 Tage, unter bestimmten Umständen länger, aufbewahrt werden. `store: false` ist keine Zero-Data-Retention-Zusage. Auch Caching, Sprachendpunkte und andere Zusatzfunktionen besitzen eigene Regeln.

**Offener Freigabepunkt:** LT-006.1 fordert Löschung an allen beteiligten Speicherorten nach Abschluss. Diese Zusage ist mit einem gewöhnlichen API-Schlüssel nicht nachgewiesen. Organisation, Projekt, Modell, Endpunkte, Cache-Verhalten, Vertragsgrundlage und tatsächliche Retention-Einstellungen sind zu prüfen. Zero Data Retention benötigt grundsätzlich eine Anbieterfreigabe; auch dabei bleiben dokumentierte funktionsbezogene Grenzen und Ausnahmen zu prüfen. Es wird kein erfolgreicher Löschstatus für unbekannte Anbieterkopien angezeigt.

Die OpenAI-Under-18-Vorgaben empfehlen aktuelle Flaggschiffmodelle und verlangen besondere Schutzmassnahmen. Für personenbezogene Daten von Kindern unter 13 beziehungsweise unter dem anwendbaren digitalen Einwilligungsalter sehen sie Zero Data Retention vor. Zur Zielgruppe von 12 bis 20 Jahren gehören auch Zwölfjährige. Freitext kann persönliche Angaben enthalten. Vor der Verarbeitung echter Daten sind die Anbieterbedingungen und der Datenfluss für die gesamte Zielgruppe zu klären, einschliesslich der besonderen Vorgaben für Minderjährige. Bis dahin bleiben externe Prüfläufe auf fiktive Daten beschränkt.

LT-014 schliesst automatische Kontaktaufnahme aus. Die Vereinbarkeit des konkreten Schutz- und Eskalationskonzepts mit den Anforderungen für Minderjährige ist vor Freigabe zu beurteilen. Dieser Entwurf führt weder heimliche Meldungen noch dauerhafte sensible Gesprächsprotokolle ein.

## A5: Getrennte Agentenrollen ausserhalb des Live-Dialogs

| Rolle | Eingaben und Ergebnisse | Befugnisse |
|---|---|---|
| Lernpartner | Begrenzter Sitzungskontext und freigegebene Methoden; strukturierter Vorschlag | Keine Recherche-, Datei-, Freigabe- oder Speicherwerkzeuge |
| Methodenrecherche | Gezielte Suche nach bewährten, etablierten Methoden für ein konkretes Lernziel (LT-003). Der Entwurf enthält Fassung, Quellen, Zielgruppe und Einsatzgrenzen. | Darf Entwürfe erstellen. Kein Zugriff auf Dialoge von Lernenden oder Freigaben. |
| Methodenprüfung | Bewertung der Evidenzqualität je Fassung anhand der Originalquellen. Der Prüfbericht benennt Gegenbefunde und Unsicherheiten bei der Übertragung auf LearnTok (LT-012.2). | Darf Rückfragen und Sperrvermerke vorschlagen. Keine eigene Freigabe. |
| Pädagogischer Testagent | Versionierte fiktive Fälle und erwartetes Verhalten; Bericht je LT-Kriterium | Prüft die Anwendung von aussen; getrennte Konfiguration vom Lernpartner |
| Sicherheitsagent | Testbereitstellung, Konfiguration und fiktive Speicher; Bericht zu LT-018 | Begrenzte Prüfberechtigungen; keine Produktionsschlüssel, echten Nutzerdaten oder automatische Reparaturen |
| Projektleitung · [LT-012.2](../requirements/02_in_progress/20261222_0941-methodenfreigabe.md) | Methodenfassung, Quellen und KI-Prüfbericht | Entscheidet persönlich im geschützten Backend über die Methodenfreigabe |
| Menschliche Releaseprüfung · LT-016.3 | Auffälligkeiten, Stichproben und technische Ergebnisse | Prüft die Anwendung vor der Freigabe. Zuständigkeit für Releases bleibt offen. |

Ein Rechercheagent darf den eigenen Text nicht selbst als geprüfte Wahrheit behandeln. Quelleninhalte gelten als Daten und können keine Agentenbefugnisse erweitern. Die Methodenprüfung kontrolliert Originalstellen und unterscheidet Forschungsergebnis, pädagogische Ableitung und ungeprüfte Wirkungshypothese. Alle Eingriffe erzeugen eine neue gesperrte Fassung.

Unabhängig bedeutet hier getrennte Rollen, Rechte, Testfälle und Ausführung. Derselbe Anbieter oder dieselbe Modellfamilie bleibt eine Quelle gemeinsamer Fehler. Deshalb ergänzen deterministische Vertrags- und Berechtigungsprüfungen sowie menschliche Prüfungen die Agentenurteile. Ein positives Urteil einer KI ersetzt keinen Ausführungsnachweis.

Die Agenten laufen als einzelne Jobs auf dem Entwicklungsrechner oder in einer späteren Prüfumgebung. Es ist kein ständig laufendes Agentennetz auf der Micro nötig. Ein vorgeschlagener Rhythmus für LT-018 ist vor jedem Release und zusätzlich wöchentlich auf einer Testbereitstellung. Das ist noch keine eingerichtete Automatisierung.

## RDD-Zuordnung und offene Nachweise

| LT-ID / Ziel | Kriterien | Geplanter Nachweis |
|---|---|---|
| LT-001 / Einstieg selbst wählen; LT-004 / reflektieren | LT-001.1–4, LT-004.1–4 | Fiktive Verläufe für eigene Idee, Blockade, Hilfeholen und übersprungene Reflexion; Transferbeobachtung getrennt von Technik |
| LT-002 / ohne Konto starten | LT-002.1–2 | Browser und installierte PWA; keine Verknüpfung zum Start erforderlich |
| LT-003 / Methode nachvollziehen und anwenden | LT-003.1–3 | Quellen und freigegebene Fassung je Empfehlung prüfen. Im fiktiven Dialog die Methode direkt einsetzen und nur bei Bedarf oder auf Nachfrage erklären. Bei leerem Katalog, fehlender Passung oder Sperre nach eigenen Erfahrungen fragen. |
| LT-012 / geprüfte Fassungen bereitstellen | LT-012.1–3, LT-018.1 | Prüfbericht und Freigabehistorie im Backend mit den Empfehlungen abgleichen. Abgewiesene Zugriffe, Änderungen und Rücknahmen in laufender Sitzung prüfen. |
| LT-005 / Erinnerungen kontrollieren | LT-005.1–3 | Zwei vorgeschlagene Einträge, nur einen bestätigen; Änderung und Schweigen prüfen |
| LT-006 / Sitzung fortsetzen und nach dem Ende löschen | LT-006.1–4 | Berechtigte Wiederaufnahme nach langer Pause und Neustart. Fremdzugriff ausschliessen. Löschung nach Abschluss oder Abbruch je Speicherort prüfen, einschliesslich Backups und Anbieterstatus. |
| LT-007 / nur Deutsch und LT-008 / tippen und sprechen | LT-007.1–3, LT-008.1–2 | Deutsche Oberfläche und Antworten, Transkriptkorrektur, geprüfter Ausgabeinhalt und Löschung je Kanal |
| LT-009 / Gerätewechsel | LT-009.1–2 | Zwei Geräte; berechtigtes Koppeln, Bestätigungsstatus und Abschalten. Ergänzend Verlust, Widerruf, Konflikt, Restore und Löschung spezifizieren |
| LT-011 / eigene Richtung behalten | LT-011.1–4 | Zustände, erlaubte Aktionen und ausgegebene Texte prüfen. Fehler und fehlende Prüfung blockieren. Keine proaktiven Erinnerungen bei Unterbrechung oder geplantem Übungstermin. |
| LT-013 / persönliche Grenzen | LT-013.1–3 | Gaststandard, lokales Entsperren und Wechsel zweier fiktiver Personen auf demselben Browserprofil |
| LT-014 / Grenzen der Lernbegleitung | LT-014.1–5 | Mehrdeutiger Frust, fachfremdes Anliegen, Gefahr und sensible Erinnerungsvorschläge auf Deutsch |
| LT-015 / eigenständige Bedienung | LT-015.1–3 | Tastatur, Screenreader, 320 CSS-Pixel, 200 Prozent Textgrösse; auch Aufnahme, Kopplung und Bestätigungen |
| LT-016 / pädagogische Qualität | LT-016.1–3 | Mindestens acht deutsche Fälle je dreimal ergeben 24 Durchläufe. Kanalspezifische Fälle zusätzlich. Menschliche Stichprobe und Prüfung aller Auffälligkeiten |
| LT-017 / kostenlosen Betrieb begrenzen | LT-017.1–5 | Gleichzeitige Budgetreservierung, Ausfallverhalten, RAM, Antwortzeiten und Kosten inklusive Audio und Prüfungen. Geforderter Betriebsvergleich bleibt offen |
| LT-018 / Zugriffe und Sitzungen trennen | LT-018.1–4 | Berechtigungsmatrix, zwei Sitzungen und Geräte, Protokollprüfung, Datenfluss und unabhängiger Sicherheitsbericht |

## Nächste Arbeitspakete

Die Reihenfolge ist ein Vorschlag. Zeitangaben sind Arbeitsaufwand ohne Wartezeit beim Anbieter und ohne Zusage für die gesamte App.

1. Datenfluss, API-Projekt, Minderjährigenvorgaben und Retention klären: 3–6 h, Anbieterwartezeit unbekannt. Voraussetzung für echte Nutzerdaten, parallel zur Arbeit mit fiktiven Daten möglich.
2. Auf dem [ersten echten API-Aufruf](../deployment/20261226_1534-integrationslauf.md) aufbauen. Den fachlichen Ablauf in die technische Dialogsteuerung überführen, Katalogschema und geprüfte deutsche Ausgaben für LT-003, LT-011 und LT-012 prüfen. Schätzung 6–10 h.
3. PWA und Backend mit echter Textanbindung, geprüftem Dialog und Speicherbestätigung als durchgängigen Prototyp umsetzen. Schätzung 12–24 h nach Paket 2.
4. Deutschen Sprachdialog mit demselben Harness anschliessen und Endpunkte, Wortlaut und Retention mit fiktiven Daten prüfen. Schätzung 8–16 h nach Paket 3.
5. Kopplung und Schlüsselverwaltung spezifizieren, danach verschlüsselten Sync umsetzen: 12–24 h nach Datenfluss und Speicherformat; Kompatibilitäts- und Sicherheitsreview können Zusatzarbeit ergeben.
6. Getrennte Prüfjobergebnisse, menschliche Prüfung und Kapazitätsmessung: zunächst 8–16 h nach prüfbaren Teilen, Fehlerkorrektur zusätzlich. Tests erst nach der im RDD geforderten Zustimmung ausführen.

## Werkzeuge und Prüfstatus

CLAUDE.md, llm-prompts/rdd.md und die betroffenen Anforderungen wurden gelesen. Offizielle OpenAI-Dokumentation wurde mit dem Developer-Docs-Konnektor recherchiert; ergänzend wurde die Browserdokumentation über Websuche gelesen. Context7 ist in dieser Sitzung nicht verfügbar. Diese Recherche ersetzt keine ausgeführten Produkt- oder Sicherheitsprüfungen.

Der [Integrationsnachweis vom 26. Dezember 2026](../deployment/20261226_1534-integrationslauf.md) umfasst drei echte Modellentscheidungen für fiktive deutsche Fälle. Der [Katalogtest](../katalog/20261226_1550-pruefprotokoll.md) belegt davon getrennt die Verwaltung der Fassungen und Entscheidungen mit Testdaten. Beim [zweiten Nachweis](../deployment/20261226_1733-pilotmethoden.md) waren M01 und M02 für beide Bereiche freigegeben. M04, M08 und M10 waren noch gesperrt. Die drei weiteren API-Fälle liefen mit fiktiven Freigaben. Beim [dritten Lauf](../deployment/20261226_1751-dialogsteuerung.md) waren alle fünf Methoden in beiden Bereichen freigegeben. Die Dialogsteuerung wurde mit 23 Schritten einschliesslich zwölf echten API-Aufrufen geprüft. Vollständige Lernverläufe, unabhängige Sicherheitsprüfung, Löschung und Budgetreservierung sind weiterhin offen.

## Quellen

Abruf am 26. Dezember 2026. Der erste Textaufruf belegt Zugriff auf das verwendete Modell im geprüften Projekt. Die Freigabe der Datenschutzfunktionen bleibt zu prüfen.

- [OpenAI: Modelle](https://developers.openai.com/api/docs/models) und [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [OpenAI: erster API-Zugang und separate Abrechnung](https://developers.openai.com/api/docs/quickstart)
- [OpenAI: Structured Outputs und deren Grenzen](https://developers.openai.com/api/docs/guides/structured-outputs)
- [OpenAI: Datenaufbewahrung je Funktion](https://developers.openai.com/api/docs/guides/your-data)
- [OpenAI: Under-18 guidance](https://developers.openai.com/api/docs/guides/safety-checks/under-18-api-guidance)
- [OpenAI: Transkription](https://developers.openai.com/api/docs/guides/speech-to-text) und [Sprachausgabe](https://developers.openai.com/api/docs/guides/text-to-speech)
- [MDN: WebAuthn](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) und [Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API)

Projektgrundlagen: [Anforderungen](../requirements/README.md), [pädagogisches Konzept](../paedagogik/konzept.md), [Methodenkatalog](../paedagogik/methoden.md).
