# Tests of the ecosystem

Every repository runs its tests in its CI; its `docs/TESTING.md`, where it has one, says what they cover.

| Level | Where | What it shows |
|---|---|---|
| Unit and limits | each repository | the code does what its tests say, on a computer |
| Contracts | NEXUSWAVE-CORE, API, SERVER, SDK | messages and routes agree |
| Acceptance from outside | NEXUSWAVE-TEST | roles, accounts, update switches and simulated nodes against a built server |
| Simulation | AUDIO-DSP, TEST | signal and chain behaviour as modelled |
| Bench | NEXUSWAVE-HMI-LOCAL, SERVER, STUDIO | the screen starts and shows its pages; server and Studio run on a Raspberry Pi Compute Module 5, radio part simulated |
| Field | none | nothing has been used in service |

A passing test on a computer is never a claim about a board, a radio signal or a regulation.
