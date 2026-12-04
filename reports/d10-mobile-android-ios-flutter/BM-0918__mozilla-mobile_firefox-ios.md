# Benchmark Report — `BM-0918` (`mozilla-mobile/firefox-ios`)

- **Repository:** [mozilla-mobile/firefox-ios](https://github.com/mozilla-mobile/firefox-ios)
- **Pinned Commit:** [`02f415cd9cd6`](https://github.com/mozilla-mobile/firefox-ios/commit/02f415cd9cd63bcb94734c2d2b5715929a3e4ff3)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:23:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,579 |
| **Symbols Indexed** | 8,462 |
| **Graph Edges** | 8,426 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 10,007 ms (10.01 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 3 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 8 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 8 |
| `SMG-MOB-TLS` | 2 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mozilla-mobile/firefox-ios.git /tmp/repro-BM-0918
smg scan /tmp/repro-BM-0918 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
