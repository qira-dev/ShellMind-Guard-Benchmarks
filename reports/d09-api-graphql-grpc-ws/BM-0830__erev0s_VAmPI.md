# Benchmark Report — `BM-0830` (`erev0s/VAmPI`)

- **Repository:** [erev0s/VAmPI](https://github.com/erev0s/VAmPI)
- **Pinned Commit:** [`f16052dce83f`](https://github.com/erev0s/VAmPI/commit/f16052dce83f05847133ec98f01c5193a41de7d8)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-03`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 19 |
| **Symbols Indexed** | 33 |
| **Graph Edges** | 26 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 181 ms (0.18 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 1 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 4 |
| `SMG-DEP-001` | 2 |
| `SMG-CFG-DEBUG` | 1 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/erev0s/VAmPI.git /tmp/repro-BM-0830
smg scan /tmp/repro-BM-0830 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
