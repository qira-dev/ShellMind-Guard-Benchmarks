# Benchmark Report — `BM-0860` (`livekit/livekit`)

- **Repository:** [livekit/livekit](https://github.com/livekit/livekit)
- **Pinned Commit:** [`5436276b7218`](https://github.com/livekit/livekit/commit/5436276b72182d9910e5789b58aec7f9fab5f339)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 97 |
| **Symbols Indexed** | 1,894 |
| **Graph Edges** | 3,070 |
| **Entry Routes** | 43 |
| **Wall-Clock Duration** | 3,991 ms (3.99 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 4 |
| `SMG-CFG-CORS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/livekit/livekit.git /tmp/repro-BM-0860
smg scan /tmp/repro-BM-0860 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
