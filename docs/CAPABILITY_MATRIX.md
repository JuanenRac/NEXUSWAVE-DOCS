# Capability matrix

Most repositories are functional, tried with automated tests and in simulation; the hardware repository is still scaffolding. On a bench, only the local screen, the server and Studio have been seen on real hardware, with no radio equipment; each README says what it has.

| Repository | Role | Stack | Family |
|---|---|---|---|
| NEXUSWAVE-DOCS | Technical documentation, brand and README generator | Markdown + Python | Documentation |
| NEXUSWAVE-CORE | Shared contracts, models and schemas | Python 3 + JSON Schema | Foundation |
| NEXUSWAVE-API | Formal and versioned HTTP, WebSocket and MQTT contract | OpenAPI + AsyncAPI, Python checks | Foundation |
| NEXUSWAVE-SDK | Client libraries of the API | TypeScript and Python | Foundation |
| NEXUSWAVE-TEST | Simulators, conformance vectors and test benches | Python 3 | Verification |
| NEXUSWAVE-AUDIO-DSP | Reusable DSP algorithms, MPX and RDS engines | C++17 + Python reference model | Foundation |
| NEXUSWAVE-FIRMWARE | Common embedded software for the nodes | C++17 (ESP-IDF proposed) | Foundation |
| NEXUSWAVE-NODE-IP-MPX | IP audio to stereo MPX and RDS node | C++17 / ESP-IDF | Nodes |
| NEXUSWAVE-NODE-RDS | Standalone or embedded RDS generation node | C++17, platform pending | Nodes |
| NEXUSWAVE-NODE-AUDIO-PROCESSOR | Audio processing and source redundancy node | C++17, platform pending | Nodes |
| NEXUSWAVE-NODE-MONITOR | Audio, MPX and RDS monitor and analyser node | C++17, platform pending | Nodes |
| NEXUSWAVE-NODE-TRANSMITTER-CONTROL | Transmitter telemetry, alarms and authorised control node | C++17, platform pending | Nodes |
| NEXUSWAVE-SERVER | API server: state, coordination of nodes and clients | Node.js 22+ / TypeScript / Docker | Core Services |
| NEXUSWAVE-NETWORK | Transport, discovery and secure communication | Python 3 | Core Services |
| NEXUSWAVE-MONITORING | Telemetry, health and alarm service used by the server | Python 3 | Core Services |
| NEXUSWAVE-UI | Shared web components and design rules | TypeScript + React 19 + CSS | Clients |
| NEXUSWAVE-STUDIO | Web console to manage one or several nodes | React 19 + TypeScript + Vite | Clients |
| NEXUSWAVE-HMI-LOCAL | Local touch screen of operation | C++17 / ESP-IDF | Clients |
| NEXUSWAVE-HMI-NETWORK | Networked 10.1 inch touch panel | C++17 / ESP-IDF | Clients |
| NEXUSWAVE-HARDWARE | Schematics, boards, reference data and analog MPX chain | EDA/CAD (tool not chosen) + Python checks | Hardware |
| NEXUSWAVE-TOOLS | Test, diagnosis, configuration and maintenance utilities | Python 3 command line | Tools |
| NEXUSWAVE-UPDATER | Detects, installs and updates the NEXUSWAVE repositories on the machine it runs on | Python 3.10+ (PySide6 optional) | Tools |
| NEXUSWAVE-ANDROID | Remote operation and monitoring from phone or tablet | Kotlin + Jetpack Compose | Clients |
| NEXUSWAVE-IOS | Remote operation and monitoring from an iPhone | Swift + SwiftUI | Clients |
| NEXUSWAVE-WATCH-ANDROID | State and alarms on a Wear OS watch | Kotlin + Wear OS | Clients |
