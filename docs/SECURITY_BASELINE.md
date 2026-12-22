# Security baseline

- Listen on loopback or a private network by default; unencrypted protocols only inside private addresses.
- Commands are to carry a request identifier and an expiry, and repeated or expired ones are to be refused. The guard for this is in NEXUSWAVE-FIRMWARE; no running node uses it to take commands yet.
- Passwords and tokens are never committed or written to logs.
- Updates must be verified before they are installed. NEXUSWAVE-UPDATER has the signature and SHA-256 checks and pins the public release key of the ecosystem. Signed packages for the nodes exist only as a model.
- Critical protections are physical or in an independent controller.
