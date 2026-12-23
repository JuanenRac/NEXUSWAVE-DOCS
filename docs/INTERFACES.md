# Interfaces

The messages are defined by NEXUSWAVE-CORE and published by NEXUSWAVE-API.

| Interface | Ends | Content | Transport | Security |
|---|---|---|---|---|
| Node messages | node to server | envelope of the contract | MQTT `nexuswave/<node>/...` or HTTP `POST /api/v1/messages` | HTTP: ingest token; MQTT: what the broker enforces |
| Chain status | node to server | one `ChainNode` object, not an envelope | MQTT `nexuswave/<node>/chain`, retained | what the broker enforces |
| Reading | server to Studio, phone, watch, screen, SDK | node list, chain, health | HTTP and WebSocket | read token or session, when required; HTTPS through the front |
| Administration | Studio, phone to server | accounts, updates, backup, system | HTTP | administrator or technician |
| Update helper | server to helper | plans and installs | local socket of the machine | permissions of the socket |
| Audio | source to node | RTP, L16 or L24 | UDP | none |

Physical interfaces (MPX level and connector, transmitter signals) are not decided. Latency, levels and limits of each interface have no record yet.
