# Benchmark Report — `BM-0773` (`apache/nuttx`)

- **Repository:** [apache/nuttx](https://github.com/apache/nuttx)
- **Pinned Commit:** [`7f4b417d181a`](https://github.com/apache/nuttx/commit/7f4b417d181aa13c97f1935e3c466946bccee3ce)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 408 |
| **Symbols Indexed** | 1,601 |
| **Graph Edges** | 1,956 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,536 ms (3.54 s) |
| **Total Findings** | **52** |
| **Confirmed / Heuristic** | 6 / 39 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 48 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 39 |
| `SMG-HW-STACK` | 7 |
| `SMG-HW-CT` | 4 |
| `SMG-HW-TYPESTATE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/nuttx.git /tmp/repro-BM-0773
smg scan /tmp/repro-BM-0773 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
