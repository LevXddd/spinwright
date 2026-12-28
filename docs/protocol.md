# Experiment protocol

Status: planned design, 28 Dec 2026. Numbers come from reference model 0.2 (Python), not yet from the C engine.

## One spin

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="diagrams/svg/03-spin-lifecycle.dark.svg">
  <img alt="One provably fair spin. Before play the server draws a seed with secrets and shows its SHA-256 commitment. For each reel the C engine computes HMAC-SHA256 of experiment ID, nonce 3n + r and round, maps the word to one of 64 virtual stops and settles the window; the floor animates to the stops it receives. After play the seeds are revealed and Python recomputes every stop. In the repository today: one reel drawn with random.choices." src="diagrams/svg/03-spin-lifecycle.light.svg" width="100%">
</picture>

The message for reel *r* of spin *n* is `experiment:nonce:round`, with nonce = 3*n* + *r*, for example `E-0143:51:0`.

## Blinded experiment

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="diagrams/svg/05-blinded-protocol.dark.svg">
  <img alt="Blinded protocol in six phases: plan, commit seeds and plan, play, audit by cabinet number, unblind as a logged event, report with seed verification. While blinded only the server holds seeds and the cabinet-to-machine assignment. E-0143 and E-0144 are independent runs; D-0142 is a demonstration with seeds selected by search; S-01 is a simulation study." src="diagrams/svg/05-blinded-protocol.light.svg" width="100%">
</picture>

| Dataset | Provenance | What it is |
|---|---|---|
| `E-0143` | Independent run | 2 × 500 spins, complete |
| `E-0144` | Independent run | 2 × 1,000 planned, 312 done, blinded |
| `D-0142` | Demonstration, seeds selected | 2 × 200 spins; seeds searched for a clear result; teaching only |
| `S-01` | Simulation study | 1,000 audits per point |

## Audit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="diagrams/svg/04-audit-pipeline.dark.svg">
  <img alt="Audit pipeline. Pre-registered tests (near-miss ratio and payline chi-square per cabinet, four tests, Holm, alpha 0.01) can reject H0. Exploratory checks (RTP vs PAR, runs and transitions, five RNG checks) are not corrected and report nominal results only. Example: E-0143 cabinet 2 near-miss, Holm p 1.3e-10, reject. In the repository today: one chi-square test at alpha 0.05." src="diagrams/svg/04-audit-pipeline.light.svg" width="100%">
</picture>

Only pre-registered tests can reject H0. Exploratory checks report nominal results only.
