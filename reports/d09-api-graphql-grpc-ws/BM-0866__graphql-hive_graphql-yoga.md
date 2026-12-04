# Benchmark Report — `BM-0866` (`graphql-hive/graphql-yoga`)

- **Repository:** [graphql-hive/graphql-yoga](https://github.com/graphql-hive/graphql-yoga)
- **Pinned Commit:** [`c91b136cff33`](https://github.com/graphql-hive/graphql-yoga/commit/c91b136cff3353fccde01a0a97bdcb85c3ef7d43)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 43 |
| **Symbols Indexed** | 141 |
| **Graph Edges** | 107 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 390 ms (0.39 s) |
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
git clone --depth 1 https://github.com/graphql-hive/graphql-yoga.git /tmp/repro-BM-0866
smg scan /tmp/repro-BM-0866 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
