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
| Licences | GPL-3.0-or-later; hardware CERN-OHL-S-2.0 |
