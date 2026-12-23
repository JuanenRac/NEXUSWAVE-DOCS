# Architecture

Nodes do the signal work and keep working on their own. NEXUSWAVE-SERVER knows their state and passes orders; it is not needed for the broadcast to continue. Studio, the phone, the watch and the local screen are clients.

- Nodes and server: HTTP, WebSocket and MQTT from the start.
- Contracts: NEXUSWAVE-CORE (schemas) and NEXUSWAVE-API (OpenAPI and AsyncAPI).
- DSP: NEXUSWAVE-AUDIO-DSP holds the MPX and RDS engines.
- Alarms: NEXUSWAVE-MONITORING, a library meant for the server, which is not connected to it yet.
- Clients of other programs: NEXUSWAVE-SDK.
- Accounts and data: kept by NEXUSWAVE-SERVER in its data folder; the accounts panel is in NEXUSWAVE-STUDIO.
- Updates of the server and Studio: a maintenance helper of NEXUSWAVE-SERVER that listens on a local socket verifies and installs them; off by default.
- RF generation and amplification are outside the platform.

```
 audio source --RTP--> node --MPX--> (outside the platform: transmitter)
                        |
                        | MQTT or HTTP
                        v
                  NEXUSWAVE-SERVER <--HTTP/WebSocket-- Studio, phone, watch, screen, SDK
```

See [INTERFACES.md](INTERFACES.md), [SEQUENCES.md](SEQUENCES.md), [CONFIGURATION.md](CONFIGURATION.md), [INSTALL.md](INSTALL.md), [SECURITY_BASELINE.md](SECURITY_BASELINE.md), [THREAT_MODEL.md](THREAT_MODEL.md) and [TESTING.md](TESTING.md).
