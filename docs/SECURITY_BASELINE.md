# Security baseline

- Listen on loopback or a private network by default; unencrypted protocols only inside private addresses.
- Commands carry a request identifier and an expiry; repeated or expired commands are refused.
- Passwords and tokens are never committed or written to logs.
- Updates must be verified before they are installed (not implemented yet).
- Critical protections are physical or in an independent controller.
