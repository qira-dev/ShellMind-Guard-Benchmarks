# Benchmark Report — `BM-0832` (`apollographql/apollo-server`)

- **Repository:** [apollographql/apollo-server](https://github.com/apollographql/apollo-server)
- **Pinned Commit:** [`31d8f0ef81ea`](https://github.com/apollographql/apollo-server/commit/31d8f0ef81ea32bed7ec56fc4fae9e7c36608e96)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 143 |
| **Symbols Indexed** | 582 |
| **Graph Edges** | 525 |
| **Entry Routes** | 124 |
| **Wall-Clock Duration** | 2,321 ms (2.32 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 0 / 15 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-API-001` | 15 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apollographql/apollo-server.git /tmp/repro-BM-0832
smg scan /tmp/repro-BM-0832 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
