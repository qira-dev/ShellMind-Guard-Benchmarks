# Benchmark Report — `BM-0909` (`nextcloud/android`)

- **Repository:** [nextcloud/android](https://github.com/nextcloud/android)
- **Pinned Commit:** [`bb133569bbf1`](https://github.com/nextcloud/android/commit/bb133569bbf18e5dbb31a78446afcab58f95d35a)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W2`, `W2-D10-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:21:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 74 |
| **Symbols Indexed** | 720 |
| **Graph Edges** | 731 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 577 ms (0.58 s) |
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
git clone --depth 1 https://github.com/nextcloud/android.git /tmp/repro-BM-0909
smg scan /tmp/repro-BM-0909 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
