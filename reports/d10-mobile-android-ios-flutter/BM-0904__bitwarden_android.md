# Benchmark Report — `BM-0904` (`bitwarden/android`)

- **Repository:** [bitwarden/android](https://github.com/bitwarden/android)
- **Pinned Commit:** [`1862658f0766`](https://github.com/bitwarden/android/commit/1862658f0766728c3ff9fae66ab022beb80b764d)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:21:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,139 |
| **Symbols Indexed** | 4,732 |
| **Graph Edges** | 5,110 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,541 ms (5.54 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 7 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 3 |
| `SMG-MOB-IPC` | 2 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-MOB-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bitwarden/android.git /tmp/repro-BM-0904
smg scan /tmp/repro-BM-0904 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
