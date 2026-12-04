# Benchmark Report — `BM-0879` (`centrifugal/centrifuge`)

- **Repository:** [centrifugal/centrifuge](https://github.com/centrifugal/centrifuge)
- **Pinned Commit:** [`7cc792c292fb`](https://github.com/centrifugal/centrifuge/commit/7cc792c292fbd6c0d2612abf37fe7b3f855ca573)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 184 |
| **Symbols Indexed** | 2,120 |
| **Graph Edges** | 6,002 |
| **Entry Routes** | 168 |
| **Wall-Clock Duration** | 3,641 ms (3.64 s) |
| **Total Findings** | **55** |
| **Confirmed / Heuristic** | 52 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 41 |
| `HIGH` | 9 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 48 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-CICD-002` | 2 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/centrifugal/centrifuge.git /tmp/repro-BM-0879
smg scan /tmp/repro-BM-0879 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
