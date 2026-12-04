# Benchmark Report — `BM-0853` (`grpc/grpc`)

- **Repository:** [grpc/grpc](https://github.com/grpc/grpc)
- **Pinned Commit:** [`507a953784e9`](https://github.com/grpc/grpc/commit/507a953784e9ea8e02b2bae95f0c0568eb1b6ac1)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 27 |
| **Symbols Indexed** | 192 |
| **Graph Edges** | 210 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 426 ms (0.43 s) |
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
git clone --depth 1 https://github.com/grpc/grpc.git /tmp/repro-BM-0853
smg scan /tmp/repro-BM-0853 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
