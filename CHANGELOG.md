# Changelog

## [Unreleased]

## [0.0.6] - New pictures and the network screen in the family documentation

- Screenshots: the network panel gets its own, and the caption of the Android picture says it shows made-up readings.
- Screenshots of the screen: the audio processor is added and the caption of the operator page says what it shows.
- NEXUSWAVE-HMI-NETWORK, the panel of its own on the network with a 10.1 inch screen, joins the README sources and the catalogue in eight languages.

- Project manifest: maturity `functional` and evidence `simulator`, shown by the README files and the banner. Tried with automated tests and simulation, not on real hardware.
- The README and banner generators read maturity and evidence from each manifest, with the wording for a repository seen on a bench in eight languages; the overview pages and manuals say what has been seen on real hardware.
- README of NEXUSWAVE-ANDROID in the sources: a test or an emergency alarm is started from the RDS page of the phone, with a ticked box and a confirmation; the RDS page is described.
- README of NEXUSWAVE-STUDIO: the updates page upgrades Debian packages and sends signed firmware to nodes.
- README of NEXUSWAVE-STUDIO: the RDS editor has five profiles, the new one being RDS2.
- Shared project tool: `ctest` runs with `--no-tests=error`, so a test build that registers no test fails instead of passing.
- Shared `.gitattributes`: the changelog is no longer merged with `merge=union`, which left entries repeated or in the wrong section.
- README sources: captions of the new screenshots of NEXUSWAVE-STUDIO and NEXUSWAVE-HMI-LOCAL in eight languages.

## [0.0.5] - README sources brought up to date

- README sources: the server switch that lets operators start an emergency alarm.
- README sources (eight languages): the configurable time limit of an emergency warning of RDS, and that any operator may end one.
- README sources of NEXUSWAVE-STUDIO (eight languages): traffic messages and emergency warnings in the RDS editor, and its current test count.
- README sources of NEXUSWAVE-ANDROID (eight languages): the warning banner and log and the server switches.
- README sources (eight languages): pairing a phone by QR and discovery of the server (with the installer step needed for the certificate fingerprint), the web panel of the nodes grouped by area, traffic messages and emergency warnings in the contract, server, SDK and nodes, the Transmitter area of Studio, and the current test counts of NEXUSWAVE-FIRMWARE, NEXUSWAVE-NODE-MONITOR, NEXUSWAVE-SERVER and NEXUSWAVE-STUDIO.
- README sources: NEXUSWAVE-AUDIO-DSP has traffic messages (TMC) and emergency warnings (EWS), off by default; its number of automated tests is up to date.

## [0.0.4] - README sources and shared tools brought up to date

- README source (eight languages): the two editor switches of the local screen are on as delivered.
- README sources of NEXUSWAVE-SDK: history settings, emission and silence logs, power timetable and setpoint, live RDS texts, and the number of tests.
- README sources (eight languages): the live texts of the RDS, the power timetable, the history setting, the emission log, the simulated readings of the nodes, the network audio toward AES67, the pictures of NEXUSWAVE-HMI-LOCAL and the current test counts.
- CI: a push starts the workflows only on `main`, so a pull request is no longer checked twice. GitHub Actions builds and tests only this repository; the checks that need other repositories are run on a development machine. The common workflows written for the family follow the same rule.
- README sources of NEXUSWAVE-STUDIO: the newer settings of the RDS editor and its preview, pictures of the RDS editor and of the history, and the number of automated tests, in eight languages.

- README sources of NEXUSWAVE-AUDIO-DSP and NEXUSWAVE-NODE-RDS: one RDS engine for the project, shared as a locked copy, and their test counts.
- README sources of NEXUSWAVE-STUDIO: captions and pictures of the new layout by areas and its test count.
- README sources of NEXUSWAVE-HMI-LOCAL: the extra theme picture is the light theme, as the screen now starts dark.
- README sources of NEXUSWAVE-MONITORING: the MQTT input (off unless configured) and its test count.
- `tools/sync_common.py`: the CI of NEXUSWAVE-TEST checks out NEXUSWAVE-CORE and names it in `NEXUSWAVE_CORE_DIR`.
- README sources (eight languages): the history of readings in API, SERVER, STUDIO and SDK, the RDS settings of Studio in the FM chain, and the current test counts.
- README sources of NEXUSWAVE-STUDIO: its test count, browser tests included.

