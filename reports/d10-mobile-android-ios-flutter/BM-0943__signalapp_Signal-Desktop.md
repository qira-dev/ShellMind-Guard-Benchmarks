# Benchmark Report — `BM-0943` (`signalapp/Signal-Desktop`)

- **Repository:** [signalapp/Signal-Desktop](https://github.com/signalapp/Signal-Desktop)
- **Pinned Commit:** [`c1bd1e308ca5`](https://github.com/signalapp/Signal-Desktop/commit/c1bd1e308ca5339577d55b7380f183ab3040bdcc)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 78 |
| **Symbols Indexed** | 885 |
| **Graph Edges** | 1,040 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,747 ms (2.75 s) |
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
git clone --depth 1 https://github.com/signalapp/Signal-Desktop.git /tmp/repro-BM-0943
smg scan /tmp/repro-BM-0943 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
