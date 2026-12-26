# NEXUSWAVE user and installation manual

**English** | [Español](MANUAL_spa.md) | [Deutsch](MANUAL_deu.md) | [Français](MANUAL_fra.md) | [Italiano](MANUAL_ita.md) | [日本語](MANUAL_jpn.md) | [简体中文](MANUAL_zho.md) | [Português](MANUAL_por.md)

## Before you start

* This manual describes the `main` branch of the repositories after version 0.0.2. **Much of it is not in any published release**: the 0.0.2 packages are older (the 0.0.2 server package cannot be used with the installer), so you build from source.
* **Little has been tried on real hardware**: on a bench, the screen firmware starts and shows its pages, and the server and Studio run on a Raspberry Pi Compute Module 5; no node board and no transmitter have been tried. The radio data you see today is simulated.
* NEXUSWAVE works with the MPX baseband signal. It does not generate or amplify RF. Critical protections are physical or in an independent controller, and no role or order overrides them.

## What you can use today

| Piece | What it does today |
|---|---|
| NEXUSWAVE-SERVER | keeps nodes, alarms, orders and accounts; HTTP API and WebSocket |
| NEXUSWAVE-STUDIO | web console: nodes, alarms, audio chain, accounts, updates, system |
| NEXUSWAVE-MONITORING | a program that raises alarms from the readings of the nodes |
| Node firmware (ESP32-P4-ETH) | network, settings on the serial port and signed updates; the function of each node is not running on the board (NODE-IP-MPX computes its audio chain and discards it) |
| NEXUSWAVE-HMI-LOCAL | status, alarms and, when switched on, operator actions on a 7-inch screen; not run on the board |
| NEXUSWAVE-HMI-NETWORK | the same on a stand-alone 10.1 inch panel over the network; not run on the board |
| NEXUSWAVE-ANDROID | phone app: state, alarms, chains and confirmed orders; no release, built from source |
| NEXUSWAVE-IOS | iPhone app, a port of the phone app: state, alarms, chains and confirmed orders; built from source, not tried on an iPhone |
| NEXUSWAVE-WATCH-ANDROID | state, alarms, chains and RDS; acknowledges alarms after a confirmation; no release, built from source |
| NEXUSWAVE-AUDIO-DSP | libraries: MPX, RDS and a broadcast audio processor; no screen of its own |

## Try it on one computer

You need git and Node.js 22 or later. Clone NEXUSWAVE-SERVER and NEXUSWAVE-STUDIO side by side.

1. Start the server with made-up chain data. The two tokens are words of your own of 24 characters or more, different from each other. Linux or macOS:

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<your-administrator-token> NEXUSWAVE_INGEST_TOKEN=<your-ingest-token> npm start
   ```

   In Windows PowerShell set each one first (`$env:NEXUSWAVE_SIMULATE_CHAIN="1"`, and so on) and then run `npm start`. The server answers on `http://127.0.0.1:18190`, only on this computer. It reads its settings from the environment; `.env.example` lists them all.

2. In a second terminal start Studio and open `http://127.0.0.1:5188`:

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. To see nodes in the list, clone NEXUSWAVE-TEST (Python 3.11 or later) and send simulated heartbeats, with the same ingest token in `NEXUSWAVE_INGEST_TOKEN`:

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Install on a Linux machine

For a machine with systemd that stays on. It has been tried on throwaway machines of GitHub Actions, not on real arm64 hardware. You need Node.js 22 or later with npm, `openssl`, `tar` and access to the npm registry.

1. Build the two packages from `main`, with the version that `nexuswave.project.json` says (here 0.0.2):

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. Look at what the installer would do. It changes nothing:

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. Install with the same line, without `--plan` and with `sudo` in front. It warns that there is no `SHA256SUMS`, because you built the packages yourself.

Without `--lan` Studio answers only on the machine itself. The installer does not touch the firewall: open TCP 18543 yourself if you have one. At the end it prints the address and the SHA-256 fingerprint of the certificate it made; compare it with the one the browser shows before you accept it.

