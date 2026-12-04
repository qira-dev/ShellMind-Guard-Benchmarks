# Benchmark Report — `BM-0883` (`stoplightio/spectral`)

- **Repository:** [stoplightio/spectral](https://github.com/stoplightio/spectral)
- **Pinned Commit:** [`2a5bed50c409`](https://github.com/stoplightio/spectral/commit/2a5bed50c409b6f2d78fcc9294929ef44c9184d8)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 76 |
| **Symbols Indexed** | 92 |
| **Graph Edges** | 76 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 941 ms (0.94 s) |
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
git clone --depth 1 https://github.com/stoplightio/spectral.git /tmp/repro-BM-0883
smg scan /tmp/repro-BM-0883 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
