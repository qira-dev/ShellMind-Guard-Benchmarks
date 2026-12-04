# Benchmark Report — `BM-0233` (`argoproj/argo-rollouts`)

- **Repository:** [argoproj/argo-rollouts](https://github.com/argoproj/argo-rollouts)
- **Pinned Commit:** [`cd933957e7e4`](https://github.com/argoproj/argo-rollouts/commit/cd933957e7e44f991acb7c1be92d24d6f2e1c39d)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:45:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 91 |
| **Symbols Indexed** | 537 |
| **Graph Edges** | 767 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 974 ms (0.97 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/argoproj/argo-rollouts.git /tmp/repro-BM-0233
smg scan /tmp/repro-BM-0233 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
