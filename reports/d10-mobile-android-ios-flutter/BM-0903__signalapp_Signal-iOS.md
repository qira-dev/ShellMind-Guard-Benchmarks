# Benchmark Report — `BM-0903` (`signalapp/Signal-iOS`)

- **Repository:** [signalapp/Signal-iOS](https://github.com/signalapp/Signal-iOS)
- **Pinned Commit:** [`bfac545b7c9c`](https://github.com/signalapp/Signal-iOS/commit/bfac545b7c9c0797bed7ef56a6ead8c44fdf6e2d)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:21:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 372 |
| **Symbols Indexed** | 5,134 |
| **Graph Edges** | 5,463 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 4,552 ms (4.55 s) |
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
git clone --depth 1 https://github.com/signalapp/Signal-iOS.git /tmp/repro-BM-0903
smg scan /tmp/repro-BM-0903 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
