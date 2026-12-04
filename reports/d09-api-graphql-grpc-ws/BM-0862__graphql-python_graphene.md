# Benchmark Report — `BM-0862` (`graphql-python/graphene`)

- **Repository:** [graphql-python/graphene](https://github.com/graphql-python/graphene)
- **Pinned Commit:** [`82903263080b`](https://github.com/graphql-python/graphene/commit/82903263080b3b7f22c2ad84319584d7a3b1a1f6)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 62 |
| **Symbols Indexed** | 233 |
| **Graph Edges** | 97 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 486 ms (0.49 s) |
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
git clone --depth 1 https://github.com/graphql-python/graphene.git /tmp/repro-BM-0862
smg scan /tmp/repro-BM-0862 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
