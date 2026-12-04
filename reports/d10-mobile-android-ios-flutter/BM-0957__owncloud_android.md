# Benchmark Report — `BM-0957` (`owncloud/android`)

- **Repository:** [owncloud/android](https://github.com/owncloud/android)
- **Pinned Commit:** [`6cb485d91004`](https://github.com/owncloud/android/commit/6cb485d910048c0a644e34eaa4531ea00de4c3da)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:31:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 309 |
| **Symbols Indexed** | 2,349 |
| **Graph Edges** | 3,926 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,273 ms (2.27 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 9 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 4 |
| `SMG-MOB-IPC` | 3 |
| `SMG-MOB-TLS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/owncloud/android.git /tmp/repro-BM-0957
smg scan /tmp/repro-BM-0957 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
