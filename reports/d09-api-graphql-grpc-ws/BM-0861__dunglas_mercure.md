# Benchmark Report — `BM-0861` (`dunglas/mercure`)

- **Repository:** [dunglas/mercure](https://github.com/dunglas/mercure)
- **Pinned Commit:** [`80fd031c56f1`](https://github.com/dunglas/mercure/commit/80fd031c56f123077975ed4e1bad74d675c2f1aa)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 145 |
| **Symbols Indexed** | 465 |
| **Graph Edges** | 526 |
| **Entry Routes** | 64 |
| **Wall-Clock Duration** | 3,571 ms (3.57 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 5 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 2 |
| `LOW` | 2 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 2 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-SEC-KEY` | 2 |
| `SMG-DEP-001` | 1 |
| `SMG-SEC-ENV` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dunglas/mercure.git /tmp/repro-BM-0861
smg scan /tmp/repro-BM-0861 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
