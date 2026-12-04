# Benchmark Report — `BM-0857` (`gorilla/websocket`)

- **Repository:** [gorilla/websocket](https://github.com/gorilla/websocket)
- **Pinned Commit:** [`e064f32e3674`](https://github.com/gorilla/websocket/commit/e064f32e3674d9d79a8fd417b5bc06fa5c6cad8f)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 26 |
| **Symbols Indexed** | 159 |
| **Graph Edges** | 235 |
| **Entry Routes** | 19 |
| **Wall-Clock Duration** | 329 ms (0.33 s) |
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
git clone --depth 1 https://github.com/gorilla/websocket.git /tmp/repro-BM-0857
smg scan /tmp/repro-BM-0857 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
