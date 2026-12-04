# Benchmark Report — `BM-0864` (`rmosolgo/graphql-ruby`)

- **Repository:** [rmosolgo/graphql-ruby](https://github.com/rmosolgo/graphql-ruby)
- **Pinned Commit:** [`71b78a8ebf54`](https://github.com/rmosolgo/graphql-ruby/commit/71b78a8ebf544ea6c0e5453519c731a1c19728f8)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 356 |
| **Symbols Indexed** | 2,565 |
| **Graph Edges** | 3,217 |
| **Entry Routes** | 8 |
| **Wall-Clock Duration** | 2,474 ms (2.47 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rmosolgo/graphql-ruby.git /tmp/repro-BM-0864
smg scan /tmp/repro-BM-0864 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
