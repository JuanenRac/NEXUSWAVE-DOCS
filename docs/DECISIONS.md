# Decisions

| Decision | Choice |
|---|---|
| Studio | Web application |
| Server | Node.js and TypeScript |
| Transports | HTTP, WebSocket and MQTT |
| SDK | Client libraries of the server API |
| Contracts | Schemas in CORE, formal interfaces in API |
| MPX and RDS engines | In AUDIO-DSP |
| Source rates | 44.1, 48, 88.2 and 96 kHz are converted to the composite rate; 32 kHz is not supported |
| RDS start | A programme identification (PI) is enough to start RDS, even with an empty programme name; without it nothing is sent |
| Peak limiter | Optional look-ahead limiter on the audio part of the composite; off by default, enabled in config/mpx.conf |
| Audio over IP | RTP with L16 or L24 payload, put in order and corrected for the clock drift of the source in the buffer of the node |
| Audio chain status | Published by the node over MQTT on `nexuswave/<node_id>/chain` (QoS 1, retained, one message per period, 1 s by default); served by the server at `GET /api/v1/chain`; read by Studio and by the SDK clients |
| Server data | Kept in a data folder; without one nothing is kept and there are no accounts |
| Accounts | Roles administrator, technician, operator and observer; second factor (TOTP) and login for reading off by default; no default account or password |
| Read token | Optional bearer token for the read routes and the event socket, off by default |
| Updates of server and Studio | From GitHub releases or an uploaded package, signed; both off by default, administrator only, applied by a separate local helper |
| Licences | GPL-3.0-or-later; hardware CERN-OHL-S-2.0 |
