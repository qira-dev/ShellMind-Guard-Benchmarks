# Benchmark Report — `BM-0877` (`python-websockets/websockets`)

- **Repository:** [python-websockets/websockets](https://github.com/python-websockets/websockets)
- **Pinned Commit:** [`dfd37f0717e0`](https://github.com/python-websockets/websockets/commit/dfd37f0717e03b854e5bd584f96b2954ffd6f733)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 53 |
| **Symbols Indexed** | 657 |
| **Graph Edges** | 640 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 639 ms (0.64 s) |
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
git clone --depth 1 https://github.com/python-websockets/websockets.git /tmp/repro-BM-0877
smg scan /tmp/repro-BM-0877 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
