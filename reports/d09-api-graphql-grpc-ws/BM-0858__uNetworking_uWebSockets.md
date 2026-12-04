# Benchmark Report — `BM-0858` (`uNetworking/uWebSockets`)

- **Repository:** [uNetworking/uWebSockets](https://github.com/uNetworking/uWebSockets)
- **Pinned Commit:** [`05e6c8b55b4d`](https://github.com/uNetworking/uWebSockets/commit/05e6c8b55b4d28293cf23570f0f61318f8600560)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 239 |
| **Graph Edges** | 398 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 597 ms (0.60 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 1 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/uNetworking/uWebSockets.git /tmp/repro-BM-0858
smg scan /tmp/repro-BM-0858 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
