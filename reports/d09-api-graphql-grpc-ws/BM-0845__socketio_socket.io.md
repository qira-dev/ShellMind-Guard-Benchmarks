# Benchmark Report — `BM-0845` (`socketio/socket.io`)

- **Repository:** [socketio/socket.io](https://github.com/socketio/socket.io)
- **Pinned Commit:** [`9ed4e11549a1`](https://github.com/socketio/socket.io/commit/9ed4e11549a1d6606cb67bcb4fcc92fd0dff27f9)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 10 |
| **Symbols Indexed** | 174 |
| **Graph Edges** | 129 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 350 ms (0.35 s) |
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
git clone --depth 1 https://github.com/socketio/socket.io.git /tmp/repro-BM-0845
smg scan /tmp/repro-BM-0845 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
