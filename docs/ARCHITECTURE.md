# Architecture

Nodes do the signal work and keep working on their own. NEXUSWAVE-SERVER knows their state and passes orders; it is not needed for the broadcast to continue. Studio, the phone, the watch and the local screen are clients.

- Nodes and server: HTTP, WebSocket and MQTT from the start.
- Contracts: NEXUSWAVE-CORE (schemas) and NEXUSWAVE-API (OpenAPI and AsyncAPI).
- DSP: NEXUSWAVE-AUDIO-DSP holds the MPX and RDS engines.
- Alarms: NEXUSWAVE-MONITORING, a library meant for the server, which is not connected to it yet.
- Clients of other programs: NEXUSWAVE-SDK.
- RF generation and amplification are outside the platform.
