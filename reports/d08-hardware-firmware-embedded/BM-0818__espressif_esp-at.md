# Benchmark Report — `BM-0818` (`espressif/esp-at`)

- **Repository:** [espressif/esp-at](https://github.com/espressif/esp-at)
- **Pinned Commit:** [`6ced8134ebbf`](https://github.com/espressif/esp-at/commit/6ced8134ebbfd9ccac7cab7ffd50b817633d6773)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 33 |
| **Symbols Indexed** | 189 |
| **Graph Edges** | 182 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 370 ms (0.37 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 9 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 8 |
| `HIGH` | 1 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 6 |
| `SMG-MEM-BOUNDS` | 6 |
| `SMG-ENG-INT` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/espressif/esp-at.git /tmp/repro-BM-0818
smg scan /tmp/repro-BM-0818 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