- README sources of NEXUSWAVE-SDK: the node side of both clients and its test count.
- README sources of NEXUSWAVE-NETWORK: the encrypted transport with certificates on both sides (off unless configured, tried between two processes on one computer) and its test count; its `.gitignore` keeps certificates and keys out.
- Firmware base synchroniser (`tools/sync_firmware_base.py`): it follows the layout of each locked copy (headers, the platform component folder and the shared tests), adds the headers a carried file includes and no longer reports line endings as differences.
- Common files: newer pinned version of the CodeQL action, and the extra lines that single repositories need in `.gitignore` and `.gitattributes` are kept.
- README sources: the node monitor says what its MPX analyser and RDS decoder do (tried on simulated signals only), and the test counts of Studio, the test benches and this repository are those of the CI.
- README generator: the quick facts of each repository give the number of automated tests, from `tools/readme_src/tests.py`.
- README (eight languages): the quick facts give the number of automated tests.
- NEXUSWAVE-IOS, the iPhone application, in the list of repositories, with its README words in eight languages, its figures, its workflows on macOS (tests, build for the simulator and a manual unsigned build) and its launchers.
- README sources: the RDS settings can be sent from Studio through the server to an RDS node (not tried on real hardware).

### Changed

- The project manifest and the texts of the README files (eight languages) describe what the repository does today in place of calling it a skeleton.
- Manual (eight languages): an operator may not restart a node, the server limits each address to 300 requests a minute by default, the node orders panel of Studio, and the screen signs an idle operator out after 15 minutes.

## [0.0.3] - User manual, common documentation and screenshot sources

- README sources brought up to date in eight languages: the phone and watch apps connect to the server, the common base and the board images of the nodes, the new commands of NEXUSWAVE-TOOLS, the new components of NEXUSWAVE-UI and the lists of NEXUSWAVE-HARDWARE, the main and backup chains and the shared colour themes, the alarms and orders of the phone app and the new pages and pictures of the local screen and the alarms, chains and RDS of the watch app; the manual says what the screen, the phone app and the watch app do.
- User and installation manual in eight languages (`docs/MANUAL.md` and its translations): what works today and how to try it and install it. Nothing of it has been tried on real hardware.
- README sources: the broadcast audio processor of NEXUSWAVE-AUDIO-DSP and its node, the monitoring service, the alarms and the orders to nodes, in eight languages; the README of this repository links the manual.
- README texts of NEXUSWAVE-NODE-RDS and NEXUSWAVE-STUDIO: the RDS coder, its settings and the RDS editor.
- Common documentation: installation, ports and settings that have to agree, sequences and tests of the ecosystem; the interfaces and the threat model are now tables and the architecture has a diagram. Tests check the links, the capability matrix against the catalogue and, with the server next to it, the routes and ports named.

### Changed

- Screenshot entries for the NEXUSWAVE-HMI-LOCAL screens and for the accounts, second factor, updates and theme pictures of NEXUSWAVE-STUDIO, in eight languages.


- `sync_common.py`: the CI of NEXUSWAVE-SDK and NEXUSWAVE-TEST has a job that tests them against the current `main` of NEXUSWAVE-SERVER.
- The README sources of NEXUSWAVE-SERVER, NEXUSWAVE-STUDIO, NEXUSWAVE-API and NEXUSWAVE-ANDROID and the architecture, security, threat and decision documents say what is now in each: data kept across restarts, accounts with roles and an optional second factor, audit log, encrypted backup, read token, updates from GitHub releases or a signed package that are off by default, and colour themes. Nothing of it has been tried on real hardware.
- The default port of NEXUSWAVE-SERVER is now 18190 (it was 18090, which another program of the same machine uses); the defaults and examples here follow.
- The README sources of NEXUSWAVE-SDK and NEXUSWAVE-STUDIO say, in the eight languages, how each works with a server that asks for a read token.
- Pictures of the running software for the rest of the family: the `Screenshots` workflow and the scripts in `tools/screenshots/` take them again (command line programs and pages in a headless browser, the updater window, the Android and watch apps on emulators), with their captions in `tools/readme_src/screenshots.py`.
- The README generator can show pictures of the running software (`tools/readme_src/screenshots.py`), with a caption in the eight languages that says where the data comes from; NEXUSWAVE-STUDIO is the first.
- The figure generator takes `--repo` and `--check`, and the repository structure figures list only what git would publish, so local caches no longer get into them.

