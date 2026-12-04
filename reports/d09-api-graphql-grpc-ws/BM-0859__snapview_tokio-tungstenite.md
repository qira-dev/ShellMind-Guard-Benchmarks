# Benchmark Report — `BM-0859` (`snapview/tokio-tungstenite`)

- **Repository:** [snapview/tokio-tungstenite](https://github.com/snapview/tokio-tungstenite)
- **Pinned Commit:** [`76e10f08c488`](https://github.com/snapview/tokio-tungstenite/commit/76e10f08c488eb0032f136c7c56a437cd30164c2)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 6 |
| **Symbols Indexed** | 55 |
| **Graph Edges** | 33 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 230 ms (0.23 s) |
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
git clone --depth 1 https://github.com/snapview/tokio-tungstenite.git /tmp/repro-BM-0859
smg scan /tmp/repro-BM-0859 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
