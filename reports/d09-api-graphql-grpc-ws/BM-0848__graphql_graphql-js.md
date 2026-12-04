# Benchmark Report — `BM-0848` (`graphql/graphql-js`)

- **Repository:** [graphql/graphql-js](https://github.com/graphql/graphql-js)
- **Pinned Commit:** [`a4bf9ebf5206`](https://github.com/graphql/graphql-js/commit/a4bf9ebf52062ddae62000b7497c71ae5fc004ff)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 80 |
| **Symbols Indexed** | 452 |
| **Graph Edges** | 495 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 586 ms (0.59 s) |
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
git clone --depth 1 https://github.com/graphql/graphql-js.git /tmp/repro-BM-0848
smg scan /tmp/repro-BM-0848 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
