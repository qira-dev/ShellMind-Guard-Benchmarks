# Benchmark Report — `BM-0868` (`graphql/graphiql`)

- **Repository:** [graphql/graphiql](https://github.com/graphql/graphiql)
- **Pinned Commit:** [`53c2c605a74b`](https://github.com/graphql/graphiql/commit/53c2c605a74bd62966809c18a1c3c5191e681927)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 10 |
| **Symbols Indexed** | 6 |
| **Graph Edges** | 1 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 197 ms (0.20 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 3 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-TABNAB` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/graphql/graphiql.git /tmp/repro-BM-0868
smg scan /tmp/repro-BM-0868 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
