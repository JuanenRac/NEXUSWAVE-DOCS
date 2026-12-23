# Threat model

First version. Assets: control of broadcast equipment, the audio chain, credentials. Nothing here has been checked on a real installation or by an outside review.

| Threat | What exists | What is missing |
|---|---|---|
| Orders without authorisation | no running node takes commands; a command guard exists in the firmware base | authentication of orders |
| Replayed orders | request identifier and expiry in the contract and the guard | use by a running node |
| A false node | the ingest token for HTTP | identity of each node; authentication of MQTT |
| False audio | none | protection of the RTP stream |
| Tampered updates | signature and SHA-256 checked before installing; off by default | trial on a real machine |
| Server exposed to an untrusted network | loopback by default, HTTPS front, login in an installation, limit of failed attempts | outside review |
| Stolen data folder | scrypt hashes, encrypted second factor secrets | the key sits beside them |

Critical protections of equipment are physical or in an independent controller. Use the platform only on a trusted bench.
