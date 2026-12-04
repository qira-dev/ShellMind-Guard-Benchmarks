# Benchmark Report — `BM-0200` (`actions/runner`)

- **Repository:** [actions/runner](https://github.com/actions/runner)
- **Pinned Commit:** [`59540b3eb0fc`](https://github.com/actions/runner/commit/59540b3eb0fc69115cf94026fb3e68786b49af02)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 976 |
| **Symbols Indexed** | 4,317 |
| **Graph Edges** | 11,100 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 11,172 ms (11.17 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 10 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 6 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 9 |
| `SMG-CFG-TLS` | 5 |
| `SMG-ZIP-001` | 3 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/actions/runner.git /tmp/repro-BM-0200
smg scan /tmp/repro-BM-0200 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
