# Benchmark Report — `BM-0865` (`webonyx/graphql-php`)

- **Repository:** [webonyx/graphql-php](https://github.com/webonyx/graphql-php)
- **Pinned Commit:** [`c173db0f9d45`](https://github.com/webonyx/graphql-php/commit/c173db0f9d454b43c400dd82de0f52b285ff8915)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 243 |
| **Symbols Indexed** | 1,144 |
| **Graph Edges** | 2,669 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,351 ms (1.35 s) |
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
git clone --depth 1 https://github.com/webonyx/graphql-php.git /tmp/repro-BM-0865
smg scan /tmp/repro-BM-0865 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
