# Installation of the ecosystem

Nothing here has been installed on the real target machine or tried with a node. Each repository has its own details; this page says what goes where.

| Piece | Where | How |
|---|---|---|
| NEXUSWAVE-SERVER and NEXUSWAVE-STUDIO | a Linux machine with systemd | `deploy/install.sh` of the server; its `docs/DEPLOY.md` |
| MQTT broker | the same network | not installed by NEXUSWAVE; needed only for the chain status and messages over MQTT |
| NEXUSWAVE-HMI-LOCAL | its touch screen board | the firmware of the repository, see `docs/SCREEN.md` there |
| NEXUSWAVE-HMI-NETWORK | its 10.1 inch board | the firmware of the repository, see `docs/PANEL_101.md` there |
| NEXUSWAVE-ANDROID, NEXUSWAVE-WATCH-ANDROID | phone, watch | built from the repository; see its releases for what is published |
| NEXUSWAVE-UPDATER, NEXUSWAVE-TOOLS | the computer of whoever maintains it | Python |
| Nodes | their boards | the boards are not decided or not validated; see each repository |

## Order

1. Install the server and Studio.
2. Create the first account.
3. Optionally, a broker, and `NEXUSWAVE_MQTT_URL` in the settings of the server.
4. Without nodes, try it with `NEXUSWAVE_SIMULATE_CHAIN=1` or with the simulated nodes of NEXUSWAVE-TEST.
