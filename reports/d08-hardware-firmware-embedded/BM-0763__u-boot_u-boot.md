# Benchmark Report — `BM-0763` (`u-boot/u-boot`)

- **Repository:** [u-boot/u-boot](https://github.com/u-boot/u-boot)
- **Pinned Commit:** [`3257d2b37be4`](https://github.com/u-boot/u-boot/commit/3257d2b37be49c8570b31c0f56adfef15671f76b)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:01:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 601 |
| **Symbols Indexed** | 3,967 |
| **Graph Edges** | 3,662 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,506 ms (7.51 s) |
| **Total Findings** | **218** |
| **Confirmed / Heuristic** | 126 / 75 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 126 |
| `HIGH` | 68 |
| `MEDIUM` | 24 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 135 |
| `SMG-ENG-LEAK` | 26 |
| `SMG-ENG-INT` | 19 |
| `SMG-HW-TYPESTATE` | 17 |
| `SMG-HW-BOOT` | 9 |
| `SMG-HW-BOUNDS` | 7 |
| `SMG-CMDI-001` | 4 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/u-boot/u-boot.git /tmp/repro-BM-0763
smg scan /tmp/repro-BM-0763 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
