# Benchmark Report — `BM-0885` (`graphql-go/graphql`)

- **Repository:** [graphql-go/graphql](https://github.com/graphql-go/graphql)
- **Pinned Commit:** [`6acef3563ff7`](https://github.com/graphql-go/graphql/commit/6acef3563ff762c0f5cd14b759ed2cca405ac8fa)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 69 |
| **Symbols Indexed** | 700 |
| **Graph Edges** | 1,253 |
| **Entry Routes** | 9 |
| **Wall-Clock Duration** | 1,251 ms (1.25 s) |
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
git clone --depth 1 https://github.com/graphql-go/graphql.git /tmp/repro-BM-0885
smg scan /tmp/repro-BM-0885 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
