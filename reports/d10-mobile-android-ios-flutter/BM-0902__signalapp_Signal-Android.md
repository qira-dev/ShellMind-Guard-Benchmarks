# Benchmark Report — `BM-0902` (`signalapp/Signal-Android`)

- **Repository:** [signalapp/Signal-Android](https://github.com/signalapp/Signal-Android)
- **Pinned Commit:** [`a9e65a59fbe7`](https://github.com/signalapp/Signal-Android/commit/a9e65a59fbe7780966d2d3cf15623e9d2a0c2541)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:21:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 46 |
| **Symbols Indexed** | 332 |
| **Graph Edges** | 425 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 355 ms (0.35 s) |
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
git clone --depth 1 https://github.com/signalapp/Signal-Android.git /tmp/repro-BM-0902
smg scan /tmp/repro-BM-0902 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
