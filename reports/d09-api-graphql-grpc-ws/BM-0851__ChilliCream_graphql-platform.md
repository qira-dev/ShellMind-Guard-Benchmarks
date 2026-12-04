# Benchmark Report — `BM-0851` (`ChilliCream/graphql-platform`)

- **Repository:** [ChilliCream/graphql-platform](https://github.com/ChilliCream/graphql-platform)
- **Pinned Commit:** [`dc95dcafee7b`](https://github.com/ChilliCream/graphql-platform/commit/dc95dcafee7bded9d1454b5a285b0ea810e67f70)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,783 |
| **Symbols Indexed** | 6,308 |
| **Graph Edges** | 10,540 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,549 ms (7.55 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ChilliCream/graphql-platform.git /tmp/repro-BM-0851
smg scan /tmp/repro-BM-0851 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
