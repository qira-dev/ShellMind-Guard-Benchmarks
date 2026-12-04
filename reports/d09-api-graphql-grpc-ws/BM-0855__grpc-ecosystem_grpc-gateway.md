# Benchmark Report — `BM-0855` (`grpc-ecosystem/grpc-gateway`)

- **Repository:** [grpc-ecosystem/grpc-gateway](https://github.com/grpc-ecosystem/grpc-gateway)
- **Pinned Commit:** [`aa3349c372f5`](https://github.com/grpc-ecosystem/grpc-gateway/commit/aa3349c372f575bacfff1c7b020e0ea0e06a4cc8)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 189 |
| **Graph Edges** | 229 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 280 ms (0.28 s) |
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
git clone --depth 1 https://github.com/grpc-ecosystem/grpc-gateway.git /tmp/repro-BM-0855
smg scan /tmp/repro-BM-0855 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
