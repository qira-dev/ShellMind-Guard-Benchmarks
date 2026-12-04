# Benchmark Report — `BM-0847` (`graphql-java/graphql-java`)

- **Repository:** [graphql-java/graphql-java](https://github.com/graphql-java/graphql-java)
- **Pinned Commit:** [`a06d315e7c9c`](https://github.com/graphql-java/graphql-java/commit/a06d315e7c9c9e0d96ff0fe1718ff87f134f0f37)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 130 |
| **Symbols Indexed** | 969 |
| **Graph Edges** | 2,176 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 818 ms (0.82 s) |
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
git clone --depth 1 https://github.com/graphql-java/graphql-java.git /tmp/repro-BM-0847
smg scan /tmp/repro-BM-0847 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
