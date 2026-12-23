# Ports and main settings

Each repository documents all of its settings; these are the ones that have to agree between them.

| Port | What | Reached from |
|---|---|---|
| 18190 | NEXUSWAVE-SERVER, plain HTTP and WebSocket (`NEXUSWAVE_PORT`) | the same machine, unless set otherwise |
| 18543 | HTTPS front of an installation (`NEXUSWAVE_WEB_PORT`): Studio and the API | the network, when installed with `--lan` |
| 1883 | the usual port of an MQTT broker; NEXUSWAVE opens none | what the broker decides |

The phone and watch applications use HTTPS only, so they talk to 18543.

| Secret | Set in | Used by |
|---|---|---|
| ingest token | server, `NEXUSWAVE_INGEST_TOKEN` | whoever posts messages over HTTP |
| read token | server, `NEXUSWAVE_READ_TOKEN` | clients that read without an account |
| administrator token | server, `NEXUSWAVE_ADMIN_TOKEN` | first account and recovery |
| release key | a file outside every repository | signing releases, see NEXUSWAVE-TOOLS |

Secrets are never committed.
