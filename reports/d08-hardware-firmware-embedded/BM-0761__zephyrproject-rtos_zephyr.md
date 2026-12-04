# Benchmark Report — `BM-0761` (`zephyrproject-rtos/zephyr`)

- **Repository:** [zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr)
- **Pinned Commit:** [`66471af5d4d0`](https://github.com/zephyrproject-rtos/zephyr/commit/66471af5d4d0473546d5b4a70456ea6e5065a63f)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:01:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 757 |
| **Symbols Indexed** | 2,608 |
| **Graph Edges** | 1,698 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,222 ms (3.22 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 0 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 13 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 11 |
| `SMG-HW-STACK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zephyrproject-rtos/zephyr.git /tmp/repro-BM-0761
smg scan /tmp/repro-BM-0761 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
