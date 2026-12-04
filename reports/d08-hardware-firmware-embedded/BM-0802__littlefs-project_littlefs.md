# Benchmark Report — `BM-0802` (`littlefs-project/littlefs`)

- **Repository:** [littlefs-project/littlefs](https://github.com/littlefs-project/littlefs)
- **Pinned Commit:** [`6cb4e86540ec`](https://github.com/littlefs-project/littlefs/commit/6cb4e86540eca0d9ba62500a298385c9d863c8be)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:10:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 63 |
| **Symbols Indexed** | 737 |
| **Graph Edges** | 1,030 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,183 ms (1.18 s) |
| **Total Findings** | **23** |
| **Confirmed / Heuristic** | 11 / 12 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 11 |
| `HIGH` | 2 |
| `MEDIUM` | 10 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 10 |
| `SMG-MEM-BOUNDS` | 8 |
| `SMG-ENG-INT` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/littlefs-project/littlefs.git /tmp/repro-BM-0802
smg scan /tmp/repro-BM-0802 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
