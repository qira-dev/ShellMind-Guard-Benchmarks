# Benchmark Report — `BM-0850` (`urql-graphql/urql`)

- **Repository:** [urql-graphql/urql](https://github.com/urql-graphql/urql)
- **Pinned Commit:** [`d4dd95bbd4e0`](https://github.com/urql-graphql/urql/commit/d4dd95bbd4e098d745ad445e2236c0811563d851)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 28 |
| **Symbols Indexed** | 63 |
| **Graph Edges** | 70 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 403 ms (0.40 s) |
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
git clone --depth 1 https://github.com/urql-graphql/urql.git /tmp/repro-BM-0850
smg scan /tmp/repro-BM-0850 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
