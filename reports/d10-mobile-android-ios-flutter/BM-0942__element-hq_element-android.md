# Benchmark Report — `BM-0942` (`element-hq/element-android`)

- **Repository:** [element-hq/element-android](https://github.com/element-hq/element-android)
- **Pinned Commit:** [`c19d01cc46b8`](https://github.com/element-hq/element-android/commit/c19d01cc46b8996f56c11e634a42226045229a1f)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,939 |
| **Symbols Indexed** | 8,987 |
| **Graph Edges** | 15,620 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 10,289 ms (10.29 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 13 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 9 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 10 |
| `SMG-MOB-TLS` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/element-hq/element-android.git /tmp/repro-BM-0942
smg scan /tmp/repro-BM-0942 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
