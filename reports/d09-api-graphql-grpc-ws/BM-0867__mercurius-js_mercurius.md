# Benchmark Report — `BM-0867` (`mercurius-js/mercurius`)

- **Repository:** [mercurius-js/mercurius](https://github.com/mercurius-js/mercurius)
- **Pinned Commit:** [`757b24d99625`](https://github.com/mercurius-js/mercurius/commit/757b24d996255a7a9d74acc5326478a25b5159ad)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 16 |
| **Symbols Indexed** | 119 |
| **Graph Edges** | 97 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 306 ms (0.31 s) |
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
git clone --depth 1 https://github.com/mercurius-js/mercurius.git /tmp/repro-BM-0867
smg scan /tmp/repro-BM-0867 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
