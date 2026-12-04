# Benchmark Report — `BM-0762` (`FreeRTOS/FreeRTOS-Kernel`)

- **Repository:** [FreeRTOS/FreeRTOS-Kernel](https://github.com/FreeRTOS/FreeRTOS-Kernel)
- **Pinned Commit:** [`c47de1b5fa83`](https://github.com/FreeRTOS/FreeRTOS-Kernel/commit/c47de1b5fa835d94dca33d393ff0cd9a24fa4945)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:01:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 671 |
| **Symbols Indexed** | 5,618 |
| **Graph Edges** | 1,549 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 9,741 ms (9.74 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 3 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 7 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-STACK` | 5 |
| `SMG-CICD-002` | 4 |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/FreeRTOS/FreeRTOS-Kernel.git /tmp/repro-BM-0762
smg scan /tmp/repro-BM-0762 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
