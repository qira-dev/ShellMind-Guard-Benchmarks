# Benchmark Report — `BM-0835` (`grpc/grpc-go`)

- **Repository:** [grpc/grpc-go](https://github.com/grpc/grpc-go)
- **Pinned Commit:** [`12f41e017d38`](https://github.com/grpc/grpc-go/commit/12f41e017d38ce2bc477775348b0f94fa98d168e)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:14:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 715 |
| **Symbols Indexed** | 4,674 |
| **Graph Edges** | 9,566 |
| **Entry Routes** | 9 |
| **Wall-Clock Duration** | 11,070 ms (11.07 s) |
| **Total Findings** | **44** |
| **Confirmed / Heuristic** | 41 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 14 |
| `HIGH` | 22 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 28 |
| `SMG-API-001` | 6 |
| `SMG-CFG-DOCKER` | 5 |
| `SMG-CICD-002` | 3 |
| `SMG-CFG-TLS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/grpc/grpc-go.git /tmp/repro-BM-0835
smg scan /tmp/repro-BM-0835 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
