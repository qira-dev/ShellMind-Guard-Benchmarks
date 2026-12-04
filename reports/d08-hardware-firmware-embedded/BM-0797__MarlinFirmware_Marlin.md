# Benchmark Report — `BM-0797` (`MarlinFirmware/Marlin`)

- **Repository:** [MarlinFirmware/Marlin](https://github.com/MarlinFirmware/Marlin)
- **Pinned Commit:** [`20cdc28b0b49`](https://github.com/MarlinFirmware/Marlin/commit/20cdc28b0b496f806b46e8952f7e7c92bbdf5f0f)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:09:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 850 |
| **Symbols Indexed** | 3,223 |
| **Graph Edges** | 2,661 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,505 ms (3.50 s) |
| **Total Findings** | **57** |
| **Confirmed / Heuristic** | 6 / 10 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 55 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-STACK` | 41 |
| `SMG-HW-DMA` | 8 |
| `SMG-MEM-BOUNDS` | 7 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/MarlinFirmware/Marlin.git /tmp/repro-BM-0797
smg scan /tmp/repro-BM-0797 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