Programs go to `/opt/nexuswave`, data to `/var/lib/nexuswave`, settings to `/opt/nexuswave/etc`. The services are `nexuswave-server`, `nexuswave-web` and `nexuswave-maintenance`. To see what happened: `journalctl -u nexuswave-server -u nexuswave-web`. How to remove it: `docs/DEPLOY.md` of the server.

## Accounts and roles

There is no default account. An installation asks for a sign-in to read.

1. Get the administrator token: `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env` (on your own computer, it is the one you chose).
2. In Studio, open **Accounts**, use the field for the administrator token and create the first account, which must be an administrator. Passwords have 12 to 128 characters.
3. Sign in. Each person can turn on a **second factor** (off by default) with an authenticator application, and must save the ten recovery codes shown once.

| Role | Reads | Acknowledges alarms, sends orders | Audit log, system panel, look for updates | Accounts, install updates, backup |
|---|---|---|---|---|
| administrator | yes | yes | yes | yes |
| technician | yes | yes | yes | no |
| operator | yes | yes | no | no |
| observer | yes | no | no | no |

An operator sends every order except `restart`: only an administrator or a technician restarts a node. The server also answers at most 300 requests a minute to one address (`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`, `0`: no limit).

The session lives only in the page: reloading signs you out. The administrator token keeps working and is the way back in if a password or a second factor is lost.

## Using Studio

The language is chosen at the top (eight languages), beside the colour theme.

* **Overview**: every node the server has heard of, online or offline.
* **Alarms**: the active ones, worst first, with what to do, and the history.
* **Audio chain**: level, clock drift, packets received and lost, peak limiter and RDS of each node. Values marked as simulated were not measured. Real nodes reach this view only through an MQTT broker (`NEXUSWAVE_MQTT_URL`), and no node firmware publishes to it yet.
* **Accounts**, **Updates**, **System**, and **Help and about**.
* **RDS**: checks the RDS settings of a station, saves them to a file and opens it again. A signed in operator, technician or administrator can also send them to an RDS node through the server, after choosing the node and confirming; the answer of the node appears with the node orders. Sending has not been tried with a real node; NEXUSWAVE-NODE-RDS describes the settings in `docs/RDS.md`, and the subcarrier is not generated on its chip yet.

In Studio, a signed-in administrator, technician or operator can identify a node and stop a transmitter (restart is offered to administrators and technicians only). Studio never starts a transmitter.

## Alarms

The server keeps alarms that are sent to it; it does not measure anything itself. **Acknowledging does not clear an alarm**: it stays until whoever raised it says it is over.

NEXUSWAVE-MONITORING raises them: silence, level, frequency deviation, stereo pilot, RDS injection, temperature, buffer, packet loss, clock drift and lost data. The limits are in its `config/service.json`; they are starting values for the simulation, compared with no instrument.

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<your-ingest-token> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

It takes the readings from standard input (one message per line) and, with `--chain`, from the audio chain of the server. With a server that asks for a read token, set `NEXUSWAVE_READ_TOKEN` too. `--dry-run` only prints. A made-up fault can be produced with `monitor_sim` of NEXUSWAVE-NODE-MONITOR (CMake and a C++17 compiler):

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## Orders to nodes

Only through the API (`POST /api/v1/nodes/{node_id}/commands`) with a signed-in account or the administrator token, and an MQTT broker configured. The orders are `identify`, `restart`, `transmitter.start` and `transmitter.stop`. `transmitter.start` switches RF on and needs `"confirm": true`. The server never sends an order by itself.

**No node firmware receives orders yet**, so with real boards an order ends as `timed_out`. That means the server does not know what happened, not that nothing happened. The transmitter control node has the answering logic only in software on a PC, on a simulated power sequence; starting also needs a local permission that is off by default.

## Backup, updates and diagnostics

* **Backup** (administrator): accounts and node list, encrypted with a passphrase of 12 characters or more that is not kept anywhere. Alarms, audit log and `server.env` are not in it: copy them apart. A restore signs everybody out.
* **Updates**: from GitHub releases or from a signed file, both **off** until switched on in `server.env` and `maintenance.env` (`docs/UPDATES.md` of the server). A package without a valid signature of the key set on the machine is refused; a new version that does not answer is rolled back.
* **System** (administrator or technician): health, server log and a diagnostics file without secrets or addresses (it does name the nodes). The restart button appears only with `NEXUSWAVE_RESTART=1`.