## [0.0.2] - First release

- The README generator writes the version of each repository, read from its manifest, instead of one number for the whole family; the compatibility and security pages no longer say that every repository is at 0.0.1 or that no release key is configured.
- The generator of the READMEs says that the updater ships the public release key of the family, in the eight languages.

- The README generator states the first pieces that FIRMWARE, HMI-LOCAL, NETWORK, NODE-AUDIO-PROCESSOR, NODE-MONITOR, NODE-RDS, NODE-TRANSMITTER-CONTROL, TEST and UPDATER already have, in the eight languages, and no longer says that the server uses MONITORING or that the audio processor uses AUDIO-DSP; the architecture, security, threat, interface and capability documents say what is only planned. The repository structure figures name the configuration folders.
- A synchroniser for the firmware base, `tools/sync_firmware_base.py`, with `--check` and `--apply`: it copies the headers of NEXUSWAVE-FIRMWARE into `core/base` of every repository that carries a locked copy, with LF endings, and rewrites the lock (version and sha256), with tests.
- The README generator states what the chain status work added to NEXUSWAVE-CORE (chain status contract and version compatibility), NEXUSWAVE-MONITORING (chain alarm rules and configuration file), NEXUSWAVE-UI (chain view component) and NEXUSWAVE-TOOLS (manifest check command), and that the NEXUSWAVE-STUDIO refresh interval and API errors are now configured and typed, in the eight languages, with the state line and state rows that say the work is partial and tried only in simulation.
- The README generator states what the audio chain work added to NEXUSWAVE-AUDIO-DSP (chain status model), NEXUSWAVE-NODE-IP-MPX (RTP audio input, buffer, chain status publisher), NEXUSWAVE-API (chain route and MQTT topic), NEXUSWAVE-SERVER (chain route and subscriber), NEXUSWAVE-STUDIO (chain view) and NEXUSWAVE-SDK (chain client), in the eight languages, with a state line and state rows that say the work is partial and tried only in simulation.
- The decisions list the audio over IP format and where the audio chain status is published, served and read.
- The README generator states that NEXUSWAVE-AUDIO-DSP has an optional peak limiter for the composite, off by default, in the status row and the feature list, in the eight languages.
- The README generator states what NEXUSWAVE-AUDIO-DSP now does: sources at 44.1, 48, 88.2 and 96 kHz, PS and RadioText with the whole basic RDS character set, and RDS sent only once a programme identification is set.
- The decisions list the supported source rates and that a programme identification is enough to start RDS, even with an empty programme name.
- The README generator describes NEXUSWAVE-AUDIO-DSP as what it is now, a first generation prototype measured only in simulation, instead of a skeleton.

### Added

- NEXUSWAVE-UPDATER in the README generator, the catalog, the version lock and the capability matrix.

### Changed

- The banner has the same composition as in the sister ecosystem: the emblem on the left, the name, the group and the technologies.
- The name and e-mail of the author are now in the file headers and in an author section of the README in the eight languages.
- The manifest of this repository states `evidence` and `hardware_bound`.
- The shared validator requires `evidence` and `hardware_bound` in the project manifest.
- The workflows use the newer pinned versions of the actions they call.

## [0.0.1]

- Repository skeleton: manifest, documentation in eight languages, shared checks and CI.
- Technical documentation, brand and README generator: first minimal structure with its tests.
