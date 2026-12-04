# Benchmark Report — `BM-0931` (`syncthing/syncthing-android`)

- **Repository:** [syncthing/syncthing-android](https://github.com/syncthing/syncthing-android)
- **Pinned Commit:** [`64d2b8e362d4`](https://github.com/syncthing/syncthing-android/commit/64d2b8e362d45988dfc21dda3b0b494d7e8bb2c1)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:26:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 74 |
| **Symbols Indexed** | 505 |
| **Graph Edges** | 614 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 760 ms (0.76 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 11 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 3 |
| `MEDIUM` | 10 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 11 |
| `SMG-MOB-TLS` | 2 |
| `SMG-CFG-XXE` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/syncthing/syncthing-android.git /tmp/repro-BM-0931
smg scan /tmp/repro-BM-0931 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
