# Threat model

First version. Assets: control of broadcast equipment, the audio chain, credentials. Threats: unauthenticated commands, replayed commands, a false node, tampered updates, exposure of the server to an untrusted network. Login, roles and node identity are not implemented yet: a single bearer token protects the HTTP message route of the server, reading is open and the server adds no authentication of its own to MQTT. Use it only on a trusted bench.
