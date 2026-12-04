# Benchmark Report — `BM-0935` (`jellyfin/jellyfin-android`)

- **Repository:** [jellyfin/jellyfin-android](https://github.com/jellyfin/jellyfin-android)
- **Pinned Commit:** [`1b07b1ceb96b`](https://github.com/jellyfin/jellyfin-android/commit/1b07b1ceb96ba35827d16b88ed47d9912d1098d8)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 160 |
| **Symbols Indexed** | 654 |
| **Graph Edges** | 605 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 755 ms (0.76 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 10 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 7 |
| `MEDIUM` | 3 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 8 |
| `SMG-FE-ERR` | 1 |
| `SMG-MOB-STORAGE` | 1 |
| `SMG-MOB-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jellyfin/jellyfin-android.git /tmp/repro-BM-0935
smg scan /tmp/repro-BM-0935 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
