# NEXUSWAVE – Benutzer- und Installationshandbuch

[English](MANUAL.md) | [Español](MANUAL_spa.md) | **Deutsch** | [Français](MANUAL_fra.md) | [Italiano](MANUAL_ita.md) | [日本語](MANUAL_jpn.md) | [简体中文](MANUAL_zho.md) | [Português](MANUAL_por.md)

## Vorab

* Dieses Handbuch beschreibt den Zweig `main` der Repositorys nach Version 0.0.2. **Vieles davon steckt in keiner veröffentlichten Version**: Die Pakete 0.0.2 sind älter (das Serverpaket 0.0.2 lässt sich nicht mit dem Installationsskript verwenden), Sie bauen also aus dem Quelltext.
* **Nur wenig wurde auf echter Hardware erprobt**: Am Prüftisch startet die Bildschirm-Firmware und zeigt ihre Seiten, und Server und Studio laufen auf einem Raspberry Pi Compute Module 5; keine Knotenplatine und kein Sender wurden erprobt. Die heute sichtbaren Funkdaten sind simuliert.
* NEXUSWAVE arbeitet mit dem MPX-Basisbandsignal. Es erzeugt und verstärkt kein HF-Signal. Kritische Schutzfunktionen sind physisch oder liegen in einer unabhängigen Steuerung; keine Rolle und kein Befehl setzt sie außer Kraft.

## Was Sie heute nutzen können

| Teil | Was es heute tut |
|---|---|
| NEXUSWAVE-SERVER | verwaltet Knoten, Alarme, Befehle und Konten; HTTP-API und WebSocket |
| NEXUSWAVE-STUDIO | Webkonsole: Knoten, Alarme, Audiokette, Konten, Updates, System |
| NEXUSWAVE-MONITORING | ein Programm, das aus den Messwerten der Knoten Alarme erzeugt |
| Knoten-Firmware (ESP32-P4-ETH) | Netzwerk, Einstellungen über die serielle Schnittstelle und signierte Updates; die eigentliche Funktion der Knoten läuft nicht auf der Platine (NODE-IP-MPX berechnet seine Audiokette und verwirft sie) |
| NEXUSWAVE-HMI-LOCAL | Zustand, Alarme und, wenn eingeschaltet, Bedieneraktionen auf einem 7-Zoll-Bildschirm; nicht auf der Platine gelaufen |
| NEXUSWAVE-HMI-NETWORK | dasselbe auf einem eigenständigen 10,1-Zoll-Bedienfeld über das Netzwerk; nicht auf der Platine gelaufen |
| NEXUSWAVE-ANDROID | Telefon-App: Zustand, Alarme, Ketten und bestätigte Befehle; kein Release, selbst bauen |
| NEXUSWAVE-IOS | iPhone-App, Portierung der Telefon-App: Zustand, Alarme, Ketten und bestätigte Befehle; selbst bauen, auf keinem iPhone erprobt |
| NEXUSWAVE-WATCH-ANDROID | Zustand, Alarme, Ketten und RDS; quittiert Alarme nach Bestätigung; kein Release, aus dem Quelltext gebaut |
| NEXUSWAVE-AUDIO-DSP | Bibliotheken: MPX, RDS und ein Rundfunk-Audioprozessor; keine eigene Oberfläche |

## Auf einem einzelnen Computer ausprobieren

Sie brauchen git und Node.js 22 oder neuer. Klonen Sie NEXUSWAVE-SERVER und NEXUSWAVE-STUDIO nebeneinander.

1. Starten Sie den Server mit erfundenen Daten der Audiokette. Die beiden Tokens sind eigene Zeichenfolgen mit mindestens 24 Zeichen, die sich unterscheiden. Linux oder macOS:

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<ihr-administrator-token> NEXUSWAVE_INGEST_TOKEN=<ihr-sende-token> npm start
   ```

   In der Windows PowerShell setzen Sie zuerst jede Variable (`$env:NEXUSWAVE_SIMULATE_CHAIN="1"` usw.) und führen dann `npm start` aus. Der Server antwortet unter `http://127.0.0.1:18190`, nur auf diesem Computer. Er liest seine Einstellungen aus der Umgebung; `.env.example` führt alle auf.

2. Starten Sie in einem zweiten Terminal Studio und öffnen Sie `http://127.0.0.1:5188`:

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. Damit Knoten in der Liste erscheinen, klonen Sie NEXUSWAVE-TEST (Python 3.11 oder neuer) und senden simulierte Lebenszeichen, mit demselben Sende-Token in `NEXUSWAVE_INGEST_TOKEN`:

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Installation auf einem Linux-Rechner

