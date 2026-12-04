# Benchmark Report — `BM-0869` (`grpc/grpc-node`)

- **Repository:** [grpc/grpc-node](https://github.com/grpc/grpc-node)
- **Pinned Commit:** [`d66661e26325`](https://github.com/grpc/grpc-node/commit/d66661e26325df4044386529a167559601692ec0)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 67 |
| **Symbols Indexed** | 1,098 |
| **Graph Edges** | 1,409 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 950 ms (0.95 s) |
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
git clone --depth 1 https://github.com/grpc/grpc-node.git /tmp/repro-BM-0869
smg scan /tmp/repro-BM-0869 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
