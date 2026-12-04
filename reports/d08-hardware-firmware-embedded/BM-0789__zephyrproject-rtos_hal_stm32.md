# Benchmark Report — `BM-0789` (`zephyrproject-rtos/hal_stm32`)

- **Repository:** [zephyrproject-rtos/hal_stm32](https://github.com/zephyrproject-rtos/hal_stm32)
- **Pinned Commit:** [`e9689fced565`](https://github.com/zephyrproject-rtos/hal_stm32/commit/e9689fced565aa5d69ec161365a0491a66d50cd8)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 92 |
| **Symbols Indexed** | 2,470 |
| **Graph Edges** | 2,158 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,815 ms (3.81 s) |
| **Total Findings** | **30** |
| **Confirmed / Heuristic** | 30 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 30 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-TOCTOU` | 30 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zephyrproject-rtos/hal_stm32.git /tmp/repro-BM-0789
smg scan /tmp/repro-BM-0789 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
