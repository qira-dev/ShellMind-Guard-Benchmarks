# Benchmark Report — `BM-0887` (`graphql-rust/juniper`)

- **Repository:** [graphql-rust/juniper](https://github.com/graphql-rust/juniper)
- **Pinned Commit:** [`6094fb7abdb1`](https://github.com/graphql-rust/juniper/commit/6094fb7abdb1cb76aef99d3dd9aaa2842dbbba36)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 122 |
| **Symbols Indexed** | 1,431 |
| **Graph Edges** | 1,520 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,409 ms (1.41 s) |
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
git clone --depth 1 https://github.com/graphql-rust/juniper.git /tmp/repro-BM-0887
smg scan /tmp/repro-BM-0887 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
