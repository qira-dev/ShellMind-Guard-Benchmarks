# Benchmark Report — `BM-0833` (`async-graphql/async-graphql`)

- **Repository:** [async-graphql/async-graphql](https://github.com/async-graphql/async-graphql)
- **Pinned Commit:** [`82cd1f15c2a6`](https://github.com/async-graphql/async-graphql/commit/82cd1f15c2a66c6134be6b93e3ac6331847934c6)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:14:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 308 |
| **Symbols Indexed** | 1,901 |
| **Graph Edges** | 2,075 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,568 ms (2.57 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 0 / 14 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 14 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 14 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/async-graphql/async-graphql.git /tmp/repro-BM-0833
smg scan /tmp/repro-BM-0833 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
