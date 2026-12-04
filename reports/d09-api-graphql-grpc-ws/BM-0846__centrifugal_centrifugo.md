# Benchmark Report — `BM-0846` (`centrifugal/centrifugo`)

- **Repository:** [centrifugal/centrifugo](https://github.com/centrifugal/centrifugo)
- **Pinned Commit:** [`835e6380b98a`](https://github.com/centrifugal/centrifugo/commit/835e6380b98a57a37416a3a575a55ea20bec3758)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 10 |
| **Symbols Indexed** | 108 |
| **Graph Edges** | 170 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 396 ms (0.40 s) |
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
git clone --depth 1 https://github.com/centrifugal/centrifugo.git /tmp/repro-BM-0846
smg scan /tmp/repro-BM-0846 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