Für einen Rechner mit systemd, der eingeschaltet bleibt. Erprobt auf Wegwerfmaschinen von GitHub Actions, nicht auf echter arm64-Hardware. Benötigt werden Node.js 22 oder neuer mit npm, `openssl`, `tar` und Zugriff auf die npm-Registry.

1. Bauen Sie die beiden Pakete aus `main`, mit der Version aus `nexuswave.project.json` (hier 0.0.2):

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. Sehen Sie sich an, was das Installationsskript tun würde. Es ändert nichts:

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. Installieren Sie mit derselben Zeile, ohne `--plan` und mit vorangestelltem `sudo`. Es warnt, dass `SHA256SUMS` fehlt, weil Sie die Pakete selbst gebaut haben.

Ohne `--lan` antwortet Studio nur auf dem Rechner selbst. Die Firewall bleibt unangetastet: Öffnen Sie gegebenenfalls TCP 18543 selbst. Am Ende werden die Adresse und der SHA-256-Fingerabdruck des erzeugten Zertifikats ausgegeben; vergleichen Sie ihn mit dem im Browser, bevor Sie das Zertifikat akzeptieren.

Die Programme liegen unter `/opt/nexuswave`, die Daten unter `/var/lib/nexuswave`, die Einstellungen unter `/opt/nexuswave/etc`. Die Dienste heißen `nexuswave-server`, `nexuswave-web` und `nexuswave-maintenance`. Nachsehen, was passiert ist: `journalctl -u nexuswave-server -u nexuswave-web`. Entfernen: `docs/DEPLOY.md` des Servers.

## Konten und Rollen

Es gibt kein voreingestelltes Konto. Eine Installation verlangt zum Lesen eine Anmeldung.

1. Holen Sie das Administrator-Token: `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env` (auf dem eigenen Computer ist es das selbst gewählte).
2. Öffnen Sie in Studio **Konten**, verwenden Sie das Feld für das Administrator-Token und legen Sie das erste Konto an; es muss ein Administrator sein. Passwörter haben 12 bis 128 Zeichen.
3. Melden Sie sich an. Jede Person kann einen **zweiten Faktor** (ab Werk aus) mit einer Authentifizierungs-App einschalten und muss die zehn nur einmal angezeigten Wiederherstellungscodes aufbewahren.

| Rolle | Lesen | Alarme quittieren, Befehle senden | Prüfprotokoll, Systembereich, nach Updates suchen | Konten, Updates installieren, Sicherung |
|---|---|---|---|---|
| Administrator | ja | ja | ja | ja |
| Techniker | ja | ja | ja | nein |
| Bediener | ja | ja | nein | nein |
| Beobachter | ja | nein | nein | nein |

Ein Bediener sendet alle Befehle außer `restart`: Nur ein Administrator oder ein Techniker startet einen Knoten neu. Außerdem beantwortet der Server höchstens 300 Anfragen pro Minute von einer Adresse (`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`, `0`: keine Grenze).

Die Sitzung lebt nur in der Seite: Neuladen meldet ab. Das Administrator-Token gilt weiter und ist der Weg zurück, wenn Passwort oder zweiter Faktor verloren gehen.

## Studio bedienen

Die Sprache wird oben gewählt (acht Sprachen), neben dem Farbschema.

* **Übersicht**: alle Knoten, von denen der Server gehört hat, online oder offline.
* **Alarme**: die aktiven, die schwersten zuerst, mit Handlungshinweis, und der Verlauf.
* **Audiokette**: Pegel, Taktabweichung, empfangene und verlorene Pakete, Spitzenbegrenzer und RDS jedes Knotens. Als simuliert markierte Werte wurden nicht gemessen. Echte Knoten erreichen diese Ansicht nur über einen MQTT-Broker (`NEXUSWAVE_MQTT_URL`), und noch keine Knoten-Firmware veröffentlicht dorthin.
* **Konten**, **Updates**, **System** sowie **Hilfe und Info**.
* **RDS**: prüft die RDS-Einstellungen eines Senders, speichert sie in eine Datei und öffnet diese wieder. Ein angemeldeter Bediener, Techniker oder Administrator kann sie auch über den Server an einen RDS-Knoten senden, nach Wahl des Knotens und Bestätigung; die Antwort des Knotens erscheint bei den Befehlen an Knoten. Das Senden wurde nicht mit einem echten Knoten erprobt; NEXUSWAVE-NODE-RDS beschreibt die Einstellungen in `docs/RDS.md`, und der Hilfsträger wird auf seinem Chip noch nicht erzeugt.

