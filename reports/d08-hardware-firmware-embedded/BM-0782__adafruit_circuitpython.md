# Benchmark Report — `BM-0782` (`adafruit/circuitpython`)

- **Repository:** [adafruit/circuitpython](https://github.com/adafruit/circuitpython)
- **Pinned Commit:** [`e9a5729e8f0b`](https://github.com/adafruit/circuitpython/commit/e9a5729e8f0b578ba13ab775f1fc4cee4e63b13c)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 840 |
| **Symbols Indexed** | 3,284 |
| **Graph Edges** | 2,152 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,599 ms (2.60 s) |
| **Total Findings** | **50** |
| **Confirmed / Heuristic** | 7 / 38 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 37 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 36 |
| `SMG-FE-ERR` | 5 |
| `SMG-HW-STACK` | 5 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-HW-BOOT` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/adafruit/circuitpython.git /tmp/repro-BM-0782
smg scan /tmp/repro-BM-0782 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
