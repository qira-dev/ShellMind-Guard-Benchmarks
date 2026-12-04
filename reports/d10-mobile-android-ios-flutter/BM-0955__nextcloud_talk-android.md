# Benchmark Report — `BM-0955` (`nextcloud/talk-android`)

- **Repository:** [nextcloud/talk-android](https://github.com/nextcloud/talk-android)
- **Pinned Commit:** [`879d24adb9bf`](https://github.com/nextcloud/talk-android/commit/879d24adb9bfa49dfb1d9f7126e57bc13e56c994)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:30:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 957 |
| **Symbols Indexed** | 6,093 |
| **Graph Edges** | 11,159 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 17,217 ms (17.22 s) |
| **Total Findings** | **22** |
| **Confirmed / Heuristic** | 16 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 14 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 10 |
| `SMG-PATH-001` | 6 |
| `SMG-MOB-STORAGE` | 3 |
| `SMG-MOB-TLS` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nextcloud/talk-android.git /tmp/repro-BM-0955
smg scan /tmp/repro-BM-0955 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
