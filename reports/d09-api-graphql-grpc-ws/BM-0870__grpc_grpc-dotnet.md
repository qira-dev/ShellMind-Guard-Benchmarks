# Benchmark Report — `BM-0870` (`grpc/grpc-dotnet`)

- **Repository:** [grpc/grpc-dotnet](https://github.com/grpc/grpc-dotnet)
- **Pinned Commit:** [`7c1a477368dd`](https://github.com/grpc/grpc-dotnet/commit/7c1a477368ddb27327d018a344b858ace64b3fec)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 57 |
| **Symbols Indexed** | 200 |
| **Graph Edges** | 225 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 246 ms (0.25 s) |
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
git clone --depth 1 https://github.com/grpc/grpc-dotnet.git /tmp/repro-BM-0870
smg scan /tmp/repro-BM-0870 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