In Studio kann ein angemeldeter Administrator, Techniker oder Bediener einen Knoten identifizieren und einen Sender stoppen (Neustart wird nur Administratoren und Technikern angeboten). Studio startet nie einen Sender.

## Alarme

Der Server speichert die Alarme, die man ihm sendet; er misst selbst nichts. **Quittieren löscht einen Alarm nicht**: Er bleibt aktiv, bis der Absender meldet, dass er vorbei ist.

NEXUSWAVE-MONITORING erzeugt sie: Stille, Pegel, Frequenzhub, Stereopilot, RDS-Einspeisung, Temperatur, Puffer, Paketverlust, Taktabweichung und fehlende Daten. Die Grenzwerte stehen in seiner `config/service.json`; es sind Startwerte für die Simulation, mit keinem Messgerät verglichen.

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<ihr-sende-token> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

Es liest die Messwerte von der Standardeingabe (eine Nachricht je Zeile) und mit `--chain` aus der Audiokette des Servers. Verlangt der Server ein Lese-Token, setzen Sie auch `NEXUSWAVE_READ_TOKEN`. `--dry-run` gibt nur aus. Eine erfundene Störung erzeugt `monitor_sim` aus NEXUSWAVE-NODE-MONITOR (CMake und ein C++17-Compiler):

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## Befehle an Knoten

Nur über die API (`POST /api/v1/nodes/{node_id}/commands`), mit angemeldetem Konto oder Administrator-Token und konfiguriertem MQTT-Broker. Die Befehle sind `identify`, `restart`, `transmitter.start` und `transmitter.stop`. `transmitter.start` schaltet HF ein und verlangt `"confirm": true`. Der Server sendet nie von sich aus einen Befehl.

**Noch keine Knoten-Firmware empfängt Befehle**, mit echten Platinen endet ein Befehl daher als `timed_out`. Das bedeutet, dass der Server nicht weiß, was geschehen ist, nicht dass nichts geschah. Der Knoten zur Sendersteuerung hat die Antwortlogik nur als Software auf einem PC, für eine simulierte Einschaltfolge; das Starten braucht zusätzlich eine örtliche Freigabe, die ab Werk aus ist.

## Sicherung, Updates und Diagnose

* **Sicherung** (Administrator): Konten und Knotenliste, verschlüsselt mit einer Passphrase von mindestens 12 Zeichen, die nirgends gespeichert wird. Alarme, Prüfprotokoll und `server.env` sind nicht enthalten: separat kopieren. Eine Wiederherstellung meldet alle ab.
* **Updates**: aus GitHub-Releases oder aus einer signierten Datei, beides **aus**, bis es in `server.env` und `maintenance.env` eingeschaltet wird (`docs/UPDATES.md` des Servers). Ein Paket ohne gültige Signatur mit dem auf dem Rechner hinterlegten Schlüssel wird abgelehnt; antwortet die neue Version nicht, wird zurückgesetzt.
* **System** (Administrator oder Techniker): Zustand, Serverprotokoll und eine Diagnosedatei ohne Geheimnisse und Adressen (sie nennt die Knoten). Die Neustart-Schaltfläche erscheint nur mit `NEXUSWAVE_RESTART=1`.

## Knoten

Die fünf Knoten (IP-MPX, RDS, AUDIO-PROCESSOR, MONITOR, TRANSMITTER-CONTROL) haben Firmware für die **Waveshare ESP32-P4-ETH**. Nichts davon lief auf einer Platine. `docs/FLASHING.md` jedes Repositorys beschreibt die Schritte: Images aus dem Workflow `Firmware build (manual)` holen, `SHA256SUMS` prüfen, Chip-Revision mit `esptool` ermitteln, das Image `-complete.bin` an Adresse 0 schreiben, serielle Schnittstelle mit 115200 Baud öffnen und `help`, `set`, `status` und `reboot` eingeben. Das Netzwerk nutzt DHCP, sofern keine feste Adresse gesetzt ist. Updates über das Netzwerk sind ab Werk aus.

Ein Knoten meldet sich nicht beim Server an: Er erscheint nicht in Studio. NODE-IP-MPX kann einen RTP-Audioeingang öffnen (UDP 5004, ab Werk aus), aber weder Audio noch HF verlässt die Platine.

## Bildschirm, Telefon und Uhr

