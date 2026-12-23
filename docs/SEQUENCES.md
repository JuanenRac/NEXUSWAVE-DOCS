# Sequences

## A node reports

1. The node publishes an envelope to `nexuswave/<node>/...` over MQTT, or posts it to `POST /api/v1/messages` with the ingest token.
2. The server checks it against the contract and notes the node and the time.
3. The server sends the node list to the clients of `GET /api/v1/events`.
4. A node without a message for 30 seconds is offline.

## The status of the audio chain

1. A node publishes `nexuswave/<node>/chain` (retained) on a fixed period.
2. The server keeps the last valid one of each node and answers `GET /api/v1/chain`.
3. A status older than the stale time leaves the answer.

## Signing in

1. The client calls `POST /api/v1/login` with name and password and, when the account has a second factor, a code.
2. The server answers a session token, kept by the client in memory.
3. The token ends by disuse, by age, by a restart or by a change of the account.

## Updating the server or Studio

Off by default. An administrator asks to check GitHub or uploads a signed package; the maintenance helper verifies it and answers a plan; applying the plan installs beside the old version, restarts and goes back if the server is not well.