## Nodes

The five nodes (IP-MPX, RDS, AUDIO-PROCESSOR, MONITOR, TRANSMITTER-CONTROL) have firmware for the **Waveshare ESP32-P4-ETH**. None of it has run on a board. `docs/FLASHING.md` of each repository has the steps: get the images from its `Firmware build (manual)` workflow, check `SHA256SUMS`, find the chip revision with `esptool`, write the `-complete.bin` image at address 0, open the serial port at 115200 baud and type `help`, `set`, `status` and `reboot`. The network is DHCP unless a fixed address is set. Updates over the network are off by default.

A node does not announce itself to the server: it will not appear in Studio. NODE-IP-MPX can open an RTP audio input (UDP 5004, off by default) but no audio or RF leaves the board.

## Screen, phone and watch

* **Screen** (Guition JC1060P470C): shows the audio chain, the nodes and the alarms read from the server over plain HTTP; it only reads unless the operator actions are switched on. Build it with the `Firmware check` workflow and follow `docs/SCREEN.md`; keep a copy of the flash first. Its settings, with the Wi-Fi password and the token, are stored unencrypted. The server of an installation listens in plain HTTP only on its own machine, so a screen on the network cannot reach it as installed; this has not been solved yet. A signed-in operator is signed out after 15 minutes without a touch (set on the screen; 0: never), and restarting a node is not offered to the operator role.
* **Phone** (Android 8 or later): build with `./gradlew assembleDebug` (Android SDK and JDK 21) and install the APK. Enter the HTTPS address (port 18543) and the certificate fingerprint, then sign in. It shows the link, the nodes, the alarms, the audio and RDS and the main and backup chains; the roles that may do it acknowledge alarms, give orders, check and install updates and save a backup. A transmission is only started after you allow it on the orders page and confirm it.
* **Watch**: build with `./gradlew -PnexuswaveWear :wear:assembleDebug` and install the APK. It connects over HTTPS (port 18543) after you compare the certificate fingerprint, signs in or takes the session sent by the phone. It shows the nodes, the audio levels and RDS, the alarms and the chains, and acknowledges an alarm after a confirmation if the role may; it sends no order to a node or a chain. It has not run on a watch.

## Updater and tools

* **NEXUSWAVE-UPDATER** installs and updates the repositories on a computer (Python). Run `build.bat` or `./build.sh` once, then `run-gui.vbs` or `./run.sh`; in a terminal, `run.bat --cli status`. It only updates what you ask for.
* **NEXUSWAVE-TOOLS**: after `python -m pip install .`, `python -m nexuswave_tools server` says whether a server answers and which nodes are online.

## Audio processor

NEXUSWAVE-AUDIO-DSP has a software audio processor: input gain, automatic gain control, three-band compressor and look-ahead peak limiter, with meters and the profiles `safe` (default, only the limiter), `speech` and `music`. NODE-AUDIO-PROCESSOR puts it after the choice between a main and a backup source. Today it runs only in programs on a PC with made-up signals: the board does not process any audio. Settings: `docs/PROCESSOR.md` of AUDIO-DSP.

## Ports and problems

| Port | Use |
|---|---|
| 18190 | server, plain HTTP, only on its own machine by default |
| 18543 | HTTPS of an installation (Studio and API) |
| 5188 | Studio in development |

| What you see | What to check |
|---|---|
| The server does not start | a setting with a wrong value, or a data file that cannot be read; its last lines say which |
| Studio says the server does not answer | that the server runs and on which port |
| Studio asks for a token or a sign-in | the server requires it to read |
| Too many attempts (429) | wait a minute |
| The server refuses to listen on the network | set a read token, or `NEXUSWAVE_ALLOW_OPEN_READ=1` if you accept open reading |
| No alarms at all | nobody is sending them: run NEXUSWAVE-MONITORING |
| An order answers `no_broker` | set `NEXUSWAVE_MQTT_URL` |

Without HTTPS, passwords and tokens travel unencrypted. Never put them in a repository. More detail: [installation](INSTALL.md), [ports and settings](CONFIGURATION.md) and [security baseline](SECURITY_BASELINE.md).
