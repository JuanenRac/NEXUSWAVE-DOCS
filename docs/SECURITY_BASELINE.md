# Security baseline

- Listen on loopback or a private network by default; unencrypted protocols only inside private addresses.
- Commands are to carry a request identifier and an expiry, and repeated or expired ones are to be refused. The guard for this is in NEXUSWAVE-FIRMWARE; no running node uses it to take commands yet.
- Passwords and tokens are never committed or written to logs.
- Updates must be verified before they are installed. NEXUSWAVE-UPDATER has the signature and SHA-256 checks and pins the public release key of the ecosystem. Signed packages for the nodes exist only as a model.
- NEXUSWAVE-SERVER can update itself and NEXUSWAVE-STUDIO from GitHub releases or from an uploaded package. Both ways are off by default and only for the administrator; a package needs a signature of the key set on the machine and a newer version. It has not been run on a real machine.
- Account passwords are kept as scrypt hashes, second factor secrets and backups are encrypted, and the second factor is off by default.
- Critical protections are physical or in an independent controller.