* **Bildschirm** (Guition JC1060P470C): Liest über unverschlüsseltes HTTP die Audiokette, die Knoten und die Alarme vom Server; ohne eingeschaltete Bedieneraktionen liest er nur. Bauen Sie die Firmware mit dem Workflow `Firmware check` und folgen Sie `docs/SCREEN.md`; sichern Sie vorher den Flash-Speicher. Die Einstellungen samt WLAN-Passwort und Token werden unverschlüsselt gespeichert. Der Server einer Installation nimmt unverschlüsseltes HTTP nur auf dem eigenen Rechner an; so wie installiert kann ein Bildschirm im Netzwerk ihn also nicht erreichen. Ein angemeldeter Bediener wird nach 15 Minuten ohne Berührung abgemeldet (am Bildschirm einstellbar; 0: nie), und der Rolle Bediener wird kein Neustart eines Knotens angeboten.
* **Telefon** (Android 8 oder neuer): mit `./gradlew assembleDebug` bauen (Android SDK und JDK 21) und das APK installieren. HTTPS-Adresse (Port 18543) und Zertifikat-Fingerabdruck eingeben, dann anmelden. Zeigt Verbindung, Knoten, Alarme, Audio und RDS sowie Haupt- und Reservekette; berechtigte Rollen quittieren Alarme, geben Befehle, suchen und installieren Aktualisierungen und speichern eine Sicherung. Eine Sendung startet nur, wenn Sie sie auf der Befehlsseite erlauben und bestätigen.
* **Uhr**: mit `./gradlew -PnexuswaveWear :wear:assembleDebug` bauen und die APK installieren. Die Anwendung verbindet sich über HTTPS (Port 18543), nachdem Sie den Fingerabdruck des Zertifikats verglichen haben, meldet sich an oder übernimmt die vom Telefon gesendete Sitzung. Sie zeigt die Knoten, Audiopegel und RDS, die Alarme und die Ketten und quittiert nach Bestätigung einen Alarm, wenn die Rolle es darf; sie sendet keine Befehle an Knoten oder Ketten. Auf einer Uhr lief sie noch nicht.

## Updater und Werkzeuge

* **NEXUSWAVE-UPDATER** installiert und aktualisiert die Repositorys auf einem Computer (Python). Führen Sie einmal `build.bat` oder `./build.sh` aus, dann `run-gui.vbs` oder `./run.sh`; im Terminal `run.bat --cli status`. Aktualisiert wird nur, was Sie verlangen.
* **NEXUSWAVE-TOOLS**: Nach `python -m pip install .` sagt `python -m nexuswave_tools server`, ob ein Server antwortet und welche Knoten online sind.

## Audioprozessor

NEXUSWAVE-AUDIO-DSP enthält einen Audioprozessor in Software: Eingangsverstärkung, automatische Verstärkungsregelung, Dreiband-Kompressor und vorausschauender Spitzenbegrenzer, mit Anzeigen und den Profilen `safe` (Standard, nur der Begrenzer), `speech` und `music`. NODE-AUDIO-PROCESSOR setzt ihn hinter die Wahl zwischen Haupt- und Reservequelle. Heute läuft er nur in Programmen auf einem PC mit erfundenen Signalen: Die Platine verarbeitet kein Audio. Einstellungen: `docs/PROCESSOR.md` von AUDIO-DSP.

## Ports und Probleme

| Port | Verwendung |
|---|---|
| 18190 | Server, unverschlüsseltes HTTP, standardmäßig nur auf dem eigenen Rechner |
| 18543 | HTTPS einer Installation (Studio und API) |
| 5188 | Studio in der Entwicklung |

| Was Sie sehen | Was zu prüfen ist |
|---|---|
| Der Server startet nicht | eine Einstellung mit falschem Wert oder eine unlesbare Datendatei; die letzten Zeilen nennen sie |
| Studio meldet, der Server antworte nicht | ob der Server läuft und auf welchem Port |
| Studio verlangt ein Token oder eine Anmeldung | der Server verlangt sie zum Lesen |
| Zu viele Versuche (429) | eine Minute warten |
| Der Server will nicht im Netzwerk lauschen | ein Lese-Token setzen, oder `NEXUSWAVE_ALLOW_OPEN_READ=1`, wenn offenes Lesen akzeptabel ist |
| Gar keine Alarme | niemand sendet sie: NEXUSWAVE-MONITORING starten |
| Ein Befehl antwortet `no_broker` | `NEXUSWAVE_MQTT_URL` setzen |

Ohne HTTPS werden Passwörter und Tokens unverschlüsselt übertragen. Legen Sie sie nie in ein Repository. Mehr (auf Englisch): [Installation](INSTALL.md), [Ports und Einstellungen](CONFIGURATION.md) und [Sicherheitsgrundlage](SECURITY_BASELINE.md).
