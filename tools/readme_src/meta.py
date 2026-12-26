"""NEXUSWAVE - the public facts of every repository (manifest fields, diagram and badges).

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
The texts in eight languages are in text_a.py, text_b.py and text_c.py.
"""

VERSION = "0.0.1"
PREFIX = "NEXUSWAVE-"


def _r(role, stack, tech, target, family, build, inputs, modules, outputs, parent=None):
    return {"role": role, "stack": stack, "technologies": tech.split(", "), "target": target, "family": family,
            "build": build, "inputs": inputs.split(", "), "modules": modules.split(", "), "outputs": outputs.split(", "),
            "parent": parent}


PY = "python -m unittest discover -s tests"
CPP = "cmake -S tests -B build/tests && cmake --build build/tests && ctest --test-dir build/tests"
NODE = "npm run typecheck && npm test && npm run build"

REPOS = {
    "DOCS": _r("Technical documentation, brand and README generator", "Markdown + Python", "Markdown, Python, SVG",
               "Development computer and CI", "Documentation", PY,
               "Contracts from CORE, Repository facts", "README generator, Brand builder, Figure builder, Shared checks", "READMEs, Banners, Catalog"),
    "CORE": _r("Shared contracts, models and schemas", "Python 3 + JSON Schema", "Python, JSON Schema",
               "Any computer with Python 3.11+", "Foundation", PY,
               "Contract decisions", "Envelope, Schemas, MQTT topics, Conformance cases", "API, Server, Nodes, Clients"),
    "API": _r("Formal and versioned HTTP, WebSocket and MQTT contract", "OpenAPI + AsyncAPI, Python checks", "OpenAPI, AsyncAPI, Python",
              "Any computer with Python 3.11+", "Foundation", PY,
              "CORE schemas", "Server OpenAPI, Node OpenAPI, Events AsyncAPI", "Server, Nodes, SDK, Clients"),
    "SDK": _r("Client libraries of the API", "TypeScript and Python", "TypeScript, Python",
              "Applications that integrate with NEXUSWAVE-SERVER", "Foundation", NODE,
              "Your application", "TypeScript client, Python client", "NEXUSWAVE-SERVER"),
    "TEST": _r("Simulators, conformance vectors and test benches", "Python 3", "Python, Docker",
               "Development computer", "Verification", PY,
               "CORE contract", "Node simulator, Signal vectors, Command line", "Server, Studio, DSP tests"),
    "AUDIO-DSP": _r("Reusable DSP algorithms, MPX and RDS engines", "C++17 + Python reference model", "C++17, Python",
                    "Portable: PC tests now, embedded targets later", "Foundation", CPP,
                    "Audio samples, RDS data",
                    "Level meter, Pre-emphasis and audio low-pass, Stereo MPX generator, RDS groups and modulator, Reference model and analyser",
                    "MPX baseband samples"),
    "FIRMWARE": _r("Common embedded software for the nodes", "C++17 (ESP-IDF proposed)", "C++17, ESP-IDF, MQTT",
                   "First candidate: ESP32-P4", "Foundation", CPP,
                   "Node settings, CORE contract", "Topic builder, Command guard, Health state", "Node firmwares"),
    "NODE-IP-MPX": _r("IP audio to stereo MPX and RDS node", "C++17 / ESP-IDF", "C++17, ESP-IDF, MQTT, HTTP, WebSocket",
                      "Candidate: ESP32-P4 board (not decided)", "Nodes", CPP,
                      "IP audio stream, Server over HTTP and MQTT", "Source supervision, Processing, MPX and RDS", "Analog MPX output"),
    "NODE-RDS": _r("Standalone or embedded RDS generation node", "C++17, platform pending", "C++17, MQTT",
                   "Platform not chosen", "Nodes", CPP,
                   "Programme data, Server over MQTT", "Data profiles, Group scheduler", "RDS subcarrier data"),
    "NODE-AUDIO-PROCESSOR": _r("Audio processing and source redundancy node", "C++17, platform pending", "C++17, MQTT",
                               "Platform not chosen", "Nodes", CPP,
                               "Primary and backup sources", "Source selector, Processing chain", "Processed audio"),
    "NODE-MONITOR": _r("Audio, MPX and RDS monitor and analyser node", "C++17, platform pending", "C++17, MQTT",
                       "Platform not chosen", "Nodes", CPP,
                       "Audio, MPX and demodulated FM", "Level and pilot measurement, Capture", "Measurements and alarms"),
    "NODE-TRANSMITTER-CONTROL": _r("Transmitter telemetry, alarms and authorised control node", "C++17, platform pending", "C++17, MQTT",
                                   "Platform not chosen", "Nodes", CPP,
                                   "Transmitter signals, Server commands", "State machine, Interlocks, Alarms", "Authorised control orders"),
    "SERVER": _r("API server: state, coordination of nodes and clients", "Node.js 22+ / TypeScript / Docker", "TypeScript, Express, WebSocket, MQTT, Docker",
                 "Linux computer with Node.js 22+", "Core Services", NODE,
                 "Nodes over HTTP and MQTT", "Contract validation, Node registry, Live events", "Studio and mobile clients"),
    "NETWORK": _r("Transport, discovery and secure communication", "Python 3", "Python, MQTT, TLS",
                  "Host computer with Python 3.11+", "Core Services", PY,
                  "Local network", "Endpoint policy, Discovery records, Command line", "Server and nodes"),
    "MONITORING": _r("Telemetry, health and alarm service used by the server", "Python 3", "Python",
                     "Host computer with Python 3.11+", "Core Services", PY,
                     "Telemetry and health reports", "Alarm rules, Alarm state, History", "NEXUSWAVE-SERVER"),
    "UI": _r("Shared web components and design rules", "TypeScript + React 19 + CSS", "TypeScript, React, CSS",
             "Web browsers", "Clients", NODE,
             "Design rules", "Colour tokens, Components, Eight languages", "Studio and web panels"),
    "STUDIO": _r("Web console to manage one or several nodes", "React 19 + TypeScript + Vite", "React, TypeScript, Vite, nginx",
                 "Web browsers, served by nginx", "Clients", NODE,
                 "Operator, NEXUSWAVE-SERVER", "Overview, Node list, API client", "Commands through the server"),
    "HMI-LOCAL": _r("Local touch screen of operation", "C++17 / ESP-IDF", "C++17, ESP-IDF, LVGL",
                    "7-inch ESP32-P4 board (not run on it)", "Clients", CPP,
                    "Operator touch, Server or node data", "Screen model, Operator actions", "Local screen"),
    "HMI-NETWORK": _r("Networked panel for the bench or the wall", "C++17 / ESP-IDF", "C++17, ESP-IDF, LVGL",
                      "10.1-inch ESP32-P4 module (not run on it)", "Clients", CPP,
                      "Operator touch, Server data", "Screen model, Operator actions", "10.1 inch panel"),
    "HARDWARE": _r("Schematics, boards, reference data and analog MPX chain", "EDA/CAD (tool not chosen) + Python checks", "EDA, CAD, Python",
                   "No board designed yet", "Hardware", PY,
                   "Design inputs", "Electronics, Mechanics, Validation records", "Future board designs"),
    "TOOLS": _r("Test, diagnosis, configuration and maintenance utilities", "Python 3 command line", "Python",
                "Development or service computer", "Tools", PY,
                "Service technician", "Manifest report, Configuration check, Command line", "Repositories and nodes"),
    "UPDATER": _r("Detects, installs and updates the NEXUSWAVE repositories on the machine it runs on", "Python 3.10+ (PySide6 optional)", "Python, PySide6, Git, GitHub",
                  "Development or service computer", "Tools", "python -m pytest tests -q",
                  "Repository manifests, Signed release tags", "Discovery, Verification, Staged install, Command line and window", "Checkouts in the workspace"),
    "ANDROID": _r("Remote operation and monitoring from phone or tablet", "Kotlin + Jetpack Compose", "Kotlin, Compose, Gradle",
                  "Android 8.0 or newer", "Clients", "gradlew :app:testDebugUnitTest :app:assembleDebug",
                  "Operator", "Server address policy, Status screen", "NEXUSWAVE-SERVER"),
    "IOS": _r("Remote operation and monitoring from an iPhone", "Swift + SwiftUI", "Swift, SwiftUI, XcodeGen",
              "iPhone and iPad, iOS 16 or newer", "Clients", "swift test",
              "Operator", "NexuswaveCore package, SwiftUI screens", "NEXUSWAVE-SERVER"),
    "WATCH-ANDROID": _r("State and alarms on a Wear OS watch", "Kotlin + Wear OS", "Kotlin, Wear OS, Gradle",
                        "Wear OS 3 or newer", "Clients", "gradlew test; gradlew -PnexuswaveWear :wear:assembleDebug",
                        "Phone app", "Alert inbox, Watch screen", "Wearer", "NEXUSWAVE-ANDROID"),
}


def name_of(key: str) -> str:
    return PREFIX + key
