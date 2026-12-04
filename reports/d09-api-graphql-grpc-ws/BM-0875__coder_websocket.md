# Benchmark Report — `BM-0875` (`coder/websocket`)

- **Repository:** [coder/websocket](https://github.com/coder/websocket)
- **Pinned Commit:** [`701ae34a08c0`](https://github.com/coder/websocket/commit/701ae34a08c02036058cab592f104d5891c7e696)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 52 |
| **Symbols Indexed** | 255 |
| **Graph Edges** | 459 |
| **Entry Routes** | 25 |
| **Wall-Clock Duration** | 571 ms (0.57 s) |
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
git clone --depth 1 https://github.com/coder/websocket.git /tmp/repro-BM-0875
smg scan /tmp/repro-BM-0875 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
