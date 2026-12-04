# Benchmark Report — `BM-0908` (`thunderbird/thunderbird-android`)

- **Repository:** [thunderbird/thunderbird-android](https://github.com/thunderbird/thunderbird-android)
- **Pinned Commit:** [`12b28e9cf162`](https://github.com/thunderbird/thunderbird-android/commit/12b28e9cf16281318f27569591117d11e00a3ed9)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W2`, `W2-D10-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:21:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 331 |
| **Symbols Indexed** | 1,819 |
| **Graph Edges** | 2,723 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,541 ms (2.54 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 5 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/thunderbird/thunderbird-android.git /tmp/repro-BM-0908
smg scan /tmp/repro-BM-0908 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
