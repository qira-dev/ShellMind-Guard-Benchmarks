# Benchmark Report — `BM-0854` (`grpc/grpc-java`)

- **Repository:** [grpc/grpc-java](https://github.com/grpc/grpc-java)
- **Pinned Commit:** [`3a89f0c6f95a`](https://github.com/grpc/grpc-java/commit/3a89f0c6f95a8e5be55bfc71b396a876b14e87b2)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 202 |
| **Symbols Indexed** | 2,292 |
| **Graph Edges** | 6,815 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,340 ms (1.34 s) |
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
git clone --depth 1 https://github.com/grpc/grpc-java.git /tmp/repro-BM-0854
smg scan /tmp/repro-BM-0854 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
