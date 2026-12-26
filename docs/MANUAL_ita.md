# Manuale d'uso e di installazione di NEXUSWAVE

[English](MANUAL.md) | [Español](MANUAL_spa.md) | [Deutsch](MANUAL_deu.md) | [Français](MANUAL_fra.md) | **Italiano** | [日本語](MANUAL_jpn.md) | [简体中文](MANUAL_zho.md) | [Português](MANUAL_por.md)

## Prima di cominciare

* Questo manuale descrive il ramo `main` dei repository dopo la versione 0.0.2. **Gran parte non è in nessuna versione pubblicata**: i pacchetti 0.0.2 sono precedenti (il pacchetto del server 0.0.2 non va bene per l'installatore), quindi si compila dai sorgenti.
* **Molto poco è stato provato su hardware reale**: al banco, il firmware dello schermo si avvia e mostra le sue pagine, e server e Studio funzionano su un Raspberry Pi Compute Module 5; nessuna scheda dei nodi e nessun trasmettitore sono stati provati. I dati radio visibili oggi sono simulati.
* NEXUSWAVE lavora con il segnale MPX in banda base. Non genera né amplifica RF. Le protezioni critiche sono fisiche o in un controllore indipendente, e nessun ruolo né comando le scavalca.

## Cosa si può usare oggi

| Parte | Cosa fa oggi |
|---|---|
| NEXUSWAVE-SERVER | conserva nodi, allarmi, comandi e account; API HTTP e WebSocket |
| NEXUSWAVE-STUDIO | console web: nodi, allarmi, catena audio, account, aggiornamenti, sistema |
| NEXUSWAVE-MONITORING | un programma che genera allarmi dalle letture dei nodi |
| Firmware dei nodi (ESP32-P4-ETH) | rete, impostazioni dalla porta seriale e aggiornamenti firmati; la funzione di ogni nodo non gira sulla scheda (NODE-IP-MPX calcola la sua catena audio e la scarta) |
| NEXUSWAVE-HMI-LOCAL | stato, allarmi e, se attivate, azioni dell'operatore su uno schermo da 7 pollici; non eseguito sulla scheda |
| NEXUSWAVE-HMI-NETWORK | lo stesso su un pannello autonomo da 10,1 pollici in rete; non eseguito sulla scheda |
| NEXUSWAVE-ANDROID | app del telefono: stato, allarmi, catene e comandi confermati; nessuna release, va compilata |
| NEXUSWAVE-IOS | app per iPhone, adattamento di quella del telefono: stato, allarmi, catene e comandi confermati; va compilata, non provata su un iPhone |
| NEXUSWAVE-WATCH-ANDROID | stato, allarmi, catene e RDS; riconosce gli allarmi dopo una conferma; nessuna release, si compila dai sorgenti |
| NEXUSWAVE-AUDIO-DSP | librerie: MPX, RDS e un processore audio per radiodiffusione; senza interfaccia propria |

## Provarlo su un solo computer

Servono git e Node.js 22 o successivo. Clonate NEXUSWAVE-SERVER e NEXUSWAVE-STUDIO uno accanto all'altro.

1. Avviate il server con dati di catena inventati. I due token sono stringhe vostre di almeno 24 caratteri, diverse tra loro. Linux o macOS:

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<il-vostro-token-amministratore> NEXUSWAVE_INGEST_TOKEN=<il-vostro-token-di-invio> npm start
   ```

   In Windows PowerShell impostate prima ogni variabile (`$env:NEXUSWAVE_SIMULATE_CHAIN="1"`, ecc.) e poi eseguite `npm start`. Il server risponde su `http://127.0.0.1:18190`, solo su questo computer. Legge le impostazioni dall'ambiente; `.env.example` le elenca tutte.

2. In un secondo terminale avviate Studio e aprite `http://127.0.0.1:5188`:

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. Per vedere nodi nell'elenco, clonate NEXUSWAVE-TEST (Python 3.11 o successivo) e inviate battiti simulati, con lo stesso token di invio in `NEXUSWAVE_INGEST_TOKEN`:

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Installare su una macchina Linux

Per una macchina con systemd che resta accesa. Provato su macchine usa e getta di GitHub Actions, non su hardware arm64 reale. Servono Node.js 22 o successivo con npm, `openssl`, `tar` e l'accesso al registro npm.

1. Create i due pacchetti da `main`, con la versione indicata in `nexuswave.project.json` (qui 0.0.2):

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. Guardate cosa farebbe l'installatore. Non cambia nulla:

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. Installate con la stessa riga, senza `--plan` e con `sudo` davanti. Avvisa che manca `SHA256SUMS`, perché i pacchetti li avete creati voi.

Senza `--lan`, Studio risponde solo sulla macchina stessa. L'installatore non tocca il firewall: aprite voi la porta TCP 18543 se ne avete uno. Alla fine stampa l'indirizzo e l'impronta SHA-256 del certificato creato; confrontatela con quella mostrata dal browser prima di accettarlo.

I programmi vanno in `/opt/nexuswave`, i dati in `/var/lib/nexuswave`, le impostazioni in `/opt/nexuswave/etc`. I servizi sono `nexuswave-server`, `nexuswave-web` e `nexuswave-maintenance`. Per vedere cosa è successo: `journalctl -u nexuswave-server -u nexuswave-web`. Come rimuoverlo: `docs/DEPLOY.md` del server.

## Account e ruoli

Non esiste un account predefinito. Un'installazione richiede l'accesso per leggere.

1. Prendete il token di amministratore: `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env` (sul vostro computer è quello scelto da voi).
2. In Studio aprite **Account**, usate il campo del token di amministratore e create il primo account, che deve essere un amministratore. Le password hanno da 12 a 128 caratteri.
3. Accedete. Ognuno può attivare un **secondo fattore** (spento in origine) con un'applicazione di autenticazione e deve conservare i dieci codici di recupero mostrati una sola volta.

| Ruolo | Legge | Riconosce allarmi, invia comandi | Registro di controllo, pannello sistema, cerca aggiornamenti | Account, installa aggiornamenti, copia |
|---|---|---|---|---|
| amministratore | sì | sì | sì | sì |
| tecnico | sì | sì | sì | no |
| operatore | sì | sì | no | no |
| osservatore | sì | no | no | no |

Un operatore invia tutti i comandi tranne `restart`: solo un amministratore o un tecnico riavvia un nodo. Inoltre il server risponde al massimo a 300 richieste al minuto di uno stesso indirizzo (`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`, `0`: nessun limite).

La sessione vive solo nella pagina: ricaricando si esce. Il token di amministratore resta valido ed è il modo di rientrare se si perde una password o un secondo fattore.

## Usare Studio

La lingua si sceglie in alto (otto lingue), accanto al tema di colori.

* **Panoramica**: tutti i nodi di cui il server ha notizia, in linea o fuori linea.
* **Allarmi**: quelli attivi, i peggiori per primi, con cosa fare, e la cronologia.
* **Catena audio**: livello, deriva del clock, pacchetti ricevuti e persi, limitatore di picco e RDS di ogni nodo. I valori indicati come simulati non sono stati misurati. I nodi reali arrivano in questa vista solo tramite un broker MQTT (`NEXUSWAVE_MQTT_URL`), e nessun firmware di nodo vi pubblica ancora.
* **Account**, **Aggiornamenti**, **Sistema** e **Aiuto e informazioni**.
* **RDS**: controlla le impostazioni RDS di un'emittente, le salva in un file e lo riapre. Un operatore, tecnico o amministratore connesso può anche inviarle a un nodo RDS tramite il server, dopo aver scelto il nodo e confermato; la risposta del nodo compare tra gli ordini ai nodi. L'invio non è stato provato con un nodo reale; NEXUSWAVE-NODE-RDS descrive le impostazioni in `docs/RDS.md`, e la sottoportante non è ancora generata sul suo chip.

In Studio un amministratore, tecnico o operatore che ha effettuato l'accesso può identificare un nodo e fermare un trasmettitore (il riavvio è offerto solo ad amministratori e tecnici). Studio non avvia mai un trasmettitore.

## Allarmi

Il server conserva gli allarmi che gli vengono inviati; non misura nulla da sé. **Riconoscere un allarme non lo cancella**: resta attivo finché chi l'ha generato non dice che è finito.

NEXUSWAVE-MONITORING li genera: silenzio, livello, deviazione di frequenza, pilota stereo, iniezione RDS, temperatura, buffer, perdita di pacchetti, deriva del clock e mancanza di dati. I limiti sono nel suo `config/service.json`; sono valori di partenza per la simulazione, non confrontati con alcuno strumento.

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<il-vostro-token-di-invio> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

Prende le letture dall'ingresso standard (un messaggio per riga) e, con `--chain`, dalla catena audio del server. Se il server chiede un token di lettura, impostate anche `NEXUSWAVE_READ_TOKEN`. `--dry-run` stampa soltanto. Un guasto inventato si produce con `monitor_sim` di NEXUSWAVE-NODE-MONITOR (CMake e un compilatore C++17):

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## Comandi ai nodi

Solo tramite l'API (`POST /api/v1/nodes/{node_id}/commands`), con un account connesso o il token di amministratore, e con un broker MQTT configurato. I comandi sono `identify`, `restart`, `transmitter.start` e `transmitter.stop`. `transmitter.start` accende la RF e richiede `"confirm": true`. Il server non invia mai un comando di sua iniziativa.

**Nessun firmware di nodo riceve ancora comandi**, quindi con schede reali un comando finisce in `timed_out`. Significa che il server non sa cosa è successo, non che non sia successo nulla. Il nodo di controllo del trasmettitore ha la logica di risposta solo come software su PC, su una sequenza di accensione simulata; l'avvio richiede inoltre un permesso locale spento in origine.

## Copia, aggiornamenti e diagnostica

* **Copia** (amministratore): account ed elenco dei nodi, cifrati con una frase segreta di almeno 12 caratteri che non viene conservata. Allarmi, registro di controllo e `server.env` non sono inclusi: copiateli a parte. Un ripristino disconnette tutti.
* **Aggiornamenti**: dalle release di GitHub o da un file firmato, entrambi **spenti** finché non si attivano in `server.env` e `maintenance.env` (`docs/UPDATES.md` del server). Un pacchetto senza firma valida della chiave impostata sulla macchina viene rifiutato; se la nuova versione non risponde, si torna alla precedente.
* **Sistema** (amministratore o tecnico): stato, registro del server e un file di diagnostica senza segreti né indirizzi (nomina i nodi). Il pulsante di riavvio compare solo con `NEXUSWAVE_RESTART=1`.

## Nodi

I cinque nodi (IP-MPX, RDS, AUDIO-PROCESSOR, MONITOR, TRANSMITTER-CONTROL) hanno il firmware per la **Waveshare ESP32-P4-ETH**. Nulla di ciò è stato eseguito su una scheda. Il `docs/FLASHING.md` di ogni repository riporta i passi: scaricate le immagini dal workflow `Firmware build (manual)`, verificate `SHA256SUMS`, trovate la revisione del chip con `esptool`, scrivete l'immagine `-complete.bin` all'indirizzo 0, aprite la porta seriale a 115200 baud e digitate `help`, `set`, `status` e `reboot`. La rete usa DHCP se non si imposta un indirizzo fisso. Gli aggiornamenti via rete sono spenti in origine.

Un nodo non si annuncia al server: non comparirà in Studio. NODE-IP-MPX può aprire un ingresso audio RTP (UDP 5004, spento in origine), ma dalla scheda non esce audio né RF.

## Schermo, telefono e orologio

* **Schermo** (Guition JC1060P470C): Legge dal server, in HTTP non cifrato, la catena audio, i nodi e gli allarmi; legge soltanto finché non si attivano le azioni dell'operatore. Compilate con il workflow `Firmware check` e seguite `docs/SCREEN.md`; salvate prima una copia della flash. Le impostazioni, con la password del Wi-Fi e il token, sono memorizzate in chiaro. Il server di un'installazione accetta HTTP non cifrato solo sulla propria macchina: così come viene installato, uno schermo in rete non può raggiungerlo. La sessione dell'operatore si chiude dopo 15 minuti senza tocchi (si imposta sullo schermo; 0: mai) e al ruolo operatore non viene offerto il riavvio di un nodo.
* **Telefono** (Android 8 o successivo): compilate con `./gradlew assembleDebug` (SDK Android e JDK 21) e installate l'APK. Inserite l'indirizzo HTTPS (porta 18543) e l'impronta del certificato, poi accedete. Mostra il collegamento, i nodi, gli allarmi, l'audio e l'RDS e le catene principale e di riserva; i ruoli autorizzati riconoscono gli allarmi, danno comandi, cercano e installano aggiornamenti e salvano un backup. Una trasmissione parte solo se la consenti nella pagina dei comandi e la confermi.
* **Orologio**: compila con `./gradlew -PnexuswaveWear :wear:assembleDebug` e installa l'APK. Si collega in HTTPS (porta 18543) dopo il confronto dell'impronta del certificato, accede o prende la sessione inviata dal telefono. Mostra i nodi, i livelli audio e l'RDS, gli allarmi e le catene, e riconosce un allarme dopo una conferma se il ruolo lo consente; non invia comandi a nodi né a catene. Non è stata eseguita su un orologio.

## Aggiornatore e strumenti

* **NEXUSWAVE-UPDATER** installa e aggiorna i repository su un computer (Python). Eseguite una volta `build.bat` o `./build.sh`, poi `run-gui.vbs` o `./run.sh`; in un terminale, `run.bat --cli status`. Aggiorna solo ciò che chiedete.
* **NEXUSWAVE-TOOLS**: dopo `python -m pip install .`, `python -m nexuswave_tools server` dice se un server risponde e quali nodi sono in linea.

## Processore audio

NEXUSWAVE-AUDIO-DSP ha un processore audio software: guadagno d'ingresso, controllo automatico del guadagno, compressore a tre bande e limitatore di picco con anticipo, con indicatori e i profili `safe` (predefinito, solo il limitatore), `speech` e `music`. NODE-AUDIO-PROCESSOR lo pone dopo la scelta tra sorgente principale e di riserva. Oggi funziona solo in programmi su PC con segnali inventati: la scheda non elabora audio. Impostazioni: `docs/PROCESSOR.md` di AUDIO-DSP.

## Porte e problemi

| Porta | Uso |
|---|---|
| 18190 | server, HTTP non cifrato, in origine solo sulla propria macchina |
| 18543 | HTTPS di un'installazione (Studio e API) |
| 5188 | Studio in sviluppo |

| Cosa vedete | Cosa controllare |
|---|---|
| Il server non parte | un'impostazione con valore errato o un file di dati illeggibile; le ultime righe dicono quale |
| Studio dice che il server non risponde | che il server sia in funzione e su quale porta |
| Studio chiede un token o l'accesso | il server lo richiede per leggere |
| Troppi tentativi (429) | attendete un minuto |
| Il server rifiuta di ascoltare in rete | impostate un token di lettura, o `NEXUSWAVE_ALLOW_OPEN_READ=1` se accettate la lettura aperta |
| Nessun allarme | nessuno li invia: avviate NEXUSWAVE-MONITORING |
| Un comando risponde `no_broker` | impostate `NEXUSWAVE_MQTT_URL` |

Senza HTTPS, password e token viaggiano in chiaro. Non metteteli mai in un repository. Altri dettagli (in inglese): [installazione](INSTALL.md), [porte e impostazioni](CONFIGURATION.md) e [base di sicurezza](SECURITY_BASELINE.md).
