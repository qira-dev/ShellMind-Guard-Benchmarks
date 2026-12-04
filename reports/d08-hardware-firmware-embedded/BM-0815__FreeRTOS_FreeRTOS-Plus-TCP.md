# Benchmark Report — `BM-0815` (`FreeRTOS/FreeRTOS-Plus-TCP`)

- **Repository:** [FreeRTOS/FreeRTOS-Plus-TCP](https://github.com/FreeRTOS/FreeRTOS-Plus-TCP)
- **Pinned Commit:** [`b86ad086e987`](https://github.com/FreeRTOS/FreeRTOS-Plus-TCP/commit/b86ad086e9870099bb0ac18a75dcb7f6dd508cc7)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 235 |
| **Symbols Indexed** | 2,513 |
| **Graph Edges** | 2,212 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,609 ms (3.61 s) |
| **Total Findings** | **142** |
| **Confirmed / Heuristic** | 24 / 112 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 134 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 106 |
| `SMG-HW-TOCTOU` | 23 |
| `SMG-ENG-LEAK` | 7 |
| `SMG-HW-STACK` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/FreeRTOS/FreeRTOS-Plus-TCP.git /tmp/repro-BM-0815
smg scan /tmp/repro-BM-0815 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
