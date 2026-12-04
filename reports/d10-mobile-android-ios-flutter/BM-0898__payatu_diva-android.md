# Benchmark Report — `BM-0898` (`payatu/diva-android`)

- **Repository:** [payatu/diva-android](https://github.com/payatu/diva-android)
- **Pinned Commit:** [`2bb63b531ba6`](https://github.com/payatu/diva-android/commit/2bb63b531ba66c22563ac0911973389e2a0cb723)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-01`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 27 |
| **Symbols Indexed** | 50 |
| **Graph Edges** | 5 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 166 ms (0.17 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 14 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 11 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 10 |
| `SMG-MOB-IPC` | 3 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/payatu/diva-android.git /tmp/repro-BM-0898
smg scan /tmp/repro-BM-0898 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
